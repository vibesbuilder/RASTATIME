"""
RASTATIME 2026-05-26 — Unit tests for liquidsoap_config render
(Seamless-Bus-Mix Phase C3).

Strategy
--------

The renderer is a pure-Python function on top of a template file.
Tests use the real bundled template (so we catch any breakage if
the template gets edited without thinking about the placeholders),
plus a couple of micro-templates inside the test for edge cases.

No Liquidsoap process is started — we only verify the rendered
text shape.  Phase C8 integration test will actually run
Liquidsoap against a rendered .liq.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from rastatime_playout import liquidsoap_config as lc

# ---- Helpers ------------------------------------------------------------


def _stream(
    type_="mp3",
    host="localhost",
    port=8000,
    mount="rastatime",
    password="hackme",
    user="source",
    bitrate=128,
    samplerate=None,
    name="RASTATIME",
    description="Live stream",
):
    """Build a stream_output_N-shaped dict for tests."""
    out = {
        "type": type_,
        "host": host,
        "port": port,
        "mount": mount,
        "pass": password,
        "user": user,
        "bitrate": bitrate,
        "name": name,
        "description": description,
    }
    if samplerate is not None:
        out["samplerate"] = samplerate
    return out


# ---- _escape_liq_string -------------------------------------------------


def test_escape_simple_string_passes_through():
    assert lc._escape_liq_string("hello") == "hello"


def test_escape_doublequote():
    assert lc._escape_liq_string('he said "hi"') == 'he said \\"hi\\"'


def test_escape_backslash():
    assert lc._escape_liq_string(r"C:\foo\bar") == r"C:\\foo\\bar"


def test_escape_both():
    assert lc._escape_liq_string(r'C:\path\with "quotes"') == r"C:\\path\\with \"quotes\""


# ---- _render_icecast_block ----------------------------------------------


def test_render_mp3_block_basic_shape():
    out = lc._render_icecast_block(_stream())
    # Encoder
    assert 'codec="libmp3lame"' in out
    assert 'b="128k"' in out
    # Samplerate default 44100 (matches Liquidsoap internal frame rate)
    assert "samplerate=44100" in out
    # Connection — "localhost" is normalized to 127.0.0.1 at render time
    # (Windows resolves localhost AAAA-first while Icecast listens
    # IPv4-only; the failed ::1 connect froze the clock on every ICY
    # metadata update — see _normalize_loopback_host).
    assert 'host="127.0.0.1"' in out
    assert "port=8000" in out
    assert 'user="source"' in out
    assert 'password="hackme"' in out
    assert 'mount="/rastatime"' in out
    # Phase-C3 operator-decision: indefinite retry on Icecast outage.
    # fallible=true allows Liquidsoap to keep the output alive across
    # disconnects and retry on its default back-off schedule.  (The
    # 2.4.x on_error callback for explicit retry-delay control has a
    # non-trivial record-typed signature that we leave unset for now.)
    assert "fallible=true" in out
    # The source name we wire up in the template:
    assert "  bus,\n" in out


def test_render_aac_block_uses_aac_codec():
    out = lc._render_icecast_block(_stream(type_="aac"))
    assert 'codec="aac"' in out
    assert 'format="adts"' in out


def test_render_ogg_block_uses_vorbis_codec():
    out = lc._render_icecast_block(_stream(type_="ogg"))
    assert 'codec="libvorbis"' in out
    assert 'format="ogg"' in out


def test_render_opus_block_uses_opus_codec_in_ogg():
    """Opus is libopus codec in an ogg container (matches FfmpegStreamer)."""
    out = lc._render_icecast_block(_stream(type_="opus"))
    assert 'codec="libopus"' in out
    assert 'format="ogg"' in out
    # Opus REJECTS 44100 — default cc_pref sample-rate becomes 48000
    # via the opus clamp.
    assert "samplerate=48000" in out
    assert "samplerate=44100" not in out


def test_render_opus_clamps_invalid_samplerate():
    """Opus with 22050 (FFmpeg-valid, libopus-invalid) → clamp to 48000."""
    out = lc._render_icecast_block(_stream(type_="opus", samplerate=22050))
    assert "samplerate=48000" in out
    assert "samplerate=22050" not in out


def test_render_opus_accepts_valid_samplerate():
    """Opus with 24000 (libopus-valid) → kept."""
    out = lc._render_icecast_block(_stream(type_="opus", samplerate=24000))
    assert "samplerate=24000" in out


def test_render_mp3_custom_samplerate_kept():
    """Non-opus codecs: caller-set samplerate is rendered verbatim."""
    out = lc._render_icecast_block(_stream(type_="mp3", samplerate=48000))
    assert "samplerate=48000" in out
    assert "samplerate=44100" not in out


def test_render_unknown_type_raises():
    with pytest.raises(ValueError) as exc:
        lc._render_icecast_block(_stream(type_="flac"))
    assert "flac" in str(exc.value)


def test_render_bitrate_substituted():
    out = lc._render_icecast_block(_stream(bitrate=192))
    assert 'b="192k"' in out
    assert 'b="128k"' not in out


def test_render_mount_leading_slash_normalised():
    """User pastes 'rastatime' OR '/rastatime' — both render to /rastatime."""
    a = lc._render_icecast_block(_stream(mount="rastatime"))
    b = lc._render_icecast_block(_stream(mount="/rastatime"))
    assert 'mount="/rastatime"' in a
    assert 'mount="/rastatime"' in b


def test_render_password_with_quotes_escaped():
    out = lc._render_icecast_block(_stream(password='secret"with"quotes'))
    assert 'password="secret\\"with\\"quotes"' in out


def test_render_name_with_backslash_escaped():
    out = lc._render_icecast_block(_stream(name=r"RASTATIME\Production"))
    assert r'name="RASTATIME\\Production"' in out


# ---- _render_icecast_outputs --------------------------------------------


def test_render_outputs_empty_list_comment_only():
    out = lc._render_icecast_outputs([])
    assert "no stream outputs configured" in out
    assert "output.icecast" not in out


def test_render_outputs_three_blocks_separated_by_blank_lines():
    blocks = lc._render_icecast_outputs(
        [
            _stream(type_="mp3", mount="mp3-mount"),
            _stream(type_="aac", mount="aac-mount"),
            _stream(type_="ogg", mount="ogg-mount"),
        ]
    )
    assert blocks.count("output.icecast(") == 3
    assert 'mount="/mp3-mount"' in blocks
    assert 'mount="/aac-mount"' in blocks
    assert 'mount="/ogg-mount"' in blocks


# ---- render_rastatime_liq (full template) -------------------------------


def test_full_render_defaults():
    """Render with default telnet/log settings — all placeholders consumed."""
    out = lc.render_rastatime_liq([_stream()])
    # Placeholders all substituted
    assert "${TELNET_HOST}" not in out
    assert "${TELNET_PORT}" not in out
    assert "${LOG_FILE}" not in out
    assert "${ICECAST_OUTPUTS}" not in out
    assert "${CROSSFADE_DURATION}" not in out
    assert "${LOCAL_OUTPUT_BLOCK}" not in out
    # Defaults applied
    assert '"127.0.0.1"' in out
    assert "telnet.port.set(1234)" in out
    assert '"C:/rastatime/logs/liquidsoap.log"' in out
    # Stream output rendered
    assert "output.icecast(" in out
    # Telnet server enabled — critical for the Python engine
    assert "settings.server.telnet.set(true)" in out
    # Silence fallback — critical for Icecast PUT persistence
    assert "fallback(" in out
    assert "blank(" in out
    # Phase-E 2026-05-29: crossfade moved to wrap scheduled ONLY, NOT
    # the whole bus.  Wrapping the bus crashes Liquidsoap with Error 7
    # when the switch contains self-syncing sources (input.harbor +
    # input.http together).  Crossfade still applies between
    # request.queue tracks (the only place track-level fades make
    # semantic sense); DJ + Webstream are continuous live audio and
    # don't need crossfading.
    # 2026-09-27: cross() around the request queue with the rt_cross
    # transition function; the silence arm stays outside.
    assert 'scheduled_x = cross(id="scheduled_x", duration=2.0, rt_transition, scheduled_g)' in out
    assert 'rt_cross = interactive.string("rt_cross", "track")' in out
    assert "[scheduled_x, silence_fallback]" in out
    assert "scheduled = crossfade(" not in out
    # 2026-09-29: the per-track gain sits on the queue, in front of cross
    # (a bus-level amplify kept the first track's gain across crossfades)
    assert (
        'scheduled_g = amplify(id="track_gain", override="replaygain_track_gain", 1., scheduled_q)'
        in out
    )
    assert 'amplify(override="replaygain_track_gain", 1., bus)' not in out
    # Regression guard: no `bus = crossfade(` anywhere in the active
    # script — that was the broken Phase-D-era pattern.
    active = "\n".join(_active_lines(out))
    assert "bus = crossfade(" not in active
    # Default: local soundcard output is enabled via portaudio
    assert "output.portaudio(" in out


def test_full_render_local_output_disabled():
    """RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT=false → no output.portaudio block."""
    out = lc.render_rastatime_liq([_stream()], local_output_enabled=False)
    # Marker comment shows the operator deliberately turned it off.
    assert "local output disabled" in out
    # And no active output.portaudio() call (template docs mention the
    # operator name in comments — only uncommented lines matter).
    for line in out.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("#"):
            continue
        assert "output.portaudio(" not in stripped, (
            f"Unexpected active output.portaudio line: {line!r}"
        )


def test_full_render_local_output_enabled_explicitly():
    """
    Explicit local_output_enabled=True renders output.portaudio with the
    full bus-split: ``bus_for_portaudio = buffer(buffer=0.5, bus)`` as
    an asynchronous clock-crossing bridge, then ``output.portaudio``
    wrapped in ``clock.assign_new(id="portaudio_clock", …)``.

    Background: the C4-attempt ``clock.assign_new`` alone only
    RENAMED the main clock — all sources still shared one worker
    clock because they all referenced the same ``bus``.  The C5
    reality-test (2026-05-28) caught a PortAudio underflow that
    crashed the WHOLE Liquidsoap process mid-recording:

        [clock:2] Source output.portaudio failed while streaming:
            Failure("Portaudio error in write_stream: Output underflowed")!
        [main:3] Shutdown started!

    Real fix: ``buffer()`` between bus and portaudio is the
    canonical Liquidsoap clock-crossing bridge.  Local-soundcard
    underflow gets absorbed by the 500 ms async queue instead of
    crashing the subprocess.

    Note: Liquidsoap 2.4 dropped the ``clock_safe=true`` shortcut,
    so we use the standard clock.assign_new wrapper instead.
    """
    out = lc.render_rastatime_liq([_stream()], local_output_enabled=True)
    assert "output.portaudio(" in out
    assert 'clock.assign_new(id="portaudio_clock"' in out
    # RASTATIME 2026-09-14: the output never stops (mksafe) and is not
    # fallible - an underrun used to stop it and re-open the device with a
    # stale device list (crash or wrong device).  test_local_output_bridge.py
    # covers the block in detail.
    assert "  fallible=false,\n" in out
    assert 'mksafe(id="portaudio_safe", bus_for_portaudio)' in out
    # v2 bus-split (Phase-C5 follow-up 2026-05-28): buffer() with 2.0 s
    # absorption + clock.assign_new on the BUFFER itself (not just the
    # output).  RASTATIME 2026-09-05: sync="auto" — output.portaudio is
    # self-synced (blocking writes), sync="cpu" fought it and logged
    # "Latency is too high" every second whenever the output really
    # played; the buffer() bridge absorbs the drift to the main clock.
    # RASTATIME 2026-09-14: the default bridge is buffer.adaptative (drift
    # compensation); buffer(buffer=2.0, bus) is the switched-off path.
    assert (
        'bus_for_portaudio = buffer.adaptative(id="portaudio_buffer", '
        "fallible=true, buffer=2.0, limit=1.001, bus)"
    ) in out
    # The clock assign must reference bus_for_portaudio (the bridge):
    assert 'clock.assign_new(id="portaudio_clock", sync="auto", [' in out
    assert 'sync="cpu", [' not in out
    # bus_for_portaudio must appear in the clock-assign list AND as the
    # output.portaudio source argument.
    bus_pa_count = out.count("bus_for_portaudio")
    assert bus_pa_count >= 3, (
        f"Expected bus_for_portaudio to appear in: (1) the buffer assignment, "
        f"(2) the clock.assign_new list, (3) the output.portaudio source arg "
        f"— found {bus_pa_count} occurrence(s)."
    )
    # clock_safe was the 2.x-era parameter; it MUST NOT come back as a
    # regression because Liquidsoap 2.4 errors on it.
    assert "clock_safe" not in out


# ---- Phase-C5: output.file recording block -----------------------------


def test_full_render_has_recording_output_file_block():
    """
    Every render must include the per-show recording output.file block
    with id="recording" — that's the telnet hook Pypo's _on_show_record_*
    handlers use to start / stop / set-path the recording.
    """
    out = lc.render_rastatime_liq([_stream()])
    # Active code (not just template-doc comments)
    active = "\n".join(ln for ln in out.splitlines() if not ln.lstrip().startswith("#"))
    assert "output.file(" in active
    assert 'id="recording"' in active
    # MP3@320kbps is the default (operator decision 2026-05-27); since
    # 2026-10-18 Settings -> Local Machine -> Show Recording can change it.
    assert 'codec="libmp3lame"' in active
    assert 'b="320k"' in active
    # Filename via interactive.string + ref-deref so Pypo's
    # `var.set recording_path = "..."` telnet command takes effect.
    # (`var.get` only works on the telnet wire — in .liq script-code
    # it would error "Undefined variable var".)
    assert "interactive.string(" in active
    assert '"recording_path"' in active
    assert "recording_path()" in active
    # fallible=true: transient device hiccups don't kill the output.
    # NOTE: start=false was the original design but Liquidsoap-2.4.4
    # doesn't honour `recording.start` correctly with start=false
    # (no file ever opens).  C5 falls back to default start=true and
    # Pypo issues `recording.stop` right after engine init to silence
    # the initial sentinel-file write.
    assert "fallible=true" in active
    # Recording-source is the broadcast bus — same as listeners hear
    # (post-switch, post-crossfade, post-amplify).  Last positional arg.
    # We assert the bus name appears in the recording block by scoping
    # to the output.file(id="recording") slice.
    rec_idx = active.index('id="recording"')
    rec_block = active[rec_idx : rec_idx + 600]
    assert "  bus,\n" in rec_block


# ---- Phase-C4: input.harbor + switch -----------------------------------


def test_full_render_no_harbor_keeps_bus_scheduled():
    """Both harbor passwords unset → bus is plain scheduled, no input.harbor."""
    out = lc.render_rastatime_liq([_stream()])
    # No input.harbor (active) — only the doc-stub comment.
    for line in out.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("#"):
            continue
        assert "input.harbor(" not in stripped, f"Unexpected active input.harbor line: {line!r}"
    # Bus is the direct scheduled assignment (no switch wrapper).
    assert "bus = scheduled" in out
    assert "no DJ-source harbor enabled" in out


def _active_lines(rendered: str):
    """Return rendered lines that aren't pure-comment (template-header docs)."""
    return [ln for ln in rendered.splitlines() if not ln.lstrip().startswith("#")]


