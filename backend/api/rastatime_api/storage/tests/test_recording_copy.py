"""RASTATIME 2026-11-14 - copy finished show recordings to a second folder."""

import os
import sys
import time

import pytest

from .. import recording_copy as rc

NOW = 1_800_000_000.0
SINCE = NOW - 3600
BIG = b"x" * (rc.MIN_BYTES + 10)


def _recording(folder, name, age=600.0, data=BIG, day="2026-11-14"):
    """A file in ``<folder>/<day>/`` whose last write lies ``age`` s before NOW."""
    day_dir = folder / day
    day_dir.mkdir(parents=True, exist_ok=True)
    path = day_dir / name
    path.write_bytes(data)
    os.utime(path, (NOW - age, NOW - age))
    return path


def _run(source, target, state=None, **kwargs):
    kwargs.setdefault("locked", lambda _path: False)
    return rc.run(str(source), str(target), SINCE, state or rc.empty_state(), now=NOW, **kwargs)


@pytest.fixture
def folders(tmp_path):
    source, target = tmp_path / "shows", tmp_path / "pickup"
    source.mkdir()
    target.mkdir()
    return source, target


def test_copies_a_finished_recording_flat_and_keeps_its_name(folders):
    source, target = folders
    _recording(source, "2026-11-14 08-15-00 - Morning Live.mp3")
    lines = []
    state = _run(source, target, log=lines.append)
    copied = target / "2026-11-14 08-15-00 - Morning Live.mp3"
    assert copied.read_bytes() == BIG
    assert not list(target.glob("*.part"))
    assert [p.name for p in target.iterdir()] == [copied.name]  # no day folder
    assert state["ok"] is True and state["message"] == ""
    assert state["last_file"] == copied.name and state["copied_total"] == 1
    assert "2026-11-14/2026-11-14 08-15-00 - Morning Live.mp3" in state["ledger"]
    assert lines == [f"copied {copied.name} ({len(BIG)} bytes)"]
    assert int(copied.stat().st_mtime) == int(NOW - 600)  # the recording's own time


def test_leaves_out_what_is_old_tiny_fresh_foreign_or_still_open(folders):
    source, target = folders
    _recording(source, "old.mp3", age=7200)  # finished before the switch-on
    _recording(source, "tiny.mp3", data=b"x" * 100)  # sentinel / aborted
    _recording(source, "fresh.mp3", age=rc.SETTLE_SECONDS - 5)  # may still be flushed
    _recording(source, "notes.txt")  # no audio
    _recording(source, "running.mp3")
    state = _run(source, target, locked=lambda path: path.name == "running.mp3")
    assert list(target.iterdir()) == []
    assert state["ok"] is True and state["ledger"] == {} and state["copied_total"] == 0


def test_a_recording_is_copied_once_even_when_it_was_taken_away(folders):
    source, target = folders
    _recording(source, "show.mp3")
    state = _run(source, target)
    (target / "show.mp3").unlink()  # the show maker moved it to their own folder
    again = _run(source, target, state)
    assert list(target.iterdir()) == []
    assert again["copied_total"] == 1 and again["last_file"] == "show.mp3"


def test_never_overwrites_a_different_file_of_the_same_name(folders):
    source, target = folders
    _recording(source, "show.mp3")
    (target / "show.mp3").write_bytes(b"someone else's file")
    state = _run(source, target)
    assert (target / "show.mp3").read_bytes() == b"someone else's file"
    assert (target / "show (2).mp3").read_bytes() == BIG
    assert state["last_file"] == "show (2).mp3"


def test_same_name_and_size_at_the_target_counts_as_copied(folders):
    source, target = folders
    _recording(source, "show.mp3")
    (target / "show.mp3").write_bytes(BIG)
    before = (target / "show.mp3").stat().st_mtime
    lines = []
    state = _run(source, target, log=lines.append)
    assert (target / "show.mp3").stat().st_mtime == before  # untouched
    assert "2026-11-14/show.mp3" in state["ledger"]
    assert lines == ["already at the target, not copied again: show.mp3"]


