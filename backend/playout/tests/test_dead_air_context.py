"""RASTATIME 2026-12-03 (§23.145) - the dead-air alert and its all-clear name
the show in the calendar and a connected DJ."""

from __future__ import annotations

from datetime import UTC, datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock

from rastatime_playout.__main__ import (
    _connected_dj_text,
    _dead_air_context_provider,
    _show_on_air_text,
)
from rastatime_playout.alerts import PlayoutAlerts
from rastatime_playout.dj_auth import DjAuthenticator, RejectThrottle
from rastatime_shared.alerts import settings_from_entries

ADDRESS = "203.0.113.45"


class Clock:
    def __init__(self, start: float = 1_000_000.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now


def _alerts(clock: Clock, seconds: int = 10) -> PlayoutAlerts:
    settings = settings_from_entries({"alerts_dead_air_seconds": str(seconds)})
    alerts = PlayoutAlerts(
        settings_loader=lambda: settings,
        service_checks=[],
        warnings_loader=lambda: [],
        clock=clock,
    )
    alerts.manager = MagicMock()
    return alerts


def _switcher(master: bool = False, show: bool = False):
    return SimpleNamespace(is_master_connected=lambda: master, is_show_connected=lambda: show)


def _accepting_auth() -> DjAuthenticator:
    session = MagicMock()
    session.post.return_value = SimpleNamespace(status_code=200, headers={"icecast-auth-user": "1"})
    allow_list = MagicMock()
    allow_list.allows.return_value = False
    return DjAuthenticator(
        "http://web", session=session, allow_list=allow_list, throttle=RejectThrottle()
    )


# -- the alert texts ------------------------------------------------------------


def test_alert_and_all_clear_carry_the_context():
    clock = Clock()
    alerts = _alerts(clock, seconds=10)
    seen = []

    def provider(started: float) -> str:
        seen.append(started)
        return "Show on air: Morning (06:00-09:00). Show DJ 'dj1' connected."

    alerts.context_provider = provider
    alerts.on_audio_event("blank")
    alerts.manager.raise_alert.assert_called_once_with(
        "dead_air",
        "Dead air",
        "No audio on the broadcast bus for 10 s. Show on air: Morning (06:00-09:00). "
        "Show DJ 'dj1' connected.",
    )
    assert seen == [clock.now - 10]  # the start of the silence
    clock.now += 42
    alerts.on_audio_event("noise")
    alerts.manager.clear_alert.assert_called_once_with(
        "dead_air",
        "Audio is back (after 42 s). Show on air: Morning (06:00-09:00). Show DJ 'dj1' connected.",
    )
    assert seen == [clock.now - 42 - 10]  # not asked again: the all-clear names the same moment


def test_without_provider_the_texts_stay_as_before():
    clock = Clock()
    alerts = _alerts(clock, seconds=8)
    alerts.on_audio_event("blank")
    alerts.manager.raise_alert.assert_called_once_with(
        "dead_air", "Dead air", "No audio on the broadcast bus for 8 s."
    )
    clock.now += 5
    alerts.on_audio_event("noise")
    alerts.manager.clear_alert.assert_called_once_with("dead_air", "Audio is back (after 5 s).")


def test_a_failing_provider_never_stops_the_alert():
    alerts = _alerts(Clock(), seconds=8)

    def broken(_started: float) -> str:
        raise RuntimeError("database gone")

    alerts.context_provider = broken
    alerts.on_audio_event("blank")
    alerts.manager.raise_alert.assert_called_once_with(
        "dead_air", "Dead air", "No audio on the broadcast bus for 8 s."
    )


def test_the_next_silence_asks_again():
    clock = Clock()
    alerts = _alerts(clock)
    answers = iter(["Show on air: A (10:00-11:00).", "Show on air: B (11:00-12:00)."])
    alerts.context_provider = lambda _started: next(answers)
    alerts.on_audio_event("blank")
    alerts.on_audio_event("noise")
    alerts.on_audio_event("blank")
    assert alerts.manager.raise_alert.call_args.args[2].endswith("Show on air: B (11:00-12:00).")


# -- the show in the calendar -------------------------------------------------------


def test_show_text_from_the_calendar_in_station_time():
    start = datetime(2026, 12, 3, 9, 0, tzinfo=UTC)
    end = datetime(2026, 12, 3, 10, 0, tzinfo=UTC)
    asked = []

    def finder(when):
        asked.append(when)
        return ("Morning", start, end)

    text = _show_on_air_text(start.timestamp() + 600, finder=finder)
    local = f"{start.astimezone():%H:%M}-{end.astimezone():%H:%M}"
    assert text == f"Show on air: Morning ({local})."
    assert asked == [datetime(2026, 12, 3, 9, 10, tzinfo=UTC)]


def test_show_text_naive_times_are_utc():
    start = datetime(2026, 12, 3, 9, 0)
    end = datetime(2026, 12, 3, 10, 0)
    text = _show_on_air_text(0.0, finder=lambda _when: ("Morning", start, end))
    aware = start.replace(tzinfo=UTC).astimezone()
    assert text.startswith(f"Show on air: Morning ({aware:%H:%M}-")


def test_no_show_in_the_calendar():
    assert _show_on_air_text(0.0, finder=lambda _when: None) == "No show in the calendar."


# -- the connected DJ ----------------------------------------------------------------


def test_no_dj_connected():
    assert _connected_dj_text(_switcher(), _accepting_auth()) == ""


def test_connected_show_dj_with_the_accepted_login():
    auth = _accepting_auth()
    assert auth.check("show", "dj1", "pw", ADDRESS) == "ok"
    assert auth.last_accepted("show") == "dj1"
    assert auth.last_accepted("master") is None
    assert _connected_dj_text(_switcher(show=True), auth) == "Show DJ 'dj1' connected."


def test_connected_master_without_a_known_login():
    assert (
        _connected_dj_text(_switcher(master=True), _accepting_auth()) == "A Master DJ is connected."
    )


def test_both_sources_and_the_latest_login():
    auth = _accepting_auth()
    auth.check("show", "dj1", "pw", ADDRESS)
    auth.check("show", "dj2", "pw", ADDRESS)
    auth.check("master", "chef", "pw", ADDRESS)
    assert (
        _connected_dj_text(_switcher(master=True, show=True), auth)
        == "Master DJ 'chef' connected. Show DJ 'dj2' connected."
    )


def test_refused_login_is_not_remembered():
    session = MagicMock()
    session.post.return_value = SimpleNamespace(
        status_code=401, headers={"x-rastatime-auth-reason": "not-host"}
    )
    allow_list = MagicMock()
    allow_list.allows.return_value = False
    auth = DjAuthenticator(
        "http://web", session=session, allow_list=allow_list, throttle=RejectThrottle()
    )
    auth.check("show", "intruder", "pw", ADDRESS)
    assert auth.last_accepted("show") is None


# -- the provider ---------------------------------------------------------------------


def test_provider_leaves_out_a_part_that_fails(monkeypatch):
    import rastatime_playout.__main__ as main

    def broken_calendar(_started, finder=None):
        raise RuntimeError("no database")

    monkeypatch.setattr(main, "_show_on_air_text", broken_calendar)
    auth = _accepting_auth()
    auth.check("show", "dj1", "pw", ADDRESS)
    provide = _dead_air_context_provider(_switcher(show=True), auth)
    assert provide(0.0) == "Show DJ 'dj1' connected."


def test_provider_joins_show_and_dj(monkeypatch):
    import rastatime_playout.__main__ as main

    monkeypatch.setattr(main, "_show_on_air_text", lambda _started: "Show on air: X (10:00-11:00).")
    provide = _dead_air_context_provider(_switcher(), _accepting_auth())
    assert provide(0.0) == "Show on air: X (10:00-11:00)."
