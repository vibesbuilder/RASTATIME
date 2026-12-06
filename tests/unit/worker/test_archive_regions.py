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


# ---------------------------------------------------------------------------
# P3 B (§23.153) - music sections are history rows
# ---------------------------------------------------------------------------


def _row(hid, start, end, title="Song", author="Band", origin="library", own=True, kind=None):
    return LogRow(start, end, kind or ar.MUSIC, title, author, hid, origin, own)


def test_kind_of_rows_typed_in_by_hand_are_music():
    assert ar.kind_of(None, None, by_hand=True) == ar.MUSIC
    assert ar.kind_of(None, None, by_hand=False) == ar.UNKNOWN
    # a file keeps its track type, whoever wrote the row
    assert ar.kind_of(1, "jngl", by_hand=True) == ar.WORD


def test_log_regions_carry_the_history_row():
    regions = ar.build_regions([_row(7, 0, 100), _row(8, 100, 200)], 230.0, "cc by")
    assert [r["history_id"] for r in regions] == [7, 8, None]


def test_merge_unsaved_shows_music_rows_and_the_log_gaps():
    rows = [
        LogRow(0, 30, ar.WORD),  # jingle
        _row(11, 30, 203, "A", "X"),
        _row(12, 200, 400, "B", "Y", origin="hand", own=False),  # 3 s crossfade
    ]
    s = ar.merge_sections(rows, 430.0, "cc by", saved=False, overrides={}, free=[])
    assert [(x["start"], x["end"], x["type"], x["history_id"]) for x in s] == [
        (0.0, 30.0, "spokenword", None),
        (30.0, 200.0, "music", 11),  # shortened where B begins
        (200.0, 400.0, "music", 12),
        (400.0, 430.0, "spokenword", None),
    ]
    a, b = s[1], s[2]
    assert a["raw_end"] == 203.0 and a["license"] == "copyright" and a["own"] is True
    assert b["origin"] == "hand" and b["own"] is False
    assert s[0]["license"] == "cc by" and s[0]["hidden"] is False


def test_merge_saved_uses_the_saved_words_and_the_overrides():
    rows = [_row(11, 0, 100), _row(12, 100, 200), _row(13, 200, 300)]
    free = [
        {
            "start": 300,
            "end": 360,
            "type": "spokenword",
            "license": "cc by-nc",
            "title": "Talk",
            "author": "",
            "description": "",
        }
    ]
    overrides = {
        12: {"hidden": True, "license": "copyright", "description": ""},
        13: {"hidden": False, "license": "cc by", "description": "CC music"},
    }
    s = ar.merge_sections(rows, 400.0, "cc by", saved=True, overrides=overrides, free=free)
    assert [(x["start"], x["end"], x["history_id"], x["hidden"]) for x in s] == [
        (0.0, 100.0, 11, False),
        (100.0, 200.0, 12, True),
        (200.0, 300.0, 13, False),
        (300.0, 360.0, None, False),
    ]
    assert s[2]["license"] == "cc by" and s[2]["description"] == "CC music"
    assert s[3]["title"] == "Talk"


def test_merge_hidden_rows_do_not_shorten_visible_ones():
    rows = [_row(11, 0, 105), _row(12, 100, 200)]
    hidden = {12: {"hidden": True, "license": "", "description": ""}}
    s = ar.merge_sections(rows, 300.0, "", saved=True, overrides=hidden, free=[])
    assert (s[0]["start"], s[0]["end"]) == (0.0, 105.0)
    shown = ar.merge_sections(rows, 300.0, "", saved=True, overrides={}, free=[])
    assert (shown[0]["start"], shown[0]["end"]) == (0.0, 100.0)


def test_merge_marks_a_title_the_next_one_overlaps_almost_completely():
    rows = [_row(11, 100, 100.4, "glitch"), _row(12, 100.3, 300)]
    s = ar.merge_sections(rows, 300.0, "", saved=True, overrides={}, free=[])
    assert [x["overlapped"] for x in s] == [True, False]
    assert [r["title"] for r in ar.upload_regions(s)] == ["Song"]