def test_unreachable_target_reports_and_copies_nothing(folders, tmp_path):
    source, _target = folders
    _recording(source, "show.mp3")
    lines = []
    state = rc.run(
        str(source), str(tmp_path / "gone"), SINCE, rc.empty_state(), now=NOW, log=lines.append
    )
    assert state["ok"] is False and "target folder not reachable" in state["message"]
    assert state["ledger"] == {} and state["last_run"] == rc.utc_iso(NOW)
    assert lines and lines[0].startswith("ERROR target folder not reachable")
    # the next run with the target back copies it
    assert _run(source, folders[1], state)["copied_total"] == 1


def test_missing_source_reports(folders, tmp_path):
    state = rc.run(str(tmp_path / "nope"), str(folders[1]), SINCE, rc.empty_state(), now=NOW)
    assert state["ok"] is False and "recording folder not reachable" in state["message"]
    state = rc.run(None, str(folders[1]), SINCE, rc.empty_state(), now=NOW)
    assert "(not set)" in state["message"]


def test_a_failed_copy_stops_the_run_and_is_retried(folders, monkeypatch):
    source, target = folders
    _recording(source, "a.mp3", age=900)
    _recording(source, "b.mp3", age=600)
    real = rc.copy_one

    def failing(path, target_dir):
        if path.name == "a.mp3":
            raise OSError("network name no longer available")
        return real(path, target_dir)

    monkeypatch.setattr(rc, "copy_one", failing)
    state = _run(source, target)
    assert state["ok"] is False and state["message"].startswith("a.mp3: network name")
    assert state["pending"] == 2 and state["ledger"] == {}
    monkeypatch.setattr(rc, "copy_one", real)
    state = _run(source, target, state)
    assert state["ok"] is True and state["copied_total"] == 2
    assert sorted(p.name for p in target.iterdir()) == ["a.mp3", "b.mp3"]


def test_a_leftover_part_file_is_replaced_and_a_short_copy_is_refused(folders, monkeypatch):
    source, target = folders
    _recording(source, "show.mp3")
    (target / "show.mp3.part").write_bytes(b"half")
    _run(source, target)
    assert (target / "show.mp3").read_bytes() == BIG
    assert not (target / "show.mp3.part").exists()

    _recording(source, "cut.mp3")
    monkeypatch.setattr(rc.shutil, "copyfileobj", lambda src, dst, _n: dst.write(b"short"))
    state = _run(source, target)
    assert state["ok"] is False and "copied 5 of" in state["message"]
    assert not (target / "cut.mp3").exists() and not (target / "cut.mp3.part").exists()


def test_ledger_forgets_recordings_that_left_the_recording_folder(folders):
    source, target = folders
    path = _recording(source, "show.mp3")
    state = _run(source, target)
    path.unlink()  # retention removed the recording
    assert _run(source, target, state)["ledger"] == {}


def test_oldest_first_and_state_survives_json(folders):
    source, target = folders
    _recording(source, "second.mp3", age=300)
    _recording(source, "first.mp3", age=900)
    lines = []
    state = _run(source, target, log=lines.append)
    assert [line.split()[1] for line in lines] == ["first.mp3", "second.mp3"]
    loaded = rc.load_state(rc.json.dumps(state))
    assert loaded == state
    assert rc.load_state("not json") == rc.empty_state()
    assert rc.load_state(None)["ledger"] == {}


def test_parse_utc_and_utc_iso_round_trip():
    assert rc.utc_iso(0) == "1970-01-01T00:00:00Z"
    assert rc.parse_utc("1970-01-01T00:00:10Z") == 10.0
    assert rc.parse_utc("1970-01-01T01:00:00+01:00") == 0.0
    assert rc.parse_utc("1970-01-01T00:00:10") == 10.0  # no zone = UTC
    assert rc.parse_utc("") is None and rc.parse_utc("yesterday") is None
    assert rc.parse_utc(rc.utc_iso(NOW)) == NOW


