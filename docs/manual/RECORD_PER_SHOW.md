# Record-per-Show

> **Where you are in the manual.** This is a per-show toggle
> on the show-edit form (see [Calendar](./CALENDAR.md) §2.3).
> The feature replaces the upstream "Record from Line In?"
> checkbox with a broader "record everything that goes on air
> during the show" capture. Section 23.13 in ARCHITECTURE
> covers the technical decisions.

**Record-per-Show** writes a file of everything that went on
air during a show — the music, the live mic, the webstream
relay, all of it — for archive, replay, podcast, or
compliance use.

The recording is a parallel **output-tap**: it does not change
anything about how the show is scheduled or played. The
recorder simply listens to the public Icecast output and
writes it to a file for the duration of the show.

---

## 1. Why it works this way

### What the upstream did

The upstream LibreTime "Record from Line In?" feature
recorded *only* the line-in source (one specific physical
input), using Liquidsoap. The recording started when the
show began and stopped when it ended; the recorded content
was always exactly the line-in audio.

This was useful for "a host with a mic in the studio" but
broken for everything else:

- A show that switched between tracks and a mic only
  captured the mic portion.
- A show that played pre-recorded segments did not record
  them.
- A show with no line-in source could not be recorded at all.

### What RASTATIME does

The new model records the **full on-air output** — whatever
the listeners hear during the show, regardless of source.

> **Architecture update — Phase-C5 (2026-05-28).**  The
> recording pipeline migrated from a separate FFmpeg-Icecast-
> tap subprocess to a Liquidsoap `output.file` block tapping
> the internal audio bus directly.  Both architectures
> deliver the same operator-visible behaviour (per-show
> recording into a folder); the bus-tap is just simpler,
> more reliable, and uses higher-quality fixed 320 kbps MP3.
> See ARCHITECTURE §23.13.bis for the technical detail.

The implementation is a Liquidsoap `output.file(id="recording")`
block in the long-running Liquidsoap subprocess.  It taps
the same internal audio bus that feeds the public Icecast
outputs and encodes it in the format and bitrate chosen under
Settings → Local Machine → **Show Recording** (MP3 320 kbps by
default; since 2026-10-18 also AAC, OGG Vorbis and Opus at 96–320
kbps).  With the default the rendered block reads:

```liquidsoap
output.file(
  id="recording",
  %ffmpeg(format="mp3", %audio(codec="libmp3lame", b="320k", samplerate=44100)),
  {recording_path()},
  fallible=true,
  bus,
)
```

Pypo's per-show start/stop hooks drive the lifecycle over
the Liquidsoap telnet interface:

```
recording.stop
var.set recording_path = C:/.../<YYYY-MM-DD HH-MM-SS> - <show>.mp3
recording.start
```

This gives:

| Property | Value |
|---|---|
| **CPU cost** | ~3 % of one core on Intel i3-1315U (one libmp3lame encoder) |
| **Quality** | MP3 320 kbps by default (Settings → Local Machine → Show Recording: MP3 / AAC / OGG Vorbis / Opus, 96–320 kbps) — same source as the main Icecast stream |
| **Source switches** | Picked up automatically (recording taps the same internal bus as the live stream) |
| **Failure isolation** | `fallible=true` on `output.file` lets a single output failure (disk full, AV-scan-lock) not propagate up the source graph |

> **Format and bitrate** are set under Settings → Local Machine →
> Show Recording (since 2026-10-18; default MP3 320 kbps, the fixed
> value of 2026-05-27).  The playout applies a change in its next
> quiet moment (or at the next track boundary); files already written
> keep their format, and the file extension follows the format
> (`.mp3` / `.aac` / `.ogg` / `.opus`).  The old
> `PlayoutConfig.record_bitrate` is ignored.

> **Recording is written by Liquidsoap** (`output.file` on the
> internal bus).  Phase-C5 Teil 2d deleted the legacy
> FfmpegRecorder code path; since 2026-09-10 Liquidsoap is the
> only playout engine, so every show with recording enabled is
> recorded.

---

## 2. Enabling Record-per-Show

Per show, on the show-edit form. Two ways to reach it:

### 2.1 On a new show

Calendar → New Show → expand **Record** section → tick
**Record this show:** → Save.

### 2.2 On an existing show

Calendar → click the show → **Edit Show** → expand **Record**
section → tick **Record this show:** → Save.