# ---- 24/7 hourly recording block (RASTATIME 2026-06-05) ----------------


def test_hourly_disabled_renders_stub():
    """enabled=False -> a comment stub, no active recorder."""
    out = lc._render_hourly_recording_block(enabled=False, folder="C:/r/247")
    assert 'id="recording_hourly"' not in out
    assert "disabled" in out.lower()


def test_hourly_enabled_without_folder_renders_stub():
    """enabled but empty folder -> stub (incomplete config is not active)."""
    out = lc._render_hourly_recording_block(enabled=True, folder="")
    assert 'id="recording_hourly"' not in out
    assert "disabled" in out.lower()


def test_hourly_enabled_basic_shape():
    """
    enabled + folder -> output.file(id="recording_hourly") on the bus,
    rotating via reopen_when, with the seg seeded (no boot-reopen).
    """
    out = lc._render_hourly_recording_block(
        enabled=True,
        folder="C:/rastatime/247",
        fmt="mp3",
        bitrate=192,
    )
    assert 'id="recording_hourly"' in out
    assert "reopen_when=rec247_reopen" in out
    # §23.171: 5 s, not the Liquidsoap default 120 s (a restart shortly
    # before a boundary must not delay the next piece)
    assert "reopen_delay={5.}" in out
    assert "reopen_delay={120.}" not in out
    # seg seeded with the CURRENT piece (not -1) so there is no spurious
    # reopen at boot that would split the first piece into two files.
    assert "rec247_seg = ref(rec247_start_of(time()))" in out
    # §23.170: no plan = full hours; named after the start of the piece
    assert 'rec247_minutes = interactive.float("rec247.minutes", 60.0)' in out
    assert 'rec247_change_at = interactive.float("rec247.change_at", 0.0)' in out
    assert '  hm  = time.string(time=start, "%H-%M")\n' in out
    assert '#{day} #{hm}"' in out
    # default 192 kbps MP3 (operator-chosen archive default).
    assert 'codec="libmp3lame"' in out
    assert 'b="192k"' in out
    # taps the broadcast bus (bit-identical to listeners).
    assert "  bus,\n" in out
    # per-day subfolder is created on reopen.
    assert "file.mkdir(" in out
    # RASTATIME 2026-09-16: a restart inside the hour never truncates the
    # running hour file - it continues in <hour>-00.2.<ext> (append=true
    # does not append with the ffmpeg muxer on this build).
    assert "append=true" not in out
    assert "while file.exists(candidate(n())) do n := n() + 1 end" in out
    assert 'else "#{base}.#{n}.mp3" end' in out


