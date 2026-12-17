"""
RASTATIME 2026-05-28 — Unit tests for PlayoutScheduler's per-show
recording hooks (Phase-C5 Teil 2c + Teil 2d cleanup).

Recording is owned by Liquidsoap: driven by
``engine.recording_start(path)`` / ``engine.recording_stop()`` over
the same telnet that drives play/stop on the LiquidsoapPlayoutEngine.

The legacy FfmpegRecorder + mpv/VLC engine recording path was deleted
in C5 Teil 2d (2026-05-28); the mpv engine itself on 2026-09-10.

We build a minimal PlayoutScheduler with mocked dependencies and call
``_on_show_record_start`` / ``_on_show_record_end`` with synthetic
events — asserting:

  * In Liquidsoap mode, ``engine.recording_start`` / ``_stop`` are
    called with the correct path conversions (Windows backslash →
    forward slash) and no lifecycle thread is spawned.
  * Failure modes (no folder, bad show_name, telnet down) are logged
    and silently skipped, not raised — the show plays normally even
    when the recording fails to start.
  * Constructor in Liquidsoap mode sends the initial sentinel-
    silencing ``recording.stop``.
  * Shutdown in Liquidsoap mode calls ``engine.recording_stop()``.
"""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
from rastatime_playout.engine.liquidsoap_engine import LiquidsoapPlayoutEngine
from rastatime_playout.player.events import EventKind, ShowRecordEvent

# ---- Helpers -----------------------------------------------------------


def _make_show_record_event(
    *,
    type_: EventKind = EventKind.SHOW_RECORD_START,
    show_id: int = 42,
    show_name: str = "Morning Show",
    starts_at: datetime = datetime(2026, 5, 28, 9, 0),
    duration_seconds: int = 3600,
) -> ShowRecordEvent:
    """Build a ShowRecordEvent for testing without going through the API."""
    from datetime import timedelta

    end_at = starts_at + timedelta(seconds=duration_seconds)
    return ShowRecordEvent(
        type=type_,
        start=starts_at,
        end=end_at,
        show_id=show_id,
        show_name=show_name,
        show_starts_at=starts_at,
    )


# ---- Fixtures -----------------------------------------------------------


@pytest.fixture
def liquidsoap_scheduler(tmp_path):
    """
    PlayoutScheduler with a mocked
    LiquidsoapPlayoutEngine (so engine.recording_start / _stop exist on
    the mock per spec=).  api_client.session.get returns a recording-
    folder pointing at tmp_path so build_output_path produces a real
    Path under the test's tmp directory.
    """
    from rastatime_playout.playout_scheduler import PlayoutScheduler

    engine = MagicMock(spec=LiquidsoapPlayoutEngine)
    api_client = MagicMock()

    # Mock the API client to return our tmp_path as the recording folder.
    api_resp = MagicMock()
    api_resp.status_code = 200
    api_resp.json.return_value = {"folder": str(tmp_path)}
    api_client.session.get.return_value = api_resp

    sched = PlayoutScheduler(
        engine=engine,
        api_client=api_client,
    )
    return sched, engine, tmp_path


# ---- Constructor behaviour ---------------------------------------------


def test_constructor_liquidsoap_silences_sentinel_via_engine_recording_stop(
    liquidsoap_scheduler,
):
    """Constructor sends one recording_stop to silence the boot sentinel."""
    _sched, engine, _ = liquidsoap_scheduler
    engine.recording_stop.assert_called_once_with()


def test_constructor_liquidsoap_tolerates_engine_recording_stop_failure(tmp_path):
    """
    Initial recording_stop may fail (Liquidsoap not ready yet at startup
    race); the constructor must NOT raise — sentinel-file silencing is
    best-effort.
    """
    from rastatime_playout.playout_scheduler import PlayoutScheduler

    engine = MagicMock(spec=LiquidsoapPlayoutEngine)
    engine.recording_stop.side_effect = ConnectionError("liquidsoap not up yet")
    api_client = MagicMock()

    PlayoutScheduler(
        engine=engine,
        api_client=api_client,
    )
    engine.recording_stop.assert_called_once_with()


