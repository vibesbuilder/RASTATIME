"""
RASTATIME 2026-09-05 — liquidsoap_service: boot-window restart,
nightly restart policy, nssm restart wrapper.
"""

from __future__ import annotations

from datetime import date, datetime
from datetime import time as dtime
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rastatime_playout import liquidsoap_service as svc

# --------------------------------------------------------------------
# boot window
# --------------------------------------------------------------------


def test_within_boot_window_uses_uptime():
    assert svc.within_boot_window(30.0)
    assert svc.within_boot_window(599.0)
    assert not svc.within_boot_window(600.0)
    assert not svc.within_boot_window(3600.0)
    assert not svc.within_boot_window(None) or svc.system_uptime_seconds() is not None


def test_boot_restart_env_switch(monkeypatch):
    monkeypatch.delenv(svc.BOOT_RESTART_ENV, raising=False)
    assert svc.boot_restart_enabled()
    monkeypatch.setenv(svc.BOOT_RESTART_ENV, "0")
    assert not svc.boot_restart_enabled()
    monkeypatch.setenv(svc.BOOT_RESTART_ENV, "off")
    assert not svc.boot_restart_enabled()


# --------------------------------------------------------------------
# nightly policy
# --------------------------------------------------------------------


@pytest.mark.parametrize("raw", ["off", "0", "", "none", "false"])
def test_policy_disabled_values(raw):
    policy = svc.NightlyRestartPolicy.from_env(raw)
    assert not policy.enabled
    assert not policy.due(datetime(2026, 9, 6, 4, 5), None)


def test_policy_garbage_disables_with_warning(caplog):
    policy = svc.NightlyRestartPolicy.from_env("quarter past four")
    assert not policy.enabled


def test_policy_default_is_four_in_the_morning(monkeypatch):
    monkeypatch.delenv(svc.NIGHTLY_RESTART_ENV, raising=False)
    policy = svc.NightlyRestartPolicy.from_env()
    assert policy.start == dtime(4, 0)
    assert policy.window_minutes == 60


def test_policy_due_only_inside_window_and_once_per_day():
    policy = svc.NightlyRestartPolicy(start=dtime(4, 0))
    assert not policy.due(datetime(2026, 9, 6, 3, 59), None)
    assert policy.due(datetime(2026, 9, 6, 4, 0), None)
    assert policy.due(datetime(2026, 9, 6, 4, 59), None)
    assert not policy.due(datetime(2026, 9, 6, 5, 0), None)
    # already done today -> not due; done yesterday -> due again
    assert not policy.due(datetime(2026, 9, 6, 4, 10), date(2026, 9, 6))
    assert policy.due(datetime(2026, 9, 6, 4, 10), date(2026, 9, 5))


# --------------------------------------------------------------------
# nssm restart wrapper
# --------------------------------------------------------------------


def _runner_factory(results, installed=True):
    """
    ``calls`` records the restart invocations only.  The ``nssm status``
    probe that precedes them (2026-11-02) answers 0 (installed) or 3 with
    "Can't open service!" (not installed) without consuming ``results``.
    """
    calls = []

    def runner(argv, **kwargs):
        if len(argv) > 1 and argv[1] == "status":
            if installed:
                return SimpleNamespace(returncode=0, stdout="SERVICE_RUNNING", stderr="")
            return SimpleNamespace(returncode=3, stdout="", stderr="Can't open service!")
        calls.append(argv)
        code = results.pop(0)
        return SimpleNamespace(returncode=code, stdout="", stderr="boom" if code else "")

    return runner, calls


def test_restart_skips_a_service_that_is_not_installed(tmp_path, caplog):
    """Fresh install between INSTALL 9d and 9h: INFO, no restart attempt."""
    nssm = tmp_path / "nssm.exe"
    nssm.write_bytes(b"x")
    runner, calls = _runner_factory([0], installed=False)
    with caplog.at_level("INFO"):
        ok = svc.restart_liquidsoap_service(
            "test", nssm_exe=str(nssm), service="SVC", runner=runner, sleep=lambda _s: None
        )
    assert ok is False
    assert calls == []
    assert any("not installed yet" in r.getMessage() for r in caplog.records)
    assert not any(r.levelname == "ERROR" for r in caplog.records)


