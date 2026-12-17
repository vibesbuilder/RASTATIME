"""
RASTATIME 2026-12-17 (§23.169) - the file name of a show recording from the
template under Settings -> Local Machine -> Show Recording: blocks, names in
four languages, the 12-hour clock, empty show values, Windows rules, the
preview of the settings page and the name the playout asks for.
"""

import json
import re
from datetime import datetime
from pathlib import Path

import pytest
from django.conf import settings
from django.test import RequestFactory
from rest_framework.test import APIRequestFactory

from .. import recording_name as rn

KEY = {"HTTP_AUTHORIZATION": "Api-Key " + str(settings.CONFIG.general.api_key)}
REPO = Path(__file__).resolve().parents[4]
#: Sunday, 7 March 2027, 19:05:00 - day and month below ten, an evening hour
WHEN = datetime(2027, 3, 7, 19, 5, 0)
SHOW = {"show": "Show A", "genre": "Jazz", "category": "Music", "type": "Live"}


def test_the_default_template_gives_the_name_the_recorder_always_wrote():
    assert rn.render(rn.DEFAULT_TEMPLATE, WHEN, SHOW) == "2027-03-07 19-05-00 - Show A"


@pytest.mark.parametrize(
    ("template", "expected"),
    [
        ("{YYYY}{MM}{DD}", "20270307"),
        ("{DD}.{MM}.{YYYY}", "07.03.2027"),
        ("{DD}-{MM}-{YYYY}", "07-03-2027"),
        ("{YY}-{MM}-{DD}", "27-03-07"),
        ("{DD}{MM}{YYYY}", "07032027"),
        ("{MM}{DD}{YYYY}", "03072027"),
        ("{MM}-{DD}-{YYYY}", "03-07-2027"),
        ("{MMMM} {DD}, {YYYY}", "March 07, 2027"),
        ("{D}. {MMMM} {YYYY}", "7. March 2027"),
        ("{dddd}, {DD}. {MMMM} {YYYY}", "Sunday, 07. March 2027"),
        ("{M}-{D} {MMM} {ddd}", "3-7 Mar Sun"),
        ("{hh}-{mm}-{ss}", "19-05-00"),
        ("{hh}{mm}", "1905"),
        ("{hh}.{mm}", "19.05"),
        ("{h}h{mm}", "19h05"),
        ("{hh12}-{mm} {AM}", "07-05 PM"),
        ("{h12}.{mm}{am}", "7.05pm"),
    ],
)
def test_date_and_time_blocks(template, expected):
    assert rn.render(template, WHEN, SHOW) == expected


def test_twelve_hour_clock_around_midnight_and_noon():
    def at(hour):
        return rn.render("{hh12} {h12} {AM} {am}", WHEN.replace(hour=hour), SHOW)

    assert at(0) == "12 12 AM am"
    assert at(9) == "09 9 AM am"
    assert at(12) == "12 12 PM pm"
    assert at(23) == "11 11 PM pm"


@pytest.mark.parametrize(
    ("language", "expected"),
    [
        ("en", "Sunday, 7. March 2027 Sun Mar"),
        ("de", "Sonntag, 7. März 2027 So Mär"),
        ("fr", "dimanche, 7. mars 2027 dim mars"),
        ("es", "domingo, 7. marzo 2027 dom mar"),
        ("de_DE", "Sonntag, 7. März 2027 So Mär"),
        ("xx", "Sunday, 7. March 2027 Sun Mar"),
        ("", "Sunday, 7. March 2027 Sun Mar"),
    ],
)
def test_names_follow_the_language(language, expected):
    template = "{dddd}, {D}. {MMMM} {YYYY} {ddd} {MMM}"
    assert rn.render(template, WHEN, SHOW, language) == expected


def test_every_month_and_weekday_has_a_name_in_every_language():
    for language in rn.LANGUAGES:
        assert len(rn.MONTHS[language]) == len(rn.MONTHS_SHORT[language]) == 12
        assert len(rn.WEEKDAYS[language]) == len(rn.WEEKDAYS_SHORT[language]) == 7
        assert not any(n.endswith(".") for n in rn.MONTHS_SHORT[language])


def test_show_blocks():
    template = "{show} - {genre} - {category} - {type} - {YYYY}"
    assert rn.render(template, WHEN, SHOW) == "Show A - Jazz - Music - Live - 2027"


def test_an_empty_show_block_goes_with_the_text_before_it():
    template = "{YYYY}-{MM}-{DD} - {genre} - {category} - {show}"
    fields = {**SHOW, "genre": "", "category": None}
    assert rn.render(template, WHEN, fields) == "2027-03-07 - Show A"