# ---- _on_show_record_start happy path -----------------------------------


def test_liquidsoap_record_start_calls_engine_with_forward_slash_path(
    liquidsoap_scheduler,
):
    """Happy path: engine.recording_start called with forward-slash path."""
    sched, engine, _ = liquidsoap_scheduler

    event = _make_show_record_event(
        show_id=42,
        show_name="Morning Show",
        starts_at=datetime(2026, 5, 28, 9, 0),
    )

    # Reset the constructor-time call so we only see the show-record call.
    engine.recording_stop.reset_mock()
    engine.recording_start.reset_mock()

    sched._on_show_record_start("evt-key-1", event)

    engine.recording_start.assert_called_once()
    called_path = engine.recording_start.call_args[0][0]
    # Forward-slash form only (no Windows backslashes on the wire).
    assert "\\" not in called_path
    assert "/" in called_path
    # Show name appears verbatim (sanitised to keep spaces).
    assert "Morning Show" in called_path
    # MP3 extension.
    assert called_path.endswith(".mp3")
    # Date prefix derived from show_starts_at (year sanity-check; full
    # local-TZ formatting is tested in ffmpeg_recorder.build_output_path).
    assert "2026" in called_path


def test_liquidsoap_record_start_creates_parent_directory(liquidsoap_scheduler):
    """The per-day subdirectory must be created (output.file does not auto-mkdir)."""
    sched, engine, _ = liquidsoap_scheduler
    event = _make_show_record_event(
        show_id=1,
        show_name="X",
        starts_at=datetime(2026, 5, 28, 14, 0),
    )
    engine.recording_stop.reset_mock()
    engine.recording_start.reset_mock()

    sched._on_show_record_start("k", event)

    called_path = engine.recording_start.call_args[0][0]
    # Convert back to Windows path form so pathlib can stat the parent.
    parent_dir = Path(called_path.replace("/", "\\")).parent
    assert parent_dir.exists() and parent_dir.is_dir()


def test_liquidsoap_record_start_does_not_spawn_lifecycle_thread(liquidsoap_scheduler):
    """
    No FfmpegRecorder lifecycle thread is needed in the Liquidsoap path —
    Liquidsoap's output.file has no HTTP-source-warmup-404 to retry around
    and no mid-show watchdog respawn (the bus-tap can't network-flap).
    """
    sched, engine, _ = liquidsoap_scheduler
    engine.recording_stop.reset_mock()
    engine.recording_start.reset_mock()

    with patch("rastatime_playout.playout_scheduler.threading.Thread") as mock_thread:
        event = _make_show_record_event()
        sched._on_show_record_start("k", event)

    mock_thread.assert_not_called()
    engine.recording_start.assert_called_once()


# ---- _on_show_record_start failure modes -------------------------------


def test_liquidsoap_record_start_skips_when_no_folder_configured(
    liquidsoap_scheduler,
):
    """If the API returns an empty folder, skip the engine call."""
    sched, engine, _ = liquidsoap_scheduler

    api_resp = MagicMock()
    api_resp.status_code = 200
    api_resp.json.return_value = {"folder": ""}
    sched._api_client.session.get.return_value = api_resp

    engine.recording_stop.reset_mock()
    engine.recording_start.reset_mock()

    event = _make_show_record_event()
    sched._on_show_record_start("k", event)

    engine.recording_start.assert_not_called()


def test_liquidsoap_record_start_skips_when_api_returns_error(
    liquidsoap_scheduler,
):
    """If the API call fails (e.g. 500), skip engine call gracefully."""
    sched, engine, _ = liquidsoap_scheduler

    api_resp = MagicMock()
    api_resp.status_code = 500
    sched._api_client.session.get.return_value = api_resp

    engine.recording_stop.reset_mock()
    engine.recording_start.reset_mock()

    event = _make_show_record_event()
    sched._on_show_record_start("k", event)

    engine.recording_start.assert_not_called()