def test_hourly_piece_length_comes_from_the_last_change():
    """§23.170 - the plan seeds the three interactive floats (last change)."""
    plan = (
        '[{"from": "2026-12-17T14:00:00Z", "minutes": 30},'
        ' {"from": "2026-12-17T15:00:00Z", "minutes": 15}]'
    )
    out = lc._render_hourly_recording_block(enabled=True, folder="C:/r/247", plan=plan)
    assert 'interactive.float("rec247.minutes", 30.0)' in out
    assert 'interactive.float("rec247.change_minutes", 15.0)' in out
    assert 'interactive.float("rec247.change_at", 1797519600.0)' in out
    # the script switches at change_at by itself, and only to a known length
    assert "if rec247_change_at() > 0. and t >= rec247_change_at() then" in out
    assert "if m == 60. or m == 30. or m == 15. or m == 10. then m * 60. else 3600. end" in out
    assert "floor(t / l) * l" in out


def test_hourly_disabled_still_defines_the_piece_variables():
    """var.set from the scheduler must not fail while the recorder is off."""
    out = lc._render_hourly_recording_block(enabled=False, folder="")
    assert 'id="recording_hourly"' not in out
    assert 'interactive.float("rec247.minutes", 60.0)' in out
    assert 'interactive.float("rec247.change_minutes", 0.0)' in out


def test_hourly_bad_plan_is_full_hours():
    out = lc._render_hourly_recording_block(enabled=True, folder="C:/r/247", plan="{nonsense")
    assert 'interactive.float("rec247.minutes", 60.0)' in out
    assert 'interactive.float("rec247.change_at", 0.0)' in out


def test_hourly_folder_backslashes_normalised_to_forward():
    """Windows path with backslashes -> forward slashes for Liquidsoap."""
    out = lc._render_hourly_recording_block(
        enabled=True,
        folder="C:\\rastatime\\247\\",
    )
    assert "C:/rastatime/247/" in out
    assert "\\rastatime" not in out


def test_hourly_bitrate_substituted():
    out = lc._render_hourly_recording_block(
        enabled=True,
        folder="C:/r",
        bitrate=256,
    )
    assert 'b="256k"' in out


def test_hourly_format_aac_uses_adts():
    out = lc._render_hourly_recording_block(enabled=True, folder="C:/r", fmt="aac")
    assert 'format="adts"' in out
    assert "#{base}.aac" in out


def test_hourly_format_ogg_uses_vorbis():
    out = lc._render_hourly_recording_block(enabled=True, folder="C:/r", fmt="ogg")
    assert 'codec="libvorbis"' in out
    assert "#{base}.ogg" in out


def test_hourly_format_opus_clamps_samplerate():
    out = lc._render_hourly_recording_block(
        enabled=True,
        folder="C:/r",
        fmt="opus",
        samplerate=44100,
    )
    assert 'codec="libopus"' in out
    assert "samplerate=48000" in out
    assert "#{base}.opus" in out


def test_hourly_unknown_format_raises():
    with pytest.raises(ValueError):
        lc._render_hourly_recording_block(enabled=True, folder="C:/r", fmt="flac")


def test_full_render_hourly_disabled_by_default_no_placeholder():
    """
    Default render: no enable flag -> stub, and the template placeholder
    must be fully substituted (a leaked ${...} would break Liquidsoap).
    """
    out = lc.render_rastatime_liq([_stream()])
    assert "${HOURLY_RECORDING_BLOCK}" not in out
    assert 'id="recording_hourly"' not in "\n".join(_active_lines(out))


def test_full_render_hourly_enabled_no_placeholder_and_present():
    out = lc.render_rastatime_liq(
        [_stream()],
        hourly_recording_enabled=True,
        hourly_recording_folder="C:/rastatime/247",
        hourly_recording_format="mp3",
        hourly_recording_bitrate=192,
    )
    assert "${HOURLY_RECORDING_BLOCK}" not in out
    active = "\n".join(_active_lines(out))
    assert 'id="recording_hourly"' in active
    # co-exists with the per-show recorder (both output.file on the bus).
    assert 'id="recording"' in active


def test_read_hourly_config_returns_safe_dict():
    """
    The cc_pref reader returns a complete dict with safe types even when
    the ORM is unavailable (it must never raise).
    """
    cfg = lc.read_hourly_recording_config_from_db()
    assert set(cfg) == {
        "enabled",
        "folder",
        "format",
        "bitrate",
        "retention_days",
    }
    assert isinstance(cfg["enabled"], bool)
    assert isinstance(cfg["bitrate"], int)
    assert isinstance(cfg["retention_days"], int)


def test_full_render_main_only_harbor():
    """Only main_password set → input.harbor for master_dj + switch(master, scheduled)."""
    out = lc.render_rastatime_liq(
        [_stream()],
        harbor_main_password="hackme-main",
    )
    active = "\n".join(_active_lines(out))
    assert "master_dj = input.harbor" in active
    assert 'id="master_dj"' in active
    # Phase-C4 workaround: both mounts default to port 8001 because the
    # Liquidsoap-2.4 multi-port harbor bug only lets one of two distinct
    # ports come up.
    assert "port=8001" in active
    assert 'password="hackme-main"' in active
    # No show block in active code
    assert "show_dj = input.harbor" not in active
    # Switch wraps master and scheduled (no show arm)
    assert "bus = switch(" in active
    assert "source.is_ready(master_dj)" in active
    assert "source.is_ready(show_dj)" not in active


def test_full_render_show_only_harbor():
    """Only show_password set → only show_dj source + switch(show, scheduled)."""
    out = lc.render_rastatime_liq(
        [_stream()],
        harbor_show_password="hackme-show",
    )
    active = "\n".join(_active_lines(out))
    assert "show_dj = input.harbor" in active
    # Phase-C4 workaround: show defaults to port 8001 too (shared with
    # master). Liquidsoap-2.4 multi-port harbor bug forced the merge.
    assert "port=8001" in active
    assert 'password="hackme-show"' in active
    assert "master_dj = input.harbor" not in active
    assert "source.is_ready(show_dj)" in active
    assert "source.is_ready(master_dj)" not in active


def test_full_render_both_harbor_mounts_share_port_by_default():
    """
    Both passwords set + default ports → both harbor mounts must
    share the same port (Phase-C4 workaround for Liquidsoap-2.4
    multi-port silent-fail bug).
    """
    out = lc.render_rastatime_liq(
        [_stream()],
        harbor_main_password="m",
        harbor_show_password="s",
    )
    active = "\n".join(_active_lines(out))
    # Both harbor blocks present
    assert "master_dj = input.harbor" in active
    assert "show_dj = input.harbor" in active
    # Both bound to port 8001 by default (NOT 8001 + 8002).
    # Count "port=8001" occurrences — should be 2 (one per harbor block).
    assert active.count("port=8001") == 2
    # And explicitly: NO port=8002 in the active code
    assert "port=8002" not in active