The toggle takes effect from the *next* episode to start.
A show that has already started does not retroactively
record (the FFmpeg subprocess only starts when the show
begins).

> **Operator tip.** Many stations record every show by
> default. The fastest way to set this up across the whole
> station: tick **Record this show:** on a template, save
> as a Show Template named "Recorded Show" or similar, then
> apply that template to every show. See
> [Show Templates](./SHOW_TEMPLATES.md).

> **How it works under the hood.** The toggle sets
> `cc_show.record = TRUE`. At show start, the playout
> engine's schedule builder emits a `SHOW_RECORD_START`
> event with the show's id + name + start time. The
> handler in `backend/playout/rastatime_playout/playout_scheduler.py`
> sends a `recording.start` command to the Liquidsoap
> telnet, which opens the per-show .mp3 file. At show end,
> the engine emits `SHOW_RECORD_END` and the handler sends
> `recording.stop` to close the file cleanly. See
> ARCHITECTURE §23.13 (original FFmpeg design) and
> §23.13.bis (Phase-C5 Liquidsoap migration).

---

## 3. Where the recording lives

By default a recording is written to the day folder of its start
inside the recording folder (Settings -> Local Machine -> Show
Recording -> **Folder path**):

```
   C:\rastatime\recordings\2026-12-17\2026-12-17 19-30-00 - Show name.mp3
```

### 3.1 The file name *(since 2026-12-17)*

**Settings -> Local Machine -> Show Recording -> File name** sets how
the file is named.  The field holds a template: text in curly braces is
a **block** that is replaced when the recording starts, any other text
(spaces, dashes, words) stays as typed.  The buttons under the field
insert a block at the cursor:

| Block | Example | Meaning |
|---|---|---|
| `{show}` `{genre}` `{category}` `{type}` | Show name, Jazz, ... | name, genre, category and show type of the show |
| `{YYYY}` `{YY}` | 2027, 27 | year |
| `{MM}` `{M}` | 03, 3 | month with or without leading zero |
| `{MMMM}` `{MMM}` | March, Mar | month name, long and short |
| `{DD}` `{D}` | 07, 7 | day |
| `{dddd}` `{ddd}` | Sunday, Sun | weekday, long and short |
| `{hh}` `{h}` | 19, 19 | hour 0-23 |
| `{hh12}` `{h12}` `{AM}` `{am}` | 07, 7, PM, pm | 12-hour clock |
| `{mm}` `{ss}` | 05, 00 | minute, second |

(Examples for a show that starts on Sunday, 7 March 2027 at 19:05.)
Date and time are always the start of the show.  The rows **Date,
complete** and **Time, complete** insert common forms in one click,
e.g. `DD. MMMM YYYY`, `MM-DD-YYYY` or `hh12-mm AM`; afterwards each
part can be changed on its own.  **Default name** restores the
default `{YYYY}-{MM}-{DD} {hh}-{mm}-{ss} - {show}` - the name every
recording had before.

**Month and weekday names** chooses the language of `{MMMM}`,
`{MMM}`, `{dddd}` and `{ddd}` (English, Deutsch, Français, Español);
until one is chosen, the station's default language is used.

Below the buttons a **preview** shows the name for an example show
and for the next recorded episode (or the last one when none is
coming).

Rules:

- A show block whose value is empty - a show without genre, for
  example - drops out together with the text in front of it:
  `{YYYY}-{MM}-{DD} - {genre} - {show}` gives
  `2027-03-07 - Show name` for such a show.
- Characters Windows does not allow in file names (`< > : " / \ | ? *`)
  become `_`; the name is cut after 150 characters.
- A name that already exists in the day folder gets ` (2)`, ` (3)`,
  ... - no recording is ever overwritten.  Keep the time in the name if
  a show can air twice a day.
- A template that cannot be used, or any error while building the
  name, falls back to the default name: the recording itself never
  fails because of its name.
- A change applies from the next recording on; files already written
  keep their name.  The day folder and the
  [24/7 recordings](./RECORD_PER_HOUR.md) are not affected.

---

## 3.5 Antivirus exclusion is REQUIRED

> ⚠️ **Important — applies to every studio computer running
> RASTATIME.**

Real-time antivirus software (Bitdefender, Windows Defender,
Kaspersky, McAfee, ESET, …) scans every file write — including
the growing .mp3 file being recorded.  For long shows (>30 min),
the scan-lock-per-write cost accumulates to the point where
Liquidsoap's audio pipeline drops frames trying to keep up.