def test_liquidsoap_record_start_handles_telnet_failure_gracefully(
    liquidsoap_scheduler,
):
    """
    If engine.recording_start raises ConnectionError (telnet down,
    Liquidsoap crashed), log and swallow — no scheduler-level crash.
    """
    sched, engine, _ = liquidsoap_scheduler
    engine.recording_stop.reset_mock()
    engine.recording_start.reset_mock()
    engine.recording_start.side_effect = ConnectionError("telnet down")

    event = _make_show_record_event()
    # Must NOT raise.
    sched._on_show_record_start("k", event)

    engine.recording_start.assert_called_once()


# ---- _on_show_record_end behaviour --------------------------------------


def test_liquidsoap_record_end_calls_engine_recording_stop(liquidsoap_scheduler):
    """End handler calls engine.recording_stop in Liquidsoap mode."""
    sched, engine, _ = liquidsoap_scheduler
    engine.recording_stop.reset_mock()

    event = _make_show_record_event(type_=EventKind.SHOW_RECORD_END)
    sched._on_show_record_end("k", event)

    engine.recording_stop.assert_called_once_with()


def test_liquidsoap_record_end_handles_telnet_failure_gracefully(
    liquidsoap_scheduler,
):
    """ConnectionError on stop must not propagate (logged + swallowed)."""
    sched, engine, _ = liquidsoap_scheduler
    engine.recording_stop.reset_mock()
    engine.recording_stop.side_effect = ConnectionError("telnet gone")

    event = _make_show_record_event(type_=EventKind.SHOW_RECORD_END)
    # Must NOT raise.
    sched._on_show_record_end("k", event)

    engine.recording_stop.assert_called_once_with()


def test_liquidsoap_record_end_does_not_spawn_post_roll_timer(liquidsoap_scheduler):
    """
    Liquidsoap-bus-tap recording has no HTTP-source-buffering lag — the
    legacy FfmpegRecorder's 1 s post-roll Timer is unnecessary here.
    """
    sched, engine, _ = liquidsoap_scheduler
    engine.recording_stop.reset_mock()

    with patch("rastatime_playout.playout_scheduler.threading.Timer") as mock_timer:
        event = _make_show_record_event(type_=EventKind.SHOW_RECORD_END)
        sched._on_show_record_end("k", event)

    mock_timer.assert_not_called()
    engine.recording_stop.assert_called_once_with()


# ---- Shutdown behaviour -------------------------------------------------


def test_liquidsoap_shutdown_calls_engine_recording_stop(liquidsoap_scheduler):
    """Shutdown in Liquidsoap mode routes recording-stop through the engine."""
    sched, engine, _ = liquidsoap_scheduler
    engine.recording_stop.reset_mock()

    sched.shutdown()

    engine.recording_stop.assert_called_once_with()


def test_liquidsoap_shutdown_tolerates_engine_recording_stop_failure(
    liquidsoap_scheduler,
):
    """If recording_stop raises during shutdown, the rest of shutdown still completes."""
    sched, engine, _ = liquidsoap_scheduler
    engine.recording_stop.reset_mock()
    engine.recording_stop.side_effect = RuntimeError("nope")

    # Must NOT raise — shutdown logs + continues.
    sched.shutdown()

    engine.recording_stop.assert_called_once_with()


# ---- RASTATIME 2026-10-18 - recording extension follows the rendered encoder


def test_show_record_start_uses_rendered_extension(tmp_path):
    """The file name takes the extension of the encoder Liquidsoap runs with."""
    from datetime import datetime

    from rastatime_playout.playout_scheduler import PlayoutScheduler

    engine = MagicMock(spec=LiquidsoapPlayoutEngine)
    api_client = MagicMock()
    api_resp = MagicMock()
    api_resp.status_code = 200
    api_resp.json.return_value = {"folder": str(tmp_path), "format": "mp3"}
    api_client.session.get.return_value = api_resp
    sched = PlayoutScheduler(
        engine=engine,
        api_client=api_client,
        recording_extension=lambda: "opus",
    )
    event = _make_show_record_event(
        show_id=7,
        show_name="Morning Show",
        starts_at=datetime(2026, 10, 18, 10, 0),
    )
    sched._on_show_record_start("evt-key-opus", event)
    engine.recording_start.assert_called_once()
    called_path = engine.recording_start.call_args[0][0]
    assert called_path.endswith(".opus")


