"""
RASTATIME 2026-12-06 - catch-up export to RASTAREWIND (§23.151,
backend/rastatime_worker/rewind_export.py): window, hour selection, meta and
cue files, extract, host key pinning, batch text, the run with a fake
transport and an in-memory ledger - and end to end with the real
``sftp.exe`` against ``fake_sftp_server.py`` (Windows only).  Since
2026-12-10 also the pictures of shows and tracks (contract revision d,
§23.159), and the listening figures fetched back (contract revision e,
§23.160), and since 2026-12-22 the planned episodes (contract
revision h, §23.181).
"""

from __future__ import annotations

import base64
import dataclasses
import hashlib
import json
import os
import subprocess
import sys
import threading
import time
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest
from rastatime_shared import recording_segments as rs

from backend.rastatime_worker import rewind_export as rx

TZ = ZoneInfo("Europe/Berlin")
LOCAL_NOW = datetime(2026, 12, 6, 12, 5)
NOW = time.time() + 3600  # after the mtimes of the files the tests write
FP_KEY = base64.b64encode(
    b"\x00\x00\x00\x0bssh-ed25519" + b"\x00\x00\x00\x20" + bytes(range(32))
).decode()
FINGERPRINT = rx.fingerprint(FP_KEY)
FAKE_SERVER = Path(__file__).with_name("fake_sftp_server.py")


def finished(name: str, local_now: datetime) -> bool:
    """Like recording_copy.hour_finished: the hour of the name is over plus 90 s."""
    start = datetime.strptime(name[:16], "%Y-%m-%d %H-%M")
    return local_now >= start + timedelta(hours=1, seconds=90)


def make_hour(
    folder: Path, stamp: str, parts: int = 1, cues: bool = True, size: int = 2000
) -> list[Path]:
    day = folder / stamp[:10]
    day.mkdir(parents=True, exist_ok=True)
    out = []
    for n in range(1, parts + 1):
        name = f"{stamp}.mp3" if n == 1 else f"{stamp}.{n}.mp3"
        path = day / name
        path.write_bytes(bytes([n % 256]) * size)
        out.append(path)
    if cues:
        cue = day / f"{stamp}.cues.json"
        cue.write_text(
            json.dumps(
                {
                    "version": 1,
                    "recording": "24/7",
                    "hour_start": stamp[:10] + "T" + stamp[11:13] + ":00:00+01:00",
                    "hour_start_utc": "x",
                    "utc_offset": 3600,
                    "audio_start": 0.4,
                    "audio_start_offset": 0.4,
                    "parts": [{"file": f"{stamp}.mp3", "start": "s", "offset": 0, "secret": 1}],
                    "marks": [
                        {
                            "t": 0,
                            "kind": "show",
                            "event": "start",
                            "show": 4,
                            "name": "Morning",
                            "item": 9,
                        },
                        {
                            "t": 5,
                            "kind": "track",
                            "event": "start",
                            "title": "T",
                            "artist": "A",
                            "item": 10,
                        },
                        {
                            "t": 9,
                            "kind": "webstream",
                            "event": "start",
                            "name": "Relay",
                            "uri": "https://x/y",
                        },
                        {"t": 12, "kind": "linein", "event": "start", "name": "Studio 2 desk"},
                    ],
                    "internal": {"pid": 1},
                }
            ),
            encoding="utf-8",
        )
        out.append(cue)
    return out


def settings(**kw) -> rx.Settings:
    base = dict(
        enabled=True,
        host="sftp.example.invalid",
        port=2222,
        user="tester",
        inbox="inbox",
        host_key=FINGERPRINT,
        window_days=7,
    )
    base.update(kw)
    return rx.Settings(**base)


class FakeTransport(rx.Transport):
    def __init__(self, fail_on: str = "", scan_output: str | None = None):
        super().__init__()
        self.batches: list[str] = []
        self.fail_on = fail_on
        self.scans = 0
        self.scan_output = (
            scan_output if scan_output is not None else f"host ssh-ed25519 {FP_KEY}\n"
        )

    def scan(self, host, port):
        self.scans += 1
        return self.scan_output

    def put(self, settings, key, known_hosts, batch, total):
        if self.fail_on and self.fail_on in batch:
            raise rx.ExportError("sftp: dest open: Permission denied")
        self.batches.append(batch)


def context(tmp_path: Path, folder: Path, transport=None, ledger=None, **kw) -> rx.Context:
    keys = tmp_path / "keys"
    keys.mkdir(exist_ok=True)
    (keys / "id_ed25519").write_text("not a real key", encoding="utf-8")
    return rx.Context(
        settings=kw.pop("settings", settings()),
        folder=folder,
        tz=TZ,
        tz_name="Europe/Berlin",
        ledger=ledger if ledger is not None else rx.MemoryLedger(),
        transport=transport or FakeTransport(),
        key=keys / "id_ed25519",
        known_hosts=keys / "known_hosts",
        load_extract=lambda start, now: {"shows": [], "episodes": [], "history": []},
        station_name="Station",
        settle=0.0,
        hour_finished=finished,
        log=kw.pop("log", lambda _m: None),
        **kw,
    )


# --- settings and window ------------------------------------------------------


def test_settings_from_prefs_clamps():
    s = rx.settings_from(
        {
            "enabled": "1",
            "host": " h.example ",
            "port": "99999",
            "user": "u",
            "inbox": "in/",
            "host_key": FINGERPRINT,
            "window_days": "500",
            "kbit": "-3",
        }
    )
    assert (s.enabled, s.host, s.port, s.inbox, s.window_days, s.kbit) == (
        True,
        "h.example",
        65535,
        "in",
        60,
        0,
    )
    assert (
        rx.settings_from({}).window_days == 7
        and rx.settings_from({"window_days": "30"}).window_days == 30
    )
    assert not rx.settings_from({"enabled": "0"}).enabled


@pytest.mark.parametrize(
    "kw, problem",
    [
        ({"host": ""}, "host"),
        ({"host": "a b"}, "host"),
        ({"user": "x;y"}, "user"),
        ({"host_key": "MD5:aa"}, "fingerprint"),
        ({"inbox": "../etc"}, "inbox"),
        ({"inbox": 'in"x'}, "inbox"),
    ],
)
def test_settings_problems(kw, problem):
    assert any(problem in p for p in settings(**kw).problems())


def test_settings_ok():
    assert settings().problems() == [] and settings(inbox="").problems() == []


def test_window_start_is_today_plus_full_days():
    # Sunday 2026-12-06 with 7 days: the whole Sunday of last week is still there
    assert rx.window_start_date(date(2026, 12, 6), 7) == date(2026, 11, 29)
    assert rx.window_start_date(date(2026, 12, 6), 30) == date(2026, 11, 6)


# --- hours ---------------------------------------------------------------------


