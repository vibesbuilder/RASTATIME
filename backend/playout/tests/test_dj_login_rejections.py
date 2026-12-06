"""
RASTATIME 2026-12-01 - runs of rejected DJ logins and the preflight warning
``dj_login_rejections`` (BACKLOG "Abgelehnte DJ-Logins treiben Liquidsoaps
Speicher hoch", idea d).

Every rejected harbor login costs Liquidsoap memory; an encoder that keeps
reconnecting before or after its show (2026-11-24: 26 min, 2026-11-28:
68 min) warns after 15 min with at least 100 attempts.  The warning names
the source and the login, never the address.
"""

from __future__ import annotations

import json
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rastatime_playout.alerts import PREFLIGHT_TITLES
from rastatime_playout.dj_auth import DjAuthenticator, RejectionRuns, RejectThrottle
from rastatime_playout.preflight import PreflightChecker

ADDRESS = "203.0.113.45"
TYPE = PreflightChecker.WARNING_TYPE_DJ_LOGIN_REJECTIONS


class Clock:
    def __init__(self, start: float = 1000.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now


def _runs(clock: Clock) -> RejectionRuns:
    return RejectionRuns(clock=clock, wall=lambda: 1764579600.0)  # 2025-12-01 10:00 local-ish


def _dial(runs: RejectionRuns, clock: Clock, *, every: float, count: int, **kw) -> None:
    for _ in range(count):
        runs.record(
            kw.get("source", "show"),
            kw.get("user", "dj1"),
            kw.get("address", ADDRESS),
            kw.get("reason", "not-host"),
        )
        clock.now += every


# -- RejectionRuns -----------------------------------------------------------


def test_a_long_run_is_sustained_without_the_address():
    clock = Clock()
    runs = _runs(clock)
    _dial(runs, clock, every=2.1, count=500)  # ~17.5 min
    rows = runs.sustained(900, 100)
    assert len(rows) == 1
    row = rows[0]
    assert row["source"] == "show" and row["login"] == "dj1" and row["count"] == 500
    assert row["seconds"] >= 900 and row["reason"] == "not-host"
    assert ADDRESS not in json.dumps(rows)


def test_short_runs_and_few_attempts_are_not_sustained():
    clock = Clock()
    runs = _runs(clock)
    _dial(runs, clock, every=2.0, count=185)  # 6 min, like a DJ dialling in early
    assert runs.sustained(900, 100) == []
    clock2 = Clock()
    runs2 = _runs(clock2)
    _dial(runs2, clock2, every=240.0, count=6)  # 20 min, but only 6 attempts
    assert runs2.sustained(900, 100) == []


def test_a_pause_of_more_than_five_minutes_starts_a_new_run():
    clock = Clock()
    runs = _runs(clock)
    _dial(runs, clock, every=2.0, count=300)  # 10 min
    clock.now += 301
    _dial(runs, clock, every=2.0, count=300)  # another 10 min
    assert runs.sustained(900, 100) == []
    assert runs.sustained(500, 100)[0]["count"] == 300


def test_a_run_that_ended_is_no_longer_reported():
    clock = Clock()
    runs = _runs(clock)
    _dial(runs, clock, every=2.0, count=600)
    assert runs.sustained(900, 100)
    clock.now += 301
    assert runs.sustained(900, 100) == []


def test_an_accepted_login_ends_the_run():
    clock = Clock()
    runs = _runs(clock)
    _dial(runs, clock, every=2.0, count=600)
    runs.accepted("show", "dj1", ADDRESS)
    assert runs.sustained(900, 100) == []


def test_runs_are_kept_apart_by_source_login_and_address():
    clock = Clock()
    runs = _runs(clock)
    for _ in range(500):
        runs.record("show", "dj1", ADDRESS, "not-host")
        runs.record("show", "dj1", "198.51.100.7", "not-host")
        runs.record("master", "dj1", ADDRESS, "bad-password")
        runs.record("show", "dj2", ADDRESS, "no-show")
        clock.now += 2.0
    rows = runs.sustained(900, 100)
    assert len(rows) == 4
    assert {(r["source"], r["login"]) for r in rows} == {
        ("show", "dj1"),
        ("master", "dj1"),
        ("show", "dj2"),
    }


def test_largest_run_first():
    clock = Clock()
    runs = _runs(clock)
    for _ in range(600):
        runs.record("show", "small", ADDRESS, "not-host")
        runs.record("show", "big", ADDRESS, "not-host")
        runs.record("show", "big", ADDRESS, "not-host")
        clock.now += 2.0
    assert [r["login"] for r in runs.sustained(900, 100)] == ["big", "small"]


def test_recording_never_raises():
    def broken():
        raise RuntimeError("clock")

    runs = RejectionRuns(clock=broken)
    runs.record("show", "dj1", ADDRESS, "not-host")  # no exception
    runs.accepted("show", "dj1", ADDRESS)


# -- DjAuthenticator records its rejections ----------------------------------


def _session(status=401, header=None, reason=None, exc=None):
    session = MagicMock()
    if exc is not None:
        session.post.side_effect = exc
        return session
    headers = {}
    if header is not None:
        headers["icecast-auth-user"] = header
    if reason is not None:
        headers["x-rastatime-auth-reason"] = reason
    session.post.return_value = SimpleNamespace(status_code=status, headers=headers)
    return session


def _auth(session, runs, allow=False):
    allow_list = MagicMock()
    allow_list.allows.return_value = allow
    return DjAuthenticator(
        "http://web", session=session, runs=runs, allow_list=allow_list, throttle=RejectThrottle()
    )


@pytest.fixture
def recorded():
    runs = MagicMock(spec=RejectionRuns)
    return runs


@pytest.mark.parametrize("reason", ["not-host", "no-show"])
def test_refusal_without_password_check_is_recorded(recorded, reason):
    auth = _auth(_session(reason=reason), recorded)
    assert auth.check("show", "dj1", "pw", ADDRESS) == "denied"
    recorded.record.assert_called_once_with("show", "dj1", ADDRESS, reason)


def test_wrong_password_is_recorded(recorded):
    auth = _auth(_session(reason="bad-password"), recorded)
    assert auth.check("master", "chef", "wrong", ADDRESS) == "denied"
    recorded.record.assert_called_once_with("master", "chef", ADDRESS, "bad-password")


def test_wrong_password_from_an_allowed_address_is_recorded(recorded):
    auth = _auth(_session(reason="bad-password"), recorded, allow=True)
    assert auth.check("show", "dj1", "wrong", ADDRESS) == "denied"
    recorded.record.assert_called_once_with("show", "dj1", ADDRESS, "bad-password")


def test_empty_password_is_recorded(recorded):
    auth = _auth(_session(), recorded)
    assert auth.check("show", "dj1", "", ADDRESS) == "denied"
    recorded.record.assert_called_once_with("show", "dj1", ADDRESS, "empty")


def test_braked_address_is_recorded(recorded):
    session = _session(reason="bad-password")
    auth = _auth(session, recorded)
    for i in range(5):
        auth.check("show", "dj1", f"wrong{i}", ADDRESS)  # five different guesses
    recorded.reset_mock()
    assert auth.check("show", "dj1", "wrong", ADDRESS) == "denied"
    recorded.record.assert_called_once_with("show", "dj1", ADDRESS, "brake")


def test_accepted_login_ends_its_run(recorded):
    auth = _auth(_session(status=200, header="1"), recorded)
    assert auth.check("show", "dj1", "pw", ADDRESS) == "ok"
    recorded.accepted.assert_called_once_with("show", "dj1", ADDRESS)
    recorded.record.assert_not_called()


def test_unreachable_web_application_and_unknown_source_are_not_recorded(recorded):
    auth = _auth(_session(exc=OSError("down")), recorded)
    assert auth.check("show", "dj1", "pw", ADDRESS) == "error"
    assert auth.check("bogus", "dj1", "pw", ADDRESS) == "denied"
    recorded.record.assert_not_called()


def test_authenticator_shares_its_runs():
    runs = RejectionRuns()
    assert DjAuthenticator("http://web", runs=runs).runs is runs
    assert isinstance(DjAuthenticator("http://web").runs, RejectionRuns)


# -- preflight warning -------------------------------------------------------


def _checker(runs, monkeypatch):
    c = PreflightChecker(api_client=MagicMock(), rejection_runs=runs)
    submitted = {}
    monkeypatch.setattr(c, "_submit_warnings", lambda t, run_id, w: submitted.__setitem__(t, w))
    return c, submitted


def test_scan_warns_about_a_long_run_without_the_address(monkeypatch):
    clock = Clock()
    runs = _runs(clock)
    _dial(runs, clock, every=2.1, count=500, user="school-dj")
    c, submitted = _checker(runs, monkeypatch)
    c._scan_dj_login_rejections()
    (warning,) = submitted[TYPE]
    detail = warning["detail"]
    assert warning["severity"] == "warning"
    assert detail["source"] == "show" and detail["login"] == "school-dj"
    assert detail["count"] == 500 and detail["minutes"] == 17
    assert detail["reason"] == "not-host"
    assert "not a host of the show on air" in detail["message"]
    assert "Show login 'school-dj' rejected 500 times in 17 min" in detail["message"]
    assert ADDRESS not in json.dumps(warning)


def test_alert_text_keeps_the_advice_within_200_characters(monkeypatch):
    clock = Clock()
    runs = _runs(clock)
    _dial(runs, clock, every=0.3, count=3846, user="firstname.lastname")
    c, submitted = _checker(runs, monkeypatch)
    c._scan_dj_login_rejections()
    message = submitted[TYPE][0]["detail"]["message"]
    assert len(message) <= 200, len(message)
    assert message.endswith("ask the DJ to stop it.")


def test_master_source_and_unknown_reason(monkeypatch):
    clock = Clock()
    runs = _runs(clock)
    _dial(runs, clock, every=2.0, count=500, source="master", reason="implausible-hold")
    c, submitted = _checker(runs, monkeypatch)
    c._scan_dj_login_rejections()
    message = submitted[TYPE][0]["detail"]["message"]
    assert message.startswith("Master login 'dj1'")
    assert "(implausible-hold)" in message


def test_scan_clears_when_nothing_is_going_on(monkeypatch):
    clock = Clock()
    runs = _runs(clock)
    _dial(runs, clock, every=2.0, count=185)
    c, submitted = _checker(runs, monkeypatch)
    c._scan_dj_login_rejections()
    assert submitted[TYPE] == []


def test_scan_without_runs_submits_nothing(monkeypatch):
    c, submitted = _checker(None, monkeypatch)
    c._scan_dj_login_rejections()
    assert TYPE not in submitted


def test_scan_once_includes_the_new_scan(monkeypatch):
    c, _ = _checker(RejectionRuns(), monkeypatch)
    called = []
    for name in (
        "_scan_linein_devices",
        "_scan_liquidsoap_health",
        "_scan_storage_root",
        "_scan_stereotool",
        "_scan_autoplaylist_missing",
        "_scan_imports_failed",
        "_scan_auto_dj_buffer",
    ):
        monkeypatch.setattr(c, name, lambda: None)
    monkeypatch.setattr(c, "_scan_dj_login_rejections", lambda: called.append(True))
    c.scan_once()
    assert called == [True]


def test_alert_has_a_title():
    assert PREFLIGHT_TITLES[TYPE] == "DJ login rejected again and again"