@pytest.mark.skipif(sys.platform != "win32", reason="the open-file test is a Windows share mode")
def test_is_locked_sees_a_file_another_handle_has_open(tmp_path):
    path = tmp_path / "running.mp3"
    path.write_bytes(BIG)
    assert rc.is_locked(path) is False
    with open(path, "ab"):  # a writer, like the running recording
        assert rc.is_locked(path) is True
    with open(path, "rb"):  # a reader (library import, virus scanner) does not count
        assert rc.is_locked(path) is False
    assert rc.is_locked(path) is False
    assert rc.is_locked(tmp_path / "missing.mp3") is True  # cannot be opened: not ours to copy


def test_find_candidates_uses_the_real_clock_by_default(folders):
    source, _target = folders
    path = _recording(source, "show.mp3")
    os.utime(path, (time.time() - 60, time.time() - 60))
    found = rc.find_candidates(source, time.time() - 3600, {}, time.time(), lambda _p: False)
    assert found == [path]


# ---------------------------------------------------------------------------
# 2026-12-06 (§23.150) - verified copy, 24/7 hours, deleting the original
# ---------------------------------------------------------------------------

#: the 24/7 tests run at 10:05 local time on the recordings' day
LOCAL_NOW = rc.datetime(2026, 11, 14, 10, 5)


def _hourly(source, target, state=None, **kwargs):
    kwargs.setdefault("local_now", LOCAL_NOW)
    return _run(source, target, state, hourly=True, **kwargs)


def test_ledger_entry_records_a_verified_checksum(folders):
    source, target = folders
    path = _recording(source, "show.mp3")
    state = _run(source, target)
    entry = state["ledger"]["2026-11-14/show.mp3"]
    assert entry["verified"] is True and entry["size"] == len(BIG)
    assert entry["sha256"] == rc.sha256_of(path) == rc.sha256_of(target / "show.mp3")
    assert entry["mtime"] == path.stat().st_mtime


def test_same_name_and_size_but_other_content_gets_a_new_name(folders):
    source, target = folders
    _recording(source, "show.mp3")
    other = b"y" * len(BIG)
    (target / "show.mp3").write_bytes(other)
    state = _run(source, target)
    assert (target / "show.mp3").read_bytes() == other
    assert (target / "show (2).mp3").read_bytes() == BIG
    assert state["last_file"] == "show (2).mp3"


def test_a_copy_that_reads_back_different_is_refused(folders, monkeypatch):
    source, target = folders
    _recording(source, "show.mp3")
    real = rc.sha256_of
    monkeypatch.setattr(
        rc, "sha256_of", lambda path: "0" * 64 if path.name.endswith(".part") else real(path)
    )
    state = _run(source, target)
    assert state["ok"] is False and "reads back different" in state["message"]
    assert list(target.iterdir()) == [] and state["ledger"] == {}


def test_hour_names_and_their_end():
    assert rc.hour_end("2026-11-14 09-00.mp3") == rc.datetime(2026, 11, 14, 10, 0)
    assert rc.hour_end("2026-11-14 23-00.2.mp3") == rc.datetime(2026, 11, 15, 0, 0)
    assert rc.hour_end("2026-11-14 09-00.cues.json") == rc.datetime(2026, 11, 14, 10, 0)
    assert rc.hour_end("2026-11-14 09-00-00 - Show.mp3") is None
    assert rc.hour_end("2026-11-14 09-00.wav") is None
    assert rc.hour_end("2026-02-30 09-00.mp3") is None
    assert rc.hour_finished("2026-11-14 09-00.mp3", rc.datetime(2026, 11, 14, 10, 1, 31))
    assert not rc.hour_finished("2026-11-14 09-00.mp3", rc.datetime(2026, 11, 14, 10, 1, 0))
    assert not rc.hour_finished("notes.mp3", LOCAL_NOW)