def test_recording_extension_lookup_failure_falls_back_to_mp3(tmp_path):
    from rastatime_playout.playout_scheduler import PlayoutScheduler

    def boom():
        raise RuntimeError("no render yet")

    engine = MagicMock(spec=LiquidsoapPlayoutEngine)
    sched = PlayoutScheduler(
        engine=engine,
        api_client=MagicMock(),
        recording_extension=boom,
    )
    assert sched._recording_file_extension() == "mp3"


# ---- RASTATIME 2026-10-19 - file name carries seconds (operator wish)


def test_build_output_path_has_seconds(tmp_path):
    from datetime import datetime, timezone

    from rastatime_playout.recording_path import build_output_path

    starts = datetime(2026, 10, 19, 10, 5, 7, tzinfo=UTC)
    out = build_output_path(tmp_path, starts, "A & B / C", extension="opus")
    local = starts.astimezone()
    assert out.name == local.strftime("%Y-%m-%d %H-%M-%S") + " - A & B _ C.opus"
    assert out.parent.name == local.strftime("%Y-%m-%d")


# ---- RASTATIME 2026-10-19: copy show recordings into the library ----------


def _recording_scheduler(tmp_path, with_v1=True):
    """Scheduler with a mocked engine, a recording folder at tmp_path and
    (optionally) a legacy v1 client whose notify_recording_finished is a mock."""
    from rastatime_playout.playout_scheduler import PlayoutScheduler

    engine = MagicMock(spec=LiquidsoapPlayoutEngine)
    api_client = MagicMock()
    api_resp = MagicMock()
    api_resp.status_code = 200
    api_resp.json.return_value = {"folder": str(tmp_path)}
    api_client.session.get.return_value = api_resp
    v1 = MagicMock() if with_v1 else None
    sched = PlayoutScheduler(engine=engine, api_client=api_client, api_client_v1=v1)
    sched._recording_settle_poll_seconds = 0.01
    sched._recording_settle_max_seconds = 0.5
    sched._recording_report_retry_seconds = 0.01
    return sched, engine, v1


def _join_report_threads():
    import threading

    for t in threading.enumerate():
        if t.name.startswith("recording-finished-"):
            t.join(timeout=5)


def test_record_events_carry_the_instance_id():
    """generate_show_record_events puts cc_show_instances.id on both events."""
    from rastatime_playout.player.schedule import generate_show_record_events

    events = {}
    generate_show_record_events(
        events,
        {"id": 4711, "starts_at": "2026-10-19T08:07:00", "ends_at": "2026-10-19T08:15:00"},
        {"id": 212, "name": "Event Calendar"},
    )
    assert len(events) == 2
    assert {e.instance_id for e in events.values()} == {4711}
    assert {e.type for e in events.values()} == {
        EventKind.SHOW_RECORD_START,
        EventKind.SHOW_RECORD_END,
    }


def test_record_end_reports_the_closed_file_to_legacy(tmp_path):
    """start remembers (instance, path); end stops, waits for a stable file
    and POSTs recording-finished with the instance id and the path."""
    sched, engine, v1 = _recording_scheduler(tmp_path)
    start = _make_show_record_event(
        show_id=212, show_name="Event Calendar", starts_at=datetime(2026, 10, 19, 8, 7)
    )
    start.instance_id = 4711
    sched._on_show_record_start("k-start", start)
    assert sched._open_show_recording is not None
    inst, path = sched._open_show_recording
    assert inst == 4711
    assert path.name.endswith(" - Event Calendar.mp3")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"x" * 100)

    end = _make_show_record_event(
        type_=EventKind.SHOW_RECORD_END,
        show_id=212,
        show_name="Event Calendar",
        starts_at=datetime(2026, 10, 19, 8, 7),
    )
    end.instance_id = 4711
    sched._on_show_record_end("k-end", end)
    _join_report_threads()

    engine.recording_stop.assert_called()
    v1.notify_recording_finished.assert_called_once()
    kwargs = v1.notify_recording_finished.call_args.kwargs
    assert kwargs["instance_id"] == 4711
    assert kwargs["path"] == str(path)
    assert sched._open_show_recording is None


