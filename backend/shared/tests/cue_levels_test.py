"""RASTATIME 2026-11-28 - the on-air level cue rule (cue_level_cases.json, shared with the PHP twin)."""

import json
import math
from pathlib import Path

import pytest
from rastatime_shared import cue_levels
from rastatime_shared.cue_levels import (
    LevelCues,
    level_cues,
    measure_filter_graph,
    on_air_gain_db,
    parse_levels,
    parse_loudness_summary,
)

CASES = json.loads((Path(__file__).parent / "cue_level_cases.json").read_text(encoding="utf-8"))


def _db(value):
    return -math.inf if value == "-inf" else float(value)


def _expand(segments):
    levels = []
    for count, value in segments:
        levels.extend([_db(value)] * int(count))
    return levels


@pytest.mark.parametrize("case", CASES["level_cues"], ids=lambda c: c["name"])
def test_level_cues(case):
    got = level_cues(_expand(case["levels"]), case["gain"], case["base_in"], case["base_out"])
    want = case["expect"]
    assert got.cue_in == pytest.approx(want["cue_in"], abs=1e-9)
    assert got.cue_out == pytest.approx(want["cue_out"], abs=1e-9)
    assert got.note == want["note"]


@pytest.mark.parametrize("case", CASES["on_air_gain"], ids=lambda c: c["name"])
def test_on_air_gain(case):
    assert on_air_gain_db(case["mode"], **case["args"]) == pytest.approx(case["expect"], abs=1e-9)


@pytest.mark.parametrize("case", CASES["parse_levels"], ids=lambda c: c["name"])
def test_parse_levels(case):
    assert parse_levels(case["output"]) == [_db(v) for v in case["expect"]]


def test_clip_too_short_keeps_the_base():
    # the safety net: a base clip under a second stays as it is
    levels = [-20.0] * 10 + [-60.0] * 100
    assert level_cues(levels, 0.0, 0.0, 0.5) == LevelCues(0.0, 0.5, "clip-too-short")


def test_filter_graph_shapes():
    plain = measure_filter_graph()
    assert plain.startswith("[0:a]asplit=2[s][l];")
    assert f"[s]{cue_levels.SILENCE_FILTER}[out]" in plain
    assert "asetnsamples=n=2205:p=0" in plain
    assert "ebur128" not in plain
    with_loudness = measure_filter_graph(loudness=True)
    assert with_loudness.startswith("[0:a]asplit=3[s][l][r];")
    assert with_loudness.endswith(";[r]ebur128=peak=true,anullsink")


def test_constants_match_the_detector():
    # rastatime.liq.template: blank.detect(threshold=-50.) - the rule must
    # follow the dead-air detector, not the other way round
    assert cue_levels.THRESHOLD_DB == -50.0
    assert cue_levels.MIN_MOVE_S == 3.0


SUMMARY = """[Parsed_ebur128_7 @ 000001] Summary:

  Integrated loudness:
    I:         -16.4 LUFS
    Threshold: -26.9 LUFS

  Loudness range:
    LRA:         6.1 LU

  True peak:
    Peak:       -0.8 dBFS
"""


def test_parse_loudness_summary():
    assert parse_loudness_summary("levels...\n" + SUMMARY) == (-16.4, -0.8)
    assert parse_loudness_summary("") == (None, None)
    assert parse_loudness_summary(SUMMARY + SUMMARY) == (None, None)  # damaged file
    silent = SUMMARY.replace("-16.4 LUFS", "-70.0 LUFS")
    assert parse_loudness_summary(silent) == (None, None)
    no_peak = SUMMARY.split("  True peak:")[0]
    assert parse_loudness_summary(no_peak) == (-16.4, None)
