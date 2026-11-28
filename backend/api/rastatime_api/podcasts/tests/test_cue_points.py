"""
RASTATIME 2026-11-26 - cue points of downloaded podcast episodes.

A repeat played the 65 s of digital silence at the end of an episode
(dead-air alert 2026-11-26 11:26): the download wrote cue 0 / length and
never ran the analyzer's cue point detection.  These tests pin the
detection (the analyzer's rule) and its use in ``download_episode``.
"""

import logging
import math
import subprocess
from datetime import timedelta

import pytest

from rastatime_api.podcasts import cue_points
from rastatime_api.podcasts import download as download_mod
from rastatime_api.podcasts.cue_points import (
    CuePoints,
    LevelSettings,
    cues_from_silences,
    ffmpeg_command,
    measure_cue_points,
    parse_silences,
)
from rastatime_api.podcasts.download import download_episode

# ffmpeg's stderr for the episode of 2026-11-26 (4,790.0192 s): 4.4 s of
# silence at the top, a 2.9 s pause in the middle, 65 s at the end.
EPISODE_OUTPUT = """\
[Parsed_silencedetect_1 @ 000001] silence_start: 0
[Parsed_silencedetect_1 @ 000001] silence_end: 4.401292 | silence_duration: 4.401292
[Parsed_silencedetect_1 @ 000001] silence_start: 3136.353958
[Parsed_silencedetect_1 @ 000001] silence_end: 3139.232042 | silence_duration: 2.878083
[Parsed_silencedetect_1 @ 000001] silence_start: 4724.641167
[Parsed_silencedetect_1 @ 000001] silence_end: 4790.016 | silence_duration: 65.374833
"""
EPISODE_LENGTH = 4790.0192


# ---- parsing and the analyzer's rule --------------------------------------


def test_parse_silences_reads_both_log_prefixes():
    text = "[silencedetect @ 0a] silence_start: 1.5\n[silencedetect @ 0a] silence_end: 2.0 | silence_duration: 0.5\n"
    assert parse_silences(text) == [(1.5, 2.0)]
    assert parse_silences(EPISODE_OUTPUT) == [
        (0.0, 4.401292),
        (3136.353958, 3139.232042),
        (4724.641167, 4790.016),
    ]


def test_parse_silences_open_silence_runs_to_infinity():
    text = "[Parsed_silencedetect_0 @ 1] silence_start: 290.25\n"
    assert parse_silences(text) == [(290.25, math.inf)]
    # a negative start (encoder delay) is clamped to 0
    assert parse_silences("[Parsed_silencedetect_0 @ 1] silence_start: -0.02\n") == [
        (0.0, math.inf)
    ]


def test_ignores_other_filters_lines():
    assert parse_silences("[Parsed_highpass_0 @ 1] silence_start: 3\nsilence_end: 4\n") == []


def test_the_episode_of_2026_11_26():
    cues = cues_from_silences(parse_silences(EPISODE_OUTPUT), EPISODE_LENGTH)
    assert cues == CuePoints(4.401292, 4724.641167)


def test_a_pause_in_the_middle_moves_nothing():
    assert cues_from_silences([(100.0, 103.0)], 600.0) == CuePoints(0.0, 600.0)


def test_tail_without_an_end_line_counts():
    assert cues_from_silences([(590.0, math.inf)], 600.0) == CuePoints(0.0, 590.0)


def test_tail_end_slightly_off_the_length_counts():
    # ffmpeg's last silence_end lands within 0.1 s of the stored length
    assert cues_from_silences([(590.0, 599.95)], 600.0) == CuePoints(0.0, 590.0)
    assert cues_from_silences([(590.0, 599.8)], 600.0) == CuePoints(0.0, 600.0)


def test_all_silence_keeps_the_file_whole():
    assert cues_from_silences([(0.0, math.inf)], 600.0) == CuePoints(0.0, 600.0)
    assert cues_from_silences([(0.0, 300.0), (300.02, 600.0)], 600.0) == CuePoints(0.0, 600.0)


def test_ffmpeg_command_uses_the_analyzer_filter():
    command = ffmpeg_command("ffmpeg", "D:/stor/imported/P/ep.mp3")
    assert command[:4] == ["ffmpeg", "-hide_banner", "-nostats", "-i"]
    assert "highpass=frequency=80,silencedetect=noise=-60dB:duration=0.3" in command
    assert command[-3:-1] == ["-f", "null"]