def test_hourly_copies_finished_hours_with_their_sidecar_into_the_day_folder(folders):
    source, target = folders
    _recording(source, "2026-11-14 08-00.mp3", age=3000)
    _recording(source, "2026-11-14 08-00.cues.json", age=3000, data=b'{"marks": []}')
    _recording(source, "2026-11-14 09-00.mp3", age=400)
    _recording(source, "2026-11-14 09-00.2.mp3", age=300)
    _recording(source, "2026-11-14 09-00.cues.json", age=500, data=b'{"marks": [1]}')
    _recording(source, "2026-11-14 10-00.mp3", age=20)  # the running hour
    _recording(source, "2026-11-14 10-00.cues.json", age=30, data=b"{}")
    _recording(source, "2026-11-14 09-00.cues.json.tmp", age=400)  # writer's temp file
    lines = []
    state = _hourly(source, target, log=lines.append)
    day = target / "2026-11-14"
    assert sorted(p.name for p in target.iterdir()) == ["2026-11-14"]
    assert sorted(p.name for p in day.iterdir()) == [
        "2026-11-14 08-00.cues.json",
        "2026-11-14 08-00.mp3",
        "2026-11-14 09-00.2.mp3",
        "2026-11-14 09-00.cues.json",
        "2026-11-14 09-00.mp3",
    ]
    assert (day / "2026-11-14 09-00.cues.json").read_bytes() == b'{"marks": [1]}'
    assert state["ok"] is True and state["copied_total"] == 5
    # the sidecar of an hour after its audio
    assert lines.index(f"copied 2026-11-14 08-00.mp3 ({len(BIG)} bytes)") < lines.index(
        "copied 2026-11-14 08-00.cues.json (13 bytes)"
    )


def test_hourly_goes_hour_by_hour_with_the_sidecar_after_its_audio(folders):
    source, target = folders
    _recording(source, "2026-11-14 09-00.cues.json", age=500, data=b"{}")
    _recording(source, "2026-11-14 08-00.cues.json", age=1300, data=b"{}")  # older
    _recording(source, "2026-11-14 08-00.mp3", age=1000)
    _recording(source, "2026-11-14 09-00.mp3", age=400)
    found = rc.find_candidates(
        source, SINCE, {}, NOW, lambda _p: False, hourly=True, local_now=LOCAL_NOW
    )
    assert [p.name for p in found] == [
        "2026-11-14 08-00.mp3",
        "2026-11-14 08-00.cues.json",
        "2026-11-14 09-00.mp3",
        "2026-11-14 09-00.cues.json",
    ]


def test_hourly_look_back_window_skips_and_forgets_old_hours(folders):
    source, target = folders
    _recording(source, "2026-11-14 08-00.mp3", age=3000)
    state = _hourly(source, target, lookback=1800)
    assert state["copied_total"] == 0 and state["ledger"] == {}
    _recording(source, "2026-11-14 09-00.mp3", age=600)
    state = _hourly(source, target, state, lookback=1800)
    assert list(state["ledger"]) == ["2026-11-14/2026-11-14 09-00.mp3"]
    # an hour later the entry has left the window and is forgotten
    later = rc.run(
        str(source),
        str(target),
        SINCE,
        state,
        now=NOW + 3600,
        locked=lambda _p: False,
        hourly=True,
        lookback=1800,
        local_now=LOCAL_NOW,
    )
    assert later["ledger"] == {}


def test_delete_removes_a_verified_original_after_the_grace_time(folders):
    source, target = folders
    path = _recording(source, "show.mp3", age=rc.DELETE_GRACE_SECONDS + 60)
    lines = []
    state = _run(source, target, delete=True, log=lines.append)
    assert not path.exists() and (target / "show.mp3").read_bytes() == BIG
    assert state["ok"] is True and state["deleted_total"] == 1
    assert state["last_deleted"] == rc.utc_iso(NOW) and state["waiting"] == 0
    assert state["ledger"] == {}
    assert lines[-1] == "deleted the original 2026-11-14/show.mp3 (copy verified)"
    # and nothing comes back on the next run
    again = _run(source, target, state, delete=True)
    assert again["copied_total"] == 1 and list(target.iterdir()) == [target / "show.mp3"]


def test_delete_waits_for_the_grace_time(folders):
    source, target = folders
    path = _recording(source, "show.mp3", age=120)
    state = _run(source, target, delete=True)
    assert path.exists() and state["waiting"] == 1 and state["deleted_total"] == 0
    later = rc.run(
        str(source),
        str(target),
        SINCE,
        state,
        now=NOW + rc.DELETE_GRACE_SECONDS,
        locked=lambda _p: False,
        delete=True,
    )
    assert not path.exists() and later["deleted_total"] == 1 and later["waiting"] == 0