def test_an_empty_first_block_goes_with_the_text_after_it():
    fields = {**SHOW, "genre": " ", "type": ""}
    assert rn.render("{genre} - {type} - {show} {YYYY}", WHEN, fields) == "Show A 2027"
    # text in front of the first block stays
    assert rn.render("REC {genre} - {show}", WHEN, fields) == "REC Show A"
    # the text after the last block stays
    assert rn.render("{show} - {genre}_final", WHEN, fields) == "Show A_final"


def test_only_empty_blocks_leave_nothing():
    assert rn.render("{genre}", WHEN, {"genre": ""}) == ""


def test_forbidden_characters_and_liquidsoap_placeholders_are_replaced():
    fields = {"show": 'A/B: "C" | D? <E>* $(title) 100%', "genre": "\\\\"}
    name = rn.render("{show} {genre} x:y", WHEN, fields)
    assert name == "A_B_ _C_ _ D_ _E_ _(title) 100% x_y"
    assert not re.search(r'[<>:"/\\|?*]', name) and "$(" not in name


def test_windows_rules_long_names_trailing_dots_and_device_names():
    long = rn.render("{show}", WHEN, {"show": "x" * 400})
    assert len(long) == rn.STEM_MAX
    assert rn.render("{show}...", WHEN, SHOW) == "Show A"
    assert rn.render("{show}", WHEN, {"show": "con"}) == "_con"
    assert rn.render("{show}", WHEN, {"show": "LPT1"}) == "_LPT1"
    assert rn.render("{show}", WHEN, {"show": "Conan"}) == "Conan"


@pytest.mark.parametrize(
    ("template", "code"),
    [
        ("", "no-block"),
        ("just text", "no-block"),
        ("{YYYY} {nope}", "unknown-block"),
        ("{Show}", "unknown-block"),
        ("{YYYY} {", "brace"),
        ("} {YYYY}", "brace"),
        ("{{YYYY}}", "brace"),
        ("{YYYY}" + "x" * 200, "too-long"),
    ],
)
def test_bad_templates(template, code):
    assert rn.template_error(template) == code
    with pytest.raises(rn.TemplateError):
        rn.render(template, WHEN, SHOW)


def test_spaces_inside_the_braces_are_allowed():
    assert rn.template_error("{ YYYY } - { show }") is None
    assert rn.render("{ YYYY } - { show }", WHEN, SHOW) == "2027 - Show A"


def test_settings_template_and_language():
    assert rn.settings_template({}) == rn.DEFAULT_TEMPLATE
    assert rn.settings_template({rn.TEMPLATE_KEY: "  "}) == rn.DEFAULT_TEMPLATE
    assert rn.settings_template({rn.TEMPLATE_KEY: "{nope}"}) == rn.DEFAULT_TEMPLATE
    assert rn.settings_template({rn.TEMPLATE_KEY: "{show} {YY}"}) == "{show} {YY}"
    assert rn.settings_language({"locale": "de_DE"}) == "de"
    assert rn.settings_language({rn.LANGUAGE_KEY: "fr", "locale": "de_DE"}) == "fr"
    assert rn.settings_language({}) == "en"


def test_the_playouts_wall_clock_start():
    assert rn.parse_wall_clock("2026-12-17T19:30:00") == datetime(2026, 12, 17, 19, 30)
    assert rn.parse_wall_clock("") is None
    assert rn.parse_wall_clock("tomorrow") is None


@pytest.fixture
def episode(monkeypatch):
    fields = {**SHOW, "genre": "", "starts": datetime(2026, 12, 17, 18, 30)}
    monkeypatch.setattr(rn, "episode_fields", lambda iid: dict(fields) if iid == 5 else None)
    monkeypatch.setattr(rn, "station_timezone", lambda: __import__("zoneinfo").ZoneInfo("UTC"))
    return fields


def test_name_for_episode(episode):
    stored = {rn.TEMPLATE_KEY: "{show} - {genre} - {dddd} {hh}{mm}", "locale": "de_DE"}
    # the playout's clock names the time; without it the episode's start
    assert rn.name_for_episode(5, "2026-12-17T19:30:00", stored) == "Show A - Donnerstag 1930"
    assert rn.name_for_episode("5", None, stored) == "Show A - Donnerstag 1830"
    assert rn.name_for_episode(6, None, stored) is None
    assert rn.name_for_episode("x", None, stored) is None
    assert rn.name_for_episode(0, None, stored) is None
    # nothing left: the default name
    empty = {rn.TEMPLATE_KEY: "{genre}"}
    assert rn.name_for_episode(5, "2026-12-17T19:30:00", empty) == "2026-12-17 19-30-00 - Show A"