# ---- measure_cue_points ------------------------------------------------------


def test_measure_returns_the_cues():
    seen = []
    cues = measure_cue_points(
        "ep.mp3",
        EPISODE_LENGTH,
        runner=lambda cmd: seen.append(cmd) or EPISODE_OUTPUT,
        ffmpeg="ffmpeg",
    )
    assert cues == CuePoints(4.401292, 4724.641167)
    assert seen and seen[0][4] == "ep.mp3"


def test_measure_warns_about_a_long_tail(caplog):
    with caplog.at_level(logging.WARNING, logger=cue_points.__name__):
        measure_cue_points(
            "ep.mp3", EPISODE_LENGTH, runner=lambda cmd: EPISODE_OUTPUT, ffmpeg="ffmpeg"
        )
    assert "65 s of silence" in caplog.text


def test_measure_quiet_about_a_short_tail(caplog):
    output = "[Parsed_silencedetect_1 @ 1] silence_start: 598\n[Parsed_silencedetect_1 @ 1] silence_end: 600\n"
    with caplog.at_level(logging.WARNING, logger=cue_points.__name__):
        assert measure_cue_points(
            "ep.mp3", 600.0, runner=lambda cmd: output, ffmpeg="ffmpeg"
        ) == CuePoints(0.0, 598.0)
    assert caplog.text == ""


@pytest.mark.parametrize(
    "error",
    [
        RuntimeError("ffmpeg exit 1: Invalid data"),
        OSError("not found"),
        subprocess.TimeoutExpired("ffmpeg", 180),
    ],
)
def test_measure_failure_returns_none(error):
    def runner(cmd):
        raise error

    assert measure_cue_points("ep.mp3", 600.0, runner=runner, ffmpeg="ffmpeg") is None


def test_measure_without_ffmpeg_returns_none(monkeypatch):
    monkeypatch.setattr(cue_points, "find_ffmpeg", lambda: None)
    assert measure_cue_points("ep.mp3", 600.0, runner=lambda cmd: pytest.fail("ran")) is None


def test_measure_without_a_length_returns_none():
    assert (
        measure_cue_points("ep.mp3", 0.0, runner=lambda cmd: pytest.fail("ran"), ffmpeg="x") is None
    )


def test_find_ffmpeg_falls_back_to_the_windows_install(monkeypatch):
    monkeypatch.delenv("FFMPEG_PATH", raising=False)
    monkeypatch.setattr(cue_points.shutil, "which", lambda name: None)
    monkeypatch.setattr(cue_points.os.path, "isfile", lambda p: p == cue_points.WINDOWS_FFMPEG)
    assert cue_points.find_ffmpeg() == cue_points.WINDOWS_FFMPEG
    monkeypatch.setattr(cue_points.os.path, "isfile", lambda p: False)
    assert cue_points.find_ffmpeg() is None


def test_real_ffmpeg_finds_head_and_tail(tmp_path):
    """End to end with the real binary (skipped where ffmpeg is missing)."""
    ffmpeg = cue_points.find_ffmpeg()
    if not ffmpeg:
        pytest.skip("ffmpeg not installed")
    path = tmp_path / "tone.wav"
    # 1 s silence, 3 s tone, 2 s silence
    subprocess.run(
        [
            ffmpeg, "-v", "error", "-y",
            "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono:d=1",
            "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=44100:duration=3",
            "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono:d=2",
            "-filter_complex", "[0][1][2]concat=n=3:v=0:a=1", str(path),
        ],
        check=True,
    )  # fmt: skip
    cues = measure_cue_points(str(path), 6.0)
    assert cues is not None
    assert cues.cue_in == pytest.approx(1.0, abs=0.05)
    assert cues.cue_out == pytest.approx(4.0, abs=0.05)


# ---- download_episode --------------------------------------------------------


AUDIO_BYTES = b"ID3" + b"\x00" * 64 + b"fake-mp3-payload" * 32


class FakeResponse:
    url = "http://feed.example/episode.mp3"
    headers: dict = {}

    def raise_for_status(self):
        pass

    def iter_content(self, chunk_size=65536):
        yield AUDIO_BYTES

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class FakeInfo:
    length = 600.0
    bitrate = 192000
    sample_rate = 44100
    channels = 2


class FakeAudio:
    mime = ["audio/mpeg"]
    info = FakeInfo()