def test_full_render_both_harbor_passwords():
    """Both passwords → both input.harbor blocks + 3-arm switch."""
    out = lc.render_rastatime_liq(
        [_stream()],
        harbor_main_password="m-pw",
        harbor_show_password="s-pw",
    )
    assert "master_dj = input.harbor" in out
    assert "show_dj = input.harbor" in out
    # Order in the switch: master first (priority), show second,
    # scheduled fallback last.
    bus_idx = out.index("bus = switch(")
    bus_block = out[bus_idx : bus_idx + 800]  # the show arm's gate grew 2026-11-18
    master_pos = bus_block.index("master_dj")
    show_pos = bus_block.index("show_dj")
    scheduled_pos = bus_block.index("scheduled)")
    assert master_pos < show_pos < scheduled_pos


def test_full_render_switch_is_not_track_sensitive():
    """
    Operator-decision 2026-05-28 Phase-D Stück-B: when a DJ connects
    via input.harbor, the switch must take over IMMEDIATELY (not wait
    for the currently-playing scheduled track to end).  Trade-off:
    crossfade-shortens the current track for fast take-over.

    Regression guard: switch operator must be track_sensitive=false.
    Previously was track_sensitive=true which caused 0-N-minute
    delay between DJ-connect and audible take-over.
    """
    out = lc.render_rastatime_liq(
        [_stream()],
        harbor_main_password="m-pw",
        harbor_show_password="s-pw",
    )
    # The bus = switch(...) block must contain track_sensitive=false
    bus_idx = out.index("bus = switch(")
    bus_block = out[bus_idx : bus_idx + 500]
    assert "track_sensitive=false" in bus_block, (
        f"switch operator must be track_sensitive=false for immediate "
        f"DJ-take-over (operator decision 2026-05-28); got:\n{bus_block}"
    )
    assert "track_sensitive=true" not in bus_block


def test_full_render_harbor_password_escapes_special_chars():
    """Quote / backslash in harbor password is escaped for Liquidsoap parser."""
    out = lc.render_rastatime_liq(
        [_stream()],
        harbor_main_password=r'has"quote\and-back',
    )
    assert r'password="has\"quote\\and-back"' in out


def test_full_render_custom_harbor_ports():
    """
    Custom ports + mount names propagate.  Note: operator-explicit
    distinct ports bypass the C4 default-merge — the operator takes
    responsibility for the Liquidsoap-2.4 multi-harbor risk if they
    set different ports manually.
    """
    out = lc.render_rastatime_liq(
        [_stream()],
        harbor_main_password="x",
        harbor_main_port=9001,
        harbor_main_mount="custom-main",
        harbor_show_password="y",
        harbor_show_port=9002,
        harbor_show_mount="custom-show",
    )
    assert "port=9001" in out
    assert 'input.harbor(\n  "custom-main"' in out
    assert "port=9002" in out
    assert 'input.harbor(\n  "custom-show"' in out


def test_full_render_harbor_buffer_seconds():
    """harbor_buffer_seconds substituted in the buffer=... argument."""
    out = lc.render_rastatime_liq(
        [_stream()],
        harbor_main_password="x",
        harbor_buffer_seconds=3.5,
    )
    assert "buffer=3.5" in out


def test_full_render_custom_telnet_and_log():
    out = lc.render_rastatime_liq(
        [_stream()],
        telnet_host="192.168.1.50",
        telnet_port=4242,
        log_file="D:/logs/ls.log",
    )
    assert '"192.168.1.50"' in out
    assert "telnet.port.set(4242)" in out
    assert '"D:/logs/ls.log"' in out


def test_full_render_custom_crossfade_duration():
    """Custom crossfade duration appears in crossfade() call."""
    out = lc.render_rastatime_liq([_stream()], crossfade_duration=5.0)
    assert "duration=5.0" in out


def test_full_render_crossfade_disabled():
    """crossfade_duration=0 produces duration=0.0 (disables crossfade)."""
    out = lc.render_rastatime_liq([_stream()], crossfade_duration=0.0)
    # duration=0.0 means Liquidsoap performs no crossfade, but the
    # crossfade() operator still wraps the source — that's fine, it
    # becomes effectively a no-op pass-through.
    assert "duration=0.0" in out


def test_crossfade_block_track_and_show_shapes():
    """2026-09-27: track 1 s / show 2.5 s -> buffer 2.5 s, shapes per mode."""
    block = lc._render_crossfade_block(1.0, 2.5)
    assert "duration=2.5, rt_transition, scheduled_g" in block
    # natural in-show: fade the LAST second of the 2.5 s tail, new track
    # waits 1.5 s then fades in over 1 s
    assert "fade.out(duration=t_out, delay=t_delay, old_s)" in block
    # 2026-09-29: the overlap d of each transition comes from rt_dur
    # (-1 = the house value rendered here); wait = buffer - d
    assert 'rt_dur = interactive.float("rt_dur", -1.0)' in block
    assert "d1 = if d0 < 0. then 1.0 else d0 end" in block
    assert "buf = 2.5" in block and "wait = buf - d" in block
    assert "sequence([blank(duration=wait), fade.in(duration=t_in, new.source)])" in block
    # natural show boundary: old fades over its last 2.5 s, new follows
    assert "sequence([fade.out(duration=s_out, delay=s_delay, old_s), new.source])" in block
    # RASTATIME 2026-11-13 - the fade sd is the house show crossfade unless
    # rt_dur carries one for THIS boundary (Auto DJ buffer track), never
    # more than the buffer; sd < 0.05 = the old track plays out
    assert "sd0 = if d0 < 0. then 2.5 else d0 end" in block
    assert "sd = if sd0 > buf then buf else sd0 end" in block
    assert "s_out = if old_nf then 0.001 else (if sd < 0.05 then 0.05 else sd end) end" in block
    assert "s_delay = if old_nf then 999999.0 else buf - sd end" in block
    assert (
        'elsif mode == "show" then\n    if cut > 0.05 then' in block
        and "    else\n    if sd < 0.05 then\n      sequence([old_s, new.source])\n    else\n"
        "      sequence([fade.out(duration=s_out, delay=s_delay, old_s), new.source])\n    end\n"
        in block
    )
    # overbook at a show boundary: new at once, old fades under it
    assert (
        'elsif mode == "show_skip" then\n    s_cut2 = if cut > 0.05 then 0.3 else s_cut end\n    add(normalize=false, [fade.in(duration=0.05, new.source),\n                          fade.out(duration=s_cut2, max_duration(s_cut2, old_s))])'
        in block
    )
    # RASTATIME 2026-11-06 - strict show boundary: rt_cut shapes the natural
    # show transition so the old tail ends 0.3 s before the boundary
    assert 'rt_cut = interactive.float("rt_cut", 0.0)' in block
    assert "cut = rt_cut()" in block
    assert "play = rem - cut - 0.3" in block
    assert (
        "sequence([fade.out(duration=0.3, delay=play, max_duration(play + 0.3, old_s)), new.source])"
        in block
    )
    assert "s_cut = if old_nf then 0.05 else 2.5 end" in block
    # RASTATIME 2026-11-07 - a show never starts early: rt_hold holds silence
    # between the old track's end and the new show's row start
    assert 'rt_hold = interactive.float("rt_hold", 0.0)' in block
    assert "hold = rt_hold()" in block
    assert (
        "elsif hold > 0.05 then\n    if sd < 0.05 then\n      sequence([old_s, blank(duration=hold), new.source])\n"
        "    else\n      sequence([fade.out(duration=s_out, delay=s_delay, old_s), blank(duration=hold), new.source])"
        in block
    )
    # in-show skip trims the tail to the track crossfade
    assert "fade.out(duration=t_cut, max_duration(t_cut, old_s))" in block
    assert "t_cut = if old_nf then 0.05 else fd end" in block
    # "No Fade during Crossover": the flagged side keeps its level
    assert 'rt_nofade = interactive.string("rt_nofade", "-")' in block
    assert "t_in = if new_nf then 0.05 else fd end" in block
    assert "t_out = if old_nf then 0.001 else fd end" in block
    assert "t_delay = if old_nf then 999999.0 else wait end" in block
    assert '"cut"' not in block
    # empty partner or explicit instant: 50 ms hand-over.  2026-10-01: a
    # QUIET tail is no reason - the shortcut dropped the whole buffered
    # tail and the successor ran up to BUFFER seconds early.
    assert 'if mode == "instant" or rem < 0.15 then' in block
    assert "db_level" not in block