def _preview(payload, **extra):
    request = RequestFactory().post(
        "/api/v2/recording-name-preview",
        data=json.dumps(payload),
        content_type="application/json",
        **extra,
    )
    return rn.recording_name_preview(request)


def test_preview_example_and_next_recording(episode, monkeypatch):
    monkeypatch.setattr(rn, "preview_episode", lambda: (5, "next"))
    sample = {"show": "Show name", "genre": "Genre", "category": "Category", "type": "Type"}
    resp = _preview(
        {"template": "{dddd} {D}. {MMMM} - {genre} - {show}", "language": "de", "sample": sample},
        **KEY,
    )
    assert resp.status_code == 200
    assert json.loads(resp.content) == {
        "ok": True,
        "example": "Sonntag 7. März - Genre - Show name",
        "episode": {
            "which": "next",
            "name": "Donnerstag 17. Dezember - Show A",
            "show": "Show A",
            "starts": "2026-12-17 18:30",
        },
    }


def test_preview_without_episodes_and_with_a_bad_template(episode, monkeypatch):
    monkeypatch.setattr(rn, "preview_episode", lambda: None)
    resp = _preview({"template": "", "sample": {"show": "Show name"}}, **KEY)
    assert json.loads(resp.content) == {
        "ok": True,
        "example": "2027-03-07 19-05-00 - Show name",
        "episode": None,
    }
    resp = _preview({"template": "{YYYY} {nope}"}, **KEY)
    assert resp.status_code == 200
    assert json.loads(resp.content) == {"ok": False, "error": "unknown-block", "block": "nope"}


@pytest.mark.parametrize("extra", [{}, {"HTTP_AUTHORIZATION": "Api-Key wrong"}])
def test_preview_needs_the_api_key(extra):
    assert _preview({"template": "{YYYY}"}, REMOTE_ADDR="127.0.0.1", **extra).status_code == 403


def test_preview_refuses_get_and_bad_bodies():
    get = RequestFactory().get("/api/v2/recording-name-preview", **KEY)
    assert rn.recording_name_preview(get).status_code == 405
    bad = RequestFactory().post(
        "/api/v2/recording-name-preview", data="{", content_type="application/json", **KEY
    )
    assert rn.recording_name_preview(bad).status_code == 400


class _Prefs:
    """Preference.site for the folder view without a database."""

    def __init__(self, rows):
        self.rows = rows

    def filter(self, **_kwargs):
        return self

    def values_list(self, *_args):
        return list(self.rows.items())


def _folder(monkeypatch, query, name=None, boom=False):
    from rastatime_api.core.views import stream

    prefs = type("P", (), {"site": _Prefs({"local_recording_folder": "C:/rec"})})
    monkeypatch.setattr(stream, "Preference", prefs)
    calls = []

    def fake(instance_id, starts=None):
        calls.append((instance_id, starts))
        if boom:
            raise RuntimeError("database gone")
        return name

    monkeypatch.setattr(rn, "name_for_episode", fake)
    request = APIRequestFactory().get("/api/v2/recording-folder", query, **KEY)
    response = stream.LocalRecordingFolderView.as_view()(request)
    return response, calls


def test_recording_folder_carries_the_name_of_the_episode(monkeypatch):
    response, calls = _folder(
        monkeypatch, {"instance_id": "5", "starts": "2026-12-17T19:30:00"}, name="Show A 1930"
    )
    assert response.status_code == 200
    assert response.data["folder"] == "C:/rec" and response.data["name"] == "Show A 1930"
    assert calls == [("5", "2026-12-17T19:30:00")]


def test_recording_folder_without_episode_or_on_errors_has_no_name(monkeypatch):
    response, calls = _folder(monkeypatch, {}, name="unused")
    assert "name" not in response.data and calls == []
    response, _ = _folder(monkeypatch, {"instance_id": "5"}, boom=True)
    assert response.status_code == 200
    assert response.data["folder"] == "C:/rec" and "name" not in response.data
    response, _ = _folder(monkeypatch, {"instance_id": "5"}, name=None)
    assert "name" not in response.data


def _php_blocks():
    source = (REPO / "frontend/legacy/application/models/Preference.php").read_text(
        encoding="utf-8"
    )
    match = re.search(r"RECORDING_NAME_BLOCKS = \[(.*?)\];", source, re.S)
    assert match, "RECORDING_NAME_BLOCKS missing in Preference.php"
    return re.findall(r"'([^']+)'", match.group(1))


def test_the_settings_page_knows_the_same_blocks():
    assert sorted(_php_blocks()) == sorted(rn.TOKENS)
