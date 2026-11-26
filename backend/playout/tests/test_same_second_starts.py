"""
RASTATIME 2026-11-26 - rows due in the same timer second start in row order,
and a file row that ends with nothing following catches up the row on air.

Production 2026-11-25 23:24:58: a 3.06 s track was followed (3 s crossfade)
by a long track whose row started 0.064 s later.  Both start timers fired on
the same whole second; the long row ran first and adopted the queue, then the
short row stopped the engine, which flushed the long track.  After its 3 s
nothing followed - 39 s of dead air until the schedule refresh caught the
long row up.  Its queue-ahead timers had raced too (both rows queued behind
the teaser in the same millisecond).
"""

from __future__ import annotations

import threading
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
from rastatime_playout.engine.interface import PlayoutState
from rastatime_playout.engine.liquidsoap_engine import LiquidsoapPlayoutEngine
from rastatime_playout.player.events import EventKind, FileEvent


def _file(start, row_id, seconds, file_id=None, title="Song"):
    return FileEvent(
        type=EventKind.FILE,
        start=start,
        end=start + timedelta(seconds=seconds),
        row_id=row_id,
        id=file_id or row_id,
        uri=f"file:///C:/rastatime/scheduler/{file_id or row_id}.mp3",
        show_name="show",
        track_title=title,
        artist_name="Band",
        mime="audio/mpeg",
        filesize=1,
        cue_in=0.0,
        cue_out=seconds,
        fade_in=0.0,
        fade_out=0.0,
        replay_gain=None,
    )


@pytest.fixture
def sched(monkeypatch):
    from rastatime_playout import playout_scheduler as ps

    monkeypatch.setattr(ps.liquidsoap_health, "liquidsoap_process_info", lambda: [])
    engine = MagicMock(spec=LiquidsoapPlayoutEngine)
    engine.get_state.return_value = PlayoutState.PLAYING
    engine.enqueue.return_value = True
    engine.playing_remaining_seconds.return_value = None
    engine.liquidsoap_uptime_seconds.return_value = 1000.0
    s = ps.PlayoutScheduler(engine=engine, api_client=MagicMock(), track_crossfade_seconds=3.0)
    s.reset_gates = MagicMock()
    s._switcher = None
    s._ensure_file_cached = MagicMock(return_value=Path("C:/cache/a.mp3"))
    s._notify_media_started = MagicMock()
    s._set_bus_show = MagicMock()
    yield s, engine
    with s._lock:
        s._cancel_all_timers()


def _incident(s, now):
    """The teaser ends now; the short row starts now, the long one 64 ms later."""
    teaser = _file(now - timedelta(seconds=50), row_id=32987, seconds=50.0, title="Teaser")
    short = _file(now, row_id=32988, seconds=3.06, title="Short")
    long_ = _file(now + timedelta(milliseconds=64), row_id=32989, seconds=310.6, title="Long")
    s._current_event, s._playing_key = teaser, "teaser"
    s._armed_events = {"short": short, "long": long_}
    return teaser, short, long_


def _engine_calls(engine):
    names = {"adopt_queued", "enqueue", "play", "stop", "flush_queued"}
    return [c[0] for c in engine.mock_calls if c[0] in names]


# ---------------------------------------------------------------------------
# A2 - start timers of one second, in either order
# ---------------------------------------------------------------------------


def test_long_row_timer_first_starts_the_short_row_first(sched):
    """The 2026-11-25 order: the long row's timer fires first."""
    s, engine = sched
    teaser, short, long_ = _incident(s, datetime.utcnow())
    s._queued_ahead, s._queued_ahead_prev = ("short", short), teaser
    s._deferred_queue_ahead = ("long", long_)

    s._on_file_start("long", long_)

    assert _engine_calls(engine) == ["adopt_queued", "enqueue", "adopt_queued"]
    assert engine.enqueue.call_args.kwargs["cue_out"] == long_.cue_out
    assert s._playing_key == "long" and s._current_event is long_
    assert [c.args[0] for c in s._notify_media_started.call_args_list] == [32988, 32989]

    s._on_file_start("short", short)  # its own timer, a moment later
    assert _engine_calls(engine) == ["adopt_queued", "enqueue", "adopt_queued"]
    assert s._playing_key == "long"


def test_short_row_timer_first_is_unchanged(sched):
    """The 2026-11-15 order: the short row's timer fires first."""
    s, engine = sched
    teaser, short, long_ = _incident(s, datetime.utcnow())
    s._queued_ahead, s._queued_ahead_prev = ("short", short), teaser
    s._deferred_queue_ahead = ("long", long_)

    s._on_file_start("short", short)
    s._on_file_start("long", long_)

    assert _engine_calls(engine) == ["adopt_queued", "enqueue", "adopt_queued"]
    assert engine.adopt_queued.call_args.kwargs["skip_current"] is False  # cross hands over
    assert s._playing_key == "long"