def test_service_installed_probe_outcomes(tmp_path):
    nssm = tmp_path / "nssm.exe"
    nssm.write_bytes(b"x")
    runner, _ = _runner_factory([], installed=True)
    assert (
        svc.liquidsoap_service_installed(nssm_exe=str(nssm), service="SVC", runner=runner) is True
    )
    runner, _ = _runner_factory([], installed=False)
    assert (
        svc.liquidsoap_service_installed(nssm_exe=str(nssm), service="SVC", runner=runner) is False
    )
    # unknown answers never block a restart
    odd = lambda argv, **kw: SimpleNamespace(returncode=1, stdout="", stderr="odd")  # noqa: E731
    assert svc.liquidsoap_service_installed(nssm_exe=str(nssm), service="SVC", runner=odd) is None
    assert svc.liquidsoap_service_installed(nssm_exe=str(tmp_path / "missing.exe")) is None


def test_restart_success_first_try(tmp_path):
    nssm = tmp_path / "nssm.exe"
    nssm.write_bytes(b"x")
    runner, calls = _runner_factory([0])
    slept = []
    ok = svc.restart_liquidsoap_service(
        "test",
        nssm_exe=str(nssm),
        service="SVC",
        runner=runner,
        sleep=slept.append,
    )
    assert ok
    assert calls == [[str(nssm), "restart", "SVC"]]
    assert slept == []


def test_restart_retries_then_succeeds(tmp_path):
    nssm = tmp_path / "nssm.exe"
    nssm.write_bytes(b"x")
    runner, calls = _runner_factory([1, 1, 0])
    slept = []
    ok = svc.restart_liquidsoap_service(
        "test",
        nssm_exe=str(nssm),
        service="SVC",
        runner=runner,
        sleep=slept.append,
        retry_delay=0.1,
    )
    assert ok
    assert len(calls) == 3
    assert slept == [0.1, 0.1]


def test_restart_gives_up_after_attempts(tmp_path):
    nssm = tmp_path / "nssm.exe"
    nssm.write_bytes(b"x")
    runner, calls = _runner_factory([1, 1, 1])
    ok = svc.restart_liquidsoap_service(
        "test",
        nssm_exe=str(nssm),
        service="SVC",
        runner=runner,
        sleep=lambda _s: None,
    )
    assert not ok
    assert len(calls) == 3


def test_restart_without_nssm_binary_is_false(tmp_path):
    runner, calls = _runner_factory([0])
    ok = svc.restart_liquidsoap_service(
        "test",
        nssm_exe=str(tmp_path / "missing.exe"),
        runner=runner,
    )
    assert not ok
    assert calls == []


def test_restart_runner_exception_is_swallowed(tmp_path):
    nssm = tmp_path / "nssm.exe"
    nssm.write_bytes(b"x")

    def runner(argv, **kwargs):
        raise OSError("no")

    ok = svc.restart_liquidsoap_service(
        "test",
        nssm_exe=str(nssm),
        runner=runner,
        attempts=1,
    )
    assert not ok


# --------------------------------------------------------------------
# 2026-11-30 - start after a slow stop (SERVICE_STOP_PENDING)
# --------------------------------------------------------------------


def _slow_stop_runner(states, restart_codes, start_codes=(0,)):
    """
    ``nssm status`` answers from ``states``: the first answer belongs to the
    "installed?" probe before the restart, the rest to the slow-stop path
    (the last state repeats).  ``calls`` records restart and start in order.
    """
    states = list(states)
    restart_codes = list(restart_codes)
    start_codes = list(start_codes)
    calls = []

    def runner(argv, **kwargs):
        verb = argv[1]
        if verb == "status":
            state = states.pop(0) if len(states) > 1 else states[0]
            if state is None:
                return SimpleNamespace(returncode=1, stdout="", stderr="odd")
            # some NSSM builds print UTF-16 - NULs between the characters
            return SimpleNamespace(returncode=0, stdout="\x00".join(state) + "\r\n", stderr="")
        calls.append(verb)
        if verb == "restart":
            code = restart_codes.pop(0)
            text = "SVC: Unexpected status SERVICE_STOP_PENDING in response to STOP control."
            return SimpleNamespace(returncode=code, stdout="", stderr=text if code else "")
        code = start_codes.pop(0)
        return SimpleNamespace(returncode=code, stdout="", stderr="no" if code else "")

    return runner, calls


def _restart(tmp_path, runner, slept, verify=None, attempts=3):
    nssm = tmp_path / "nssm.exe"
    nssm.write_bytes(b"x")
    return svc.restart_liquidsoap_service(
        "test",
        nssm_exe=str(nssm),
        service="SVC",
        runner=runner,
        sleep=slept.append,
        verify=verify,
        attempts=attempts,
    )


