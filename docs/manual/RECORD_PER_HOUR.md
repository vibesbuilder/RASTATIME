# 24/7 Recording (Record-per-Hour)

> **Where you are in the manual.** This is the station-wide
> **24/7 Recording** feature, configured in
> [Settings → Local Machine](./LOCAL_MACHINE.md). It is the
> always-on companion to the per-show
> [Record-per-Show](./RECORD_PER_SHOW.md) feature.

**24/7 Recording** continuously records everything that goes
on air — around the clock, independent of shows — and splits
it into one file per clock hour - or, since 2026-12-17, into
pieces of 30, 15 or 10 minutes (**Split every**, §3.1). It
captures the gaps that
per-show recording misses (AutoDJ filler, silence between
shows, unscheduled content, emergencies), which makes it the
right tool for **compliance archives, listen-again / catch-up,
and emergency backup**.

Like the per-show recorder, it is a parallel **output-tap** on
the internal Liquidsoap bus: it changes nothing about how the
station is scheduled or played — it just listens to the on-air
audio and writes it to disk.

---

## 1. 24/7 Recording vs. Record-per-Show

The two recorders are independent and can run at the same
time, into **separate folders**.

| | Record-per-Show | 24/7 Recording |
|---|---|---|
| **Scope** | One file per show flagged "Record this show" | One file per clock hour (or per 30 / 15 / 10 minutes), always on |
| **Covers** | Only while a recorded show is on air | Everything aired, 24/7 (incl. gaps, filler, emergencies) |
| **Configured** | Per show (Calendar) | Once (Settings → Local Machine) |
| **Filename** | `<YYYY-MM-DD HH-MM-SS> - <show>.<ext>` by default, adjustable (since 2026-12-17) | `<YYYY-MM-DD HH-MM>.<ext>` (start of the piece; `HH-00` with full hours) |
| **Quality** | Fixed 320 kbps MP3 | Operator-chosen format + bitrate (default 192 kbps MP3) |
| **Cue sidecars** | No | Yes (`.cues.json` per file) |

> **Why two recorders?** Per-show gives you a clean,
> show-titled file for the shows you care about. 24/7 gives
> you an unbroken archive of the whole broadcast for
> compliance and catch-up. Many stations run both.

---

## 2. How it works

A second Liquidsoap `output.file` block taps the same internal
audio bus that feeds the public Icecast outputs, and rotates to
a new file at each boundary of the chosen length (every full hour,
or every 30 / 15 / 10 minutes on the clock):

```liquidsoap
output.file(
  id="recording_hourly",
  reopen_when=rec247_reopen,   # true when a new piece begins
  fallible=true,
  %ffmpeg(format="mp3", %audio(codec="libmp3lame", b="192k")),
  {rec247_path()},             # <folder>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM>.mp3
  bus,
)
```

The block is rendered into the running Liquidsoap script
**only when you enable the feature** in Settings; otherwise it
is a no-op comment and the live stream is untouched.

> **Written by Liquidsoap.** Like per-show recording, 24/7
> recording is provided by Liquidsoap's `output.file` on the
> internal bus (Liquidsoap is the only playout engine since
> 2026-09-10).

---

## 3. Enabling 24/7 Recording

**Settings → Local Machine → "24/7 Recording Folder"** (the
section directly above "Show Recording Folder"):