def test_record_end_retries_the_report_three_times(tmp_path):
    sched, engine, v1 = _recording_scheduler(tmp_path)
    v1.notify_recording_finished.side_effect = ConnectionError("legacy down")
    sched._open_show_recording = (99, tmp_path / "r.mp3")
    (tmp_path / "r.mp3").write_bytes(b"abc")
    end = _make_show_record_event(type_=EventKind.SHOW_RECORD_END)
    end.instance_id = 99
    sched._on_show_record_end("k-end", end)
    _join_report_threads()
    assert v1.notify_recording_finished.call_count == 3


def test_record_end_without_open_recording_or_client_is_quiet(tmp_path):
    """A PLAYOUT restarted mid-show knows no path; no v1 client -> no report."""
    sched, engine, v1 = _recording_scheduler(tmp_path)
    end = _make_show_record_event(type_=EventKind.SHOW_RECORD_END)
    end.instance_id = 5
    sched._on_show_record_end("k-end", end)  # nothing open
    _join_report_threads()
    v1.notify_recording_finished.assert_not_called()

    sched2, engine2, _ = _recording_scheduler(tmp_path, with_v1=False)
    sched2._open_show_recording = (5, tmp_path / "x.mp3")
    sched2._on_show_record_end("k-end", end)  # no client: no crash
    assert sched2._open_show_recording is None


def test_record_start_failure_leaves_no_open_recording(tmp_path):
    sched, engine, v1 = _recording_scheduler(tmp_path)
    engine.recording_start.side_effect = ConnectionError("telnet down")
    start = _make_show_record_event()
    start.instance_id = 1
    sched._on_show_record_start("k", start)
    assert sched._open_show_recording is None


# ---- RASTATIME 2026-11-13: "Record Start" (offset of start and end) -----


def test_record_start_offset_moves_both_events_and_keeps_the_file_name_time():
    """A positive offset starts and ends the recording later by the same
    amount; show_starts_at (the file name) stays the show's own start."""
    from datetime import timedelta

    from rastatime_playout.player.schedule import generate_show_record_events

    events = {}
    generate_show_record_events(
        events,
        {"id": 4711, "starts_at": "2026-11-13T08:15:00", "ends_at": "2026-11-13T09:00:00"},
        {"id": 212, "name": "Morning Live"},
        offset_seconds=3.5,
    )
    start = next(e for e in events.values() if e.type == EventKind.SHOW_RECORD_START)
    end = next(e for e in events.values() if e.type == EventKind.SHOW_RECORD_END)
    assert start.start == datetime(2026, 11, 13, 8, 15) + timedelta(seconds=3.5)
    assert end.start == datetime(2026, 11, 13, 9, 0) + timedelta(seconds=3.5)
    assert end.start - start.start == timedelta(minutes=45)
    assert start.show_starts_at == datetime(2026, 11, 13, 8, 15)
    assert end.show_starts_at == datetime(2026, 11, 13, 8, 15)