def test_merge_leaves_out_rows_outside_the_recording():
    rows = [_row(11, -200, -10), _row(12, -10, 50), _row(13, 590, 700)]
    s = ar.merge_sections(rows, 600.0, "", saved=True, overrides={}, free=[])
    assert [(x["history_id"], x["start"], x["end"]) for x in s] == [
        (12, 0.0, 50.0),
        (13, 590.0, 600.0),
    ]
    assert s[0]["raw_start"] == -10.0


def test_upload_cuts_saved_words_around_music_the_log_gained():
    rows = [_row(11, 100, 160)]  # typed into the history editor after saving
    free = [
        {
            "start": 0,
            "end": 300,
            "type": "spokenword",
            "license": "cc by",
            "title": "Interview",
            "author": "",
            "description": "",
        }
    ]
    s = ar.merge_sections(rows, 300.0, "", saved=True, overrides={}, free=free)
    regions = ar.upload_regions(s)
    assert [(r["start"], r["end"], r["type"], r["title"]) for r in regions] == [
        (0.0, 100.0, "spokenword", "Interview"),
        (100.0, 160.0, "music", "Song"),
        (160.0, 300.0, "spokenword", "Interview"),
    ]
    assert "history_id" not in regions[0] and "hidden" not in regions[1]


def test_upload_leaves_hidden_music_out_and_keeps_words_over_it():
    rows = [_row(11, 0, 100), _row(12, 100, 200)]
    free = [
        {
            "start": 100,
            "end": 200,
            "type": "spokenword",
            "license": "cc by",
            "title": "",
            "author": "",
            "description": "",
        }
    ]
    s = ar.merge_sections(rows, 200.0, "", saved=True, overrides={12: {"hidden": True}}, free=free)
    regions = ar.upload_regions(s)
    assert [(r["start"], r["end"], r["type"]) for r in regions] == [
        (0.0, 100.0, "music"),
        (100.0, 200.0, "spokenword"),
    ]


def test_upload_drops_word_pieces_below_a_second():
    rows = [_row(11, 0.5, 100)]
    free = [
        {
            "start": 0,
            "end": 120,
            "type": "spokenword",
            "license": "cc by",
            "title": "",
            "author": "",
            "description": "",
        }
    ]
    s = ar.merge_sections(rows, 200.0, "", saved=True, overrides={}, free=free)
    assert [(r["start"], r["end"]) for r in ar.upload_regions(s)] == [(0.5, 100.0), (100.0, 120.0)]


def test_upload_of_unlinked_free_sections_keeps_them():
    free = [
        {
            "start": 0,
            "end": 60,
            "type": "music",
            "license": "copyright",
            "title": "T",
            "author": "A",
            "description": "",
        },
        {
            "start": 60,
            "end": 90,
            "type": "spokenword",
            "license": "cc by",
            "title": "",
            "author": "",
            "description": "",
        },
    ]
    s = ar.merge_sections([], 90.0, "", saved=True, overrides={}, free=free)
    assert [(r["start"], r["end"], r["type"]) for r in ar.upload_regions(s)] == [
        (0.0, 60.0, "music"),
        (60.0, 90.0, "spokenword"),
    ]


def test_merged_upload_passes_the_meta_check(tmp_path):
    rows = [
        LogRow(0, 25, ar.WORD),
        _row(11, 25, 203),
        _row(12, 200, 400),
        LogRow(400, 430, ar.UNKNOWN),
    ]
    s = ar.merge_sections(rows, 460.0, "cc by-nc", saved=False, overrides={}, free=[])
    meta, missing = cba.build_meta(_episode(tmp_path, regions=tuple(ar.upload_regions(s))))
    assert missing == []
    # the 30 s after the line-in are left over: spoken word
    assert [r["type"] for r in meta["regions"]] == ["spokenword", "music", "music", "spokenword"]


def test_meta_refuses_overlapping_regions(tmp_path):
    a = {"start": 0, "end": 60, "type": "music", "license": "copyright"}
    b = {"start": 50, "end": 90, "type": "spokenword", "license": "cc by"}
    meta, missing = cba.build_meta(_episode(tmp_path, regions=(a, b)))
    # a problem keeps the job from starting (listed like a missing field)
    assert any("overlap" in m for m in missing), missing