def test_a_late_start_behind_a_later_row_on_air_leaves_the_engine_alone(sched):
    s, engine = sched
    now = datetime.utcnow()
    _teaser, short, long_ = _incident(s, now)
    s._current_event, s._playing_key = long_, "long"
    s._on_file_start("short", short)
    assert _engine_calls(engine) == []
    s._notify_media_started.assert_not_called()
    assert s._playing_key == "long"


def test_a_row_on_air_is_not_started_twice(sched):
    s, engine = sched
    _teaser, short, _long = _incident(s, datetime.utcnow())
    s._current_event, s._playing_key = short, "short"
    s._on_file_start("short", short)
    assert _engine_calls(engine) == []


def test_an_earlier_row_outside_the_timer_second_is_not_pulled_forward(sched):
    s, _ = sched
    now = datetime.utcnow()
    teaser = _file(now - timedelta(seconds=60), row_id=1, seconds=55.0)
    lost = _file(now - timedelta(seconds=5), row_id=2, seconds=30.0)
    nxt = _file(now, row_id=3, seconds=200.0)
    s._current_event, s._playing_key = teaser, "teaser"
    s._armed_events = {"lost": lost, "nxt": nxt}
    assert s._earlier_rows_due(nxt) == []


def test_a_catch_up_with_an_offset_skips_the_row_order_check(sched):
    s, engine = sched
    now = datetime.utcnow()
    _teaser, _short, long_ = _incident(s, now)
    s._current_event = s._playing_key = None
    with patch.object(s, "_start_in_row_order") as order:
        s._on_file_start("long", long_, seek=3.2)
    order.assert_not_called()
    assert engine.play.call_args.kwargs["cue_in"] == pytest.approx(3.2)


def test_a_busy_file_chain_does_not_block_a_start_forever(sched, monkeypatch):
    from rastatime_playout import playout_scheduler as ps

    s, engine = sched
    monkeypatch.setattr(ps, "FILE_CHAIN_LOCK_TIMEOUT_SECONDS", 0.05)
    now = datetime.utcnow()
    ev = _file(now, row_id=5, seconds=100.0)
    s._current_event = s._playing_key = None
    holder_ready, release = threading.Event(), threading.Event()

    def _hold():
        with s._file_chain_lock:
            holder_ready.set()
            release.wait(2.0)

    t = threading.Thread(target=_hold, daemon=True)
    t.start()
    holder_ready.wait(1.0)
    try:
        s._on_file_start("k", ev)  # goes ahead after the timeout
    finally:
        release.set()
        t.join(2.0)
    engine.play.assert_called_once()


# ---------------------------------------------------------------------------
# A3 - queue-ahead in row order
# ---------------------------------------------------------------------------


def _lead_window(s):
    now = datetime.utcnow()
    teaser = _file(now - timedelta(seconds=42), row_id=32987, seconds=50.0)  # 8 s left
    short = _file(now + timedelta(seconds=8), row_id=32988, seconds=3.06)
    long_ = _file(now + timedelta(seconds=8, milliseconds=64), row_id=32989, seconds=310.6)
    s._current_event, s._playing_key = teaser, "teaser"
    s._armed_events = {"short": short, "long": long_}
    return teaser, short, long_


def test_queue_ahead_of_the_later_row_waits_for_the_earlier_one(sched):
    s, engine = sched
    _teaser, short, long_ = _lead_window(s)
    s._on_file_queue_ahead("long", long_)
    engine.enqueue.assert_not_called()
    assert s._deferred_queue_ahead == ("long", long_)
    s._on_file_queue_ahead("short", short)
    engine.enqueue.assert_called_once()
    assert engine.enqueue.call_args.kwargs["cue_out"] == short.cue_out
    assert s._queued_ahead == ("short", short)
    assert s._deferred_queue_ahead == ("long", long_)


def test_queue_ahead_in_row_order_holds_the_later_row_back(sched):
    s, engine = sched
    _teaser, short, long_ = _lead_window(s)
    s._on_file_queue_ahead("short", short)
    s._on_file_queue_ahead("long", long_)
    engine.enqueue.assert_called_once()
    assert s._queued_ahead == ("short", short)
    assert s._deferred_queue_ahead == ("long", long_)


def test_the_held_back_slot_keeps_the_earliest_row(sched):
    s, _ = sched
    now = datetime.utcnow()
    r1 = _file(now + timedelta(seconds=1), row_id=1, seconds=3.0)
    r2 = _file(now + timedelta(seconds=4), row_id=2, seconds=3.0)
    r3 = _file(now + timedelta(seconds=7), row_id=3, seconds=3.0)
    s._defer_queue_ahead("r2", r2)
    s._defer_queue_ahead("r1", r1)
    s._defer_queue_ahead("r3", r3)
    assert s._deferred_queue_ahead == ("r1", r1)