def test_delete_is_off_by_default(folders):
    source, target = folders
    path = _recording(source, "show.mp3", age=3000)
    state = _run(source, target)
    assert path.exists() and state["deleted_total"] == 0


def test_delete_never_touches_a_changed_or_unverified_original(folders):
    source, target = folders
    grown = _recording(source, "grown.mp3", age=3000)
    touched = _recording(source, "touched.mp3", age=3000)
    legacy = _recording(source, "legacy.mp3", age=3000)
    state = _run(source, target)
    grown.write_bytes(BIG + b"more")
    os.utime(grown, (NOW - 3000, NOW - 3000))
    os.utime(touched, (NOW - 2000, NOW - 2000))
    state["ledger"]["2026-11-14/legacy.mp3"] = {"at": rc.utc_iso(NOW), "size": len(BIG)}
    state = _run(source, target, state, delete=True)
    assert grown.exists() and touched.exists() and legacy.exists()
    assert state["deleted_total"] == 0 and state["ok"] is True


def test_delete_asks_the_job_condition(folders):
    source, target = folders
    keep = _recording(source, "2026-11-14 08-00-00 - Show A.mp3", age=3000)
    gone = _recording(source, "2026-11-14 09-00-00 - Show B.mp3", age=3000)
    asked = []

    def imported(path, entry=None):
        asked.append(path.name)
        return "Show B" in path.name

    state = _run(source, target, delete=True, may_delete=imported)
    assert keep.exists() and not gone.exists()
    assert sorted(asked) == sorted([keep.name, gone.name])
    assert state["waiting"] == 1 and state["deleted_total"] == 1


def test_delete_keeps_an_original_that_is_open(folders):
    source, target = folders
    path = _recording(source, "show.mp3", age=3000)
    state = _run(source, target)
    state = _run(source, target, state, delete=True, locked=lambda p: p.name == "show.mp3")
    assert path.exists() and state["waiting"] == 1


def test_delete_reports_an_original_it_cannot_remove(folders, monkeypatch):
    source, target = folders
    path = _recording(source, "show.mp3", age=3000)
    state = _run(source, target)
    real = rc.Path.unlink

    def refuse(self, *args, **kwargs):
        if self.name == "show.mp3":
            raise PermissionError("access denied")
        return real(self, *args, **kwargs)

    monkeypatch.setattr(rc.Path, "unlink", refuse)
    state = _run(source, target, state, delete=True)
    assert path.exists() and state["ok"] is False
    assert state["message"].startswith("show.mp3: original not deleted")
    assert "2026-11-14/show.mp3" in state["ledger"]  # tried again next run


def test_hourly_delete_takes_audio_and_sidecar(folders):
    source, target = folders
    audio = _recording(source, "2026-11-14 08-00.mp3", age=3000)
    cues = _recording(source, "2026-11-14 08-00.cues.json", age=3000, data=b"{}")
    state = _hourly(source, target, delete=True)
    assert not audio.exists() and not cues.exists()
    assert state["deleted_total"] == 2
    assert sorted(p.name for p in (target / "2026-11-14").iterdir()) == [
        "2026-11-14 08-00.cues.json",
        "2026-11-14 08-00.mp3",
    ]


def test_old_state_without_the_new_keys_loads():
    old = '{"version": 1, "copied_total": 3, "ledger": {"a.mp3": {"at": "x", "size": 1}}}'
    state = rc.load_state(old)
    assert state["copied_total"] == 3 and state["deleted_total"] == 0
    assert state["waiting"] == 0 and state["last_deleted"] is None