def test_status_reader_parses_utf16_and_rejects_odd_answers(tmp_path):
    runner, _ = _slow_stop_runner(["SERVICE_STOP_PENDING"], [])
    assert svc.liquidsoap_service_status(runner=runner) == "SERVICE_STOP_PENDING"
    runner, _ = _slow_stop_runner(["SERVICE_STOPPED"], [])
    assert svc.liquidsoap_service_status(runner=runner) == "SERVICE_STOPPED"
    runner, _ = _slow_stop_runner([None], [])
    assert svc.liquidsoap_service_status(runner=runner) is None

    def boom(argv, **kwargs):
        raise OSError("no")

    assert svc.liquidsoap_service_status(runner=boom) is None


def test_stop_pending_waits_for_stopped_then_starts(tmp_path, caplog):
    """2026-11-28 22:00: nssm gave up at 2.85 s, the kill came at 3.03 s."""
    verify = MagicMock(return_value=False)
    runner, calls = _slow_stop_runner(
        ["SERVICE_RUNNING", "SERVICE_STOP_PENDING", "SERVICE_STOP_PENDING", "SERVICE_STOPPED"],
        [1],
    )
    slept = []
    with caplog.at_level("WARNING"):
        assert _restart(tmp_path, runner, slept, verify=verify)
    assert calls == ["restart", "start"]
    assert slept == [svc.STOP_POLL_SECONDS, svc.STOP_POLL_SECONDS]
    verify.assert_not_called()  # started by us - no 30 s wait for nobody
    assert any("starting it" in r.getMessage() for r in caplog.records)


def test_already_stopped_is_started_at_once(tmp_path):
    runner, calls = _slow_stop_runner(["SERVICE_RUNNING", "SERVICE_STOPPED"], [1])
    slept = []
    assert _restart(tmp_path, runner, slept)
    assert calls == ["restart", "start"]
    assert slept == []


def test_running_after_a_failed_restart_keeps_the_old_verification(tmp_path):
    """2026-09-07 case (SERVICE_PAUSED / running): no start, verify decides."""
    verify = MagicMock(return_value=True)
    runner, calls = _slow_stop_runner(["SERVICE_RUNNING"], [1])
    slept = []
    assert _restart(tmp_path, runner, slept, verify=verify)
    assert calls == ["restart"]
    verify.assert_called_once()
    assert slept == []


@pytest.mark.parametrize("state", ["SERVICE_START_PENDING", "SERVICE_PAUSED", None])
def test_other_states_do_not_start(tmp_path, state):
    runner, calls = _slow_stop_runner(["SERVICE_RUNNING", state], [1, 0])
    slept = []
    assert _restart(tmp_path, runner, slept, verify=MagicMock(return_value=False))
    assert calls == ["restart", "restart"]  # retried exactly as before
    assert slept == [svc.RESTART_RETRY_DELAY_SECONDS]


def test_stop_that_never_finishes_falls_back_to_the_retries(tmp_path, caplog):
    runner, calls = _slow_stop_runner(["SERVICE_RUNNING", "SERVICE_STOP_PENDING"], [1, 0])
    slept = []
    with caplog.at_level("ERROR"):
        assert _restart(tmp_path, runner, slept, verify=MagicMock(return_value=False))
    assert calls == ["restart", "restart"]
    polls = int(svc.STOP_WAIT_SECONDS / svc.STOP_POLL_SECONDS)
    assert slept == [svc.STOP_POLL_SECONDS] * polls + [svc.RESTART_RETRY_DELAY_SECONDS]
    assert any("did not reach SERVICE_STOPPED" in r.getMessage() for r in caplog.records)


def test_failed_start_still_asks_verify(tmp_path):
    verify = MagicMock(return_value=True)
    runner, calls = _slow_stop_runner(["SERVICE_RUNNING", "SERVICE_STOPPED"], [1], start_codes=[1])
    slept = []
    assert _restart(tmp_path, runner, slept, verify=verify)
    assert calls == ["restart", "start"]
    verify.assert_called_once()


def test_successful_restart_never_reads_the_state(tmp_path):
    runner, calls = _slow_stop_runner(["SERVICE_RUNNING"], [0])
    seen = []

    def counting(argv, **kwargs):
        seen.append(argv[1])
        return runner(argv, **kwargs)

    assert _restart(tmp_path, counting, [])
    assert seen == ["status", "restart"]  # only the "installed?" probe
