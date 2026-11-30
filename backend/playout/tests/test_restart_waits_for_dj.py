"""
RASTATIME 2026-11-30 - a planned Liquidsoap restart waits while a DJ is
connected (BACKLOG "Geplanter Liquidsoap-Neustart an der Sendungsgrenze",
part B).

Since the schedule keeps running under a DJ (standard since 2026-11-30),
file rows start under a DJ too, so a restart armed for the next
file-to-file boundary would cut the DJ off.  On 2026-11-28 22:00 the
restart ran at the show end while the DJ was still connected (the switcher
was already back on the schedule).  The check is "connected" (master or
show), not "on air", and it covers the quiet-moment path as well.
"""

from __future__ import annotations

import logging
from datetime import datetime, timedelta
from datetime import time as dtime
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rastatime_playout import playout_scheduler as ps
from rastatime_playout.engine.interface import PlayoutState
from rastatime_playout.engine.liquidsoap_engine import LiquidsoapPlayoutEngine
from rastatime_playout.liquidsoap_service import NightlyRestartPolicy
from rastatime_playout.player.events import EventKind, FileEvent
from rastatime_playout.source_switcher import SourceState

IN_WINDOW = datetime(2026, 11, 30, 4, 10)
NOON = datetime(2026, 11, 30, 12, 0)


class FakeSwitcher:
    def __init__(self, master=False, show=False, state=SourceState.SCHEDULED):
        self.master = master
        self.show = show
        self.current_state = state

    def is_master_connected(self):
        return self.master

    def is_show_connected(self):
        return self.show


def _file_event(start: datetime, minutes: int = 4, row_id: int = 1) -> FileEvent:
    return FileEvent(
        type=EventKind.FILE,
        start=start,
        end=start + timedelta(minutes=minutes),
        row_id=row_id,
        id=row_id,
        uri="C:/media/a.mp3",
        show_name="night",
        cue_in=0.0,
        cue_out=float(minutes * 60),
        track_title="t",
        artist_name="a",
        replay_gain=None,
        fade_in=0.0,
        fade_out=0.0,
        mime="audio/mpeg",
        filesize=1000,
    )


@pytest.fixture
def sched(monkeypatch):
    engine = MagicMock(spec=LiquidsoapPlayoutEngine)
    engine.get_state.return_value = PlayoutState.STOPPED
    engine.liquidsoap_uptime_seconds.return_value = 5.0
    restart = MagicMock(return_value=True)
    monkeypatch.setattr(ps, "restart_liquidsoap_service", restart)
    monkeypatch.setattr(ps.time, "sleep", lambda _s: None)
    monkeypatch.setattr(
        ps.liquidsoap_health,
        "liquidsoap_process_info",
        MagicMock(return_value=[SimpleNamespace(pid=1, private_mb=900.0, age_seconds=86400.0)]),
    )
    fingerprint = MagicMock(return_value="a")
    s = ps.PlayoutScheduler(
        engine=engine,
        api_client=MagicMock(),
        render_liquidsoap=MagicMock(return_value=True),
        render_settings_fingerprint=fingerprint,
        nightly_restart=NightlyRestartPolicy(start=dtime(4, 0), quiet_margin_seconds=300),
    )
    s.reset_gates = MagicMock()
    s._confirm_liquidsoap_stays_up = MagicMock(return_value=True)
    s._after_liquidsoap_restart = MagicMock()
    switcher = FakeSwitcher()
    s._switcher = switcher
    s._test = {"restart": restart, "engine": engine, "switcher": switcher, "fp": fingerprint}
    return s


def _quiet_file_start(sched, monkeypatch):
    monkeypatch.setattr(sched, "_ensure_file_cached", lambda e: "C:/cache/a.mp3")
    for name in (
        "_cue_item_start",
        "_notify_media_started",
        "_close_predecessor_source",
        "_arm_stop_timer",
    ):
        if hasattr(sched, name):
            monkeypatch.setattr(sched, name, MagicMock())


@pytest.mark.parametrize(
    ("master", "show", "connected"),
    [(False, False, False), (True, False, True), (False, True, True), (True, True, True)],
)
def test_connected_means_master_or_show(sched, master, show, connected):
    sched._test["switcher"].master = master
    sched._test["switcher"].show = show
    assert sched._dj_connected() is connected