def test_run_from_settings_reads_the_keys_of_its_job(folders, monkeypatch):
    from .. import root as storage_root

    source, target = folders
    _recording(source, "2026-11-14 08-00.mp3", age=3000)
    settings = {
        "local_247_recording_folder": str(source),
        "local_247_recording_copy_folder": str(target) + os.sep,
        "local_247_recording_copy_since": rc.utc_iso(SINCE),
        "local_247_recording_copy_delete_original": "1",
    }
    written = {}
    monkeypatch.setattr(storage_root, "read_setting", lambda key: settings.get(key))
    monkeypatch.setattr(storage_root, "write_setting", written.__setitem__)
    seen = {}
    real_run = rc.run

    def spy(*args, **kwargs):
        seen.update(kwargs)
        return real_run(
            *args, **{**kwargs, "now": NOW, "local_now": LOCAL_NOW, "locked": lambda _p: False}
        )

    monkeypatch.setattr(rc, "run", spy)
    state = rc.run_from_settings(job=rc.HOURLY_JOB)
    assert (
        seen["hourly"] is True
        and seen["delete"] is True
        and seen["may_delete"] is rc.rewind_delivered
    )
    assert seen["lookback"] == 14 * 86400.0
    assert state["deleted_total"] == 1
    assert '"deleted_total": 1' in written["local_247_recording_copy_state"]
    # the show job is switched off: nothing read beyond its target, nothing written
    written.clear()
    assert rc.run_from_settings(job=rc.SHOW_JOB) is None and written == {}


def test_run_all_runs_both_jobs_and_one_failure_does_not_stop_the_other(monkeypatch):
    calls = []

    def fake(log, job):
        calls.append(job.label)
        if job is rc.SHOW_JOB:
            raise RuntimeError("database gone")
        log("copied x.mp3 (1 bytes)")
        return {"ok": True}

    monkeypatch.setattr(rc, "run_from_settings", fake)
    lines = []
    states = rc.run_all(log=lines.append)
    assert calls == ["", "24/7"]
    assert states == [{"ok": False}, {"ok": True}]
    assert lines == ["ERROR RuntimeError: database gone", "24/7: copied x.mp3 (1 bytes)"]


class _FakeCursor:
    """Answers the two queries of rewind_delivered: table present?, row present?"""

    def __init__(self, table, rows):
        self.table, self.rows, self.result, self.queries = table, rows, None, []

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def execute(self, sql, params):
        self.queries.append(params[0])
        if "information_schema" in sql:
            self.result = (1 if self.table else 0,)
        else:
            self.result = (1,) if params[0] in self.rows else None

    def fetchone(self):
        return self.result


def _rewind(monkeypatch, settings, table=True, rows=()):
    import django.db

    from .. import root as storage_root

    cursor = _FakeCursor(table, set(rows))
    monkeypatch.setattr(storage_root, "read_setting", lambda key: settings.get(key))
    monkeypatch.setattr(django.db, "connection", type("C", (), {"cursor": lambda self: cursor})())
    return cursor


def test_rewind_delivered_holds_24_7_originals_while_the_export_is_on(tmp_path, monkeypatch):
    pytest.importorskip("django")
    today = rc.date(2026, 12, 6)
    path = tmp_path / "2026-12-05 10-00.mp3"
    cues = tmp_path / "2026-12-05 10-00.cues.json"
    # export off: no hold, no query
    cursor = _rewind(monkeypatch, {})
    assert rc.rewind_delivered(path, today) is True and cursor.queries == []
    on = {"rewind_export_enabled": "1", "rewind_export_window_days": "7"}
    # on, inside the window, not uploaded yet: keep
    cursor = _rewind(monkeypatch, on)
    assert rc.rewind_delivered(path, today) is False
    assert cursor.queries[-1] == "2026-12-05/2026-12-05 10-00.mp3"
    # uploaded: may go (audio and cue file each by its own row)
    _rewind(monkeypatch, on, rows=["2026-12-05/2026-12-05 10-00.mp3"])
    assert rc.rewind_delivered(path, today) is True and rc.rewind_delivered(cues, today) is False
    # older than the window (today + 7 days = from 2026-11-29): never sent, may go
    cursor = _rewind(monkeypatch, on)
    assert (
        rc.rewind_delivered(tmp_path / "2026-11-28 23-00.mp3", today) is True
        and cursor.queries == []
    )
    assert rc.rewind_delivered(tmp_path / "2026-11-29 00-00.mp3", today) is False
    # a 30-day window keeps it
    _rewind(monkeypatch, {**on, "rewind_export_window_days": "30"})
    assert rc.rewind_delivered(tmp_path / "2026-11-28 23-00.mp3", today) is False
    # ledger table missing (migration 0092): keep
    _rewind(monkeypatch, on, table=False, rows=["2026-12-05/2026-12-05 10-00.mp3"])
    assert rc.rewind_delivered(path, today) is False
    # not an hour name: keep
    _rewind(monkeypatch, on)
    assert rc.rewind_delivered(tmp_path / "notes.mp3", today) is False


