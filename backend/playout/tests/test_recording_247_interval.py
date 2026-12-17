"""
RASTATIME 2026-12-17 (§23.170) - the piece length of the 24/7 recorder:
the engine pushes the three interactive floats in a safe order, the
scheduler pushes them once per change and again after a Liquidsoap restart.
"""

from __future__ import annotations

import json
from unittest.mock import MagicMock, patch

import rastatime_playout.playout_scheduler as ps
from rastatime_playout.engine.interface import PlayoutState
from rastatime_playout.engine.liquidsoap_engine import LiquidsoapPlayoutEngine
from rastatime_playout.engine.liquidsoap_telnet import LiquidsoapTelnetClient

PLAN_15 = json.dumps([{"from": "2026-12-17T15:00:00Z", "minutes": 15}])
PLAN_10 = json.dumps(
    [
        {"from": "2026-12-17T15:00:00Z", "minutes": 15},
        {"from": "2026-12-17T17:00:00Z", "minutes": 10},
    ]
)


def _engine():
    telnet = MagicMock(spec=LiquidsoapTelnetClient)
    telnet._host, telnet._port = "127.0.0.1", 1234
    # Liquidsoap 2.4.6's answer (measured 2026-12-17)
    telnet.var_set.side_effect = lambda name, value: f"Variable {name} set."
    return LiquidsoapPlayoutEngine(telnet_client=telnet), telnet


def test_engine_sends_length_then_instant_then_new_length():
    engine, telnet = _engine()
    assert engine.recording_247_interval(15.0, 10.0, 1797526800.0) is True
    assert [c.args for c in telnet.var_set.call_args_list] == [
        ("rec247.minutes", "15.0"),
        ("rec247.change_at", "1797526800.0"),
        ("rec247.change_minutes", "10.0"),
    ]


def test_engine_is_fail_soft_and_says_so():
    engine, telnet = _engine()
    telnet.var_set.side_effect = ConnectionError("down")
    assert engine.recording_247_interval(60.0, 0.0, 0.0) is False


def test_engine_reports_a_variable_liquidsoap_does_not_know(caplog):
    # an older script without the variables (§23.171): not counted as pushed
    engine, telnet = _engine()
    telnet.var_set.side_effect = lambda name, value: "Syntax error or variable not found."
    with caplog.at_level("WARNING"):
        assert engine.recording_247_interval(15.0, 10.0, 1797526800.0) is False
    assert telnet.var_set.call_count == 1
    assert "rec247.minutes not set" in caplog.text
    assert "Syntax error or variable not found." in caplog.text


def test_engine_wants_the_answer_for_its_own_variable():
    engine, telnet = _engine()
    # an answer that names another variable does not count
    telnet.var_set.side_effect = lambda name, value: "Variable rec247.minutes set."
    assert engine.recording_247_interval(15.0, 10.0, 1797526800.0) is False
    assert [c.args[0] for c in telnet.var_set.call_args_list] == [
        "rec247.minutes",
        "rec247.change_at",
    ]


def test_scheduler_pushes_again_after_an_unconfirmed_answer(monkeypatch):
    s, engine = _scheduler(monkeypatch)
    s.set_247_interval_reader(lambda: PLAN_15)
    engine.recording_247_interval.return_value = False
    _refresh(s)
    engine.recording_247_interval.return_value = True
    _refresh(s)
    _refresh(s)
    assert engine.recording_247_interval.call_count == 2


def _scheduler(monkeypatch):
    monkeypatch.setattr(ps.liquidsoap_health, "liquidsoap_process_info", lambda: [])
    engine = MagicMock(spec=LiquidsoapPlayoutEngine)
    engine.get_state.return_value = PlayoutState.STOPPED
    engine.recording_247_interval.return_value = True
    with patch("rastatime_playout.playout_scheduler.FfmpegLineinCapture"):
        s = ps.PlayoutScheduler(engine=engine, api_client=MagicMock())
    return s, engine


def _refresh(sched):
    with patch("rastatime_playout.playout_scheduler.get_schedule", return_value={}):
        sched.refresh()
    sched._cancel_all_timers()


def test_without_reader_nothing_is_pushed(monkeypatch):
    s, engine = _scheduler(monkeypatch)
    _refresh(s)
    engine.recording_247_interval.assert_not_called()


def test_pushed_once_per_change(monkeypatch):
    s, engine = _scheduler(monkeypatch)
    plan = [""]
    s.set_247_interval_reader(lambda: plan[0])
    _refresh(s)
    _refresh(s)
    engine.recording_247_interval.assert_called_once_with(60.0, 0.0, 0.0)
    plan[0] = PLAN_15
    _refresh(s)
    _refresh(s)
    assert engine.recording_247_interval.call_count == 2
    assert engine.recording_247_interval.call_args.args == (60.0, 15.0, 1797519600.0)
    plan[0] = PLAN_10
    _refresh(s)
    assert engine.recording_247_interval.call_args.args == (15.0, 10.0, 1797526800.0)


def test_a_failed_push_is_repeated(monkeypatch):
    s, engine = _scheduler(monkeypatch)
    s.set_247_interval_reader(lambda: PLAN_15)
    engine.recording_247_interval.return_value = False
    _refresh(s)
    engine.recording_247_interval.return_value = True
    _refresh(s)
    _refresh(s)
    assert engine.recording_247_interval.call_count == 2


def test_a_reader_error_pushes_nothing(monkeypatch):
    s, engine = _scheduler(monkeypatch)

    def broken():
        raise RuntimeError("db down")

    s.set_247_interval_reader(broken)
    _refresh(s)
    engine.recording_247_interval.assert_not_called()


def test_a_liquidsoap_restart_pushes_again(monkeypatch):
    s, engine = _scheduler(monkeypatch)
    s.set_247_interval_reader(lambda: PLAN_15)
    _refresh(s)
    assert s._rec247_pushed == (60.0, 15.0, 1797519600.0)
    s._rec247_pushed = None  # what the restart re-init does
    _refresh(s)
    assert engine.recording_247_interval.call_count == 2