Reality-test 2026-05-28: a 60-min show without antivirus
exclusion recorded only 52 min 53 s of audio (~88 % of the
scheduled duration); the same recording-pipeline with the
folder excluded from the antivirus reproducibly hit 100 %.

**Mitigation: add the recording folder to your antivirus's
exception list.**

- **Bitdefender** (most common on RASTATIME deployments):
  Bitdefender GUI → **Protection** → **Antivirus** →
  **Settings** → **Manage Exceptions** → add the recording
  folder path (e.g. `C:\Users\studio\Music\Show Recordings\` or
  whatever you configured in Settings → Local Machine →
  Show Recording Folder).
- **Windows Defender**: Settings → **Update & Security** →
  **Windows Security** → **Virus & threat protection** →
  **Manage settings** → **Add or remove exclusions** → add
  the recording folder.
- **Other AVs**: consult their documentation; the option is
  usually called "Exclusion", "Exception", or "Whitelist".

After adding the exception, no restart is needed; the next
show recording will run at full quality.

> **Operator tip.** Add the exception during initial RASTATIME
> setup BEFORE the first show records.  Otherwise you may
> have a few hours of short recordings before you notice the
> issue.

---

## 3.6 Copying recordings into the library *(since 2026-10-19)*

Settings → Local Machine → **Show Recording** has a checkbox
**Copy Show Recordings into Library**.  When it is ticked, every
recorded show is imported into the media library as soon as its
recording file is closed:

- A **copy** is imported; the file in the recording folder stays
  exactly where it is (your archive is untouched) - unless
  **Delete the original after the copy** is on, see
  [section 4](#deleting-the-original-after-the-copy-since-2026-12-06).
- The copy gets the track type **Recordings** (created on first
  use), the title `<show name> <YYYY-MM-DD HH:MM>`, the show name
  as artist and the album `Show Recordings`, so it is easy to find
  in the library.
- The library track is **linked to the episode** (the
  calendar's "recorded file"), so a later repeat of a live show can
  pick it up.
- Deleting the library copy removes only the track: the episode
  stays in the calendar and in the history, without its recording.
  The recording folder keeps its file.  *(Since 2026-12-20; before,
  deleting the copy also deleted the episode with its scheduled
  content.)*
- A recording that was already imported is recognised by its
  checksum and not imported twice.
- The track type **Recordings** carries the show hand-over crossfade
  (1 s by default) instead of the 3 s track crossfade, so a repeat built
  from recording slices keeps the length of the original.  Adjustable
  under Settings → Track Types.

How it works: the playout reports the closed file to the web
application, which checks that the path lies inside the configured
Show Recording folder, tags the copy with ffmpeg and hands it to the
analyzer like any upload.  The checkbox takes effect for shows that
end after the RASTATIME-PLAYOUT service has been restarted once
after the update; afterwards it can be switched on and off at any
time without a restart.

## 4. Finding and downloading a recording

### From the library

With **Copy Show Recordings into Library** on (section 3.6), every
recording is a track of the type **Recordings** a few seconds after the
show: **Tracks**, search for the show name or filter the track type,
context menu → **Download**.  Any signed-in account can do that.
(Until 2026-11-14 this chapter described a calendar dialog "View
Recorded File"; it does not exist any more.)

### From the copy folder *(since 2026-11-14)*

Settings → Local Machine → Show Recording → **Copy finished recordings
to** names a second folder - typically one on a network drive where the
show makers already pick up their material.  About two minutes after a
show, its recording appears there:

- all recordings in that one folder, with their file name
  (`<date time> - <show>.<ext>`), no day folders;
- each recording **once**: a file somebody moved away is not put back;
- only recordings finished after the folder was set (or changed);
- nothing is ever deleted or overwritten at the target - a different
  file of the same name stays, the copy gets ` (2)`;
- a recording that is still being written is left alone, and the copy
  arrives under a temporary name (`.part`) first, so nobody picks up
  half a file; since 2026-12-06 it is read back and compared with the
  original by checksum (SHA-256) before it gets its real name.

Enter the folder as a **network path** (`\\server\share\folder`).  A
mapped drive letter (`S:`) belongs to a logged-on user and is not
visible to the copy task; the page refuses it.

The copying is done by the Windows task **RASTATIME-RecordingCopy**,
every two minutes.  It must run under an account that may write to the
folder - the RASTATIME services run as SYSTEM, which cannot reach a
network share.  Register it once, in an elevated PowerShell:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File C:\RASTATIME\infra\scripts\register-recording-copy.ps1 -User <account>
```

Windows asks for that account's password and keeps it itself; RASTATIME
never sees it.  After a password change run the command again.

The line under the field shows the task's last report: the last run,
the last copied file, or the error (target not reachable).  It turns
red when the task has not run for ten minutes.  Copied files and errors
are also listed in `logs\recording-copy.log`.

The same task also copies the finished hours of the
[24/7 Recording](./RECORD_PER_HOUR.md) when **Copy finished hours to**
is set there (since 2026-12-06); its log lines start with `24/7:`.

### Deleting the original after the copy *(since 2026-12-06)*

**Delete the original after the copy** (under the copy folder, off by
default) removes a recording from the recording folder once

- its copy was read back and compared with the original by checksum
  (SHA-256) when it was made,
- the recording has not changed since (same size and time),
- the show ended at least ten minutes ago, and
- with **Copy Show Recordings into Library** on: its library copy
  exists: a library file with the same content (recognised by the
  checksum of the original, since 2026-12-17 - the file name is free)
  or, for older recordings, the episode that starts at the time in
  the file name is linked to an imported library file.

A recording whose library copy is missing - for example one cut short
by a playout restart - stays; the line under the copy folder counts such
originals as "kept for now".  A recording copied before 2026-12-06
carries no checksum and is never deleted.  The task deletes nothing at
the target, and nothing at all while the copy folder is empty.

> **Recordings are not part of the [backup](./BACKUP.md).**  With this
> switched on, the copy in the copy folder (and the library copy) are
> all that is left - point the copy folder at a drive that is itself
> backed up or redundant.

### From the file system

Browse the recording folder (Settings → Local Machine → Show Recording
→ Folder path) directly; one sub-folder per day.

---

## 5. Archive size planning

Recordings accumulate. Plan disk capacity accordingly.

Approximate size for a 1-hour recording at typical bitrates:

| Stream bitrate | 1-hour size |
|---|---|
| 96 kbps MP3 | ~43 MB |
| 128 kbps MP3 | ~58 MB |
| 192 kbps MP3 | ~86 MB |
| 256 kbps MP3 | ~115 MB |
| 320 kbps MP3 | ~145 MB |

A station running 24/7 at 192 kbps with all shows recorded
fills about **2 GB per day** or **730 GB per year**.

Recordings are not auto-deleted. To rotate them, set up a
scheduled task on the operator machine:

```powershell
# Delete recordings older than 90 days (PowerShell)
Get-ChildItem "C:\rastatime\recordings\" -File |
   Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-90) } |
   Remove-Item
```

See [`docs/operator/BACKUP.md`](../operator/BACKUP.md) for
the recording-retention policy template.

---

## 6. What recordings include

The recorder captures **whatever the Icecast mountpoint is
broadcasting** during the show:

| Source | Included? |
|---|---|
| Scheduled tracks | Yes |
| Webstreams | Yes |
| Line-ins | Yes |
| Show DJ (live remote source) | Yes |
| Master DJ (station-wide live source) | Yes |
| Auto-DJ fallback | Yes (if it kicked in) |
| Silence (the fallback when nothing is scheduled) | Yes (as actual silence in the file) |

The recording also includes any operator-side mistakes —
"silent gap because I forgot to schedule track 3" appears as
silent gap in the recording. The recorder makes no
judgement; it records what was on air.

### What recordings do NOT include

- **Pre-fader audio** from the studio. Only the post-Icecast
  audio is captured.
- **Multiple stream variants.** If you have a 192 kbps main
  stream and a 96 kbps mobile stream, only the **first
  configured** stream is recorded (typically the main).
- **Output stream metadata** (ICY title updates). The MP3
  file has its own ID3 tags written by FFmpeg, not the live
  ICY metadata.

---

## 7. Using recordings as podcasts / catchup

A common follow-on workflow:

1. Recordings written to `C:\rastatime\recordings\`.
2. A scheduled task copies them to a web-accessible directory
   (e.g. nginx public root).
3. An RSS feed generator (separate tool) produces a podcast
   feed pointing at the copied files.
4. Listeners subscribe to the feed.

RASTATIME does not ship a built-in RSS generator for
recordings (podcasts in the library are **inbound**
subscriptions, not outbound). The
[`docs/operator/UPGRADE.md`](../operator/UPGRADE.md) backlog
mentions a planned `outbound-podcast` feature; not yet
implemented.

---

## 8. Compliance recording

Some jurisdictions require broadcast stations to keep a
broadcast log for N days. Record-per-Show with every show
recorded + a per-day archive copy is sufficient for most
regulations, but:

- Verify the **bitrate** is acceptable to your regulator
  (some require lossless or near-lossless).
- Set up **off-machine storage** for resilience to disk
  failure.
- Document the **chain of custody** — who has access to the
  archive, who can delete files, etc.

> **Operator tip.** If your regulator requires lossless
> archival, the Record-per-Show output (which is `-c copy`
> of the lossy Icecast stream) is not enough. The
> alternative is the internal-bus encoder route, which is
> not in RASTATIME currently. Talk to your regulator about
> accepting the lossy archive as a working compromise; many
> do, given the de-facto industry practice.

---

## 9. Disabling Record-per-Show

Edit the show → expand **Record** section → untick **Record
this show:** → Save.

Effects:

- Already-recorded episodes are unaffected (the files
  remain on disk).
- Future episodes do not start the FFmpeg subprocess.
- The **View Recorded File** menu item disappears for
  future shows.

---

## 10. Frequently-asked

### "Why does the recording start a few seconds before the show?"

The FFmpeg subprocess takes ~1-2 seconds to spin up and
attach to the Icecast stream. To avoid clipping the very
first second of the show, the recorder launches ~3 seconds
*before* `starts_at`. The recorded file includes those
pre-show seconds (typically the tail of the previous show
or fallback).

To remove the pre-show pad post-hoc, trim the file with
ffmpeg:

```
ffmpeg -ss 00:00:03 -i input.mp3 -c copy output.mp3
```

### "Why is the recording silent?"

If the whole recording is silent, the recorder attached to
the stream but the stream itself was silent during the
show. Verify the stream's audio by listening at
`http://<host>:8000/rastatime` during a live show.

If only parts are silent, those are gaps in the schedule
(no item playing) that were recorded as-is.

### "Can I record only part of a show?"

No. The toggle is per-show; the recorder runs for the full
show duration or not at all. To get partial recording, edit
the show definition to split it into two shorter shows and
toggle recording on only one.

### "Can two simultaneously-airing shows on different outputs both record?"

RASTATIME's schedule model is single-show: at most one show
is on air at any moment, on all of the configured output
streams in parallel.  The recording taps the internal
Liquidsoap bus (which is the same audio source that feeds
all the Icecast outputs), so "different shows on different
outputs" isn't an architecturally-supported case.

### "Does Record-per-Show capture the Live DJ source?"

Yes. As long as the Live DJ source is on air (audible on
the public stream), it is captured. The recording does not
distinguish source — it is whatever the Icecast mountpoint
broadcasts.

### "Why is the recording's file size larger than the show duration × bitrate?"

The MP3 frame structure has a few bytes of overhead per
frame. For a 320 kbps 1-hour file the actual size is
typically 144-145 MB rather than the math-only 144 MB.

### "Why is a long recording shorter than the scheduled show duration?"

Almost certainly your antivirus is scanning the growing .mp3
file and blocking the Liquidsoap encoder long enough to drop
frames.  See [Section 3.5](#35-antivirus-exclusion-is-required)
— adding the recording folder to your antivirus's exception
list fixes this.

A small residual mismatch (1–3 seconds in a 1-hour show) is
normal and comes from MP3 frame boundary alignment.

### "Can I record at a different bitrate than the stream?"

Yes — since 2026-10-18 under Settings → Local Machine → **Show
Recording**: format MP3 / AAC / OGG Vorbis / Opus and bitrate
96–320 kbps (default MP3 320 kbps).  The recording is a separate
Liquidsoap `output.file` block with its own encoder, so it is
independent of the public-stream settings.  The playout applies a
change in its next quiet moment; no manual restart.

---

## Where to go next

* [Streams](./STREAMS.md) — the output stream that
  Record-per-Show taps.
* [Calendar](./CALENDAR.md) — where you enable / disable
  per show.
* [Show Templates](./SHOW_TEMPLATES.md) — stamp recording on
  every new show via a template.
* [`docs/operator/BACKUP.md`](../operator/BACKUP.md) —
  recording-retention policy template.
