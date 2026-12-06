"""
RASTATIME 2026-12-06 (§23.149) - sections (chapters) of an archived episode:
derived from the broadcast log (rastatime_api.archiving_regions) and sent
as ``regions`` with the upload (backend/rastatime_worker/cba.py).
"""

from __future__ import annotations

import pytest

from backend.rastatime_worker import cba

ar = pytest.importorskip("rastatime_api.archiving_regions")
LogRow = ar.LogRow


def _music(start, end, title="Song", author="Band"):
    return LogRow(start, end, ar.MUSIC, title, author)


# ---------------------------------------------------------------------------
# classification of a history row
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("file_id", "code", "kind"),
    [
        (1, "music", ar.MUSIC),
        (1, " Music ", ar.MUSIC),
        (1, "jngl", ar.WORD),
        (1, "news", ar.WORD),
        (1, "ads", ar.WORD),
        (1, "teasr", ar.WORD),
        (1, "show", ar.UNKNOWN),
        (1, "recs", ar.UNKNOWN),
        (1, None, ar.UNKNOWN),
        (None, None, ar.UNKNOWN),  # line-in / webstream / live, or a deleted file
    ],
)
def test_kind_of(file_id, code, kind):
    assert ar.kind_of(file_id, code) == kind


# ---------------------------------------------------------------------------
# build_regions
# ---------------------------------------------------------------------------


def test_automated_show_music_and_word_gaps():
    rows = [
        LogRow(0, 8, ar.WORD),  # jingle
        _music(8, 200, "A", "X"),
        _music(197, 400, "B", "Y"),  # 3 s crossfade into the previous title
        LogRow(400, 460, ar.WORD),  # news, 60 s
        _music(460, 590, "C", "Z"),
    ]
    regions = ar.build_regions(rows, 600.0, "cc by-nc-nd")
    assert [(r["start"], r["end"], r["type"]) for r in regions] == [
        (8.0, 197.0, "music"),  # ends where B begins
        (197.0, 400.0, "music"),
        (400.0, 460.0, "spokenword"),
        (460.0, 590.0, "music"),
    ]
    a = regions[0]
    assert a["license"] == "copyright" and a["title"] == "A" and a["author"] == "X"
    word = regions[2]
    assert word["license"] == "cc by-nc-nd" and word["title"] == "" and word["author"] == ""
    # the 8 s jingle at the start and the 10 s tail are below 20 s: no region


def test_word_gap_threshold_is_twenty_seconds():
    rows = [_music(0, 100), _music(119.9, 200), _music(220, 300)]
    regions = ar.build_regions(rows, 300.0, "cc by")
    words = [(r["start"], r["end"]) for r in regions if r["type"] == "spokenword"]
    assert words == [(200.0, 220.0)]  # 19.9 s left out, exactly 20 s kept


def test_unknown_parts_get_no_region_but_music_inside_them_does():
    rows = [
        LogRow(0, 3600, ar.UNKNOWN),  # the studio line-in for the whole show
        _music(600, 800, "Inside", "Live"),
        LogRow(1000, 1100, ar.WORD),  # news while the line-in is open
    ]
    regions = ar.build_regions(rows, 3600.0, "cc by")
    assert [(r["start"], r["end"], r["type"]) for r in regions] == [(600.0, 800.0, "music")]


def test_preproduced_show_file_gives_nothing():
    rows = [LogRow(0, 3600, ar.UNKNOWN)]  # one file of track type "show"
    assert ar.build_regions(rows, 3600.0, "cc by") == []


def test_empty_log_is_one_word_region():
    regions = ar.build_regions([], 1800.0, "cc by")
    assert [(r["start"], r["end"], r["type"]) for r in regions] == [(0.0, 1800.0, "spokenword")]


def test_rows_are_clipped_to_the_recording():
    rows = [_music(-30, 100, "Tail of the show before"), _music(1750, 1900, "Runs over")]
    regions = ar.build_regions(rows, 1800.0, "cc by")
    music = [(r["start"], r["end"]) for r in regions if r["type"] == "music"]
    assert music == [(0.0, 100.0), (1750.0, 1800.0)]


def test_a_title_cut_below_one_second_is_dropped():
    rows = [_music(0, 100.5, "A"), _music(100, 100.4, "glitch"), _music(100.4, 300, "B")]
    regions = ar.build_regions(rows, 300.0, "cc by")
    titles = [r["title"] for r in regions if r["type"] == "music"]
    assert titles == ["A", "B"]