def test_record_start_offset_negative_and_two_shows_in_a_row_meet_in_one_instant():
    from datetime import timedelta

    from rastatime_playout.player.schedule import generate_show_record_events

    events = {}
    generate_show_record_events(
        events,
        {"id": 1, "starts_at": "2026-11-13T08:00:00", "ends_at": "2026-11-13T08:15:00"},
        {"id": 10, "name": "A"},
        offset_seconds=-2,
    )
    generate_show_record_events(
        events,
        {"id": 2, "starts_at": "2026-11-13T08:15:00", "ends_at": "2026-11-13T09:00:00"},
        {"id": 11, "name": "B"},
        offset_seconds=-2,
    )
    assert len(events) == 4
    end_a = next(
        e for e in events.values() if e.type == EventKind.SHOW_RECORD_END and e.instance_id == 1
    )
    start_b = next(
        e for e in events.values() if e.type == EventKind.SHOW_RECORD_START and e.instance_id == 2
    )
    assert end_a.start == start_b.start == datetime(2026, 11, 13, 8, 15) - timedelta(seconds=2)


def test_fetch_record_start_offset_reads_clamps_and_survives_errors():
    from rastatime_playout.player.schedule import fetch_record_start_offset

    def client(payload=None, status=200, raises=None):
        api = MagicMock()
        if raises is not None:
            api.session.get.side_effect = raises
        else:
            resp = MagicMock()
            resp.status_code = status
            resp.json.return_value = payload
            api.session.get.return_value = resp
        return api

    assert fetch_record_start_offset(client({"record_start_offset": 2.5})) == 2.5
    assert fetch_record_start_offset(client({"record_start_offset": -4})) == -4.0
    assert fetch_record_start_offset(client({"record_start_offset": 999})) == 60.0
    assert fetch_record_start_offset(client({"record_start_offset": -999})) == -60.0
    assert fetch_record_start_offset(client({"folder": "x"})) == 0.0  # older API
    assert fetch_record_start_offset(client({"record_start_offset": "abc"})) == 0.0
    assert fetch_record_start_offset(client({}, status=500)) == 0.0
    assert fetch_record_start_offset(client(raises=ConnectionError("down"))) == 0.0
    assert fetch_record_start_offset(MagicMock()) == 0.0  # an unconfigured mock


def _event_for(instance_id, type_, starts_at, name):
    ev = _make_show_record_event(
        type_=type_, show_id=instance_id, show_name=name, starts_at=starts_at
    )
    ev.instance_id = instance_id
    return ev


def test_next_start_first_reports_the_previous_file_and_its_end_stops_nothing(tmp_path):
    """Two recorded shows in a row: START(B) and END(A) fire in one instant.
    When START(B) runs first it closes A's file (recording_start stops what
    is open) and reports it; END(A) must then leave B's recording alone."""
    sched, engine, v1 = _recording_scheduler(tmp_path)
    sched._on_show_record_start(
        "k-a", _event_for(1, EventKind.SHOW_RECORD_START, datetime(2026, 11, 13, 8, 0), "A")
    )
    path_a = sched._open_show_recording[1]
    path_a.parent.mkdir(parents=True, exist_ok=True)
    path_a.write_bytes(b"a" * 50)

    sched._on_show_record_start(
        "k-b", _event_for(2, EventKind.SHOW_RECORD_START, datetime(2026, 11, 13, 8, 15), "B")
    )
    assert sched._open_show_recording[0] == 2
    engine.recording_stop.reset_mock()

    sched._on_show_record_end(
        "k-a-end", _event_for(1, EventKind.SHOW_RECORD_END, datetime(2026, 11, 13, 8, 0), "A")
    )
    _join_report_threads()
    engine.recording_stop.assert_not_called()
    assert sched._open_show_recording[0] == 2  # B keeps recording
    v1.notify_recording_finished.assert_called_once()
    assert v1.notify_recording_finished.call_args.kwargs["instance_id"] == 1
    assert v1.notify_recording_finished.call_args.kwargs["path"] == str(path_a)