def test_crossfade_block_new_track_metadata_wins():
    """2026-09-28: add() forwards only the first source's metadata and cross
    replays the ending track's metadata on its tail -> the stream title and
    the Live Text lagged one track.  New track first, tail without metadata."""
    for track, show in ((1.0, 2.5), (3.0, 1.0), (1.0, 1.0)):
        block = lc._render_crossfade_block(track, show)
        assert (
            "old_s = source.drop.metadata(old.source)" in block
        )  # drop_metadata is deprecated in 2.4
        # an add list ends with "])" at a line end; the inner sequence ends with "]),"
        for add_list in re.findall(r"add\(normalize=false, \[(.*?)\]\)\n", block, re.S):
            # the new track (fade.in / blank + fade.in) is the first element,
            # the old tail (old_s) comes second
            assert add_list.lstrip().startswith(("fade.in(", "sequence([blank(")), add_list
            assert add_list.index("new") < add_list.index("old_s"), add_list
        assert "old.source" not in block.replace("source.remaining(old.source)", "").replace(
            "source.drop.metadata(old.source)", ""
        )


def test_crossfade_block_zero_durations_never_fade():
    block = lc._render_crossfade_block(0.0, 0.0)
    assert lc.crossfade_buffer_seconds(0.0, 0.0) == lc.CROSSFADE_BUFFER_FLOOR_SECONDS
    assert "duration=0.5, rt_transition, scheduled_g" in block
    # track natural + show natural degrade to a plain sequence, skips to instant
    assert block.count("sequence([old_s, new.source])") == 2
    assert block.count("rt_instant(old_s, new.source)") >= 3
    assert "fade.in(duration=0.0," not in block and "fade.in(duration=0.0)" not in block


def test_crossfade_block_equal_durations_have_no_wait():
    block = lc._render_crossfade_block(1.0, 1.0)
    # no wait when the overlap fills the buffer: decided at run time
    assert "elsif wait < 0.01 then" in block
    assert (
        "fade.in(duration=t_in, new.source),\n                            fade.out(duration=t_out, delay=t_delay, old_s)"
        in block
    )


def test_full_render_show_crossfade_reaches_block_and_bus():
    out = lc.render_rastatime_liq(
        [_stream()],
        crossfade_duration=1.0,
        show_crossfade_duration=3.0,
    )
    assert "# track crossfade 1.0 s, show crossfade 3.0 s, tail buffer 3.0 s" in out
    assert (
        "fade.out(duration=3.0, old)])" in out
    )  # bus input switches (new arm first since 2026-11-09)
    assert "${CROSSFADE_BLOCK}" not in out


def test_full_render_crossfade_fractional():
    """Sub-second crossfade renders without losing precision."""
    out = lc.render_rastatime_liq([_stream()], crossfade_duration=1.25)
    assert "duration=1.25" in out


# ---- _format_crossfade_duration -----------------------------------------


@pytest.mark.parametrize(
    "value,expected",
    [
        (0, "0.0"),
        (0.0, "0.0"),
        (1, "1.0"),
        (2.0, "2.0"),
        (2.5, "2.5"),
        (2.50, "2.5"),
        (1.25, "1.25"),
        (2.123456, "2.12"),  # rounds to 2 decimals
    ],
)
def test_format_crossfade_duration(value, expected):
    assert lc._format_crossfade_duration(value) == expected


def test_full_render_no_streams_keeps_telnet_intact():
    """Zero streams configured — telnet block still rendered correctly."""
    out = lc.render_rastatime_liq([])
    assert "settings.server.telnet.set(true)" in out
    assert "no stream outputs configured" in out
    # (We don't bother grepping that no `output.icecast(` is present
    #  in the rendered file — the template's documentation block
    #  legitimately mentions the operator name in a comment.  The
    #  meaningful guarantee is the comment marker check above:
    #  the empty-list branch of _render_icecast_outputs ran.)


def test_full_render_no_leftover_dollar_placeholders():
    """
    Guard against a future template edit adding a new ${X} placeholder
    that the renderer forgets to substitute — the resulting .liq would
    fail to parse (Liquidsoap doesn't natively understand ${X} syntax).
    """
    out = lc.render_rastatime_liq([_stream()])
    # No literal "${" sequences should survive rendering — every
    # placeholder must either be substituted or never have been written
    # with the dollar prefix in the first place (the doc-header uses
    # the dollar-free {X} form on purpose).
    assert "${" not in out, (
        "Leftover ${...} placeholder in rendered .liq — "
        "the renderer needs an extra .replace() call."
    )


def test_full_render_log_path_with_quotes_escaped():
    """Awkward log path with quote characters — must escape."""
    out = lc.render_rastatime_liq(
        [_stream()],
        log_file=r'C:/with"quote.log',
    )
    assert r"C:/with\"quote.log" in out


# ---- write_rastatime_liq ------------------------------------------------


def test_write_creates_file_and_reports_changed(tmp_path: Path):
    out = tmp_path / "rastatime.liq"
    changed = lc.write_rastatime_liq(out, [_stream()])
    assert changed is True
    assert out.exists()
    text = out.read_text(encoding="utf-8")
    assert "output.icecast(" in text


def test_write_unchanged_returns_false(tmp_path: Path):
    out = tmp_path / "rastatime.liq"
    lc.write_rastatime_liq(out, [_stream()])
    # Same inputs again → no change
    changed = lc.write_rastatime_liq(out, [_stream()])
    assert changed is False


def test_write_changed_input_returns_true(tmp_path: Path):
    out = tmp_path / "rastatime.liq"
    lc.write_rastatime_liq(out, [_stream(mount="first")])
    # Different stream → change
    changed = lc.write_rastatime_liq(out, [_stream(mount="second")])
    assert changed is True
    assert 'mount="/second"' in out.read_text(encoding="utf-8")


def test_write_no_bom(tmp_path: Path):
    """Liquidsoap parser tripped on BOM in Phase-0 setup — explicitly NO bom."""
    out = tmp_path / "rastatime.liq"
    lc.write_rastatime_liq(out, [_stream()])
    raw = out.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), "Rendered file must not have BOM"


def test_write_atomic_no_tmp_leftover(tmp_path: Path):
    """After a successful write the .tmp file must not be left around."""
    out = tmp_path / "rastatime.liq"
    lc.write_rastatime_liq(out, [_stream()])
    assert not (tmp_path / "rastatime.liq.tmp").exists()


# ---- Smoke test: rendered template still parses placeholder-free --------


def test_template_has_all_expected_placeholders():
    """
    Guard against a future template edit that drops a placeholder we
    still need.  If someone removes ${ICECAST_OUTPUTS} from the template
    without also removing the renderer's replace(), the rendered file
    would silently lose the Icecast configuration — this test catches that.
    """
    text = lc._DEFAULT_TEMPLATE_PATH.read_text(encoding="utf-8")
    for placeholder in (
        "${TELNET_HOST}",
        "${TELNET_PORT}",
        "${LOG_FILE}",
        "${CROSSFADE_BLOCK}",
        "${LOCAL_OUTPUT_BLOCK}",
        "${HARBOR_INPUTS_BLOCK}",
        "${WEBSTREAM_INPUT_BLOCK}",
        "${LINEIN_INPUT_BLOCK}",
        "${BUS_SOURCE_BLOCK}",
        "${ICECAST_OUTPUTS}",
        "${HOURLY_RECORDING_BLOCK}",
    ):
        assert placeholder in text, f"Template lost expected placeholder {placeholder}"


# ---- Phase-E: webstream input.http block -------------------------------