@pytest.fixture(name="episode")
def _episode(db, monkeypatch, tmp_path):
    """download_episode with a fake feed, a 600 s file and a measurement recorder."""
    monkeypatch.setattr(download_mod, "queue_loudness_measurement", lambda file_id, path: True)
    monkeypatch.setattr(download_mod.requests, "get", lambda *a, **kw: FakeResponse())
    monkeypatch.setattr(
        download_mod.mutagen, "File", lambda path, easy=False: None if easy else FakeAudio()
    )
    calls = []

    def fake_measure(path, length, levels=None):
        calls.append((path, length))
        return CuePoints(1.25, 590.5)

    monkeypatch.setattr(download_mod, "measure_cue_points", fake_measure)

    def run(track_type_id):
        result = download_episode(
            episode_id=200,
            episode_url=FakeResponse.url,
            episode_title="Episode",
            podcast_name="Cue Podcast",
            override_album=False,
            storage_path=str(tmp_path),
            owner_id=None,
            default_track_type_id=track_type_id,
        )
        assert result["status"] == 1, result.get("error")
        from rastatime_api.storage.models import File

        return File.objects.get(id=result["fileid"]), calls

    return run


def _track_type(code, analyze):
    from rastatime_api.storage.models import Library

    return Library.objects.create(
        code=code, name=code, description="", analyze_cue_points=analyze
    ).id


def test_download_stores_the_measured_cues(episode, tmp_path):
    db_file, calls = episode(_track_type("tcuea", True))
    assert db_file.length == timedelta(seconds=600)
    assert db_file.cue_in == timedelta(seconds=1.25)
    assert db_file.cue_out == timedelta(seconds=590.5)
    assert calls == [
        (str(tmp_path / "imported" / "Cue Podcast" / "podcast_ep200_episode.mp3"), 600.0)
    ]


def test_track_type_without_cue_analysis_keeps_the_file_whole(episode):
    db_file, calls = episode(_track_type("tcueb", False))
    assert calls == []
    assert db_file.cue_in == timedelta(0)
    assert db_file.cue_out == timedelta(seconds=600)


def test_no_track_type_no_analysis(episode):
    db_file, calls = episode(None)
    assert calls == []
    assert (db_file.cue_in, db_file.cue_out) == (timedelta(0), timedelta(seconds=600))


def test_unexpected_error_never_fails_the_download(episode, monkeypatch):
    def boom(path, length, levels=None):
        raise ValueError("unexpected")

    monkeypatch.setattr(download_mod, "measure_cue_points", boom)
    db_file, _ = episode(_track_type("tcued", True))
    assert (db_file.cue_in, db_file.cue_out) == (timedelta(0), timedelta(seconds=600))


def test_failed_measurement_keeps_the_file_whole(episode, monkeypatch):
    monkeypatch.setattr(download_mod, "measure_cue_points", lambda path, length, levels=None: None)
    db_file, _ = episode(_track_type("tcuec", True))
    assert (db_file.cue_in, db_file.cue_out) == (timedelta(0), timedelta(seconds=600))


# ---- RASTATIME 2026-11-28: cue points at the on-air level ------------------------


def _level_output(loud_windows, quiet_windows, loud_db=-20.0, quiet_db=-60.0, summary=True):
    """ffmpeg's stderr of the combined graph: level lines (+ an ebur128 summary)."""
    lines = []
    for i in range(loud_windows + quiet_windows):
        db = loud_db if i < loud_windows else quiet_db
        lines.append(f"[Parsed_ametadata_6 @ 0] frame:{i} pts:{i * 2205} pts_time:{i / 10:g}")
        lines.append(f"[Parsed_ametadata_6 @ 0] lavfi.astats.Overall.RMS_level={db}")
    if summary:
        lines += [
            "[Parsed_ebur128_8 @ 0] Summary:",
            "  Integrated loudness:",
            "    I:         -23.0 LUFS",
            "  True peak:",
            "    Peak:       -3.0 dBFS",
        ]
    return "\n".join(lines) + "\n"


def test_ffmpeg_command_with_levels():
    plain = ffmpeg_command("ffmpeg", "ep.mp3")
    assert "-filter_complex" not in plain
    r128 = ffmpeg_command("ffmpeg", "ep.mp3", LevelSettings())
    graph = r128[r128.index("-filter_complex") + 1]
    assert "silencedetect=noise=-60dB:duration=0.3[out]" in graph
    assert "ebur128=peak=true" in graph
    assert r128[r128.index("-map") + 1] == "[out]"
    fixed = ffmpeg_command("ffmpeg", "ep.mp3", LevelSettings(fixed_gain_db=-3.0))
    assert "ebur128" not in fixed[fixed.index("-filter_complex") + 1]