def test_connected_not_on_air_still_counts(sched):
    """2026-11-28 22:00: switcher back on SCHEDULED, DJ still connected."""
    sched._test["switcher"].show = True
    sched._test["switcher"].current_state = SourceState.SCHEDULED
    assert not sched._dj_on_air()
    assert sched._dj_connected()


def test_no_switcher_or_a_failing_one_is_not_connected(sched):
    sched._switcher = None
    assert not sched._dj_connected()
    broken = MagicMock()
    broken.is_master_connected.side_effect = RuntimeError("x")
    sched._switcher = broken
    assert not sched._dj_connected()


def test_boundary_restart_waits_while_a_dj_is_connected(sched, monkeypatch, caplog):
    sched._boundary_restart_pending = "memory 3072 MB >= hard limit 3072 MB"
    sched._test["switcher"].show = True
    _quiet_file_start(sched, monkeypatch)
    row_start = datetime.utcnow()
    sched._current_event = _file_event(row_start - timedelta(minutes=4))
    with caplog.at_level(logging.WARNING):
        sched._on_file_start("k1", _file_event(row_start, row_id=2))
        sched._on_file_start("k2", _file_event(row_start + timedelta(minutes=4), row_id=3))
    sched._test["restart"].assert_not_called()
    assert sched._boundary_restart_pending  # still armed
    waits = [r for r in caplog.records if "waits: a DJ is connected" in r.getMessage()]
    assert len(waits) == 1  # logged once per wait
    # the DJ disconnects: the next file-to-file boundary restarts
    sched._test["switcher"].show = False
    sched._on_file_start("k3", _file_event(row_start + timedelta(minutes=8), row_id=4))
    sched._test["restart"].assert_called_once()
    assert sched._boundary_restart_pending is None


def test_quiet_moment_restart_waits_while_a_dj_is_connected_and_is_not_armed(sched):
    """A DJ show without file rows looks quiet - it must not restart."""
    sched._test["switcher"].master = True
    assert not sched._maybe_nightly_restart(now_local=IN_WINDOW)
    sched._test["restart"].assert_not_called()
    assert sched._boundary_restart_pending is None  # re-checked, not armed
    assert sched._nightly_restart_done is None
    sched._test["switcher"].master = False
    assert sched._maybe_nightly_restart(now_local=IN_WINDOW + timedelta(minutes=1))
    sched._test["restart"].assert_called_once()


def test_hard_limit_waits_for_the_dj_too(sched):
    ps.liquidsoap_health.liquidsoap_process_info.return_value = [
        SimpleNamespace(pid=1, private_mb=3100.0, age_seconds=3 * 3600)
    ]
    sched._test["switcher"].show = True
    assert not sched._maybe_nightly_restart(now_local=NOON)
    sched._test["restart"].assert_not_called()


def test_settings_restart_waits_while_a_dj_is_connected(sched):
    assert sched._maybe_settings_restart(NOON) is False  # baseline
    sched._test["fp"].return_value = "b"
    sched._test["switcher"].show = True
    assert sched._maybe_settings_restart(NOON + timedelta(minutes=2)) is False
    sched._test["restart"].assert_not_called()
    assert sched._boundary_restart_pending is None
    assert sched._settings_restart_attempted_at is None  # no 30-minute hold
    sched._test["switcher"].show = False
    assert sched._maybe_settings_restart(NOON + timedelta(minutes=3)) is True
    sched._test["restart"].assert_called_once()


def test_wait_is_logged_again_for_the_next_dj(sched, caplog):
    sw = sched._test["switcher"]
    with caplog.at_level(logging.WARNING):
        sw.show = True
        assert sched._restart_waits_for_dj("r")
        assert sched._restart_waits_for_dj("r")
        sw.show = False
        assert not sched._restart_waits_for_dj("r")
        sw.master = True
        assert sched._restart_waits_for_dj("r")
    waits = [r for r in caplog.records if "waits: a DJ is connected" in r.getMessage()]
    assert len(waits) == 2