def test_long_texts_are_cut_and_unsorted_rows_sorted():
    rows = [_music(300, 400, "x" * 300, " y "), _music(0, 100)]
    regions = ar.build_regions(rows, 400.0, "cc by", min_word=1000)
    assert [r["start"] for r in regions] == [0.0, 300.0]
    assert len(regions[1]["title"]) == 255 and regions[1]["author"] == "y"


# ---------------------------------------------------------------------------
# cba.build_meta with regions
# ---------------------------------------------------------------------------


def _episode(tmp_path, **kw) -> cba.Episode:
    audio = tmp_path / "rec.mp3"
    audio.write_bytes(b"ID3" + b"\x00" * 100)
    values = dict(
        show_name="Morning Show",
        starts_local="2026-11-02 08:00:00",
        description="Text",
        languages="de",
        category_id=12,
        license="cc by-nc",
        audio_path=str(audio),
        username="station",
        password="secret",
        today_local="2026-11-03",
    )
    values.update(kw)
    return cba.Episode(**values)


def test_meta_without_regions_has_neither_key(tmp_path):
    meta, missing = cba.build_meta(_episode(tmp_path, remove_copyright_regions=True))
    assert missing == []
    assert "regions" not in meta and "remove_copyright_regions" not in meta


def test_meta_regions_sorted_and_trimmed(tmp_path):
    regions = (
        {
            "start": 120.4932,
            "end": 387.12,
            "type": "music",
            "license": "copyright",
            "title": "Thriller",
            "author": "Someone",
            "description": "",
        },
        {
            "start": 0,
            "end": 120.4932,
            "type": "spokenword",
            "license": "cc by",
            "title": " Intro ",
            "author": "",
            "description": "d" * 1200,
        },
    )
    meta, missing = cba.build_meta(_episode(tmp_path, regions=regions))
    assert missing == []
    assert meta["regions"] == [
        {
            "start": 0.0,
            "end": 120.493,
            "type": "spokenword",
            "license": "cc by",
            "title": "Intro",
            "description": "d" * 1000,
        },
        {
            "start": 120.493,
            "end": 387.12,
            "type": "music",
            "license": "copyright",
            "title": "Thriller",
            "author": "Someone",
        },
    ]
    assert "remove_copyright_regions" not in meta


def test_meta_remove_flag_only_with_a_copyright_region(tmp_path):
    music = {"start": 0, "end": 60, "type": "music", "license": "copyright"}
    word = {"start": 60, "end": 120, "type": "spokenword", "license": "cc by"}
    meta, _ = cba.build_meta(
        _episode(tmp_path, regions=(music, word), remove_copyright_regions=True)
    )
    assert meta["remove_copyright_regions"] is True
    meta, _ = cba.build_meta(_episode(tmp_path, regions=(word,), remove_copyright_regions=True))
    assert "remove_copyright_regions" not in meta
    meta, _ = cba.build_meta(_episode(tmp_path, regions=(music, word)))
    assert "remove_copyright_regions" not in meta


@pytest.mark.parametrize(
    ("region", "problem"),
    [
        (
            {"start": 10, "end": 10, "type": "music", "license": "copyright"},
            "ends before it starts",
        ),
        (
            {"start": -1, "end": 10, "type": "music", "license": "copyright"},
            "ends before it starts",
        ),
        ({"start": "x", "end": 10, "type": "music", "license": "copyright"}, "no valid start"),
        ({"start": 0, "end": 10, "type": "talk", "license": "copyright"}, "unknown type"),
        ({"start": 0, "end": 10, "type": "music", "license": ""}, "no valid licence"),
        ({"start": 0, "end": 10, "type": "music", "license": "cc by-sa"}, "no valid licence"),
    ],
)
def test_meta_invalid_region_is_missing(tmp_path, region, problem):
    meta, missing = cba.build_meta(_episode(tmp_path, regions=(region,)))
    assert any(problem in m and m.startswith("section 1") for m in missing), missing
    assert "regions" not in meta


def test_log_regions_pass_the_meta_check(tmp_path):
    rows = [LogRow(0, 30, ar.WORD), _music(30, 200), LogRow(200, 230, ar.WORD), _music(230, 400)]
    regions = ar.build_regions(rows, 400.0, "cc by-nc")
    meta, missing = cba.build_meta(_episode(tmp_path, regions=tuple(regions)))
    assert missing == []
    assert len(meta["regions"]) == 4