def test_queue_ahead_of_ordinary_tracks_is_unchanged(sched):
    s, engine = sched
    now = datetime.utcnow()
    prev = _file(now - timedelta(seconds=192), row_id=1, seconds=200.0)  # 8 s left
    nxt = _file(now + timedelta(seconds=5), row_id=2, seconds=240.0)
    after = _file(now + timedelta(seconds=242), row_id=3, seconds=180.0)
    s._current_event, s._playing_key = prev, "p"
    s._armed_events = {"nxt": nxt, "after": after}
    s._on_file_queue_ahead("nxt", nxt)
    engine.enqueue.assert_called_once()
    assert s._queued_ahead == ("nxt", nxt) and s._deferred_queue_ahead is None


# ---------------------------------------------------------------------------
# B - a file row ends, nothing follows: catch up the row on air
# ---------------------------------------------------------------------------


def _ended_with_lost_successor(s, *, lost_left=307.0, lost_offset=3.136):
    now = datetime.utcnow()
    ended = _file(now - timedelta(seconds=3.2), row_id=32988, seconds=3.06)  # audio over
    lost = _file(
        now - timedelta(seconds=lost_offset), row_id=32989, seconds=lost_offset + lost_left
    )
    s._current_event, s._playing_key = ended, "short"
    s._armed_events = {"short": ended, "long": lost}
    return ended, lost


def test_stop_with_nothing_following_catches_up_the_row_on_air(sched):
    s, engine = sched
    _ended, lost = _ended_with_lost_successor(s)
    with patch.object(s, "_on_file_start"):
        s._on_stop("short")
        start_t, stop_t = s._timers["long"]
    engine.stop.assert_called_once()
    assert start_t.args[0] == "long" and start_t.args[1] is lost
    assert start_t.args[2] == pytest.approx(3.136, abs=0.3)
    assert stop_t is not None


def test_no_catch_up_while_the_row_s_own_start_timer_is_due(sched):
    s, _ = sched
    _ended, _lost = _ended_with_lost_successor(s)
    own = threading.Timer(60, lambda: None)
    own.daemon = True
    own.start()
    s._timers["long"] = (own, None)
    try:
        with patch.object(s, "_arm_file_event") as arm:
            s._on_stop("short")
        arm.assert_not_called()
    finally:
        own.cancel()


def test_no_catch_up_close_to_the_row_end(sched):
    s, _ = sched
    _ended_with_lost_successor(s, lost_left=1.5)
    with patch.object(s, "_arm_file_event") as arm:
        s._on_stop("short")
    arm.assert_not_called()


def test_no_catch_up_of_a_row_before_the_ended_one(sched):
    s, _ = sched
    now = datetime.utcnow()
    earlier = _file(now - timedelta(seconds=60), row_id=10, seconds=200.0)
    ended = _file(now - timedelta(seconds=3.2), row_id=11, seconds=3.06)
    s._current_event, s._playing_key = ended, "ended"
    s._armed_events = {"earlier": earlier, "ended": ended}
    with patch.object(s, "_arm_file_event") as arm:
        s._on_stop("ended")
    arm.assert_not_called()


def test_no_catch_up_of_a_future_row(sched):
    s, _ = sched
    now = datetime.utcnow()
    ended = _file(now - timedelta(seconds=3.2), row_id=11, seconds=3.06)
    nxt = _file(now + timedelta(seconds=2), row_id=12, seconds=200.0)
    s._current_event, s._playing_key = ended, "ended"
    s._armed_events = {"ended": ended, "nxt": nxt}
    with patch.object(s, "_arm_file_event") as arm:
        s._on_stop("ended")
    arm.assert_not_called()


def test_no_catch_up_while_a_dj_holds_the_files(sched):
    s, _ = sched
    ended, _lost = _ended_with_lost_successor(s)
    s._current_event = s._playing_key = None
    with (
        patch.object(s, "_dj_pauses_files", return_value=True),
        patch.object(s, "_arm_file_event") as arm,
    ):
        s._catch_up_lost_file_row("short", ended)
    arm.assert_not_called()


def test_no_catch_up_when_something_is_queued(sched):
    s, _ = sched
    ended, lost = _ended_with_lost_successor(s)
    s._current_event = s._playing_key = None
    s._queued_ahead = ("long", lost)
    with patch.object(s, "_arm_file_event") as arm:
        s._catch_up_lost_file_row("short", ended)
    arm.assert_not_called()
