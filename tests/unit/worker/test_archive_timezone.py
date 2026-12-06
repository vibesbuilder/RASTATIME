"""
RASTATIME 2026-12-06 - the station time zone of the CBA upload
(backend/rastatime_worker/archive_jobs.py station_timezone / load_episode).

The zone comes from rastatime.conf (``general.timezone``), like the legacy
frontend's ``GetDefaultTimezone()``; it used to be read from a cc_pref row
that does not exist, so every post carried its broadcast time in UTC.  No
database: the queries are answered by a stand-in.
"""

from __future__ import annotations

from datetime import UTC, datetime
from types import SimpleNamespace

import pytest
from django.conf import settings

from backend.rastatime_worker import archive_jobs as J
from backend.rastatime_worker import cba

storage_root = pytest.importorskip("rastatime_api.storage.root")


@pytest.fixture
def station_zone(monkeypatch):
    def set_zone(name):
        monkeypatch.setattr(
            settings,
            "CONFIG",
            SimpleNamespace(general=SimpleNamespace(timezone=name)),
            raising=False,
        )

    def no_pref(key):
        raise AssertionError(f"cc_pref read for {key!r}")

    # the zone must not come from cc_pref any more
    monkeypatch.setattr(J, "_pref", no_pref)
    return set_zone


def test_zone_comes_from_the_config_file(station_zone):
    station_zone("Asia/Tokyo")
    assert J.station_timezone().key == "Asia/Tokyo"


def test_unknown_zone_falls_back_to_utc(station_zone):
    station_zone("Mars/Olympus")
    assert J.station_timezone().key == "UTC"


def test_no_config_falls_back_to_utc(monkeypatch):
    monkeypatch.delattr(settings, "CONFIG", raising=False)
    assert J.station_timezone().key == "UTC"


class FixedNow(datetime):
    """``datetime.now(tz)`` at a fixed moment (23:30 UTC = past midnight in Berlin)."""

    @classmethod
    def now(cls, tz=None):
        return datetime(2026, 12, 6, 23, 30, tzinfo=UTC).astimezone(tz)


@pytest.fixture
def episode_db(monkeypatch, tmp_path):
    def make(starts):
        audio = tmp_path / "rec.mp3"
        audio.write_bytes(b"ID3" + b"\x00" * 5000)
        row = {
            "starts": starts,
            "description": "Text",
            "show_id": 7,
            "recording_file_id": 99,
            "show_name": "Night Show",
            "show_description": "",
            "title": None,
            "teaser": None,
            "image_path": None,
            "image_license": None,
            "image_caption": None,
            "production_date": None,
            "cba_post_id": None,
            "languages": "de",
            "category_id": 12,
            "cba_series_id": 345,
            "cba_status": "publish",
            "license": "cc by-nc",
            "tags": "",
            "show_teaser": "",
            "contains_copyright": False,
            "username": "station",
            "app_password": "secret",
            "filepath": str(audio),
        }

        def rows(sql, params=None):
            if "FROM cc_show_instances si" in sql:
                return [row]
            if "cc_show_editor_profile" in sql:
                return []
            raise AssertionError(sql)

        monkeypatch.setattr(J, "_rows", rows)
        monkeypatch.setattr(J, "episode_regions", lambda *a: ([], "", False))
        monkeypatch.setattr(J, "datetime", FixedNow)
        monkeypatch.setattr(storage_root, "get_storage_root", lambda: str(tmp_path))
        return J.load_episode(30801, 99)

    return make


def test_winter_start_is_station_time(station_zone, episode_db):
    station_zone("Europe/Berlin")
    # the 2026-11-03 13:15 episode (cc_show_instances.starts is naive UTC)
    ep = episode_db(datetime(2026, 11, 3, 12, 15))
    assert ep.starts_local == "2026-11-03 13:15:00"


def test_summer_start_after_midnight_is_the_next_day(station_zone, episode_db):
    station_zone("Europe/Berlin")
    ep = episode_db(datetime(2026, 7, 1, 22, 30, tzinfo=UTC))
    assert ep.starts_local == "2026-07-02 00:30:00"
    assert ep.today_local == "2026-12-07"
    meta, missing = cba.build_meta(ep)
    assert missing == []
    assert meta["broadcast_date"] == "2026-07-02 00:30:00"
    assert meta["production_date"] == "2026-07-02"
    assert meta["title"] == "Night Show 2026-07-02"


def test_utc_station_keeps_utc(station_zone, episode_db):
    station_zone("UTC")
    ep = episode_db(datetime(2026, 7, 1, 22, 30))
    assert ep.starts_local == "2026-07-01 22:30:00"
    assert ep.today_local == "2026-12-06"