def test_previous_end_first_then_the_next_start_reports_once(tmp_path):
    sched, engine, v1 = _recording_scheduler(tmp_path)
    sched._on_show_record_start(
        "k-a", _event_for(1, EventKind.SHOW_RECORD_START, datetime(2026, 11, 13, 8, 0), "A")
    )
    path_a = sched._open_show_recording[1]
    path_a.parent.mkdir(parents=True, exist_ok=True)
    path_a.write_bytes(b"a" * 50)
    sched._on_show_record_end(
        "k-a-end", _event_for(1, EventKind.SHOW_RECORD_END, datetime(2026, 11, 13, 8, 0), "A")
    )
    sched._on_show_record_start(
        "k-b", _event_for(2, EventKind.SHOW_RECORD_START, datetime(2026, 11, 13, 8, 15), "B")
    )
    _join_report_threads()
    assert sched._open_show_recording[0] == 2
    v1.notify_recording_finished.assert_called_once()
    assert v1.notify_recording_finished.call_args.kwargs["instance_id"] == 1


def test_refresh_keeps_the_end_timer_of_an_open_recording_that_left_the_schedule(tmp_path):
    """Positive Record Start: the END lies behind the show's end, where the
    show's rows are gone from the fetch.  A refresh cancels all timers; the
    remembered END of the open recording is armed again."""
    from datetime import timedelta

    sched, engine, v1 = _recording_scheduler(tmp_path)
    now = datetime.utcnow()
    end = _event_for(7, EventKind.SHOW_RECORD_END, now, "A")
    end.start = end.end = now + timedelta(seconds=30)
    sched._arm_show_record_event("k-end-7", end, now)
    assert sched._record_end_events[7][0] == "k-end-7"

    sched._cancel_all_timers()  # what a refresh does first
    assert sched._rearm_open_recording_end(now) is False  # nothing is recording

    sched._open_show_recording = (7, tmp_path / "a.mp3")
    assert sched._rearm_open_recording_end(now) is True
    assert "k-end-7" in sched._timers
    assert sched._rearm_open_recording_end(now) is False  # armed already
    sched._cancel_all_timers()

    # an END that is long over is forgotten
    old = _event_for(8, EventKind.SHOW_RECORD_END, now, "B")
    old.start = old.end = now - timedelta(hours=2)
    sched._record_end_events[8] = ("k-old", old)
    sched._open_show_recording = None
    sched._rearm_open_recording_end(now)
    assert 8 not in sched._record_end_events


def test_end_of_an_open_recording_forgets_its_remembered_event(tmp_path):
    sched, engine, v1 = _recording_scheduler(tmp_path)
    end = _event_for(9, EventKind.SHOW_RECORD_END, datetime(2026, 11, 13, 8, 0), "A")
    sched._record_end_events[9] = ("k-end-9", end)
    sched._open_show_recording = (9, tmp_path / "a.mp3")
    (tmp_path / "a.mp3").write_bytes(b"abc")
    sched._on_show_record_end("k-end-9", end)
    _join_report_threads()
    engine.recording_stop.assert_called()
    assert 9 not in sched._record_end_events
    assert sched._open_show_recording is None


# ---- RASTATIME 2026-12-17 (§23.169) - file name from the operator's template


def _named_scheduler(tmp_path, payload):
    sched, engine, _v1 = _recording_scheduler(tmp_path)
    api_resp = MagicMock()
    api_resp.status_code = 200
    api_resp.json.return_value = {"folder": str(tmp_path), **payload}
    sched._api_client.session.get.return_value = api_resp
    return sched, engine


def _start(sched, instance_id=4711, starts_at=datetime(2026, 12, 17, 18, 30)):
    event = _make_show_record_event(show_name="Show A", starts_at=starts_at)
    event.instance_id = instance_id
    sched._on_show_record_start(f"k-{instance_id}", event)
    return event


def test_record_start_writes_the_name_the_api_rendered(tmp_path):
    sched, engine = _named_scheduler(tmp_path, {"name": "Show A - Jazz - 17. Dezember 2026"})
    event = _start(sched)
    local = event.show_starts_at.replace(tzinfo=UTC).astimezone()
    called = engine.recording_start.call_args[0][0]
    day = local.strftime("%Y-%m-%d")
    assert called == f"{tmp_path.as_posix()}/{day}/Show A - Jazz - 17. Dezember 2026.mp3"
    # the API was asked for the episode, with this machine's wall clock
    kwargs = sched._api_client.session.get.call_args.kwargs
    assert kwargs["params"] == {
        "instance_id": 4711,
        "starts": local.replace(tzinfo=None).isoformat(timespec="seconds"),
    }