# ---- RASTATIME 2026-12-17 (§23.169) - free file names: the library copy is
# found by the original's MD5, not only by the time in the file name


class _LibraryCursor:
    """Answers library_import_done: md5 rows, then the episode by start time."""

    def __init__(self, md5s=(), episode=False):
        self.md5s, self.episode, self.result, self.queries = set(md5s), episode, None, []

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def execute(self, sql, params):
        self.queries.append(sql)
        if "md5" in sql:
            self.result = (1,) if params[0] in self.md5s else None
        else:
            self.result = (1,) if self.episode else None

    def fetchone(self):
        return self.result


def _library(monkeypatch, cursor, on=True):
    import django.db

    from .. import root as storage_root

    settings = {"local_recording_copy_to_library": "1" if on else ""}
    monkeypatch.setattr(storage_root, "read_setting", lambda key: settings.get(key))
    monkeypatch.setattr(django.db, "connection", type("C", (), {"cursor": lambda self: cursor})())


def test_library_import_done_finds_the_copy_by_md5_and_remembers_it(tmp_path, monkeypatch):
    pytest.importorskip("django")
    import hashlib

    path = tmp_path / "Show A - Jazz - Sunday 7 March 2027.mp3"
    path.write_bytes(BIG)
    md5 = hashlib.md5(BIG).hexdigest()  # noqa: S324
    # a library row with this content: may go, the MD5 is kept in the entry
    cursor = _LibraryCursor(md5s=[md5])
    _library(monkeypatch, cursor)
    entry = {"sha256": "x", "verified": True}
    assert rc.library_import_done(path, entry=entry) is True
    assert entry["md5"] == md5 and len(cursor.queries) == 1
    # the next run reads the remembered MD5, not the file
    path.write_bytes(b"changed")
    cursor = _LibraryCursor(md5s=[md5])
    _library(monkeypatch, cursor)
    assert rc.library_import_done(path, entry=entry) is True


def test_library_import_done_keeps_a_file_without_library_copy(tmp_path, monkeypatch):
    pytest.importorskip("django")
    path = tmp_path / "Show A.mp3"
    path.write_bytes(BIG)
    # no md5 row and no time in the name: keep
    cursor = _LibraryCursor()
    _library(monkeypatch, cursor)
    assert rc.library_import_done(path, entry={}) is False
    assert len(cursor.queries) == 1
    # the default name still finds its episode by the start time
    stamped = tmp_path / "2026-12-16 19-30-00 - Show A.mp3"
    stamped.write_bytes(BIG)
    cursor = _LibraryCursor(episode=True)
    _library(monkeypatch, cursor)
    assert rc.library_import_done(stamped) is True and len(cursor.queries) == 2
    # a file that cannot be read: keep, nothing asked
    cursor = _LibraryCursor(md5s=["x"])
    _library(monkeypatch, cursor)
    assert rc.library_import_done(tmp_path / "gone.mp3", entry={}) is False
    assert cursor.queries == []
    # library copy switched off: no condition
    cursor = _LibraryCursor()
    _library(monkeypatch, cursor, on=False)
    assert rc.library_import_done(path) is True and cursor.queries == []


def test_delete_hands_the_ledger_entry_to_the_condition(folders):
    source, target = folders
    path = _recording(source, "Show B.mp3", age=3000)
    seen = []

    def condition(original, entry=None):
        seen.append(entry)
        entry["md5"] = "remembered"
        return False

    state = _run(source, target)
    state = _run(source, target, state, delete=True, may_delete=condition)
    assert path.exists() and state["waiting"] == 1
    assert seen and seen[0]["verified"] is True
    assert state["ledger"][next(iter(state["ledger"]))]["md5"] == "remembered"