def test_find_hours_window_finished_and_parts(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-11-28 23-00")  # before the window
    make_hour(folder, "2026-11-29 00-00")  # first hour of the window
    make_hour(folder, "2026-12-06 10-00", parts=2)
    make_hour(folder, "2026-12-06 11-00")  # over since 12:01:30
    make_hour(folder, "2026-12-06 12-00")  # running
    (folder / "2026-12-06" / "notes.txt").write_text("x")
    groups = rx.find_hours(
        folder, date(2026, 11, 29), LOCAL_NOW, 1e12, lambda p: False, 15, finished
    )
    assert [g.stamp for g in groups] == ["2026-11-29 00-00", "2026-12-06 10-00", "2026-12-06 11-00"]
    assert [p.name for p in groups[1].audio] == ["2026-12-06 10-00.mp3", "2026-12-06 10-00.2.mp3"]
    assert [p.name for p in groups[1].cues] == ["2026-12-06 10-00.cues.json"]


def test_find_hours_skips_hour_with_a_locked_or_fresh_file(tmp_path):
    folder = tmp_path / "247"
    files = make_hour(folder, "2026-12-06 09-00", parts=2)
    make_hour(folder, "2026-12-06 08-00")
    locked = {files[1]}
    groups = rx.find_hours(
        folder, date(2026, 11, 29), LOCAL_NOW, 1e12, lambda p: p in locked, 15, finished
    )
    assert [g.stamp for g in groups] == ["2026-12-06 08-00"]
    now = os.path.getmtime(files[0]) + 5  # written 5 s ago, settle 15 s
    assert (
        rx.find_hours(folder, date(2026, 11, 29), LOCAL_NOW, now, lambda p: False, 15, finished)
        == []
    )


def test_find_hours_without_audio_is_left_out(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 07-00", parts=0, cues=True)
    assert (
        rx.find_hours(folder, date(2026, 11, 29), LOCAL_NOW, 1e12, lambda p: False, 0, finished)
        == []
    )


def test_find_hours_missing_folder(tmp_path):
    with pytest.raises(rx.ExportError):
        rx.find_hours(
            tmp_path / "none", date(2026, 11, 29), LOCAL_NOW, 1e12, lambda p: False, 0, finished
        )


# --- delivered_until (contract revision f) ------------------------------------------


def utc(*args) -> datetime:
    return datetime(*args, tzinfo=UTC)


def test_find_hours_reports_the_held_hours(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-11-28 10-00")  # before the window: not looked at
    files = make_hour(folder, "2026-12-06 09-00")
    make_hour(folder, "2026-12-06 10-00")
    make_hour(folder, "2026-12-06 12-00")  # running
    held: set[str] = set()
    groups = rx.find_hours(
        folder,
        date(2026, 11, 29),
        LOCAL_NOW,
        1e12,
        lambda p: p == files[0],
        15,
        finished,
        held=held,
    )
    assert [g.stamp for g in groups] == ["2026-12-06 10-00"]
    assert held == {"2026-12-06 09-00", "2026-12-06 12-00"}


def test_hour_bounds_normal_and_both_clock_changes():
    assert rx.hour_bounds("2026-12-06 14-00", TZ) == (utc(2026, 12, 6, 13), utc(2026, 12, 6, 14))
    assert rx.hour_bounds("2026-07-06 14-00", TZ) == (utc(2026, 7, 6, 12), utc(2026, 7, 6, 13))
    # autumn 2026-10-25: 02:00-03:00 runs twice; the stamp's group holds both passes
    assert rx.hour_bounds("2026-10-25 01-00", TZ)[1] == utc(2026, 10, 25, 0)
    assert rx.hour_bounds("2026-10-25 02-00", TZ) == (utc(2026, 10, 25, 0), utc(2026, 10, 25, 2))
    # spring 2027-03-28: 02:00 is skipped, 01-00 ends when the clock jumps
    assert rx.hour_bounds("2027-03-28 01-00", TZ) == (utc(2027, 3, 28, 0), utc(2027, 3, 28, 1))
    assert rx.hour_bounds("2027-03-28 03-00", TZ)[0] == utc(2027, 3, 28, 1)


def test_delivered_until_rules():
    generated = utc(2026, 12, 6, 11, 5)
    done = ["2026-12-06 08-00", "2026-12-06 10-00"]
    # nothing open: the end of the latest complete hour (a gap without files does not matter)
    assert rx.delivered_until(done, [], TZ, generated) == utc(2026, 12, 6, 10)
    # an open hour: the start of the earliest one, even with later complete hours
    assert rx.delivered_until(done, ["2026-12-06 09-00", "2026-12-06 12-00"], TZ, generated) == (
        utc(2026, 12, 6, 8)
    )
    assert rx.delivered_until(done, ["2026-12-06 12-00"], TZ, generated) == utc(2026, 12, 6, 11)
    # never later than generated, nothing without hours
    assert rx.delivered_until(done, [], TZ, utc(2026, 12, 6, 9, 30)) == utc(2026, 12, 6, 9, 30)
    assert rx.delivered_until([], [], TZ, generated) is None


# --- meta, cues, extract ------------------------------------------------------------


def test_build_meta(tmp_path):
    path = tmp_path / "2026-12-06 10-00.mp3"
    path.write_bytes(b"abc" * 100)
    os.utime(path, (1765011600, 1765011600))  # 2025-12-06 09:00 UTC
    meta = rx.build_meta(path, TZ)
    assert meta["schema_version"] == 1 and meta["file"] == path.name and meta["size"] == 300
    assert meta["sha256"] == hashlib.sha256(b"abc" * 100).hexdigest()
    assert meta["modified"] == "2025-12-06T10:00:00.000+01:00"
    assert meta["created"].endswith("+01:00") and len(meta["created"]) == 29


def test_filter_cues_drops_private_keys(tmp_path):
    stamp = "2026-12-06 10-00"
    cue = make_hour(tmp_path, stamp)[-1]
    out = rx.filter_cues(json.loads(cue.read_text(encoding="utf-8")))
    assert "internal" not in out
    assert out["parts"] == [{"file": f"{stamp}.mp3", "start": "s", "offset": 0}]
    show, track, web, line = out["marks"]
    assert show["name"] == "Morning" and show["show"] == 4
    assert track == {
        "t": 5,
        "kind": "track",
        "event": "start",
        "title": "T",
        "artist": "A",
        "item": 10,
    }
    assert "uri" not in web and "name" not in web
    assert "name" not in line
    with pytest.raises(ValueError):
        rx.filter_cues([1, 2])


def test_extract_document():
    start = datetime(2026, 11, 29, tzinfo=TZ)
    now = datetime(2026, 12, 6, 11, 5, tzinfo=UTC)
    doc = rx.extract_document(
        station_name="Station",
        tz_name="Europe/Berlin",
        tz=TZ,
        window_start=start,
        generated=now,
        shows=[
            {
                "id": 4,
                "name": "Morning",
                "description": "",
                "genre": "Pop",
                "url": None,
                "color": "ff0000",
                "background_color": "000000",
            }
        ],
        episodes=[
            {
                "id": 70,
                "show_id": 4,
                "starts": datetime(2026, 12, 6, 8, 0),
                "ends": datetime(2026, 12, 6, 9, 0),
                "description": "Today",
            }
        ],
        history=[
            {
                "id": 1,
                "starts": datetime(2026, 12, 6, 8, 1),
                "ends": datetime(2026, 12, 6, 8, 4),
                "instance_id": 70,
                "file_id": 5,
                "title": "T",
                "artist": "A",
                "album": "Al",
                "composer": None,
                "track_type": "music",
            },
            {
                "id": 2,
                "starts": datetime(2026, 12, 6, 8, 4),
                "ends": None,
                "instance_id": 99,
                "file_id": None,
                "title": "Relay",
                "artist": None,
                "album": None,
                "composer": None,
                "track_type": "music",
            },
        ],
    )
    assert doc["schema_version"] == 1 and doc["station"] == {
        "name": "Station",
        "timezone": "Europe/Berlin",
        "image": None,
    }
    assert doc["shows"][0]["image"] is None and doc["history"][0]["image"] is None
    assert doc["window"] == {
        "start": "2026-11-29T00:00:00.000+01:00",
        "end": "2026-12-06T12:05:00.000+01:00",
    }
    assert doc["shows"][0]["description"] is None and doc["shows"][0]["genre"] == "Pop"
    assert doc["episodes"][0]["starts"] == "2026-12-06T09:00:00.000+01:00"
    lib, ext = doc["history"]
    assert lib["episode_id"] == 70 and lib["source"] == "library" and lib["track_type"] == "music"
    assert ext["episode_id"] is None and ext["source"] == "external" and ext["track_type"] is None
    assert ext["ends"] is None
    assert "delivered_until" not in doc
    assert rx.content_digest(doc) == rx.content_digest(
        {**doc, "generated": "other", "delivered_until": "x", "window": {}}
    )
    with_until = rx.extract_document(
        station_name="Station",
        tz_name="Europe/Berlin",
        tz=TZ,
        window_start=start,
        generated=now,
        shows=[],
        episodes=[],
        history=[],
        until=datetime(2026, 12, 6, 11, tzinfo=UTC),
    )
    assert list(with_until)[:3] == ["schema_version", "generated", "delivered_until"]
    assert with_until["delivered_until"] == "2026-12-06T12:00:00.000+01:00"


# --- host key -------------------------------------------------------------------------


def test_fingerprint_matches_ssh_keygen_format():
    blob = base64.b64decode(FP_KEY)
    expected = "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode().rstrip("=")
    assert FINGERPRINT == expected and rx.FINGERPRINT.match(FINGERPRINT)


def test_pinned_lines():
    other = base64.b64encode(b"\x00\x00\x00\x07ssh-rsa" + b"\x01" * 40).decode()
    out = f"# comment\n[h]:2222 ssh-rsa {other}\n[h]:2222 ssh-ed25519 {FP_KEY}\n"
    matched, seen = rx.pinned_lines(out, "h", 2222, FINGERPRINT)
    assert matched == [f"[h]:2222 ssh-ed25519 {FP_KEY}"] and len(seen) == 2
    assert rx.pinned_lines(out, "h", 22, FINGERPRINT)[0] == [f"h ssh-ed25519 {FP_KEY}"]
    assert rx.pinned_lines(out, "h", 2222, "SHA256:" + "A" * 43)[0] == []


def test_ensure_known_hosts_pins_and_caches(tmp_path):
    path = tmp_path / "kh"
    transport = FakeTransport()
    rx.ensure_known_hosts(settings(), path, transport)
    rx.ensure_known_hosts(settings(), path, transport)
    lines = path.read_text(encoding="utf-8").splitlines()
    assert transport.scans == 1 and lines[1] == f"[sftp.example.invalid]:2222 ssh-ed25519 {FP_KEY}"
    rx.ensure_known_hosts(settings(port=2200), path, transport)
    assert transport.scans == 2


def test_ensure_known_hosts_mismatch_and_unreachable(tmp_path):
    with pytest.raises(rx.ExportError, match="does not match"):
        rx.ensure_known_hosts(
            settings(host_key="SHA256:" + "B" * 43), tmp_path / "kh", FakeTransport()
        )
    with pytest.raises(rx.ExportError, match="not reachable"):
        rx.ensure_known_hosts(settings(), tmp_path / "kh2", FakeTransport(scan_output=""))
    assert not (tmp_path / "kh").exists()


# --- batch ------------------------------------------------------------------------------


def test_batch_text_order_and_quoting(tmp_path):
    local = tmp_path / "2026-12-06 10-00.mp3"
    text = rx.batch_text(
        [(local, "2026-12-06/2026-12-06 10-00.mp3")], "inbox", mkdirs=["2026-12-06"]
    )
    lines = text.splitlines()
    assert lines[0] == '-mkdir "inbox/2026-12-06"'
    assert lines[1].startswith('put "') and lines[1].endswith(
        '" "inbox/2026-12-06/2026-12-06 10-00.mp3.part"'
    )
    assert "\\" not in lines[1]
    assert (
        lines[2]
        == 'rename "inbox/2026-12-06/2026-12-06 10-00.mp3.part" "inbox/2026-12-06/2026-12-06 10-00.mp3"'
    )
    assert rx.batch_text([(local, "x.json")], "").splitlines()[1] == 'rename "x.json.part" "x.json"'
    with pytest.raises(rx.ExportError):
        rx.batch_text([(local, 'a"b')], "inbox")


def test_sftp_command_options(tmp_path):
    cmd = rx.sftp_command(settings(kbit=2000), tmp_path / "b", tmp_path / "id", tmp_path / "kh")
    joined = " ".join(cmd)
    assert "StrictHostKeyChecking=yes" in joined and "-P 2222" in joined and "-l 2000" in joined
    assert "-F none" in joined and cmd[-1] == "tester@sftp.example.invalid"
    assert "-S" not in cmd and "-l" not in rx.sftp_command(
        settings(), tmp_path / "b", tmp_path / "i", tmp_path / "k"
    )


# --- one run ------------------------------------------------------------------------------


def run(ctx, state=None):
    return rx.run(ctx, state or rx.empty_state(), now=NOW, local_now=LOCAL_NOW)


def test_run_delivers_hours_in_order_then_extract(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00", parts=2)
    make_hour(folder, "2026-12-06 10-00", cues=False)
    ctx = context(tmp_path, folder)
    state = run(ctx)
    batches = ctx.transport.batches
    assert state["ok"] is True and state["pending"] == 0 and state["delivered_total"] == 2
    assert state["last_hour"] == "2026-12-06 10-00" and len(batches) == 3
    puts = [
        line.split('" "')[1].rstrip('"')
        for line in batches[0].splitlines()
        if line.startswith("put")
    ]
    assert puts == [
        "inbox/2026-12-06/2026-12-06 09-00.mp3.part",
        "inbox/2026-12-06/2026-12-06 09-00.2.mp3.part",
        "inbox/2026-12-06/2026-12-06 09-00.mp3.meta.json.part",
        "inbox/2026-12-06/2026-12-06 09-00.2.mp3.meta.json.part",
        "inbox/2026-12-06/2026-12-06 09-00.cues.json.part",
    ]
    assert "put" in batches[2] and '"inbox/rastatime-export.json"' in batches[2]
    rows = ctx.ledger.rows
    assert (
        rows["2026-12-06/2026-12-06 09-00.mp3"]["sha256"]
        == hashlib.sha256(b"\x01" * 2000).hexdigest()
    )
    assert rows["2026-12-06/2026-12-06 09-00.cues.json"]["kind"] == "cues"
    assert state["last_extract_at"] is not None


def test_run_second_pass_sends_nothing_and_extract_hourly(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00")
    ctx = context(tmp_path, folder)
    state = run(ctx)
    ctx.transport.batches.clear()
    again = rx.run(ctx, state, now=NOW + 60, local_now=LOCAL_NOW)
    assert again["ok"] is True and ctx.transport.batches == []
    later = rx.run(ctx, again, now=NOW + 3700, local_now=LOCAL_NOW)
    assert len(ctx.transport.batches) == 1 and "rastatime-export.json" in ctx.transport.batches[0]
    assert later["last_extract_at"] != state["last_extract_at"]


def test_run_extract_time_is_when_it_was_sent(tmp_path):
    # §23.162: the line under Enable showed the start of the run (11:01) as
    # the extract time although the extract followed the hour (11:04)
    clock = [1000.0]

    class SlowTransport(FakeTransport):
        def put(self, settings, key, known_hosts, batch, total):
            super().put(settings, key, known_hosts, batch, total)
            clock[0] += 150.0  # each transfer takes 2.5 minutes

    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00")
    ctx = context(tmp_path, folder, transport=SlowTransport(), clock=lambda: clock[0])
    state = run(ctx)
    assert len(ctx.transport.batches) == 2  # the hour, then the extract
    assert state["last_run"] == rx.utc_iso(NOW)
    assert state["last_extract_at"] == rx.utc_iso(NOW + 300)
    # the hourly extract counts from the send, not from the start of the run
    ctx.transport.batches.clear()
    rx.run(ctx, state, now=NOW + 3800, local_now=LOCAL_NOW)
    assert ctx.transport.batches == []
    later = rx.run(ctx, state, now=NOW + 3901, local_now=LOCAL_NOW)
    assert len(ctx.transport.batches) == 1 and "rastatime-export.json" in ctx.transport.batches[0]
    assert later["last_extract_at"] == rx.utc_iso(NOW + 3901 + 150)


def test_run_failed_hour_is_not_recorded_and_stops(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 08-00")
    make_hour(folder, "2026-12-06 09-00")
    make_hour(folder, "2026-12-06 10-00")
    messages = []
    ctx = context(tmp_path, folder, transport=FakeTransport(fail_on="09-00"), log=messages.append)
    state = run(ctx)
    assert state["ok"] is False and state["message"].startswith("2026-12-06 09-00: sftp:")
    assert state["pending"] == 2 and state["delivered_total"] == 1
    assert not any(p.startswith("2026-12-06/2026-12-06 09-00") for p in ctx.ledger.rows)
    assert any(m.startswith("ERROR ") for m in messages)
    ctx.transport.fail_on = ""
    state = run(ctx, state)
    assert state["ok"] is True and state["delivered_total"] == 3


class ExtractTransport(FakeTransport):
    """A fake that keeps every extract it is handed (read before the temp folder goes)."""

    def __init__(self, **kw):
        super().__init__(**kw)
        self.extracts: list[dict] = []

    def put(self, settings, key, known_hosts, batch, total):
        super().put(settings, key, known_hosts, batch, total)
        for line in batch.splitlines():
            if line.startswith("put ") and line.endswith('/rastatime-export.json.part"'):
                local = line[4:].split('" "')[0].strip('"')
                self.extracts.append(json.loads(Path(local).read_text(encoding="utf-8")))


def test_run_extract_says_until_when_everything_is_delivered(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00")
    make_hour(folder, "2026-12-06 10-00", cues=False)  # nothing began or ended
    make_hour(folder, "2026-12-06 12-00")  # running at 12:05
    ctx = context(tmp_path, folder, transport=ExtractTransport())
    state = run(ctx)
    batches = ctx.transport.batches
    assert state["ok"] is True and len(batches) == 3 and "rastatime-export.json" in batches[2]
    (extract,) = ctx.transport.extracts
    # 10-00 is on the server, 11-00 has no file, 12-00 runs: complete up to 12:00 local
    assert extract["delivered_until"] == "2026-12-06T12:00:00.000+01:00"
    assert extract["delivered_until"] <= extract["generated"]
    assert state["delivered_until"] == "2026-12-06T11:00:00Z"
    # the hourly extract without a new hour says the same
    later = rx.run(ctx, state, now=NOW + 3700, local_now=LOCAL_NOW)
    assert ctx.transport.extracts[-1]["delivered_until"] == extract["delivered_until"]
    assert later["delivered_until"] == state["delivered_until"]


def test_run_held_hour_keeps_until_before_it(tmp_path):
    folder = tmp_path / "247"
    locked = make_hour(folder, "2026-12-06 08-00")[0]
    make_hour(folder, "2026-12-06 09-00")
    ctx = context(tmp_path, folder, transport=ExtractTransport(), locked=lambda p: p == locked)
    state = run(ctx)
    assert state["ok"] is True and state["pending"] == 0 and state["delivered_total"] == 1
    assert ctx.transport.extracts[0]["delivered_until"] == "2026-12-06T08:00:00.000+01:00"
    ctx.locked = lambda _p: False
    state = run(ctx, state)
    assert state["delivered_total"] == 2
    assert ctx.transport.extracts[-1]["delivered_until"] == "2026-12-06T10:00:00.000+01:00"


def test_run_extract_without_hours_has_no_until(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()
    ctx = context(tmp_path, folder, transport=ExtractTransport())
    state = run(ctx)
    assert state["ok"] is True and "delivered_until" not in ctx.transport.extracts[0]
    assert state["delivered_until"] is None


def test_run_failed_hour_sends_no_extract(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 08-00")
    make_hour(folder, "2026-12-06 09-00")
    ctx = context(tmp_path, folder, transport=ExtractTransport(fail_on="09-00"))
    state = run(ctx)
    assert state["ok"] is False and ctx.transport.extracts == []
    assert state["delivered_until"] is None


def test_run_stop_after_an_hour_sends_no_extract(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 08-00")
    make_hour(folder, "2026-12-06 09-00")
    stop = threading.Event()

    class Stopping(ExtractTransport):
        def put(self, settings, key, known_hosts, batch, total):
            super().put(settings, key, known_hosts, batch, total)
            stop.set()

    ctx = context(tmp_path, folder, transport=Stopping(), stop=stop)
    state = run(ctx)
    assert state["delivered_total"] == 1 and ctx.transport.extracts == []


def test_run_invalid_cue_file_goes_without_cues(tmp_path):
    folder = tmp_path / "247"
    files = make_hour(folder, "2026-12-06 09-00")
    files[-1].write_text("{broken", encoding="utf-8")
    messages = []
    ctx = context(tmp_path, folder, log=messages.append)
    assert run(ctx)["ok"] is True
    assert "cues.json" not in ctx.transport.batches[0]
    assert any("cue file left out" in m for m in messages)


def test_run_prunes_ledger_and_resets_on_new_target(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00")
    ledger = rx.MemoryLedger({"2026-11-20/old.mp3": {"path": "2026-11-20/old.mp3"}})
    ctx = context(tmp_path, folder, ledger=ledger)
    state = run(ctx)
    assert (
        "2026-11-20/old.mp3" not in ledger.rows and state["destination"] == settings().destination
    )
    ctx.transport.batches.clear()
    ctx.settings = settings(host="other.example.invalid")
    state = run(ctx, state)
    assert state["delivered_total"] == 1 and len(ctx.transport.batches) == 2


def test_run_refuses_without_key_settings_or_folder(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()
    ctx = context(tmp_path, folder)
    ctx.key.unlink()
    assert "no key pair" in run(ctx)["message"]
    ctx = context(tmp_path, tmp_path / "missing")
    assert "24/7 folder not reachable" in run(ctx)["message"]
    ctx = context(tmp_path, folder, settings=settings(host=""))
    assert "host" in run(ctx)["message"]


def test_run_host_key_mismatch_sends_nothing(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00")
    ctx = context(tmp_path, folder, settings=settings(host_key="SHA256:" + "C" * 43))
    state = run(ctx)
    assert (
        state["ok"] is False
        and "does not match" in state["message"]
        and ctx.transport.batches == []
    )


def test_load_state_tolerates_garbage():
    assert rx.load_state("not json")["delivered_total"] == 0
    assert rx.load_state(json.dumps({"delivered_total": 4, "x": 1}))["delivered_total"] == 4


# --- end to end with sftp.exe -------------------------------------------------------------------


needs_sftp = pytest.mark.skipif(
    sys.platform != "win32" or not Path(rx.SFTP_EXE).is_file(),
    reason="needs OpenSSH sftp.exe on Windows",
)


def fake_ssh(tmp_path: Path, root: Path, fail_on: str = "") -> tuple[Path, Path]:
    log = tmp_path / "server.log"
    wrapper = tmp_path / "fake_ssh.cmd"
    extra = f' "{fail_on}"' if fail_on else ""
    wrapper.write_text(
        f'@"{sys.executable}" -I "{FAKE_SERVER}" "{root}" "{log}"{extra}\r\n', encoding="ascii"
    )
    return wrapper, log


def server_log(log: Path) -> list[dict]:
    return (
        [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
        if log.exists()
        else []
    )


@needs_sftp
def test_end_to_end_with_sftp_exe(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00", parts=2)
    make_hour(folder, "2026-12-06 10-00")
    remote = tmp_path / "vps"
    (remote / "inbox").mkdir(parents=True)
    wrapper, log = fake_ssh(tmp_path, remote)
    ctx = context(tmp_path, folder, transport=rx.Transport(ssh_program=str(wrapper)))
    ctx.known_hosts.write_text(
        f"# rastatime {ctx.settings.host} {ctx.settings.port} {FINGERPRINT}\n", "utf-8"
    )
    state = run(ctx)
    assert state["ok"] is True, state["message"]
    day = remote / "inbox" / "2026-12-06"
    names = sorted(p.name for p in day.iterdir())
    assert names == sorted(
        [
            "2026-12-06 09-00.mp3",
            "2026-12-06 09-00.2.mp3",
            "2026-12-06 09-00.mp3.meta.json",
            "2026-12-06 09-00.2.mp3.meta.json",
            "2026-12-06 09-00.cues.json",
            "2026-12-06 10-00.mp3",
            "2026-12-06 10-00.mp3.meta.json",
            "2026-12-06 10-00.cues.json",
        ]
    )
    assert (day / "2026-12-06 09-00.2.mp3").read_bytes() == b"\x02" * 2000
    meta = json.loads((day / "2026-12-06 09-00.mp3.meta.json").read_text(encoding="utf-8"))
    assert meta["sha256"] == hashlib.sha256(b"\x01" * 2000).hexdigest() and meta["size"] == 2000
    cues = json.loads((day / "2026-12-06 09-00.cues.json").read_text(encoding="utf-8"))
    assert "internal" not in cues and all("uri" not in m for m in cues["marks"])
    extract = json.loads((remote / "inbox" / "rastatime-export.json").read_text(encoding="utf-8"))
    assert extract["schema_version"] == 1 and extract["station"]["name"] == "Station"
    assert extract["delivered_until"] == "2026-12-06T11:00:00.000+01:00"  # end of 10-00
    ops = server_log(log)
    assert not [o for o in ops if o["op"] in ("violation", "unsupported")]
    renames = [o for o in ops if o["op"] == "rename"]
    assert all(o["posix"] and o["old"] == o["new"] + ".part" for o in renames)
    # the extract that speaks for the hours comes after their files
    assert renames[-1]["new"].endswith("/rastatime-export.json")
    first_hour = [o["new"].rsplit("/", 1)[1] for o in renames][:5]
    assert (
        first_hour[-1] == "2026-12-06 09-00.cues.json" and first_hour[0] == "2026-12-06 09-00.mp3"
    )
    assert not list(remote.rglob("*.part"))
    # the extract is replaced in place on the next hourly run
    rx.run(ctx, state, now=NOW + 3700, local_now=LOCAL_NOW)
    assert [o["op"] for o in server_log(log)].count("rename") == len(renames) + 1


@needs_sftp
def test_end_to_end_failed_batch_reports_and_records_nothing(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00")
    remote = tmp_path / "vps"
    (remote / "inbox").mkdir(parents=True)
    wrapper, _log = fake_ssh(tmp_path, remote, fail_on="cues.json")
    ctx = context(tmp_path, folder, transport=rx.Transport(ssh_program=str(wrapper)))
    ctx.known_hosts.write_text(
        f"# rastatime {ctx.settings.host} {ctx.settings.port} {FINGERPRINT}\n", "utf-8"
    )
    state = run(ctx)
    assert state["ok"] is False and state["message"].startswith("2026-12-06 09-00: sftp:")
    assert ctx.ledger.rows == {}


@needs_sftp
def test_end_to_end_missing_inbox_fails(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00")
    remote = tmp_path / "vps"
    remote.mkdir()
    wrapper, _log = fake_ssh(tmp_path, remote)
    ctx = context(tmp_path, folder, transport=rx.Transport(ssh_program=str(wrapper)))
    ctx.known_hosts.write_text(
        f"# rastatime {ctx.settings.host} {ctx.settings.port} {FINGERPRINT}\n", "utf-8"
    )
    assert run(ctx)["ok"] is False and ctx.ledger.rows == {}


def test_transport_put_reports_stderr(tmp_path):
    def fake_run(cmd, **kw):
        assert Path(cmd[cmd.index("-b") + 1]).read_text(encoding="utf-8") == "put x y\n"
        return subprocess.CompletedProcess(
            cmd, 1, "", "Connection closed\nHost key verification failed.\n"
        )

    transport = rx.Transport(run=fake_run)
    with pytest.raises(rx.ExportError, match="Host key verification failed"):
        transport.put(settings(), tmp_path / "id", tmp_path / "kh", "put x y\n", 10)


def test_run_logs_a_problem_once_and_the_recovery(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00")
    messages = []
    ctx = context(tmp_path, folder, transport=FakeTransport(fail_on="09-00"), log=messages.append)
    state = run(ctx)
    state = rx.run(ctx, state, now=NOW + 60, local_now=LOCAL_NOW)
    assert [m for m in messages if m.startswith("ERROR")] == [f"ERROR {state['message']}"]
    ctx.transport.fail_on = ""
    rx.run(ctx, state, now=NOW + 120, local_now=LOCAL_NOW)
    assert messages[-1] == "working again"


# --- pictures (contract revision d, section 13) ----------------------------------------

PNG = b"\x89PNG\r\n\x1a\n" + b"\x00" * 40
JPG = b"\xff\xd8\xff\xe0" + b"\x01" * 40
WEBP = b"RIFF\x10\x00\x00\x00WEBPVP8 " + b"\x02" * 30


def pic(data: bytes) -> str:
    return rx.picture_name(data)


def test_image_kind_and_picture_name():
    assert rx.image_kind(PNG) == "png" and rx.image_kind(JPG) == "jpg"
    assert rx.image_kind(WEBP) == "webp" and rx.image_kind(b"GIF89a....") is None
    assert pic(PNG) == hashlib.sha256(PNG).hexdigest() + ".png"
    assert rx.IMAGE_NAME.match(pic(JPG)) and rx.IMAGE_NAME.match(pic(WEBP))
    assert pic(b"GIF89a" + b"\x00" * 10) is None and pic(b"") is None
    too_big = PNG + b"\x00" * rx.IMAGE_MAX_BYTES
    assert pic(too_big) is None and pic(PNG + b"\x00" * (rx.IMAGE_MAX_BYTES - len(PNG)))


def test_storage_path():
    assert rx.storage_path("imported/1/a.png", "D:/stor/") == Path("D:/stor/imported/1/a.png")
    assert rx.storage_path("/imported/1/a.png", "D:\\stor") == Path("D:/stor/imported/1/a.png")
    assert rx.storage_path("E:\\pics\\a.png", "D:/stor") == Path("E:/pics/a.png")
    assert rx.storage_path("", "D:/stor") is None and rx.storage_path(None, "D:/stor") is None


def test_logo_bytes():
    raw = base64.b64encode(PNG).decode()
    assert rx.logo_bytes(raw) == PNG and rx.logo_bytes("data:image/png;base64," + raw) == PNG
    assert rx.logo_bytes("") is None and rx.logo_bytes("not base64 !") is None


def test_picture_index_reads_a_file_again_only_when_it_changed(tmp_path, monkeypatch):
    path = tmp_path / "a.png"
    path.write_bytes(PNG)
    index = rx.PictureIndex()
    first = index.of_file(path)
    assert first.name == pic(PNG) and first.source == path
    reads = []
    original = Path.read_bytes

    def counting(self):
        reads.append(self)
        return original(self)

    monkeypatch.setattr(Path, "read_bytes", counting)
    assert index.of_file(path).name == first.name and reads == []
    path.write_bytes(JPG)
    os.utime(path, ns=(time.time_ns(), time.time_ns() + 10_000_000))
    assert index.of_file(path).name == pic(JPG) and len(reads) == 1
    monkeypatch.undo()
    (tmp_path / "b.gif").write_bytes(b"GIF89a" + b"\x00" * 10)
    assert index.of_file(tmp_path / "b.gif") is None and index.of_file(tmp_path / "none") is None
    assert index.of_file(None) is None and index.of_bytes(None) is None


def picture_rows(tmp_path: Path) -> dict:
    store = tmp_path / "stor"
    (store / "shows").mkdir(parents=True, exist_ok=True)
    (store / "art").mkdir(exist_ok=True)
    (store / "shows" / "4.png").write_bytes(PNG)
    (store / "art" / "cover1-512.jpg").write_bytes(JPG)
    (store / "art" / "cover2-512.jpg").write_bytes(b"BM not a picture")
    return {
        "shows": [
            {"id": 4, "name": "Morning", "image_path": "shows/4.png"},
            {"id": 5, "name": "Noon", "image_path": "shows/missing.png"},
            {"id": 6, "name": "Night", "image_path": None},
        ],
        "episodes": [],
        "history": [
            {
                "id": 1,
                "starts": datetime(2026, 12, 6, 8, 1),
                "file_id": 10,
                "artwork": "art/cover1",
            },
            {
                "id": 2,
                "starts": datetime(2026, 12, 6, 8, 2),
                "file_id": 11,
                "artwork": "art/cover1",
            },
            {
                "id": 3,
                "starts": datetime(2026, 12, 6, 8, 3),
                "file_id": 12,
                "artwork": "art/cover2",
            },
            {"id": 4, "starts": datetime(2026, 12, 6, 8, 4), "file_id": 13, "artwork": None},
            {
                "id": 5,
                "starts": datetime(2026, 12, 6, 8, 5),
                "file_id": None,
                "artwork": "art/cover1",
            },
        ],
        "logo": base64.b64encode(WEBP).decode(),
    }


def resolver(tmp_path: Path):
    root = str(tmp_path / "stor")
    return lambda value: rx.storage_path(value, root)


def test_name_pictures_by_the_two_switches(tmp_path):
    rows = picture_rows(tmp_path)
    index, resolve = rx.PictureIndex(), resolver(tmp_path)
    images, pictures = rx.name_pictures(rows, settings(), index, resolve)
    assert images == {"station": None, "shows": {}, "history": {}} and pictures == {}
    images, pictures = rx.name_pictures(rows, settings(show_images=True), index, resolve)
    assert images["station"] == pic(WEBP) and images["shows"] == {4: pic(PNG)}
    assert images["history"] == {} and set(pictures) == {pic(WEBP), pic(PNG)}
    assert pictures[pic(WEBP)].data == WEBP and pictures[pic(PNG)].source.name == "4.png"
    images, pictures = rx.name_pictures(rows, settings(track_covers=True), index, resolve)
    assert images["station"] is None and images["shows"] == {}
    assert images["history"] == {1: pic(JPG), 2: pic(JPG)} and set(pictures) == {pic(JPG)}


def test_extract_document_names_the_pictures():
    start = datetime(2026, 11, 29, tzinfo=TZ)
    now = datetime(2026, 12, 6, 11, 5, tzinfo=UTC)
    doc = rx.extract_document(
        station_name="Station",
        tz_name="Europe/Berlin",
        tz=TZ,
        window_start=start,
        generated=now,
        shows=[{"id": 4, "name": "Morning"}, {"id": 5, "name": "Noon"}],
        episodes=[],
        history=[
            {"id": 1, "starts": datetime(2026, 12, 6, 8, 1), "file_id": 10},
            {"id": 2, "starts": datetime(2026, 12, 6, 8, 4), "file_id": None},
        ],
        images={"station": "s.png", "shows": {4: "a.png"}, "history": {1: "c.jpg", 2: "x.jpg"}},
    )
    assert doc["station"]["image"] == "s.png"
    assert [s["image"] for s in doc["shows"]] == ["a.png", None]
    assert [h["image"] for h in doc["history"]] == ["c.jpg", None]


def picture_context(tmp_path: Path, folder: Path, **kw) -> rx.Context:
    rows = picture_rows(tmp_path)
    kw.setdefault("settings", settings(show_images=True, track_covers=True))
    ctx = context(tmp_path, folder, resolve=resolver(tmp_path), **kw)
    ctx.load_extract = lambda start, now: rows
    return ctx


def picture_puts(batch: str) -> list[str]:
    return [
        line.split('" "')[1].rstrip('"')
        for line in batch.splitlines()
        if line.startswith("put") and "/images/" in line
    ]


def test_run_sends_the_pictures_before_the_extract_and_once(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()
    ctx = picture_context(tmp_path, folder)
    state = run(ctx)
    batches = ctx.transport.batches
    assert state["ok"] is True and state["images_named"] == 3 and state["images_message"] == ""
    assert len(batches) == 2 and batches[0].startswith('-mkdir "inbox/images"\n')
    assert sorted(picture_puts(batches[0])) == sorted(
        f"inbox/images/{pic(d)}.part" for d in (PNG, JPG, WEBP)
    )
    assert f'rename "inbox/images/{pic(PNG)}.part" "inbox/images/{pic(PNG)}"' in batches[0]
    assert '"inbox/rastatime-export.json"' in batches[1] and "images" not in batches[1]
    stored = json.loads((ctx.known_hosts.with_name(rx.IMAGES_FILE)).read_text(encoding="utf-8"))
    assert stored == {
        "destination": ctx.settings.destination,
        "names": sorted([pic(PNG), pic(JPG), pic(WEBP)]),
    }
    batches.clear()
    later = rx.run(ctx, state, now=NOW + 3700, local_now=LOCAL_NOW)
    assert later["ok"] is True and len(batches) == 1 and "images" not in batches[0]


def test_run_sends_a_picture_again_when_it_comes_back(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()
    ctx = picture_context(tmp_path, folder)
    state = run(ctx)
    rows = ctx.load_extract(None, None)
    shows = rows["shows"]
    rows["shows"] = []  # the show paused: its picture leaves the extract
    ctx.transport.batches.clear()
    state = rx.run(ctx, state, now=NOW + 3700, local_now=LOCAL_NOW)
    assert state["images_named"] == 2 and len(ctx.transport.batches) == 1
    assert pic(PNG) not in rx.load_delivered(
        ctx.known_hosts.with_name(rx.IMAGES_FILE), ctx.settings.destination
    )
    rows["shows"] = shows
    ctx.transport.batches.clear()
    rx.run(ctx, state, now=NOW + 7400, local_now=LOCAL_NOW)
    assert picture_puts(ctx.transport.batches[0]) == [f"inbox/images/{pic(PNG)}.part"]


def test_run_new_target_sends_every_picture_again(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()
    ctx = picture_context(tmp_path, folder)
    state = run(ctx)
    ctx.settings = settings(show_images=True, track_covers=True, inbox="other")
    ctx.transport.batches.clear()
    rx.run(ctx, state, now=NOW + 60, local_now=LOCAL_NOW)
    assert len(picture_puts(ctx.transport.batches[0])) == 3


def test_run_a_failed_picture_session_does_not_stop_the_extract(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00")
    messages = []
    ctx = picture_context(
        tmp_path, folder, transport=FakeTransport(fail_on="inbox/images"), log=messages.append
    )
    state = run(ctx)
    assert state["ok"] is True and state["last_hour"] == "2026-12-06 09-00"
    assert state["images_message"].startswith("sftp:") and state["last_extract_at"]
    assert any('"inbox/rastatime-export.json"' in b for b in ctx.transport.batches)
    assert [m for m in messages if m.startswith("ERROR")] == [
        f"ERROR pictures: {state['images_message']}"
    ]
    assert not ctx.known_hosts.with_name(rx.IMAGES_FILE).exists()
    ctx.transport.fail_on = ""
    ctx.transport.batches.clear()
    again = rx.run(ctx, state, now=NOW + 3700, local_now=LOCAL_NOW)
    assert again["images_message"] == "" and len(picture_puts(ctx.transport.batches[0])) == 3


def test_deliver_pictures_in_several_sessions_and_skips_a_changed_file(tmp_path, monkeypatch):
    folder = tmp_path / "247"
    folder.mkdir()
    ctx = picture_context(tmp_path, folder)
    monkeypatch.setattr(rx, "IMAGE_BATCH_FILES", 2)
    images, pictures = rx.name_pictures(
        ctx.load_extract(None, None), ctx.settings, ctx.pictures, ctx.resolve
    )
    (tmp_path / "stor" / "shows" / "4.png").write_bytes(PNG + b"changed")
    on_server, error, sent = rx.deliver_pictures(ctx, pictures, set())
    assert error is None and sent == 2 and on_server == {pic(JPG), pic(WEBP)}
    assert len(ctx.transport.batches) == 1
    monkeypatch.setattr(rx, "IMAGE_BATCH_FILES", 1)
    ctx.transport.batches.clear()
    on_server, error, sent = rx.deliver_pictures(ctx, pictures, set())
    assert sent == 2 and len(ctx.transport.batches) == 2


def test_both_switches_off_send_no_picture_and_write_no_file(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()
    ctx = picture_context(tmp_path, folder, settings=settings())
    state = run(ctx)
    assert state["images_named"] == 0 and len(ctx.transport.batches) == 1
    assert not ctx.known_hosts.with_name(rx.IMAGES_FILE).exists()
    extract_batch = ctx.transport.batches[0]
    assert "images" not in extract_batch


@needs_sftp
def test_end_to_end_pictures_with_sftp_exe(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 09-00")
    remote = tmp_path / "vps"
    (remote / "inbox").mkdir(parents=True)
    wrapper, log = fake_ssh(tmp_path, remote)
    ctx = picture_context(tmp_path, folder, transport=rx.Transport(ssh_program=str(wrapper)))
    ctx.known_hosts.write_text(
        f"# rastatime {ctx.settings.host} {ctx.settings.port} {FINGERPRINT}\n", "utf-8"
    )
    state = run(ctx)
    assert state["ok"] is True and state["images_message"] == "", state
    images = remote / "inbox" / "images"
    assert sorted(p.name for p in images.iterdir()) == sorted(pic(d) for d in (PNG, JPG, WEBP))
    assert (images / pic(PNG)).read_bytes() == PNG
    extract = json.loads((remote / "inbox" / "rastatime-export.json").read_text(encoding="utf-8"))
    assert extract["station"]["image"] == pic(WEBP)
    assert {s["id"]: s["image"] for s in extract["shows"]} == {4: pic(PNG), 5: None, 6: None}
    ops = server_log(log)
    assert not [o for o in ops if o["op"] in ("violation", "unsupported")]
    assert not list(remote.rglob("*.part"))


# --- listening figures back from RASTAREWIND (contract revision e, section 14) -------


def stats_doc(**kw) -> dict:
    doc = {
        "format": "rastarewind-stats",
        "version": 1,
        "generated": "2026-12-10T23:03:00.000Z",
        "counted_until": "2026-12-10T23:03:00.000Z",
        "counted_since": "2026-11-12",
        "first_day": "2026-12-09",
        "last_day": "2026-12-10",
        "utc_offset": 60,
        "rules": {"play_gap_seconds": 1800, "play_min_seconds": 30, "other": "x"},
        "days": [
            {
                "day": "2026-12-09",
                "plays": 3,
                "seconds": 500,
                "mobile_plays": 1,
                "listeners": 2,
                "visitors": 4,
            },
            {"day": "2026-12-10", "plays": 2, "seconds": 300, "listeners": 1, "visitors": 1},
        ],
        "episodes": [
            {
                "day": "2026-12-09",
                "episode_id": 70,
                "show_id": 4,
                "starts": "2026-12-08T16:00:00.000Z",
                "plays": 3,
                "seconds": 500,
            },
            {
                "day": "2026-12-10",
                "episode_id": 71,
                "show_id": 4,
                "starts": "2026-12-10T08:00:00+01:00",
                "plays": 1,
                "seconds": 100,
            },
            {
                "day": "2026-12-10",
                "episode_id": 71,
                "show_id": 4,
                "starts": "2026-12-10T07:00:00Z",
                "plays": 1,
                "seconds": 200,
            },
        ],
        "hours": [0] * 23 + [5],
        "future_key": {"ignored": True},
    }
    doc.update(kw)
    return doc


def raw(doc: dict) -> bytes:
    return json.dumps(doc).encode("utf-8")


def test_parse_stats_normalises_the_file():
    parsed = rx.parse_stats(raw(stats_doc()))
    assert parsed["first_day"] == date(2026, 12, 9) and parsed["last_day"] == date(2026, 12, 10)
    assert parsed["days"][0] == {
        "day": date(2026, 12, 9),
        "plays": 3,
        "seconds": 500,
        "mobile_plays": 1,
        "listeners": 2,
        "visitors": 4,
    }
    assert parsed["days"][1]["mobile_plays"] == 0  # a missing count is 0
    second = parsed["episodes"][1]
    assert (second["plays"], second["seconds"]) == (2, 300)  # a repeated entry is added up
    assert second["starts"] == datetime(2026, 12, 10, 7, 0, tzinfo=UTC)
    info = parsed["info"]
    assert info["generated"] == "2026-12-10T23:03:00Z" and info["counted_since"] == "2026-11-12"
    assert info["rules"] == {"play_gap_seconds": 1800, "play_min_seconds": 30}
    assert info["hours"][23] == 5 and info["utc_offset"] == 60


@pytest.mark.parametrize(
    "change, reason",
    [
        ({"format": "other"}, "format"),
        ({"version": 2}, "version 2"),
        ({"version": True}, "version"),
        ({"first_day": "2026-12-11"}, "out of order"),
        ({"generated": "2026-12-10T23:03:00"}, "no time zone"),
        ({"days": [{"day": "2026-12-08", "plays": 1}]}, "outside"),
        ({"days": [{"day": "2026-12-09", "plays": -1}]}, "plays is no count"),
        ({"days": [{"day": "2026-12-09", "plays": True}]}, "plays is no count"),
        ({"days": [{"day": "2026-12-09", "seconds": 1.5}]}, "seconds is no count"),
        ({"episodes": [{"day": "2026-12-09", "show_id": 4, "starts": "x"}]}, "episode_id"),
        (
            {"episodes": [{"day": "2026-12-09", "episode_id": 1, "show_id": 4, "starts": "x"}]},
            "no instant",
        ),
    ],
)
def test_parse_stats_refuses(change, reason):
    with pytest.raises(ValueError, match=reason):
        rx.parse_stats(raw(stats_doc(**change)))


def test_parse_stats_refuses_no_json_and_tolerates_odd_extras():
    with pytest.raises(ValueError, match="no JSON"):
        rx.parse_stats(b"{not json")
    with pytest.raises(ValueError, match="format"):
        rx.parse_stats(b"[1, 2]")
    info = rx.parse_stats(raw(stats_doc(hours=[1, 2], counted_since="soon", rules=None)))["info"]
    assert info["hours"] is None and info["counted_since"] is None and info["rules"] == {}


def test_stats_due_every_15_minutes():
    assert rx.stats_due({}, NOW) and rx.stats_due({"stats_checked_at": "garbage"}, NOW)
    state = {"stats_checked_at": rx.utc_iso(NOW)}
    assert not rx.stats_due(state, NOW + 600) and rx.stats_due(state, NOW + 900)


class StatsTransport(FakeTransport):
    """A fake that answers ``-get`` with what ``remote`` holds."""

    def __init__(self, remote: dict[str, bytes] | None = None, **kw):
        super().__init__(**kw)
        self.remote = remote or {}

    def put(self, settings, key, known_hosts, batch, total):
        super().put(settings, key, known_hosts, batch, total)
        for line in batch.splitlines():
            if line.startswith("-get "):
                source, target = line[5:].strip('"').split('" "')
                if source in self.remote:
                    Path(target).write_bytes(self.remote[source])


def stats_context(tmp_path: Path, folder: Path, remote=None, **kw):
    saved: list[tuple] = []

    def save(parsed, message):
        saved.append((parsed, message))
        return message

    kw.setdefault("settings", settings(stats=True))
    ctx = context(tmp_path, folder, transport=StatsTransport(remote), save_stats=save, **kw)
    return ctx, saved


def test_run_fetches_the_figures_in_the_extract_session(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()
    ctx, saved = stats_context(
        tmp_path, folder, remote={"inbox/outbox/stats.json": raw(stats_doc())}
    )
    state = run(ctx)
    assert state["ok"] is True and state["stats_message"] == "" and state["stats_checked_at"]
    (batch,) = ctx.transport.batches
    lines = batch.splitlines()
    assert lines[-1].startswith('-get "inbox/outbox/stats.json" "') and "rename" in lines[-2]
    parsed, message = saved[0]
    assert message == "" and parsed["days"][0]["plays"] == 3
    # 10 minutes later an hour is delivered: the extract goes, the figures wait
    make_hour(folder, "2026-12-06 09-00")
    ctx.transport.batches.clear()
    again = rx.run(ctx, state, now=NOW + 600, local_now=LOCAL_NOW)
    assert again["ok"] is True and len(saved) == 1
    assert not any("-get" in b for b in ctx.transport.batches)
    rx.run(ctx, again, now=NOW + 4300, local_now=LOCAL_NOW)  # the next hourly extract
    assert len(saved) == 2


def test_run_without_the_switch_or_the_storage_fetches_nothing(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()
    ctx, saved = stats_context(tmp_path, folder, settings=settings())
    state = run(ctx)
    assert saved == [] and "-get" not in ctx.transport.batches[0]
    assert state["stats_checked_at"] is None
    plain = context(tmp_path, folder, settings=settings(stats=True))
    run(plain)
    assert "-get" not in plain.transport.batches[0]


def test_run_missing_or_bad_file_keeps_the_delivery_ok(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()
    messages = []
    ctx, saved = stats_context(tmp_path, folder, log=messages.append)
    state = run(ctx)
    assert state["ok"] is True and state["stats_message"] == "no outbox/stats.json on the server"
    assert saved == [(None, "no outbox/stats.json on the server")]
    assert messages == ["listening figures: no outbox/stats.json on the server"]
    ctx.transport.remote["inbox/outbox/stats.json"] = raw(stats_doc(version=2))
    later = rx.run(ctx, state, now=NOW + 3700, local_now=LOCAL_NOW)
    assert later["ok"] is True and later["stats_message"].startswith(
        "outbox/stats.json not taken: version 2"
    )
    assert saved[-1][0] is None


def test_run_a_storage_failure_keeps_the_delivery_ok(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()

    def broken(parsed, message):
        raise RuntimeError("database gone")

    ctx = context(
        tmp_path,
        folder,
        transport=StatsTransport({"inbox/outbox/stats.json": raw(stats_doc())}),
        settings=settings(stats=True),
        save_stats=broken,
    )
    state = run(ctx)
    assert state["ok"] is True
    assert state["stats_message"] == "the figures could not be stored: database gone"


@needs_sftp
def test_end_to_end_stats_get_with_sftp_exe(tmp_path):
    folder = tmp_path / "247"
    folder.mkdir()
    remote = tmp_path / "vps"
    (remote / "inbox").mkdir(parents=True)
    wrapper, log = fake_ssh(tmp_path, remote)
    saved = []
    ctx = context(
        tmp_path,
        folder,
        transport=rx.Transport(ssh_program=str(wrapper)),
        settings=settings(stats=True),
        save_stats=lambda parsed, message: saved.append((parsed, message)) or message,
    )
    ctx.known_hosts.write_text(
        f"# rastatime {ctx.settings.host} {ctx.settings.port} {FINGERPRINT}\n", "utf-8"
    )
    # no outbox yet: the leading minus keeps the session (and the extract) OK
    state = run(ctx)
    assert state["ok"] is True, state["message"]
    assert state["stats_message"] == "no outbox/stats.json on the server"
    assert (remote / "inbox" / "rastatime-export.json").is_file()
    (remote / "inbox" / "outbox").mkdir()
    (remote / "inbox" / "outbox" / "stats.json").write_bytes(raw(stats_doc()))
    later = rx.run(ctx, state, now=NOW + 3700, local_now=LOCAL_NOW)
    assert later["ok"] is True and later["stats_message"] == ""
    assert saved[-1][0]["info"]["generated"] == "2026-12-10T23:03:00Z"
    ops = server_log(log)
    assert not [o for o in ops if o["op"] in ("violation", "unsupported")]
    assert sorted(p.name for p in (remote / "inbox" / "outbox").iterdir()) == ["stats.json"]


# --- pieces of 60 / 30 / 15 / 10 minutes (§23.170, contract revision g) -----------------

#: 15-minute pieces from 2026-12-06 10:00 Berlin on (09:00 UTC)
PLAN_15 = (rs.Change(int(utc(2026, 12, 6, 9).timestamp()), 15),)


def test_piece_names_are_found_and_grouped(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 11-30")
    make_hour(folder, "2026-12-06 11-45", parts=2)
    make_hour(folder, "2026-12-06 12-00")  # running at 12:05
    held: set[str] = set()
    groups = rx.find_hours(
        folder,
        date(2026, 11, 29),
        LOCAL_NOW,
        1e12,
        lambda p: False,
        15,
        lambda name, wall: rx._hour_finished_default(name, wall, PLAN_15),
        held=held,
    )
    assert [g.stamp for g in groups] == ["2026-12-06 11-30", "2026-12-06 11-45"]
    assert [p.name for p in groups[1].audio] == ["2026-12-06 11-45.mp3", "2026-12-06 11-45.2.mp3"]
    assert held == {"2026-12-06 12-00"}


def test_piece_bounds_follow_the_plan():
    assert rx.hour_bounds("2026-12-06 10-15", TZ, PLAN_15) == (
        utc(2026, 12, 6, 9, 15),
        utc(2026, 12, 6, 9, 30),
    )
    # before the change: an hour
    assert rx.hour_bounds("2026-12-06 09-00", TZ, PLAN_15)[1] == utc(2026, 12, 6, 9)
    done = ["2026-12-06 11-30", "2026-12-06 11-45"]
    generated = utc(2026, 12, 6, 11, 5)
    assert rx.delivered_until(done, [], TZ, generated, PLAN_15) == utc(2026, 12, 6, 11)
    assert rx.delivered_until(done, ["2026-12-06 12-00"], TZ, generated, PLAN_15) == utc(
        2026, 12, 6, 11
    )


def test_meta_names_its_piece(tmp_path):
    piece = tmp_path / "2026-12-06 10-15.2.mp3"
    piece.write_bytes(b"x")
    meta = rx.build_meta(piece, TZ, PLAN_15)
    assert meta["segment_start"] == "2026-12-06T10:15:00.000+01:00"
    assert meta["segment_minutes"] == 15
    hour = tmp_path / "2026-12-06 08-00.mp3"
    hour.write_bytes(b"x")
    meta = rx.build_meta(hour, TZ)
    assert (meta["segment_start"], meta["segment_minutes"]) == ("2026-12-06T08:00:00.000+01:00", 60)
    other = tmp_path / "notes.mp3"
    other.write_bytes(b"x")
    assert "segment_start" not in rx.build_meta(other, TZ)


def test_filter_cues_keeps_the_piece_length():
    out = rx.filter_cues({"version": 1, "segment_minutes": 15, "marks": []})
    assert out["segment_minutes"] == 15


def test_run_delivers_pieces_and_says_until_their_end(tmp_path):
    folder = tmp_path / "247"
    make_hour(folder, "2026-12-06 11-30")
    make_hour(folder, "2026-12-06 11-45", cues=False)
    make_hour(folder, "2026-12-06 12-00")  # running at 12:05
    ctx = context(tmp_path, folder, transport=ExtractTransport())
    ctx = dataclasses.replace(ctx, hour_finished=None, plan=PLAN_15)
    state = run(ctx)
    assert state["ok"] is True and state["delivered_total"] == 2
    assert state["last_hour"] == "2026-12-06 11-45"
    (extract,) = ctx.transport.extracts
    assert extract["delivered_until"] == "2026-12-06T12:00:00.000+01:00"
    meta_puts = [b for b in ctx.transport.batches if "11-45.mp3.meta.json.part" in b]
    assert len(meta_puts) == 1


# --- the days ahead (contract revision h, section 15, §23.181) ---------------------


def ahead_rows(end: datetime | None = None) -> dict:
    return {
        "end": end or datetime(2027, 1, 6, tzinfo=TZ),
        "episodes": [
            {
                "id": 80,
                "show_id": 4,
                "starts": datetime(2026, 12, 6, 17, 0),
                "ends": datetime(2026, 12, 6, 18, 0),
                "description": " ",
            },
            {
                "id": 81,
                "show_id": 9,
                "starts": datetime(2027, 1, 5, 22, 0),
                "ends": datetime(2027, 1, 6, 1, 0),
                "description": "Guest",
            },
        ],
        "shows": [{"id": 4, "name": "Morning"}, {"id": 9, "name": "Late"}],
    }


@pytest.mark.parametrize(
    ("raw", "days"), [(None, 0), ("", 0), ("0", 0), ("30", 30), ("500", 60), ("-3", 0), ("x", 0)]
)
def test_upcoming_days_from_prefs(raw, days):
    assert rx.settings_from({"upcoming_days": raw}).upcoming_days == days


def test_upcoming_end_mirrors_the_window():
    assert rx.rfc3339(rx.upcoming_end(date(2026, 12, 22), 30, TZ), TZ) == (
        "2027-01-22T00:00:00.000+01:00"
    )
    # a clock change within the days ahead: the offset of the day itself
    assert rx.rfc3339(rx.upcoming_end(date(2027, 3, 20), 14, TZ), TZ) == (
        "2027-04-04T00:00:00.000+02:00"
    )


def test_ahead_until_stops_where_the_calendar_ends():
    now = datetime(2026, 12, 22, 17, 5, tzinfo=UTC)
    end = datetime(2027, 1, 22, tzinfo=TZ)
    assert rx.ahead_until(end, now, "2028-01-09 23:00:00") == end
    assert rx.ahead_until(end, now, "2026-12-25 23:00:00") == datetime(2026, 12, 25, 23, tzinfo=UTC)
    for nothing in (None, "", "garbage", "2026-12-22 17:05:00", "2026-12-01 00:00:00"):
        assert rx.ahead_until(end, now, nothing) is None


def test_with_shows_ahead_adds_only_the_missing_shows():
    rows = {"shows": [{"id": 4, "name": "Morning", "genre": "Pop"}], "episodes": []}
    merged = rx.with_shows_ahead(rows, ahead_rows())
    assert [s["id"] for s in merged["shows"]] == [4, 9] and merged["shows"][0]["genre"] == "Pop"
    assert len(rows["shows"]) == 1 and rx.with_shows_ahead(rows, None) is rows


@pytest.mark.parametrize(
    ("columns", "expected"),
    [
        (
            {"type_code": "repeat", "type_name": "Repeat"},
            {"code": "repeat", "name": "Repeat"},
        ),
        ({"type_code": None, "type_name": None}, None),
        ({}, None),
        ({"type_code": " ", "type_name": "\t\r\n"}, None),
        # one word alone is a type as well
        ({"type_code": "live", "type_name": ""}, {"code": "live"}),
        # one line, no control characters, at most 64 characters
        (
            {"type_code": "x", "type_name": " Partner\r\n show\x07\x9f "},
            {"code": "x", "name": "Partner show"},
        ),
        ({"type_code": "x", "type_name": "é" * 70}, {"code": "x", "name": "é" * 64}),
        ({"type_code": "x", "type_name": "a" * 63 + " bc"}, {"code": "x", "name": "a" * 63}),
    ],
)
def test_show_type(columns, expected):
    assert rx.show_type({"id": 1, "name": "Show A", **columns}) == expected


def test_run_every_show_carries_its_type(tmp_path, monkeypatch):
    """Shows of the window and shows that are only ahead; two of the same name stay apart."""
    folder = tmp_path / "247"
    folder.mkdir()
    ahead = ahead_rows()
    ahead["shows"] = [
        {"id": 4, "name": "Morning", "type_code": "live", "type_name": "Live"},
        {"id": 9, "name": "Morning", "type_code": "repeat", "type_name": "Repeat"},
        {"id": 11, "name": "Night", "type_code": None, "type_name": None},
    ]
    rows = {
        "shows": [{"id": 4, "name": "Morning", "type_code": "live", "type_name": "Live"}],
        "episodes": [],
        "history": [],
    }
    ctx = context(
        tmp_path,
        folder,
        settings=settings(upcoming_days=30),
        load_ahead=lambda now, end: ahead,
    )
    ctx.load_extract = lambda start, now: rows
    sent = sent_extract(ctx, monkeypatch)
    assert run(ctx)["ok"] is True
    assert sent[0]["schema_version"] == 1
    assert [(s["id"], s["name"], s["type"]) for s in sent[0]["shows"]] == [
        (4, "Morning", {"code": "live", "name": "Live"}),
        (9, "Morning", {"code": "repeat", "name": "Repeat"}),
        (11, "Night", None),
    ]


def test_extract_document_lists_the_planned_episodes():
    def document(ahead, episodes=()):
        return rx.extract_document(
            station_name="Station",
            tz_name="Europe/Berlin",
            tz=TZ,
            window_start=datetime(2026, 11, 29, tzinfo=TZ),
            generated=datetime(2026, 12, 6, 11, 5, tzinfo=UTC),
            shows=[],
            episodes=episodes,
            history=[],
            ahead=ahead,
        )

    assert "upcoming" not in document(None)
    doc = document(ahead_rows())
    assert doc["schema_version"] == 1
    assert doc["upcoming"]["end"] == "2027-01-06T00:00:00.000+01:00"
    assert doc["upcoming"]["episodes"] == [
        {
            "id": 80,
            "show_id": 4,
            "starts": "2026-12-06T18:00:00.000+01:00",
            "ends": "2026-12-06T19:00:00.000+01:00",
            "description": None,
        },
        {
            "id": 81,
            "show_id": 9,
            "starts": "2027-01-05T23:00:00.000+01:00",
            "ends": "2027-01-06T02:00:00.000+01:00",
            "description": "Guest",
        },
    ]
    # nothing planned is an empty list, not a missing key
    assert document({**ahead_rows(), "episodes": []})["upcoming"]["episodes"] == []
    # an episode is in one list only
    begun = {**ahead_rows()["episodes"][0]}
    both = document(ahead_rows(), [begun])
    assert [e["id"] for e in both["episodes"]] == [80]
    assert [e["id"] for e in both["upcoming"]["episodes"]] == [81]


def test_planned_episodes_carry_the_offset_of_their_own_day():
    entry = {"id": 1, "show_id": 4, "description": None}
    before = {"starts": datetime(2027, 3, 27, 7, 0), "ends": datetime(2027, 3, 27, 8, 0)}
    after = {"starts": datetime(2027, 3, 28, 6, 0), "ends": datetime(2027, 3, 28, 7, 0)}
    assert rx._episode_entry({**entry, **before}, TZ)["starts"] == "2027-03-27T08:00:00.000+01:00"
    assert rx._episode_entry({**entry, **after}, TZ)["starts"] == "2027-03-28T08:00:00.000+02:00"


def sent_extract(ctx: rx.Context, monkeypatch) -> list[dict]:
    sent: list[dict] = []
    real = rx.deliver_extract

    def spy(c, document, fetch_stats=False):
        sent.append(document)
        return real(c, document, fetch_stats=fetch_stats)

    monkeypatch.setattr(rx, "deliver_extract", spy)
    return sent


def test_run_lists_the_days_ahead_only_when_set(tmp_path, monkeypatch):
    folder = tmp_path / "247"
    folder.mkdir()
    asked = []

    def load(now, end):
        asked.append((now, end))
        return ahead_rows(end)

    ctx = context(tmp_path, folder, settings=settings(upcoming_days=0), load_ahead=load)
    sent = sent_extract(ctx, monkeypatch)
    state = run(ctx)
    assert state["ok"] is True and asked == [] and "upcoming" not in sent[0]
    assert state["upcoming_episodes"] is None and state["upcoming_end"] is None

    ctx = context(tmp_path, folder, settings=settings(upcoming_days=30), load_ahead=load)
    state = run(ctx)
    assert state["ok"] is True and len(asked) == 1
    assert asked[0][1] == datetime(2027, 1, 6, tzinfo=TZ)  # LOCAL_NOW + 31 days, 00:00
    assert rx.rfc3339(asked[0][0], TZ) == sent[1]["generated"] == sent[1]["window"]["end"]
    assert [e["id"] for e in sent[1]["upcoming"]["episodes"]] == [80, 81]
    assert [s["id"] for s in sent[1]["shows"]] == [4, 9]
    assert state["upcoming_episodes"] == 2 and state["upcoming_end"] == "2027-01-05T23:00:00Z"
    # switched off again: the key is gone from the next extract
    ctx = context(tmp_path, folder, load_ahead=load)
    state = rx.run(ctx, state, now=NOW + 3700, local_now=LOCAL_NOW)
    assert "upcoming" not in sent[2] and state["upcoming_episodes"] is None


def test_run_an_empty_calendar_leaves_the_list_out(tmp_path, monkeypatch):
    folder = tmp_path / "247"
    folder.mkdir()
    log: list[str] = []
    ctx = context(
        tmp_path,
        folder,
        settings=settings(upcoming_days=30),
        load_ahead=lambda now, end: None,
        log=log.append,
    )
    sent = sent_extract(ctx, monkeypatch)
    state = run(ctx)
    assert state["ok"] is True and "upcoming" not in sent[0]
    assert state["upcoming_episodes"] is None and any("calendar" in m for m in log)


def test_run_sends_the_picture_of_a_show_that_is_only_ahead(tmp_path, monkeypatch):
    folder = tmp_path / "247"
    folder.mkdir()
    rows = picture_rows(tmp_path)
    extra = {**rows["shows"][0], "id": 9, "name": "Late"}
    ctx = picture_context(
        tmp_path,
        folder,
        settings=settings(show_images=True, upcoming_days=30),
        load_ahead=lambda now, end: {**ahead_rows(end), "shows": [extra]},
    )
    sent = sent_extract(ctx, monkeypatch)
    state = run(ctx)
    assert state["ok"] is True
    assert {s["id"]: s["image"] for s in sent[0]["shows"]}[9] == pic(PNG)