| Field | Meaning |
|---|---|
| **Enable** | Master on/off. A folder is required when enabled. |
| **Folder path** | Absolute path on this machine — created automatically on save if it does not exist. Inside or outside the project tree (e.g. `C:\rastatime\recordings-247` or `D:\rec247`). Keep it **separate** from the Show Recording Folder. |
| **Format** | MP3 / AAC / OGG (Vorbis) / Opus. Default **MP3**. |
| **Bitrate** | 96–320 kbps. Default **192** (archive-grade-enough, ~half the disk of 320). |
| **Split every** | *(since 2026-12-17)* 60 / 30 / 15 / 10 minutes - how often a new file begins. Default **60**. Takes effect without a restart, see [§3.1](#31-split-every-since-2026-12-17). |
| **Delete after (days)** | Automatic cleanup window. `0` = keep forever. |
| **Copy finished hours to** | *(since 2026-12-06)* Second folder that receives a copy of every finished hour, see [§6.5](#65-copying-finished-hours-to-a-second-folder-since-2026-12-06). Empty = off. No playout restart needed. |
| **Delete the original after the copy** | *(since 2026-12-06)* Off by default; removes an hour from the 24/7 folder once its copy is verified, see [§6.5](#65-copying-finished-hours-to-a-second-folder-since-2026-12-06). |

Click **Save**, then **restart the playout service** to apply
(see [§5](#5-applying-changes)). The status line reminds you.

> **How it works under the hood.** Save stores the cc_pref keys
> `local_247_recording_{enabled,folder,format,bitrate,retention_days}`.
> At playout startup these are read and rendered into
> `rastatime.liq`; the cleanup daemon and the cue writer read
> them too.

### 3.1 Split every *(since 2026-12-17)*

**Split every** sets how long one file of the 24/7 recording is:
**60 minutes** (the default, one file per clock hour as before),
**30**, **15** or **10 minutes**.  The files always begin on the
clock - with 15 minutes at 14:00, 14:15, 14:30 and 14:45 - and are
named after their start: `2026-12-17 14-15.mp3`.  With 60 minutes
the names stay `HH-00` as before.

Why shorter pieces: the [copy folder](#65-copying-finished-hours-to-a-second-folder-since-2026-12-06)
and the [catch-up export](#66-catch-up-export-to-rastarewind-since-2026-12-06)
take a file only once it is finished.  With 60 minutes a show that
ends at 14:07 waits for the end of the 14:00 file at 15:00; with 15
minutes it waits until 14:15.  Measured over the shows of a month,
the wait from the end of a show to the end of its file is on
average 26 minutes with 60, 10 with 30, under 3 with 15 and 2 with
10 minutes (at most 59 / 29 / 14 / 9), plus the few minutes the copy
or the export itself needs.

A change **never cuts a file short**: it takes effect at the first
full hour that is at least ten minutes after you click **Save**
(saved at 14:52: from 16:00; saved at 14:49: from 15:00).  Until
then the line under the field says, in orange, which length applies
until when.  **No restart is needed** - the playout hands the new
length to the recorder at its next refresh, and the recorder
switches at that full hour by itself.  Saving the length that is in
force again cancels a change that has not begun yet.

Good to know:

- Shorter pieces mean more files: 24 a day with 60 minutes, 48 with
  30, 96 with 15 and 144 with 10 (each with its cue sidecar when
  something started or ended in it).  The disk space stays the same.
- The cleanup (§6) removes whole day folders and is not affected.
- With the catch-up export switched on, RASTAREWIND receives pieces
  named `HH-MM` and must join them seamlessly; the page shows a hint.
  **Agree a length below 60 minutes with the RASTAREWIND side before
  you switch** (interface revision g, see §6.6).

---

## 4. Where the recordings live

```
   <folder>\<YYYY-MM-DD>\<YYYY-MM-DD HH-MM>.<ext>
   <folder>\<YYYY-MM-DD>\<YYYY-MM-DD HH-MM>.cues.json
```

Example (folder `C:\rastatime\recordings-247`, MP3, **Split every**
60 minutes):

```
   C:\rastatime\recordings-247\2026-06-05\2026-06-05 14-00.mp3
   C:\rastatime\recordings-247\2026-06-05\2026-06-05 14-00.cues.json
```

With 15 minutes the hour from 14:00 is four files, `2026-06-05 14-00`,
`14-15`, `14-30` and `14-45`.

Times are the **studio computer's local wall-clock**, so the
filename matches what was on air; a name is the start of its file.
Files rotate at every boundary; the transition is seamless (no
audible gap between files).

### 4.1 Cue sidecars

Next to each hour's audio file sits a JSON **cue sidecar** that
marks what happened during that hour, so a future catch-up
player can seek straight to a show or track:

```json
{
  "version": 1,
  "recording": "2026-06-05 14-00.mp3",
  "hour_start": "2026-06-05T14:00:00",
  "audio_start": "2026-06-05T14:00:00",
  "audio_start_offset": 0.0,
  "marks": [
    {"t": 0.0,   "kind": "show",  "event": "start", "name": "Afternoon Drive"},
    {"t": 0.0,   "kind": "track", "event": "start", "show": "Afternoon Drive",
                 "title": "Song A", "artist": "Artist A"},
    {"t": 183.4, "kind": "track", "event": "end"},
    {"t": 600.0, "kind": "webstream", "event": "start", "show": "News"}
  ]
}
```

`t` is the offset **in seconds from the top of the hour** -
more exactly from the start of the file: with **Split every** below
60 minutes `hour_start` is the start of the piece (14:15:00, the key
keeps its name) and the sidecar also carries `segment_minutes`
(15).  `kind` is `track` / `show` / `webstream` / `linein`; `event`
is `start` / `end`. Show boundaries are derived from a change of
show, so they cover every show with content. A track that
spans a boundary has its `start` in the previous file's sidecar
and its `end` in the new one.

Since 2026-09-16 the sidecar also records when the hour's audio
file was created: `audio_start` (local time) and
`audio_start_offset` (seconds after `hour_start`). A full hour
has offset 0; the partial first hour after a restart - every day
after the 04:00 restart - starts later, and a player then seeks to
`t - audio_start_offset` inside that file.

> **The repeated hour of the autumn clock change (since 2026-10-28).**
> When the clocks go back, the wall clock shows 02:xx twice.  The recorder
> writes the second pass into `<hour>-00.2.<ext>`, and the cue sidecar
> does the same: the second real hour gets `<hour>-00.2.cues.json`.
> Every sidecar carries `hour_start_utc` and `utc_offset`, its `parts`
> list only the audio files of its own hour, and `t` counts from the start
> of that hour.  A restart inside a normal hour still adds a second audio
> part to the same sidecar.

---

## 5. Applying changes

> **Since 2026-09-16 no manual restart is needed.** The playout
> notices a saved change at its next schedule refresh (within two
> minutes), re-renders the script and restarts Liquidsoap in the next
> quiet moment - or, with a 24/7 programme, between two file tracks.
> Listeners stay connected via the standby mounts; the first hour
> after the restart is a partial file (see `audio_start` in §4.1); a
> restart inside an hour continues in a second file of that hour
> (`… HH-00.2.mp3`, the sidecar lists the parts), so only the few
> seconds of the restart are missing.
> The steps below remain the manual way.

The 24/7 settings are read when the playout starts and baked
into the Liquidsoap script. After you Save a change (enable,
folder, format, bitrate), **restart the playout service** so
it re-renders the script:

- Restart the **RASTATIME-PLAYOUT** Windows service (it
  re-renders `rastatime.liq` and restarts
  **RASTATIME-LIQUIDSOAP**).
- Pick a low-listener moment — the restart causes a brief
  (~5 s) stream reconnect.

The **Delete after (days)** value is the exception: the cleanup
daemon re-reads it every cycle, so changing only the retention
window takes effect within the hour without a restart.  **Split
every** needs no restart either (§3.1).

> **Rollback.** Untick **Enable**, Save, and restart — the
> recorder block is no longer rendered and the stream behaves
> exactly as before. Already-recorded files stay on disk.

---

## 6. Automatic cleanup (retention)

When **Delete after (days)** is greater than 0, a daemon inside
the playout service prunes whole per-day folders once they are
that many days old. It runs about once an hour.

It only ever touches `YYYY-MM-DD`-named day folders **inside the
24/7 folder** — your Show Recording Folder and any other files
are never affected. `0` disables cleanup (keep forever).

---

## 6.5 Copying finished hours to a second folder *(since 2026-12-06)*

**Copy finished hours to** names a second folder - typically one
on a network drive.  About two minutes after an hour - or a
shorter piece, see **Split every** (§3.1) - has ended, its audio
file (plus a second part `… .2.<ext>` if the recorder started one)
and its cue sidecar appear there:

- in the same day folder as in the 24/7 folder
  (`<folder>\<YYYY-MM-DD>\…`), file names unchanged; the cue
  sidecar arrives after its audio;
- each file **once**: a file somebody moved away is not put back;
- only hours finished after the folder was set (or changed), and
  none older than 14 days;
- nothing is ever deleted or overwritten at the target -
  **Delete after (days)** applies to the 24/7 folder only; a
  different file of the same name stays, the copy gets ` (2)`;
- the copy arrives under a temporary name (`.part`) first, is read
  back and compared with the original by checksum (SHA-256), and
  only then gets its real name.

Enter the folder as a **network path** (`\\server\share\folder`);
the page refuses a mapped drive letter and a folder inside the
24/7 folder.  The copying is done by the same Windows task
**RASTATIME-RecordingCopy** as for the show recordings - see
[Record-per-Show, section 4](./RECORD_PER_SHOW.md#from-the-copy-folder-since-2026-11-14)
for the one-time registration.  The line under the field shows the
task's last report; the lines of the 24/7 copy in
`logs\recording-copy.log` start with `24/7:`.

**Delete the original after the copy** (off by default) removes
an hour (audio and cue sidecar) from the 24/7 folder once

- its copy was read back and found identical when it was made,
- the file has not changed since (same size and time),
- the hour ended at least ten minutes ago, and
- while the [catch-up export](#66-catch-up-export-to-rastarewind-since-2026-12-06)
  is on: RASTAREWIND has the hour, or it has left the export window.

A file copied before 2026-12-06 carries no checksum and is never
deleted.  The line under the copy folder also counts the deleted
originals.

> **Recordings are not part of the [backup](./BACKUP.md).**  With
> deletion switched on, the copy is the only file left - point the
> copy folder at a drive that is itself backed up or redundant.

---

## 6.6 Catch-up export to RASTAREWIND *(since 2026-12-06)*

RASTAREWIND is a catch-up player ("listen again") on a server of its
own.  Settings → Local Machine → **Catch-up Export (RASTAREWIND)**
sends it every finished hour of the 24/7 recording by SFTP - every
finished piece when **Split every** (§3.1) is shorter than 60
minutes.  Sending starts about two minutes after the file ended;
with the transfer, it is usually complete on the server about five
minutes after its end.  What goes out:

- the audio file(s) of the hour or piece, unchanged;
- a meta file per audio file (`<name>.meta.json`: size, SHA-256
  checksum, start and end time; *since 2026-12-17* also the start and
  length of its piece, `segment_start` and `segment_minutes`);
- the cue sidecar, reduced: no stream addresses, no line-in labels;
- a data extract `rastatime-export.json` with the station name, the
  shows (*since 2026-12-23* with their show type), the episodes and
  the broadcast log of the window - public fields only, no people,
  logins or server paths;
- with the boxes under **Pictures** *(since 2026-12-10)*: the pictures
  of the shows, the station logo and the covers of the played tracks
  (see "Pictures" below).

Every file arrives as `.part` and gets its real name when it is
complete.  RASTATIME never deletes anything on the server;
RASTAREWIND removes old hours itself.  The exact interface is in
[`docs/integration/RASTAREWIND_EXPORT.md`](../integration/RASTAREWIND_EXPORT.md).

### Setting it up

1. Ask the RASTAREWIND operator for the SFTP server and port, the user
   name, the inbox folder and the SHA256 fingerprint of the server's
   host key.
2. Click **Create key pair**.  The page shows the public key (one line
   `ssh-ed25519 AAAA… rastatime-export`) and its fingerprint.  Send
   that line to the RASTAREWIND operator.  The private key stays on
   this machine (`config\rewind\`, readable only by SYSTEM and the
   Administrators) and is shown nowhere.
3. Enter the server details and the fingerprint, choose the
   **Window (days)**, tick **Enable** and click **Save**.

The line under **Enable** shows the last run, the last hour delivered,
the hours still waiting and when the data extract was last sent - or
the error of the last run.

| Field | Meaning |
|---|---|
| **SFTP server** / **Port** | host name or IP address and SSH port (usually 22) |
| **User name** | the SFTP account; it logs in with the key pair, there is no password |
| **Inbox folder** | folder on the server, with `/`; empty when the account starts in the inbox.  It must exist; the day folders inside are created |
| **Host key fingerprint** | `SHA256:` followed by 43 characters.  RASTATIME connects only to a server with exactly this key; a different key stops the export and the status line lists what the server offered |
| **Window (days)** | today plus this many full days before; 1-60, default 7 (on a Sunday, last week's whole Sunday is still there).  Older hours are not sent |
| **Days ahead** | 0-60, default 0 = off: the data extract also lists the episodes planned for the rest of today and this many full days after it - see "The days ahead" below |
| **Upload limit (kbit/s)** | 0 = no limit; for example 4000 on a 10 Mbit/s uplink keeps room for the stream |
| **Key pair** | **Create key pair** / **Replace key pair**.  Replacing locks the export out until the new public key is entered on the server |
| **Pictures** | **Send show pictures and the station logo** / **Send track covers**, both off by default - see "Pictures" below |
| **Statistics** | **Fetch the listening figures (Analytics → Listen Again)**, off by default - see "Listening figures" below |

### Pictures *(since 2026-12-10)*

The player of RASTAREWIND can show the picture of each show and, at a
later stage, the cover of each track that was played.  Two boxes under
**Pictures** decide what goes out; both stay off until you tick them:

- **Send show pictures and the station logo** - the picture set for a
  show in the calendar, and the logo from Settings → General;
- **Send track covers** - the 512-pixel cover of every library file
  played in the window.  Covers of releases are the work of others:
  whether they may be shown on the web is a matter of rights, and the
  station's decision.

Tick a box only once the RASTAREWIND operator has said that the
receiver takes pictures.  Then:

- the pictures go into a folder `images/` on the server, right before
  the data extract, each named by its checksum - the name tells nothing
  about the studio;
- only JPEG, PNG and WebP up to 2 MB are sent; other formats, larger
  files and missing files are left out, and the show or track then has
  no picture;
- a picture is sent once; it is sent again when it changed, when it
  comes back after a pause, for a new target, or when you switch its
  box off and on again;
- the first delivery of a 7-day window with covers is about 150 MB,
  after that a few MB a day (show pictures and logo: a few MB); the
  **Upload limit** applies to pictures too;
- a picture problem never holds up an hour or the data extract: the
  line under **Enable** then shows "Pictures not sent: …" in orange,
  and the pictures follow with the next data extract.  Otherwise it
  shows how many pictures the last extract named.

### Listening figures *(since 2026-12-10)*

RASTAREWIND counts the plays of its player and leaves the sums in a
file `outbox/stats.json` on its server - figures per day and per
episode with the numbers RASTATIME gave its shows and episodes; no
addresses, no devices.  With **Statistics** ticked, the export fetches
that file at the end of the session that sends the data extract, at
most every 15 minutes - in practice once an hour - and
**Analytics → Listen Again** shows the figures (see
[Analytics](./ANALYTICS.md) § 8).

- It needs the export switched on and database migration 0094; until
  the migration is in, the line under **Enable** says so.
- A missing file is no error: RASTAREWIND writes it only while it
  counts.  The line under **Enable** then shows "Listening figures: no
  outbox/stats.json on the server" in orange; the hours are delivered
  as usual.
- A file RASTATIME does not understand (another format or version,
  figures outside its days) is not taken; the figures fetched before
  stay.
- The file covers the last 30 days.  Each fetch replaces those days;
  older days stay in RASTATIME, so the history grows beyond 30 days.
- Otherwise the line shows when the figures were last fetched.

### The days ahead *(since 2026-12-22)*

With **Days ahead** above 0, the data extract also tells RASTAREWIND
which episodes are planned: show, start, end and the episode text, for
the rest of today and that many full days after it.  The player can then
say when a show is on air next.  Nothing else is sent for them - no
audio and no names of people.

- 30 is a sensible value.  RASTAREWIND shows the dates once its receiver
  takes them; an older receiver ignores the list, so you can switch it
  on at any time.
- A change in the calendar - an episode moved, cancelled or added -
  arrives with the next data extract: after the next recording piece,
  at the latest an hour later.
- RASTATIME makes the dates of repeated shows that far ahead by itself,
  within a few minutes after you save.  You need not page through the
  calendar.
- Shows with dates ahead only are in the extract too, with their picture
  if **Send show pictures and the station logo** is ticked.
- The line under **Enable** shows how many planned episodes the last
  extract listed, and until when.  With 0 the list is gone from the next
  extract.

### Show types *(since 2026-12-23)*

The data extract names the show type of every show (Settings →
[Show Types](./SETTINGS.md)), with its code and its label.  In
RASTAREWIND a station can name types whose shows are kept out of the
player's list of shows - repeats, for example.  Their episodes stay
among the days and can be played.

- There is nothing to switch on.  An older receiver ignores the types.
- A change - another type for a show, another label - arrives with the
  next data extract, at the latest an hour later.
- RASTAREWIND finds a type by its code or its label.  The code stays
  when you change the label.  If you change the code of a type that is
  named in RASTAREWIND, change it there too.
- A show without a type is sent without one and stays in the list.

### Good to know

- The export runs in the service **RASTATIME-WORKER**, every minute,
  in a thread of its own (cba.media uploads are not held up).  Its
  lines in `logs\worker-stdout.log` carry `rastatime_worker.rewind`.
- The first start, and every raise of the window, sends what the 24/7
  folder still holds of the window, oldest first - at 128 kbps about
  1.4 GB per day.  Set an **Upload limit** if the uplink is small.
- **Delete after (days)** of the 24/7 recording must be at least the
  window plus one (or 0 = keep), otherwise hours missed during an
  outage are gone before they could be sent; the page shows a hint.
- With **Delete the original after the copy** (section 6.5) on, an
  hour stays in the 24/7 folder until RASTAREWIND has it, or until it
  has left the window.
- Each hour is delivered once; the deliveries are recorded in the
  database.  A changed server, port, user name or inbox counts as a
  new target: the whole window is sent again.
- **Split every** below 60 minutes changes what RASTAREWIND receives:
  pieces named `<YYYY-MM-DD HH-MM>` instead of hours (interface
  revision g).  Agree it with the RASTAREWIND side first; the change
  itself takes effect at a full hour, so no piece is cut short.
- An hour in which nothing started or ended (one show or stream running
  through) has no cue file - that is normal; the data extract still
  covers it.  *Since 2026-12-11* the data extract also says up to when
  every hour is completely on the server (`delivered_until`), so
  RASTAREWIND puts such an hour online a few minutes after it ends
  instead of waiting for the next hour.

---

## 7. Antivirus exclusion is REQUIRED

> ⚠️ Same caveat as [Record-per-Show §3.5](./RECORD_PER_SHOW.md#35-antivirus-exclusion-is-required)
> — and it matters even more here, because the 24/7 recorder
> writes **continuously**.

Real-time antivirus (Bitdefender, Windows Defender, …) scans
every write to the growing file and can lock the encoder long
enough to drop audio. **Add the 24/7 folder to your antivirus's
exclusion list** before enabling the recorder.

If an hour file comes out short while everything else is fine,
the usual causes are antivirus scanning or the machine being
overloaded (Liquidsoap "latency catch-up" under heavy CPU/disk
load can drop recording audio). The first file after you enable
the recorder is always a partial hour — that is expected.

---

## 8. Disk planning

24/7 recording never stops, so size the disk for the full day
× the retention window:

| Bitrate | 1 hour | 1 day | 1 week |
|---|---|---|---|
| 128 kbps | ~58 MB | ~1.4 GB | ~9.5 GB |
| 192 kbps *(default)* | ~86 MB | ~2.1 GB | ~14 GB |
| 320 kbps | ~145 MB | ~3.4 GB | ~24 GB |

With **Delete after (days)** set, the footprint is bounded:
roughly `1-day size × retention days`. The cue sidecars are
tiny (a few KB per hour).

---

## 9. Frequently asked

### "Why is the first file shorter than an hour?"

The recorder starts when you enable it + restart, which is
usually mid-hour, so the first file covers only the rest of
that hour (or piece). Every subsequent file is a full clock hour
(or a full piece of the length set under **Split every**).

### "After a restart, a file runs a few seconds past its end"

After the recorder opens a file it does not start another one for
five seconds.  If the playout restarts Liquidsoap less than five
seconds before a boundary, the file before the boundary therefore
runs on for those few seconds, and the next file starts that much
later (its cue sidecar says by how much: `audio_start_offset`).  No
audio is lost and the names stay right.  Until 2026-12-17 this pause
was two minutes, so a file from before then can run up to two
minutes past its end.

### "One hour came out a few minutes short — bug?"

Almost always external load, not the recorder: an antivirus
scan (see [§7](#7-antivirus-exclusion-is-required)) or the
machine being overloaded so Liquidsoap drops audio during
latency catch-up. A 1–3 second mismatch is normal MP3 frame
alignment.

### "Can I record 24/7 and per-show at the same time?"

Yes. They are independent `output.file` taps on the same bus,
writing to separate folders. Both run together with no extra
coordination.

### "Does it capture live DJ / webstream / line-in?"

Yes — it taps the on-air bus, so whatever the listeners hear is
recorded, regardless of source. (Cue marks for a live DJ
harbor take-over are a known v1 gap — the audio is still
recorded, the live segment just may not get its own cue mark.)

### "Can I change the format / bitrate later?"

Yes — change it in Settings and restart the playout service.
Existing files keep their original format; new hours use the
new setting.  **Split every** works without a restart and from a
full hour on (§3.1).

---

## Where to go next

* [Record-per-Show](./RECORD_PER_SHOW.md) — the per-show
  companion recorder.
* [Settings → Local Machine](./LOCAL_MACHINE.md) — where you
  configure both recorders.
* [Streams](./STREAMS.md) — the on-air output that both
  recorders tap.
* [`docs/operator/BACKUP.md`](../operator/BACKUP.md) —
  retention / off-machine-copy policy.
* [`docs/integration/RASTAREWIND_EXPORT.md`](../integration/RASTAREWIND_EXPORT.md) —
  the interface of the catch-up export (section 6.6).