def test_measure_moves_a_long_fade_out():
    # 100 s at -20 dB, 15 s at -60 dB (peak above the silence detection): gain 0
    cues = measure_cue_points(
        "ep.mp3",
        115.0,
        runner=lambda cmd: _level_output(1000, 150),
        ffmpeg="ffmpeg",
        levels=LevelSettings(),
    )
    assert cues == CuePoints(0.0, 101.0)


def test_measure_with_a_fixed_gain_needs_no_loudness():
    output = _level_output(1000, 150, quiet_db=-45.0, summary=False)
    loud = measure_cue_points(
        "ep.mp3",
        115.0,
        runner=lambda cmd: output,
        ffmpeg="ffmpeg",
        levels=LevelSettings(fixed_gain_db=0.0),
    )
    assert loud == CuePoints(0.0, 115.0)  # -45 dB on air is loud enough
    quiet = measure_cue_points(
        "ep.mp3",
        115.0,
        runner=lambda cmd: output,
        ffmpeg="ffmpeg",
        levels=LevelSettings(fixed_gain_db=-10.0),
    )
    assert quiet == CuePoints(0.0, 101.0)


def test_measure_without_loudness_keeps_the_silence_detection(caplog):
    output = _level_output(1000, 150, summary=False)
    with caplog.at_level(logging.WARNING):
        cues = measure_cue_points(
            "ep.mp3", 115.0, runner=lambda cmd: output, ffmpeg="ffmpeg", levels=LevelSettings()
        )
    assert cues == CuePoints(0.0, 115.0)
    assert "no loudness" in caplog.text


def test_failed_level_run_falls_back_to_the_silence_detection():
    seen = []

    def runner(cmd):
        seen.append(cmd)
        if "-filter_complex" in cmd:
            raise RuntimeError("ffmpeg exit 1: No such filter")
        return EPISODE_OUTPUT

    cues = measure_cue_points(
        "ep.mp3", EPISODE_LENGTH, runner=runner, ffmpeg="ffmpeg", levels=LevelSettings()
    )
    assert len(seen) == 2 and "-filter_complex" not in seen[1]
    assert cues == measure_cue_points(
        "ep.mp3", EPISODE_LENGTH, runner=lambda cmd: EPISODE_OUTPUT, ffmpeg="ffmpeg"
    )


def test_real_ffmpeg_trims_a_quiet_tail(tmp_path):
    """10 s tone at about -23 dBFS RMS, 8 s at about -61 dBFS (peak -58: no silence)."""
    ffmpeg = cue_points.find_ffmpeg()
    if not ffmpeg:
        pytest.skip("ffmpeg not installed")
    path = tmp_path / "fade.wav"
    tone = "if(lt(t,10),0.1,0.0012)*sin(2*PI*440*t)"
    subprocess.run(
        [
            ffmpeg, "-v", "error", "-y", "-f", "lavfi",
            "-i", f"aevalsrc=exprs='{tone}|{tone}':channel_layout=stereo:s=44100:d=18",
            "-c:a", "pcm_s16le", str(path),
        ],
        check=True,
    )  # fmt: skip
    assert measure_cue_points(str(path), 18.0).cue_out == pytest.approx(18.0, abs=0.05)
    cues = measure_cue_points(str(path), 18.0, levels=LevelSettings())
    assert cues.cue_out == pytest.approx(11.0, abs=0.05)
    fixed = measure_cue_points(str(path), 18.0, levels=LevelSettings(fixed_gain_db=12.0))
    assert fixed.cue_out == pytest.approx(18.0, abs=0.05)  # -49 dB on air


def test_download_passes_the_level_settings(episode, monkeypatch):
    seen = []

    def fake(path, length, levels=None):
        seen.append(levels)
        return CuePoints(0.0, 600.0)

    monkeypatch.setattr(download_mod, "measure_cue_points", fake)
    episode(_track_type("tcuef", True))
    assert len(seen) == 1 and isinstance(seen[0], LevelSettings)
    assert seen[0].mode in ("off", "replaygain", "r128")
    assert seen[0].fixed_gain_db is None  # the type measures its loudness