# ---------------------------------------------------------------------------
# 2026-12-17 (§23.170) - pieces of 60 / 30 / 15 / 10 minutes
# ---------------------------------------------------------------------------


def _plan(local_wall, minutes):
    """One change at ``local_wall`` (a full hour on this machine's clock)."""
    from rastatime_shared import recording_segments as rs  # noqa: PLC0415

    return (rs.Change(int(local_wall.timestamp()), minutes),)


def test_piece_names_and_their_end():
    plan = _plan(rc.datetime(2026, 11, 14, 9, 0), 15)
    assert rc.hour_end("2026-11-14 09-45.mp3", plan) == rc.datetime(2026, 11, 14, 10, 0)
    assert rc.hour_end("2026-11-14 09-15.2.mp3", plan) == rc.datetime(2026, 11, 14, 9, 30)
    assert rc.hour_end("2026-11-14 09-15.cues.json", plan) == rc.datetime(2026, 11, 14, 9, 30)
    # before the change: still a full hour
    assert rc.hour_end("2026-11-14 08-00.mp3", plan) == rc.datetime(2026, 11, 14, 9, 0)
    # without a plan a "HH-MM" name is a full hour from its start
    assert rc.hour_end("2026-11-14 09-15.mp3") == rc.datetime(2026, 11, 14, 10, 15)
    assert rc.hour_end("2026-11-14 09-61.mp3", plan) is None
    assert rc.hour_finished("2026-11-14 09-45.mp3", rc.datetime(2026, 11, 14, 10, 1, 31), plan)
    assert not rc.hour_finished("2026-11-14 09-45.mp3", rc.datetime(2026, 11, 14, 10, 1, 0), plan)


def test_hourly_copies_finished_pieces_in_order(folders):
    source, target = folders
    plan = _plan(rc.datetime(2026, 11, 14, 9, 0), 15)
    _recording(source, "2026-11-14 09-30.cues.json", age=1500, data=b"{}")
    _recording(source, "2026-11-14 09-30.mp3", age=1000)
    _recording(source, "2026-11-14 09-45.mp3", age=300)
    _recording(source, "2026-11-14 09-45.cues.json", age=300, data=b"{}")
    _recording(source, "2026-11-14 10-00.mp3", age=20)  # the running piece
    found = rc.find_candidates(
        source, SINCE, {}, NOW, lambda _p: False, hourly=True, local_now=LOCAL_NOW, plan=plan
    )
    assert [p.name for p in found] == [
        "2026-11-14 09-30.mp3",
        "2026-11-14 09-30.cues.json",
        "2026-11-14 09-45.mp3",
        "2026-11-14 09-45.cues.json",
    ]
    state = _hourly(source, target, plan=plan)
    assert state["copied_total"] == 4
    assert not (target / "2026-11-14" / "2026-11-14 10-00.mp3").exists()


def test_run_from_settings_reads_the_plan_for_the_247_job(monkeypatch):
    from rastatime_shared import recording_segments as rs  # noqa: PLC0415

    from rastatime_api.storage import root as storage_root  # noqa: PLC0415

    settings = {
        rc.HOURLY_JOB.target_key: "T:/copy",
        rc.HOURLY_JOB.source_key: "S:/247",
        rc.HOURLY_JOB.since_key: "2026-11-14T00:00:00Z",
        rs.PLAN_KEY: '[{"from": "2026-11-14T08:00:00Z", "minutes": 10}]',
    }
    monkeypatch.setattr(storage_root, "read_setting", lambda key: settings.get(key))
    monkeypatch.setattr(storage_root, "write_setting", lambda key, value: None)
    seen = {}

    def fake_run(*args, **kwargs):
        seen.update(kwargs)
        return {"ok": True}

    monkeypatch.setattr(rc, "run", fake_run)
    rc.run_from_settings(lambda _l: None, rc.HOURLY_JOB)
    assert seen["plan"] == (rs.Change(1794643200, 10),)
    seen.clear()
    settings[rc.SHOW_JOB.target_key] = "T:/copy"
    rc.run_from_settings(lambda _l: None, rc.SHOW_JOB)
    assert seen["plan"] == ()