def test_full_render_default_includes_webstream_input_block():
    """
    Default render (DEFAULT_WEBSTREAM_ENABLED=True) MUST include the
    input.http webstream source + the amplify-gain wrapper + the
    switch-arm.  Phase-E 2026-05-29 makes scheduled webstreams work
    via Liquidsoap; the renderer must produce all three pieces.
    """
    out = lc.render_rastatime_liq([_stream()])
    active = "\n".join(_active_lines(out))
    # RASTATIME 2026-09-08: a FRESH input.http per slot.  The bus arm is
    # a source.dynamic (id "webstream") that holds the current slot's
    # bridge, source.fail() between slots; webstream.start opens a new
    # input.http (start=true, numbered id) + a new bridge, webstream.stop
    # drops them.  A reused input.http hung 20-110 s on restart in four
    # of five production-like replica runs (Windows Duppy wake-up).
    assert 'webstream_raw = source.dynamic(id="webstream", self_sync=false,' in active
    assert "webstream_current = ref(source.fail())" in active
    assert 'input.http(id="webstream_in_#{n}", start=true, self_sync=false,' in active
    assert "start=false" not in active.split("linein")[0]  # no idle static input any more
    # max_buffer / timeout / poll_delay rendered with the defaults
    assert (
        f"max_buffer={lc._format_crossfade_duration(lc.DEFAULT_WEBSTREAM_MAX_BUFFER_SECONDS)}"
        in active
    )
    assert (
        f"timeout={lc._format_crossfade_duration(lc.DEFAULT_WEBSTREAM_TIMEOUT_SECONDS)}" in active
    )
    assert (
        f"poll_delay={lc._format_crossfade_duration(lc.DEFAULT_WEBSTREAM_POLL_DELAY_SECONDS)}"
        in active
    )
    # amplify-gain wrapper with interactive.float("webstream.gain", 1.0)
    # around the dynamic arm
    assert 'interactive.float("webstream.gain", 1.0)' in active
    assert "webstream = amplify({webstream_gain()}, webstream_raw)" in active
    # a fresh 5 s bridge (max 10 s) per slot - no stale audio from the
    # previous slot, and crossfade-compatible like before
    # RASTATIME 2026-11-05: the bridge values are interactive variables
    # PLAYOUT sets per webstream before webstream.start (defaults 5/10).
    assert 'interactive.float("webstream.bridge", 5.0)' in active
    assert 'interactive.float("webstream.bridge_max", 10.0)' in active
    assert "bm = if bm < bb then bb else bm end" in active
    assert ('b = buffer(id="webstream_bridge_#{n}",\n      buffer=bb, max=bm, s)') in active
    assert "buffer=10.0,\n  max=20.0" not in active
    # PLAYOUT's telnet contract is registered by the template itself
    for cmd in ('"url"', '"start"', '"stop"', '"status"', '"ready"'):
        assert cmd in active, cmd
    assert "def webstream_start() =" in active and "def webstream_stop() =" in active
    assert "source.is_ready(webstream)" in active
    assert lc.DEFAULT_WEBSTREAM_TIMEOUT_SECONDS == 3.0
    assert lc.DEFAULT_WEBSTREAM_POLL_DELAY_SECONDS == 0.5
    assert "timeout=3.0," in active and "poll_delay=0.5," in active
    # Switch must include the webstream arm at priority between
    # DJ-sources and scheduled.
    bus_idx = active.index("bus = switch(")
    bus_block = active[bus_idx : bus_idx + 400]
    assert "source.is_ready(webstream)" in bus_block


def test_full_render_webstream_disabled_renders_stub_comment():
    """
    With webstream_enabled=False (render option) the renderer
    emits ONLY a comment stub for the webstream block — no
    webstream_raw + no webstream_gain + no switch-arm.

    Note: linein also uses input.http, so we disable both here to
    test the webstream-only-disabled stub semantics in isolation.
    """
    out = lc.render_rastatime_liq(
        [_stream()],
        webstream_enabled=False,
        linein_enabled=False,
    )
    active = "\n".join(_active_lines(out))
    # No active input.http for webstream (or linein, since both off here)
    assert "input.http(" not in active
    assert "webstream_raw" not in active
    assert "webstream_gain" not in active
    # Switch arm for webstream MUST NOT appear (would reference missing source)
    assert "source.is_ready(webstream)" not in active


def test_full_render_webstream_custom_buffer_timeout_poll():
    """Custom webstream tuning params propagate to the rendered input.http."""
    out = lc.render_rastatime_liq(
        [_stream()],
        webstream_max_buffer_seconds=15.0,
        webstream_timeout_seconds=5.0,
        webstream_poll_delay_seconds=1.5,
    )
    assert "max_buffer=15.0" in out
    assert "timeout=5.0" in out
    assert "poll_delay=1.5" in out


def test_full_render_webstream_switch_priority_below_dj_above_scheduled():
    """
    Switch-arm priority: master_dj > show_dj > webstream > linein > scheduled.
    Critical for live-radio semantics — DJ-takeover beats everything,
    webstream + linein beat silence-fallback.  (linein/webstream
    ordering is arbitrary; a single slot is never both at the same time.)
    """
    out = lc.render_rastatime_liq(
        [_stream()],
        harbor_main_password="m-pw",
        harbor_show_password="s-pw",
        # webstream + linein default to enabled
    )
    bus_idx = out.index("bus = switch(")
    bus_block = out[bus_idx : bus_idx + 800]
    master_pos = bus_block.index("master_dj")
    show_pos = bus_block.index("show_dj")
    webstream_pos = bus_block.index("webstream)")
    linein_pos = bus_block.index("linein)")
    scheduled_pos = bus_block.index("scheduled)")
    assert master_pos < show_pos < webstream_pos < linein_pos < scheduled_pos


def test_full_render_no_harbor_but_webstream_enabled_uses_switch():
    """
    No DJ sources but webstream enabled → switch still wraps (no fallback
    to the C3-era `bus = scheduled` direct assignment).
    """
    out = lc.render_rastatime_liq([_stream()])  # defaults: no harbor, webstream on
    active = "\n".join(_active_lines(out))
    # Must use the switch wrapper (not the bare bus = scheduled)
    assert "bus = switch(" in active
    # And the switch must reference both webstream + scheduled
    assert "source.is_ready(webstream)" in active
    bus_idx = active.index("bus = switch(")
    bus_block = active[bus_idx : bus_idx + 400]
    assert "scheduled)" in bus_block
    # NO master/show in this scenario
    assert "master_dj" not in active
    assert "show_dj" not in active


def test_full_render_no_harbor_no_webstream_bare_bus_scheduled():
    """
    No DJ sources AND webstream + linein disabled → bus = scheduled
    directly (no switch wrapper noise, matches C3-era behaviour for
    legacy deployments).
    """
    out = lc.render_rastatime_liq(
        [_stream()],
        webstream_enabled=False,
        linein_enabled=False,
    )
    active = "\n".join(_active_lines(out))
    assert "bus = scheduled" in active
    # And specifically no switch wrapper for the bus assignment
    # (other switch operators may exist in the template doc-area)
    for line in active.splitlines():
        if line.startswith("bus = "):
            assert "switch" not in line, (
                f"Bare bus= line should not wrap switch when no upstream "
                f"sources active; got: {line!r}"
            )


# ---- Phase-F-2: linein input.ffmpeg(format=dshow) block ---------------


def test_full_render_default_includes_linein_input_block():
    """
    Default render (DEFAULT_LINEIN_ENABLED=True) MUST include the
    input.ffmpeg(format="dshow") linein source + the server.register
    command block + switch-arm.  Phase-F-2 (2026-05-30) replaced the
    input.http + FfmpegLineinCapture approach with direct dshow capture.
    """
    out = lc.render_rastatime_liq([_stream()])
    active = "\n".join(_active_lines(out))
    assert "linein_raw = input.ffmpeg(" in active
    assert 'id="linein"' in active
    assert 'format="dshow"' in active
    assert "start=false" in active
    assert "self_sync=false" in active
    # Empty initial input spec (Pypo sets it via linein.set_url before start)
    assert '  "",' in active
    # stereo() fixes the polymorphic input.ffmpeg type for the switch
    # (2026-11-02: audio_to_stereo is deprecated in Liquidsoap 2.4.6)
    assert "linein_dshow = stereo(linein_raw)" in active
    assert "audio_to_stereo(" not in active
    # input.ffmpeg does NOT auto-register commands → manual server.register
    assert "server.register(" in active
    assert 'namespace="linein"' in active
    assert '"set_url"' in active
    assert '"start"' in active
    assert '"stop"' in active
    assert '"status"' in active
    # RASTATIME 2026-08-31 — multichannel path: the fixed-URL
    # input.http companion source consuming /linein-capture, and the
    # fallback that folds both paths into the single `linein` arm.
    # RASTATIME 2026-10-21 - a fresh input.http per slot behind a
    # source.dynamic arm (the reused one did not reconnect on its second
    # start); the telnet contract linein_http.start/stop is kept.
    assert 'linein_http_raw = source.dynamic(id="linein_http", self_sync=false,' in active
    assert 's = input.http(id="linein_http_in_#{n}", start=true, self_sync=false,' in active
    assert '    "http://127.0.0.1:8000/linein-capture")' in active
    assert "linein_http = stereo(linein_http_raw)" in active
    # RASTATIME 2026-11-16 - a silent output pulls the armed input while the
    # gate is closed, so the pre-warmed input is connected at the gate (it
    # only connected 1-2 s after the gate opened); exactly one, after the arm
    assert active.count('output.dummy(id="linein_http_warm", fallible=true, linein_http_raw)') == 1
    assert active.index("linein_http = stereo(linein_http_raw)") < active.index(
        'output.dummy(id="linein_http_warm"'
    )
    assert (
        'server.register(namespace="linein_http", description="Open a fresh input for the /linein-capture mount",'
        in active
    )
    assert '"start", fun (_) -> linein_http_start())' in active
    assert '"stop", fun (_) -> linein_http_stop())' in active
    # RASTATIME 2026-11-01 - stop drains the armed input instead of
    # detaching it (a detached input.http never processes its stop)
    assert "def linein_http_drain_done(name, st) =" in active
    assert "thread.run.recurrent(delay=0.5, check)" in active
    assert "linein_http_reap()" not in active
    assert "linein_http_zombies" not in active
    assert "linein_http_raw = input.http(" not in active
    # RASTATIME 2026-10-02 - the folded arm runs through the per-line-in
    # input gain (var.set linein.gain, unity by default).
    assert 'linein_gain = interactive.float("linein.gain", 1.0)' in active
    assert (
        "linein = amplify({linein_gain()},\n"
        "  fallback(track_sensitive=false, [linein_dshow, linein_http]))" in active
    )
    # The dshow source itself must NOT have turned into input.http
    assert "linein_raw = input.http(" not in active
    # Switch arm
    bus_idx = active.index("bus = switch(")
    bus_block = active[bus_idx : bus_idx + 500]
    assert "source.is_ready(linein)" in bus_block