@pytest.mark.parametrize(
    "name",
    ["", "  padded ", "a/b", "dots.", "..", "x" * 201, "$(title)", 42, None],
)
def test_record_start_falls_back_to_the_default_name(tmp_path, name):
    sched, engine = _named_scheduler(tmp_path, {"name": name})
    event = _start(sched)
    called = engine.recording_start.call_args[0][0]
    local = event.show_starts_at.replace(tzinfo=UTC).astimezone()
    assert called.endswith(local.strftime("%Y-%m-%d %H-%M-%S") + " - Show A.mp3")


def test_record_start_without_episode_asks_for_no_name(tmp_path):
    sched, engine = _named_scheduler(tmp_path, {"name": "never used"})
    event = _make_show_record_event(show_name="Show A")
    sched._on_show_record_start("k", event)
    assert sched._api_client.session.get.call_args.kwargs["params"] is None
    assert engine.recording_start.call_args[0][0].endswith(" - Show A.mp3")


def test_record_start_never_overwrites_an_existing_file(tmp_path):
    sched, engine = _named_scheduler(tmp_path, {"name": "Show A"})
    event = _start(sched)
    first = sched._open_show_recording[1]
    assert first.name == "Show A.mp3"
    first.parent.mkdir(parents=True, exist_ok=True)
    first.write_bytes(b"x")
    # the same start again (the recording is open): the same file
    sched._on_show_record_start("k-again", event)
    assert sched._open_show_recording[1] == first
    # another episode of the day with the same name: " (2)", then " (3)"
    _start(sched, instance_id=4712, starts_at=datetime(2026, 12, 17, 20, 0))
    second = sched._open_show_recording[1]
    assert second.name == "Show A (2).mp3"
    second.write_bytes(b"x")
    _start(sched, instance_id=4713, starts_at=datetime(2026, 12, 17, 21, 0))
    assert sched._open_show_recording[1].name == "Show A (3).mp3"


def test_recording_path_helpers(tmp_path):
    from rastatime_playout.recording_path import (
        build_named_output_path,
        free_path,
        sanitize_show_name,
        usable_stem,
    )

    assert sanitize_show_name("A $(title) B") == "A _(title) B"
    assert sanitize_show_name("100% Jazz") == "100% Jazz"
    assert usable_stem("Show A - 7. März 2027") is True
    assert not usable_stem("") and not usable_stem("a:b") and not usable_stem("end.")
    starts = datetime(2026, 12, 17, 12, 0, tzinfo=UTC)
    out = build_named_output_path(tmp_path, starts, "Show A", extension=".OPUS")
    assert out.name == "Show A.opus"
    assert out.parent.name == starts.astimezone().strftime("%Y-%m-%d")
    with pytest.raises(ValueError):
        build_named_output_path(tmp_path, starts, "a\\b")
    target = tmp_path / "x.mp3"
    assert free_path(target) == target
    target.write_bytes(b"x")
    assert free_path(target).name == "x (2).mp3"
    assert free_path(target, keep=target) == target


def test_back_to_back_episodes_with_the_same_name_get_two_files(tmp_path):
    """The next episode starts while the previous recording is open: the
    hand-over must not reopen (and overwrite) the previous file."""
    sched, engine = _named_scheduler(tmp_path, {"name": "Show A"})
    _start(sched, instance_id=1)
    first = sched._open_show_recording[1]
    first.parent.mkdir(parents=True, exist_ok=True)
    first.write_bytes(b"x")
    _start(sched, instance_id=2, starts_at=datetime(2026, 12, 17, 19, 30))
    assert sched._open_show_recording == (2, first.with_name("Show A (2).mp3"))