def test_full_render_linein_disabled_renders_stub_comment():
    """
    With linein_enabled=False (render option) the renderer
    emits ONLY a comment stub — no input.ffmpeg + no switch-arm.
    """
    out = lc.render_rastatime_liq(
        [_stream()],
        linein_enabled=False,
    )
    active = "\n".join(_active_lines(out))
    # No active linein source or its server.register block
    assert "linein = input.ffmpeg(" not in active
    assert 'namespace="linein"' not in active
    # Switch arm for linein MUST NOT appear
    assert "source.is_ready(linein)" not in active
    assert "linein_http_warm" not in active


def test_full_render_linein_custom_max_buffer():
    """Custom max_buffer propagates to the rendered input.ffmpeg."""
    out = lc.render_rastatime_liq(
        [_stream()],
        linein_max_buffer_seconds=4.0,
    )
    assert "max_buffer=4.0" in out


def test_full_render_switch_includes_both_webstream_and_linein_by_default():
    """
    Default render (both webstream + linein enabled, no harbor) →
    switch wraps scheduled + webstream + linein.
    """
    out = lc.render_rastatime_liq([_stream()])
    active = "\n".join(_active_lines(out))
    bus_idx = active.index("bus = switch(")
    bus_block = active[bus_idx : bus_idx + 500]
    assert "source.is_ready(webstream)" in bus_block
    assert "source.is_ready(linein)" in bus_block
    # webstream before linein (priority order)
    assert bus_block.index("webstream)") < bus_block.index("linein)")


# ---- _normalize_loopback_host -------------------------------------------


def test_normalize_localhost_becomes_ipv4_loopback():
    assert lc._normalize_loopback_host("localhost") == "127.0.0.1"


def test_normalize_localhost_case_and_whitespace():
    assert lc._normalize_loopback_host(" LocalHost ") == "127.0.0.1"


def test_normalize_leaves_other_hosts_alone():
    assert lc._normalize_loopback_host("127.0.0.1") == "127.0.0.1"
    assert lc._normalize_loopback_host("icecast.example.org") == "icecast.example.org"
    assert lc._normalize_loopback_host("192.168.1.64") == "192.168.1.64"


def test_render_block_normalizes_localhost_host():
    out = lc._render_icecast_block(_stream(host="localhost"))
    assert 'host="127.0.0.1"' in out
    assert "localhost" not in out


def test_render_block_keeps_remote_host():
    out = lc._render_icecast_block(_stream(host="stream.example.org"))
    assert 'host="stream.example.org"' in out


def test_loudness_block_renders_the_limiter_only_for_r128():
    """2026-09-28 - EBU R128 stage 1: peak safety after the per-track gain."""
    off = lc.render_rastatime_liq([_stream()])
    assert "loudness limiter: off" in off
    assert 'limit(id="loudness_limit"' not in off
    on = lc.render_rastatime_liq([_stream()], loudness_limiter_ceiling=-1.0)
    assert 'loudness_ceiling = interactive.float("loudness_ceiling", -1.0)' in on
    assert (
        'bus = limit(id="loudness_limit", threshold=loudness_ceiling, attack=5., release=80., ratio=20., bus)'
        in on
    )
    # after the per-track gain (on the queue), before the ICY rewrite
    assert on.index('amplify(id="track_gain", override="replaygain_track_gain"') < on.index(
        'limit(id="loudness_limit"'
    )
    assert on.index('limit(id="loudness_limit"') < on.index('metadata.map(id="icy_rewrite"')
    # the ceiling is clamped to a sane range
    assert 'interactive.float("loudness_ceiling", 0.0)' in lc.render_rastatime_liq(
        [_stream()], loudness_limiter_ceiling=3.0
    )


def test_write_wrapper_forwards_the_loudness_ceiling(tmp_path):
    """2026-09-29: the wrapper lacked the kwarg - PLAYOUT failed to render at
    start ('unexpected keyword argument') and nssm paused the service."""
    target = tmp_path / "rastatime.liq"
    lc.write_rastatime_liq(target, [_stream()], loudness_limiter_ceiling=-1.0)
    assert 'limit(id="loudness_limit"' in target.read_text(encoding="utf-8")
    lc.write_rastatime_liq(target, [_stream()])
    assert "loudness limiter: off" in target.read_text(encoding="utf-8")


def test_track_gain_is_applied_on_the_queue_before_the_crossfade():
    """2026-09-29: amplify(override=...) reads the gain at a track start; on
    the bus the crossfade transitions deliver metadata without a track mark,
    so every track of a run played with the FIRST track's gain (bench: C
    annotated -4 dB played at A's -10 dB)."""
    block = lc._render_crossfade_block(3.0, 1.0)
    gain = (
        'scheduled_g = amplify(id="track_gain", override="replaygain_track_gain", 1., scheduled_q)'
    )
    assert gain in block
    assert block.index(gain) < block.index('scheduled_x = cross(id="scheduled_x"')
    assert "rt_transition, scheduled_g)" in block
    out = lc.render_rastatime_liq([_stream()])
    active = "\n".join(ln for ln in out.splitlines() if not ln.lstrip().startswith("#"))
    assert active.count("replaygain_track_gain") == 1  # one amplify, on the queue


def test_crossfade_block_overlap_zero_plays_the_tail_out():
    """2026-09-29 - crossfade per track type / Exclude from Crossover: with
    rt_dur = 0 the old track plays out and the new one follows at its end."""
    block = lc._render_crossfade_block(3.0, 1.0)
    natural = block[block.index('elsif mode == "show" then') :]
    assert "if d < 0.05 then\n      sequence([old_s, new.source])" in natural
    skip = block[
        block.index('elsif mode == "track_skip" then') : block.index('elsif mode == "show" then')
    ]
    assert "if d < 0.05 then\n      rt_instant(old_s, new.source)" in skip
    # never a zero-length fade, never more overlap than the buffer
    assert "fd = if d < 0.05 then 0.05 else d end" in block
    assert "d = if d1 > buf then buf else d1 end" in block


# ---------------------------------------------------------------------------
# RASTATIME 2026-10-02 - output processing with Stereo Tool (optional)
# ---------------------------------------------------------------------------


def _st(tmp_path, **kw):
    lib = tmp_path / "libStereoTool_64.dll"
    lib.write_bytes(b"not a real dll")
    base = dict(enabled=True, library_file=str(lib), preset_file="", license_key="")
    base.update(kw)
    return lc.StereoToolSettings(**base)


def test_stereotool_off_by_default_renders_a_comment_only():
    out = lc.render_rastatime_liq([_stream()])
    assert "output processing (Stereo Tool): off" in out
    assert "stereotool(" not in out
    assert lc.STEREOTOOL_STATE["enabled"] is False and lc.STEREOTOOL_STATE["active"] is False


def test_stereotool_block_sits_between_the_limiter_and_the_icy_rewrite(tmp_path):
    lc.STEREOTOOL_LOCKOUT.update(active=False, reason="")
    out = lc.render_rastatime_liq(
        [_stream()],
        loudness_limiter_ceiling=-1.0,
        stereotool=_st(tmp_path, license_key="K-1", preset_file=""),
    )
    line = [ln for ln in out.splitlines() if ln.startswith("bus = stereotool(")][0]
    assert 'library_file="' + str(tmp_path).replace("\\", "/") + '/libStereoTool_64.dll"' in line
    assert 'license_key="K-1"' in line and "preset=" not in line
    assert (
        out.index('limit(id="loudness_limit"')
        < out.index("bus = stereotool(")
        < out.index('metadata.map(id="icy_rewrite"')
    )
    assert lc.STEREOTOOL_STATE == {"enabled": True, "active": True, "problem": ""}


def test_stereotool_preset_only_when_the_file_exists(tmp_path):
    preset = tmp_path / "rastatime.sts"
    preset.write_text("x")
    out = lc.render_rastatime_liq([_stream()], stereotool=_st(tmp_path, preset_file=str(preset)))
    assert 'preset="' + str(preset).replace("\\", "/") + '"' in out
    out = lc.render_rastatime_liq(
        [_stream()], stereotool=_st(tmp_path, preset_file=str(tmp_path / "missing.sts"))
    )
    assert "preset=" not in out and "bus = stereotool(" in out


def test_stereotool_missing_library_renders_off_and_notes_the_problem(tmp_path):
    out = lc.render_rastatime_liq(
        [_stream()],
        stereotool=lc.StereoToolSettings(enabled=True, library_file=str(tmp_path / "nope.dll")),
    )
    assert "stereotool(" not in out
    assert "library file not found" in out
    assert lc.STEREOTOOL_STATE["enabled"] is True and lc.STEREOTOOL_STATE["active"] is False
    assert "library file not found" in lc.STEREOTOOL_STATE["problem"]


def test_stereotool_lockout_renders_off(tmp_path):
    lc.STEREOTOOL_LOCKOUT.update(active=True, reason="died at start 2026-10-02 12:00")
    try:
        out = lc.render_rastatime_liq([_stream()], stereotool=_st(tmp_path))
        assert "stereotool(" not in out and "LOCKED OUT" in out
        assert "locked out" in lc.STEREOTOOL_STATE["problem"]
        assert lc.stereotool_render_active(_st(tmp_path)) is False
    finally:
        lc.STEREOTOOL_LOCKOUT.update(active=False, reason="")
    assert lc.stereotool_render_active(_st(tmp_path)) is True


def test_stereotool_settings_from_prefs():
    s = lc.stereotool_settings_from_prefs(
        {
            "stereotool_enabled": "1",
            "stereotool_library": " C:\Tools\st\lib.dll ",
            "stereotool_preset": "",
            "stereotool_license_key": "ABC",
        }
    )
    assert s == lc.StereoToolSettings(True, "C:\Tools\st\lib.dll", "", "ABC")
    assert lc.stereotool_settings_from_prefs({}) == lc.StereoToolSettings()
    assert lc.stereotool_settings_from_prefs({"stereotool_enabled": "0"}).enabled is False


def test_write_wrapper_forwards_stereotool(tmp_path):
    target = tmp_path / "rastatime.liq"
    lc.write_rastatime_liq(target, [_stream()], stereotool=_st(tmp_path))
    assert "bus = stereotool(" in target.read_text(encoding="utf-8")


# ---- RASTATIME 2026-10-18 - show recording encoder from Settings -------


def test_show_recording_encoder_defaults_to_mp3_320():
    enc = lc._render_show_recording_encoder()
    assert 'codec="libmp3lame"' in enc
    assert 'b="320k"' in enc
    assert "samplerate=44100" in enc


def test_show_recording_encoder_opus_clamps_samplerate():
    enc = lc._render_show_recording_encoder(fmt="opus", bitrate=128)
    assert 'codec="libopus"' in enc
    assert 'b="128k"' in enc
    assert "samplerate=48000" in enc


def test_show_recording_encoder_unknown_format_falls_back_to_mp3():
    enc = lc._render_show_recording_encoder(fmt="wav", bitrate="abc")
    assert 'codec="libmp3lame"' in enc
    assert 'b="320k"' in enc


def test_show_recording_extension_per_format():
    assert lc.show_recording_extension("mp3") == "mp3"
    assert lc.show_recording_extension("aac") == "aac"
    assert lc.show_recording_extension("ogg") == "ogg"
    assert lc.show_recording_extension("opus") == "opus"
    assert lc.show_recording_extension("flac") == "mp3"


def test_full_render_show_recording_uses_chosen_encoder():
    out = lc.render_rastatime_liq(
        [_stream()],
        show_recording_format="aac",
        show_recording_bitrate=192,
    )
    active = "\n".join(ln for ln in out.splitlines() if not ln.lstrip().startswith("#"))
    rec_idx = active.index('id="recording"')
    rec_block = active[rec_idx : rec_idx + 400]
    assert 'codec="aac"' in rec_block
    assert 'b="192k"' in rec_block
    assert "${SHOW_RECORDING_ENCODER}" not in out


# ---- RASTATIME 2026-11-09 - metadata: bus order + guard ----------------------


def _bus(**kw):
    return lc._render_bus_source_block(
        main_enabled=True, show_enabled=True, webstream_enabled=True, linein_enabled=True, **kw
    )


def test_bus_shapes_put_the_new_arm_first():
    """add() forwards the first source's metadata only: with the old arm first
    the first track after a webstream / line-in lost its title and the
    outgoing file arm's off-air mark overwrote a starting webstream's show."""
    block = _bus(transition_seconds=1.0, dj_fade_seconds=1.5)
    for name in ("bus_instant", "bus_transition", "bus_dj"):
        body = block.split(f"def {name}(old, new) =\n", 1)[1].split("end\n", 1)[0]
        assert body.index("new)") < body.index("old)"), (name, body)
        assert "fade.in(duration=0.05, new)" in body
    assert "fade.out(duration=1.0, old)" in block.split("def bus_transition", 1)[1]
    assert "fade.out(duration=1.5, old)" in block.split("def bus_dj", 1)[1]


def test_crossfade_block_metadata_guard():
    block = lc._render_crossfade_block(3.0, 1.0)
    # the guard: rid bookkeeping, delayed check, re-insert on the transition source
    assert "rt_seen_max = ref(-1)" in block and "rt_x_max = ref(-1)" in block
    assert 'def rt_rid(m) = int_of_string(default=-1, m["rid"]) end' in block
    assert "if rt_seen_max() < r then" in block  # a newer track on the bus is never overwritten
    assert "s.insert_metadata(m)" in block
    assert 'label="rt_meta"' in block
    # every shape goes through it, with the moment the new track becomes audible
    assert block.count("  rt_meta_guard(s, at, new.metadata)\n") == 1
    assert '  s =\n  if mode == "instant" or rem < 0.15 then' in block
    assert "if cut > 0.05 then (if rem - cut - 0.3 < 0.05 then 0. else rem - cut end)" in block
    assert "elsif hold > 0.05 then rem + hold" in block
    assert "if d < 0.05 then rem elsif wait >= 0.01 then wait else 0. end" in block
    # the crossfade output records what left cross
    assert block.rstrip().endswith("if rt_rid(m) > rt_x_max() then rt_x_max := rt_rid(m) end)")


def test_template_taps_the_bus_for_the_guard():
    out = lc.render_rastatime_liq(
        [{"type": "mp3", "host": "h", "port": 8000, "mount": "m", "pass": "x", "bitrate": 128}],
        harbor_main_password="a",
        harbor_show_password="b",
    )
    tap = "bus.on_metadata(synchronous=true, rt_meta_seen)"
    assert tap in out
    # where the Live Text sees the packets, before the ICY rewrite, after the guard's definition
    assert out.index("def rt_meta_seen(m) =") < out.index(tap)
    assert out.index("bus.on_metadata(synchronous=true, livetext_report)") < out.index(tap)
    assert out.index(tap) < out.index('bus = metadata.map(id="icy_rewrite"')
