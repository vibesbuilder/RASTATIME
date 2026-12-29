
# RASTATIME — Architecture Draft
**Windows 11 LibreTime Fork with VLC/libVLC Main Playout Engine**  
Draft version: 0.214
Date: 2026-12-29

> **Revision history**
> - **0.214 (2026-12-29)** - The Python services write a start mark with date and time into their
>   error logs, whose other lines carry none (§23.184).
> - **0.213 (2026-12-29)** - Edit Show of a repeating show: a change of date, time, length or repeats
>   applies from the edited episode on; upcoming episodes before it stay as they are (§23.183).
> - **0.212 (2026-12-23)** - Catch-up export: every show in the extract carries its show type, code and
>   name (`shows[].type`, contract revision i) (§23.182).
> - **0.211 (2026-12-22)** - Catch-up export: the extract can list the planned episodes of the next
>   0-60 days (`upcoming`, contract revision h, setting "Days ahead"); a periodic task keeps the
>   calendar filled that far (§23.181).
> - **0.210 (2026-12-20)** - Show types: "Category required" per type (migration 0097); a type can free its
>   shows from the required Category field (§23.180).
> - **0.209 (2026-12-20)** - Calendar: an ended episode that aired something shows no "empty" /
>   "partially filled" mark; judged by the broadcast log (§23.179).
> - **0.208 (2026-12-20)** - Deleting a show recording in the library keeps its episode: legacy
>   migration 0096 turns `cc_recorded_file_fkey` from ON DELETE CASCADE into SET NULL (§23.178).
> - **0.207 (2026-12-18)** - Next / Latest Shows: own heading text per widget (`{show}` = the show name,
>   `?heading=`) and the number of episodes as a setting per widget (`?limit=` still overrides) (§23.177).
> - **0.206 (2026-12-18)** - Latest Shows can list only the episodes RASTAREWIND holds (setting +
>   `?rewind=only`), with its own empty text; without a catch-up page or a current delivery report the
>   normal list (§23.176).
> - **0.205 (2026-12-18)** - Next/Latest Shows widgets: Next Shows can list the dates of the shows
>   that repeat the show ("Repeat of show", setting + `?repeats=`, §23.174); Latest Shows links each
>   episode RASTAREWIND holds in full to the station's catch-up page, `#e=<episode id>`, same window
>   (setting + `?rewind=0`, §23.175).
> - **0.204 (2026-12-18)** - Widgets: `theme=auto` follows the embedding page instead of the visitor's
>   browser - `widgets.js` measures the background behind each widget and sends `scheme`, the widget
>   switches `np-theme-auto` to dark/light (§23.173).
> - **0.203 (2026-12-17)** - Calendar: font size of the show slots for the whole station, Settings ->
>   General -> Styling (85 / 100 / 115 / 130 %, cc_pref `calendar_slot_font_size`), applied through the
>   CSS variable `--rt-slot-font-size` on the calendar (§23.172).
> - **0.202 (2026-12-17)** - 24/7 recorder: `reopen_delay` 5 s instead of Liquidsoap's default 120 s
>   (a restart shortly before a boundary no longer delays the next piece by up to two minutes); the
>   piece-length push counts only `Variable <name> set.` answers (§23.171).
> - **0.201 (2026-12-17)** - 24/7 recording: *Split every* 60 / 30 / 15 / 10 minutes; pieces
>   named `<YYYY-MM-DD HH-MM>` after their start, a change takes effect at the first full hour at
>   least ten minutes ahead (plan in cc_pref `local_247_recording_interval_plan`,
>   `rastatime_shared.recording_segments`), pushed to Liquidsoap with `var.set` (no restart); cue
>   writer, copy task and RASTAREWIND export per piece, contract revision g (§23.170).
> - **0.200 (2026-12-17)** - Show recordings: the file name is a template of blocks under
>   Settings -> Local Machine -> Show Recording -> File name (show, genre, category, show type,
>   date and time parts, 12-hour clock, month and weekday names in en/de/fr/es), rendered by the API
>   at the start of a recording (`/api/v2/recording-folder?instance_id=`), previewed through
>   `POST /api/v2/recording-name-preview`; the playout falls back to the default name and never
>   overwrites a file; "delete the original" finds the library copy by the original's MD5 (§23.169).
> - **0.199 (2026-12-16)** - Login page: the language field starts on "Account language"
>   (a login changes the account's language only when one is chosen), the language cookie is
>   kept for a year (§23.167); "Forgot your password?" mails over the SMTP server of Settings ->
>   Alerts through a new API route (`POST /api/v2/auth/password-reset-mail`), no more HTTP 500,
>   no token in the log, one mail per account every 10 minutes (§23.168).
> - **0.198 (2026-12-16)** - Show form: required fields chosen under Settings -> General ->
>   Add/Edit Show (not for Edit Episode), the "Untitled Show" placeholder refused, show types
>   tick "Own production" / "Record this show" when chosen (migration 0095), "Apply own
>   production" per type (§23.166).
> - **0.197 (2026-12-15)** - Legacy interface complete in French and Spanish as well; the
>   checker reads entries whose blank line is missing; test covers de/fr/es; I18N chapter (×4)
>   corrected (§23.165).
> - **0.196 (2026-12-15)** - Legacy interface fully German: the template texts upstream's
>   extraction never collected are in the German catalog, the JS dictionary has every text the
>   JS asks for, new checker `frontend/legacy/scripts/i18n_check.py` + test (§23.164).
> - **0.195 (2026-12-14)** - Legacy PHP formats numbers with a decimal point in every interface
>   language: under German, French or Spanish the track editor wrote the cue points as
>   `00:00:00,000000` and every save failed with 500 (§23.163).
> - **0.194 (2026-12-13)** - Catch-up export: the line under *Enable* shows when the data extract
>   was really sent (after the hours of the run, not the start of the run); manual and TEST_PLAN
>   A2.27 say about five minutes after the hour instead of two (§23.162).
> - **0.193 (2026-12-11)** - Catch-up export: the extract carries `delivered_until`, the instant
>   before which every recording is on the server in full, so an hour without a cue file is
>   complete at RASTAREWIND within minutes instead of an hour later; contract revision f (§23.161).
> - **0.192 (2026-12-10)** - Analytics -> Listen Again: the catch-up export fetches the listening
>   figures of RASTAREWIND (`outbox/stats.json`, `-get` in the session of the extract, at most every
>   15 minutes) into two tables (migration 0094) and a new page shows them; a switch of its own;
>   contract revision e (§23.160).
> - **0.191 (2026-12-10)** - Catch-up export: pictures of shows, the station logo and track covers
>   go to RASTAREWIND in `images/`, named by their SHA-256, right before the extract, which names
>   them in three `image` keys; two switches, both off; contract revision d (§23.159).
> - **0.190 (2026-12-10)** - Edit Show: the dialog fills in the next episode of the repeating series
>   at the series time, and the save compares the start date with that value too - an unchanged
>   form no longer counts as a new start date (CC-2351 rebuild of 2/3/4-weekly and monthly shows,
>   weekly "start date pushed forward") (§23.158).
> - **0.189 (2026-12-10)** - Shows that repeat monthly by weekday no longer delete and recreate
>   all future episodes on every save: the weekday comparison of `delegateInstanceCleanup()` is
>   skipped for both monthly repeat types (an edit stores them with `day = NULL`); the path keeps
>   deleted episodes deleted as a net and the form check reports it (§23.157).
> - **0.188 (2026-12-10)** - Show edits that delete and recreate all episodes (start date of a
>   2/3/4-weekly or monthly show, repeat type, repeat on/off) check every date for overlaps -
>   a deleted episode no longer skips its date - and keep episodes deleted one by one deleted;
>   the overlap message names the conflict (§23.156).
> - **0.187 (2026-12-09)** - Password policy for user accounts: every password that is set
>   (Settings -> Users, My profile, reset link, users.csv) needs 12+ characters (setting 8-64),
>   at most 72 bytes (bcrypt), is not a common password or one with characters added, holds no
>   login / name / e-mail name; stored passwords stay valid.  Disabled tracks are greyed out in
>   the library tables, the Disabled column names the cause (§23.155).
> - **0.186 (2026-12-08)** - Database connections: library covers come from a signed
>   `cover.php` URL answered without the application, session or database; at most 25 php-cgi
>   (`FcgidMaxProcessesPerClass`); PLAYOUT threads close their own connections when they end
>   (§23.154).
> - **0.185 (2026-12-06)** - Sections in step with the broadcast log: the music sections of the
>   Archive Online dialog are the history rows, edits go back into the log, removing one only
>   marks it "not a chapter"; spoken word and per-row extras stay in `cc_episode_region`
>   (§23.153, migration 0093).
> - **0.184 (2026-12-06)** - Catch-up export: the worker sends the finished 24/7 hours (audio,
>   meta file, reduced cue file) and a data extract to RASTAREWIND by SFTP, window today + N days
>   (setting, default 7), pinned host key, key pair from the settings page; the 24/7 delete waits
>   for the upload (§23.151, migration 0092).
> - **0.183 (2026-12-06)** - Archiving fix: the worker takes the station time zone from
>   rastatime.conf (`general.timezone`) instead of a cc_pref row that never existed - CBA posts
>   carried broadcast date and time in UTC since §23.80 (§23.152).
> - **0.182 (2026-12-06)** - Recording copy: the 24/7 hours too (day folders, cue sidecar, only
>   after the hour), every copy read back and compared by SHA-256, optional deletion of the
>   original after a verified copy (show recordings: only once the library import exists) (§23.150).
> - **0.181 (2026-12-06)** - Archiving: sections (cba.media regions / chapters) per episode,
>   edited with a player in Archive Online or derived from the broadcast log, sent with the
>   recording; "remove copyrighted music"; hosts of the show archive too (§23.149, migration 0091).
> - **0.180 (2026-12-06)** - Library: Duplicate copies a smart block's tracks row by row (static
>   tracks, dynamic preview) in one transaction (§23.148).
> - **0.179 (2026-12-06)** - DJ harbor: the same wrong password of a login from an address
>   counts once per brake window (keyed fingerprint in memory); the firewall watcher blocks for
>   wrong DJ passwords 1 hour instead of 24 (§23.147).
> - **0.178 (2026-12-03)** - The dead-air alert and its all-clear name the show in the calendar
>   and a connected DJ (§23.145); Library: Duplicate for webstreams and line inputs, every
>   duplicate action POST-only with the rights of Edit (§23.146).
> - **0.177 (2026-12-02)** - Listener statistics: external mount points (AzuraCast / Icecast /
>   Shoutcast public statistics, a line per mount and a Total line) and relay connections left out
>   of the local mount points by user agent; settings on Analytics -> Listener Stats (§23.144).
> - **0.176 (2026-12-02)** - Calendar → Extras: the category, own production, host names and
>   hosts involved of a show also after it ended (new Extras item Category, People Involved shows
>   the values of the show above the guests); show values for admins / program managers, hosts
>   read them (§23.143).
> - **0.175 (2026-12-01)** - Preflight warning `dj_login_rejections`: the same DJ login from the
>   same address rejected for 15 min with at least 100 attempts (an encoder that keeps
>   reconnecting; every rejected harbor login costs Liquidsoap memory); source and login, never
>   the address (§23.142).
> - **0.174 (2026-11-30)** - Planned Liquidsoap restart: after `nssm restart` gives up on a slow stop
>   (SERVICE_STOP_PENDING) PLAYOUT waits for SERVICE_STOPPED and starts the service itself; the
>   restart waits while a master or show DJ is connected (§23.141).
> - **0.173 (2026-11-30)** - The schedule under a DJ is standard: trial accepted (11 DJ sessions,
>   every hand-back in step); `RASTATIME_SCHEDULE_UNDER_DJ` stays only as an emergency off, the
>   rendered script is unchanged (§23.122).
> - **0.172 (2026-11-28)** - Cue points at the on-air level: a long fade-out / fade-in under
>   -50 dB RMS + gain is trimmed in the Library button, the bulk run, the analyzer import and
>   the podcast download; PHP and Python twins share one set of cases (§23.140).
> - **0.171 (2026-11-28)** - Settings -> Auto DJ and General save only a completely loaded
>   form (`form_complete`); the Auto DJ logo preview loads from its own action (§23.139).
> - **0.170 (2026-11-27)** - The local output gets a 1.0 s PortAudio device buffer, so a stall
>   of Liquidsoap's threads no longer underflows MME and ends the engine (§23.138).
> - **0.169 (2026-11-26)** - Downloaded podcast episodes get their cue points from the audio
>   before the library row is written; the existing episodes were measured once (§23.137).
> - **0.168 (2026-11-26)** - File rows of one timer second start in row order; a file row
>   that ends with nothing following catches up the row on air (§23.136).
> - **0.167 (2026-11-24)** - Re-read Tags keeps the country without a COUNTRY tag (§23.100 addendum).
> - **0.166 (2026-11-24)** - CBA link by e-mail to the producers (§23.134);
>   colours per show type (§23.135); migration 0090.
> - **0.165 (2026-11-24)** - Programme Minutes per host name (§23.133 addendum).
> - **0.164 (2026-11-24)** - Host names per show (§23.133): register `cc_person` +
>   `cc_show_person` (migration 0089); People Involved counts every named person once.
> - **0.163 (2026-11-24)** - The import asks Liquidsoap whether it can decode a file (§23.132):
>   analyzer step `check_liquidsoap_decode`, lossless remux (then without the embedded picture),
>   library scan `scan_liquidsoap_decode`.
> - **0.162 (2026-11-23)** - Comment and date per allowed address (§23.131): second cc_pref
>   key `allowed_address_notes`; list, mirror file and its readers unchanged.
> - **0.161 (2026-11-22)** - Analyzer ready for ffmpeg 9.1; raw ADTS measured from its packets
>   (§23.130): ffprobe comment key `comment-<language>`, `probe_packet_totals`.
> - **0.160 (2026-11-22)** - Automatic level of the live DJ inputs (§23.129): `normalize`
>   (LUFS) on the Master / Show Source arms, Settings -> Streams "Level live DJ inputs".
> - **0.159 (2026-11-22)** - Automated fillers fill one instance of a linked show; one task
>   cycle at a time (§23.128): `Scheduler::setLinkedExpansion`, TaskManager advisory lock.
> - **0.158 (2026-11-21)** - Library scan for damaged files (§23.127): management command
>   `scan_damaged_files`, read-only report, same rule as the import check.
> - **0.157 (2026-11-21)** - A live row that ends under a DJ releases its source (§23.126):
>   `_on_stop` no longer leaves a webstream / line-in open while a DJ is on air.
> - **0.156 (2026-11-21)** - The firewall watcher honours an Unblock and a successful DJ login
>   (§23.125): every Unblock writes its time into `config/unblocked.txt`, the watcher ignores
>   that address's lines up to it, and a DJ's wrong passwords count only after the address's
>   last accepted login; "spared" lines in its log.  Test parameters (-Now, log paths).
> - **0.155 (2026-11-21)** - The calendar view as PDF (§23.124): an export button in the FC6
>   toolbar exports the current view as a list (every view) or a time grid (day / week),
>   A4 landscape, built in the browser with the vendored pdfmake, loaded on first use.
> - **0.154 (2026-11-21)** - The import refuses damaged or cut-short files (§23.123): the
>   analyzer's playability step compares the decoded length (same decode run, `-progress`)
>   with the declared length and fails the import when more than 2 s and more than 1 % are
>   missing; its timeout grows with the length.  Analyzer only, no schema change.
> - **0.153 (2026-11-19)** - The schedule keeps running under a DJ, stage 1 behind the trial
>   switch `RASTATIME_SCHEDULE_UNDER_DJ` (§23.122): a silent second consumer in the rendered
>   script pulls the scheduled chain while a DJ arm holds the bus; PLAYOUT no longer holds
>   file rows back under a DJ and only checks at a hand-back that the queue is in step with
>   the rows (the paused-queue paths of 0.152 stay as the fallback).  Webstream and line-in
>   rows under a DJ are unchanged.  Minor: new behaviour, off by default, script unchanged
>   without the switch.
> - **0.152 (2026-11-18)** - The paused queue at a show source end (§23.121 addendum): the
>   first acceptance failed - the track that was on air when the DJ took over came back at
>   the show end.  PLAYOUT now replaces the paused queue half a second before the end
>   (`replace_paused`): by the next show's first file row, which starts in the frame the
>   show arm closes, or by a silent filler; the DJ-off resume cuts the paused rest too.
> - **0.151 (2026-11-18)** - **The show source ends with the show** (§23.121): the legacy
>   login check names the end of the show (chain), Liquidsoap closes the show arm at that
>   time (`show_dj_until`), PLAYOUT leaves SHOW half a second earlier without a resume and
>   disconnects the client 1.5 s later.  The harbor gates are no longer reset on disconnect.
> - **0.150 (2026-11-17)** - Fix to the early show-DJ login (§23.119 addendum): the legacy
>   source priority counts the show source once it is on air, not once it is connected, so a DJ
>   waiting off air no longer replaces the playing item (On Air light, header, widgets).
> - **0.149 (2026-11-16)** - People Involved and the CBA archiving (legacy and worker) count repeats by
>   the show type as well (§23.120 addendum); before migration 0088 the old "Repeat of" rule stays.
> - **0.148 (2026-11-16)** - **Show types** (§23.120): `cc_show_types` (migration 0088) kept under
>   Settings -> Track/Show Types, a Show Type select in Edit Show, Programme Minutes counts repeats
>   by the type's flag (no longer by "Repeat of") and groups per type; genre -> type transfer command.
> - **0.147 (2026-11-16)** - **Early show-DJ login** (§23.119): a host of the next show may
>   connect up to 5 min early and waits off air behind a time gate (`show_dj_from`, set in
>   `on_connect` because the harbor auth runs before the mount-taken check); the header shows
>   "waiting until ...".
> - **0.146 (2026-11-16)** - **Off Air text only after 5 s of silence, line-in connected at the
>   gate** (§23.118): the scheduled fallback marks the silence off-air through a 5 s check
>   (queue still empty, bus still on the scheduled arm); a silent `output.dummy` keeps the
>   armed line-in input pulled while its gate is closed.
> - **0.145 (2026-11-15)** - **Audio features per track type** (§23.117): a track type
>   decides whether its tracks get energy / brightness and tempo / key
>   (`cc_track_types.analyze_audio_features`, migration 0087, music only);
>   `--clear-unselected` removes the values of the other types.
> - **0.144 (2026-11-15)** - **Tempo and key, stage 2 of the audio features** (§23.116):
>   librosa in its own environment (`.venv-features`, `backend/features/tempo_key.py`, JSON
>   lines over stdin / stdout) measures the stage-1 excerpt; tempo into `cc_files.bpm`, key as
>   a Camelot code in `cc_files.musical_key` (migration 0086), result in
>   `audio_features->'tk'`; hand and tag values stay; library column, Edit Track select, smart
>   block criterion *Key*.
> - **0.143 (2026-11-14)** - **Energy and brightness, stage 1** (§23.115): ffmpeg measures
>   30 s per track at the on-air level, `cc_files.energy` / `brightness` 1..10 (migration
>   0085), a Windows task fills new tracks; library columns, Edit Track, smart block
>   criteria; hand values are never replaced.
> - **0.142 (2026-11-14)** - **Copy finished recordings to a second folder** (§23.114): a
>   Windows task under a user account copies each finished show recording once, flat, into
>   a folder (network share) named under Settings - Local Machine; ledger and status in
>   cc_pref, nothing ever deleted at the target.
> - **0.141 (2026-11-14)** - **Published until for My Podcast** (§23.113): column
>   `podcast_episodes.published_until` (migration 0084), StationPodcastExpiryTask unpublishes
>   after the last day; publish actions whitelisted; My Podcast episode list fixed.
> - **0.140 (2026-11-14)** - **Own listener texts in the song request widget** (§23.112):
>   twelve texts on Widgets -> Song Request, one JSON preference, empty = standard text in
>   the station language; counts as `{total}` / `{shown}` tokens.
> - **0.139 (2026-11-13)** - **Widgets -> Song Request** (§23.111): settings page (status,
>   preview, embed code) for the song request widget, which had none; the widget gets a search
>   box over the whole pool (the listing stops at 500 of 5,124 tracks), the request answer under
>   the track clicked, listener texts translated; API search cap 25 -> 50 plus `limit`.
> - **0.138 (2026-11-13)** - **Loudness analysis per track type** (§23.110): a type can
>   switch the measurement off and name a fixed gain that the playout applies instead
>   (`cc_track_types.analyze_loudness`, `fixed_gain_db`, migration 0083).  All readers go
>   through `to_jsonb(cc_track_types)`, so code and migration may arrive in any order.
> - **0.137 (2026-11-13)** - **Record Start** (§23.109): one offset (-60..60 s) moves the
>   start and the end of every show recording; the END of an open recording survives a
>   schedule refresh after the show's rows left the fetch, and start / end of two recorded
>   shows in a row are serialized (whoever runs first, the other stops nothing).
> - **0.136 (2026-11-13)** - **Day teasers "soon" and "now"** (§23.108): two more values of
>   `cc_files.teaser_type`, fitted by the distance from the jingle's position to the next
>   instance of the announced show; "today" no longer fits in those positions.  The fill
>   context carries an anchor (start / end) and the offset of a block inside an expansion.
> - **0.135 (2026-11-13)** - **Auto DJ buffer track** (§23.107): a playlist of fade-ready
>   tracks closes leftover gaps of 5 s..maximum gap that nothing fits; the only row allowed
>   past the show end (cut or faded up to 3 s there), counted up to the show end by
>   time_filled, Show-Shift and the show builder.  Same change: the capped cue out of an
>   overbooked row keeps its cue in.
> - **0.134 (2026-11-12)** - **Self-sizing widgets** (§23.106): the /embed/ iframes report
>   their content height by postMessage and /embed/widgets.js on the website sets it; inert
>   without the script.  Same change: five legacy read endpoints behind the public-API switch,
>   show-tracks without stream URLs / logins, show-history-feed answers anonymous callers.
> - **0.133 (2026-11-10)** - **Show category and programme minutes by genre / category** (§23.105):
>   `cc_show.category` (migration 0082, free text with suggestions), Programme Minutes grouped
>   by genre, category and both, with CSV.
> - **0.132 (2026-11-10)** - **Delay for Live Text and the Radioplayer feed** (§23.104): the
>   Live Text writer holds every line back X seconds and writes it at its own due time; the
>   feed answers as of "now minus X".  Both default 0.
> - **0.131 (2026-11-10)** - **Radioplayer feed for ORF Sound** (§23.103): a public JSON
>   endpoint in the Radioplayer v4 events format (previous from the playout history, now / next
>   from the schedule), own switch and optional key, independent of Live Text Info.
> - **0.130 (2026-11-09)** - **Metadata at transitions** (§23.102): the bus shapes mix the new
>   arm first (add forwards the first source's metadata only), and a metadata guard re-inserts
>   a new track's packet that did not reach the bus (sequence shapes lost about half live).
> - **0.129 (2026-11-09)** - **Stereo Tool preset "16 LUFS clean"** (§23.47): +7 dB in front of
>   the transparent true-peak limiter, -16 LUFS / -1 dBTP without an AGC; the stream leaves R128,
>   an R128 feed gets a mount of its own; offline harness through ctypes (one library instance).
> - **0.128 (2026-11-09)** - **Track type from the Media Type tag** (§23.101): the import
>   message carries the visible track types, the analyzer matches the ID3 TMED / MEDIATYPE
>   value against code and name (`rastatime_shared.track_types`), the matched type decides the
>   cue point analysis and wins over the upload choice; Re-read Tags follows the same rule.
> - **0.127 (2026-11-08)** - **Country and Music by Country** (§23.100): `cc_files.country`
>   (migration 0081) from the COUNTRY tag, editors, a virtual smart block criterion, a one-time
>   backfill command, Re-read Tags takes it; Analytics → Music by Country from the playout
>   history.
> - **0.126 (2026-11-08)** - **Enabled From, a stored "by hand", slot-time availability**
>   (§23.99): migration 0080 (`disabled_by_hand`, `enabled_from`), `disabled` derived and
>   recomputed both ways each hour, smart blocks judge availability at the slot's air time;
>   the analyzer reads Expiry / Expiry Date / Enable Date / Country in any spelling and both
>   date formats.
> - **0.125 (2026-11-08)** - **Track disabled by hand** (§23.98): checkbox in Edit Track and a
>   select in the bulk editor; the expiry still disables, a later expiry re-enables only
>   what the expiry disabled; a refused Edit Track save keeps the tab open.
> - **0.124 (2026-11-08)** - **Import folder: future modification dates** (§23.12): a file
>   whose mtime lies in the future is measured from its creation time instead of waiting
>   until that date (`LocalImportScanTask::quietReference`).
> - **0.123 (2026-11-07)** - **People Involved counts persons** (§23.97): the show value is
>   "Hosts involved" (once per show and year), the episode value "Guests involved" (added per
>   episode instead of replacing the show value); people involved = hosts + guests; "Repeat
>   of" shows count nothing.  No schema change.
> - **0.122 (2026-11-07)** - **Boundary measurements on the rows model** (§23.96): the queue's
>   `remaining` is read ~3 s ahead of the air (cross buffer) - hold came out 3.07 s instead of 1 s,
>   the strict cut missed a 2-s overrun; cut and hold now use `_file_audio_end` (rows + chain lag).
> - **0.121 (2026-11-07)** - **Scheduler locks the show instance first** (§23.95): the Auto
>   DJ fill pass and a manual edit of the same show deadlocked on cc_files.is_scheduled;
>   now instance row locks in id order (fill pass NOWAIT -> skipped), files locked in id order.
> - **0.120 (2026-11-07)** - **A show never starts early** (§23.94): the queue-ahead measures
>   the gap between the predecessor's audio end and the next show's row start and sends it
>   as `rt_hold`; the "show" transition holds silence for it (00:00 finding: 3 s early).
> - **0.119 (2026-11-06)** - **Library feed** (§23.93): UNION ALL + teaser join (default
>   page 355 -> 85 ms), covers as cacheable URLs instead of Data URIs (feed 339 -> 92 KB),
>   one draw and one layout request on open (1.26 -> 0.70 s); mod_fcgid 1-s burst steps noted.
> - **0.118 (2026-11-04)** - **Operator cosmetics** (§23.87): the "Yearly Report" split into
>   Analytics -> People Involved and Programme Minutes; the number of people involved moved
>   from Archiving to What (below "Own production", shown while ticked) and counts for own
>   productions only; Archiving read-only in Edit Instance; alerts with one switch per
>   channel instead of the master switch.
> - **0.117 (2026-11-04)** - **Archive status** (§23.86): Analytics -> Archive Status (uploads
>   running and waiting, what the automatic archiving has ahead, open problems, history, CSV;
>   cancel a waiting upload, archive again, link a post); "Editorial Teams" are called
>   "Producers" in the UI, the yearly report counts no teams.
> - **0.116 (2026-11-03)** - **Autoloading per episode** (§23.85): "Edit Instance" may
>   override the show's autoloading (migration 0078), only before the build.
> - **0.115 (2026-11-03)** - **Alerts, stage 1** (§23.84): dead air, services down and
>   pre-flight warnings by e-mail (SMTP) and Telegram; blank.detect on the bus,
>   playout monitor, API watchdog, Settings -> Alerts.
> - **0.114 (2026-11-03)** - **Yearly report** (§23.83): programme minutes of the own
>   productions (`cc_show.own_production`, migration 0077) and the participants overview
>   on one page, Analytics -> Yearly Report.
> - **0.113 (2026-11-03)** - **Archiving, finishing touches** (§23.82): one settings page
>   "Archiving" (teams + CBA accounts), one editorial team per show, the show name as the last
>   description fallback, "Episode..." renamed "Archive Online".
> - **0.112 (2026-11-03)** - **Archiving, stage 3** (§23.81): "Archive automatically" per show; the
>   worker queues each new episode a waiting time after its end (recording, data complete, no
>   rebroadcast, nothing caught up), gives up after 24 h and warns on the dashboard; migration 0076.
> - **0.111 (2026-11-03)** - **Archiving, stage 2** (§23.80): the feature is renamed "Archiving"; CBA
>   accounts (admins), "Archive online" by hand from the Episode dialog, RASTATIME-WORKER uploads with
>   a bandwidth limit and never repeats an unclear upload; migration 0075.
> - **0.110 (2026-11-03)** - **Publishing, stage 1** (§23.79): editorial team profiles, per-show
>   publishing defaults, per-episode title / teaser / image (calendar "Episode..."), Analytics ->
>   Participants; legacy migration 0074 (four tables), nothing uploaded yet.
> - **0.109 (2026-11-02)** - **Fresh-machine rehearsal fixes** (§23.78): output.icecast state reported
>   to Settings -> Streams via PLAYOUT `/stream-event`, Main Output "Off" (no portaudio), unplanned
>   Liquidsoap restart re-arms the running item, installer / status script hardening.
> - **0.108 (2026-11-01)** - **Library-wide cue-point re-detection**
>   (§23.45): CLI script on the legacy model, 19,975 files applied;
>   detect() without a shell (`!`/`%` paths).
> - **0.107 (2026-11-01)** - **Cue points were never measured by the
>   analyzer** (addendum to the cue-point section): ffmpeg's
>   `Parsed_silencedetect` prefix; parser fixed, analyzer suite green.
> - **0.106 (2026-11-01)** - **Line-in input drains before it is
>   detached** (§23.68 addendum): the start+stop reaper looped every
>   2 s on a sleeping zombie input; stop now completes while armed.
> - **0.105 (2026-11-01)** - **Brand stage B, phase 2** (§23.77): the
>   bridge is removed after three nights without a hit; only the
>   `rastatime_*` / `RASTATIME_*` names are read (hard cut).
> - **0.104 (2026-10-29)** - **Bridge instrumentation** (§23.77): every
>   use of a former name or variable is logged; phase 2 moved forward
>   to 2026-11-01/02 (operator).
> - **0.103 (2026-10-29)** - **Brand stage B** (§23.77): the Python
>   packages, commands, environment variables, config file, gettext
>   domain and PHP classes carry the product name; a five-day bridge
>   keeps the former names working (end moved to 2026-11-01/02 in 0.104).
> - **0.102 (2026-10-28)** - **Undo after deleting a show** (§23.76): the
>   calendar's delete waits ten seconds client-side with an Undo toast;
>   server unchanged.
> - **0.101 (2026-10-28)** - **Failed imports** (§23.75): reason on the Upload
>   page, "Clear" takes the organize/ original along, "Download", preflight
>   `imports_failed`, repair of ID3-before-RIFF containers.
> - **0.100 (2026-10-28)** - **Cue sidecars of the repeated hour** (§23.34
>   addendum): one sidecar per real hour when the autumn clock change
>   repeats a wall-clock hour.
> - **0.99 (2026-10-28)** - **Deleted autoloading playlists** (§23.74): the
>   library delete names the shows and clears their flag, the preflight
>   scan warns about shows with the flag and no playlist.
> - **0.98 (2026-10-28)** - **bcrypt password hashes** (§23.73): the legacy
>   login adapter, the DJ check and the Django hasher share one algorithm,
>   legacy md5 values migrate on the next login.
> - **0.97 (2026-10-27)** - **Legacy CSRF check enforced** (§23.72 addendum):
>   phase 2 - a legacy write without a valid token is refused (403); plain
>   form posts carry the token as the hidden field `csrf`.
> - **0.96 (2026-10-26)** - **Overrun rule of the autoloading fill** (exact-fill
>   addendum): the first item that does not fit may run past the show's end
>   when the next show has "Allow delayed start", within 5 s, or with the
>   block's "Allow last track to exceed time limit".
> - **0.95 (2026-10-26)** - **Filler outro after the content; Auto DJ waits
>   for the show's own fill** (exact-fill and §23.20 addenda): an outro with a
>   "time remaining" block follows the content against the rest; the
>   fill-pass skips unbuilt autoloading shows and pending repeat copies.
> - **0.94 (2026-10-26)** - **UI secondary colour as a setting** (§23.43
>   addendum): `--rt-secondary` palette next to the primary one, same style
>   block; buttons darkened only to WCAG AA contrast for white text.
> - **0.93 (2026-10-25)** - **Super Admin retired** (§23.72 addendum): four
>   roles; migration 0073 turns S accounts into Admins; the installation
>   account `admin` cannot be deleted (legacy and API v2).
> - **0.92 (2026-10-25)** - **Icecast without input mounts** (§23.72 addendum):
>   `/main` and `/show` and their URL-auth endpoints removed; port 8000 is
>   for local clients only (listeners via Apache `/stream/`).
> - **0.91 (2026-10-25)** - **Role audit: role checks and the legacy CSRF
>   check** (§23.72): shared PM+/owner helpers, REST session vs. API key,
>   `@internal_only` Django views, the X-CSRF-Token convention for every
>   legacy write (phase 1 logs only).
> - **0.90 (2026-10-25)** - **Users in Import / Export** (§23.56 addendum):
>   users.csv first in the bundle, no passwords in the export, password
>   for new users only, guards for super admin / own account / last admin.
> - **0.89 (2026-10-24)** - **Tagless folder, JPG-only artwork** (SS23.71):
>   uploads without an artist tag are filed under `imported/tagless/`, and a
>   cover is stored as its five JPG sizes only, Data URIs built on demand.
> - **0.88 (2026-10-24)** - **Podcast downloads queue their loudness
>   measurement** (SS23.41 addendum): the API publishes the analyzer's
>   loudness-only job for every downloaded episode.
> - **0.87 (2026-10-24)** - **Visible columns per media type** (SS23.42
>   addendum): the library keeps a visibility profile per media type on top
>   of the per-user table layout.
> - **0.86 (2026-10-23)** - **Played-lately windows in minutes, picks of the
>   same expansion excluded** (SS23.21 addendum): `*_minutes` criteria rows
>   (old `*_hours` rows read x 60), and a playlist expanded block by block
>   leaves out what earlier blocks of the same expansion gathered.
> - **0.85 (2026-10-22)** — **Schedule reload** (§23.70): `/reload-schedule`
>   answers at once, refreshes coalesce in the background; one API request
>   per show instance / show per fetch.
> - **0.84 (2026-10-21)** — **Re-read Tags** (§23.69): tag columns refreshed
>   from the files on disk on request; API endpoint + Library button.
> - **0.83 (2026-10-21)** — **WMA import** (§23.57 addendum): Windows
>   Media Audio always transcoded to MP3 320; `.wma` accepted everywhere.
> - **0.82 (2026-10-21)** — **Stereo Tool preset "R128 transparent"**
>   (§23.47 addendum): shipped preset, true-peak limiter at −1 dBTP,
>   unity gain; library without preset found fully transparent.
> - **0.81 (2026-10-21)** — **Line-in: fresh input.http per slot** (§23.68):
>   the reused companion source did not reconnect on its second start;
>   source.dynamic arm like the webstreams.
> - **0.80 (2026-10-20)** — **Repeat of show, stage 2** (§23.67): live
>   rows of the original become slices of its imported recording;
>   scheduler honours explicit cue values on an item.
> - **0.79 (2026-10-19)** — **Copy show recordings into the library**
>   (§23.66): the playout reports a closed per-show recording, legacy
>   imports a tagged copy as track type "Recordings" linked to the
>   instance; opt-in checkbox under Local Machine.
> - **0.78 (2026-10-18)** — **Repeat of show** (§23.65): content copy of
>   the source's last aired instance shortly before the repeat starts;
>   migration 0071, delete guard (track-type flag dropped again by 0072).
> - **0.77 (2026-10-18)** — **Show recording format selectable** (§23.64):
>   `${SHOW_RECORDING_ENCODER}` in the template, cc_pref
>   `local_recording_format/bitrate`, extension of the last render.
> - **0.76 (2026-10-16)** — **Teaser automation stage 2** (§23.63): calendar
>   dialog "Teasers" (ScheduleController teaser-* actions, link table edits
>   per show).
> - **0.75 (2026-10-16)** — **Teaser automation stage 1** (§23.63):
>   `cc_files.teaser_show_id` / `teaser_type` (migration 0069), virtual
>   smart block criteria, `Block::setFillContext`, planned rows in the
>   exclude filters.
> - **0.74 (2026-10-16)** — **Wall-clock show ends across DST**
>   (§23.62): `ShowService::wallClockEnd`, used by
>   `createUTCStartEndDateTime` for repeats, single shows and rebroadcasts.
> - **0.73 (2026-10-14)** — **Stream metadata per file and track type**
>   (§23.61): `cc_files.icy_forward` / `cc_track_types.icy_forward`
>   (migration 0068), `icy_hide` packet, label builder branch.
> - **0.72 (2026-10-14)** — **Month selection for monthly repeats**
>   (§23.59): `cc_show_days.month_mask` (migration 0067), generator and
>   edit path honour it; **Dangerous Options → Clear Calendar** (§23.60):
>   from now on, on the "this and all following" path.
> - **0.71.1 (2026-10-14)** — `Block::deleteAllFilesFromBlock` gets a
>   balanced transaction like its playlist twin (§23.58).
> - **0.71 (2026-10-14)** — **Smart block query brackets per row, atomic
>   import rows** (§23.58): one criterion chain per field (rows ANDed,
>   "+" rows ORed inside), balanced transaction in
>   `Playlist::deleteAllFilesFromPlaylist`, shared
>   `ImportExportType::atomically()` for playlist and smart block rows.
> - **0.70 (2026-10-14)** — **Import format normalization** (§23.57): new
>   analyzer step `convert_format` - raw ADTS AAC always repacked to M4A,
>   lossless audio transcoded to MP3 320 kbps CBR (setting, default on,
>   original not kept), decision by codec; tags from every format via an
>   ffprobe fill pass; `cc_files.source_md5` (migration 0066) for the
>   duplicate check; `convert_lossless` command for files already in the
>   library; import folder moves failed files to `_failed` instead of
>   deleting them, one extension list for every import path (§23.12
>   addendum); review fixes: original deleted only after filing, encoder
>   cut to 64, analyzer heartbeat 1800 s, migration lock timeout.
> - **0.69.1 (2026-10-14)** — **Import/Export smart block rules**
>   (§23.56 addendum): group semantics as the query applies them (same
>   field in one group = OR, the rest AND), relative dates as number +
>   `unit`, absolute dates in the user timezone, the editor's rule checks
>   in the preview, one transaction per block.
> - **0.69 (2026-10-13)** — **Settings -> Import/Export** (§23.56): calendar
>   objects as CSV/JSON bundle or single files, preview step, dependency
>   order, shows through the New-Show forms, own ZIP reader/writer.
> - **0.68 (2026-10-08)** — **Playout history survives deleted tracks**
>   (§23.55): `cc_playout_history.file_id` ON DELETE SET NULL (migration
>   0065) and the file fields snapshotted into the row's metadata.
> - **0.67 (2026-10-06)** — **Remaining time laid out** (§23.54):
>   `time_filled` = show start to the end of the last row; the show
>   builder picks a "time remaining" smart block against the laid-out
>   budget between its neighbours (picker shared with the autoloading
>   build); "duration in time" blocks fill their duration on air.
> - **0.66 (2026-10-06)** — **Login brute-force brake** (§23.53): fixed
>   windows per address and per user name in the legacy login (429 +
>   Retry-After), reject throttle per address in the DJ harbor auth.
> - **0.65 (2026-10-04)** — **Go-live stage 1: internal URL, listener
>   stream through Apache, TLS host as repo files** (§23.52):
>   `general.internal_url` splits the inside address from `public_url`,
>   outputs on the local Icecast are published as `/stream/<mount>`,
>   Apache includes under `infra/apache/`, Django host/CSRF/proxy
>   settings.
> - **0.64 (2026-10-03)** — **Short jingles, part two** (§23.51):
>   the held-back row is queued when the jingle starts; a refresh in the
>   row's start second no longer catches it up a second time nor tears
>   the ending predecessor down.
> - **0.63 (2026-10-03)** — **Queue-ahead keeps an armed earlier row**
>   (§23.50): consecutive jingles shorter than the lead window were
>   swapped and doubled on air (2026-10-02 23:36).
> - **0.62 (2026-10-02)** — **Per-line-in input gain** (§23.49):
>   `rastatime_linein.input_gain_db` (−20…+20 dB), applied by an
>   `amplify` around the line-in arm (`var.set linein.gain`), pushed on
>   every path that puts a line-in on air.  Closes the deferred item of
>   §23.10.
> - **0.61 (2026-10-02)** — **Catch-up after a planned restart at a track
>   boundary** (§23.48): the track that follows enters its audio by the
>   time the restart took, so a file chain no longer inherits the delay
>   (17:20 test show: +3.9 s to its end).  §23.47 addendum: Stereo Tool
>   live since 17:20 (free version, default preset).
> - **0.60 (2026-10-02)** — **Output processing with Stereo Tool** (§23.47):
>   optional, off by default; `stereotool()` on the whole bus before the
>   outputs, settings in cc_pref, lockout fallback when the fresh
>   instance dies at start, preflight warning.
> - **0.59 (2026-10-01)** — **In-app user manual, RASTATIME-only help
>   menu** (§23.46): `ManualController` renders the repository's
>   Markdown manuals (EN/DE/FR/ES) with Parsedown inside the layout,
>   rewrites the relative links to `/manual/<lang>/<CHAPTER>`; the help
>   menu drops the LibreTime forum and points contribute / what's new at
>   the GitHub project.
> - **0.58 (2026-10-01)** — **Quiet tails play out** (§23.44 addendum):
>   the `old.db_level < -50.` shortcut of the transition function is gone;
>   it dropped a quietly ending track's whole buffered tail and shifted
>   the rest of the show 3 s ahead of its rows.
> - **0.57 (2026-10-01)** — **Exact row times in both directions**
>   (§23.44 addendum): a file after a live item, a live item after a
>   live item and the stop of a live item wait for the row's exact time.
> - **0.56 (2026-10-01)** — **Exact autoloading fill** (§23.19 addendum):
>   intro → outro (real) → autoloading against the laid-out remaining
>   time, strictly in order, never beyond the end; the trial insert,
>   the 5-s margin and the tail trims are gone; the overlap-aware
>   budget for "time remaining" smart blocks closes the gap the
>   crossfade layout opened since 2026-09-29.
> - **0.55 (2026-10-01)** — **Player follows the Stream Label; default
>   cover** (§23.22 addendum): with "Station - Show" the player names
>   the show and shows its image, never a track cover; a default cover
>   (Settings → Widgets → Player, 256 px PNG in cc_pref) closes the chain.
> - **0.54 (2026-09-30)** — **Show image as the fallback cover**
>   (§23.22 addendum): the Stream Player and Now Playing - Track show
>   the running show's image when the on-air item has no artwork
>   (webstream, line-in, cover-less track).
> - **0.53 (2026-09-30)** — **"No Fade during Crossover" as a track type
>   preset** (§23.44 addendum): cc_track_types.no_fade_crossfade
>   (migration 0063), inherited by tracks set to "As the track type"; the
>   playout resolves the effective flag from file + serializer field, no
>   row re-layout (the overlap is unchanged).
> - **0.52 (2026-09-30)** — **Cue points** (§23.45): detection from the
>   library (ffmpeg silencedetect in the legacy app), cue in / out kept
>   inside the file, changes copied into the rows of the upcoming shows
>   and laid out again.
> - **0.51 (2026-09-29)** — **Live item after a file track** (§23.44,
>   addendum): events carry the rows' exact times; a pre-warmed
>   webstream / line-in opens its gate when the file track's audio is
>   over, the stop of a file track lets it run out.
> - **0.50 (2026-09-29)** — **Crossfade per track type, "Exclude from
>   Crossover"** (§23.44): the overlap is decided per transition by one
>   pair rule shared by the row layout and the playout; rows are stored
>   with microseconds and started rows are never re-timed.
> - **0.49 (2026-09-29)** — **UI primary colour as a setting** (§23.43):
>   the hard-coded accent oranges are CSS custom properties fed from
>   Settings → General; PHP derives the shades and the text colours on
>   the accent; single-colour icon images become CSS masks.
> - **0.48 (2026-09-29)** — **Per-user table layouts** (§23.42): the
>   library and timeline layouts (column order and visibility, rows per
>   page, sort) are a per-user preference on the server again - the 1.9
>   state callbacks were dead on DataTables 1.13; the advanced search no
>   longer detours over the saved ColReorder map.  Same day: the state
>   load is synchronous (an async load broke the post-init layout), the
>   library's decorated cells are column renderers (ColReorder rewrites
>   cells from the data), sticky column headers.
> - **0.47 (2026-09-29)** — **Per-track gain on the queue** (§23.41): the
>   gain is applied in front of the crossfade; a bus-level
>   `amplify(override=...)` kept the first track's gain across
>   crossfade transitions (no track marks).  True-peak cap for boosts only.
> - **0.46 (2026-09-28)** — **Loudness Normalization, EBU R128 stage 1**
>   (§23.41): per-file R128 measurement in the analyzer (ebur128), a
>   three-way mode with target loudness and true-peak ceiling in Settings
>   → Streams, gain = target − loudness in the playout, a bus limiter in
>   R128 mode, a re-measurement job for the existing library.
> - **0.45 (2026-09-28)** — **Catch-up at the offset, re-timed running
>   rows** (§23.40): the catch-up enters an in-progress track at its
>   offset; a schedule item's identity is row id + medium (no start), a
>   re-timed running row is rebound instead of restarted, one moved into
>   the future stops and starts again at its new start.
> - **0.44 (2026-09-28)** — **Crossfade metadata** (§23.37): `add()` forwards
>   only the first source's metadata and `cross` replays the ending
>   track's metadata on its tail; the new track now leads every `add`
>   shape and the tail carries no metadata (stream title and Live Text
>   lagged one track).  Patch bump: rendering detail, no new component.
> - **0.43 (2026-09-28)** — **Live Text Info** (§23.39): the "now playing"
>   line as a text file, built by Liquidsoap (`label_for` with its own
>   format, POSTed to `/live-text`), written by the playout into the
>   public web folder, an optional file and an FTP/FTPS/SFTP server; the
>   Stream Label fallback for live sources without metadata is
>   "Station name - Show name" in every format.
> - **0.42 (2026-09-28)** — **TuneIn now-playing from the playout**
>   (§23.38): `TuneInPusher` sends title/artist at every track start,
>   the show name for live inputs and a keep-alive every refresh; the
>   legacy notify push and the Pypo keep-alive are retired.
> - **0.41 (2026-09-28)** — **DJ hand-over fade** (§23.20 transitions):
>   Settings → Streams "Switch Transition Fade" shapes the DJ arms of the
>   bus switch (`bus_dj`: DJ at once, programme fades out under it) and
>   the hand-back (programme arms use `bus_dj` when the outgoing source
>   is a DJ); the field had no effect before.
> - **0.40 (2026-09-27)** — **Show-boundary crossfade** (§23.37): two
>   operator values (track crossfade = real crossfade inside a show,
>   show crossfade = old show fades out while the new show's first
>   track starts at full level; the show value also shapes every input
>   switch), a per-track "No Fade during Crossover" flag (migrations
>   0059/0060: the flagged track keeps the overlap but is not faded),
>   `cross()` around the request queue with a shape variable set by the
>   playout, queue-ahead pushes; the old skip-then-push order (a butt
>   splice in practice) is gone.
> - **0.39 (2026-09-17)** — **Backup stage 3: automatic backups**
>   (§23.35 addendum): a once-registered Windows scheduled task runs
>   `manage.py backup_auto` daily; the command checks due-ness from
>   the UI settings (every N days), reuses the BackupJob and prunes
>   ZIPs past the retention (newest survives).  Slim restore hint on
>   the page; still no scheduler in the code.
> - **0.38 (2026-09-17)** — **Import from FTP server** (§23.36): a
>   second import source; a PHP task fetches audio from an
>   FTP/FTPS/SFTP server into the local Import Folder (mailbox
>   semantics, remote quiet rule), the existing import chain does the
>   rest.
> - **0.37 (2026-09-17)** — **Backup stage 2: media mirror** (§23.35
>   addendum): opt-in robocopy /MIR of the library into
>   `<backup folder>/media`, incremental with purge, verified
>   file-by-file after every run, cancellable and resumable; job
>   phases database → media → verifying with progress in the state.
> - **0.36 (2026-09-16)** — **Manual backup via the UI** (§23.35):
>   Settings → Backup writes one self-contained ZIP (pg_dump custom
>   format streamed into the archive + every config file + manifest)
>   per run into an operator-chosen folder; job state in cc_pref with
>   PID/heartbeat, download proxied through PHP, restore stays the
>   documented offline procedure.
> - **0.35 (2026-09-16)** — **Rendered settings applied by the playout**
>   (§23.34): a fingerprint of the settings baked into `rastatime.liq`
>   (24/7 recording, Main Output, crossfade, stream outputs) is compared
>   every refresh; a change re-renders and restarts LIQUIDSOAP through the
>   planned-restart path (quiet moment or track boundary).
> - **0.34 (2026-09-16)** — **Storage location as a setting** (§23.33):
>   `local_storage_folder` overrides `storage.path`; PHP, API and playout
>   resolve it at run time; a copy → verify → switch job behind Settings →
>   Local Machine moves the library without restarts or database changes.
> - **0.33 (2026-09-16)** — **Media library layout** (§23.32): no
>   `imported/<owner-id>/` level, every stored path root-relative
>   (`cc_files.filepath`/`artwork`, `cc_show.image_path`, the auto-dj
>   logo preference); one-time `storage_flatten` command.  Stage 1 of
>   the operator-selectable storage location.
> - **0.32 (2026-09-15)** — **Scheduler poll fallback removed** (§23.31):
>   the webstream watchdog has one home, the frame counter inside
>   Liquidsoap; the PLAYOUT telnet poll, its machine setting
>   `RASTATIME_WEBSTREAM_WATCHDOG` and the "older render loaded" stop-gap
>   are gone after a quiet week.
> - **0.31 (2026-09-14)** — **Main Output kept open** (§23.30): the local
>   `output.portaudio` never stops (`mksafe` behind the bridge,
>   `fallible=false`), so a bridge underrun no longer re-opens the device
>   with the stale PortAudio device list (crashes, silent wrong device); the
>   bridge is `buffer.adaptative` (drift compensation, switchable).
> - **0.30 (2026-09-13)** — **Stream metadata** (§23.29): the Stream
>   Label, the Off Air Metadata text and the show on air reach the
>   listeners.  The label is written into the packet on the bus
>   (`metadata.map`), the silence fallback announces itself, the live
>   arms insert the show name on the transition source; PLAYOUT pushes
>   the Settings values over telnet on change.
> - **0.29 (2026-09-10)** — **Legacy mpv engine removed** (§23.28).
>   Liquidsoap is the only playout engine; `RASTATIME_PLAYOUT_ENGINE`
>   accepts only `liquidsoap`.  The DJ kick goes to the harbor over
>   telnet (`master_dj.stop` / `show_dj.stop`) instead of the Icecast
>   admin `killsource`; the line-in capture restart callback and the
>   webstream resume re-arm the Liquidsoap sources instead of pushing
>   URLs into the request queue.
> - **0.28 (2026-09-10)** — **DJ logins checked against the UI**
>   (§23.27, addendum 2026-09-10).  The harbors' `auth` callback asks
>   PLAYOUT (`/dj-auth`), PLAYOUT asks the legacy
>   `check-live-stream-auth` (Master Source credentials, the running
>   show's Live Stream Input or registered hosts); the static harbor
>   password is only the fallback while PLAYOUT is unreachable.  Harbor
>   ports and mounts come from `stream.inputs`, i.e. what Settings →
>   Streams shows.
> - **0.27 (2026-09-09)** — **Event-driven source switcher** (§23.3 note,
>   §23.27 addendum 2026-09-09 b).  `input.harbor` reports DJ connects
>   and disconnects to PLAYOUT's listener (`on_connect`/`on_disconnect`
>   → `http.post`); PLAYOUT verifies once per event and every 120 s
>   instead of polling telnet every 5 s — the ~150 MB/h idle leak goes
>   with the poll.  An older render without the callbacks is detected
>   (`rastatime.source_events`) and polled as before.
> - **0.26 (2026-09-09)** — **Planned LIQUIDSOAP restart for a 24/7
>   programme** (§23.27, addendum 2026-09-09).  Triggers: window, every
>   N days by process age, soft memory limit in the window, hard limit
>   any time; execution in a quiet moment or else between two file
>   tracks.  A standby Liquidsoap (`standby.liq`, rendered by PLAYOUT)
>   feeds Icecast fallback mounts so listeners are moved, not
>   disconnected, while the main instance restarts.
> - **0.25 (2026-09-08)** — **A fresh `input.http` per webstream slot**
>   (§23.27, addendum 2026-09-08).  A reused `input.http` reconnects
>   through one Duppy async task whose pipe wake-up is unreliable on
>   the Windows build under normal load (starts hung 20–110 s in four
>   of five production-like replica runs; Phase D 2026-09-08 lost a
>   slot).  The bus arm is now a `source.dynamic`; every
>   `webstream.start` opens a new input with its own bridge, the
>   watchdog recovers the same way, and the stale-bridge remnant at
>   slot start is gone with it.  PLAYOUT's telnet contract is unchanged.
> - **0.24 (2026-09-07)** — **Webstream watchdog moves into Liquidsoap**
>   (§23.27, addendum 2026-09-07 evening).  The 2026-09-06 scheduler
>   poll cost ~87 KB of leaked memory per telnet command on the Windows
>   build; a frame counter on `bus.on_frame` inside the engine does the
>   same check for free (measured flat over 15 min).  PLAYOUT keeps the
>   poll as an opt-in fallback and as a stop-gap while an older render
>   is still loaded.
> - **0.23 (2026-09-07)** — **Nightly-restart hardening** (§23.27,
>   addendum 2026-09-07).  Both nightly restarts so far crash-looped
>   LIQUIDSOAP until the morning: PortAudio's device list is built once
>   per process, the display's HD-Audio endpoint was gone at 04:01, and
>   the stale index opened the wrong device.  Now: re-enumeration before
>   every resolution, automatic restarts only for a by-name render,
>   `nssm restart` verified by observation plus a stays-up check, and
>   the `liquidsoap_unavailable` preflight warning.
> - **0.22 (2026-09-05)** — **Liquidsoap process hygiene on Windows**
>   (§23.27).  The savonet Windows build leaks ~5 KB per `Unix.select`;
>   the scheduled queue becomes a *synchronous* `request.queue` copy
>   (no Duppy retry poller), the Main Output is rendered by exact
>   PortAudio **name** instead of index (indices drift after boot),
>   PLAYOUT restarts LIQUIDSOAP itself inside the boot window and once
>   a night in a quiet window, and the preflight watches the process
>   memory and the Main Output audio session.  `sync="auto"` on the
>   monitor clock ends the "Latency is too high" spam.
> - **0.21 (2026-09-04)** — **Seamless input switching** (§23.26).  The
>   Liquidsoap bus switch gains per-source **gates** (`webstream_live`,
>   `linein_live`, interactive bools ANDed into the predicates) and
>   **transition functions**: a crossfade of the house duration, or
>   "ducking" when that duration is 0.  The house duration is now the
>   Settings → General "Default Crossfade Duration" (cc_pref), read at
>   render time; the env var is a fallback.  The playout **pre-warms**
>   line-ins and webstreams 10 s before their slot behind a closed gate
>   and opens the gate at the slot start; at the slot end it closes the
>   gate and stops the source only after the transition has drained,
>   so a line-in's buffered tail (~2 s of the presenter's last words)
>   is heard under the successor instead of being cut.  Same-day
>   groundwork: every scheduled line-in on the MME feeder (dshow only
>   as a legacy fallback), `format="mp3"` on the capture source (FFmpeg
>   autodetection cost ~5 s of latency), successor-side release of
>   line-in/webstream predecessors, identity-based catch-up.
> - **0.20 (2026-09-03)** — The **Main Output** setting now actually
>   drives the Liquidsoap local monitor.  Until now the value was
>   stored and pushed to playout but discarded by a no-op
>   (`LiquidsoapPlayoutEngine.set_audio_device`), and
>   `output.portaudio` rendered without a device argument, so the
>   monitor always followed the Windows default endpoint.  New module
>   `rastatime_playout/engine/portaudio_output.py` maps the Windows
>   endpoint to a PortAudio index which is rendered as `device_id=`
>   into rastatime.liq at playout start.  The mapping **probes** host
>   APIs rather than assuming one, using PortAudio's BLOCKING api (what
>   Liquidsoap uses; a callback-mode probe once approved WDM-KS and
>   crashed Liquidsoap at device-open).  Measured: a USB headset opens
>   via MME; the Tascam US-16x08 opens via WASAPI — but only once its
>   Windows shared-mode format matches Liquidsoap's 44.1 kHz (at the
>   factory 48 kHz it refused every host API and looked dead).  Order
>   is WASAPI → MME → DirectSound → WDM-KS, with an OS-default
>   fallback and a targeted "set the endpoint format to 44100 Hz" hint
>   when a candidate rejects the sample rate.  Because the device is
>   baked in at render time, applying a change needs PLAYOUT then
>   LIQUIDSOAP restarted — exposed as a deliberate, confirmed
>   "Apply now" button (`preference/restart-audio-chain`) rather than
>   an implicit restart on Save, and kept in the authenticated legacy
>   PHP layer because the Django API binds 0.0.0.0 without auth.
>   Side finding: one interface can serve output (WASAPI shared) and
>   line-in capture (MME) simultaneously, with other applications
>   coexisting (refuting the earlier "full duplex only via ASIO"
>   note); output-to-input coupling measures ~45-65 dB down — no
>   feedback risk.
> - **0.19 (2026-08-31)** — Line-In channel selection on multichannel
>   interfaces (Sections 13.3-13.5 follow-up).  A line-in now selects
>   WHICH input channels of its device it captures (`channel_mapping`,
>   a stereo pair or one mono channel — the field existed through
>   DB/domain/API/UI but was never applied by any capture layer), so a
>   16-input interface (Tascam US-16x08) can serve one studio per
>   pair.  Plain `(0, 1)` keeps the proven paths untouched: direct
>   `input.ffmpeg(format="dshow")` in Liquidsoap mode, dshow
>   FfmpegLineinCapture on the legacy path.  Any other mapping routes
>   through a new `linein_feeder` subprocess (sounddevice/**MME** —
>   measured: WASAPI shared is capped at the endpoint's 2-ch mix
>   format, WASAPI exclusive is rejected, DirectSound delivers
>   silence, WDM-KS lacks blocking reads, while MME delivers all 16
>   REAL channels, verified by per-lane bit-comparison) piping s16le
>   stereo into FfmpegLineinCapture's ffmpeg (`-f s16le -i pipe:0`,
>   shutdown via feeder-EOF instead of 'q'), which pushes
>   /linein-capture as before; in Liquidsoap mode a second fixed-URL
>   `input.http(id="linein_http")` source (the original Phase-F
>   pattern, kept alongside Phase-F-2) consumes that mount, folded
>   with the dshow source into the single `linein` switch arm via
>   `fallback`.  Same-device transitions now also compare the
>   mapping (two studios on one card must bounce);
>   the line-in resume path re-arms the Liquidsoap sources instead of
>   pushing a capture URL through the request queue (pre-F-2 leftover).
>   UI: the free-text "0,1" field became a picker fed by the device's
>   channel count ("Stereo 1/2" … "Mono N"); domain now rejects
>   mappings longer than 2.  New runtime dependency `sounddevice`
>   (bundled PortAudio, pip-only).  Minor-bump: additive sources +
>   subprocess, no schema change (column already existed).
> - **0.18 (2026-06-16)** — Traffic Alerts (Section 23.25).  Short-notice
>   traffic MP3s air within a ~10-min SLA with no change to the Python
>   playout path.  An operator designates ONE smart block as the source
>   (Settings, `cc_pref` `traffic_alert_block_id`); a show carrying that
>   block in its autoload dramaturgy is filled INCREMENTALLY like a request
>   show (reusing the Mid-Show R1 engine), so a traffic slot picks up alerts
>   imported WHILE the show is already on air — no insert-after-current and
>   no following-item shift.  Each slot draws the oldest not-yet-scheduled
>   alert (FIFO by `utime`, no random fallback, no double-airing).  The SLA
>   is held by dramaturgy density (operator decision B); an active
>   deadline-skip is deferred to the backlog with a precondition.
> - **0.17 (2026-06-16)** — Mid-Show Song Requests / incremental fill
>   (Section 23.23 update).  A request show now resolves its dramaturgy
>   INCREMENTALLY across the 2-min polls, only up to
>   `RASTATIME_REQUEST_FILL_AHEAD_SECONDS` (default 300 s) ahead of the
>   play head, instead of one-pass at T-lead.  A "use requests" block
>   later in the dramaturgy is resolved only when its slot is about to
>   play, so it draws requests submitted WHILE the show is on air — they
>   air in the same show.  A persistent per-instance position cursor
>   `cc_show_instances.autoplaylist_cursor` (legacy migration 0057, raw
>   SQL) carries fill progress across polls; once the dramaturgy is done
>   the trailing time-remaining block is filled completely, bounding the
>   dead-air window to the short dramaturgy.  No playout change (pypo
>   picks the mid-show append up at start-time).  Minor-bump for the new
>   per-show fill behaviour + the additive schema column.
> - **0.16 (2026-06-15)** — Delayed Show Start (Section 23.24).  An
>   opt-in `cc_show.allow_delayed_start` boolean (legacy migration
>   0056, no Propel accessor — raw-SQL read/write like the
>   song-request columns) lets a show begin later than its slot when
>   the preceding show overran, instead of trimming that show.  A
>   background `ShowShiftTask` (TaskManager, 2 min poll, 15 min lead)
>   extends the overbooking show's end to its content end (so it airs
>   in full with NO change to the Python playout path), slides the next
>   opted-in show's START to that point while keeping its END fixed
>   (items move with it, last track clamped = accepted cut-off),
>   cascades across consecutive opted-in shows — clearing
>   completely-overrun ones to "skipped" empty slots — and stops at the
>   first un-ticked anchor, which always begins on time.  Forward-only
>   by operator decision (no original-slot column / migration);
>   idempotent via whole-second deltas + a `modified_instance` trigger
>   filter.  Minor-bump for the new per-show scheduling behaviour + the
>   additive schema column; no new public/external surface, otherwise
>   additive.
> - **0.15 (2026-06-08)** — Song Requests (Section 23.23).  Listeners
>   request tracks from a public embed widget; the tracks air
>   automatically inside a "request show" — any autoloading-playlist
>   show whose playlist contains a "Use requests" smart block (an
>   IMPLICIT marker, no per-show flag, avoiding ~47 Propel touchpoints
>   a `cc_show` column would have cost).  New Django-managed table
>   `rastatime_song_request` plus a `cc_files` aggregate cache
>   (`requested` / `requested_at` / `request_count` / `requestable`,
>   legacy migration 0055).  Public intake `/api/v2/song-requests`
>   (search + submit, no auth, rate-limited + de-duped, salted-IP
>   hash only).  The in-show fill walks the autoload playlist POSITION
>   BY POSITION (Option C-onepass) so several "Use requests" blocks
>   each draw a *different* request, with a random catalogue fallback
>   for empty slots and a trailing time-remaining block for the rest;
>   `RequestShowFillTask` (2 min poll, 8 min lead).  Lifecycle tasks
>   `RequestPlayedTask` (schedule-based, no playout hook) +
>   `RequestExpiryTask` (8 h TTL).  Minor-bump for the new public
>   surface (widget + 2 API endpoints + new table); the rest is
>   additive (one smart-block criterion, scheduler reuse, no schema
>   change beyond the additive cache columns + new table).
> - **0.14 (2026-05-22)** — Public Now-Playing Embed Widgets
>   (Section 23.22).  Two new public iframe widgets
>   (`/embed/now-playing-show`, `/embed/now-playing-track`)
>   for external station homepages.  Configurable HTTP
>   cache TTL (10–3600 s, default 60).  No auth required
>   — payload is intentionally limited to what a listener
>   would see in the player anyway.  Vanilla-JS in-iframe
>   client with per-second countdown + early re-poll on
>   item end-time crossing.
> - **0.13 (2026-05-21)** — Smart Block "Exclude tracks played
>   lately" filter (Section 23.21).  Third pool-restriction
>   toggle in the Advanced section of the Smart Block dialog;
>   excludes tracks whose `cc_files.lptime` is newer than the
>   operator-set hours window (1..8760 h).  Never-played
>   tracks are included.  No schema change — two new
>   `cc_block_criteria` rows.
> - **0.12 (2026-05-21)** — Auto DJ feature (Section 23.20).
>   New `Application_Service_AutoDjService` with two passes that
>   bookend the existing per-show autoplaylist build loop in
>   `AutoPlaylistManager`: a pre-pass auto-creates a single
>   non-repeating show in the next 1 h calendar gap (≥ 60 s,
>   ≤ 12 h, with `has_autoplaylist = true` so the same poll
>   cycle fills it), and an opt-in fill-pass appends the
>   Auto-DJ playlist to upcoming instances whose unscheduled
>   tail is > 5 s.  Settings page under
>   Settings → Auto DJ persists five `cc_pref` keys; logo
>   upload re-uses the show-image MIME-validation pattern.
>   Programmatic show creation uses the existing
>   `ShowService::addUpdateShow()` under a `Zend_Auth` admin-
>   context swap because that service hard-rejects non-Admin/PM
>   callers.  Minor-bump because of new public surface
>   (`AutoDjService` + 5 `Preference` getters/setters +
>   2 new controller actions); otherwise additive only.  No
>   schema change.
> - **0.11.1 (2026-05-20)** — Autoloading Playlist outro-reserve
>   fix (Section 23.19).  Adds a new scheduler-side
>   `setReservedSeconds()` hook and an optional `$reservedSecs`
>   third parameter to `ShowInstance::addPlaylistToShow()` so the
>   auto-build path can pre-reserve the outro playlist's length
>   *before* expanding any time-remaining smart blocks in the
>   autoplaylist.  Existing callers are unaffected (default
>   reserve = 0 = upstream behaviour).  Pure backend; no UI
>   change, no schema change, no API change.  Patch-bump.
> - **0.11 (2026-05-19)** — Line-In entries in Playlists
>   (Section 23.18, migration 0054).  Adds
>   `cc_playlistcontents.linein_id INTEGER` and a new `type = 3`
>   discriminator so the Library's Line-In rows can be dropped into
>   a Playlist alongside Tracks / Webstreams / Smart Blocks.  When
>   such a Playlist is later scheduled into a Show, the Scheduler's
>   `type === 'playlist'` branch maps playlist-type 3 → schedule-
>   type 2, producing the same `cc_schedule` row a direct
>   Show-Line-In would have produced (Section 23.A linein-in-show
>   flow, migration 0047).  Minor-bump because of the new table
>   column; otherwise additive only.
> - **0.10.2 (2026-05-19)** — Webstream "Default Length" field now
>   accepts an optional trailing seconds component (`01h 05m 05s`)
>   to match the Line-Input dialog's granularity (Section 23.17).
>   Backwards-compatible — the pre-existing `01h 05m` form still
>   validates.  Single-file patch (`Application_Model_Webstream`);
>   no schema change (the DB column is already a Postgres `interval`),
>   no API change.  A larger refactor unifying the three independent
>   duration parsers (Webstream, Line-In, Smart Block) into a shared
>   helper was considered and deferred — recorded as future work.
>   Patch-bump.
> - **0.10.1 (2026-05-19)** — Show-Templates follow-up fixes
>   (Section 23.16): the Apply path is now click-trigger-free
>   (jQuery 1.8.3's default-action simulation on checkbox click was
>   inverting the Repeats / Linked state on every Apply), and a
>   single `syncDependentVisibility(form)` pass at the end of
>   `applyShowTemplate()` recomputes every collapsible section from
>   the post-write checkbox state.  Apply + Save-as-Template buttons
>   now explicitly `preventDefault + stopPropagation` so they cannot
>   submit the surrounding `<form id="add-show-form">` and block the
>   next Add-this-Show click.  Template UI rendered in New Show and
>   Edit Show; deliberately suppressed in Edit Instance (re-stamping
>   one occurrence of a repeating show would either silently
>   propagate to siblings or have no effect — both confusing).
>   Patch-bump (no schema changes, no new endpoints).
> - **0.10 (2026-05-19)** — Show-Templates feature (Section 23.16).
>   New table `cc_show_template` (migration 0053) stores reusable
>   show configurations as JSON snapshots; the Calendar's New-Show
>   dialog gains "Load Template" / "Save as Template" controls, and
>   Settings → "Show Templates" lists / renames / deletes existing
>   templates.  One-way stamp model (template-edit does not propagate
>   to existing shows), station-wide scope, hosts stored as login
>   strings (graceful degradation when a user is removed), live-
>   stream passwords excluded from the snapshot.  Minor-bump
>   because of the new table; otherwise additive only.
> - **0.9.2 (2026-05-18)** — Documented a future-work item
>   (Section 23.15) capturing the operator's 2026-05-18 evaluation of
>   exposing RASTATIME to the public Internet over HTTPS: three
>   tunneling/proxy options (direct Apache HTTPS + port-forwarding;
>   Cloudflare Tunnel; external VPS with Caddy), the RASTATIME-side
>   changes that every option entails (public_url, Mixed-Content for
>   Icecast streams, login hardening, cookie/session domain), and an
>   estimated setup-time + annual cost for each.  Decision: deferred
>   — operator wants to keep RASTATIME LAN-only for now.  Pure docs
>   change; no code touched.
> - **0.9.1 (2026-05-17)** — Documented a future-work item (Section
>   23.14): every source switch in the current architecture restarts
>   all three FFmpeg streamers from scratch, leaving the
>   `/rastatime` Icecast mountpoint sourceless for ~2-4 s.  Listeners
>   are forced to reconnect.  Bugfix-only otherwise (recorder
>   reconnect_at_eof / reconnect_on_network_error for surviving the
>   gap; recorder post-roll for full-length files; UTC→local-time
>   filename; faster dashboard polling).
> - **0.9 (2026-05-17)** — Record-per-Show feature: shows flagged
>   `cc_show.record = true` produce a single MP3 of the on-air output
>   to `<folder>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM-SS> - <show-name>.mp3`.
>   Implementation taps the first configured Icecast output mountpoint
>   with FFmpeg `-c copy` (1–2 % CPU on i3-1315U, no re-encode), so
>   recording quality matches what listeners actually hear AND source
>   switches (file track → web stream → line-in → master) are picked
>   up automatically without scheduler-side coordination.  Two new
>   event types (`SHOW_RECORD_START` / `SHOW_RECORD_END`) keep the
>   recorder lifecycle independent from the per-source event chain.
>   See **Section 23.13**.
> - **0.8 (2026-05-16)** — Local Import Folder feature (drop-folder
>   semantics): operator configures a single absolute path under
>   Settings -> Local Machine (renamed from "Soundcard"); a 5-minute
>   TaskManager scan plus a manual "Scan Now" button walk the folder
>   and hand every audio file to the standard
>   `CcFiles::createAndImport` pipeline (organize -> analyzer ->
>   cc_files); source files are deleted after each attempt,
>   successful or failed.  Reuses existing infrastructure end-to-end
>   (no new analyzer, no new storage, no schema change).  See
>   **Section 23.12**.
> - **0.7 (2026-05-16)** — Track Expiry + Podcast Auto-Expiry feature,
>   plus a shared per-track pruner.  Operators can attach an expiry
>   date to any file (via ID3 TXXX:Expiry tag, manual edit, or
>   per-podcast auto-expiry), and an hourly TaskManager job marks
>   expired tracks `cc_files.disabled = true`.  Disabled tracks stay
>   visible in the Library and in already-built Smartblocks (so
>   scheduled shows keep playing them) but are excluded from NEW
>   Smartblock evaluations.  Per-podcast auto-expiry takes precedence
>   over ID3 tags (subscribers own retention, not publishers).  See
>   **Section 23.11**.
> - **0.6 (2026-05-16)** — Per-webstream input-gain feature, plus a
>   generalisation of the playout engine's gain parameter.  New column
>   `cc_webstream.input_gain_db` (default 0, range -20..+20) is applied
>   by the FFmpeg streamer and mpv local monitor as a `-af volume=<dB>dB`
>   filter for the lifetime of the webstream event.  The existing
>   `replay_gain_db` parameter on `PlayoutEngine.play()` /
>   `FfmpegStreamer.start()` / `PlayoutScheduler._start_streamers()`
>   was renamed to `gain_db`: same plumbing, but the value's source
>   now depends on event type (file = ReplayGain sum, webstream =
>   `input_gain_db`, live sources = None).  See **Section 23.10**.
> - **0.5 (2026-05-15)** — Settings → General audit: removed the phantom
>   "Feature Previews" radio (a `cc_pref` key with no consumer); reduced
>   the language dropdown from 22 to 4 maintained locales (`en_US`,
>   `de_DE`, `fr_FR`, `es_ES`); added a Windows-native `.po → .mo` build
>   pipeline (`infra/scripts/maintenance/build-locales.ps1` driven by
>   mlocati's standalone gettext binary) so translations actually take
>   effect — upstream LibreTime never shipped compiled `.mo` files on
>   this branch, leaving every locale silently English at runtime.
>   Activating the pipeline immediately uncovered three latent upstream
>   bugs (PreferenceController wrote only one of three locale surfaces;
>   `configureLocalization()` use-after-null silently emptied LANGUAGE;
>   `navigation.php` translated at Bootstrap time before
>   `configureLocalization()` ran) — all three fixed in the same
>   release.  See **Section 23.9**.
> - **0.4 (2026-05-15)** — ReplayGain wired end-to-end: the precomputed
>   per-track dB offset (``cc_files.replay_gain`` + global modifier)
>   is now actually applied by the mpv local-monitor and by every
>   FFmpeg streamer.  Previously the value was summed into
>   ``FileEvent.replay_gain`` by the scheduler but neither engine
>   consumed it; the UI looked functional but produced no audible
>   effect.  See **Section 23.8**.
> - **0.3 (2026-05-14)** — Phase B.4 follow-up: replaced the
>   Liquidsoap-dependent file-import playability check with an
>   FFmpeg-based decode-verify (closes the long-running silent gap
>   where RASTATIME imported files without playability validation);
>   removed the phantom "Auto Switch On / Off" UI from Live
>   Broadcasting preferences (their only consumer path was the now-
>   defunct Liquidsoap/Pypo dispatcher).  See **Sections 23.6 and 23.7**.
> - **0.2 (2026-05-14)** — Phase B.4 stabilisation: per-DJ source auth via
>   Icecast 2.4 `stream_auth`, direct-to-:8770 source-event wiring, internal
>   reconciliation watchdog against Icecast's actual mount list, live
>   on-air state read endpoint, and a friendly-name fallback layer for
>   Windows USB endpoint-GUID instability.  See **Section 23 — Phase B.4
>   Stabilisation Decisions** for the architectural rationale.
> - **0.1 (2026-04-23)** — initial draft.

---

## 1. Scope and Design Intent

RASTATIME is planned as a **functional fork of LibreTime**, not as a literal technical port of the current Linux deployment. The main goal is to preserve the **user-visible behavior and core radio automation feature set of LibreTime** while replacing Linux-bound runtime layers with components that run reliably on **Windows 11**.

This document is written in **English** on purpose:

- English is the canonical language for backend commands, identifiers, config keys, enums, API routes, logs, and internal architecture documentation.
- The frontend should be **English-first** as well.
- **German** is the only additional frontend language required in phase 1.

The target platform is a **Windows 11 studio machine**. RASTATIME should automatically start after reboot by running its required processes as Windows services via **NSSM** in the first implementation phase.

### 1.1 Functional Baseline

RASTATIME should copy the existing functional scope of LibreTime as far as feasible, including:

- schedule/calendar management
- show management
- playout and fallback behavior
- media library and playlists
- webstreams
- podcasts / ingestion
- history / logging / reports
- stream configuration
- user-visible operational workflows already known from LibreTime

### 1.2 Explicit Additional Features Beyond LibreTime

In addition to LibreTime compatibility, RASTATIME requires the following new Windows-focused capabilities:

1. **Line-In Sources**
   - Multiple local stereo line inputs from the Windows soundcard / audio interface
   - Dedicated **Line-In** menu entry
   - Add/edit dialog structurally similar to **Webstream**
   - Device/channel selection instead of URL entry

2. **Stereo Line-Out / Soundcard Routing**
   - Local playout must be routable to stereo outputs on the local soundcard
   - Under **Settings**, after **Streams**, add a new submenu:
     - **Settings**
       - Streams
       - **Soundcard**
   - The **Soundcard** submenu manages local input/output device selection

3. **Windows 11 Runtime**
   - No Linux-only service assumptions
   - Automatic service startup after reboot via **NSSM**
   - Windows-native install, update, and recovery workflow

### 1.3 Playout and Streaming Rule

RASTATIME must use **VLC / libVLC as the main playout engine**.

If **libVLC alone is not sufficient** for all required stream-ingress or stream-egress scenarios, **Icecast may be used as an auxiliary streaming layer** for:

- outgoing streams
- incoming network streams
- relay / mount based compatibility cases

However, even in that case:

> **libVLC remains the authoritative main playout engine.**

---

## 2. Source Basis and Design Inputs

This draft combines three kinds of source material:

### 2.1 User-Provided Internal Reference Documents

The previous STUDIO architecture documents are used here primarily as **style and structure references** for the desired output format and implementation breakdown:

- `STUDIO_ARCHITECTURE v2.1`
- `STUDIO_ARCHITECTURE v3.0`

These documents are especially useful for:
- chapter structure
- implementation sequencing
- configuration philosophy
- device settings concepts
- i18n conventions
- stepwise development planning

### 2.2 Primary External Product Sources

Primary product understanding should prefer the following sources in this order:

1. **LibreTime official docs**
2. **LibreTime official GitHub repository**
3. **LibreTime community forum**

Secondary context sources:

4. **AirTime documentation and forum archives**
5. existing AirTime/LibreTime widget discussions for calendar and now-playing behavior

### 2.3 Working Assumption

Where LibreTime and AirTime differ, **LibreTime is authoritative**.

AirTime material may be used only when:
- LibreTime documentation is incomplete,
- AirTime provides a more detailed explanation of inherited behavior,
- legacy widgets or feature semantics need historical clarification.

---

## 3. Feasibility Matrix: Porting the LibreTime / AirTime Stack to Windows 11

LibreTime today is operationally Linux-centric and assumes Linux paths, Linux service lifecycle, and Liquidsoap-centered audio/runtime structure. Therefore, RASTATIME should not be treated as a trivial 1:1 port.

The correct framing is:

- **Domain and feature fork:** yes
- **Runtime and deployment rewrite:** partially yes, and required

### 3.1 Component Feasibility Matrix

| Component | Current Role in LibreTime / AirTime | Windows 11 Feasibility | Target Strategy in RASTATIME | Decision |
|---|---|---:|---|---|
| **PostgreSQL** | Primary relational database | High | Keep | **Keep** |
| **RabbitMQ** | Broker / async infrastructure | High | Keep if still useful in the selected worker architecture | **Keep if beneficial** |
| **Django / Python app layer** | API, models, business logic, admin behavior | High | Keep and refactor where Linux assumptions exist | **Keep + Refactor** |
| **Legacy PHP layer** | Historical UI / migration / legacy features | Medium | Evaluate feature-by-feature; preserve only if still needed | **Selective keep / reduce** |
| **Liquidsoap** | Core playout, mixing, stream dispatch, inputs/outputs | Medium as software, but not aligned with project goal | Replace with libVLC-centered playout design | **Replace** |
| **libVLC / VLC** | New main playout engine | High | Introduce as primary playout core | **Adopt** |
| **Icecast** | Streaming server for public outputs and related workflows | High | Keep as optional auxiliary stream layer for ingress/egress | **Optional supporting component** |
| **Gunicorn** | UNIX-oriented app server | Low | Replace with Windows-suitable serving approach | **Replace** |
| **Celery** | Background workers / async task execution | Low for supported Windows usage | Replace with Windows-native background runner or alternative task layer | **Replace** |
| **nginx** | Reverse proxy / serving | Medium, but weak fit on Windows | Replace with a more Windows-appropriate serving model or simplify architecture | **Replace** |
| **Linux installer** | OS-level setup automation | Low | Replace completely with Windows installer / scripted bootstrap | **Replace** |
| **systemd / systemctl** | Service lifecycle and orchestration | Low | Replace completely with NSSM + Windows services | **Replace** |
| **Remote live inputs** | Network-based live contribution inputs | High at feature level | Re-implement via libVLC and/or Icecast-supporting stream ingress | **Keep functionally** |
| **Local soundcard output** | Hardware audio output | Partial in current LibreTime model | Expand into explicit Windows Soundcard module | **Replace / Extend** |
| **Multiple local line-ins** | Local hardware contribution inputs | Not present as first-class feature | New subsystem | **New** |

### 3.2 General Feasibility Conclusion

A Windows 11 fork is **feasible**, but not as a “compile and run” port.

The following areas are technically realistic to keep:

- core domain logic
- schedule/calendar semantics
- user workflows
- PostgreSQL
- much of the Python/Django layer
- optionally RabbitMQ
- optionally Icecast

The following areas must be re-architected:

- playout core
- audio I/O abstraction
- worker execution model
- Windows service lifecycle
- installer/bootstrap process
- soundcard input/output handling

Therefore the project should be positioned as:

> **A Windows-first functional fork of LibreTime with a new runtime substrate.**

---

## 4. Target Architecture and Replacement Strategy

### 4.1 Objective

RASTATIME should preserve LibreTime’s scheduling and operational behavior while replacing Linux-bound runtime layers with Windows-native or Windows-tolerant components.

The core design rule is:

> **Keep LibreTime behavior where possible. Replace Linux-bound execution layers where necessary. Extend only where Windows audio workflows require it.**

### 4.2 Architectural Principles

#### 4.2.1 Functional Fork, not Literal Port

RASTATIME is a **functional LibreTime fork**.

Target:
- preserve product behavior,
- preserve operator mental model,
- preserve workflows where sensible,

but do **not** preserve Linux implementation details merely for ideological parity.

#### 4.2.2 libVLC as Main Playout Engine

All primary playout actions must be controlled by **VLC / libVLC**:

- scheduled playout start
- scheduled playout stop
- queue control
- fallback/default playout
- current track state
- now-playing metadata
- local soundcard output routing
- playout event callbacks

If another component is introduced for streaming, it must not replace libVLC as the primary playout engine.

#### 4.2.3 Icecast as Optional Auxiliary Stream Layer

If libVLC does not provide sufficient reliability or flexibility for all stream ingress/egress scenarios, RASTATIME may use **Icecast** as an auxiliary component for:

- outgoing public streams
- outgoing relay/encoder mounts
- incoming remote live stream connections
- interoperability with legacy stream workflows

Icecast should be considered **secondary** to the main playout architecture.

#### 4.2.4 English-First System Language

Canonical language rules:

- backend code and commands: **English**
- config keys: **English**
- enum values: **English**
- API routes: **English**
- logs and architecture docs: **English**
- frontend default: **English**
- additional frontend language in phase 1: **German**

#### 4.2.5 Windows-First Runtime

The operating model assumes:

- Windows 11
- local studio deployment
- service start after reboot
- low-friction recovery after crashes
- no dependence on `systemctl`, Linux package managers, or Linux path conventions

### 4.3 Target Architecture Overview

```text
┌──────────────────────────────────────────────────────────────────────┐
│                        Windows 11 Studio PC                          │
│                                                                      │
│  ┌────────────────────────────────────────────────────────────────┐  │
│  │                    RASTATIME Core Platform                     │  │
│  │                                                                │  │
│  │  ┌────────────────────┐    ┌───────────────────────────────┐   │  │
│  │  │ Web UI             │    │ API / Scheduling / Domain     │   │  │
│  │  │ EN default, DE     │◄──►│ Logic                         │   │  │
│  │  └────────────────────┘    └───────────────────────────────┘   │  │
│  │                                      │                         │  │
│  │                                      ▼                         │  │
│  │                        ┌───────────────────────────────┐       │  │
│  │                        │ Background Runner / Jobs      │       │  │
│  │                        │ imports, generation, tasks    │       │  │
│  │                        └───────────────────────────────┘       │  │
│  │                                      │                         │  │
│  │            ┌────────────────┐        │        ┌─────────────┐ │  │
│  │            │ PostgreSQL     │◄───────┼───────►│ RabbitMQ    │ │  │
│  │            │ persistent     │                 │ optional    │ │  │
│  │            │ application DB │                 │ broker      │ │  │
│  │            └────────────────┘                 └─────────────┘ │  │
│  │                                      │                         │  │
│  │                                      ▼                         │  │
│  │                    ┌──────────────────────────────────────┐     │  │
│  │                    │ Main Playout Core                   │     │  │
│  │                    │ VLC / libVLC                        │     │  │
│  │                    │ - queue                             │     │  │
│  │                    │ - scheduled playback                │     │  │
│  │                    │ - fallback/default playout          │     │  │
│  │                    │ - track change events               │     │  │
│  │                    └──────────────────────────────────────┘     │  │
│  │                           │                    │                │  │
│  │                           ▼                    ▼                │  │
│  │             ┌──────────────────────┐   ┌────────────────────┐  │  │
│  │             │ Soundcard I/O Layer  │   │ Optional Stream    │  │  │
│  │             │ - line-out           │   │ Gateway            │  │  │
│  │             │ - line-in sources    │   │ Icecast            │  │  │
│  │             │ - device mapping     │   │ - outgoing mounts  │  │  │
│  │             └──────────────────────┘   │ - incoming mounts  │  │  │
│  │                                        └────────────────────┘  │  │
│  └────────────────────────────────────────────────────────────────┘  │
│                                                                      │
│      Automatic startup after reboot via NSSM / Windows services      │
└──────────────────────────────────────────────────────────────────────┘
```

### 4.4 Replacement Strategy by Layer

| Current Layer | RASTATIME Target | Strategy | Decision |
|---|---|---|---|
| Schedule/calendar domain | Preserve behavior | Reuse conceptually | **Keep** |
| Playout engine (Liquidsoap) | libVLC playout runtime | Full replacement | **Replace** |
| Remote stream inputs | libVLC and/or Icecast ingress layer | Re-implement | **Replace implementation, keep function** |
| Stream outputs | libVLC where sufficient, Icecast where needed | Hybrid strategy | **Adapt** |
| Hardware audio output | Windows Soundcard module | Replace and extend | **Replace / Extend** |
| Local audio inputs | New Line-In subsystem | New subsystem | **New** |
| Async workers | Windows-compatible background runner | Replace | **Replace** |
| Linux service management | NSSM-managed Windows services | Replace | **Replace** |
| Web/API layer | Django/Python application layer | Refactor | **Keep + Refactor** |
| DB layer | PostgreSQL | Preserve | **Keep** |

### 4.5 Stream Handling Strategy

#### 4.5.1 Local Playout

Local on-air playout is always driven by **libVLC**.

#### 4.5.2 Outgoing Streams

Use the following priority:

1. **Preferred**: libVLC-driven output when stable and operationally sufficient
2. **Fallback / compatibility**: Icecast when:
   - mount-based output is preferable,
   - relay/server metadata handling is better through Icecast,
   - multiple public outputs are required,
   - operational separation between playout and public delivery is desired

#### 4.5.3 Incoming Remote Streams

Use the following priority:

1. direct stream handling if feasible in the selected playout/ingress architecture
2. Icecast-based ingress if this is more stable or more compatible with existing contribution tools

#### 4.5.4 Local Hardware Inputs

Local line inputs are not modeled as URLs.  
They are modeled as **first-class local audio sources**.

This requires:

- a new **Line-In** menu
- add/edit dialogs similar to **Webstream**
- device/channel selection
- persistent metadata for each local line input source

### 4.6 Soundcard Architecture

#### 4.6.1 Menu Structure

Under **Settings**, add:

- Streams
- **Soundcard**

#### 4.6.2 Soundcard Responsibilities

The Soundcard area manages:

- main playout output device
- optional preview / secondary output
- local stereo input devices
- logical naming of line inputs
- channel/device mapping
- future input/output test tools

#### 4.6.3 Abstraction Rule

Business logic must not depend directly on Windows device strings or unstable driver names.

A dedicated **Soundcard abstraction layer** must isolate:

- device enumeration
- persistence of selected devices
- internal stable identifiers
- mapping from logical channels to physical hardware

**Stable-ID secondary identifier (added in 0.2):** the original assumption
that the WASAPI endpoint GUID is a permanently stable identifier turned out
to be wrong for USB-class audio devices.  Windows can reassign the endpoint
GUID across reboots, driver updates, or port re-enumerations even when the
same physical device is plugged in.  The Soundcard abstraction therefore
persists a **friendly-name fallback** alongside every stable-ID
(`device_name` in `rastatime_linein`, `main_output_name` /
`preview_output_name` in `rastatime_soundcard_settings`).  The resolver
`WindowsAudioDeviceManager.find_device_by_id_or_name()` tries the saved
stable-ID first and falls back to a case-insensitive friendly-name match,
restoring the routing without operator intervention.  See **Section 23.4**
for the full rationale.

---

## 5. Detailed Implementation Sequence
### Step-by-Step Conversion Plan

This section intentionally breaks the project into **small, low-risk tasks**.  
Each task should be implementable, reviewable, and testable in isolation.

### 5.1 General Rules for the Build Process

1. Prefer **small pull requests / small commits**.
2. Do not change domain logic and runtime architecture in the same task if avoidable.
3. Keep the system bootable/runnable after each completed milestone whenever possible.
4. Introduce **abstractions first**, then switch implementations behind them.
5. Add Windows-specific code through **new adapters**, not through scattered inline conditionals.
6. Treat all Linux-specific runtime assumptions as technical debt to be isolated early.
7. Preserve LibreTime feature semantics before optimizing.

---

## 6. Phase 0 — Project Preparation

### 6.1 Create Fork and Freeze Baseline
**Goal:** establish a reproducible starting point.

Tasks:
1. Fork the LibreTime repository.
2. Create a dedicated branch naming convention:
   - `main`
   - `windows-port`
   - feature branches per task
3. Tag the baseline import commit.
4. Write a short `FORK_NOTES.md` describing:
   - source version/tag
   - current upstream version
   - known reasons for the fork
   - Windows-first direction
5. Record which LibreTime modules exist at baseline:
   - API
   - worker
   - playout
   - analyzer
   - legacy
   - stream-related services
6. Add a top-level `docs/architecture/` folder.

**Deliverable:** reproducible fork baseline.

### 6.2 Create Architecture Guardrails
**Goal:** avoid uncontrolled rewrites.

Tasks:
1. Add `docs/architecture/decisions/`.
2. Create initial ADRs:
   - ADR-001: Windows-first target
   - ADR-002: libVLC main playout engine
   - ADR-003: Icecast auxiliary only
   - ADR-004: English-first identifiers and UI default
   - ADR-005: NSSM for first service strategy
3. Add a `RATIONALE.md` summarizing why the fork is not a direct Linux port.

**Deliverable:** architecture decision baseline.

---

## 7. Phase 1 — Inventory and Isolation

### 7.1 Inventory Linux-Coupled Code Paths
**Goal:** identify what must be replaced before implementing Windows runtime.

Tasks:
1. Search for:
   - `systemctl`
   - `/etc/`
   - `/var/`
   - `/srv/`
   - `nginx`
   - `gunicorn`
   - `celery`
   - `liquidsoap`
   - ALSA / OSS / PortAudio assumptions
2. Create a matrix:
   - file/module
   - Linux dependency type
   - keep/refactor/delete status
3. Classify each item:
   - **domain logic**
   - **runtime binding**
   - **deployment script**
   - **audio-specific**
   - **legacy UI**

**Deliverable:** Windows migration inventory.

### 7.2 Build Runtime Interfaces Before Replacing Implementations
**Goal:** decouple the system from concrete Linux components.

Create explicit interfaces / service boundaries for:
1. playout engine
2. stream ingress manager
3. stream egress manager
4. audio device manager
5. background task runner
6. service lifecycle / health reporting

**Deliverable:** interface layer committed without behavior change.

---

## 8. Phase 2 — Windows Development Bootstrap

### 8.1 Get the Existing Codebase Running in a Minimal Windows Dev Mode
**Goal:** create a non-production Windows dev baseline.

Tasks:
1. Run database layer on Windows.
2. Run core application server in dev mode.
3. Disable or stub unsupported runtime modules temporarily.
4. Document current blockers in `WINDOWS_DEV_STATUS.md`.

**Deliverable:** partial Windows dev startup, even with playout disabled.

### 8.2 Add Local Developer Bootstrap Scripts
**Goal:** one-command-ish setup for contributors.

Tasks:
1. Create PowerShell bootstrap scripts:
   - `scripts/dev/bootstrap.ps1`
   - `scripts/dev/run-api.ps1`
   - `scripts/dev/run-worker.ps1`
2. Add environment validation:
   - Python version
   - PostgreSQL presence
   - VLC/libVLC presence
   - optional RabbitMQ presence
3. Add readable failure messages.

**Deliverable:** repeatable Windows dev bootstrap.

---

## 9. Phase 3 — Playout Abstraction First

### 9.1 Introduce a Playout Engine Interface
**Goal:** stop direct coupling to Liquidsoap-style execution.

Define an internal interface such as:

- start
- stop
- pause
- load queue
- append queue items
- clear queue
- get state
- get current item
- get remaining duration
- register track change callbacks
- register error callbacks
- select output device

**Deliverable:** implementation-neutral playout contract.

### 9.2 Add a Temporary Null / Mock Playout Engine
**Goal:** enable the rest of the system to compile and run while libVLC work is ongoing.

Tasks:
1. Implement a no-audio mock engine.
2. Simulate:
   - state
   - current item
   - queue behavior
   - next-track events
3. Wire it behind a config flag.

**Deliverable:** safe scaffolding for integration work.

---

## 10. Phase 4 — libVLC Core Integration

### 10.1 Create the libVLC Adapter
**Goal:** introduce the real main playout engine.

Tasks:
1. Add libVLC binding dependency.
2. Implement `LibVlcPlayoutEngine`.
3. Support:
   - file playback
   - playlist/queue playback
   - track change callbacks
   - playback state retrieval
   - stop / pause / resume
4. Keep the first version intentionally minimal:
   - no advanced routing yet
   - no optional stream encoding yet

**Deliverable:** basic playout engine using libVLC.

### 10.2 Connect Scheduler to the New Engine
**Goal:** prove real scheduled playback works.

Tasks:
1. Route playout dispatch through the playout interface.
2. Map current scheduling actions to:
   - soft start
   - hard start
   - stop current
   - load next queue
3. Verify:
   - scheduled playback starts
   - track metadata updates
   - fallback playout can start after show content ends

**Deliverable:** scheduled playback works through libVLC.

### 10.3 Move “Current Track” and “Now Playing” to Engine Callbacks
**Goal:** replace old playout event assumptions.

Tasks:
1. Subscribe to libVLC events.
2. Feed:
   - now-playing data
   - history/logging
   - dashboard updates
3. Normalize track event payloads so the rest of the system is engine-agnostic.

**Deliverable:** playout status pipeline based on libVLC callbacks.

---

## 11. Phase 5 — Default Rotation and Queue Semantics

### 11.1 Recreate LibreTime-Compatible Fallback Behavior
**Goal:** preserve operator expectations around scheduled playout and fallback.

Tasks:
1. define queue priority rules
2. define scheduled show queue behavior
3. define fallback/default rotation behavior
4. document exact switching rules

**Deliverable:** written behavior contract.

### 11.2 Implement Queue Manager
**Goal:** centralize queue logic outside raw libVLC calls.

Tasks:
1. create queue manager module
2. distinguish:
   - active show queue
   - fallback/default queue
3. expose:
   - refill checks
   - queue-empty actions
   - show-end transitions
4. add unit tests

**Deliverable:** deterministic queue orchestration layer.

---

## 12. Phase 6 — Streaming Architecture

### 12.1 Build a Stream Capability Matrix
**Goal:** decide what libVLC can do directly and where Icecast is needed.

Tasks:
1. list all stream-related LibreTime use cases:
   - outgoing public streams
   - multiple output streams
   - incoming live contribution streams
   - metadata propagation
   - reconnect behavior
2. test each use case against libVLC capabilities
3. classify each:
   - supported directly by libVLC
   - better handled by Icecast
   - needs custom bridge logic

**Deliverable:** implementation decision matrix.

### 12.2 Implement Outgoing Stream Layer
**Goal:** keep public streaming capability.

Tasks:
1. define stream output model
2. implement first output path
3. choose runtime:
   - direct libVLC if sufficient
   - Icecast-backed if better
4. expose output status in system UI/API

**Deliverable:** one working outgoing stream path.

### 12.3 Implement Incoming Remote Stream Layer
**Goal:** preserve live contribution features.

Tasks:
1. define input source model for remote streams
2. decide per source type:
   - direct ingestion
   - Icecast mount based ingress
3. add authentication/config persistence where required
4. connect switching logic to playout runtime

**Deliverable:** one working remote live input path.

---

## 13. Phase 7 — Soundcard and Local Line-In/Line-Out

### 13.1 Create Device Enumeration Service
**Goal:** introduce stable Windows audio hardware discovery.

Tasks:
1. create audio device service
2. list:
   - output devices
   - input devices
   - channel counts
   - stable internal identifiers
3. expose API endpoint(s)
4. cache the normalized device list if needed

**Deliverable:** device enumeration API.

### 13.2 Add Soundcard Settings Submenu
**Goal:** provide operator-level hardware mapping.

Tasks:
1. add **Settings → Soundcard**
2. add fields for:
   - main output
   - preview output (optional)
   - line-in devices
3. persist selected devices
4. handle “device missing after reboot” gracefully

**Deliverable:** configurable soundcard UI and persistence.

### 13.3 Add Line-In Domain Model
**Goal:** represent local line inputs as proper system entities.

Suggested fields:
- id
- name
- device_id
- channel_mapping
- enabled
- description
- priority / switching metadata (if needed later)

**Deliverable:** local line-in model + persistence.

### 13.4 Add Line-In UI
**Goal:** match the requested UX.

Tasks:
1. add **Line-In** menu entry
2. create list view
3. create add/edit dialog similar to **Webstream**
4. replace URL input with:
   - device selection
   - channel mapping
   - logical name
5. add enable/disable support

**Deliverable:** Line-In UI feature.

### 13.5 Add Actual Local Input Routing
**Goal:** make local hardware inputs usable in runtime.

Tasks:
1. define how a line-in is activated
2. define source priority vs scheduled playout
3. define fade/switch behavior
4. integrate with the stream/pllout source selection model

**Deliverable:** one working local line-in path.

---

## 14. Phase 8 — Worker and Background Task Replacement

### 14.1 Isolate All Background Jobs
**Goal:** remove hard dependency on the current unsupported worker model.

Tasks:
1. list background jobs:
   - media scan
   - podcast checks
   - import tasks
   - scheduled generation
   - cleanup
   - push/export tasks
2. separate short jobs from long-running jobs
3. identify retry behavior needs

**Deliverable:** worker workload inventory.

### 14.2 Implement Windows-Compatible Background Runner
**Goal:** replace Celery-centric assumptions.

Tasks:
1. create a Windows-friendly job runner process/service
2. define:
   - job registry
   - retry rules
   - logging
   - status reporting
3. port jobs one by one
4. keep broker integration optional, not mandatory, unless clearly beneficial

**Deliverable:** background runner operating without Celery dependency.

---

## 15. Phase 9 — Web/API Runtime Simplification

### 15.1 Remove UNIX-Only Serving Assumptions
**Goal:** stop depending on gunicorn/nginx-specific deployment expectations.

Tasks:
1. remove gunicorn-only deployment assumptions from docs and scripts
2. define Windows-oriented web serving strategy
3. keep first production model simple:
   - application server
   - optional reverse proxy only if really needed
4. update health endpoints

**Deliverable:** Windows-oriented serving model.

### 15.2 Keep URLs, API Semantics, and User Behavior Stable
**Goal:** minimize migration shock.

Tasks:
1. preserve existing route semantics where practical
2. preserve response shape unless there is a clear reason to change it
3. add compatibility shims when helpful

**Deliverable:** stable integration surface.

---

## 16. Phase 10 — Data, Metadata, and History

### 16.1 Preserve Core Domain Schema First
**Goal:** avoid accidental feature regressions.

Tasks:
1. keep show/media/history-related schema compatible where possible
2. add only the new tables/entities that are required for:
   - line-ins
   - soundcard mappings
   - Windows runtime settings
3. avoid unnecessary schema churn

**Deliverable:** controlled schema evolution.

### 16.2 Rebind History Logging to New Runtime Events
**Goal:** replace playout history generation tied to old engine assumptions.

Tasks:
1. define normalized playback event record
2. map libVLC callbacks to history events
3. map stream/live-switch events to history where relevant
4. verify exports/reports still work

**Deliverable:** playout history restored on new runtime.

---

## 17. Phase 11 — Frontend Language and UX Consolidation

### 17.1 Normalize UI Language
**Goal:** make English the canonical system wording.

Tasks:
1. set frontend default locale to English
2. keep German as the only additional locale in phase 1
3. align terminology across UI, docs, and API references

**Deliverable:** English-first UI baseline.

### 17.2 Add New Menus Without Breaking Familiar LibreTime Navigation
**Goal:** preserve user orientation.

Add or revise:
- Line-In
- Settings → Soundcard

Do not casually rename existing LibreTime concepts unless there is a real clarity gain.

**Deliverable:** feature-complete phase-1 menu structure.

---

## 18. Phase 12 — Windows Service and Operations Layer

### 18.1 Define Service Split
**Goal:** decide which processes become separate Windows services.

Candidate services:
- web/API service
- background runner
- playout runtime
- optional stream gateway / Icecast service
- optional broker service

**Deliverable:** service topology definition.

### 18.2 Add NSSM Service Definitions
**Goal:** enable auto-start after reboot.

Tasks:
1. create service install scripts
2. create service remove scripts
3. create service status helper scripts
4. define restart order and dependencies
5. document logs and recovery steps

**Deliverable:** repeatable Windows service setup.

### 18.3 Add Operator Documentation
**Goal:** make local maintenance practical.

Write:
- install guide
- upgrade guide
- backup guide
- crash recovery guide
- “audio device missing after reboot” guide
- “line-in stopped working” guide

**Deliverable:** minimum operational docs.

---

## 19. Phase 13 — Final Hardening

### 19.1 Kill Leftover Linux Assumptions
**Goal:** avoid hidden runtime breakage.

Tasks:
1. remove dead Linux-specific code
2. remove obsolete Liquidsoap references where no longer needed
3. remove obsolete deployment notes
4. clean environment variables and config defaults

**Deliverable:** Windows-first codebase.

### 19.2 Test Matrix
**Goal:** validate the fork as a product, not just as code.

Test areas:
- reboot recovery
- missing audio device handling
- scheduled playout
- fallback playout
- outgoing stream continuity
- incoming stream switching
- local line-in switching
- history/log integrity
- settings persistence
- language switching
- service restart behavior

**Deliverable:** release-readiness checklist.

---

## 20. Recommended Milestone Order

To keep tasks small and coherent, use this milestone order:

1. **Fork baseline + ADRs**
2. **Linux dependency inventory**
3. **Windows dev bootstrap**
4. **Playout interface**
5. **Mock playout engine**
6. **libVLC basic playback**
7. **Scheduler → libVLC integration**
8. **Track callbacks / now-playing**
9. **Queue manager + fallback**
10. **Device enumeration**
11. **Soundcard settings**
12. **Line-In model + UI**
13. **Local line-in runtime**
14. **Outgoing stream capability matrix**
15. **Outgoing stream implementation**
16. **Incoming stream implementation**
17. **Background runner replacement**
18. **History/report rebinding**
19. **Windows service automation via NSSM**
20. **Hardening, docs, packaging**

This order minimizes cross-coupled changes and allows each milestone to build on stable abstractions.

---

## 21. Final Architectural Position

RASTATIME should be implemented as a:

> **Windows-first, LibreTime-compatible, libVLC-centered radio automation fork**

with the following non-negotiable rules:

1. **LibreTime is the functional baseline**
2. **libVLC is the mandatory main playout engine**
3. **Icecast is optional and auxiliary**
4. **Windows 11 is the primary runtime target**
5. **English is the canonical system language**
6. **German is the first optional frontend translation**
7. **NSSM is the first service-start strategy**
8. **Local Line-In and Soundcard routing are first-class Windows features**

---

## 22. External Reference Notes

These external references are the main evidence base for the technical direction of this draft:

- LibreTime official architecture docs
- LibreTime official configuration docs
- LibreTime user documentation for Streams / soundcard output / input streams
- LibreTime installer docs and Linux deployment assumptions
- LibreTime GitHub releases and repository
- official docs for PostgreSQL, RabbitMQ, Icecast, libVLC, Django, Celery, nginx, NSSM

This draft intentionally uses those sources to support a **Windows-first adaptation strategy**, not to imply that current upstream LibreTime already supports this target natively.

---

## 23. Phase B.4 Stabilisation Decisions (2026-05-14)

Phase B.4 hardened the source-handling and audio-device-routing subsystems
after empirical issues surfaced on the production-class Windows 11 + Icecast
2.4.4 + Apache/PHP-fcgid stack.  The four decisions below are now binding;
older sections of this document have been amended in-place where they
described the previous architecture.

### 23.1 Per-DJ Source Authentication via `stream_auth`

**Decision.** Source clients (BUTT and equivalent) authenticate against
Icecast's `<authentication type="url">` block using the `stream_auth`
option only — **not** `mount_add` as a primary auth callback.

**Rationale.**  Icecast 2.4's `mount_add` URL is a post-admission
notification with no identity payload (only `action`, `mount`, `server`,
`port` are POSTed) and cannot serve as a real auth gate.  `stream_auth`
fires before admission and forwards `user` + `pass` + `mount` + `ip`,
allowing a true per-DJ check.  Confirmed against the bundled Icecast 2.4
docs (`/c/Tools/Icecast/doc/auth.html`).

**Implementation.**  A light PHP at `public/icecast-source-auth.php` (no
Zend bootstrap, to fit inside Icecast's ~3 s auth timeout) validates
against:

* `/main` → `cc_pref.live_stream_master_username` + `live_stream_master_password`
  (plain comparison) **or** operator-override `source` / `master-secret`
  for DB-down recovery.
* `/show` → strict mode (Variant A): an unmodified show must be running
  right now, then either the show's custom credentials
  (`live_stream_user`/`live_stream_pass` plain) or a host of the show
  (`cc_subjs ∪ cc_show_hosts`) with the Legacy LibreTime md5 password
  hash.

### 23.2 Direct-to-Playout Source-Event Wiring

**Decision.**  Icecast's `mount_add` and `mount_remove` URLs point
**directly** at the playout's HTTP listener (`http://127.0.0.1:8770/source-event`).
PHP is **not** in this path.

**Rationale.**  An earlier attempt routed these events through the same
PHP that handles `stream_auth`, with the PHP firing async curls to
`:8770`.  Empirically the async pattern (`popen('start /B …')` on
Windows fcgid) reported success (`popen=ok`) but the detached curl child
did not consistently deliver to `:8770` — observed many times in the
debug log under `C:\Temp\icecast-source-auth.log`.  Icecast itself
performs proper outbound HTTP for these URLs and is treated as the
trusted notifier.

The query string carries `source=master|show` and `status=on|off` (XML-
escaped as `&amp;`); the playout listener reads from `urlparse(self.path).query`
and ignores the POST body Icecast also sends.

### 23.3 Reconciliation Watchdog

**Decision.**  The playout runs a 10 s polling watchdog inside
`rastatime_playout.source_switcher` that queries Icecast's
`/admin/listmounts` (admin Basic auth) and reconciles the in-memory
`SourceSwitcher` state with whatever Icecast actually reports.

**Rationale.**  Icecast 2.4's `mount_remove` notification is empirically
unreliable on this stack — a source disconnect occasionally does not
result in the configured URL being called.  Without the watchdog, the
SourceSwitcher's `master_connected` / `show_connected` flags drift away
from reality and the playout keeps pointing FFmpeg streamers at empty
mounts.  Worst-case stuck-state duration with the watchdog: ~10 s.

`/admin/listmounts` was chosen over the public `/status-json.xsl`
because `/main` and `/show` are `<hidden>1</hidden>` and never appear in
the public JSON listing.

**Liquidsoap engine (Phase C4, revised 2026-09-09).**  With
`input.harbor` owning `/main` and `/show`, the watchdog polled
`master_dj.status` / `show_dj.status` over telnet every 5 s instead.
Since option d (§23.27, addendum 2026-09-09 b) the harbor callbacks
report every connect and disconnect to `/source-event` themselves and
the telnet round is only a verification — one second after each event
and every `RASTATIME_DJ_RECONCILE_SECONDS` (120 s) otherwise.

### 23.4 Friendly-Name Fallback for Stable IDs

**Decision.**  Every persisted audio-device reference carries both a
stable-ID and the OS-reported friendly name.  The resolver
`WindowsAudioDeviceManager.find_device_by_id_or_name()` tries the saved
stable-ID first and falls back to a case-insensitive name match.

**Rationale.**  WASAPI endpoint GUIDs are not actually stable for USB-class
audio devices.  Windows can reassign the GUID after reboots, driver
updates, or port re-enumerations even when the same physical device is
plugged in (observed with a Jabra USB headset).  Section 4.6.3's
"internal stable identifiers" assumption was therefore weakened in
practice.  Persisting the friendly name and using it as a fallback
restores routing without operator intervention.  A WARNING in the
service log nudges the operator to re-save the picker so the new GUID
is persisted and future starts don't need the fallback step.

Implementation: `rastatime_linein.device_name` (migration `0004`),
`rastatime_soundcard_settings.main_output_name` /
`preview_output_name` (migration `0002`).  Resolver is generic and
used by both linein capture (`PlayoutScheduler._resolve_linein_device`)
and main-output restoration (`rastatime_playout/__main__.py`).

### 23.5 Dashboard "On Air" Indicator — Live Source-State Read

**Decision.**  The legacy Dashboard's "On Air" indicator reads source
state live from the playout's `/source-state` endpoint, not from
`cc_pref.{master_dj,live_dj,master_dj_switch,live_dj_switch}` columns.

**Rationale.**  The cc_pref columns used to be flipped by the
Liquidsoap-era PHP path
(`/api/update-source-status`), which is no longer wired up — the
direct-to-:8770 refactor removed the only remaining writer.  Reading
from those columns now would always return "off".  The playout's
in-memory `SourceSwitcher` is the source of truth; the
`Preference::GetSourceStatus()` /
`Preference::GetSourceSwitchStatus()` helpers fetch from
`http://127.0.0.1:8770/source-state` with a per-request static cache
(one HTTP call per dashboard poll, not per source-name lookup) and a
500 ms timeout.

### 23.6 File-Import Playability Check via FFmpeg

**Decision.**  The pipeline's `analyze_playability` step decode-verifies
every imported audio file with FFmpeg.  The upstream Liquidsoap-based
check is no longer used.

**Rationale.**  Liquidsoap was removed from the runtime in ADR-002, so
the original Liquidsoap-dependent playability check silently no-op'd
on every RASTATIME import.  Broken or partially-corrupted files were
therefore admitted to the library and only surfaced their issues at
actual playout time (typical symptom: `mpv[ffmpeg/audio/error]
mp3float: Header missing` on the last frame of poorly-encoded MP3s,
prematurely ending the schedule slot and producing a barely-audible
glitch).  FFmpeg is already in the runtime for streaming and capture,
so the replacement check adds no new dependency.

**Behaviour.**  `ffmpeg -v error -i <file> -f null -` is invoked with
a 120 s timeout per file.  Exit-code semantics:

| FFmpeg result                         | Action                                       |
|---------------------------------------|----------------------------------------------|
| exit 0, empty stderr                  | clean — import as normal                     |
| exit 0, stderr lines                  | soft-warn — log WARNING, import allowed      |
| exit ≠ 0                              | hard-reject — raise `UnplayableFileError`    |
| FFmpeg binary missing or timeout      | fail-open — log WARNING, import allowed      |

The fail-open branch for "FFmpeg missing" preserves the upstream
"missing tool ⇒ don't block uploads" semantic the Liquidsoap branch
had.

A standalone re-scan tool at
`infra/scripts/maintenance/rescan-playability.py` applies the same
check to the existing library to surface pre-existing soft-warn /
broken files that were imported before this check was wired in.

### 23.7 Removal of Phantom Auto-Switch UI

**Decision.**  The "Auto Switch On" and "Auto Switch Off" checkboxes
in Settings → Streams → Live Broadcasting are removed.

**Rationale.**  Both checkboxes saved a value to `cc_pref` but the
only code path that ever consumed those values was
`ApiController::updateSourceStatusAction()`, which sent RabbitMQ
messages to the Liquidsoap-based Pypo playout — both removed in
ADR-002.  The post-ADR-002 `SourceSwitcher` performs the equivalent
Master > Show > Scheduled priority transitions unconditionally; there
is no dispatch target left for an operator gate.  Leaving the
checkboxes visible was actively misleading — operators reasonably
expected them to do something, and they did not.

Reintroducing operator-controlled gates would require non-trivial
architectural work in `SourceSwitcher` (per-transition skip flags,
new HTTP endpoints to flip them at runtime, dashboard UI hooks); no
concrete operator use-case justifies that work today.  If a real
use-case surfaces, the gates can be reintroduced with a focused
ADR.

The `cc_pref` rows themselves (`keystr = 'auto_transition' /
'auto_switch'`) are left in the database for legacy-data
preservation; nothing reads them now.  The `updateSourceStatusAction`
controller method is reduced to a no-op stub (kept for v1-API-client
back-compat) rather than being deleted outright.

### 23.8 ReplayGain End-to-End

**Decision.**  The precomputed per-track ReplayGain offset is applied
at the playout-engine boundary: both the mpv local-monitor and every
FFmpeg streamer accept a ``replay_gain_db`` argument on ``play()`` /
``start()`` and emit a single ``volume=<dB>dB`` audio filter.  Live
sources (line-in, master, show, webstream) pass ``None`` and are
not gain-modified — those don't have a per-track value to apply.

**Rationale.**  The analyzer-pipeline step ``analyze_replaygain.py``
has been writing per-track dB values into ``cc_files.replay_gain``
all along.  The scheduler reads ``cc_pref.replay_gain_modifier``
(operator global preamp) plus the per-track value and writes the
sum onto ``FileEvent.replay_gain`` in ``player/schedule.py``.  Before
this commit, neither the mpv engine nor the FFmpeg streamers
referenced that field — the configured ReplayGain UI ran into the
void: setting persisted, no audio change.

**Implementation.**
* ``PlayoutEngine.play()`` interface gains an optional
  ``replay_gain_db`` keyword argument (defaults to ``None``).
* ``MpvPlayoutEngine.play()`` sets the libmpv ``af`` property:
  - non-``None`` and non-zero ⇒ ``lavfi=[volume=<dB>dB]``;
  - else ⇒ ``""`` (clears any previous filter so live sources don't
    inherit a previous track's gain).
* ``FfmpegStreamer.start()`` injects ``-af volume=<dB>dB`` between
  ``-i`` and the encoder args.  Near-zero (|dB| < 0.001) is treated
  as no-op so the FFmpeg filter chain is omitted entirely.
* ``PlayoutScheduler`` plumbs ``event.replay_gain`` into both
  ``engine.play()`` and ``_start_streamers()`` at file-event start,
  and caches it on ``self._current_replay_gain_db`` so the resume
  path (DJ-disconnect fallback, hot-reload, schedule refresh) keeps
  the right correction applied.
* ``VlcPlayoutEngine.play()`` accepts the parameter for interface
  compatibility but does not apply it — the libVLC backend is no
  longer the default engine since ADR-002 and a libVLC-native
  ReplayGain path would conflict with mpv's filter-graph approach.

Out of scope for this change (deferred to a follow-up):
* Static per-source input gain for live sources (Linein, Webstream,
  Master/Show) — a different feature with the same FFmpeg filter
  mechanism but per-source configuration; only worth implementing
  if an operational need surfaces.
* EBU R128 real-time loudness normalisation at the output stage
  — planned as the next loudness step.

### 23.9 Localisation Pipeline on Windows

**Context.**  Upstream LibreTime relies on the GNU gettext toolchain on
the deployment host to compile each `frontend/legacy/locale/<LANG>/
LC_MESSAGES/rastatime.po` into a binary `rastatime.mo` at install time
(see the existing `frontend/legacy/locale/Makefile`).  Without the `.mo`
the PHP `gettext` extension's lookup misses and returns the English
source string — the language dropdown silently has no effect.

On a typical Linux Debian/Ubuntu LibreTime install the `gettext` package
is a transitive dependency and the Makefile fires from the installer.
RASTATIME's Windows install path has neither piece: `gettext` is not a
Windows OS package, and the upstream Makefile is GNU-make + Bash and
does not run on plain PowerShell.  Result: every locale we shipped was
inert.

**Decision.**  We adopt mlocati's `gettext-iconv-windows` standalone
binary distribution (a ~6 MB ZIP, single-folder extract, no installer
and no MSYS2/Cygwin dependency) and ship a small PowerShell driver
script that compiles only the locales we actually maintain.

**Why this over alternatives.**

| Option | Why not |
|---|---|
| MSYS2 / Cygwin | ~500 MB toolchain for a single CLI tool we invoke once per change to `.po` files.  Adds a parallel POSIX environment that nothing else in the RASTATIME stack needs. |
| WSL | Hard veto by product (RASTATIME stays Windows-native; WSL adds a Linux VM the operator must manage). |
| Chocolatey/winget `gettext` | Works, but introduces an external package-manager dependency for one binary.  We prefer a checked-in download instruction. |
| Bake `.mo` files into the repo | Compiled binaries from `.po` files; mixes generated artefacts with source.  Re-build is cheap; storing the source is enough. |
| Pre-compile at CI time | Reasonable future direction, but no CI runner yet exists for RASTATIME; deferring. |

**Implementation.**
* `infra/scripts/maintenance/build-locales.ps1` searches `msgfmt.exe` on
  PATH, then at the recommended mlocati install location
  (`C:\Tools\gettext-iconv\bin\msgfmt.exe`), then at the `Program Files`
  fallback paths, then accepts an explicit `-MsgfmtPath` argument.
* The script's `$activeLanguages` array must stay in sync with the
  `$locales` map in `frontend/legacy/application/models/Locale.php`; both
  call out the constraint in comments.
* `msgfmt` runs with `--check-format --check-domain` so a malformed `.po`
  fails the build instead of producing a silently broken `.mo`.
* `.mo` files are written next to the source `.po`.  They are an
  intentionally-tracked artefact in the repo: the operator runs the
  script after pulling translation updates and commits both source and
  compiled file together.  Rationale: avoids requiring the gettext
  toolchain on production Windows hosts that only need to *run* RASTATIME.

**Operator workflow.**
1. One-time setup: download mlocati ZIP, extract to
   `C:\Tools\gettext-iconv\`.
2. After any `.po` edit (translation update, new translatable string):
   `powershell -ExecutionPolicy Bypass -File infra\scripts\maintenance\build-locales.ps1`
3. Restart Apache (httpd) so the PHP gettext cache invalidates.

Step-by-step instructions for editing individual translations and for
adding a new language are kept in
`frontend/legacy/locale/README.md` (operator-facing, lower abstraction
level than this section).

**Language-set reduction.**  The upstream `Locale.php $locales` array
exposed 22 entries.  In practice we maintain four (`en_US`, `de_DE`,
`fr_FR`, `es_ES`); the other 18 were inherited Transifex/Weblate
translations of varying staleness and offered no support pathway from
RASTATIME.  All 18 `.po` directories plus their matching
`public/js/datatables/i18n/*.txt` and `public/js/plupload/i18n/*.js`
files are deleted from the repo.  Re-adding a language requires four
synchronised edits documented in `Locale.php`.

**Known runtime quirk on Windows.**  PHP's `setlocale(LC_MESSAGES, ...)`
returns `false` for many UTF-8 locale identifiers on Windows hosts that
do not have the corresponding system locale installed — this is logged
as a warning by `Application_Model_Locale::configureLocalization()`.
The warning is tolerable: the `LANGUAGE` env var (set unconditionally
on line 51 of `Locale.php`) is sufficient for gettext's `bindtextdomain`
lookup to find the right `.mo` file regardless of the OS-level locale
table.  We do not depend on `setlocale` for translation correctness.
Even so, `configureLocalization()` now tries multiple setlocale
variants (`<locale>.UTF-8`, bare `<locale>`, BCP47 `<locale>` with
underscore-to-hyphen substitution) so the call succeeds when
possible.

**Three upstream-inherited bugs uncovered by activating the
pipeline.**  Producing real `.mo` artefacts exposed three latent
defects in the legacy frontend that had been invisible while the
pipeline was inert (every `_()` fell through to the English source
string regardless of which locale was selected):

1. **`PreferenceController` only wrote one of three locale surfaces.**
   RASTATIME carries three sources of locale truth: the
   `airtime_locale` cookie (priority 1 in pre-login and Edit-User
   paths), `cc_pref.user_locale` rows (priority for logged-in users),
   and the global `cc_pref.locale` row (fallback / default for new
   users).  The Settings → General form save only updated the global
   row, so an admin flipping "Default Language" saw no UI change.
   The save now writes all three surfaces in one transaction and
   re-runs `configureLocalization()` inline so even the
   confirmation message lands in the new language.

2. **`configureLocalization($locale = null)` use-after-null.**  When
   called without an argument (the `PageLayoutInitPlugin` hot path),
   it ran `putenv("LANGUAGE={$locale}")` with `$locale` still null,
   silently emptying the env var that drives gettext's `.mo`
   lookup.  gettext then fell back to whatever locale state the
   Apache/fcgid worker carried from a previous request, producing a
   sticky-stale UI ("German never goes away after switching to
   English").  Fix: resolve `$locale` before the `putenv` call.

3. **`navigation.php` translated at Bootstrap time.**  The legacy
   navigation config builds the top-nav Zend_Navigation container at
   Bootstrap time — strictly before `configureLocalization()` runs —
   using direct `_('Calendar')`, `_('Settings')` etc. calls.  Whatever
   half-initialised locale state the worker held was baked into the
   container; `views/scripts/menu.phtml`'s later
   `_($page->getLabel())` pass could not reverse-translate because
   msgid keys are always English.  The file's own header comment
   already acknowledged that translation was supposed to happen in
   menu.phtml, but the code did not match that intent.  Fix:
   `navigation.php` now stores plain English source strings; the
   single `_()` pass in menu.phtml is the only translation point.
   The strings are still referenced from other view scripts, so the
   gettext extraction toolchain continues to pick up their msgids
   from those locations without a separate noop marker function.

### 23.10 Per-Webstream Input-Gain and Gain Parameter Generalisation

**Context.**  Section 23.8 wired ReplayGain end-to-end for scheduled
file tracks: `cc_files.replay_gain` plus the global
`cc_pref.replay_gain_modifier` were summed in the scheduler, threaded
through `FfmpegStreamer.start(replay_gain_db=...)` /
`MpvPlayoutEngine.play(replay_gain_db=...)`, and emitted as a single
`-af volume=<dB>dB` audio filter before the encoder/output stage.
Live sources (linein, master/show, webstream) passed `None` and were
not gain-modified — there was no per-source gain concept on this
branch.

The operator-facing pain point that triggered this change: webstreams
from third-party feeds (community-radio relays, news bulletins,
weather audio) frequently arrive at substantially different levels
than the rest of the schedule.  RASTATIME's only previous workaround
was to ask the upstream feed operator to renormalise their stream, or
to manually re-encode the feed through a relay — neither pleasant.

**Decision.**  Add a per-webstream static input-gain field, applied
through the same FFmpeg `volume` filter mechanism already proven for
ReplayGain.  Same code path, same audio quality, same CPU cost
profile.  This also opens the door to an equivalent per-line-in gain
later (deliberately not built yet because the line-in level is more
naturally adjusted at the soundcard input-gain stage on Windows, but
the plumbing would be identical if we change our minds).

*Addendum 2026-10-02:* since the Liquidsoap engine (Phase E,
2026-05-29) the gain is no longer an FFmpeg filter — the .liq wraps
the webstream arm in `amplify({webstream_gain()}, webstream_raw)`
(`interactive.float("webstream.gain", 1.0)`) and PLAYOUT sends
`var.set webstream.gain = 10^(dB/20)` (unity when unset) at every
webstream start (`LiquidsoapPlayoutEngine.webstream_start`); schema, API,
event model and UI below are unchanged.

**Schema.**
* New column `cc_webstream.input_gain_db NUMERIC DEFAULT 0` (Django
  migration `0048_add_cc_webstream_input_gain_db`).  Range enforced
  at the UI and controller layers as `-20.0` to `+20.0` dB; the DB
  column itself is unconstrained NUMERIC for forward-compat.
* The Propel `CcWebstream` class is **not** regenerated for this
  column — the legacy frontend's existing setter chain in
  `Application_Model_Webstream::save()` does a `$webstream->save()`
  via the existing Propel model and then issues a raw-SQL UPDATE for
  the new column.  Symmetric raw-SQL read via
  `Webstream::getInputGainDbForId($id)` for the edit form's
  pre-fill.  Rationale: regenerating Propel classes touches many
  files (om/ base classes) and risks unintended drift in unrelated
  models; the dual-write (Propel + raw SQL) for one column is the
  same workaround used for `cc_schedule.linein_id` in section 23 of
  Phase A.

**API.**  `WebstreamSerializer.Meta.fields = "__all__"` automatically
exposes the new column to the playout's REST client.

**Event model.**
* `WebStreamEvent` gains `input_gain_db: Optional[float] = None`.
* `player/schedule.py::generate_webstream_events` reads
  `webstream["input_gain_db"]` (graceful `None` fallback for older
  API responses) and stamps it on **every** event of the stream
  (BUFFER_START / OUTPUT_START / BUFFER_END / OUTPUT_END) — the
  scheduler's resume path reads it back from `_current_event` after
  a DJ-disconnect.

**Engine parameter generalisation.**  The existing
`replay_gain_db` parameter on the engine `play()` /
`FfmpegStreamer.start()` / `PlayoutScheduler._start_streamers()`
boundary is renamed to **`gain_db`**.  The mechanism is unchanged
(same FFmpeg `volume` filter), but the parameter name now reflects
that the value's source depends on the calling event type:

| Event type | Value source |
|---|---|
| `FileEvent` | precomputed ReplayGain sum (`cc_files.replay_gain` + `cc_pref.replay_gain_modifier`) |
| `WebStreamEvent` | `cc_webstream.input_gain_db` |
| `LineinEvent` | `None` (no per-source gain feature yet) |
| Live source `/main` / `/show` | `None` |

The scheduler picks the right source value when constructing the
event and passes the result.  The streamer and the mpv engine treat
`None` or `0.0` as a no-op (no filter added to the chain).

The cached `_current_replay_gain_db` field on `PlayoutScheduler` is
likewise renamed to `_current_gain_db` and now stores whichever event
type's gain is active, so the resume path (DJ-disconnect, hot-reload)
re-emits the correct filter when restarting the streamers.

Considered alternatives, rejected:
* **Keep `replay_gain_db` and silently overload it to also carry
  webstream input-gain.**  Lexically clean, semantically dishonest;
  a future maintainer would read `replay_gain_db` and assume the
  value originated from ReplayGain analysis.
* **Add a parallel `input_gain_db` parameter alongside
  `replay_gain_db`.**  Two parameters that the streamer would
  internally sum; gives the scheduler false flexibility (when would
  it ever pass both?) and makes the FFmpeg-filter emission code
  branch unnecessarily.

**UI.**  The webstream edit dialog (`webstream.phtml`) gets a
numeric input "Input Gain (dB)" between Default-Length and the
Save/Cancel buttons.  Pre-filled from
`Webstream::getInputGainDbForId()`; saved via the existing
`webstream/save` AJAX endpoint as a new `input_gain_db` parameter.
The controller clamps to `[-20, +20]` and falls back to 0 on
non-numeric input.

**Tests.**  The five existing tests in
`test_ffmpeg_streamer_replay_gain.py` are renamed to
`test_ffmpeg_streamer_gain.py` and use the new `gain_db` keyword.
Same assertion coverage (no-op when None / near-zero, positive
emission, negative emission with sign preservation, filter ordering
before encoder).  The tests do not depend on whether the value
originated as ReplayGain or input-gain — they exercise the streamer's
filter emission only.

**Out of scope for this change** (deferred):
* Per-line-in static gain — same one-line plumbing once the operator
  decides whether the soundcard-side input-gain stage covers it.
  **Built 2026-10-02 (§23.49)**, in Liquidsoap like the webstream gain
  of today, not through FFmpeg.
* A live in-UI dB meter at the Add-Webstream stage (would require an
  async server-side FFmpeg sampling probe and a websocket back to the
  UI; not enough operator value to justify the complexity).

### 23.11 Track Expiry and Podcast Auto-Expiry

**Context.**  RASTATIME stations frequently subscribe to podcasts that
publish daily or weekly episodes (news, weather, community bulletins).
After a few months the library accumulates hundreds of stale podcast
episodes that no one wants to schedule any more but that nobody has
time to delete manually.  Disk space starts mattering, and worse, the
Smartblocks that match on track-type tags begin to dredge up year-old
episodes when an operator wanted "recent" ones.

The complementary problem: occasional one-off tracks (timed campaigns,
holiday spots, "valid until election day" PSAs) have a known expiry
even when uploaded manually.  The operator wants those flagged for
removal without having to remember the date on a sticky note.

**Decision.**  Introduce a single `cc_files.expires_at TIMESTAMP NULL`
column that drives a shared hourly pruner.  Two input pipelines write
to it:

1. **ID3-tag pipeline** (manual upload, generic file).  The analyzer's
   `analyze_metadata` step now reads a custom ID3v2 TXXX frame whose
   `Description` is exactly `Expiry` and whose value is an ISO-8601
   date string (`YYYY-MM-DD`).  Tools like Mp3tag and Kid3 set this
   trivially.  Other tag formats (Vorbis comments, MP4 atoms) are not
   currently scanned — operator workflow on this branch is
   dominantly MP3 + ID3v2 and adding more formats is straightforward
   when needed.

2. **Podcast Auto-Expiry pipeline** (podcast subscription).  The
   `imported_podcast` table gains
   `auto_expiry_enabled BOOLEAN DEFAULT false` and
   `auto_expiry_days INTEGER NULL`.  When auto-expiry is on, the
   Django `download_episode` view (which receives the new columns
   from `ImportedPodcast`) computes
   `expires_at = now() + auto_expiry_days` and writes it on the
   `cc_files` row at the same time the file is moved into the media
   store.

**Precedence (decision B, 2026-05-16):** Podcast Auto-Expiry **wins**
over any ID3 `Expiry` tag the upstream publisher embedded.
Subscribers own retention; publishers don't.  The implementation is
naturally this way: the Podcast download path writes `expires_at`
directly on `File()` construction, without ever invoking the analyzer
that would read the ID3 tag.  For non-podcast uploads the analyzer
runs and reads ID3 as the sole source.

**Action on expiry — `disabled` flag, not deletion (decision A,
2026-05-16, modified):** A separate `cc_files.disabled BOOLEAN DEFAULT
false` column captures the expired state.  The pruner only ever
flips false → true; it never removes rows or files.  Disabled tracks:

* **stay visible in the Library** (so the operator can sort, filter,
  bulk-select, and manually delete them at their leisure — they get
  a Disabled column in the library DataTable that can be enabled via
  the column-picker and used as a sort key);
* **stay in already-built Smartblocks** (so currently-scheduled
  shows keep playing them — neither the pruner nor any other
  background job touches `cc_blockcontents`);
* **are excluded from NEW Smartblock evaluations** via an additional
  `disabled = false` clause in `Block::generateSmartBlock()`'s
  criteria query, immediately after the existing `file_exists = true`
  and `hidden = false` clauses;
* **may still be scheduled directly into a Show via Showbuilder** —
  no schedule-level block.  The operator stays in control.

The distinction between `cc_files.hidden` (upstream's own
library-visibility flag for special system files) and
`cc_files.disabled` (RASTATIME's expiry marker) is deliberate;
collapsing them would tangle two unrelated concerns.

**Pruner.**  `TrackExpiryTask` in
`frontend/legacy/application/common/TaskManager.php`.  Runs hourly
via the existing TaskManager piggyback (every page hit checks
`shouldBeRun()` against
`cc_pref.track_expiry_last_run + 3600s`).  Single atomic SQL:

```sql
UPDATE cc_files
SET disabled = true
WHERE expires_at IS NOT NULL
  AND expires_at < NOW()
  AND disabled = false
```

The `rowCount()` is logged as `TrackExpiryTask: disabled N expired
files`.  No per-row loop, no schedule-conflict check, no cascade —
the design keeps the pruner trivially correct.

**Manual edit.**  The Library's Edit Audio MD form gains an "Expiry
Date" text field (YYYY-MM-DD, optional).  Empty clears.  Saving a
value back-dated to the past also flips `disabled` immediately;
saving a future date re-enables a previously-disabled file (the
`UPDATE … SET disabled = (CAST(:exp AS TIMESTAMP) < NOW())` clause
in `StoredFile::setDbColMetadata`).  Symmetric round-trip semantics.

**Read paths.**

* `StoredFile::getDbColMetadata` reads `expires_at` via raw SQL
  (Propel class is not regenerated for the new column) and exposes
  it as a `YYYY-MM-DD` string in the metadata map for the edit form.
* The library DataTable picks up `expires_at` and `disabled` through
  `StoredFile::getLibraryColumns()` and surfaces them as two new
  optional columns in `library.js`.  Hidden by default; the
  operator enables them via the standard column-picker.

**Why not regenerate the Propel classes:** same rationale as
Section 23.10 (webstream input-gain).  The `om/BaseCcFiles.php`
generator touches dozens of methods across many other files and
risks unintended drift in unrelated models for the benefit of one
column.  The two-column dual-write (Propel for everything else, raw
SQL for `expires_at` and `disabled`) is the same workaround used
elsewhere in the legacy frontend and stays isolated to two
identifiable code blocks.

**Migration.**  `0049_add_track_expiry_and_podcast_auto_expiry`:

```sql
ALTER TABLE cc_files ADD COLUMN expires_at TIMESTAMP NULL;
ALTER TABLE cc_files ADD COLUMN disabled BOOLEAN DEFAULT false NOT NULL;
ALTER TABLE imported_podcast ADD COLUMN auto_expiry_enabled BOOLEAN DEFAULT false NOT NULL;
ALTER TABLE imported_podcast ADD COLUMN auto_expiry_days INTEGER NULL;
```

Existing rows get `expires_at = NULL` and `disabled = false`, so the
feature is inactive until the operator enables it on a podcast or
edits a track's expiry — backwards-compatible.

**Out of scope for this change** (deferred):

* Hard-delete instead of disable — the disabled marker plus a
  manual Library bulk-delete is a safer first move and the
  operator already asked for that workflow.
* Vorbis/MP4 tag scanning for non-MP3 uploads — trivial to add
  later when a workflow shows up.
* "Expiring soon" notifications in the Dashboard — possible but
  not asked for; the Library column gives operators a sortable
  view that covers the day-to-day need.
* Per-Show "no expired tracks" guard at schedule-render time —
  current design lets the operator hand-schedule a disabled track
  on purpose (e.g. one last play before retirement).  Adding a
  warning is a 5-minute follow-up if it turns out to surprise people.

### 23.12 Local Import Folder

> **2026-09-17 — quiet-period guard.**  `scanOnce` only imports files
> whose mtime is at least `QUIET_SECONDS` (60 s) old; younger files are
> counted as "settling" and picked up by a later scan.  Precondition
> for network or FTP delivery into the folder: without it a slow upload
> could be moved away mid-write and a failed attempt deletes the source.
>
> **2026-11-07 — future modification dates.**  Six files copied into the
> folder kept their source's mtime, days ahead (stamped with their air
> dates); `time() - mtime` was negative, so they waited as "still being
> copied" until those dates.  `quietReference($mtime, $ctime, $now)`
> (pure) now picks the moment the guard measures from: the mtime when it
> is not in the future, otherwise `filectime()` - the creation time on
> Windows (the inode change time elsewhere), i.e. when the copy arrived.
> The guard still protects a copy in progress: while data is written the
> mtime is fresh, and copy tools set the preserved date at the end
> (robocopy measured 2026-11-08: fresh mtime while partial, the future
> date only once the content was complete).  Without a usable creation
> time the file keeps waiting and is reported separately ("with a
> modification date in the future", result key `future`).  The import
> log line notes when a file was measured from its creation time.

> **2026-10-14 — `_failed` quarantine, one extension list (§23.57).**  A
> failed hand-over no longer deletes the source: the file is moved to
> `<folder>/_failed/<same relative path>`, which the scan never enters.
> The scan's own `AUDIO_EXTENSIONS` list is gone; the import folder, the
> FTP fetch, the upload dialog and `CcFiles::createAndImport` share
> `FileDataHelper::getUploadAudioExtensions()`.  The "deletes the source"
> statements below describe the behaviour until 2026-10-13.

**Context.**  RASTATIME operators frequently produce or receive audio
on the same Windows host where the station runs — recordings from
external software, files downloaded by hand, conversion outputs from
batch tools.  The upload-via-Plupload UI path requires opening the
Library, drag-and-dropping each file, waiting for the analyzer.  That
is fine for one or two files at a time, but tedious for the "drop a
batch in a folder and walk away" workflow.

**Decision (Option A, modified 2026-05-16).**  A single configured
absolute folder on the RASTATIME host acts as a drop-folder.  Every
5 minutes (and on-demand via a "Scan Now" button), a TaskManager job
walks the folder, hands each audio file to the standard
`CcFiles::createAndImport` pipeline, and deletes the source after the
attempt — successful OR failed.

Deliberately rejected alternatives:

* **Option B — "Reference in place" (Watch-Folder).**  The original
  upstream Watched-Folders pattern: leave files where they are,
  `cc_files.filepath` points to the external path.  Operator
  considered it too fragile — renaming or moving the file outside
  RASTATIME breaks the playback path silently.  Drop-folder semantics
  with copy-to-storage are safer: once a file enters the Library it
  has a stable identity in `<storage>/imported/`, independent of
  whatever happens to the source folder afterwards.
* **Option C — Multiple folders, per-folder mode (copy vs. reference).**
  Flagged as a possible future extension; not built now because the
  single-folder drop pattern covers the announced operator workflow
  and Option C would add UI complexity (folder list, per-row mode
  picker, per-folder rescan/remove buttons) for a use-case nobody has
  asked for yet.

**Schema.**  None.  The feature is config-only, persisted in
`cc_pref`:

| Key | Type | Meaning |
|---|---|---|
| `local_import_folder` | string | absolute folder path; empty disables the scan |
| `local_import_last_run` | UNIX timestamp | drives the 5-min throttle |
| `local_import_last_status` | string | last-scan summary surfaced in the UI |

No `cc_music_dirs` row is created — the drop-folder is not a
permanent Library location, only a transient staging area.  Imported
files end up under `<storage>/imported/<owner>/` like any other
upload, indistinguishable downstream.

**Pipeline reuse.**  The scan calls
`CcFiles::createAndImport([], $fullPath, $name, $copyFile=false)`,
which is the same entry point Plupload eventually reaches.  This
gives the drop-folder importer **free**, in order:

1. A `cc_files` row with `import_status = PENDING` and `hidden = true`.
2. A `rename()` of the source into `<storage>/organize/` — atomic
   when the import folder is on the same drive as `<storage>`,
   transparent copy+delete otherwise.
3. A RabbitMQ message to the analyzer, which runs the full pipeline:
   `analyze_metadata` (incl. RASTATIME's ID3 `Expiry`-tag reader,
   Section 23.11), `analyze_playability` (Section 23.6),
   `analyze_cuepoint`, `analyze_replaygain`.
4. A PUT back to `/rest/media/<file_id>` flipping
   `import_status = SUCCESS`, `hidden = false`, and any extracted
   metadata (including `expires_at`, Section 23.11).

Because `moveFileToStor()` uses `rename()`, the source file is
**removed by the move itself** on success — no explicit `unlink()`
needed.  On failure (bad extension, permission denied, analyzer
signal failure) the helper does an explicit `@unlink($fullPath)` so a
permanently-broken file does not pile up forever in the drop-folder
and re-trigger on every scan.

**Throttle + on-demand entry.**  `LocalImportScanTask::scanOnce()` is
the single import method.  Called from two paths:

* `LocalImportScanTask::run()` — TaskManager-driven, 5-minute interval
  via the existing `cc_pref.local_import_last_run` throttle pattern
  (same shape as `TrackExpiryTask` from Section 23.11).
* `PreferenceController::localImportScanNowAction()` — the
  "Scan Now" button bypasses the throttle by calling `scanOnce()`
  directly.  Useful right after configuring a new folder so the
  operator does not have to wait up to 5 minutes for verification.

Both paths persist the same `last_run` timestamp and a human-readable
`last_status` string that the UI surfaces ("imported 3, failed 0,
skipped 1").

**UI.**  The Settings -> Soundcard page is renamed to
**Settings -> Local Machine** in `navigation.php`.  The page now
covers both audio devices (existing Output + Line-In sections) and a
new **Import Folder** section: a single text input for the absolute
path, a "Save Folder" button (validates the path is a directory AND
writable — we need to delete after import), a "Scan Now" button
disabled when no folder is configured, and a status line showing
"Last scan: <timestamp>" plus the last-status string.  The
controller action keeps its old name (`soundcard-setting`) so
existing bookmarks / links survive the rename.

**Audio file types.**  The scan recognises
`mp3, wav, m4a, flac, ogg, oga, aac, opus`.  Non-audio extensions
are silently skipped (operator may have placed them intentionally;
we do not own arbitrary files in the drop-folder).

**Out of scope** (deferred):

* **Option C — multiple folders with per-folder mode** (copy vs.
  reference, drop-folder vs. watch-folder).  Spec-ready, would
  re-activate the `cc_music_dirs` Multi-Row schema, would need a
  proper UI list with per-row controls.  Estimated +4–6 h on top of
  this section's baseline if/when the workflow demands it.
* **Sub-folder recursion.**  Currently flat: only the top level of
  the configured folder is scanned.  Recursive walk is a trivial
  one-line change in `scanOnce()` but was not asked for.
* **Network mount support.**  Should work without changes (SMB
  drives like `\\\\NAS\\Audio` are valid Windows paths), but is not
  tested.  Network reliability quirks belong in the optional
  Watch-Folder mode (Option C) if/when that lands.

### 23.13 Record-per-Show

**Context.**  Operators routinely want to keep an archive of what
actually went on air — for compliance (some jurisdictions require a
broadcast log), for re-publication as podcast / catchup, or simply
to recover a recording the host forgot to make.  The upstream
LibreTime feature was a Liquidsoap-driven Line-In recorder
(checkbox label literally "Record from Line In?"); the wider
"record whatever is on air" use case was never available on this
branch.

**Decision.**  Cross-source recording via **output-tap with
`-c copy`** on the first configured Icecast mountpoint.  The
recorder is an independent FFmpeg subprocess; it inherits the
Icecast stream as a single MP3 stream and writes it verbatim to a
file, without re-encoding.  This deliberately ties recording
quality to the stream's quality (typically 192 k or 320 k MP3),
but in exchange:

* **CPU cost is ~1–2 %** of one core on Intel i3-1315U — well below
  the next-cheapest option (Internal-Bus separate encoder at
  10–15 %).
* **Source switches are picked up automatically.**  When the
  scheduler hands the air over from a scheduled file track to a
  webstream to a line-in to a master/show DJ, the Icecast mountpoint
  reflects that transition; the recorder, being a passive listener,
  records the new source without any coordination logic of its own.
  In particular: no need to interact with the `SourceSwitcher`,
  no need to add per-event recording fan-out, no race conditions
  during transition windows.
* **Failure isolation.**  An incomplete recording (Icecast crash,
  FFmpeg crash, disk full) never affects the live stream — the
  recorder shares no process or file handle with the streamer.

Considered alternatives, rejected:

* **(b) Internal-Bus separate encoder.**  Higher recording quality
  possible (FLAC, 320 k MP3 from PCM source), but requires teaching
  the recorder which source is active at any moment (file path /
  webstream URL / dshow handle / Icecast listen-URL).  ~10× the
  code, ~10× the CPU.  Quality gain over a 320 k MP3 tap is
  borderline-imperceptible for spoken radio.
* **(c) Tee-filter inside the existing FfmpegStreamer.**  CPU-cheap
  but couples recording failure to streaming failure (a single
  FFmpeg process is now responsible for both); rejected on
  failure-domain grounds.
* **Liquidsoap-style internal pipeline.**  Not available — the
  Liquidsoap stack was removed in ADR-002.

**Event model.**  Two new event types in `EventKind`:

* `SHOW_RECORD_START` — emitted by the schedule builder at
  `show_instance.starts_at` for every show instance whose
  `record == true`.
* `SHOW_RECORD_END` — emitted at `show_instance.ends_at` for the
  same instance.

Both are carried by a new `ShowRecordEvent` Pydantic model with
fields `show_id`, `show_name`, `show_starts_at`.  `start == end`
(point-in-time events).  The schedule builder emits both events
inside `generate_show_record_events()`, which is called when the
top-level scheduler loop sees `show_instance.get("record")` truthy.
Multiple schedule items per show instance produce identical
`ShowRecordEvent`s, which `insert_event` dedupes on structural
equality — so we end up with exactly one START + one END per show
instance regardless of how many tracks are in the show.

The PlayoutScheduler arms a single timer per event in
`_arm_show_record_event` (point-in-time, so no separate stop timer
is needed); the timer's callback dispatches to
`_on_show_record_start` or `_on_show_record_end`.

**Recorder lifecycle (`FfmpegRecorder`).**  Single instance on the
PlayoutScheduler, instantiated eagerly so a missing `ffmpeg`
binary surfaces at startup, not at first show-start.  Static
state: `subprocess.Popen` handle, output path, current show id,
threading lock.  `start()` is idempotent w.r.t. an
already-running prior recording (which should never happen given
RASTATIME's non-overlapping schedule, but is handled defensively
— prior is stopped first).  `stop()` sends `q\n` to FFmpeg's stdin
for a graceful exit; falls back to `kill()` after 5 s.

The recorder command:

```
ffmpeg -reconnect 1 -reconnect_streamed 1
       -reconnect_on_http_error 4xx,5xx -reconnect_delay_max 5
       -loglevel warning
       -i http://localhost:8000/<first-mountpoint>
       -c copy -vn -y
       <recording-folder>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM-SS> - <show-name>.mp3
```

Reconnect options ride out short Icecast hiccups without dying;
`-c copy` skips re-encoding; `-y` overwrites a half-written file
left over from a prior crashed run (which would be unusable
anyway).

**Configuration surface.**  Two cc_pref keys:

| Key | Meaning |
|---|---|
| `local_recording_folder` | absolute folder path; empty disables recording |
| (none for source URL) | derived dynamically from the first
                          `cc_pref` stream-output config |

The recording-folder string is exposed to the playout via a new
read-only API endpoint `GET /api/v2/preferences/local-recording-folder`
returning `{"folder": "<path>"}`.  The playout fetches it once per
SHOW_RECORD_START fire (~1 KB request, <50 ms typical) rather than
caching globally — operators can change the folder mid-day in the
UI and the next-show recording picks up the new value.

The source URL is derived dynamically from
`self._current_stream_configs[0]` (the first entry of the
hot-reloaded stream-output config) as
`http://{host}:{port}/{mount}`.  If the operator changes the
mountpoint name or port in Settings → Streams, the recorder follows
on the next show-start without any restart.

**Filename construction.**  `build_output_path()` composes
`<folder>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM-SS> - <show-name>.mp3` from
`show_starts_at` (UTC-naive, as carried in the event) plus a
sanitized show name.  Sanitization strips Windows-illegal characters
(`<>:"/\|?*` plus control chars) and replaces them with `_`; Umlauts,
spaces, and dashes are kept verbatim per operator spec.  Per-day
subfolder gives the operator a natural archive layout.  Start time
in the filename guarantees uniqueness even for shows that air
multiple times per day.

**UI.**  Two surface changes:

1. **Settings → Local Machine** gains a "Recording Folder" section
   below the existing Import Folder section.  Simple text input
   + Save button.  Server-side save validates the path is a
   directory AND writable (the recorder creates per-day subfolders
   and writes .mp3 into them).
2. **Edit Show** form: the existing `add_show_record` checkbox
   label is renamed from upstream's "Record from Line In?" to
   simply "Record this show" — Line-In is no longer special, the
   recorder captures whatever is on air.

**Operator-visible failure modes** (all logged at WARNING, none
crash the playout):

| Precondition | Behaviour |
|---|---|
| No `local_recording_folder` configured | Show plays normally; log: "no recording folder configured" |
| No stream outputs configured | Show plays; log: "no output stream configured" |
| `ffmpeg.exe` missing at startup | `_show_recorder = None`; all subsequent SHOW_RECORD_START skip with log |
| Icecast unreachable at recording start | FFmpeg's reconnect logic retries; if persistent, recording file is empty or 0 bytes; log shows non-zero rc on stop |
| Disk full mid-recording | FFmpeg exits with error; partial file kept (unusable); log shows the rc; no retry attempted |
| Show cancelled mid-air | SHOW_RECORD_END fires earlier than scheduled; recording file is shorter than the originally-planned show duration |
| Multiple shows at the same `starts_at` (should not happen per RASTATIME's schedule model) | First `start()` wins; subsequent ones stop the prior recorder and replace it; log warning |

**Disk-space management** is intentionally out of scope for this
feature.  At 320 k MP3 a 1-hour show is ~140 MB; a typical 12-h
broadcast day is ~1.7 GB; an unattended station fills a 1 TB disk
in ~6 months.  Cleanup of old recordings is the job of the 7-day
catchup feature (Section 23.x, future) or a simple operator
cron / scheduled task; the recorder itself never deletes
anything.

**Out of scope for this change** (deferred):

* Internal-Bus mode for archive-quality recording (FLAC, 320 k
  with re-encode from PCM).  Operator can ask for it later if the
  output-tap quality turns out to be insufficient.
* Recordings showing up as `cc_files` entries in the Library.
  Per spec, recordings live in their own folder structure outside
  the Library — they are NOT auto-imported.  A future "publish
  this recording to the Library" UI action would be a follow-up
  if the use case shows up.
* Per-show choice of recording format / bitrate.  Currently
  inherits the source mountpoint.  Adding a per-show override
  would mean falling back to (b) Internal-Bus per show; not
  worth the complexity yet.
* Automated cleanup of old recordings (covered by future Catchup
  feature #9).

#### 23.13.bis — Phase-C5 Migration to Liquidsoap output.file (2026-05-28)

**Context shift.**  When the Seamless-Bus-Mix Phase-C migration moved
the whole playout pipeline to Liquidsoap (ADR-002 reversed; Section
23.x Seamless-Bus-Mix), the original FFmpeg-Icecast-tap recorder
became architecturally redundant: Liquidsoap already had the audio
on an internal bus, so a separate HTTP tap was wasteful (extra
decode/encode round-trip, 404-race during bring-up, mid-show watchdog
respawn machinery for transient HTTP source drops).  Phase-C5
deletes the FfmpegRecorder + lifecycle code (~693 LoC net) and
replaces it with a single Liquidsoap `output.file(id="recording", …)`
block tapping the internal bus directly.

**New decision.**  Recording is a Liquidsoap `output.file` block that
encodes the bus into MP3 at 320 kbps and writes to a path set
dynamically per show via the telnet interactive variable
`recording_path`.

```liquidsoap
recording_path = interactive.string(
  "recording_path",
  "C:/rastatime/recordings/_uninitialized.mp3"
)
output.file(
  id="recording",
  %ffmpeg(format="mp3", %audio(codec="libmp3lame", b="320k")),
  {recording_path()},
  fallible=true,
  bus,
)
```

Per-show path-switching uses **Mechanismus B** (verified 2026-05-27
in `test_c5_mechanism_b.py`):

```
telnet> recording.stop
telnet> var.set recording_path = C:/.../<YYYY-MM-DD HH-MM-SS> - <show>.mp3
telnet> recording.start
```

The triple-command forces Liquidsoap to re-evaluate the filename
function on the new start, opening the new file.  v1 (single `var.set`
with `reopen_when` callback) had a ~30 s polling lag because
`reopen_when` is only evaluated on frame boundaries.  Mechanismus B
is sub-second (telnet roundtrip ~30 ms).

**Why MP3@320kbps fixed** (operator decision 2026-05-27): archive-
grade quality, eliminates "the recording is worse than the stream"
class of operator complaints.  CPU cost on i3-1315U: ~3 % (one
libmp3lame encoder vs. the prior `-c copy` zero-encode tap), well
within budget.  ReplayGain is applied upstream (`amplify(override=
"replaygain_track_gain", bus)`) so the recording mirrors the stream.

**Why not internal-bus-with-format-override (operator-configurable
bitrate/codec)?** Considered but rejected for C5 scope; fixed
320 kbps MP3 keeps the configuration surface minimal.  Per-show
choice of codec/bitrate stays in the deferred-list at the end of
this section.

**Failure isolation revisited.**  The old FfmpegRecorder was isolated
from the streaming pipeline because it was a separate process.  The
new Liquidsoap output.file is INSIDE the Liquidsoap process — a
Liquidsoap crash now also kills the recording.  Mitigations:

- `fallible=true` on `output.file` lets a single output failure
  (disk full, AV scan-lock) not propagate up the source graph.
- Recording activity is on the same main clock as the Icecast
  outputs; both share the same failure-recovery patterns (NSSM
  auto-restart on Liquidsoap-process-death).
- PortAudio (local-monitor output) is in its own clock with a
  `buffer(2.0)`-bridge (Phase-C5 Side-Fix 2026-05-28) so its
  underflows don't take down recording.

**Bitdefender / antivirus interaction.**  The C5 reality-test
2026-05-28 caught a 12 % audio loss in a 60-min show that
correlated with a burst of Liquidsoap latency-catchup events
(96 catchups in one hour vs. 21–28 in neighbouring hours).
Root cause: Bitdefender's real-time scan locked the growing
recording .mp3 on every write, blocking the encoder for milliseconds
per scan-tick.  Over 60 min and ~140 MB those locks accumulated to
~7 min of dropped audio frames.  **Mitigation: the recording-folder
MUST be in the antivirus's exception list.**  After adding the
exception, the same 30-min direct telnet recording produced 100.3 %
of expected duration (1804 s of 1800 s expected at 320 kbps).
Documented in `docs/manual/RECORD_PER_SHOW.md` (and DE/FR/ES
translations).

**Operator-Pfad (Liquidsoap-only).**  Phase-C5 Teil 2d deleted
FfmpegRecorder, which means recording is **only** available when
`RASTATIME_PLAYOUT_ENGINE=liquidsoap` is set.  In the legacy
mpv / VLC engine paths, `_on_show_record_start` logs a warning
and silently skips; the show plays normally, only the recording
is missing.  This is intentional — the operator committed to
Liquidsoap as the recording-pipeline-of-record (no pun) on
2026-05-27.

**Hook code paths.**  Same `ShowRecordEvent` + `_arm_show_record_event`
machinery as Section 23.13 above, but the callbacks now route to:

* `_on_show_record_start` → `engine.recording_start(forward_slash_path)`
  (the LiquidsoapPlayoutEngine wrapper sends the stop+set+start triple).
* `_on_show_record_end` → `engine.recording_stop()` (synchronous,
  no post-roll Timer needed because the bus-tap has no HTTP-buffering
  lag).

No lifecycle thread, no watchdog respawn, no retry-on-404, no
post-roll Timer.

**Filename construction unchanged.**  `build_output_path` was moved
from `engine.ffmpeg_recorder` to the new `rastatime_playout/
recording_path.py` module; the format is still
`<folder>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM-SS> - <show-name>.mp3` with
the same Windows-illegal-character sanitization.


### 23.14 Continuous Output Stream (Future Work, deferred)

**Status:** Open / not implemented.  Documented here so the
constraint is not lost between Phase B and whichever future feature
picks it up.

**Observation (2026-05-17, surfaced by Record-per-Show testing):**
Every source switch in the current playout architecture rebuilds
the entire output pipeline from scratch:

1. `mpv` is told to stop the current input URI.
2. The three FFmpeg streamers feeding the three Icecast mountpoints
   (`/rastatime` MP3-320, `/rastatime-aac` AAC-320, `/rastatime-ogg`
   Opus-128) are signaled with `q`, terminate, and exit (PIDs
   disappear).
3. The new source is set up — a track file path, a webstream URI, or
   a Line-In capture via `FfmpegLineinCapture` to
   `/linein-capture`.
4. `mpv` is told to play the new URI.
5. Three new FFmpeg streamer subprocesses are spawned and connect to
   Icecast (new PIDs).

Total wall-clock gap on `/rastatime` between step 2 and the first
streamer becoming ready in step 5: **~2 s for file→webstream, ~3-4
s for any transition involving Line-In** (because Line-In also
needs to spawn its own dshow capture process between steps 3 and 4).
During this gap Icecast reports zero source for the mountpoint;
every connected listener (web player, mobile app, third-party
re-streamer) sees the stream end and has to reconnect.  Recording
clients are affected the same way — fixed in the recorder side by
adding `-reconnect_at_eof 1` and `-reconnect_on_network_error 1`,
but the public-listener side has no equivalent recourse.

This is **not** a regression caused by Record-per-Show; it has been
true since the VLC/mpv playout engine replaced Liquidsoap in
Phase 2 (ADR-002, Section 19.1).  Record-per-Show only made it
visible in operator testing because the recording-side EOF caused
empty MP3 files, which forced us to look.

**Operator-stated goal:** the public-facing output stream should
behave like a real radio station — **always on**.  Listeners stay
connected 24/7; whether a show is currently scheduled is irrelevant
to whether the stream is up.  Between shows the stream carries
silence (or eventually a station ident loop / news / etc.).  This
is also how upstream LibreTime's Liquidsoap mountpoint behaved.

**Candidate approaches** (none of them implemented yet — to be
re-evaluated when this feature is scheduled):

1. **Continuous streamers + silence source.**  The three FFmpeg
   streamer subprocesses are spawned once at playout startup and
   kept running for the lifetime of the service.  Their input is a
   permanent audio pipeline (either an FFmpeg `anullsrc` silence
   generator that mpv's actual playback is mixed into, or a
   named-pipe / Windows FIFO that mpv writes to and the streamers
   read from).  Source switches only re-target the mpv side;
   streamers never restart, Icecast source never drops, listeners
   never reconnect.  Off-air-meta ("RASTATIME back on air soon")
   keeps working — it's already a separate cc_pref string.
   - Pro: cleanest solution; matches upstream Liquidsoap behaviour;
     also fixes the recorder gap, so the
     `-reconnect_at_eof` / `-reconnect_on_network_error` workaround
     becomes redundant.
   - Con: largest implementation surface; touches mpv-Engine
     wiring, all three FfmpegStreamer instances, source_switcher,
     and the schedule-event loop.  Requires careful Windows
     named-pipe handling (or an in-process audio bus).
   - Estimated effort: 3-5 days, comparable to one Phase B
     stabilisation item.

2. **Silence-filler at transitions only.**  Streamers still restart
   on every source switch, but between the old mpv source ending
   and the new mpv source becoming ready, a short silence buffer
   (~5 s) is pushed to the streamers so Icecast never sees source
   loss.  Smaller change, but the source-switch logic gets
   complicated and the streamer-restart cost is still paid.
   - Pro: focused fix; the Icecast `<burst-on-connect>` machinery
     does most of the smoothing for free if combined with a
     larger `<burst-size>`.
   - Con: leaves the source-switch architecturally fragile; doesn't
     help if the streamer itself ever crashes during a show.

3. **Permanent streamer reading from a Windows named-pipe.**  A
   subset of (1): no silence generator, no audio mixer, just a
   single permanent OS-level pipe between mpv and the three
   streamers, with mpv writing whatever audio it has (silence
   between shows is just mpv playing a generated silence URI).
   - Pro: smaller than (1).
   - Con: Windows named-pipe handling from FFmpeg subprocesses is
     fiddly (we'd need either the `\\\\.\\pipe\\<name>` syntax on
     stdin or `pipe:0` redirection); needs spike before commitment.

**Recommendation, when the time comes:** option (1).  The 24/7
output-stream semantics aligns with operator expectations and with
how every other broadcast station behaves; the recorder workaround
becomes redundant; and the source-switch logic becomes simpler
(only mpv is restarted, not the whole pipeline).  Until then,
listeners will continue to see a 2-4 s reconnect on every source
boundary, and the recorder will continue to need its reconnect
flags.

**Decision recorded 2026-05-17:** deferred.  Operator wants Phase B
/ Feature #8 (Record-per-Show) closed out first; the continuous-
stream rework gets its own feature ticket and is scheduled separately.

### 23.15 HTTPS / Public-Internet Access (Future Work, deferred)

**Status:** Open / not implemented.  Captured here so the trade-off
matrix from the 2026-05-18 evaluation does not have to be redone
when this feature is scheduled.

**Today's topology (LAN-only):**

| Component | Listens on | Notes |
|---|---|---|
| Apache 2.4 + PHP (mod_fcgid) | `http://192.168.1.192/` | the operator UI |
| Backend API (Django/Uvicorn) | `http://127.0.0.1:8765` | localhost only |
| Playout HTTP listener | `http://127.0.0.1:8770` | localhost only |
| Icecast | `http://localhost:8000/<mount>` | public streams + admin |
| `rastatime.conf` → `general.public_url` | `http://192.168.1.192` | interpolated into RSS feeds, episode download URLs, image URLs, etc. |

Everything is plain HTTP, no certificate management, no
auth-hardening assumptions beyond "trusted LAN."

**Operator goal (2026-05-18):** be able to use RASTATIME's web UI
from the public Internet, ideally over HTTPS.  This pulls in three
unrelated concerns at once:

1. **Network reachability** — get traffic from the Internet to the
   Windows host (NAT/CGNAT, dynamic IP, port forwarding, …).
2. **TLS termination + certificate lifecycle** — Let's Encrypt or
   equivalent, automatic renewal.
3. **RASTATIME-internal adjustments** — see below; not optional in
   any of the three approaches.

#### Three architecture options (compared)

##### Option A — Direct Apache HTTPS + Router port-forwarding

Apache binds 443 in addition to 80, router forwards 80/443 from the
public IP to the Windows host, [`win-acme`](https://www.win-acme.com/)
fetches and rotates the certificate via Let's Encrypt's ACME HTTP-01
challenge.

- **Pros:** full control, no third party, cost = domain registration
  only.
- **Cons:** entire RASTATIME stack directly exposed; requires static
  IP or DynDNS; router port-forward must stay in sync with ACME
  renewals; Icecast on port 8000 needs its own HTTPS story
  separately.

##### Option B — Cloudflare Tunnel  *(recommended)*

`cloudflared` daemon runs on the Windows host (NSSM-friendly) and
establishes an outbound TLS tunnel to Cloudflare's edge.  Public DNS
points `radio.example.com` at Cloudflare; Cloudflare terminates TLS
and forwards plain HTTP through the tunnel to the local Apache.

- **Pros:** no port-forward (works through NAT/CGNAT), Cloudflare's
  WAF/rate-limiting in front of RASTATIME's auth layer, certificate
  fully managed off-host, free tier sufficient for small stations,
  optional Cloudflare Access for email-OTP / SSO as a second login
  gate without writing code.
- **Cons:** Cloudflare dependency; audio-stream egress bandwidth
  counts against the free tier (generous but bounded); ~30-80 ms
  added latency on the operator UI; live-stream egress at scale may
  need a separate path.

##### Option C — External VPS reverse proxy (Caddy/Nginx)

A small Linux VPS (Hetzner CX11-class, ~5 €/month) runs Caddy or
Nginx with Let's Encrypt auto-cert.  A Wireguard or SSH reverse
tunnel from the Windows host carries traffic from the VPS back to
the local Apache.

- **Pros:** no Cloudflare dependency; Caddy's automatic
  HTTPS-by-default is famously low-friction; VPS can also cache /
  fan-out the public Icecast streams.
- **Cons:** ~60 €/year recurring; one more host to keep patched;
  tunnel reliability needs monitoring.

#### RASTATIME-side adjustments (apply to all three options)

Independent of the tunneling choice, the following internal changes
are required.  None of them are optional — without them the
HTTPS-from-outside experience is broken in subtle ways:

| Concern | Change | Effort |
|---|---|---|
| **`rastatime.conf` → `public_url`** | Switch from `http://192.168.1.192` to `https://radio.example.com`.  Interpolated into RSS feed self-links, podcast-episode `download_url`, station-image URLs, and a handful of UI-side absolute links. | 5 min + full service restart |
| **Mixed-Content for Icecast streams** | The HTTPS frontend cannot embed `http://localhost:8000/<mount>` audio — browsers block it.  Solve by either (a) Icecast 2.4 native TLS (fiddly on Windows), (b) Apache reverse-proxy `https://radio.example.com/stream/<mount>` → `http://localhost:8000/<mount>` (cleanest), or (c) let Cloudflare/Caddy proxy the streams. | 2-6 h — biggest single chunk |
| **Cookie / session domain** | Currently IP-scoped; Zend usually handles this automatically once `public_url` changes, but verify. | 30 min |
| **API-key + login hardening** | Replace the placeholder `rastatime-api-key-change-before-production` in `rastatime.conf`; verify the `login_attempts` table's brute-force throttle is wired in; consider 2FA (not currently implemented). | 1-2 h |
| **BUTT / DJ source auth** | DJ passwords were chosen for LAN use; rotate to long random values before exposing. | configuration, no code |
| **CORS / CSRF** | If streams end up on a different subdomain than the UI, CORS headers must be set in Apache (or Cloudflare/Caddy). | 1 h if needed |

#### Effort + cost matrix

| Option | Setup time | Recurring (€/yr) | Operational complexity |
|---|---|---|---|
| **A** Apache HTTPS direct | 1-2 days | ~10 (domain) | medium — router NAT + ACME renewal both need to keep working |
| **B** Cloudflare Tunnel ⭐ | 4-8 h | ~10 (domain), CF free tier | low — `cloudflared` runs as NSSM service like the others |
| **C** External VPS + Caddy | 4-8 h | ~70 (domain + VPS) | medium — separate host to keep patched |

Plus, for any option, the ~2-6 h to solve Mixed-Content on the
Icecast streams.

#### Security considerations

Exposing a CMS-style application to the public Internet shifts the
threat surface considerably:

* LibreTime has had CVEs historically; staying on LAN-only meant
  these never mattered.  Going public means each one must be
  evaluated.
* The Library upload path becomes a possible malware-upload vector
  if an attacker gets a valid login.  Today only the operator has a
  login, so blast radius is bounded — but credentials must be
  strong.
* Icecast admin (port 8000 `/admin/`) MUST NOT be public.  Whatever
  proxy/tunnel layer is chosen has to expose only the chosen mount
  paths, never the admin URL.
* The placeholder `api_key` in `rastatime.conf` MUST be regenerated
  before any external exposure.

#### Recommendation

**Option B (Cloudflare Tunnel)** is the recommended starting point
for RASTATIME because:

* No router/NAT changes — works on residential connections with
  CGNAT.
* `cloudflared` slots into the existing NSSM-service pattern.
* Certificate lifecycle is entirely off-host.
* Cloudflare's free tier (WAF, basic rate-limiting, Tunnel) covers
  small-station traffic.
* Optional Cloudflare Access provides MFA without writing any code.

If the streams ever outgrow Cloudflare's free-tier egress, Option C
becomes attractive as a stream-fanout layer while keeping the UI
behind Cloudflare.

#### Open questions to resolve before implementation

1. Domain name registrar + DNS provider (Cloudflare itself is fine).
2. Expected concurrent external listener count (drives Option B vs.
   B+C hybrid).
3. Whether the operator wants Cloudflare Access (email-OTP / SSO
   in front of the RASTATIME login) or just the built-in login.
4. Whether DJ-source ingest (BUTT / show / master mounts) is part
   of the "external" scope or stays LAN-only.

**Decision recorded 2026-05-18:** deferred.  Operator wants to keep
RASTATIME LAN-only for now; will revisit once feature stabilisation
work has concluded.

### 23.16 Show Templates

**Status:** Shipped (migration 0053, frontend + backend
2026-05-19).

**Operator goal.**  Reuse the configuration of a typical show — a
DJ slot, a music hour, a news segment, a podcast slot — across
many calendar entries without re-entering the same dozen fields
each time.

**Data model (one new table).**

```sql
CREATE TABLE cc_show_template (
    id             SERIAL PRIMARY KEY,
    name           VARCHAR(255) NOT NULL UNIQUE,
    template_data  JSONB NOT NULL,
    created_at     TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at     TIMESTAMP NOT NULL DEFAULT NOW()
);
```

`template_data` is a JSON dictionary keyed by show-form field
names (`add_show_name`, `add_show_genre`, `add_show_duration`,
`add_show_record`, `add_show_autoplaylist_id`, `cb_airtime_auth`,
…) — a deliberate near-1:1 mapping to the existing show-form
payload so apply-time logic stays trivial.

**Fields captured / not captured.**

Captured (operator-confirmed list, 2026-05-19):
* What:  name, url, genre, description
* When:  duration, repeats, linked, repeat_type, monthly_repeat_type,
         day_check[], end_date, no_end
         (start_date and start_time are deliberately NOT captured —
         they're per-use and inherited from the calendar click that
         opened the New-Show dialog)
* Record:  record flag
* Autoloading Playlist:  has_autoplaylist, autoplaylist_id,
         autoplaylist_repeat, intro_playlist_id, outro_playlist_id
* Live Stream Input:  cb_airtime_auth, cb_custom_auth,
         custom_username
* Who:   list of host LOGIN strings (NOT cc_subjs.id)
* Style: background colour, text colour, show-logo PATH reference

Explicitly **not** captured:
* `custom_password` — security; a template stored anywhere visible
  must not leak the DJ password
* per-instance description — the per-show description is for the
  template itself
* `add_show_start_date`, `add_show_start_time` — see above
* `add_show_id`, `add_show_instance_id` — only meaningful for an
  existing show

**Design decisions (operator-confirmed 2026-05-19).**

1. **One-way stamp model.**  A template is a blueprint, not a
   parent.  Editing a template later does NOT affect any show
   that was previously created from it.  The alternative
   (live binding with a `cc_show.template_id` FK and propagation
   on template-save) was rejected as too surprising — it would
   silently mutate scheduled shows including their recordings.
2. **Station-wide scope.**  No `created_by` column; any
   admin / program-manager can apply and edit any template.  A
   per-user scoping could be added later without a schema break
   (just a nullable `subjs_id` column + UI filter).
3. **UI in New-Show and Edit-Show flows; suppressed in
   Edit-Instance** (revised 2026-05-19 after the operator asked
   to re-stamp existing shows from a template, then noticed the
   controls also appearing in the Edit-Instance variant).  The
   shared `schedule/add-show-form.phtml` partial gates the
   template block on `$this->action !== 'edit-repeating-show-instance'`,
   so the controls render in New Show, Edit Show, but NOT in Edit
   Instance.  Rationale: a single repeating-show instance is a
   per-occurrence override; applying a template to one occurrence
   would either silently propagate to the linked siblings (which
   violates the one-way stamp model) or have no effect on them
   (which would mislead the operator).  Operators who want
   template-driven changes to a series should use the Edit Show
   path on the master, which acts on all linked instances.
   In Edit-Show, Apply writes every captured field onto the
   in-flight form values but does NOT auto-submit — the operator
   still has to click "Update show" to persist.  `start_date` /
   `start_time` are skipped per the one-way-stamp rule (a template
   must never silently reschedule an existing show).
   Save-as-Template from an Edit-Show form is also enabled and
   behaves identically to the New-Show flow (the show name becomes
   the template name, with overwrite-confirm).
4. **Schema drift.**  When new columns are added to `cc_show`
   later, existing templates will simply not have those keys in
   their JSON.  `applyShowTemplate` only writes keys that exist
   in the template; missing keys fall back to the show-form's
   default value.  Templates with stale keys (e.g. a column we
   later remove) silently ignore the extra keys.  Operator
   accepted this "defaults win" behaviour over a stricter
   "templates must be refreshed after schema changes" model.
5. **Hosts stored as logins, not IDs.**  Surrogate IDs are
   meaningless if the user is later deleted + recreated, and
   `cc_subjs.login` is unique and human-meaningful.  Apply-time
   missing logins are silently skipped with a `Logging::info`.
6. **Show logo as a path reference, not a copy.**  When the
   referenced image is deleted, the template loses its logo; the
   alternative (copying the image into a templates/ folder) was
   rejected to avoid duplicate storage.

**Component map.**

| Layer     | Files                                                  |
|-----------|--------------------------------------------------------|
| Schema    | `backend/api/rastatime_api/legacy/migrations/0053_add_show_template.py` |
| Service   | `frontend/legacy/application/services/ShowTemplateService.php` |
| Controller | `ScheduleController` — 5 new JSON actions: list / get / save / rename / delete |
| Settings UI | `PreferenceController::showTemplatesAction` + `views/scripts/preference/show-templates.phtml` |
| Show-Dialog UI | `views/scripts/schedule/add-show-form.phtml` (controls), `public/js/airtime/schedule/add-show.js` (`setupShowTemplateControls` + `applyShowTemplate`) |
| Navigation | `application/configs/navigation.php` (Settings → "Show Templates") |

**Apply-time UI sync (lessons learned, 2026-05-19).**

The first iteration of `applyShowTemplate()` re-used the existing
checkbox-click handlers to trigger the dependent UI toggles
(Repeats? → fieldset visibility, Record? → Rebroadcast checkbox
visibility, …) by doing
`$el.prop("checked", on).trigger("click").trigger("change")`.
This appeared to work for trivial cases but produced two bugs in
combination with jQuery 1.8.3's *default-action simulation* for
click events on form controls:

1. **Repeats inverted.**  jQuery's `.trigger("click")` runs the
   user handlers first, then simulates the browser default action
   for the event type.  On a checkbox, that means *toggling the
   native checked state* — so the sequence was: write the value,
   run the toggle handler (visibility flips correctly), then the
   default-action flipped the checkbox back.  End state:
   checkbox un-checked, visibility "on".
2. **Linked lost after Record was set.**  Setting Linked first
   then Record triggered Record's click handler, which has a
   domain-rule branch that force-clears Linked and disables it
   (a recorded show cannot be linked — the per-instance audio is
   unique).  So a template with `record=false, linked=true` ended
   up with Linked un-checked depending on the order of setCheck
   calls.

Fix (in this section's component-map files only):
`applyShowTemplate()` now writes values (no triggers, no clicks)
and ends with a single pass through `syncDependentVisibility(form)`
that reads the post-write state and explicitly toggles every
collapsible section.  This is the same set of show/hide rules
that the New-Show form's individual click handlers contain, just
expressed as a one-shot recompute instead of a chain of toggles.
Adding a new toggle-driven section in the future means adding both
the click handler (for normal user interaction) AND a line in
`syncDependentVisibility` (for the template-apply path).

**Form-submit isolation for the template buttons.**

Apply and Save-as-Template both live inside the
`<form id="add-show-form">` wrapper from `schedule/index.phtml`.
Even with `type="button"` on the buttons themselves, a bubbling
click event into the form was occasionally enough to leave the
form in a "mid-click" state where the subsequent Add-this-Show
click was discarded.  Both handlers now explicitly call
`event.preventDefault() + event.stopPropagation() + return false`,
and the Save-as-Template payload is built from
`$("#add-show-form").serializeArray()` (specific) instead of
`$("form").serializeArray()` (which would also include any sibling
forms the page happens to host).

**Out-of-scope / possible future work.**

* Editing template_data directly in the Settings UI (currently the
  only edit path is "open a show, modify, save with same template
  name") — could be added with a JSON-editor widget if operators
  ever need to tweak a single field without re-running the New-Show
  flow.
* Importing / exporting template JSON to disk for sharing between
  installations.
* Per-user template scoping with a `created_by` nullable column.

### 23.17 Webstream Default-Length with Seconds

**Status:** Shipped (2026-05-19, `Application_Model_Webstream` only).

**Operator goal.**  Bring the Webstream edit dialog's "Default
Length" field up to the same granularity the Line-Input dialog
already had — seconds — so operators can configure short, time-
critical stream entries (news jingles, sponsor IDs, sub-minute
breakaways) without rounding up to the next whole minute.

**Before / after.**

| | Input format | DB stored | Edit readback |
|---|---|---|---|
| Pre-2026-05-19 | `01h 05m` (regex `/^(?:(\d{1,2})h)?\s*(?:(\d{1,2})m)?$/`) | `HH:MM:00` (`%H:%I` written, Postgres `interval` pads) | `01h 05m` (`%Hh %Im`) |
| Now | `01h 05m 05s` (regex extended with optional `\s*(?:(\d{1,2})s)?`) | `HH:MM:SS` (`%H:%I:%S`) | `01h 05m 05s` (`%Hh %Im %Ss`) |

The "s"-group is **fully optional** so any pre-existing input
(`01h 05m`, `05m`, `30s`, `2h`) still validates — backwards-
compatible by operator decision 2026-05-19 (Frage 1).  The
Edit-dialog readback always renders all three components,
including a zero seconds tail, for visual consistency (operator
decision 2026-05-19, Frage 2a).

**DB.**  `cc_webstream.length` is a Postgres `interval` type
(see `schema.sql`).  It already round-trips `HH:MM:SS` end-to-end
regardless of the format string the application chose to write;
pre-2026-05-19 rows written as `%H:%I` come back from the driver
as `HH:MM:00` and parse identically in `getDefaultLength()`.  No
migration needed.

**Validation rule change.**  The pre-2026-05-19 validator
rejected length=0 with the message "Length needs to be greater
than 0 minutes".  The new validator computes total seconds and
rejects only the all-zero case, with the friendlier wording
"Length needs to be greater than zero" — so `30s` is now a valid
half-minute webstream entry.

**Scheduler / playout.**  No changes.  `Scheduler.php` reads
`$stream->getDbLength()` directly (raw `HH:MM:SS` from Propel,
not the human-readable string from `getDefaultLength()`), so the
seconds precision flows through to `cc_schedule.clip_length` and
the FfmpegStreamer naturally.

**Library list cosmetic note.**  `LibraryController` runs every
object's `getLength()` through `LengthFormatter::format()`.  The
formatter parses `HH:MM:SS.x` and re-formats it for display, but
the Webstream-specific `01h 05m 05s` string does not match its
regex and is therefore passed through unchanged — so the Library
list shows the same `HHh MMm SSs` format the Edit dialog uses.
This is consistent with the pre-2026-05-19 behaviour (Webstreams
already broke from the Tracks/Blocks/Playlists convention by
showing `HHh MMm` instead of `H:MM:SS.x`).

**Decisions log (2026-05-19).**

| Question | Decision | Rationale |
|---|---|---|
| Validator backwards-compat for `01h 05m`? | Yes — `s`-group optional | Avoid breaking every existing stream on next save |
| Edit readback: always three components vs. only when seconds > 0? | Always three (`01h 05m 00s`) | Visual consistency; operator expectation matches the displayed input format |
| Refactor scope — extract shared duration parser? | No, deferred | Three independent parsers exist (Webstream, Line-In `LineinController::_parseHmsToSeconds`, Smart Block in `SmartBlockCriteria`), each with a different I/O convention (`00h 00m`, `HH:MM:SS`, `HH:MM:SS` strict).  Unifying them is its own project; out-of-scope here |

**Files touched.**

* `frontend/legacy/application/models/Webstream.php` — five hot
  spots, all annotated with `RASTATIME 2026-05-19 — Section 23.17`:
  `getDefaultLength()` (readback format), `analyzeFormData()` (regex
  + 3-group capture, normalisation, error wording), `save()`
  (`%H:%I:%S` instead of `%H:%I`).

**Out-of-scope / possible future work.**

* Unify the Webstream, Line-Input and Smart-Block duration parsers
  into a single helper that accepts both human-readable
  (`01h 05m 05s`) and clock (`HH:MM:SS`) formats.  Today each of
  the three dialogs has its own validator; consolidating would
  remove the format-inconsistency between Library entries
  (Webstream shows `01h 05m 05s`; Tracks/Blocks/Playlists show
  `1:05:05.0`) but requires touching three live consumers and is
  not justified just for the seconds-precision request.
* Add a placeholder / help-text to the Webstream "Default Length"
  input showing the accepted format examples.  The Edit-dialog
  template (`webstream/webstream.phtml`) currently has no hint;
  the new format is only discoverable via the validation error.

### 23.18 Line-In Entries in Playlists

**Status:** Shipped (migration 0054, frontend + backend
2026-05-19).

**Operator goal.**  Make Line-In sources first-class playlist
members the same way Tracks, Webstreams and Smart Blocks already
were.  Until 2026-05-19 a Line-In could only be scheduled
*directly* into a Show timeline (`cc_schedule.linein_id`, added
Phase A 2026-05-12, migration 0047).  Operators wanted to bundle
Line-In intros / mic windows / interview slots into reusable
playlists alongside their tracks and webstreams so that a "Monday
Morning Show" playlist can carry "intro music → live mic → news
webstream → music block" as one composable unit.

**Data model.**

```sql
-- Migration 0054
ALTER TABLE cc_playlistcontents
  ADD COLUMN linein_id INTEGER DEFAULT NULL;
```

No hard FK to `rastatime_linein` — the same call as 0047 for
`cc_schedule.linein_id`: Django and Propel each manage their own
migration history, and putting cross-system FK constraints in
either side leads to drop-order problems on schema reset (and
confuses Propel's reverse-engineering tools).  Referential
integrity for the new column lives at the ORM layer on the Django
side; the SQL column itself is a plain nullable INTEGER.

**Two parallel type-enums that are easy to confuse.**

| Context              | type=0 | type=1 | type=2 | type=3 |
|----------------------|--------|--------|--------|--------|
| `cc_playlistcontents`| file   | stream | block  | **linein** ← new 2026-05-19 |
| `cc_schedule`        | file   | stream | linein | — |

The Scheduler maps between them when a Playlist is expanded into
a schedule (`Scheduler.php` `type === 'playlist'` branch, around
line 296):

```
playlist  type=0  ─→  schedule  type=0   (file)
playlist  type=1  ─→  schedule  type=1   (stream)
playlist  type=2  ─→  schedule  type=0   (block expands to files)
playlist  type=3  ─→  schedule  type=2   (linein)   ← new
```

The `cc_schedule` INSERT in `Scheduler::insertAfter()` then uses
the schedule-side type to populate exactly one of `file_id`,
`stream_id`, `linein_id` — the others stay SQL `null`.  The
type-discriminator overload between the two tables is unfortunate
historical baggage (the schedule-side type was rewritten when
line-in landed in Phase A and reused the `2` slot; the playlist-
side started counting at `3`) and is worth keeping in mind for
future feature work: changing one side does NOT automatically
change the other.

**Propel skip-regen pattern.**

`cc_playlistcontents` follows the same pattern as the other
RASTATIME-added columns (`cc_schedule.linein_id`,
`cc_webstream.input_gain_db`): the Propel model classes are NOT
regenerated.  Reading goes through `Application_Common_Database::
prepareAndExecute()` (raw SQL) — already needed for the multi-
table UNION in `Playlist::getContents()` anyway.  Writing the
common columns goes through Propel (`CcPlaylistcontents->save()`),
then a single raw-SQL `UPDATE … SET linein_id = …` populates the
new column after the insert returned an id.  This keeps Propel
regen out of the change list, which has been our policy across
every RASTATIME-added column to date.

**Files touched (per layer).**

| Layer | File | What |
|---|---|---|
| Schema | `backend/api/rastatime_api/legacy/migrations/0054_add_playlistcontents_linein_id.py` | ALTER TABLE ADD COLUMN |
| Model — write | `Application_Model_Playlist::buildEntry()` | new `linein` branch (raw SELECT from rastatime_linein, build $entry directly) |
| Model — write | `Application_Model_Playlist::insertPlaylistElement()` | type=3 + raw UPDATE to set linein_id after Propel save |
| Model — read | `Application_Model_Playlist::getContents()` | 4th UNION ALL arm joining rastatime_linein |
| Scheduler | `Application_Model_Scheduler` `type === 'playlist'` branch | new type==3 mapping → schedule type=2 |
| View | `application/views/scripts/playlist/update.phtml` | type==3 row renders disabled signal icon (no browser preview possible for a server-local hardware input) |

No frontend JS changes were necessary: the Library already
classified `ftype === "linein"` as `lib-stream` (same draggable
class as Webstream) and the toolbar / DnD code paths do not
filter by item type — the only blocker was the
`throw new Exception('Unknown file type')` in `buildEntry()`,
which is now handled.

**Default slot length.**  When the operator's Library record
left `rastatime_linein.length` NULL, the playlist entry defaults
to 30 minutes — same call the Scheduler's existing in-show
line-in branch makes.  The operator can override the duration by
editing the Line-In's "Default Length" in the Library before
adding it to the playlist.

**Fades.**  Line-In entries get fixed `00:00:00` fade-in/fade-out
in both `buildEntry()` and the Scheduler mapping — fades on a
live microphone input have no defined meaning (the source is
already mixed; there is no source-side ramp to apply).

**Out-of-scope / possible future work.**

* Per-entry custom slot length on the playlist row (today the
  duration is fixed to the Library default at add-time).  Would
  need a UI cue-editor for type=3 rows in `update.phtml`.
* Per-entry fade-in / fade-out for line-in entries (e.g. when
  the playout side gains a soft-cut path for live sources).
  Today fades are pinned to zero for line-in.
* Visual preview / level meter in the Library when a Line-In is
  selected — would help operators verify a device is actually
  delivering audio before they save it into a playlist.

### 23.19 Autoloading-Playlist Outro Reserve

**Status:** Shipped (2026-05-20, frontend `legacy/` only — no
schema, no API, no UI surface changed).

**Operator goal.**  When a show is configured with an Intro
Playlist + an Autoloading Playlist + an Outro Playlist, the three
should fit *inside* the show's slot in that order — Intro first,
Autoloading filling the middle, Outro at the end.  Before this
section the outro silently spilled past the show's end whenever
the autoplaylist's expansion happened to fill (or overflow) the
remaining time.

**Where the bug lived.**

`Application_Common_AutoPlaylistManager::buildAutoPlaylist()` ran
the three insertions sequentially:

1. Intro inserted at start of slot (always exactly one pass).
2. Autoloading playlist inserted in a `while`-loop — each pass
   either expands a static playlist (whose tracks have known
   lengths) or expands a smart block.  A smart block's
   "time-remaining" mode sizes itself against
   `ShowInstance::getSecondsRemaining()`, which returns
   `showDuration − currentScheduled` — i.e. the entire unfilled
   tail of the slot.
3. Outro inserted at the end as an unconditional append after the
   loop exited.

When only Intro + Auto was configured, the loop's
`getPercentScheduled() > 100` early-exit kept the slot from being
filled to the brim (the smart block's expansion clamped at the
remaining time, then the loop terminated), so no overbook was
visible.  When Outro was added, step 3 was a "best-effort
afterthought" — the upstream comment in the code even
acknowledged it: *"it will always overbook shows that have repeat
until full enabled because they will never have time remaining
for the outroplaylist to be added"*.

**The fix in four layers + one measurement step.**

1. **`AutoPlaylistManager`** measures the outro length by
   **trial-inserting** the outro immediately after the intro,
   reading the before/after delta of
   `cc_show_instances.time_filled` to capture the actual
   smart-block-expanded outro duration, then deleting the trial
   rows (`WHERE id > maxIdBefore`) and re-aggregating
   `time_filled` via the new
   `ShowInstance::refreshScheduleStatus()` helper.
   The trial-insert is necessary because
   `cc_playlist.length` reports `00:00:00` for any playlist
   that contains a smart block — Propel does not aggregate the
   smart-block contribution into the parent playlist's length
   column.  This was the source of an embarrassing v1–v3 chain
   of fixes that all relied on reading the length statically;
   see the bug-history block below.
   With the measured length in hand the auto-loop:
   * passes `outroLenSecs` as a `$reservedSecs` reserve into
     `addPlaylistToShow($pl_id, $checkPerm, $reservedSecs)`, and
   * terminates as soon as
     `$si->getSecondsRemaining() <= $outroLenSecs`
     (replaces the old `getPercentScheduled() > 100` check).

2. **`Application_Model_ShowInstance::addPlaylistToShow()`** gains
   an optional third parameter `$reservedSecs = 0` and forwards
   it to the scheduler via the new setter.  Existing callers
   (manual Library "Add to current playlist" toolbar button etc.)
   are unaffected because the default reserve is 0.

3. **`Application_Model_Scheduler`** gains
   `setReservedSeconds(int $n)` and a `private $reservedSecs = 0`
   member.  `retrieveMediaFiles()` now computes
   `$showLimit = max(0, $showInstance->getSecondsRemaining() - $this->reservedSecs)`
   before passing it to `$bl->getListOfFilesUnderLimit($showLimit)`
   for dynamic smart blocks inside playlist contents.  The
   `max(0, …)` clamp is defensive — a caller that over-reserves
   simply produces an empty smart-block expansion instead of a
   negative limit.

4. **`Application_Model_ShowInstance::trimTailToReserve(int $n)`**
   — RASTATIME 2026-05-20 v3.  Deletes `cc_schedule` rows from
   the tail of this show instance (highest-`starts` first, filter
   `starts > NOW() AT TIME ZONE 'UTC'` so already-playing or
   already-played tracks are never touched) until at least `$n`
   seconds of unscheduled tail remain.
   Called by the auto-loop *once*, immediately before the outro
   insertion.  This is the "post-trim" half of the fix: the
   pre-reserve in layer 3 covers the *fill-remaining* smart-block
   case, but two upstream paths ignore the `$showLimit` parameter
   and overbook the slot anyway —
   (a) static playlists (every track inserted at full length;
       `Scheduler::retrieveMediaFiles` foreach has no trim);
   (b) fixed-duration smart blocks (they honour their own
       `cc_block.length` limit, not `$showLimit`).
   `trimTailToReserve()` is the safety net that removes whole
   tail tracks until the outro fits.  Trade-off: a fixed-duration
   smart block whose last track does not fit gets that *whole*
   track removed (no mid-track cut), so the auto-content can be
   noticeably shorter than the configured smart-block length when
   tracks are long compared to the outro reserve.  Operators who
   want exact slot fill should use a fill-remaining smart block
   instead — the layer-3 reserve sizes that one perfectly.

**Edge case — outro length ≥ show slot.**

Operator-confirmed 2026-05-20 **v3** (revised again after the v2
test pass showed the "skip outro" semantics created a visible
38 s gap at the tail of every test slot): **the outro is always
inserted**, even when it overbooks.  Operator policy:
*Es ist besser, die Show ist überfüllt, als zu wenig befüllt*.
The edge-case branch now only zeroes the reserve (so the
autoplaylist fills the entire slot instead of bailing
immediately with `remaining ≤ outroLenSecs`), and the outro is
still inserted on top — overbooking the slot.  The overbook is
logged at `WARN` level so the operator can find the
misconfiguration in `legacy.log`.

**UI surface.**  Operator-confirmed 2026-05-20 (Q3):
**no UI hint** is rendered.  The behaviour is pure backend magic;
this section is the contract.

**Pre-2026-05-20 behaviour vs. now.**

| Configuration | Pre-2026-05-20 | After Section 23.19 |
|---|---|---|
| Intro only | OK | OK (unchanged) |
| Auto only | OK | OK (unchanged) |
| Intro + Auto (no Outro) | OK (loop stops at >100 %) | OK (loop stops at remaining ≤ 0) |
| Outro only | OK if outro ≤ slot | OK if outro ≤ slot (unchanged) |
| **Intro + Auto + Outro** | **Outro silently overbooks** | **All three fit inside slot** ✅ |
| Intro + Auto + Outro, Repeat-Until-Full | Worst case — Auto fills entire slot, Outro always overbooks | Auto terminates at `remaining ≤ outro`, Outro fits |
| Outro > slot | Outro overbooks, Auto fills slot first | **Auto fills slot, Outro inserted + overbooks + WARN logged** (operator policy: overfilled is better than underfilled) |

**Component map.**

| File | Change |
|---|---|
| `frontend/legacy/application/common/AutoPlaylistManager.php` | Trial-insert + roll-back outro length measurement (after intro), Throwable-catch fallback, edge-case skip (outro > slot), reserved-secs in loop, new termination check, `trimTailToReserve()` call before outro insert |
| `frontend/legacy/application/models/ShowInstance.php` | `addPlaylistToShow()` gains optional 3rd parameter `$reservedSecs = 0`; new `trimTailToReserve($n)` and `refreshScheduleStatus()` helpers |
| `frontend/legacy/application/models/Scheduler.php` | New `private $reservedSecs = 0`, `setReservedSeconds()` setter, `max(0, … - reservedSecs)` in `retrieveMediaFiles()` |

**Hot bug-history (2026-05-20).**

The first ship of Section 23.19 used
`new Application_Model_Playlist($outroplaylistid)->getDbLength()`
to read the outro length.  The wrapper has no `getDbLength()`
public method (the Propel call is on its internal `$this->pl`
member), so this raised a fatal `Error: Call to undefined
method` and the catch was `catch (Exception)` — which in PHP 7+
does NOT catch `Error`.  Result: every Intro+Auto+Outro show
left its entire slot empty for an hour of failed polls.  Two
small follow-ups landed the same day:
(a) read the length via `CcPlaylistQuery::findPK(...)
->getDbLength()` instead of via the wrapper, and
(b) widen the catch to `Throwable` so any future read failure
falls back to a no-reserve build instead of bricking the auto
path.  Test feedback also forced an edge-case revision (the v1
"outro > slot → keep outro, skip auto" decision was the wrong
way round; the operator wanted auto > outro priority — see
table above) and the addition of layer 4 (post-trim) for the
static-playlist / fixed-duration smart-block cases the
in-Scheduler reserve cannot cover.

A fourth hot-fix the same day swapped the safety filter on the
layer-4 tail-trim helper from `playout_status = 0` (which means
"overbooked", set by `updateScheduleStatus()` *after* the auto-
loop's inserts — in-slot future tracks have `playout_status = 1`,
not 0) to `starts > NOW() AT TIME ZONE 'UTC'`.  The original
filter matched zero rows in every realistic test, so the trim
helper silently did nothing and the outro continued to land
out-of-slot.  Lesson learned for future Postgres time-window
deletes: prefer a timestamp-based filter ("don't touch the
past") to a status-enum filter ("don't touch already-played")
unless we genuinely need the enum semantics — the enum is set
by code paths we do not control and means something different
than the safety goal.

A fifth hot-fix the same day (v4) replaced the static
`cc_playlist.length` read with a **trial-insert + roll-back**
measurement of the outro.  Empirical test on the operator's
8 "Tagesplaylist <Genre> Outro" playlists showed all 8 had
`cc_playlist.length = 0:00:00` because each carried one smart
block, and Propel does not aggregate smart-block contributions
into the parent playlist's length column.  With length=0 the
reserve was 0 and the layer-4 trim — even with the corrected
filter — was a no-op, so the outro continued to overbook the
slot.  The trial-insert approach captures the actual smart-
block-expanded outro length (modulo dynamic-block track-set
variance between the trial and final inserts, which is bounded
by the smart block's own length limit).  Lesson learned:
**any code that reads a length out of `cc_playlist` /
`cc_block` should expect 0 / NULL for smart-block-containing
rows and have a fallback path** — Propel's length aggregation
is not transitive across the playlist/smart-block boundary.

An eighth hot-fix (v6) added a defensive 5-second safety
margin on top of the measured outro length when computing the
reserve.  Operator testing on the "Time remaining in show"
autoplaylist smart-block variant showed a consistent 4 s
overbook: the SSP best-fit picker maximises subset sum ≤
target, but the Scheduler's later crossfade pass shifts the
real schedule timestamps by a few hundred ms per transition,
and those shifts do not line up exactly with what the SSP saw.
The margin sacrifices at most ~5 s of slot fill but eliminates
the overbook on the "Time remaining" path.  It does not affect
fixed-time-limit smart blocks (e.g. "Limit to: 9 minutes"):
those blocks ignore the reserve and run against their own
limit, so a 9 min autoplaylist in a 10 min slot will always
have ~60 s of unscheduled tail — by design, not a bug.

A ninth hot-fix (v7) briefly bumped the margin to 10 s after
the Auto+Outro variant still showed a 4 s overbook on a
smart-block outro (where the trial pass and the real pass
pick different tracks).  The operator immediately reverted
that policy: max-5 s margin is non-negotiable (any "silence"
tail audible to listeners must stay small).

A tenth hot-fix (v8) kept the margin at 5 s and instead added
a **post-outro cleanup pass**: snapshot `MAX(cc_schedule.id)`
before the real outro insert, then after the insert call
`ShowInstance::trimTailExcept($snapshot, 0)` — a variant of
`trimTailToReserve()` that filters by `id <= $snapshot` so it
only ever trims autoplaylist tail rows (never the just-
inserted outro rows).  The cleanup is **skipped** in the
"outro > slot" edge case because that branch deliberately
overbooks (operator policy: oversized outro is a config
choice, not a bug to fix).  Worst case after v8: an
unusually large trial-vs-real divergence on a smart-block
outro produces an autoplaylist that is a few tracks shorter
than ideal — but the show never overbooks.

A sixth and seventh hot-fix landed together the same day (v5):
**`cc_files.is_scheduled` cleanup after the trial insert**, and
**edge-case revision: always insert the outro** even when it
overbooks.  The trial-insert in v4 went through
`Scheduler::insertAfter()`, which flips
`cc_files.is_scheduled = TRUE` for every file it adds.  The
roll-back DELETE on `cc_schedule` did NOT touch the
`cc_files` flag, so the outro pool ended up marked
"already scheduled" — autoplaylist smart blocks that read the
flag later were picking from a poisoned pool and the
autoplaylist effectively shrank.  v5 snapshots the TRUE-set
before the trial, then on roll-back resets the flag for any
row that is TRUE but not in the snapshot, before deleting the
trial schedule rows.  Order matters: drop the flag first so a
concurrent reader never sees `is_scheduled = TRUE` without a
backing `cc_schedule` row.  The same release reverted the
"skip outro when outro > slot" edge-case behaviour to "always
insert the outro" (operator policy 2026-05-20:
*Es ist besser, die Show ist überfüllt, als zu wenig
befüllt*).  Lesson learned for future Scheduler callers that
roll their own roll-back: **the
`Scheduler::insertAfter()` → `BasePeer::doUpdate(is_scheduled)`
side effect is implicit and easy to miss**; any caller that
deletes schedule rows it just inserted must also reset the
`cc_files.is_scheduled` flag, or smart-block selection
downstream will silently misbehave.

**Why not change `getSecondsRemaining()` itself?**

That would have been simpler, but `getSecondsRemaining()` is read
by lots of other code paths (the Show Builder UI overlap warning,
the dashboard "minutes remaining" display, the trim-overbooked
helper, …) and quietly subtracting a reserve from all of them
would be a much larger surface change.  Passing the reserve only
through the one Scheduler call that needs it keeps the blast
radius small and lets `getSecondsRemaining()` keep its existing
"unscheduled tail in seconds" contract.

**Two "by-design" behaviours that look like bugs but are not.**

1. **Deterministic Smart-Block track selection at fixed time
   limits.**  `Block::getListOfFilesUnderLimit()` runs through
   `SSPSolution::solve($tracks, $target)` (Block.php
   l. 1942–1992) when the smart block uses a time-based
   limit + random sort + `overflow_tracks = 0`.  The solver
   shuffles the track list 50 times and runs a greedy fill +
   local improvement against each shuffle, then returns the
   subset whose summed length is closest to (but ≤) the target.
   With a pool that has one near-optimal 2-track subset
   (e.g. *Dogs* 4:22 + *Roxanne* 4:30 ≈ 9 min target), the
   solver lands on it on essentially every run regardless of
   the shuffle.  Operators who want more variety should pick
   "Time remaining in show" instead of a fixed minutes limit —
   the time-remaining path takes whatever shuffle the SSP
   produces in the trial that filled the largest fraction of
   the slot, which has more degrees of freedom.

2. **Fixed-time-limit autoplaylist leaves a tail gap.**  A
   smart block configured "Limit to: 9 minutes" produces ~9 min
   of content regardless of the show's slot length — that's
   the operator's stated cap, not a bug.  In a 10 min slot
   this leaves ~60 s of unscheduled tail (~9 min content +
   outro + safety reserve = ~9 min 40 s, then a ~20–60 s gap
   to slot end).  If the operator wants a fully filled slot,
   the autoplaylist's smart block must use
   "Limit to: Time remaining in show" instead.  The reserve
   mechanism (layer 3) keeps that variant safe inside the
   slot; the fixed-limit variant is intentionally bounded by
   its own limit.

**Out-of-scope / possible future work.**

* Same reserve mechanism for the **Intro** playlist when the
  autoplaylist insertion happens before the intro for some
  reason.  Today the order is hard-coded Intro → Auto → Outro,
  so this would only matter for a future "Outro before Intro"
  configuration that nobody has asked for.
* A "weaken SSP determinism" mode that adds randomness to the
  best-fit picker so the same track combination is not picked
  on every run when the optimal subset is unique.  Today the
  operator can work around this by switching to
  "Time remaining" limit.  A future option could pick from the
  top-N best fits rather than the strictly best.
* A "best-effort outro shortening" mode that automatically trims
  the outro to fit when the configured outro is longer than the
  remaining tail after Auto.  Today the over-long outro is
  skipped entirely (Section 23.19 v2 edge case) and the operator
  gets a `WARN` log line; auto-trimming would silently mutate
  operator content and is therefore deliberately *not*
  implemented.
* Per-show override of the reserve granularity (e.g. "leave at
  least 30 s gap before outro for clean transitions") — would be
  one more `cc_show` column; not requested.

**Addendum 2026-10-01 - the exact fill replaces the reserve (operator
specification).**  The operator's rule: intro first, outro second, the
autoloading playlist third, each against the remaining show time,
never overbooked, the last row at most 4 s before the end.  Two findings
against the v8 build above: (1) the remaining time was the sum of the
clip lengths (`cc_show_instances.time_filled`) - since the pair-based
layout of 2026-09-29 the rows overlap by their crossfade, so a show
"100 % full" by sum ended Σ overlaps early (15 music tracks ≈ 42 s of
silence before the outro); the 5-s margin came on top.  (2) The
post-outro cleanup deleted rows by raw SQL without a re-layout, leaving
a hole before the outro.

`AutoPlaylistManager::fillInstance()` now plans with the scheduler's
own pair rule: `chainEnd()` lays a row list out as
`Scheduler::calculateCrossfades` would (`crossfadeOverlapBetween`),
`expandPlaylist()` turns a playlist into the rows it would schedule
(files, static blocks, dynamic blocks via `getListOfFilesUnderLimit`
against the laid-out budget), `insertFitting()` takes the longest
prefix that ends before the show's end - strictly in order, stopping
at the first item that does not fit (variant a) - and inserts it
through the new `Scheduler::scheduleFilesAfter()` (prepared rows,
playlist cue points kept, one transaction).  Order: intro after row 0,
outro after the last row, autoloading after the intro's last row (the
outro shifts later as the scheduler re-lays), then up to four top-up
rounds with the playlist's "time remaining" blocks against the gap
that is left.  No trial insert (no `is_scheduled` poisoning, no
measurement variance), no margin, no trim: `trimTailToReserve` /
`trimTailExcept` are removed, `setReservedSeconds` stays as an unused
scheduler option.  "Repeat until full" repeats the autoloading pass
while it adds rows.

A "time remaining" smart block fills by the SUM of its tracks, so a
pick that meets the budget ends (tracks × overlap) early.
`expandPlaylist` picks up to eight times, each with the budget raised
by the overlap of the previous pick (computed with the real neighbour
rows: the join to a jingle is 0, to music 3 s), and keeps the pick
whose laid-out length comes closest to the budget without exceeding
it; the solver (`SSPSolution`, 50 randomised trials) decides the rest.
Rehearsals on temporary instances (`C:/Temp/optd/ap_fill_test.php
--live`, show 231/232/237/229/230, 8-60 min): 0.0-3.0 s free at the
end in most runs, about 6 s at worst, never an overbook; the 65-min
webstream of test outro 49 is left out as "does not fit".

**Addendum 2026-10-26 - a filler outro follows the content.**  An outro
playlist that contains a "time remaining" smart block (the station's
"Tagesplaylist ... Outro" fillers, alone or behind an outro jingle) is
no fixed end: placed first (step 2) it filled the whole slot and the
autoloading content found no room (23 shows; "Vinyl Hour 247", 59:53
in 60 min, and four shows since 2026-10-23 without any content).
`fillInstance()` now inserts such an outro as step 5, after the content
and the top-up rounds, in its own order against what is left - the
LibreTime order (content, outro jingle, music to the end).
`playlistContainsRemainingBlock()` decides; fixed outros keep step 2.

**Addendum 2026-10-26 (2) - the overrun rule.**  Variant a left the first
item that did not fit out; for an episode show that emptied the show and
Auto DJ filled it (seven shows since 2026-10-23, three of them 0.2-1 s too
long).  The delayed start could not help: it reacts to an overbooking
(`ShowShiftService`, content end past the slot end, next show ticked) and
the exact fill never overbooked.  `insertFitting()` now still accepts that
item as the last row (an overbooking) when `overrunReason()` allows it: a
single item (playlist file / webstream / line-in, static block, block
limited by items) before a directly following show with
`allow_delayed_start` (`nextShowMaySlide()`, gap < 1 s) or within
`OVERRUN_TOLERANCE_SECS` (5); an item of a block with `overflow_tracks`
before such a show or when at least half of it plays before the end.  In
front of rows that stay at the end (a fixed outro) only the sliding next
show allows it.  `expandPlaylist()` tags dynamic-block candidates with
`timed` (time-limited block) and `overflow`.  The overrun is then either
absorbed by the delayed start (A extended, B slid) or cut at A's end like
any overbooking.

### 23.20 Auto DJ

**Status:** Shipped (2026-05-21, frontend `legacy/` only — no
schema, no API, no playout-side change).

**Operator goal.**  Eliminate two manual chores: (a) filling
calendar gaps between operator-scheduled shows, and (b) topping
up shows that the autoplaylist build left incomplete.  Both run
automatically on the same 60 s poll the existing
`AutoPlaylistManager` already uses, so the operator's only
touch-point is the new Settings → Auto DJ page.

**Operator decisions (2026-05-21, Q1–Q7).**

| Question | Decision |
|---|---|
| **Q1** Gap-search window | next 1 h only (same window AutoPlaylistManager uses for autoplaylist builds) |
| **Q2** Max length of an auto-created show | 12 h (single show per gap; if a gap is larger only the first 12 h are filled) |
| **Q3** Show owner | first admin (`Application_Model_User::getFirstAdmin()`) — the auto-create code path runs in a `Zend_Auth` admin-context swap so the existing ShowService permission check passes regardless of who originally triggered the poll |
| **Q4** Auto-created show name | the configured `auto_dj_show_name` verbatim, no timestamp suffix |
| **Q5** Fill-pass insertion point | end of existing schedule (uses the standard `ShowInstance::addPlaylistToShow()` "after-last" path) |
| **Q6** Templates | not used — only the 5 settings fields; `record = false` is hardcoded for auto-created shows so the operator can never accidentally fill the disk with auto-DJ recordings |
| **Q7** Minimum gap | 60 s — gaps shorter than that are left alone (typical "show-to-show breathing room" should not get a 30 s pseudo-show) |

**Data model.**

No schema change.  Ten new `cc_pref` keys (five from v1 plus
five additional show-detail defaults from v2):

| Key | Type | Default | Meaning |
|---|---|---|---|
| `auto_dj_enabled` | bool-as-string | `false` | master on/off |
| `auto_dj_show_name` | string | `"Auto DJ"` | name for auto-created shows |
| `auto_dj_playlist_id` | int | NULL | filler playlist (cc_playlist.id) |
| `auto_dj_fill_any_show` | bool-as-string | `false` | enables runFillPass() |
| `auto_dj_logo_path` | string | empty | absolute path to default logo |
| `auto_dj_show_url` | string | empty | default URL pre-stamped on each auto-created show |
| `auto_dj_show_genre` | string | empty | default genre |
| `auto_dj_show_description` | string | empty | default description |
| `auto_dj_show_bg_color` | string (6-hex) | empty | default background colour (no leading `#`) |
| `auto_dj_show_text_color` | string (6-hex) | empty | default text colour (no leading `#`) |

Helpers in `Application_Model_Preference` follow the existing
`Get*` / `Set*` pair pattern.

**Service-layer architecture.**

```
AutoPlaylistManager::buildAutoPlaylist()
├── AutoDjService::runPrePass()           ← Section 23.20, pre-hook
│   ├── findNextGap(now, now+1h, ≥60 s)
│   └── createGapFillingShow(gap, playlist_id)
│       └── withAdminContext(
│             ShowService::addUpdateShow(showData)
│           )
├── [existing per-show autoplaylist build loop — Section 23.19]
└── AutoDjService::runFillPass()          ← Section 23.20, post-hook
    └── for each upcoming-1h instance with tail > 5 s:
        ShowInstance::addPlaylistToShow(playlist_id, checkPerm=false, reserve=0)
```

Both passes are no-ops unless `auto_dj_enabled = true` *and*
`auto_dj_playlist_id` is set.  `runFillPass()` further requires
`auto_dj_fill_any_show = true`.  Each pass is wrapped in
`try { … } catch (Throwable)` in the AutoPlaylistManager caller
so a crash in either Auto-DJ branch can never block the
normal autoplaylist build for other shows.

**Why ShowService instead of direct Propel writes?**

Programmatic show creation needs to touch `cc_show`,
`cc_show_days`, `cc_show_hosts`, `cc_show_rebroadcast` and
`cc_show_instances` in a single transaction; the
existing `ShowService::addUpdateShow()` already orchestrates
that correctly (including timezone conversion, the
`storeInstanceIds`/`delegateInstanceCreation` sequence, and the
RabbitMQ schedule-push).  Re-implementing that in
`AutoDjService` would have duplicated several hundred lines
of validation and edge-case handling.  The only friction is
the `if (!$currentUser->isAdminOrPM()) throw …` guard at
the top of `addUpdateShow()`, which we side-step with a
small `withAdminContext()` helper.

**v1 → v2 → v3 — three attempts at the show-create path.**

v1 used `ShowService::addUpdateShow()` and wrote the admin
identity straight into the current session adapter
(`Zend_Auth::getInstance()->getStorage()->write($info)`).
The polling-job context (`PageLayoutInitPlugin`) had read the
session but had not opened it for writing, and Zend's strict-
mode session guard threw on every write attempt:
*"You must explicitly start the session with Zend_Session::start()
when session options are set to strict."*  Every poll logged a
`WARN`; gap-filling shows were never created.

v2 kept the ShowService approach but swapped the *auth-storage
adapter itself* for a `Zend_Auth_Storage_NonPersistent`
(in-memory only) and restored the original adapter via
`try { … } finally { … }`.  Fixed the explicit session-write
in the identity swap.  Did NOT fix the symptom: ShowService
internally calls `UserService::__construct` (which reads
auth-storage — still OK with NonPersistent), `RabbitMq::PushSchedule`
and intro/outro lookup helpers — at least one of those touches
`Zend_Session_Namespace` and the strict-mode guard fires again.
The poll continued to log the same WARN; no shows created.

v3 abandons the ShowService dependency entirely and writes the
three required rows (`cc_show` + `cc_show_days` +
`cc_show_instances`) via Propel setters in a single transaction.
These are the only rows AutoPlaylistManager's
`_upcomingAutoPlaylistShows()` query and the calendar
event-feed need to find the show — no hosts, no rebroadcasts,
no linked-show machinery, no RabbitMQ publish, no
intro/outro override lookups.  Auto-DJ shows are intentionally
bare filler, so the simpler path is also semantically the
right one.  `withAdminContext()` deleted; no auth-storage
manipulation needed because the direct Propel path never
queries the current user.  Pattern worth remembering: for any
"background job that needs to create an admin-only resource"
case in this codebase, prefer the direct Propel path over an
auth-context swap — the session-strict-mode guard fires at
multiple unexpected internal call sites of the Service
classes.

**Gap detection (`findNextGap`).**

Single SQL query against `cc_show_instances` for the lookahead
window, ordered by `starts`.  A cursor walks the instances
front-to-back; the first gap between the cursor and the next
instance's `starts` that is ≥ `MIN_GAP_SECS` (60 s) is
returned.  A "tail gap" between the last instance's `ends`
and the lookahead end is considered if no inter-show gap
was found.  Only one gap is returned per call — the operator-
defined "one new show per poll" rule (Q1).  No locking is
needed: the next poll naturally picks up the next gap after
the just-inserted show has materialised in
`cc_show_instances`.

**Show creation data (`createGapFillingShow`).**

```
add_show_name             ← Preference::GetAutoDjShowName()
add_show_has_autoplaylist ← 1
add_show_autoplaylist_id  ← Preference::GetAutoDjPlaylistId()
add_show_autoplaylist_repeat ← 1   (so the build loop fills the slot)
add_show_record           ← 0      (Q6 — hardcoded off)
add_show_repeats          ← 0      (non-repeating, single occurrence)
add_show_linked           ← 0
add_show_start_date       ← gap['starts']->format('Y-m-d')   (UTC)
add_show_start_time       ← gap['starts']->format('H:i')      (UTC)
add_show_duration         ← min(gap_secs, 12h) → "HH:MM"
add_show_timezone         ← 'UTC'
add_show_intro_playlist_id ← 0  (use the global default)
add_show_outro_playlist_id ← 0  (use the global default)
```

The logo path (if configured) is written directly to
`cc_show.image_path` after `addUpdateShow()` returns the new
show id, because the standard show-image upload flow is a
second AJAX request from the operator's browser — not
available in the polling-job context.

**Fill-pass scope.**

SQL:
```sql
SELECT si.id FROM cc_show_instances si
WHERE si.starts > NOW()
  AND si.starts < NOW() + INTERVAL '1 hour'
  AND si.modified_instance = FALSE
  AND EXTRACT(EPOCH FROM (si.ends - si.starts) - COALESCE(si.time_filled, INTERVAL '0')) > 5
```

For each match: `addPlaylistToShow($playlist_id, false, 0)`.
`checkUserPerm = false` because we're in a polling-job
context; `reservedSecs = 0` because the fill-pass runs *after*
any outro the show has, so no extra reserve is needed.

**Settings UI.**

`PreferenceController::autoDjAction` renders `preference/auto-dj.phtml`,
which is a single `<form>` POST-back-to-self plus two
sibling AJAX endpoints for the logo:

* `Preference/auto-dj-upload-logo` (multipart POST, replaces the
  current logo and writes the resulting path to
  `cc_pref.auto_dj_logo_path`)
* `Preference/auto-dj-remove-logo` (one-line: clears the cc_pref
  entry; the file on disk is left in place so a re-upload of
  the same filename doesn't collide)

**Component map.**

| Layer | File | Purpose |
|---|---|---|
| Preferences | `application/models/Preference.php` (5 new getter/setter pairs) | cc_pref-backed Auto-DJ settings |
| Service | `application/services/AutoDjService.php` (NEW) | runPrePass / runFillPass / findNextGap / createGapFillingShow / withAdminContext |
| Hook | `application/common/AutoPlaylistManager.php` | calls pre-pass before + fill-pass after the per-show build loop |
| Controller | `application/controllers/PreferenceController.php` (3 new actions) | autoDjAction + autoDjUploadLogoAction + autoDjRemoveLogoAction |
| View | `application/views/scripts/preference/auto-dj.phtml` (NEW) | settings form + inline JS for the logo upload AJAX |
| Navigation | `application/configs/navigation.php` | new "Auto DJ" entry under Settings |

**Edge cases and lessons learned.**

1. **Polling races.**  Two PageLayoutInitPlugin polls cannot
   land within `AUTOPLAYLIST_POLL_INTERVAL_SECONDS` of each
   other (`hasAutoPlaylistPollIntervalPassed()` guards that
   for the whole autoplaylist build, including our hooks).
   So no separate Auto-DJ lock is needed; the existing
   `auto_playlist_poll_lock` covers us.

2. **Empty admin database.**  If the system somehow has no
   admin user (e.g. fresh install with only DJ-type users),
   `getFirstAdmin()` returns NULL and `withAdminContext()`
   throws.  Caught in `runPrePass()` and logged at WARN;
   neither Auto-DJ nor the rest of `buildAutoPlaylist()`
   crashes.

3. **No playlist selected.**  Pre-pass and fill-pass both
   early-return when `auto_dj_playlist_id` is NULL or 0 — no
   surprise show creation.

4. **12 h cap.**  If the gap is larger than 12 h (e.g. an empty
   weekend), the auto-created show fills the first 12 h and
   the rest stays empty.  Next poll the cursor finds the next
   gap (= the rest of the weekend) and creates another 12 h
   show.  Effectively chunks long gaps into 12 h blocks.

5. **Race with operator-scheduled show.**  Operator schedules
   a manual show in a calendar gap between two polls.  Next
   poll the gap is gone → `findNextGap` returns null → no
   surprise show.  Conflict-free.

6. **Show name uniqueness.**  Per Q4 every auto-created show
   has the same name.  Operator can identify them in the
   calendar by that constant name; if they prefer
   timestamp-uniqueness later, a one-line change in
   `createGapFillingShow` is enough.

**Out-of-scope / possible future work.**

* Per-weekday autoplaylist (e.g. "Rock on Saturday nights, Jazz
  on Sunday mornings").  Today there is only one global
  auto_dj_playlist_id.
* Random rotation of multiple playlists (would still need a
  Smart Block to pick tracks; could just be a Smart Block over
  multiple playlists, no Auto-DJ change required).
* Operator confirmation before auto-creating a show.  Today the
  show appears in the calendar without prompt; a future opt-in
  "preview mode" could surface "5 gaps detected, 1 show would
  be auto-created — proceed?" instead.
* Auto-DJ-show colour theme (a dim grey background to make them
  visually distinct from operator shows).  Currently they use
  the calendar default colour.
* Recording opt-in.  Today `record = false` is hardcoded; a
  future preference could re-expose it for operators that
  intentionally want auto-DJ recordings.

---


**Addendum 2026-10-26 - the fill-pass waits for the show's own fill.**
The autoloading build and the fill-pass both select instances starting
within the next hour, but the fill-pass queries later in the same
cycle: when the 1-h mark falls between the two queries, the fill-pass
sees an empty instance the build has not seen yet and fills it with
the Auto-DJ playlist; the build then finds it full (2026-10-26
15:00:00 / 15:01:30, "Vinyl Hour").  The fill-pass query now skips
instances of autoloading shows whose `autoplaylist_built` is still false
- which also keeps it away from request and traffic-alert shows, which
the build deliberately never marks built - and repeat instances without
`filled_from_instance_id` while `RepeatFillService` may still copy into
them (start more than `RECORDING_WAIT_MARGIN_SECONDS` away).
### 23.21 Smart Block: Exclude-Played-Lately Filter

**Context.**  Even with the existing `only_unplayed` toggle
(Section 23.x), operators repeatedly hit the case where a
smart block was supposed to avoid *recent* plays without
forbidding *every* prior play.  The classic pattern:

> "Pick 30 minutes of pop music, but no track that already
> aired in the last 4 hours."

`only_unplayed` was too strict (excludes a track forever once
it has aired once); the existing time-based criteria
(`played_within`) was an inclusive filter, not an exclusive
one.  Operators worked around it by manually editing a
playlist after each rotation cycle.

**Decision.**  Add a third pool-restriction toggle to the
Advanced section of the Smart Block dialog, named
`Exclude tracks played lately`, with a companion
hours-back input.  The filter expands to

```sql
cc_files.lptime IS NULL OR cc_files.lptime < NOW() - INTERVAL 'N hours'
```

where N is the operator-set hours window.  `IS NULL`
(never-played) tracks are explicitly **included** by operator
decision 2026-05-21 — a never-played track cannot have been
played "lately", so it would be perverse to exclude it.

**Persistence.**  No schema change.  Two new rows in
`cc_block_criteria`:

| criteria | value |
|---|---|
| `exclude_played_lately` | `0` or `1` (master flag) |
| `exclude_played_lately_hours` | `1..8760` (the window) |

The hours value is persisted even when the master flag is
off so toggling the flag back on restores the operator's
last typed value.  Server-side clamp to `[1, 8760]` in
`Block::saveSmartBlockCriteria()` as defence-in-depth
against hand-crafted POSTs.

**Validation.**  Two-layer:

1. **Form-side** (`SmartBlockCriteria.php`): `Zend_Validate_Int`
   + `Zend_Validate_Between(1, 8760)`.  Allow-empty + not
   required so a deactivated checkbox + empty field passes
   cleanly.
2. **Server-side** (`Block.php`): re-clamps and defaults to
   24 h if the form-validator was somehow bypassed.

**UX.**  Two separate dl-rows mirroring the podcast
Auto-Expiry pattern (operator request 2026-05-22): the
first row holds the master checkbox; the second row (own
label `Exclude tracks played in the last hours:` + own
input) is hidden by default and shown only when the master
is on.  Initial visibility is computed server-side from the
persisted checkbox value so the second row does not flash
visible before `smart_blockbuilder.js` takes over.  Runtime
toggle handled by the JS via `#sp_exclude_played_lately_hours_wrap`
selector on the second dl element.  On first toggle-on the
hours input auto-fills with 24 so the active state is
never visually empty.  Earlier 2026-05-21 iterations
(single-line `[x] label: [input] hours` and stacked
inline-block inside one dd) were both rejected by the
operator as visually too dense — the row pair is the
final layout.

**Bug fix 2026-05-22 — WHERE-OR grouping.**  The first
shipping cut of this filter appended its WHERE string
without outer parens around the `IS NULL OR < INTERVAL`
pair.  When the operator's Search Criteria already used
`addOr()` (typical case: "Genre is X or Y or Z"), SQL
operator precedence (AND > OR) re-parsed the assembled
WHERE as

```sql
... (... OR last_genre AND lptime IS NULL) OR (lptime < INTERVAL ...)
```

— letting every track with `lptime` older than the window
slip back in regardless of genre.  Pool count
*grew* instead of shrank when the filter was toggled on.
Fix: wrap the OR-expression in explicit parens so it
remains a single conjunctive group.  The two existing
pool-restriction toggles (`only_unplayed`,
`only_with_expiry`) are single-atom predicates so they
were not affected by the same trap — but the lesson for
any future raw-SQL `->where()` filter is: **always wrap
multi-clause expressions in explicit parens** because
Propel does not group them for you.

**Compositional behaviour.**  The filter is a single
additional `->where()` call on the Propel query, so it
composes naturally with every other criterion.  Common
pairings:

| Configuration | Effect |
|---|---|
| `Exclude played lately: 4 h` + `Sort: Random` | Fresh-rotation auto-build for a one-hour show |
| `Exclude played lately: 168 h` (1 week) + `Genre = News` + `Earliest expiry first` | Weekly news rotation with shortest-lived items first |
| `only_unplayed` + `Exclude played lately: 24 h` | Redundant — `only_unplayed` already implies "never played", the lately filter is a no-op subset.  Allowed for clarity; no error. |

**Out-of-scope.**  A per-show "lately" window (different
hours for different shows using the same block) would
require either per-show smart-block overrides or a
template-style copy-on-edit, neither of which exist in
RASTATIME today.

**Files touched.**

* `frontend/legacy/application/forms/SmartBlockCriteria.php`
* `frontend/legacy/application/models/Block.php`
* `frontend/legacy/application/views/scripts/form/smart-block-criteria.phtml`
* `frontend/legacy/public/js/airtime/playlist/smart_blockbuilder.js`
* `CHANGELOG.md` + `docs/manual/{en,de,fr,es}/LIBRARY.md`

---

**Addendum 2026-10-23 - minutes, and picks of the same expansion.**
Operator request: a window of 30 minutes.  The window of both filters
is now stored in **minutes**: criteria rows `exclude_played_lately_minutes`
and `exclude_artists_lately_minutes` (both within VARCHAR(32)), range
`1..525600` (`Block::EXCLUDE_MAX_MINUTES`), default `1440` (the old 24 h).
Old `*_hours` rows stay readable: `Block::excludeWindowMinutes()` returns
the minutes row, else hours x 60, else the default, and every consumer
(the SQL `INTERVAL 'N minutes'`, the within-block spread, the form value,
the export) goes through it; the next save writes minutes rows (the save
deletes all criteria rows of the block first).  No migration.  Form
elements / ids `sp_exclude_played_lately_minutes` and
`sp_exclude_artists_played_lately_minutes`, inline label "... in the last
N minutes" (`minutes` is an existing gettext string).  Import/Export
writes `*_minutes` keys and still reads `*_hours` keys (x 60).

Second part: a playlist is expanded **block by block in memory** and
inserted afterwards (AutoPlaylistManager::expandPlaylist,
Scheduler::retrieveMediaFiles), so the planned-rows part of the filter
(2026-10-16) could not see what an earlier block of the same expansion
picked - the two "Dayteaser" blocks of one BBC News playlist chose the
same teaser.  The fill context now carries the file ids gathered so far
(`Block::setPickedInFill()`, reset with `setFillContext()` /
`clearFillContext()`); with the tracks filter on they are excluded
(`cc_files.id NOT IN (...)`), with the artists filter on their artists
are.  Both expansions register the ids before every dynamic pick.
Side effect to know: late in the day the "fits today" teaser pool can be
a single file, then the second block picks nothing instead of a repeat.

### 23.22 Public Now-Playing Embed Widgets

**Context.**  Stations want a small, drop-in "what is on
air right now" surface for their public homepage that does
not require any of the visitor-side machinery RASTATIME's
internal Dashboard depends on (login, jQuery 1.x, full
Angular bootstrap, large now-playing payload).  The
existing `/embed/player` and `/embed/weekly-program` cover
the audio player and the seven-day schedule grid, but
neither shows the current item.

**Decision.**  Two new iframe-only widgets sharing one
data feed.  iframe (not JS-snippet) because:

* Same-origin context inside the iframe sidesteps CORS
  entirely — the JS poll fires against the station's own
  host, regardless of where the embedding page lives.
* No JS-conflict risk with the embedding page's stack
  (which may itself be jQuery-heavy or React-based).
* Drop-in deployment for non-technical operators (paste
  HTML, done).

The widgets are intentionally **public**: no API key, no
session cookie.  This is safe because the exposed payload
is limited to show / track name + start/end timestamps
— the same data a listener would see in the audio
player's `now-playing` overlay anyway.  Listener counts,
source-switch state, operator names, recording state and
internal IDs are NOT exposed.

**Endpoint surface.**

```
GET /embed/now-playing-show?theme=...&cache=...&timezone=...
GET /embed/now-playing-track?theme=...&cache=...&timezone=...
GET /embed/now-playing-data?cache=...&timezone=...
```

The first two return self-contained HTML pages (CSS + JS
linked from `public/`).  The third returns JSON with the
trimmed Now-Playing payload that both widgets poll.

**Data pipeline.**

`Application_Model_Schedule::GetPlayOrderRange()` — the
same call that backs `/api/live-info` — provides the
station's `shows.current/next` + `tracks.current/next`.
EmbedController's `_slimShow` / `_slimTrack` helpers strip
that down to the four fields the widgets actually render
(name/label + starts + ends + timezone-normalised ISO
strings).  Final JSON payload size: ~1-2 kB rather than
the ~20 kB live-info response.

**Caching strategy.**

Two layers, both keyed on the operator-set `cache=N`
parameter (10–3600 s, default 60):

1. **Server-side HTTP headers**: `Cache-Control: public,
   max-age=N` + matching `Expires` header on every
   widget response.  Apache and any CDN in front cache
   the response identically.
2. **In-iframe JS polling cadence**: matches `N` (with
   ±10 % jitter so massively-deployed widgets do not
   synchronise their backend hits to the second).  Each
   poll hits the browser cache first; only after `N`
   seconds does it actually round-trip to the backend.

**Staleness compensation.**

The in-iframe JS holds the absolute end-time of the
current item as an ISO string (from the most recent
payload).  Per second it computes the remaining duration
client-side; when the remaining duration crosses zero
(item ended) the JS fires an immediate out-of-band poll
to grab the new "current" item.  Net effect: even with
`cache=300` (5 min server cache), the widget flips to
the next track within ~1 s of it actually starting.

**Theming.**

Three CSS modes selected via `?theme=`:
- `auto` (default) — `prefers-color-scheme` media query
- `dark` — light text, transparent background
- `light` — dark text, transparent background

Background is always transparent so the widget integrates
with whatever the embedding page's layout is.  Font stack
defaults to the embedding page's system font.

**Files touched.**

* `frontend/legacy/application/controllers/EmbedController.php`
  — three new public actions + private payload helpers
* `frontend/legacy/application/views/scripts/embed/now-playing-show.phtml`
* `frontend/legacy/application/views/scripts/embed/now-playing-track.phtml`
* `frontend/legacy/public/css/embed/now-playing-widget.css`
* `frontend/legacy/public/js/airtime/embed/now-playing-widget.js`
* `CHANGELOG.md`
* `docs/manual/{en,de,fr,es}/WIDGETS.md` (new chapter in
  all four languages) + master `USER_MANUAL.md` TOC updates

**Out-of-scope / planned for later widget waves.**

* Welle 1 / second half: Next Shows + Latest Shows widget
  (by show-name filter)
* Welle 2: Weekly Program polish (±2-Wochen-Buttons,
  link-embedding) + Day/2-Day/Week view switcher
* Welle 3: Track History widget with date-range search

All tracked in `BACKLOG.md`.

**Addendum 2026-09-30 - the show image as the fallback cover.**  The
operator asked for a cover on webstreams and line-ins "shown in the
stream".  The Icecast stream itself carries text metadata only, so a
picture can appear only where RASTATIME renders: the player, the
now-playing widgets, the radio page.  Rather than a new image per
source (columns on cc_webstream and rastatime_linein, two upload forms,
a serving endpoint), the widgets fall back to the image the running
SHOW already has (`cc_show.image_path`, `/api/show-logo?id=`): the
now-playing payload's `show.current` carries `id` and `hasImage`, and
`paintCover()` in the player and in now-playing-widget.js takes the
track's artwork first, else the show image, else nothing.  The
show-logo endpoint answers a missing file with a redirect to the
station logo, never with 0 bytes, so the <img> cannot hang (the trap
the artwork endpoint has).  The image is served as uploaded - no
thumbnail - which the manual says to keep modest.  A per-source cover
stays an option on top of this (declined for now as not needed).

**Addendum 2026-10-01 - the player follows the Stream Label; the default
cover.**  The Stream Label (Settings → Streams, `stream_label_format`:
0 Artist - Title, 1 Show - Artist - Title, 2 Station name - Show name)
is the operator's decision which level the listener sees; the player's
picture and headline now show the same level.  With 2 the headline is
the show, the station name sits underneath, the *Next* line names the
next show, and the cover chain is show image → default cover - a track
cover never, because the track is deliberately not named.  With 0 / 1
the chain is track artwork → show image → default cover.  The default
cover is the operator's choice over the station logo: an upload on
Settings → Widgets → Player, scaled by GD to at most 256 px and
re-encoded as PNG (base64 in `cc_pref.widget_default_cover`, ~80 KB
for a 1024² photo), served by the public `embed/default-cover` with a
day of caching and a content hash in the URL; without one the route
answers 404 and the chain ends with no picture.  The Now Playing -
Track widget takes the default cover as its last link too but keeps
the track-first order (a track widget by definition).

---

### 23.23 Song Requests

**Context.**  Stations want listeners to request tracks from
a public web surface and have those tracks air automatically,
in the radio.co mould, but without a moderation desk or a new
"request" content type.  RASTATIME already has the two
primitives that make this possible: smart blocks (criteria →
track set) and autoloading playlists (playlist → show).  The
feature is assembled from those plus a public intake; it adds
exactly one new table and four additive `cc_files` columns.

**Data model (decision A2).**  A single Django-managed table
`rastatime_song_request` is the authoritative per-request audit
log (one row per listener wish, `status` ∈ pending / queued /
played / expired, salted `ip_hash`, `created_at`, `played_at`,
no cross-system FK — same policy as `rastatime_linein`).  A
denormalised **aggregate cache** lives on `cc_files` (legacy
migration 0055): `requested` (bool — has an open request),
`requested_at`, `request_count`, and `requestable` (bool — is a
pool member).  The cache exists so the hot smart-block path
filters/sorts on indexed `cc_files` columns instead of joining
the request table.

**Implicit request-show marker (decision).**  A show is a
"request show" iff its autoload playlist contains a smart block
with the `use_requests` criterion — there is **no per-show
flag**.  A `cc_show` column was rejected because the Propel
model would have needed ~47 touchpoints (peer/query/map/om
regeneration) for a boolean the playlist already implies.  The
marker is detected with one SQL join
(`AutoPlaylistManager::playlistContainsRequestBlock()`).

**Components.**

* **Pool sync** — `RequestablePoolSyncTask` (TaskManager,
  5 min) expands the union of the operator-selected pool blocks
  (`Preference::getRequestablePoolBlockIds`, cc_pref
  `requestable_pool_block_ids`) with the request filter
  *ignored* (`Block::getListofFilesMeetCriteria($limit, true)`)
  and atomically rewrites `cc_files.requestable`.
* **Smart-block consumption** — a new `use_requests` criterion
  (`SmartBlockCriteria` + `Block.php`) restricts the block to
  `cc_files.requested = true`; sort orders `oldestrequest`
  (`requested_at ASC NULLS LAST`) and `mostrequested`
  (`request_count DESC`).
* **Public intake** — Django `song_request_api.py`:
  `GET /api/v2/song-requests/search` (catalogue, whole pool when
  `q` absent) and `POST /api/v2/song-requests` (submit).  Both
  `@permission_classes([AllowAny])`; submit throttled 5/h,
  de-duped 30 min by `ip_hash`, validates `requestable`.  The
  raw IP is never stored (salted SHA-256).
* **Listener widget** — `/Embed/song-request` (EmbedController),
  a self-contained vanilla-JS iframe rendering a scrollable
  table; covers via `/api/track?return=artwork-*` (gated on
  `GetAllow3rdPartyApi`).  The list endpoint returns
  `has_artwork` so cover-less tracks stay text-only (a 0-byte
  200 from the artwork endpoint would otherwise hang an `<img>`).
* **In-show fill (Option C-onepass)** —
  `AutoPlaylistManager::fillRequestShows()` →
  `_fillRequestShowByPositions()` walks `cc_playlistcontents`
  **position by position**, appending each file/block with
  `ShowInstance::addAutoloadItemToShow()` and running
  `_consumeScheduledRequests()` between slots (clears
  `requested`, flips the request to `queued`).  Because each
  smart block is resolved on its own snapshot, several
  `use_requests` blocks in one playlist draw *different* tracks
  — appending the whole playlist at once would resolve them all
  against one snapshot and draw the same oldest track.  An empty
  request slot falls back to a random track from the block's
  catalogue (`_appendRandomFromBlockPool`).  The dramaturgy runs
  once; a trailing fill block (by convention a time-remaining
  smart block) is repeated to top up the remainder, never the
  whole dramaturgy (which would pile up jingle/ID blocks).
  `RequestShowFillTask` polls every 2 min with an 8 min lead
  (`RASTATIME_REQUEST_FILL_*` env overrides).  The normal
  `AutoPlaylistTask` skips request shows so the two never fight.

**Scheduler reuse note.**  `addAutoloadItemToShow()` mirrors
`addPlaylistToShow()` (anchor on `getLastAudioItemId()` +
`updateScheduleStatus()` after each append) and builds the
`Scheduler` with `checkUserPermissions=false` passed to the
**constructor** — the constructor calls
`Application_Model_User::getCurrentUser()` whenever checking is
on, which needs a Zend session a background task does not have.
The one-shot `addFileToShow()` could not be reused for the loop.

**Lifecycle (decision: no playout hook).**
`RequestPlayedTask` (2 min) marks a `queued` request `played`
once its track sat in a `cc_schedule` slot that has ended
(after the request was made) — a schedule-based detection rather
than a playout-side `_on_file_start` hook, so the live broadcast
path is never modified for an audit-only status.
`RequestExpiryTask` (10 min) first re-pends "queued corpses": a
`queued` request whose track is in NO `cc_schedule` row (its show was
deleted before airing) returns to `pending` so the next request show
retries it — only genuine corpses, never a still-scheduled track, so a
live queued request is not duplicated.  It then expires `pending`
requests older than the TTL (default 8 h,
`RASTATIME_REQUEST_EXPIRY_HOURS`; this also sweeps up a re-pended wish
already past the TTL) and recomputes the `cc_files` aggregate from the
surviving pending rows.  Timestamp comparisons use `AT TIME ZONE 'UTC'` so they
are independent of the PDO session timezone (`cc_schedule.ends`
is `timestamp WITHOUT tz` holding UTC; `created_at` is
`timestamp WITH tz`).

**Trade-off, and its 2026-06-16 resolution (Mid-Show R1).**  The
original one-pass fill at T-lead was dead-air-safe but meant a request
arriving after the fill (≲ 8 min before start, or mid-show) landed in
the next request show.  Mid-Show R1 lifted this:
`_fillRequestShowByPositions` now resolves the dramaturgy INCREMENTALLY
across the 2-min polls, only up to
`now + RASTATIME_REQUEST_FILL_AHEAD_SECONDS` (default 300 s) ahead of
the play head, persisting the next position in
`cc_show_instances.autoplaylist_cursor` (legacy migration 0057, raw
SQL).  A "use requests" block later in the dramaturgy is thus resolved
only when its slot is about to play, drawing requests submitted while
the show is on air; once the dramaturgy is exhausted the trailing
time-remaining block is filled COMPLETELY to the show end, bounding the
dead-air window to the short dramaturgy (the fill-ahead exceeds the
poll interval).  No playout change — `PypoLiqQueue` replaces its future
deque on each `PushSchedule` and pushes at start-time, so it picks the
mid-show append up.  `RASTATIME_REQUEST_FILL_AHEAD_SECONDS` is the
freshness/dead-air lever.  A request arriving after a show's LAST
request slot has resolved still falls to the next request show, so
dramaturgies should spread request slots through the show rather than
front-load them.  Verified live (a request made at T+~3 min, after the
pre-start fill, aired in the same show via the mid-show-resolved slot).

### 23.24 Delayed Show Start ("Allow delayed start")

**Context.**  When a show's scheduled content runs past its slot, the
backend playout serializer clamps the last item at the slot end
(`get_cue_out` / `get_ends_at` in `schedule.py`) and the following
show starts on time — the overbooked show is simply trimmed.  Stations
wanted the opposite for selected slots: let the overbooked show finish
and have the *following* show start late, without touching the live
playout path.

**Opt-in flag (decision).**  One additive boolean
`cc_show.allow_delayed_start` (legacy migration 0056,
`BOOLEAN DEFAULT false NOT NULL`).  Propel is **not** regenerated for
it — the legacy frontend reads/writes it via raw SQL
(`Application_Common_Database`), the same precedent as the `cc_files`
request columns (0055) and `expires_at` / `disabled` (0049), avoiding
the ~47 Propel touchpoints a regenerated column costs.  The flag is
per *show* (definition), so it applies to every episode; an actual
shift only ever modifies the affected *instance*.

**The core trick — extend, don't clamp.**  The overbooking show's own
`cc_show_instances.ends` is pushed out to its content end
(`MAX(cc_schedule.ends)`).  That makes its last item "inside" its
instance, so the existing serializer no longer clamps it — the show
airs in full **with no change to the Python playout path**.  This is
the whole reason the feature needs no playout-side code.

**The shift (decision: end fixed).**  The next opted-in show keeps its
`ends` FIXED and moves its `starts` to the overbooking show's content
end; its `cc_schedule` items shift by the same whole-second delta
(`SchedulerService::updateScheduleStartTime`), and its now-overflowing
last track is clamped at its own slot end by the existing overbook
logic (the accepted cut-off).  The instance is stamped
`modified_instance = true` so a repeated show changes only the
affected episode and the repeat regenerator leaves it alone.  Keeping
the end fixed bounds the ripple: a show absorbs the delay by losing
its head, then hands over on time.

**Cascade + clearing (Phase 3b).**
`Application_Service_ShowShiftService::cascadeFrom()` walks forward
from the overbooking instance holding its content end constant:

* **anchor** — the next show is not opted in: clamp the content at the
  anchor's start and stop.
* **clearing** — an opted-in show is COMPLETELY overrun (content end ≥
  its slot end): empty it (delete `cc_schedule`, zero `time_filled`,
  mark `modified_instance`, drop `cc_files.is_scheduled` where no
  longer scheduled — a single-instance mirror of `emptyShowContent`),
  leave the empty slot as a "skipped" marker, and continue the cascade
  with the same content end.
* **shift** — an opted-in show is PARTIALLY overrun: slide it (above)
  and stop; it absorbs the rest.

The overbooking show's `ends` is extended to where the content settled
**only** if a flagged show was actually cleared or shifted, so a plain
overrun into a gap or a non-flagged anchor keeps the current clamp
behaviour.

**Trigger + idempotency.**  `ShowShiftTask` (TaskManager,
auto-discovered via the `AirtimeTask` interface) runs every
`RASTATIME_SHOW_SHIFT_INTERVAL_SECONDS` (default 120), gated on a
`cc_pref` `show_shift_last_run` timestamp.  `applyDelayedStarts()`
selects cascade origins: overbooking, `modified_instance = false`
instances whose slot is within `RASTATIME_SHOW_SHIFT_LEAD_SECONDS`
(default 900) ahead — the lead window means only imminent shows move,
manually-filled shows included (it works off `cc_schedule`, not how it
was filled).  Forward-only by operator decision: a slide is never
walked back, so no original-slot column is stored.  Idempotency comes
from (a) whole-second deltas (`strtotime`), so an already-shifted show
computes a sub-second delta that floors to a no-op, and (b) the
`modified_instance = false` trigger filter, so a show already shifted
(modified) is never re-taken as a new ripple origin — at the cost that
an operator-moved instance is not itself an origin, though it is still
shifted/cleared when an earlier show overruns into it (consistent with
how `modified_instance` excludes instances from other automatic
passes).

**Playout history (decision: no intervention).**  The shift happens
before air; playout history records actual wall-clock play times from
`TrackChangedEvent.timestamp`, not schedule times, so a show aired
late is logged correctly with no extra code.

**Verification.**  PHP-lint; rollback-transaction logic tests (single
shift; cascade A→B cleared→C shifted→D untouched; direct anchor leaves
the origin's end untouched; clearing-then-anchor clamps the origin's
end at the anchor; idempotent re-runs); production smoke (the task
runs on session-less API polls); and an isolated end-to-end live test
(dedicated far-future test shows, real `applyDelayedStarts()` commit,
full teardown) — all six post-conditions confirmed.

### 23.25 Traffic Alerts

**Context.**  Traffic bulletins arrive at very short notice as MP3 files
and must air within a hard ~10-minute SLA.  The requirement is the same
mid-show-insert family as Song Requests: get a freshly-imported file
into the *running* show without touching the time-based Python playout
path (pypo re-fetches `cc_schedule` on every `PushSchedule` and pushes
each item at its start time, so a mid-show schedule change is honoured
as long as the item sits a few seconds ahead — see 23.23).

**Source (decision: a Settings smart block).**  The operator designates
ONE smart block as the traffic source under **Settings → General**
(`cc_pref` `traffic_alert_block_id`, single-select; `0` = disabled).
New bulletins are simply imported into the library so they match that
block's criteria (e.g. a "Traffic" genre/folder).  No new media path, no
`.liq` change — bulletins play through the normal `scheduled` queue and
appear in history/calendar like any track.

**The core decision — incremental fill, not insert-and-shift.**  The
original design (BACKLOG "Weg A") detected new members and inserted them
into `cc_schedule` right after the current track, shifting every
following item back (Show-Shift-style).  The operator simplified this
(2026-06-16): a show that carries the traffic block in its **autoload
dramaturgy** is filled **incrementally, exactly like a request show**,
reusing the Mid-Show R1 engine (`AutoPlaylistManager::
_fillRequestShowByPositions`).  Because the dramaturgy is resolved only
just ahead of the play head, a traffic position is resolved shortly
before its slot airs and picks up whatever was imported in the meantime
— so an alert imported mid-show airs at the **next traffic slot**, and
since the following items are not resolved yet, **nothing has to be
shifted**.  The whole insert + ripple problem dissolves.

**Detection + routing.**  `playlistContainsTrafficBlock()` (false when
the feature is disabled) marks a show as a traffic show; such shows are
skipped from the one-pass `buildAutoPlaylist()` and picked up by the
incremental `RequestShowFillTask` instead — the same dual treatment
request shows get.  The positions query gains an `is_traffic_block`
flag; `_appendPosition()` routes a flagged position to
`_appendTrafficAlert()` instead of the normal block resolve, and the
trailing time-remaining top-up never uses the traffic block as a
dead-air filler.

**Selection (decision: FIFO, exclude-scheduled, no fallback).**
`_appendTrafficAlert()` resolves the block's pool, then airs the bulletin
that is (a) **not already scheduled anywhere in this instance** — so the
same alert never airs twice across several traffic slots — and (b)
**imported earliest** (FIFO by `cc_files.utime`, the alert closest to its
deadline first).  One SQL does the `IN (pool)` + `NOT IN (scheduled)` +
`ORDER BY utime`.  Unlike a request slot there is **no random fallback**:
an empty traffic slot simply airs nothing and the following dramaturgy
item plays.  No new "consume" marker is needed — the exclude-scheduled
query is the idempotency, and the 2-min poll is naturally re-runnable.

**SLA (operator decision B: dramaturgy density).**  Because a bulletin
airs at its dramaturgy position, the 10-minute budget is held by placing
traffic slots densely enough in the show (≤ SLA apart) and keeping the
track immediately before a slot short.  An **active deadline-skip** —
`source.skip` on the current track over the existing Liquidsoap telnet
link when the next item is a late traffic alert — was **deferred to the
backlog** with a precondition: build it only if live operation shows
density alone is insufficient.

**Disable path.**  Setting the Settings field back to "(none)" makes
`playlistContainsTrafficBlock()` return false: the show is no longer
taken for incremental fill, and the block (if still in a dramaturgy) is
resolved once by the ordinary one-pass `buildAutoPlaylist()` — a clean
fallback, no orphaned state.

**Shared base (the Operator-wish-4 payoff).**  Mid-Show Requests and
Traffic Alerts now run through ONE incremental fill engine; the only
difference is how a slot resolves — request draw + random fallback
(`_appendRandomFromBlockPool`) versus FIFO-without-fallback
(`_appendTrafficAlert`).  Feature 2 added ~150 lines on top of Feature 1
and no new schema.

**Verification.**  PHP-lint; CLI read-only logic checks in a fresh
process (both new methods registered — lint cannot catch a missing
method; `playlistContainsTrafficBlock` correct on the disabled / enabled
/ contains / not-contains paths with the pref saved & restored; the
`is_traffic_block` flag marks exactly the traffic position; the
candidate SQL is valid PostgreSQL and returns the oldest-`utime`
unscheduled file).  The block-resolve reuses the exact shape already
proven by `_appendRandomFromBlockPool`.  The live airing test (a real
bulletin imported mid-show and aired at the next slot) is the
operator-run end-to-end test, mirroring the Mid-Show R1 live test.


### 23.26 Seamless Input Switching — Gates, Transitions, Pre-warm (2026-09-04)

**Context.**  With the show-transition fixes of 2026-09-04 the bus
switched *correctly* between files, webstreams and line-ins, but every
switch was a hard cut on the next frame.  Two audible consequences
remained after the line-in latency package: ~2 s of silence at the start
of a line-in or webstream slot (the pipeline has to come up), and the
last ~2 s of a line-in show never reaching the stream (they were still
in the pipeline when the source was killed).  The operator's guiding
principle is a seamless mix between all input kinds.

**Decision.**  Three mechanisms, all in Liquidsoap-mode only and each
with a fallback that reproduces the previous behaviour:

1. *Gates.*  `webstream_live` and `linein_live` are `interactive.bool`
   variables (default `true`) ANDed into the bus predicates
   (`{linein_live() and source.is_ready(linein)}`).  A Pypo that never
   touches them gets the old `is_ready` behaviour.  Telnet: `var.set`.
2. *Transitions.*  The bus `switch` carries `transitions=[...]`,
   index-aligned with its arms: DJ arms hand over instantly
   (`bus_instant`), the programme arms (webstream, line-in, scheduled)
   go through `bus_transition`.  Since 2026-09-27 (§23.37) there is
   one shape, driven by the Default SHOW Crossfade Duration D: the new
   source at full level after a 50 ms ramp (click-free; also keeps
   both `add` elements the same source type, which the 2.4.4 typer
   demands), the old source fading out underneath over D seconds
   (D = 0 → a 50 ms cut).  The earlier "crossfade when D > 0" branch
   (both sources fading over D) is gone.  Since 2026-09-28 the DJ arms
   are not instant any more: `bus_dj` has the same shape with Settings
   → Streams "Switch Transition Fade" as its length (DJ at once, the
   programme fades out under it), and a programme arm taking over FROM
   a DJ (`source.id(old)` is `master_dj` / `show_dj`) uses `bus_dj` as
   well, so a leaving DJ fades out over the same value while the
   programme is back at once.  `transition_length` is the longer of the
   two fades + 0.5 s.  Verified in
   isolation on the exact rendered block: two sines, gate flipped over
   telnet, spectral analysis of the recording — both shapes act at the
   flip, not at `transition_length`.
3. *Scheduling.*  `PREPARE_LEAD_SECONDS` (10 s) before a line-in or
   webstream slot the scheduler connects and buffers the source with
   its gate closed (`_on_linein_prepare` / `_on_webstream_prepare`); at
   the slot start it only opens the gate.  At the slot end — and when a
   successor takes over — it closes the gate at once and stops capture
   + source after the drain (fade + 0.5 s), guarded by the line-in /
   webstream generation counters so an older drain never kills a newer
   source.  One pre-warm at a time; none while a line-in is on air
   (single capture) or a webstream plays (single source); a pre-warm
   whose item leaves the schedule is undone at the next refresh;
   startup opens both gates.

**House crossfade.**  Settings → General "Default Track Crossfade
Duration" (cc_pref `default_crossfade_duration`) and "Default Show
Crossfade Duration" (`default_show_crossfade_duration`, since
2026-09-27) are read via the Django ORM at render time; the track value
shapes in-show queue transitions, the show value the show boundaries,
the bus transitions and the scheduler's drain (§23.37).
`RASTATIME_LIQUIDSOAP_CROSSFADE_SECONDS` /
`RASTATIME_LIQUIDSOAP_SHOW_CROSSFADE_SECONDS` remain the fallbacks for a
missing/invalid key.  A change is applied by the settings fingerprint
(§23.34) or the next PLAYOUT + LIQUIDSOAP restart.

**Rejected.**  Delaying the successor by the latency ("drain without
mixing"): every following item would start late, jingles and
top-of-hour would drift.  Shrinking the webstream clock-bridge buffer
below 5 s: the Phase-E experience is "Buffer emptied" flapping on
jittery upstreams; pre-warming removes the start gap without touching
the buffer.

### 23.27 Liquidsoap Process Hygiene on Windows — Leak, Device Index, Restarts (2026-09-05)

**Context.**  The day after the seamless-switching package the live
Liquidsoap instance (started 11:15 after a reboot) had grown to 3.4 GB
of private memory by 13:25 while the OCaml heap stayed at 78 MB, and
its Main Output had been playing to the Realtek onboard jack for
hours although the setting said Tascam.  Two independent defects of
the Windows deployment, one investigation.

**Findings.**

1. *Memory.*  A read-only scan of the process showed NT-heap segments
   full of 5136-byte units whose function pointer resolves (COFF
   symbol table of `liquidsoap.exe`) to `read_pipe_poll`, the worker
   of OCaml 4.14's `Unix.select` emulation (`win32unix/select.c`);
   the fields are the Windows HANDLEs of the Duppy scheduler's fd set.
   Every `Unix.select` of the scheduler thread leaks its SELECTDATA
   (savonet/liquidsoap #1122, open since 2020).  Replica bisection:
   a fresh instance is flat; an explicit `scheduled.push` starts
   `request.dynamic`'s asynchronous fetch task, which then re-arms
   itself every `retry_delay` (0.1 s) once the queue is empty or a
   request failed — forever.  50–100 KB/s per instance; the live one
   ran at 33 selects/s idle.
2. *Device index.*  PortAudio indices on the studio machine are not
   stable: endpoints appear late after boot and come and go (Jabra
   USB, HDMI).  The Tascam WASAPI entry was index 14 at 11:15, 18 at
   12:10, 15 at 12:33.  PLAYOUT resolved 14 at 11:15:18, Liquidsoap
   opened 14 at 11:15:28 — by then a Realtek entry.  Worse, a stale
   index that now points at an input or a WDM-KS entry is an
   unhandled exception in the clock thread: the process exits and NSSM
   restarts it with the same file (instance #1 at 11:15:22 did exactly
   that; a coincidental re-render saved the day).
3. *Latency warnings.*  `output.portaudio` is self-synced (blocking
   writes pace the clock at the device's sample clock); with
   `sync="cpu"` the clock also tried to hold wall time and logged
   "Latency is too high" every second whenever the output really
   played.  The warnings vanished after the reboot only because the
   instance sat on a DirectSound entry — whose blocking write is an
   unimplemented stub in PortAudio: no sound, no error.
4. *"Possible source leak".*  `settings.clock.leak_warning` defaults
   to 50; the chain has ~45 static sources plus 10–13 short-lived ones
   per transition that are collected again.  Not a leak.

**Decisions.**

- *Synchronous scheduled queue.*  The template carries a verbatim
  copy of the 2.4.4 stdlib `request.queue` as `request.queue_sync`
  with `request.dynamic(synchronous=true)` and `timeout=5.0`.  The
  push resolves inline in the telnet handler (local files:
  milliseconds); no Duppy task, no poller.  Replicas: flat memory,
  every push prepared at once, also after a failed push.  The 5-s
  resolution timeout bounds a broken file so Pypo's telnet call is
  never held for the default 20 s.  `settings.clock.leak_warning` is
  raised to 200.
- *Main Output by name.*  `output.portaudio(device_name=)` matches
  the exact PortAudio name at Liquidsoap's own start (first equal name
  in enumeration order, MME → DirectSound → WASAPI → WDM-KS; MME names
  are truncated to 31 characters).  The resolver still probes as
  before and then checks the entry the *name* would select: it must be
  an output, on MME or WASAPI (DirectSound's blocking write is a
  silent stub, WDM-KS has no blocking API), and it must open in the
  same blocking probe.  Only then `device_name=` is rendered; otherwise
  `device_id=` as before, with the reason in the log.  For the Tascam
  (30-character name) this selects the MME entry — 8 channels,
  Windows resampling, index-independent.
- *Boot-window restart.*  When PLAYOUT's render at start changed the
  file and the machine booted less than 10 minutes ago, PLAYOUT runs
  `nssm restart RASTATIME-LIQUIDSOAP` itself (it runs as LocalSystem);
  nothing is on air that early.  Outside the window the manual rule
  stays: PLAYOUT first, then LIQUIDSOAP.  Env
  `RASTATIME_LIQUIDSOAP_BOOT_RESTART=0` disables it.
- *Nightly quiet-window restart.*  `RASTATIME_LIQUIDSOAP_NIGHTLY_RESTART`
  (default `04:00`, `off` disables) opens a 60-minute window; on the
  first schedule refresh inside it with nothing on air, nothing
  pre-warmed and no item starting within 5 minutes, the scheduler
  re-renders `rastatime.liq` (fresh device resolution and cc_pref),
  restarts LIQUIDSOAP, waits for telnet and resets the gates.  One
  attempt per day.  Safety net for the wake-ups that remain (telnet,
  harbor, http).
- *Preflight watchdogs.*  Every 15 minutes: `liquidsoap_memory_high`
  when private bytes exceed `RASTATIME_LIQUIDSOAP_MEMORY_WARN_MB`
  (default 2048; error at twice that), and `main_output_session_missing`
  when no Liquidsoap process older than 90 s holds a Core Audio
  session on the configured Main Output endpoint (pycaw/comtypes,
  Windows-only, guarded).  Both surface in the dashboard banner.
  Since 2026-09-15 every scan also logs the main instance's memory
  (`preflight: Liquidsoap memory: PID … MB, … h old, +… MB since the
  first sample … h ago, … MB/h`), so the trend is in the playout log.
- *Monitor clock.*  `clock.assign_new(id="portaudio_clock", sync="auto")`;
  the `buffer()` bridge absorbs the drift between device clock and
  main clock, which is what it was built for.  Correction 2026-09-14
  (§23.30): a plain `buffer()` does not absorb drift, it runs dry; the
  bridge is now `buffer.adaptative` behind `mksafe`.

**Rejected / deferred.**  `retry_delay` as the lever: 2.0 s cuts the
leak to a tenth but a push after a decoder failure waits up to
`retry_delay` (measured 5 s at 5.0) — not acceptable for just-in-time
pushes.  A Windows scheduled task for the nightly restart: not
schedule-aware and needs an admin step; the scheduler knows what is
on air.  An OCaml-5 build or a socketpair-based Duppy wake-up:
upstream work, reported (docs/upstream/2026-09-05-…).

**Addendum 2026-09-05 (evening) — webstream recovery ("Option 1",
operator-go).**  The cloud DEVA stream (`DEVAStreamServer 1.4`,
`Event Calendar`, live signal) stalled silently a few seconds
into fresh connections on 09/02, 09/04 and 09/05, each time costing
20–50 s of dead air because `input.http` waited 10 s before giving
up, polled every 2 s and re-detected the format, while the clock
bridge held 5 s.  Two plain probes from the studio (6 min continuous,
15 min with a fresh connection every 90 s) were clean; a deliberately
slow reader was starved after 48 s and reset after 328 s, so the
appliance stops feeding a client that does not drain.  Decision:
`timeout` 10 → 3 s, `poll_delay` 2 → 0.5 s, bridge 5 → 10 s
(`max` 20 s), and webstreams pre-warm 20 s before the slot instead of
10 s (`WEBSTREAM_PREPARE_LEAD_SECONDS`; line-ins keep 10 s) so the
longer fill-up is paid before the gate opens.  Recovery budget after a
stall ≈ 5–9 s < 10 s bridge → no "Buffer emptied" for stalls up to
roughly 10 s.  Verified against a local pacing server that stalls 6 s
every 60 s (old settings: dropouts; new: none) — see CHANGELOG.  The
appliance side (listener limit, per-client buffer, logs) is checked by
the operator, who runs the DEVA.

**Addendum 2026-09-06 (evening) — the Option-1 revert and the webstream
watchdog.**  The 2026-09-05 recovery tuning ("Option 1") was tested live
on 2026-09-06 and made things worse: three of eight cloud slots went
dead until the slot end, two started on the wrong (previous) stream.
The real cause, measured against the DEVA directly: the server is
healthy (one connection is flawless; listener limit 10, the eleventh
gets `503`), but `input.http` does not detect a silent mid-stream stall
— after "Buffer emptied" no reconnect is logged until the slot ends, and
the lingering zombie connection occupies one of the ten DEVA slots, so
after a few dead slots fresh pre-warms get `503` (the failures worsen
over the run).  Backpressure and the ffmpeg `reconnect` options were
ruled out (the latter wedge input.http in a reconnect loop).  Fix: a
**scheduler watchdog** polls `source.is_ready(webstream)` (registered as
`webstream.ready`) every 2 s while a webstream is on air and, after two
not-ready polls following a ready one, forces a clean `webstream.stop` +
`webstream.start` — a fresh connection is back in <200 ms and the clean
stop frees the server slot.  Proven end-to-end against a permanently
silent server (two stalls, two ~6 s recoveries).  The Option-1
inflation (bridge 10 s/20 s, pre-warm 20 s) is reverted to 5 s/10 s and
10 s; `timeout` 3 s / `poll` 0.5 s stay.  The stale-bridge "wrong stream
for ~5 s at the slot start" is only reduced, not eliminated — a separate
follow-up (flush the bridge on a stream change).

**Addendum 2026-09-07 — nightly-restart hardening after the 04:02–08:21
crash loop.**  The nightly restart of this section failed on both
nights it ran (2026-09-06 and 2026-09-07, 04:01): the fresh instance
died within 2 s ("Portaudio error in open_device: Invalid number of
channels") and NSSM throttled it into a restart loop (a `LOG START`
every ~4 min) until the operator restarted at 08:21 — programme output
and all Icecast mounts dead for four hours while the preflight reported
"no warnings active".  Root cause, in order: (1) PortAudio enumerates
devices once per process, so PLAYOUT (up for days) resolved against the
list from its own start; (2) at 04:01 the studio display slept and its
HD-Audio endpoint (`DELL U2419HC`) was absent from all four host APIs,
shifting every later index; (3) the by-name probe used the stale MME id
of the Tascam entry → "device ID out of range" (MME error 2) → the
resolver fell back to `device_id=18`; (4) the fresh Liquidsoap, with a
fresh list, found another endpoint at 18; (5) `nssm restart` exited 1
(the started app died inside NSSM's throttle window, reported as
`SERVICE_PAUSED`), PLAYOUT retried three times and killed each fresh
instance again; (6) `main_output_session_missing` judges only processes
older than 90 s — a crash loop has none.  Fixes: `refresh_device_list`
(`sounddevice._terminate/_initialize` before every resolution);
`RenderOutcome.main_output_mode` and the rule *name-safe or not at all*
for the boot-window and the nightly restart (an index render keeps the
running instance and logs why); `restart_liquidsoap_service(verify=)`
polls the telnet `uptime` for a fresh instance (< 120 s) before it would
retry, followed by a 10 s stays-up check; and the preflight type
`liquidsoap_unavailable` (no `liquidsoap.exe`, or a new young PID on
consecutive scans).  Lesson: an automatic restart must prove the new
instance is alive — NSSM's exit code and a cached device list are not
evidence.

*Telnet cost of the leak, measured the same morning (production
instance, nothing on air):* every telnet **connection** grows the
Liquidsoap process by ~262 KB, every **command** over an open
connection by ~87 KB (≈17 `Unix.select` calls at ~5 KB) — an idle
open connection costs nothing.  PLAYOUT's client is persistent, so the
idle growth (~66 MB/h) is the SourceSwitcher's 5 s status poll, and the
webstream watchdog's 2 s poll adds ~157 MB per webstream hour; a
per-second external poller (the Phase-C probe) added ~340 MB in 20 min.
Until the upstream fix, the daily reset by the nightly restart is what
bounds this; the cheaper designs (longer poll intervals, or a watchdog
inside Liquidsoap via `thread.run.recurrent` + `source.is_ready`, ~9
MB/h) are in the BACKLOG awaiting an operator decision.

**Addendum 2026-09-07 (evening) — the webstream watchdog moves into
Liquidsoap.**  Four replicas of the production render ran 15 minutes
side by side: nothing polling (+0.9 MB), a `thread.run.recurrent` timer
checking `source.is_ready(webstream)` every second (+25 MB, ~31 KB per
tick — the timer wakes the Duppy scheduler, whose `Unix.select` leaks),
a frame counter on `bus.on_frame` doing the same check every 50th frame
(+0.1 MB — the callback runs in the streaming thread and never touches
the scheduler), and an external persistent telnet client asking
`webstream.ready` every second (+57 MB, 66 KB per command; 87 KB on the
production instance).  The scheduler's 2026-09-06 poll therefore cost
~157 MB per webstream hour, the "~9 MB/h" timer estimate of the
previous addendum was wrong (the per-select leak scales with the fd
set), and the frame counter is free.  Design (operator go): the
renderer emits a `${WEBSTREAM_WATCHDOG_BLOCK}` right after the final
`bus` definition — refs for frames/checks/seen-ready/starved/
reconnects, a check every 100 frames (2 s) while `webstream_raw` is
started, the scheduler watchdog's semantics (a not-ready right after
start does not count; two not-ready checks after a ready one →
`stop` + `start` from a one-shot `thread.run`, never from the streaming
thread), and a telnet `webstream.watchdog` reporting the counters.
PLAYOUT: `RASTATIME_WEBSTREAM_WATCHDOG=liquidsoap|scheduler` selects
where the watchdog lives (the render and the scheduler read the same
switch so both never run); in the default mode the scheduler probes
once per Liquidsoap instance whether the loaded .liq answers
`webstream.watchdog` and, if not (older render still loaded after a
PLAYOUT-only restart), polls itself as a stop-gap *(switch and stop-gap
removed on 2026-09-15 — §23.31)*.  End-to-end in the
replica against a stalling server: two stalls, two reconnects after
3–4 s, bus back on the stream after ~11 s (bridge refill included).
The idle growth of the production instance (~150 MB/h, the
SourceSwitcher's status poll) is untouched by decision.

**Addendum 2026-09-08 — a fresh `input.http` per webstream slot.**  The
live stall test (DEVA power-cycled twice) recovered as designed, but the
cloud test phase right after it did not: two pre-warm starts decoded
only after 48 s and 97 s, the BBC slot never came on air, and afterwards
every `webstream.start` on the production instance sat in `starting`
for more than 90 s while `stop` sat in `stopping`.  Read against
`ffmpeg_io.ml` (2.4.4): `input.http` (re)connects through one
`Duppy.Async` task that is woken by a byte written to a pipe; on this
Windows build that wake-up is unreliable under ordinary load — the task
runs late (`starting`) or `Av.open_input` stalls (`polling`), and two
queued wake-up bytes make it run twice, the second run failing the
`assert (status = Starting)` at line 121 and leaving a "connected"
container that is not started (a zombie upstream connection).  Replica
bisection: the bare render was fast in 12/12 start/stop cycles; with
the Icecast outputs or with PLAYOUT's 5 s telnet poll present, four of
five runs hung one or two starts for 20–110 s, and waiting for
`stopped` before the next `start` did not help.  The first start of a
*fresh* source, however, was fast in 9/9 cycles under the same load.
Design (operator go, "Plan A"): the bus arm becomes
`source.dynamic(id="webstream")`; `webstream.start` creates a new
`input.http` (`webstream_in_N`, `start=true`) with its own 5 s bridge
(`webstream_bridge_N`) and swaps it in, `webstream.stop` stops and
drops it (`source.fail()` in between, so the switch falls through as
before), and the in-process watchdog recovers with a fresh source too.
The telnet contract is registered by the template itself and stays
byte-for-byte what PLAYOUT sends.  Side effect: no stale bridge, so the
remnant of the previous stream ("Hacker") at a slot start is gone.
Cost: about one lingering thread per slot until the nightly restart.
Plan B (a relay in PLAYOUT pushing the stream into `input.harbor`)
stays documented in the BACKLOG should Plan A disappoint.

*Live stall test under Plan A (22:20, DEVA power-cycled twice) and the
reaper.*  Both stalls recovered through fresh sources 6–7 s after the
DEVA returned (silence 29 s and 58 s, i.e. the outage plus the bridge).
But the dropped inputs kept polling, reconnected on their own when the
DEVA came back and then held one listener slot each without being on
the bus: `input.http` loses a stop while it polls a dead server — its
connect task overwrites `Stopping` with `Starting` after every failed
attempt, and a later `stop` is a no-op because the `Start_stop` layer
already believes the source is stopped.  A second `start` (a no-op
while connected) followed by `stop` disconnects such a source for good
(verified on both live zombies).  The template therefore records every
input whose stop did not take (`webstream_zombies`), and the frame
counter reaps each one the moment it reports `connected`
(`webstream_reap`, rendered in both watchdog modes); `webstream.watchdog`
exposes `zombies=` and `reaped=`.  Replica: three stalls, every dropped
input gone within 3 s.

**Addendum 2026-09-09 — the planned restart under a 24/7 programme.**
The nightly restart of §23.27 requires a quiet moment; with a
continuous programme it is postponed every poll and dropped when the
window closes, and the ~150–180 MB/h idle leak then runs unbounded.
Two changes (operator go a+b): *triggers* — `NightlyRestartPolicy.reason_due`
decides from the process age and private bytes
(`liquidsoap_health.liquidsoap_process_info` every scheduler cycle):
every N days inside the window (`RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS`,
1 = daily as before), a soft memory limit inside the window
(`RASTATIME_LIQUIDSOAP_RESTART_AT_MB`, 1536), a hard limit at any time
(`RASTATIME_LIQUIDSOAP_RESTART_HARD_MB`, 3072); failed attempts are
rate-limited to one per 30 min.  *Execution* — in a quiet moment as
before; otherwise the scheduler arms `_boundary_restart_pending` and
`_on_file_start` performs the restart between two file tracks (a
webstream or line-in on either side keeps waiting), so the gap replaces
a crossfade instead of punching a hole into a track; the stays-up check
runs asynchronously there.  *Listeners* — a second, tiny Liquidsoap
(`standby.liq`, rendered by PLAYOUT from the same stream outputs with
the same encoders, no telnet, silence or a configured loop) feeds
`/<mount>-standby`; `icecast.xml` gives every public mount a
`<fallback-mount>` with `<fallback-override>`, so Icecast moves the
listeners to the standby mount during the 1–2 s the main sources are
gone and back afterwards.  The standby service is never restarted on
purpose (only when the stream outputs change) and, having no scheduler
wake-ups, does not grow.  Remaining goal (BACKLOG "Option d"): remove
the idle leak itself, after which the interval can be raised to weeks.
Since 2026-11-30 (§23.141) a restart waits while a DJ is connected, and
a stop that outlasts `nssm restart` is followed by `nssm start`.

**Addendum 2026-09-09 b — the event-driven source switcher (option d).**
The last periodic telnet consumer was the SourceSwitcher: two status
commands every 5 s, ~87 KB each on the Windows build, i.e. the whole
~150 MB/h idle growth that forced a daily restart.  The harbor sources
now tell PLAYOUT themselves: `_render_harbor_source_events` renders
`master_dj.on_connect`/`on_disconnect` (and the show pair) with
`synchronous=true`, so a quick connect/disconnect pair keeps its
order, while the `http.post` to
`http://127.0.0.1:8770/source-event?source=…&status=…` runs in a
detached `thread.run` task with a 2-s timeout and a caught error — a
slow or absent listener never stalls the harbor handler.  PLAYOUT
applies the event at once and asks its reconciler
(`SourceSwitcher.request_reconcile`) to verify the state over telnet
one second later; otherwise the reconciler sleeps on that event for
`RASTATIME_DJ_RECONCILE_SECONDS` (default 120 s, floor 5 s) as the
safety net for a lost POST, and the scheduler requests a verification
after every Liquidsoap restart (the old process cannot report the
connections that died with it).  The loop probes
`rastatime.source_events` once per instance: an older render without
the callbacks is polled every 5 s as before, so the restart order does
not matter.  Replica: connect events arrive within milliseconds and a
kick (`show_dj.stop`) is reported at once; a client that merely closes
its socket is noticed only when the harbor's 30-s read timeout expires
— the Windows build does not see the FIN in `select` — which is the
latency the status poll had as well (BACKLOG idea: a shorter harbor
`timeout`).  Cost after the change: two telnet commands per DJ event
and per 120 s, ~125 MB/day, instead of 1,440 commands per hour.
First live measurement (10:20–10:50, nothing on air): 14 MB/h instead
of ~150 MB/h; the remainder was the telnet server dropping PLAYOUT's
silent clients after 30 s (`settings.server.timeout`), so both clients
reconnected every 2 min at ~262 KB each (~16 MB/h).  The template now
sets `settings.server.timeout.set(-1.)`; only loopback clients exist,
and Windows closes their sockets when PLAYOUT exits.
The second measurement (11:27–11:57) still read 14 MB/h: the reconnects
were gone, the remaining growth was the three telnet commands per
cycle (scheduler `uptime`, two status verifications).  Third step
(operator go): the scheduler detects a Liquidsoap restart from the
process table (PID / age of the main instance, read once per cycle and
shared with the planned-restart triggers; telnet `uptime` only as the
fallback), the DJ verification interval defaults to 600 s, and the
process probe distinguishes the main instance from the standby by
script name (`liquidsoap_health.main_instances`) — until then "the
oldest liquidsoap.exe" had been the standby since its installation,
which would have blinded the memory triggers and the
`liquidsoap_unavailable` check.
Same evening: the harbor `timeout` is rendered as 5 s (default 30;
`RASTATIME_HARBOR_TIMEOUT_SECONDS`).  The Windows build only notices a
client that merely closes its socket when that timeout expires, and
PLAYOUT pushes no tracks while it believes a DJ is live, so a hang-up
meant up to 25 s of an empty queue; with 5 s the state flips when the
harbor buffer runs out (replica: 5.06 s).

**Addendum 2026-09-10 — DJ logins: the UI is the source of truth.**
Since Phase C4 the harbors accepted one static password per mount
(user `source`, `stream.harbor.*_password` in rastatime.conf) and
listened on 8001, while Settings → Streams displayed `stream.inputs`
(port 8000, an Icecast-era value) and the Master Source credentials
nobody checked.  Now every login attempt runs through the harbor's
`auth` callback (`_render_dj_auth_function`): a form POST to PLAYOUT's
listener `/dj-auth`; PLAYOUT's `DjAuthenticator` POSTs to the legacy
`check-live-stream-auth` endpoint (api_key-exempt, localhost), which
holds the rules the operator sees — master username/password from
Settings, and for the show mount the show on air right now: a
registered host's login or the show's custom Live Stream Input
credentials.  Verdicts: `ok` / `denied` / `error`; the callback falls
back to the static password only for `error` or an empty body (a
refused connection does not raise in `http.post`), so a DJ can still
broadcast while PLAYOUT or the web application is down.  Passwords
travel in POST bodies on loopback and never reach a log.  The harbor
port and mount are rendered from `stream.inputs.main/show`, so the
readonly fields of Settings → Streams and the rendered script cannot
drift apart; a port already used by an Icecast output is refused with
a warning (Liquidsoap would fail to bind and die).

### 23.28 Legacy mpv Engine Removed — Liquidsoap Only (2026-09-10)

**Context.**  Since the Phase-D cutover (2026-05-28) PLAYOUT has run with
`streaming_handled_externally=True`: Liquidsoap owns local playback, the
Icecast outputs, the DJ harbors, the webstream / line-in inputs and the
recording.  The mpv engine (libmpv monitor plus three FfmpegStreamer
subprocesses re-encoding the same file to Icecast, the Icecast admin
`killsource`, the hot reload of stream outputs and the listener
credentials for relaying /main and /show) stayed in the tree as a
fallback that was never exercised again — about 1,600 lines of dead
code with an `if` at every scheduler entry point.  BACKLOG
"Legacy-mpv-Code-Delete", operator Go 2026-09-10 (work-order point 15).

**Change.**

1. Deleted `engine/mpv_engine.py`, `engine/ffmpeg_streamer.py` and the
   streamer test; `engine/__init__.py` exports only the interface.
   `engine/ffmpeg_linein_capture.py` stays: since option B (2026-09-03)
   it is the active MME feeder path of every scheduled line-in, not a
   legacy remnant, so `_stable_id_to_dshow_audio` did not have to move.
2. `PlayoutScheduler` lost the `stream_outputs`, `read_stream_outputs`
   and `streaming_handled_externally` parameters and every branch behind
   the flag: `_start_streamers` / `_stop_streamers`,
   `_reload_stream_outputs_if_changed`, the mpv relay in
   `switch_audio_source`, `_kick_icecast_source`,
   `_build_icecast_input_url`, `set_listener_credentials`.
3. `__main__` accepts `RASTATIME_PLAYOUT_ENGINE` only as `liquidsoap`
   (unset counts as liquidsoap; anything else aborts the start with a
   CRITICAL line, `_require_liquidsoap_engine`); the `RASTATIME_MPV_*`
   variables are ignored.  `source_switcher.start_listener` has no
   `engine_kind`; the Icecast `listmounts` reconciler is gone.
4. DJ kick over the harbor: `kick_dj_source` →
   `LiquidsoapPlayoutEngine.dj_kick` → `LiquidsoapTelnetClient.harbor_stop`
   → `master_dj.stop` / `show_dj.stop`.  The former Icecast `killsource`
   could not reach a harbor DJ at all (since Phase C4 the DJs connect to
   port 8001); the harbor's `on_disconnect` callback then drives the
   switcher and the resume exactly as for a voluntary hang-up.
5. Two remaining mpv-shaped paths were corrected while removing the
   flag: the line-in capture's watchdog restart callback used to push
   the listen URL through `engine.play` (a request-queue push of the
   mount); it now re-arms the `input.http` companion
   (`linein_start_http` + gate).  The webstream resume after a DJ
   hang-up did the same and now calls `webstream_start` + gate +
   watchdog (`webstream.start` on the same URL answers "already
   started" in the .liq, so a source still running underneath the DJ
   is left alone).

**Consequences.**  One engine, one code path per schedule item type;
the scheduler no longer needs to know which engine it is talking to.
Stream-output changes reach the air only through the re-render of
rastatime.liq plus a LIQUIDSOAP restart (planned restart or operator)
— the Pypo-side hot reload that rebuilt FfmpegStreamer subprocesses is
gone with them.  `stream.internal_listener` in rastatime.conf stays for
the PHP listener-auth endpoint; PLAYOUT no longer reads it.  An
installed service environment that still says
`RASTATIME_PLAYOUT_ENGINE=liquidsoap` keeps working unchanged;
`RASTATIME_MPV_LOG_LEVEL` may be removed at leisure.  The rollback to
mpv described in LIQUIDSOAP_CUTOVER §9 no longer exists; "fix forward"
is the only path, as it has been in practice since June.

### 23.29 Stream Metadata — Stream Label, Off-Air Text, Show Names (2026-09-13)

**Context.**  Settings → Streams has always offered a *Stream Label*
(Artist - Title / Show - Artist - Title / Station name - Show name) and
an *Off Air Metadata* text, and Settings → General the station name.
None of it reached the Liquidsoap script: the PHP side published a
RabbitMQ message that nothing in RASTATIME consumes, and the rendered
script had no off-air handling at all.  Listeners saw Liquidsoap's
default `artist - title` (which happens to equal format 0) and, while
nothing was on air, the last track's title for hours; the AAC and OGG
mounts announced "Unspecified name" because their Name/Description
fields were empty.  Work-order point 8, operator Go 2026-09-13.

**Findings on the replica (what the Liquidsoap 2.4.4 build really does).**

1. `output.icecast`'s `icy_song` hook receives only the standard
   fields (title, artist, genre, comment, ...) - never custom keys,
   whatever `icy_metadata` lists.  A label that needs `show_name` or an
   off-air flag cannot be computed there.
2. `insert_metadata` reaches the bus only when called on the source that
   actually produces the frames the consumer pulls: on the silence
   `blank()` inside its own `fallback` transition, and on the transition
   source (the `add` of the two fades) of the bus `switch`.  An insert on
   an arm that is an operator (`amplify`, `fallback`) or on the source
   under it never shows up.
3. `fallback(replay_metadata=true)` (the default) replays an old packet
   when the arm changes; with the off-air mark in play that ordering is
   not worth having, so the queue/silence fallback runs with
   `replay_metadata=false`.

**Design.**

- `icy_metadata.py`: `IcyPreferences(label_format, offair_text,
  station_name)` parsed from `cc_pref` (`stream_label_format`,
  `off_air_meta`, `station_name`); tolerant parser, ORM reader.
- The renderer writes the values as defaults into the
  `${ICY_METADATA_BLOCK}`: `interactive.int icy_format`,
  `interactive.string offair_text / station_name / bus_show`, the label
  function `icy_label(m)` (0/1/2; `off_air` packets yield the text;
  packets without title, artist, show_name or off_air are left alone),
  `icy_rewrite` = `metadata.map` on the bus writing the label into
  `title` and clearing `artist`, `icy_song_title` as every output's
  `icy_song`, and `icy.status` for diagnostics.  One rewrite on the bus
  means MP3/AAC (ICY), OGG (in-band comments) and the recording tags all
  carry the same label.
- Silence announces itself: `silence_fallback = blank()`; the
  queue/silence `fallback` inserts `off_air=true` + the text in its
  transition to silence, once at startup, and the bus arm
  `bus_arm_scheduled` inserts it on its transition source when the queue
  is not ready.  Live arms (`bus_arm_master/show/webstream/linein`)
  insert `show_name = bus_show()` on their transition source, so a DJ
  or webstream without titles of its own is labelled with the show.
- PLAYOUT: `PlayoutScheduler._sync_icy_metadata` runs every refresh -
  the three values go out over telnet only when they changed
  (`var.set`, raw text after `=`, one line, `=` replaced), `bus_show`
  follows the item on air and every `_on_*_start`; a detected Liquidsoap
  restart resets the "pushed" memory so the fresh instance gets them
  again.  Every telnet command leaks on the Windows build, hence the
  change-only pushes.
- Mounts: empty Name/Description fall back to the station name; Genre
  and URL are rendered.

**Consequences.**  A Settings change is on air within one refresh
(≤ 2 min) with no restart; the script change itself needs one
PLAYOUT + LIQUIDSOAP restart.  Recordings' title tags now carry the
label (artist empty) - the recording is the stream.  Webstream titles
from the source pass through as title/artist packets and are labelled
like tracks.  The replica E2E (`C:/Temp/optd/run_e2e_icy.py`, a test
mount on the production Icecast) covers startup, three formats, queue
drain, the webstream arm via gate and a text change; `probe_song.py`
and `probe_insert.py` are the two findings above as runnable evidence.


### 23.30 Main Output Kept Open — mksafe Bridge with Drift Compensation (2026-09-14)

**Problem.**  The local monitor/Tascam path was `bus → buffer(2.0) →
output.portaudio(fallible=true)` on its own `portaudio_clock` (§23.27).  The
Tascam's sample clock runs about 50 ppm faster than the main clock, so the
bridge ran dry every 10–12 h.  A fallible output stops on an empty source and
re-opens the device once the source is ready again.  PortAudio enumerates the
devices once per process, and the studio display's HD-Audio endpoint appears
and disappears with the display, so the list used for the re-open is stale.
A shorter list gives `MMSYSERR_BADDEVICEID` ("device ID out of range") →
`Invalid_argument("option is None")` in the clock thread → exit 2 → NSSM
restart (2026-09-07, -08, -09, -14).  A different list lets the stale
host-API device id open another device without any error (2026-09-10 21:38,
after a start with the short post-reboot list: Main Output preflight warning
for about 30 h).  Every underrun was also a gap of about 2 s on the Tascam.

**Decision.**
- `output.portaudio(fallible=false, …, mksafe(id="portaudio_safe",
  bus_for_portaudio))`.  Silence fills an underrun; the output is opened once
  per process and never stopped or re-opened.  `fallible=false` turns a
  missing `mksafe` into a start error ("That source is fallible") — the type
  check (`liquidsoap --check`) does not see fallibility, hence the render
  test `test_local_output_bridge.py`.
- Bridge `buffer.adaptative(id="portaudio_buffer", fallible=true, buffer=2.0,
  limit=1.001)`: resampling by at most 0.1 % holds the level, so drift no
  longer empties it.  Flagged experimental in 2.4.4, therefore
  `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_ADAPTIVE=false` renders the plain
  `buffer(buffer=2.0, bus)` again (still behind `mksafe`).  PLAYOUT logs the
  choice at every render.

**Rejected.**  A setting that makes streaming errors non-fatal (not present in
2.4.4, and it would leave a dead output running silently).  An external audio
feeder instead of PortAudio (large, not needed for this).  Disabling the
display's audio endpoint in Windows only makes list changes rarer (reboots
and USB devices remain) — an optional operator measure, not the fix.

**Consequences.**  A device that really vanishes while open still fails the
write and restarts the engine with a fresh list (unchanged behaviour).
`[portaudio_buffer:3] Buffer emptied` should no longer appear from drift; if
a long main-clock stall still empties the bridge, the Tascam hears a short
silence instead of a re-open.  Evidence: the evaluation in the BACKLOG item,
the runtime probe `C:/Temp/optd/bridge_probe.py` (Realtek device, silence,
forced underrun — both bridges start and run dry without stopping the output;
without `mksafe` the engine refuses to start) and the render tests.


### 23.31 Scheduler Poll Fallback of the Webstream Watchdog Removed (2026-09-15)

**Context.**  The 2026-09-07 addendum of §23.27 moved the webstream
watchdog into Liquidsoap (frame counter on `bus.on_frame`) and kept the
scheduler's telnet poll of 2026-09-06 as an opt-in fallback
(`RASTATIME_WEBSTREAM_WATCHDOG=scheduler`) plus a stop-gap: PLAYOUT
probed once per Liquidsoap instance whether the loaded script answered
`webstream.watchdog` and polled itself if not.  The operator's condition
for removing both was a quiet week after Plan A (fresh `input.http` per
slot, 2026-09-08).

**Evidence (2026-09-09 → 2026-09-15).**  No `upstream stalled`; one reap
(2026-09-14 08:15, right after a slot end — the dropped input had
reconnected on its own, which is what the reaper is for); 15 webstream
starts, 14 decoded within 3 s, one in 8 s (2026-09-11 17:06: the first
connection attempt to the cloud encoder failed, the second succeeded 3 s
before the slot, on air on time); nightly restarts clean on 09-12 and
09-13 and correctly skipped otherwise (instance younger than a day).

**Decision.**  Removed from PLAYOUT: the machine setting and
`_webstream_watchdog_mode` (`__main__`); the scheduler's mode switch,
timer poll (`_start/_stop/_arm_webstream_watchdog`,
`_webstream_watchdog_tick`, `_reconnect_stalled_webstream`) and presence
probe (`_liquidsoap_has_internal_watchdog`,
`LiquidsoapPlayoutEngine.webstream_watchdog_present`); from the renderer
the `webstream_watchdog_in_liquidsoap` parameter and its reaper-only
stub.  The default render is byte-identical (before/after comparison).
The telnet commands `webstream.ready` and `webstream.watchdog` stay as
diagnostics.

**Consequences.**  One watchdog, one code path.  A PLAYOUT restarted
against an older loaded script no longer polls; the render warning already
asks the operator to restart LIQUIDSOAP in that case.  Effective after a
PLAYOUT restart; LIQUIDSOAP untouched.


### 23.32 Media Library Layout — No Owner-Id Level, Root-Relative Paths (2026-09-16)

**Context.**  The operator wants the library's location to be a setting
under Settings → Local Machine (like the Import Folder) rather than a
hand-edited `storage.path` in `rastatime.conf`, with the move to the new
`D:` disk as the first use.  A movable root needs one invariant: every
path the database holds is relative to the root.  It was not: show images
(`cc_show.image_path`, 29 rows) and the auto-dj logo preference held
absolute paths under `C:/rastatime/media`, 36 podcast rows carried a
leading slash, and the upstream `imported/<owner-id>/` level (the
importing user's id) was created in five places — the upload path
(`MediaService.php`), the artwork writer (`CcFiles.php`), show-image
uploads and deletes (`ShowImageController.php`), the auto-dj logo upload
(`PreferenceController.php`) and podcast downloads
(`podcasts/download.py`).

**Decision.**
- Layout `<root>/imported/<artist>/<album>/…`, `<root>/imported/artwork/…`,
  `<root>/imported/show-images/<show-id>/…`,
  `<root>/imported/auto-dj-logos/…`, podcast episodes directly under
  `<root>/imported/`.  No owner-id level anywhere (single-operator station;
  `cc_files.owner_id` keeps the ownership).
- Stored paths are root-relative, forward slashes, no leading slash.  PHP
  gets `Application_Common_Storage::toRelative()` / `toAbsolute()`; writers
  store relative, readers (show-logo endpoint, show form preview, auto-dj
  preview) resolve on read and still accept absolute legacy values.  The
  API, the playout (`Path(root) / filepath.lstrip("/")`) and the analyzer
  already joined relative paths with the root.
- One-time migration: the Django management command `storage_flatten`
  (dry run by default, `--apply` moves the entries of `imported/<id>/` one
  level up and rewrites the four kinds of rows in a single transaction;
  a failure rolls the rows back and moves the entries back).  Only owner
  ids that exist as directories (or are named with `--owner-id`) are
  stripped, so a purely numeric artist folder can never be mistaken for
  an owner id and the command is safe to re-run.

**Consequences.**  Stage 2 (the setting and a copy → verify → switch job)
can move the root without touching a single row.  `MIGRATION.md`
§4.4/§4.5 now point at the command instead of hand-written SQL and
robocopy.  Effective for new imports as soon as the PHP files are live
(no OpCache) and, for podcast downloads, after a RASTATIME-API restart; the
migration itself is run once in a quiet moment with a database dump
beforehand.


### 23.33 Storage Location as a Setting — Copy, Verify, Switch (2026-09-16)

**Context.**  With every stored path root-relative (§23.32) the root can
move.  The operator wants to choose it under Settings → Local Machine
like the Import Folder, with the move to the new `D:` RAID disk as the
first use.

**Decision.**
- *Truth:* site preference `local_storage_folder`; empty means
  `storage.path` from `rastatime.conf`, which is thereby the initial
  value only.  `conf.php` keeps checking at bootstrap that the configured
  folder exists, so the old root directory stays (empty) after a move.
- *Resolvers:* PHP `Application_Common_Storage::root()` (per request,
  trailing slash like the config accessor had; all former
  `Config::getStoragePath()` readers switched); API
  `storage.root.get_storage_root()` (15 s cache; file download/destroy,
  podcast download, `storage_flatten`); PLAYOUT `_refresh_storage_root()`
  every refresh from `GET /api/v2/storage/location` (direct file access;
  the API download remains the fallback); the analyzer gets its target
  per import message from PHP.
- *Job* (`storage.move.MoveJob`, one per API process, state persisted as
  JSON in `local_storage_move` with pid + heartbeat): validate (absolute
  local path, no UNC, not nested either way, creatable/writable probe,
  free space ≥ library × 1.1 + 100 MB) → `copying` with robocopy
  `/E /COPY:DAT /DCOPY:T /R:2 /W:2` (resumable) and a progress walk every
  3 s → `verifying` (every source file present at the target with the
  same size, every `cc_files` path resolvable) → `switched` (setting set,
  `old_copy` recorded).  `failed`/`cancelled` leave the partial target for
  a resume; a dead process (API restart) shows as `interrupted`.
- *Import pause* while `copying`/`verifying`: PHP
  `Application_Common_Storage::assertNotMoving()` in the upload path,
  show-image and auto-dj logo uploads, `LocalImportScanTask::shouldBeRun`;
  the API refuses podcast downloads with 409.
- *Access:* the page calls PHP actions behind login + CSRF
  (`preference/storage-location-*`) which proxy to the API on localhost
  with the API key; the API endpoints use the default permission (API
  key or session) — unlike the unauthenticated soundcard endpoints.
- *Watchdog:* preflight `storage_root_unavailable` (error) when the
  effective root is missing or read-only; dashboard banner branch.

**Rejected.**  A delete button for the old copy (operator deletes by
hand); network paths in v1; moving the recording and import folders
along (separate settings, operator changes them by hand).

**Consequences.**  A move needs no `rastatime.conf` edit, no restart
and no database change; the stream is unaffected, imports pause for
the copy.  The first production move (C:\rastatime\media → D:\stor)
is the acceptance test of this section.

### 23.34 Rendered Settings Applied by the Playout (2026-09-16)

**Context.**  Four operator settings are compiled into `rastatime.liq`
at render time: the 24/7 recording (enabled, folder, format, bitrate),
the Main Output device, the crossfade duration and the stream outputs.
A change therefore needed RASTATIME-PLAYOUT (re-render) and
RASTATIME-LIQUIDSOAP (reload) restarted by hand; the UI said so after
Save, and the Main Output had an explicit "Apply now" button that
restarts the chain immediately.

**Decision.**  `__main__._render_settings_fingerprint()` hashes those
settings from cheap database reads (no PortAudio probe).
`PlayoutScheduler._maybe_settings_restart()` runs after every schedule
refresh: the first value after a start is the baseline (the start just
rendered it); a different value arms the existing planned-restart path
(§23.27): `_perform_planned_restart` at once when nothing is on air and
nothing starts within the quiet margin, otherwise `_boundary_restart_pending`
and the restart at the next file-to-file boundary in `_on_file_start`.
The re-render happens in-process (`render_for_restart`), so only
LIQUIDSOAP restarts; the standby source keeps the listeners.  A failed
attempt is retried after 30 minutes; a successful restart records the
current fingerprint as the new baseline.  "Apply now" stays for the
immediate case.

**Consequences.**  Save is enough for the four settings; the change is
live within two minutes plus the wait for a quiet moment or track
boundary (the same guarantees as the nightly restart: name-safe Main
Output or no restart, verified service state).  The first 24/7 hour
after such a restart is a partial file (`audio_start` in the sidecar).

**Addendum (same day).**  The first live run (bitrate 128 → 192,
restart 10:32:35–38) showed that `output.file` truncated the running
hour file on reopen.  `append=true` does not help: the %ffmpeg muxer
truncates regardless (measured), and the build has no native `%mp3`.  The
recorder therefore never opens an existing hour file - it continues in
`<hour>-00.2.<ext>` - and the cue sidecar lists the `parts` with their
creation times.

**Addendum 2026-10-28 - the repeated hour of the autumn clock change.**
The sidecar is keyed by the wall-clock hour the recorder names files by;
on 2026-10-25 both passes of 02:xx (CEST, then CET) landed in
`2026-10-25 02-00.cues.json` - 39 marks with `t` from the same nominal
hour and two `parts` at offset 0, nothing a reader could attribute.
`CueWriter` now works with the instant as well as the wall clock: `now_fn`
may return an aware datetime (its offset is used) or a naive local one
(`astimezone()` honours `fold`, so `datetime.now()` is right in the second
pass too).  Every sidecar gets `hour_start_utc` and `utc_offset`.  When the
primary sidecar of the wall-clock hour carries a different `hour_start_utc`,
the marks go to `<hour>-00.N.cues.json` (`sidecar_part: N`, `recording` =
its own audio part), mirroring the recorder's `.N.<ext>` files; `parts`
of the `.N` sidecar lists only files created from its hour on (60 s
grace), the primary one stops before its sibling.  A sidecar without the
UTC fields (written before this change) is continued as the same hour, a
restart inside a normal hour still adds a part to the one sidecar, and
the spring change needs nothing (the hour is skipped).  Tests:
`tests/test_cue_writer_fold.py` (both passes, part split, normal restart,
old sidecar, naive clock, offset text).  First live case 2027-10-31.  A script changed
by the startup render outside the boot window is applied through the
same path (`render_restart_pending` → reason "rastatime.liq changed at
the playout start"), which closes the last manual restart case: a
template or code update needs only the PLAYOUT restart.

### 23.35 Manual Backup via the UI (2026-09-16)

**Context.**  Backup was CLI-only (`docs/operator/BACKUP.md`): pg_dump,
config copies and a Task-Scheduler recipe.  Work-order point 10 asked
for a Settings page.  The 2026-05-31 evaluation stalled on the missing
async-job infrastructure; the storage move job (§23.33) has since
established exactly that pattern, so stage 1 (manual backup of
database + configuration) reuses it wholesale.

**Design.**  A `BackupJob` singleton in the API process (sibling of
`MoveJob`, `storage/backup.py`): state JSON in the site preference
`local_backup_state` with PID and heartbeat, so the page, a second
API worker and a restarted API agree on what is running; a dead job
surfaces as `interrupted`.  The backup folder is the site preference
`local_backup_folder`, validated like the move target (absolute local
path, created on demand, write-probed, refused inside the media
library).  One run produces one self-contained
`rastatime-backup-<YYYY-MM-DDTHHMM>.zip`:

- `db.dump` — `pg_dump --format=custom`, **streamed straight into the
  ZIP member** (no temp files).  Credentials come from Django's
  database settings — production fills them from `rastatime.conf`
  (operator decision) — and the password travels only as `PGPASSWORD`
  in the child environment.  The binary is found on `PATH` or under
  `C:\Program Files\PostgreSQL\*\bin`.
- `config/<files>` — every file directly inside the config folder.
- `manifest.json` — creation time, database, pg_dump version, contents.

A failed run deletes the partial ZIP, so the list never shows a
half backup.  Five API routes under `/api/v2/storage/backup*`
(status+list, validate, folder, run, download); the download endpoint
only serves names matching the strict backup pattern inside the
configured folder (traversal-safe by construction).  The legacy page
(Settings → Backup, `preference/backup`) talks to PHP proxy actions
(operator login + CSRF; API key server-side); the download is buffered
through PHP — stage-1 archives are megabytes, and media backups
(stage 2) will never travel through the browser.

**Stage 2 addendum (2026-09-17).**  The opt-in **media mirror**
(`local_backup_include_media`): after the ZIP, the job mirrors the
library into `<backup folder>/media` with robocopy `/MIR` (same flags
as the storage move job) — incremental by construction, deletions
purged, so the mirror is always the current library, not a history.
Then it verifies file-by-file (reusing `move.verify_copy`; a mismatch
fails the run).  The job state carries phases (`database` → `media` →
`verifying`) and mirror progress sampled every 3 s; a free-space check
before the run demands library × 1.1 minus what is already mirrored.
Cancel terminates only the mirror (the ZIP is complete by then) and
the next run resumes; a failed run keeps the partial mirror but still
deletes half ZIPs.  The mirror never travels through the browser.

**Stage 3 addendum (2026-09-17).**  Automatic backups follow the
plan above verbatim: the UI stores `local_backup_auto` (enabled,
every_days, retention_days); a **Windows scheduled task** registered
once by the operator runs `scripts/backup-auto.ps1` daily, which
calls the management command `backup_auto`.  The command decides
due-ness itself (newest ZIP older than the interval, one hour of
slack for early task fires), runs the very same `BackupJob` (waiting
for the daemon thread) and then prunes ZIPs older than the retention
- the newest backup always survives and the media mirror is never
pruned.  The page gained a slim Restoring box pointing at the
offline procedure.

**Deliberately not built.**  No restore endpoint: restoring replaces
the running database and stays the documented offline procedure
(BACKUP.md §7, `pg_restore` reads `db.dump` as-is).  No scheduler:
auto-backup (stage 3) will store its settings in cc_pref and run
through a management command registered once in the Windows Task
Scheduler — the worker service remains an idle stub and is not the
place for a first scheduler.

### 23.36 Import from FTP Server (2026-09-17)

**Context.**  Operator wish: a second import source next to the drop
folder, remote suppliers deliver to an FTP server.  FTP has no push,
so RASTATIME polls: `FtpImportScanTask` (legacy PHP task manager, the
same 5-minute piggy-back as the drop-folder scan, plus "Fetch now").

**Design.**  The task downloads audio files from the configured
remote folder **into the local Import Folder** and lets the existing
chain (quiet period, organize, analyzer) do everything else - one
import path, not two.  Transfers run through PHP-curl, which on this
build speaks `ftp`, explicit-TLS `ftps` (AUTH TLS via
`CURLOPT_USE_SSL`, verified against the CA bundle from §INSTALL_APACHE
3.1) and `sftp`.  Config is one JSON site preference
(`local_ftp_import_config`: enabled, protocol, host, port, username,
password, absolute remote path); the password is write-only in the UI
and never logged.

**Mailbox semantics.**  After a download whose byte count matches a
size probe, the remote original is deleted (QUOTE `DELE`/`rm` with
the absolute path); the account therefore needs delete permission - a
failed delete keeps the local copy and warns about the coming
duplicate.  Non-audio files stay on the server.

**Remote quiet rule.**  The replica with a growing file showed that a
post-download size probe alone misses bursty uploads (the probe can
land between two appends).  A file is therefore only fetched when its
size matches a sighting recorded at least 60 s earlier
(`local_ftp_import_pending`, {name: {size, seen_at}}); the
post-download probe stays as the second layer.  Servers that cannot
report sizes fall back to the probe layer alone.

**Bounds.**  Each cycle starts new downloads for at most 60 s
(RUN_BUDGET_SECONDS) so a piggy-backed web request is not held for
long; per-file timeout 240 s with a low-speed abort; the rest is
counted as "left for the next run".

### 23.37 Show-Boundary Crossfade and "No Fade during Crossover" (2026-09-27)

**Context.**  One crossfade value shaped every transition, and — as the
production log showed — the queue "crossfade" was a butt splice: PLAYOUT
skipped the playing track and pushed the next one afterwards, so
Liquidsoap's `cross` fell into the silence arm for a frame
(`Analysis … / -infdB`, then `-infdB / …` one second later) and the two
tracks never overlapped.  Operator decisions (2026-09-27): a real
crossfade inside a show; at a show boundary the old show fades out
while the new show's first track starts at full level at once; the show
value also governs Line-In / webstream switches (the same stream in both
shows stays seamless); start value 1 s; a per-track flag instead of the
never-active 8-second rule - first "Exclude from Crossover", the same
evening refined to "No Fade during Crossover" (the flagged track keeps
the overlap but is not faded itself); the LibreTime Fade-In / Fade-Out
fields disappear.

**Settings.**  `default_crossfade_duration` = Default TRACK Crossfade
Duration (renamed), `default_show_crossfade_duration` = Default SHOW
Crossfade Duration (new, `'1'`).  Both are in the render fingerprint
(§23.34), so a save is applied by the planned-restart path.
`cc_files.no_fade_crossfade` (legacy migrations 0059 + 0060, raw SQL in
`StoredFile`, checkbox in the metadata editor, exposed through the
Django `File` model to the playout).

**Metadata in the transition (2026-09-28).**  `add()` forwards the
metadata of the FIRST source in its list only, and `cross` replays the
ending track's metadata on its buffered tail.  With the tail in front
the new track's packet was lost and the replayed old one passed, so the
ICY title and the Live Text showed the previous track until the next
transition.  Every `add` shape therefore lists the new track first and
the tail is wrapped in `drop_metadata`; the `sequence` shape (show) was
never affected.  Bench (`on_metadata` on the bus, three tones): the
packet now arrives at the audible start of the new track in all five
shapes.

**Liquidsoap.**  `scheduled_x = cross(duration=BUFFER, rt_transition,
scheduled_q)` wraps the request queue ONLY; the silence arm stays
outside (`fallback([scheduled_x, silence_fallback])`), so a track that
ends into silence plays out and a track out of silence starts at once.
BUFFER = max(track, show, 0.5 s) is the tail `cross` buffers from every
track.  The transition function reads the shape from the interactive
string `rt_cross` and the flagged side from `rt_nofade` (old | new |
both | -), both set by PLAYOUT over telnet before each push / skip:

| shape | when | old track | new track |
|---|---|---|---|
| `track` | in-show, natural end | `fade.out(duration=T, delay=BUFFER-T)` — its last T seconds | waits `BUFFER-T`, then `fade.in(T)` — starts at its row start |
| `show` | show boundary, natural end | fades over its last S seconds | follows at the old track's end (`sequence`) |
| `show_skip` | overbook at a show boundary | `fade.out(S, max_duration(S, tail))` from now | `fade.in(0.05)` — at once |
| `track_skip` | in-show skip (layout off) | `fade.out(T, max_duration(T, tail))` | `fade.in(T)` |
| `instant` | silent or empty partner, or asked for | 50 ms | 50 ms |

"No Fade during Crossover" keeps the shape and the overlap: a flagged
NEW track comes in at full level (50 ms ramp) while the old one fades;
a flagged OLD track keeps its level to its end in the natural shapes (a
1 ms `fade.out` with a delay the tail never reaches - `fade.out` fades
whenever its delay is reached OR the remaining time is down to its
duration, and stays silent afterwards) and is cut with a 50 ms ramp in
the skip shapes, where it has to end now.  Both flagged = a plain
overlap.

Bench findings that shaped this (four test tones, left/right channel
separated, 100-ms RMS envelope of the recorded output): (a) a per-track
`liq_cross_duration` on the NEW track sets its head buffer in 2.4, not
the old track's tail — hence the fixed BUFFER and shape variable; (b)
`cross` pre-buffers the tail, so a skip also has a tail — as long as the
track has played longer than BUFFER (a track skipped within its first
seconds is cut hard); (c) `fade.out` on the buffered tail fades from the
tail's start, so the natural shapes use `delay=` (and a `blank` in front
of the new track) to fade the LAST T seconds; (d) `cross` runs its
end-of-track transition alone when the next request is not on the queue
when the tail window opens — the partner must be queued BEFORE
`end - BUFFER`.

**PLAYOUT.**  (d) leads to queue-ahead: `_arm_queue_ahead` fires
`BUFFER + 5 s` before a file row's start (the margin covers copying the
file into the cache, ~2 s, and row layouts whose overlap is shorter than
the buffer); when a file track is on air with audio left,
`engine.enqueue()` sets `rt_cross` and pushes the next track without
skipping (`_queued_ahead`, plus the predecessor it was queued behind).
At the row start `_on_file_start` adopts it.  Whether the predecessor is
cut is decided from the ENGINE's measurement: telnet
`scheduled.remaining` answers `"<rid> <seconds>"` for the request the
queue is on (rid tracked with `on_track`).  If that rid is the queued
successor, cross has already pulled it - the hand-over has happened and
nothing is skipped; otherwise a predecessor with more than
`BUFFER + 1.5 s` left is cut (overbook, `_skip` shape).  The row-based
estimate (`start + cue_out - cue_in`; never the row end, which the API
clips to the show end) is the fallback when the engine cannot answer.
`_on_stop` of the predecessor leaves the queue alone when a successor is
queued ahead (its `engine.stop()` would flush the successor; on clipped
rows STOP and PLAY fire at the same instant).  Without a queued track
the normal path pushes FIRST and skips only on overbook - a skip on an
idle queue would hit the new track.  Shape decision `_cross_mode` returns `<shape>/<nofade>`: different
`FileEvent.instance_id` → show/show_skip, else track/track_skip;
`nofade` = old | new | both | - from the tracks' flags.
`input_transition_seconds` (drain, bus) is the show value.

**Cue points.**  Found in the rehearsals: Liquidsoap 2.4 applies cue
points during request resolution from `liq_cue_in` / `liq_cue_out`
only; the LibreTime names `cue_in` / `cue_out` the engine annotated
since the migration were ignored (every track played from 0 to its end).
Now native keys.  Because the API clips `cue_out` of a track that runs
past its show to the show end, such a track ends by itself at the
boundary and the natural `show` shape runs (old fades over its last S
seconds, new on time) - the `show_skip` path is for tracks whose rows
were not clipped (manual layouts, late starts).

**Legacy scheduler.**  Unchanged: rows keep overlapping by the track
crossfade next to a flagged track as well (the flag changes the fade,
not the timing).  The interim "no offset next to an excluded track"
layout rule of the first version was withdrawn the same evening.

**Known edges.**  A track skipped within its first BUFFER seconds has
no tail to fade; foreign row producers that lay rows adjacent (no
overlap) get the crossfade T seconds early with a bounded,
non-cumulative drift; after an anomaly that leaves the queue idle (a
track shorter than its row) the queued-ahead successor starts up to
`BUFFER + 5 s` early.  Event starts are whole seconds
(`event_isoparse`) while rows carry microseconds, hence the 1.5 s skip
tolerance.

**Rehearsals 2026-09-27.**  Four runs with two test shows (three tracks
overlapping by the track crossfade, an overbooked boundary, a jingle
flagged for the crossover between adjacent rows).  Run 1 found
the clipped-row STOP/PLAY race and the queue flush; run 2 the ignored
cue points and the 1 s start rounding; run 3 the ambiguous remaining
(the measurement belonged to the successor cross had already pulled -
the skip hit it); run 4 passed: `track` at the true end of each track,
`show` with the old track fading over its last second and the new show
on time, the flagged jingle played out in full, `track` at the last
change.  The no-fade shapes were then verified in the bench (four
tones, left/right separated): flagged old track full to its end while
the new one fades in, flagged new track at full level at once while the
old fades, both flagged = plain overlap, overbook = hard cut.

### 23.38 TuneIn Now-Playing from the Playout (2026-09-28)

**Context.**  Settings → TuneIn Settings existed from LibreTime but was
only half wired in RASTATIME: the legacy `notify-media-item-start-play`
pushed file starts, the four-minute keep-alive lived in the old Pypo
fetcher (no longer running - TuneIn drops a display that stays quiet
for five minutes), webstreams and line-ins were never announced, and an
unreachable TuneIn threw inside the notify request.

**Design.**  `rastatime_playout/tunein.py` owns the push.  The scheduler
calls `TuneInPusher.now_playing()` where it writes the cue marker for a
new item (track: title + artist; webstream / line-in: the show name) and
`keepalive()` from the schedule refresh (re-sends the last payload when
the previous push is older than 240 s).  Settings are re-read from
`cc_pref` before every push (a save takes effect at the next item), the
HTTP GET to `air.radiotime.com/Playing.ashx` runs on a daemon thread with
a 10 s timeout, the XML answer's `head/status` decides success, failures
are logged without the partner key and back off until the next
keep-alive.  The legacy PHP push is removed; `update-metadata-on-tunein`
stays as a no-op for older clients.  A live DJ is not announced (the
switcher knows no title); the last item stays on the display.

### 23.39 Live Text Info (2026-09-28)

**Context.**  Other systems (website, displays, aggregators) want the
"now playing" line as a plain text file that is always current.  The
playout only knows title/artist of scheduled files; DJ titles (harbor
ICY) and webstream titles exist in Liquidsoap alone, and the operator
wants the file to match what listeners hear.

**Design.**  Liquidsoap builds the line: the ICY label function is
generalised to `label_for(fmt, m)` (formats 0/1/2, Off Air text, and -
new - "Station name - Show name" for a live source without artist and
title in every format), `icy_label` is `label_for(icy_format(), m)`, and
`livetext_report(m)` = `label_for(livetext_format(), m)` POSTed to the
playout listener `/live-text` for every metadata packet on the bus
(`bus.on_metadata`, hooked before the ICY rewrite so the raw fields are
seen).  `livetext_enabled` / `livetext_format` are interactive variables
the scheduler sets over telnet when the settings change (same refresh
hook as the ICY preferences).  `LiveTextWriter` (playout) dedups
identical lines, writes atomically (tmp + replace) into the public web
folder (`/live/now-playing.txt`, served statically by Apache: the
DocumentRoot is the legacy public folder and the rewrite rule skips
existing files), into an optional local file, and uploads to FTP / FTPS
(`ftplib`, PROT P) or SFTP (a curl with libssh2 - the Windows built-in
curl is Schannel-only) on a worker thread; a stale upload is skipped when
a newer line arrived.  Settings live in `cc_pref` (`live_text_*`, the FTP
block as one JSON row like the FTP import), edited in a new subform on
Settings → General above TuneIn; the FTP password never returns to the
browser.

### 23.40 Catch-up at the Offset, Re-timed Running Rows (2026-09-28)

**Context.**  Two audible restarts of the running track were traced in
the 2026-09-28 log.  (a) After a PLAYOUT restart the catch-up branch of
`_arm_file_event` started the in-progress track from its top ('Fade',
141 s in; the next track then measured 140 s of audio left where the
rows said 2 s and cut it with `track_skip`).  (b) A show-builder edit
of the running show (`POST /showbuilder/schedule-remove`) re-times the
rows that follow, including the running one: row 6252 kept its id but
moved 9 s and got a 2.18 s cue-in.  `_same_scheduled_item` compared row
id AND start, so the refresh declared the row "removed from schedule",
stopped it, and the catch-up restarted the same track from the top one
second before the successor took over.

**Decision.**  (a) The catch-up passes the offset (`now - start`) to
`_on_file_start(key, event, seek)`, which adds it to the cue-in - the
same `liq_cue_in` seek the DJ hand-back resume used all along.  An
offset past the audio plays nothing (the next row follows on its own
timer); a queued-ahead copy of the same track is dropped when the
offset exceeds 1 s, since it would start at the top.  (b) The identity
of a schedule item is row id + medium (`id`: file, webstream or line-in
configuration; line-ins additionally device + channel mapping); the
start is no longer part of it - row ids are serial and never reused.
`refresh()` rebinds a re-timed running row to its new key without a
teardown and keeps the event object that is actually on air (its
timing is the audio truth for the crossfade maths); a running row moved
INTO the future is treated as gone (stop now, it starts again at its
new start).  A stop from the refresh also clears the queued-ahead
bookkeeping, because `engine.stop()` flushes pending requests.  The
queue-ahead re-enqueues a successor whose cues or uri changed under
the same row (the queued request carries the old cues).

**Verification.**  Render/scheduler tests (`test_catchup_offset.py`);
live: PLAYOUT restart mid-track ("Catch-up … entering at +N s",
Liquidsoap seeks) and a show-builder removal on the running show
("rebinding, no teardown" instead of "removed from schedule").

### 23.41 Loudness Normalization — EBU R128, Stage 1 (2026-09-28)

**Context.**  The only level processing was ReplayGain per file, and
the analyzer measured it with ffmpeg's `replaygain` filter — the
ReplayGain **1.0** algorithm (RMS, 89 dB reference), not the BS.1770
measurement behind EBU R128.  Live sources ran unregulated and the bus
had no limiter.  The operator asked for R128 as an option; the
evaluation (BACKLOG) proposed three stages, stage 1 got the Go with a
freely settable target (−23 LUFS as the R128 default).

**Measurement.**  `analyze_loudness` runs after the ReplayGain step:
`ffmpeg -filter ebur128=peak=true` and the summary's integrated
loudness (LUFS), true peak (dBFS, used as dBTP) and loudness range (LU)
land in `cc_files.loudness_lufs / true_peak_dbtp / loudness_range_lu`
(legacy migration 0061; Propel is not regenerated, so
`CcFiles::updateFromArray` persists the three keys via raw SQL, the
Django `File` model carries matching fields for the API).  A silent or
undecodable file keeps the keys absent (NULL = not measured).  The
existing library is measured on demand: Settings → Streams "Measure
missing files now" / "Re-measure all" publish one analyzer message per
file with `options.loudness_only = true` and the file's absolute path;
the analyzer's `Pipeline.run_loudness` measures in place — no metadata
extraction, no move, no import status — and PUTs only the three keys
back (a failure reports nothing).  The ReplayGain 1.0 value stays as it
was; both live side by side.

**Settings and gain.**  cc_pref `loudness_mode` (off | replaygain |
r128; an old database derives it from `enable_replay_gain`, and setting
the mode keeps that switch in step for the legacy readers),
`loudness_target_lufs`, `loudness_true_peak_dbtp`.  `StreamPreferences`
(API `/stream/preferences`) exposes them; `loudness_mode` may be null
for a payload from before the setting.  The playout's
`file_gain_db(file, prefs)` computes the annotate
`replaygain_track_gain`: off → unity; replaygain → value + modifier (as
before); r128 → target − loudness, capped so that the file's measured
true peak never exceeds the ceiling; a file without a measurement uses
its ReplayGain value shifted by (target + 18), the 1.0 reference sitting
around −18 LUFS.  A settings change re-fills the schedule (legacy
`getSchedule()` + `update_schedule` to the playout) like the ReplayGain
modifier did.

**Liquidsoap.**  `${LOUDNESS_BLOCK}` after the replay-gain `amplify`:
in R128 mode `bus = limit(threshold=loudness_ceiling, attack=5.,
release=80., ratio=20., bus)` with `loudness_ceiling` an interactive
float — a sample-peak safety net (true-peak proper needs oversampling;
at a −23 LUFS target the headroom is large).  Mode and ceiling are part
of the settings fingerprint (§23.34), so a change is applied by the
planned restart.  Bench on the installed Windows build
(`xbench/bench_r128.liq`): `lufs()` metering, `normalize(lufs=true)` and
the ffmpeg `loudnorm` filter graph all run; the latter two are reserved
for stage 2 (live sources) and deliberately not on the bus.

**Where the gain is applied (2026-09-29).**  The per-track gain sits on
the request queue in front of the crossfade: `scheduled_g =
amplify(id="track_gain", override="replaygain_track_gain", 1.,
scheduled_q)` and `cross(..., scheduled_g)`.  `amplify(override=...)`
takes the value at a TRACK START; the bus-level amplify of the earlier
layout saw metadata without track marks at the crossfade transitions
(§23.37), so every track of a continuous run played with the gain of
the first one - for ReplayGain since 2026-09-27 and for R128 alike
(bench `xbench/bench_gain.py`: C annotated −4 dB played at A's −10 dB;
with the gain on the queue A −19.7 / B −29.6 / C −13.7 LUFS).  On the
queue each side of a crossfade carries its own gain.  Side effect: the
transition's silence test (`old.db_level < -50`) sees post-gain audio.
The true-peak cap of `file_gain_db` applies to BOOSTS only: MP3s
routinely measure +1..+2 dBTP and a decoder glitch read +15.2 in the
library; attenuating further for that would play the track below the
target, the bus limiter takes the peaks.

**Rejected for stage 1.**  Real-time `loudnorm` over the whole bus
(dynamic single-pass mode pumps on music, adds an ffmpeg clock to the
air chain, makes the per-file measurement pointless); replacing
ReplayGain with the R128 value (the two modes coexist so the operator
can switch back).

**Addendum 2026-10-24 - podcast downloads are measured too.**  The API
downloads episodes itself (`podcasts/download.py`) and writes the
`cc_files` row without the analyzer, so 109 of 134 episodes carried no
loudness values and played with the fallback gain (ReplayGain shifted to
the target, i.e. a flat -5 dB for a row without ReplayGain).  A codec probe
over all 134 files found MP3 (132) and OGG Vorbis (2) only, so the format
normalisation of the analyzer is not needed on this path; the gap was the
measurement.  `podcasts/loudness_queue.py` now publishes the same
`loudness_only` message the Settings button sends
(`SendLoudnessMeasurementToAnalyzer`: exchange `airtime-uploads`, topic,
durable, keys file_id / tmp_file_path / import_directory /
original_filename / options) right after the row is saved; the analyzer
measures and reports through `/rest/media/<id>` as for the button.  A
broker failure is logged and returned as `loudness_queued: false`, the
download succeeds regardless.  The existing episodes are backfilled with
Settings -> Streams -> "Measure loudness" (files without values only).

### 23.42 Per-User Table Layouts for the Library and the Timeline (2026-09-29)

**Context.**  Since the DataTables 1.13 switch (?jq3, retired as a flag
in 3d02d50) the library and timeline tables ignored their state
callbacks: 1.13 knows `fnStateSaveCallback` / `fnStateLoadCallback`,
not the 1.9 names `fnStateSave` / `fnStateLoad`.  DataTables fell back
to its built-in state - browser localStorage per page, dropped after
`iStateDuration` = 2 hours - so column order, visible columns and rows
per page came back as defaults (operator report).  The server copy
(`usersettings/set-library-datatable`) was no longer written.

**Decision.**  The layout is a per-user preference on the server, the
single source of truth: `rtDatatableServerState()` (common.js) loads it
before the first draw and posts it as the DataTables state JSON;
`iStateDuration: 0` (no expiry).  The load is a SYNCHRONOUS request, as
in upstream: with an asynchronous `fnStateLoadCallback` DataTables builds
the table only after the response, while the code right after
`$(...).dataTable()` expects it built - the library's post-init scroll
wrapper then enclosed the whole table with toolbar and pager (they
scrolled away) and the Buttons column pickers found no toolbar (seen
live the same day, fixed the same day).  DataTables saves on every
draw (the timeline redraws on its refresh timer), so only a changed
layout is posted.  Three `cc_pref` user values (JSON; the old
PHP-serialized 1.9 values do not decode and read as "no layout"):
`library_datatable` (dashboard, 38 columns), `library_builder_datatable`
(Schedule Tracks dialog, 37 columns - no Actions column, DataTables
rejects a state with a different column count) and `timeline_datatable`
(the same table on the dashboard and in the dialog).  Searches and the
current page are stripped: a page saved days ago can lie beyond today's
result set.

The advanced search pairs `sSearch_{i}` with `mDataProp_{i}` directly
(`Application_Model_Datatables::findEntries`).  The detour over the saved
`ColReorder` map existed for the 1.9 columnFilter plugin, which searched
a column's ORIGINAL position; the 1.13 filter (`liveColIndex`) searches
its current position, so with a real column order saved again the map
would pair a term with the wrong column.  `getOrderingMap()` is gone.

The library's decorated cells (checkbox, preview icon, cover image,
track type code, scheduled icon, actions) are column renderers
(`mRender`), no longer `fnCreatedRow` edits.  ColReorder rewrites every
cell from the row data (`rows().invalidate("data")`) after a reorder -
a drag, or the saved layout applied after the first draw - and a column
hidden while the rows were created is not in `nRow`; both showed the raw
data (track type id, artwork path, an empty but clickable preview cell).
`fnCreatedRow` only binds the click handlers, on its `cells` argument
(every cell, hidden ones included); the td elements survive an
invalidate.  The column headers of the scrolled tables are
`position: sticky` (dashboard.css).

**Verification.**  Live on the studio machine: dashboard and dialog load
their layout from the server after a reload (`oLoadedState`), no post
for an unchanged layout, the dialog keeps its own 37-column layout; a
hidden-then-shown column and a reordered layout (saved and dragged)
render decorated; toolbar, column headers and pager stay in place while
the rows scroll; the advanced search finds the 241 jingles by track type
in the default and in a reordered column order.

**Addendum 2026-10-24 - visible columns per media type.**  Operator wish
2026-10-23: Line-Ins, Webstreams, Playlists and Smart Blocks need other
columns than Tracks.  The DataTables state above stays the base layout
(column order, sort, rows per page, and the visibility of the type shown
last).  On top of it `library.js` keeps a profile `{type: {mDataProp:
bool}}` per user and per table, stored as `library_columns_by_type` /
`library_builder_columns_by_type` through
`usersettings/get-library-columns` and `set-library-columns` (same
`setDatatableSetting` validation, `table=builder` for the Schedule Tracks
dialog).  `applyColumnProfile()` runs inside `setCurrentTable()` for the
library table - i.e. at page load and on every media-type switch - and sets
each non-fixed column (`ftype`, `checkbox`, `image`, `options` never
change) to the saved value or, without a profile, to the type's default
(`COLUMN_PROFILE_DEFAULTS`: tracks cover/title/creator/type/genre/length/
uploaded/id; playlists + blocks title/description/length/owner/mtime/id;
webstreams the same plus website; line-ins title/description/length/mtime/
id), then rebuilds the advanced-search fields.  A `column-visibility.dt`
event outside the apply writes the current map into the active type's
profile and posts it (debounced 400 ms); the DataTables state save still
runs, so the base layout and the profile agree for the type on screen.

### 23.43 UI Primary Colour as a Setting (2026-09-29)

**Context.**  The interface accent was a hard-coded orange in some 90
places: `#ff5d1a` (RASTATIME), `#ff6f01` (LibreTime, radio page and
preview players), `#ff611f`, a dozen hand-picked shades for hovers,
gradients and the two selected-row tones, a jQuery-UI icon sprite in
orange for icon hovers, and orange PNGs (section arrows, the master
panel's progress strip).  The operator wants a station colour
(Settings → General), everywhere including the radio page and the
player widget.

**Decision.**  CSS custom properties.  `Application_Model_AccentColor`
reads `cc_pref.ui_accent_color` (station-wide, `#rrggbb`, empty =
default `#ff5d1a`) and derives the palette: `--rt-accent`,
`--rt-accent-rgb` (for `rgba()`), `--rt-accent-soft` / `-light` (12 % /
25 % white: the selected-row tones, light gradient tops),
`--rt-accent-dark` / `-darker` (18 % / 35 % black: visited links,
gradient bottoms, borders), and two text colours for use ON the
accent - `--rt-accent-fg` where the orange design had white text,
`--rt-accent-fg-dark` where it had black; each flips only when the
colour's relative luminance makes it unreadable (> 0.45 resp. < 0.18),
so the default orange (0.29) keeps both.  `styleTag()` prints the
palette as `<style id="rt-accent">:root:root{...}</style>` in all six
layouts and in the stand-alone embed views (player, weekly programme);
`:root:root` outranks the default palette that `styles.css` keeps in
`:root` as the fallback, wherever the block lands.  PHP computes the
shades, so no `color-mix()` dependency; the canvas-drawn waveform
timeline reads the variable via `getComputedStyle`.

Single-colour images become CSS masks filled with the accent: the
section arrow sprite (`arrows_collapse.png`) and the icon hovers that
swapped to the orange jQuery-UI sprite (mask = the white sprite at the
icon's position).  The progress strip PNG is a gradient over the accent.

**Out of scope.**  Signal and category colours (Bootstrap warning
orange, the stream-status info box, the static-smart-block legend, the
soundcard mismatch hint, the per-show calendar colours, the show slots'
fill bar in the calendar - fixed orange by operator decision); multi-colour
icons with orange parts (crossfade / fade / cue graphics, operator
decision); the installer's `setup-config.css` (runs before the database
exists).  The widgets' own accents (Now Playing / Weekly Programme /
Multi-View / Track History teal `#459B8F`, Song Request blue) follow the
primary colour too (operator decision the same day): their `--np-accent`
/ `--sr-accent` read `--rt-accent` (fallback: the default orange), the
text on solid accent fills uses `--rt-accent-fg`, and all embed views
print the style block.

**Verification.**  Default palette renders the previous orange on the
dashboard, library selection, pager, storage bar, scrollbars, Upload
heading, New Show form (focus border, arrows), radio page player; a
substituted palette (blue) in the browser switched all of them.

**Addendum 2026-10-26 - secondary colour.**  The operator listed the
blue elements as the "secondary colour": the show progress bar in the
header (`#02cef9` + PNG strip), the active-entry marker of the dashboard
menu and the sub-menus (`#1adeff`), the current track in Scheduled Shows
(`#1adeff`) and the `.btn-new` buttons (`#246b86` / hover `#185b6e`).
Settings → General → Secondary Color (`cc_pref.ui_secondary_color`,
empty = `#1adeff`) works like the primary colour; the same class derives
`--rt-secondary`, `--rt-secondary-fg` (black, white only below luminance
0.18) and, for the buttons' white text, `--rt-secondary-button`: the
colour mixed with black in 5 % steps until white reaches WCAG AA 4.5:1
(a dark colour stays as it is; the default gives `#0e7a8c`), plus a
15 % darker hover.  `styleTag()` prints both palettes in the one
existing block, so no layout changed; `styles.css` repeats the default
secondary palette in `:root`.  The progress strip PNG became the same
white sheen over the colour as the song bar.  Other blues (Bootstrap,
category / signal colours, the bandwidth bar, the widgets' own accents)
are out of scope.

### 23.44 Crossfade per Track Type and "Exclude from Crossover" (2026-09-29)

**Context.**  One house value (Default Track Crossfade Duration, 3 s)
shaped every in-show transition.  The hourly block TOH jingle → day
teaser → news intro → BBC relay is laid out butt to butt; Liquidsoap
started each transition 3 s before the end of the old track, so every
successor ran 2–3 s ahead of its row, and after two transitions the
intro ended 5 s before the relay's row started: silence, every hour
(24/7 recording, 2026-09-29 10:01).  Re-filling the show would have
overlapped the rows by 3 s instead - no silence, but the block 9 s
shorter, the intro cut by the relay and the short jingles all fade.
The operator chose both remedies: a crossfade per track type as the
default and a per-track exception.

**Data.**  `cc_track_types.crossfade_duration` (NULL = house value; the
stock Jingles type starts with 0) and `cc_files.exclude_crossfade`
(legacy migration 0062).  The track editor offers ONE three-way field
"Crossover" - as the track type / No Fade during Crossover / Exclude
from Crossover - that writes `no_fade_crossfade` and
`exclude_crossfade` together, so the two exceptions exclude each other.

**The pair rule** (one rule, two implementations that must agree:
`Application_Model_Scheduler::crossfadeOverlapBetween` and
`PlayoutScheduler._pair_crossfade`):

| Pair | Overlap |
|---|---|
| file → file | the smaller of the two tracks' values (type value, else house track value; 0 for an excluded track) |
| file ↔ webstream / line-in | the smaller of the file's value and the house SHOW value (the bus switch fades with the show value) |
| live → live | the show value |

Never more than the crossfade buffer (max of the house track and show
values, at least 0.5 s) - that is all the tail `cross` holds.

**Row layout (legacy).**  `calculateCrossfades()` lays an instance out
pair by pair and runs after every insert, move and removal.  It stores
the times with raw SQL and microseconds (the Propel setters store whole
seconds; a row that loses its fraction starts before its audio and the
rows drift ahead over a long show), writes only rows that change, and
leaves every row that has already STARTED alone - the playout plays
from those times (`removeGaps()` follows the same rule).
`relayoutFutureInstances([fileId])` runs it for every instance that has
not ended: after a change of a track type's value, of a track's Exclude
mode, or of the house values (which never re-laid anything before - the
origin of the mismatch).

**Playout and Liquidsoap.**  The transition mode grows a third field
when the overlap differs from the house value (`track/-/0.00`); the
engine sends it as `rt_dur` (−1 = house value) next to `rt_cross` and
`rt_nofade`.  The in-show shapes read `d = rt_dur()` at run time:
d < 0.05 → `sequence([old, new])` (the old track plays out, the new one
follows at its end), else the known overlap shape with
`wait = buffer − d`.  A track that takes no crossfade is not faded at a
show boundary either.  Bench (three tones): with d = 0 the successor
starts exactly at the predecessor's end, no gap and no level dip; with
1 s and with the house value it starts that much earlier.

**Tools.**  `C:/Temp/optd/xf_layout_dryrun.php` (the pair rule without a
database; the layout of given instances or of a synthetic mix inside a
transaction that is rolled back) and `xf_relayout.php` (dry run or
`--apply` for all upcoming instances).

**Addendum (2026-09-29): a live item after a file track.**  Event
`start` / `end` stay whole seconds (keys, timers, identity), the rows'
exact times travel next to them as `start_exact` / `end_exact`.  The
audio of a file track leaves the air at *exact row start + clip + chain
lag*; the lag (audio position against the rows) is measured at the push
that starts a chain - onto an idle queue, after a cut, or a catch-up,
where the offset counts - and tracks queued behind it follow
sample-accurately.  The engine is not asked: inside its last BUFFER
seconds a track sits in the cross operator's tail and
`scheduled.remaining` reports nothing for it.  `_hold_for_file_tail()`
delays the gate of a pre-warmed webstream / line-in until that end minus
the overlap of the pair (file to live: the smaller of the track's value
and the show value); `_let_file_run_out()` does the same for the stop of
a file track.  Both give up above `FILE_TAIL_HOLD_MAX_SECONDS` (4 s,
overbook: cut now), while a DJ is on air, and for a cold start (which
has its own start-up time); after the wait they check that no other
item has taken the spotlight.

**Addendum (2026-10-01): the other direction.**  The same whole-second
effect shifted everything after a live item: the file pushed after the
relay started up to a second before its row, the relay's gate closed up
to a second early, and the rest of the show moved forward by that much.
`_wait_for_exact_time(key, when, what)` waits for `start_exact` /
`end_exact` (at most `EXACT_TIME_HOLD_MAX_SECONDS` = 1.5 s; a larger
delay is a late timer or an odd row, acted on at once; nothing while a
DJ is on air) and reports whether the key still owns the spotlight.  It
runs (1) in `_on_file_start` for a fresh push after a non-file
predecessor - not for a catch-up, and not behind a playing file, where
the queue holds the push and an early push is free; (2) in
`_hold_live_start` (the renamed `_hold_for_file_tail`) for a pre-warmed
live item whose predecessor is not a file; (3) in `_on_stop` for a live
item, after the file branch.  Cold live starts keep their start-up
time.  The stop and the successor's start both wait for the same
instant and race there as they did on the whole second.  Measured
2026-10-01 10:00 before the fix: Showteaser 0.6 s before its row, gate
closed 0.8 s early.

**Addendum (2026-10-01): quiet tails.**  The transition function had
inherited a shortcut from the old crossfade: a tail quieter than -50 dB
(`old.db_level`, cross's analysis of the buffered last BUFFER seconds)
was handed over like an empty one - `rt_instant`, a 50-ms fade - which
discards the whole buffered tail, not only its silent part.  A track
ending in a long fade therefore handed over 3 s early, every later row
ran 3 s ahead of the schedule and the playout's row-based model
(`_file_audio_end`, the holds) was 3 s wrong: on 2026-10-01 the relay's
gate opened 2.6 s after the intro was over.  With the R128 gain on the
queue the condition fires on most fade-outs.  The shortcut is removed;
only an explicit `instant` or a tail with less than 0.15 s left takes
the 50-ms path.  A quiet tail is part of the row and plays out - the
cue points (§23.45) are the place to trim it.  Found with an envelope
correlation of the recording against the files (every track of the
preceding show +0.9 to +1.4 s behind its row, the one after the fade
-1.6 s) and reproduced in the bench (`xbench/bench_quiet_tail*.liq`).

**Addendum 2026-09-30 - "No Fade during Crossover" as a type preset
(migration 0063).**  The operator asked for an "Exclude from Crossover"
checkbox on the track type; that preset already exists as Crossfade
Duration = 0 (both give a side value of 0 in `crossfadeOverlapBetween`
and `_track_crossfade`), so it was declined.  What the type level did not
have was the other exception: `cc_track_types.no_fade_crossfade`.  The
effective flag of a track is resolved ONCE, in the playout
(`schedule._effective_no_fade`): the track's own `no_fade_crossfade`
wins; an excluded track never takes the preset (no overlap to keep its
level in); a track set to "As the track type" takes
`track_type_no_fade`, a read-only field of the file serializer next to
`track_type_crossfade`.  The row layout is untouched - the preset
changes the fade shape, not the overlap - so a change of the preset
only pushes the schedule (`Tracktype::save()` reports which of the two
presets changed; a changed duration still re-lays the upcoming rows).
The track editor's three-way field keeps its options; "As the track
type" now inherits both the duration and the preset.

### 23.45 Cue Points: Detection, Validation, Propagation (2026-09-30)

**Context.**  The analyzer detects cue points once, at import
(`analyze_cuepoint`: ffmpeg `silencedetect`, quieter than -60 dB for at
least 0.3 s at the head or the tail).  The schedule keeps its own copy of
a file's cue points in every row (`cc_schedule.cue_in / cue_out /
clip_length`, taken when the row is inserted), and the track editor
accepted any cue out (6.90 s on a 5.97 s file).  Since the crossfade per
track type (§23.44) lays jingles out without an overlap, every silent
tail is heard: all 24 TOH jingles end about a second before their cue
out.  Fixing that by hand meant editing 24 files and refilling every
show that schedules them.

**Model.**  `Application_Model_CuePoints` (legacy):
- `detect(path, length)` runs ffmpeg with the analyzer's filter chain and
  parses `silence_start` / `silence_end`; a silence that reaches the end
  of the file has no end line and counts as open.  The analyzer's rule
  applies: only a silence at the top moves the cue in, only one that
  reaches the end moves the cue out.  The binary comes from
  `FFMPEG_PATH`, else `C:/ffmpeg/bin/ffmpeg.exe`, else the PATH.
- `clamp(cuein, cueout, length)`: cue in never below 0, cue out never past
  the length, at least 50 ms between them (else the whole file).
- `applyToFutureRows(fileId)`: one UPDATE ... FROM cc_files that copies
  the file's cue points into its rows of upcoming instances (`starts >
  now`, `modified_instance = false`) and returns the instance ids.
  `ends` is not touched: `relayoutInstances(ids)` runs
  `calculateCrossfades()` (§23.44, reads `clip_length`) per instance and
  pushes the schedule once.  Started rows are never re-timed.

**Entry points.**  (1) The track editor: `StoredFile::setDbColMetadata`
clamps cue in / out against the length before the save and, when they
changed, propagates and re-lays afterwards.  (2) The library toolbar
button **Cue Points** (`LibraryController::redetectCuePointsAction`,
`library/redetect-cue-points`, selected tracks as `media[]` like
`delete`): detect, store with raw SQL (Propel classes unchanged), collect
the instances of all changed files, one re-layout pass, JSON summary
(measured / changed / skipped).  Files longer than
`DETECT_MAX_SECONDS` (15 min) are skipped - a full decode of an hour
takes about 10 s, and the action exists for jingles.  Detection of a
10-s jingle takes ~0.1 s.

**Decision (operator, 2026-09-30).**  Detection inside the legacy app
("way A") rather than the analyzer with an API-to-legacy callback ("way
B"): one place for measurement, propagation and layout, deterministic
and immediately visible; the price is the detection logic existing twice
(Python at import, PHP on demand) with the same parameters.

**Tools.**  `C:/Temp/optd/cue_dryrun.php`: unit checks of the parser,
the rule and the clamp; detection on library files by id (read-only);
apply + re-layout of one file inside a transaction that is rolled back.

**Addendum (2026-09-30): webstream length.**  A webstream's Default
Length is copied into the rows the same way, so
`applyWebstreamLengthToFutureRows(streamId)` (same UPDATE ... FROM
pattern on `cc_webstream.length` -> `clip_length`, `cue_out`) runs from
`Application_Model_Webstream::save()` for an existing webstream, followed
by `relayoutInstances()`.  A longer relay can push rows past the show
end; the layout does not cut them (the API clips `ends_at` / `cue_out`
for the playout as before), the tool `ws_length_apply.php` reports such
rows before anything is saved.

**Addendum 2026-11-01 - the analyzer never measured cue points on this
machine.**  The ffmpeg build logs the silence filter as
`[Parsed_silencedetect_N @ ...]`; the upstream regex in
`pipeline/_ffmpeg.py` matched `[silencedetect @ ...]` only, so
`compute_silences()` returned an empty list without an error and every
import kept `cue_in = 0`, `cue_out = length` (24,857 of 24,999 library
files, from the first imports in May on).  The Library button above
measures through the legacy PHP path and was therefore the only working
route.  The pattern accepts both prefixes since `686ad377` (regression
test `silencedetect_parse_test.py`); the analyzer suite, now part of
`run_tests.ps1` and of the CI matrix, would have caught it.

**Library-wide re-detection (2026-11-01 15:58, operator go).**
`frontend/legacy/scripts/cue_redetect_all.php` runs the model above from
the command line: `--dry-run` (shardable by `id % N`, retry of skipped
rows from earlier reports) measures and writes a CSV with old and new
values plus outlier flags (cue in > 10 s, silent tail > 30 s, clip < 1 s);
`--apply [--skip-flagged] <csv...>` writes the reviewed numbers in one
transaction with the button's UPDATE, `applyToFutureRows()` per file and
one `relayoutInstances()` pass; `--restore <csv...>` writes the old values
back the same way.  Measured 4 s per hour of audio; the whole library
(1,775 h) took 40 min in four parallel shards.  Result: 19,997 of 24,857
files change, 22 flagged outliers left to the operator, 19,975 applied in
10 s, 65 upcoming instances laid out again, every upcoming row equal to
its file afterwards.  Finding on the way: `escapeshellarg()` turns `!`
and `%` into spaces on Windows, so `detect()` failed on 383 paths (the
button too); it now runs ffmpeg through `proc_open` with an argument
array and reads stderr only (stdout to the null device - reading two
pipes in sequence deadlocked once stderr filled).

### 23.46 In-App User Manual and the RASTATIME-only Help Menu (2026-10-01)

**Context.**  Help -> User Manual opened libretime.org, "Get Help Online"
the LibreTime forum, "Contribute" and "What's New?" the LibreTime
project - none of which describes this fork any more, while the real
manual (EN/DE/FR/ES Markdown under `docs/manual/`, index `USER_MANUAL.md`
at the repository root) was readable only in the repository.

**Decision (operator, 2026-10-01).**  Serve the manuals in-app, rendered
server-side with Parsedown 1.7.4 (`frontend/legacy/library/Parsedown.php`,
one MIT file, frozen, no composer step - the first and only Markdown
renderer in the legacy stack).  Alternatives weighed: an own minimal
renderer (edge cases, maintenance), marked.js client-side (same
dependency question, empty page without JS), static pre-rendering (a
build step every doc change would have to remember).

**Routes.**  `/manual` -> index in the user's UI locale; `/manual/<lang>`
index; `/manual/<lang>/<CHAPTER>` -> `docs/manual[/<lang>]/<CHAPTER>.md`;
`/manual/doc/<repo path>` for any other Markdown below `docs/` (operator
runbooks) and the two root documents the manuals link to.  There is
deliberately **no router route**: the navigation menu assembles every
link with the route that matched the current request, so a custom route
broke the whole menu ("Cannot assemble. Reversed route is not
specified").  The default module route delivers `/manual/de/LIBRARY` as
action `de`; `ManualController::__call()` catches every `*Action` and
reads the path from `getPathInfo()` itself.  Unknown chapters redirect to
the language index; the doc path is whitelisted (`docs/` or the two
root files, `[A-Za-z0-9_./-]`, no `..`).

**Rendering.**  Relative links are resolved against the file's
directory and rewritten to the routes above (fragments kept); anything
outside the whitelist goes to the GitHub blob on `main`.  Headings get
GitHub-style ids (lower case, punctuation dropped, spaces to dashes,
duplicates numbered) so the manuals' `#section` links work.  A language
bar offers the same chapter in every language that has it.  Styles:
`.manual-content` in styles.css (reading-sized type, dark tables, code,
quotes); the layout's sub-menu stays (parent_page Help).  ACL resource
`manual`, allowed for every role.

**Help menu.**  Getting Started (text now "RASTATIME", links the in-app
manual; `PRODUCT_NAME` stays "LibreTime" for API compatibility), User
Manual (in-app), Contribute to RASTATIME (`RASTATIME_GITHUB_URL`),
What's New? (`RASTATIME_RELEASES_URL`); "Get Help Online" removed.
`USER_MANUAL_URL` is now `/manual` (its JS copy and the Streams help
link follow).  Catalogues: "Contribute to RASTATIME" and the revived
"For more detailed help, read the %suser manual%s." in all four
locales (`po2mo.py --all`, Apache restart by the operator).

### 23.47 Output Processing with Stereo Tool (2026-10-02)

**Context.**  EBU R128 stage 1 (§23.41) normalises *files*; live sources
get a static input gain, the bus only a true-peak limiter.  The output is
R128-compliant by construction as long as every source is normalised -
a DJ show is not.  Distribution partners must receive a compliant stream
regardless of source, and the operator wants a defined broadcast sound:
Stereo Tool, as an optional plugin, off by default, because the project
will be offered to stations without a licence.

**Design.**  Liquidsoap 2.4.4 (this build) ships the `stereotool()`
operator (`library_file`, `license_key`, `preset`, `load_type`).  The
renderer puts it on the whole bus after the per-track gain and the
loudness limiter and before the ICY rewrite, so every output - Icecast
streams, the 24/7 recording, the Main Output - carries the processed
signal: `${STEREOTOOL_BLOCK}` in the template, `_render_stereotool_block`
in `liquidsoap_config`.  Settings in `cc_pref`
(`stereotool_enabled|library|preset|license_key`), edited under Settings
-> Streams -> Output Processing; the playout reads them through the ORM
(`_resolve_stereotool`) - the licence key stays out of the HTTP API and
the logs ("licence set / not set") and is written into `rastatime.liq`
like the harbor passwords.  The settings fingerprint carries the key as a
short hash, so a change is applied by the planned Liquidsoap restart.

**Safety (reliability before modernity).**  `liquidsoap --check` does not
load the library (bench 2026-10-02: rc 0 with a non-existent path, the
start fails with "File not found"), and an instance that dies at start is
an NSSM crash loop.  Three nets: (1) the block is rendered only when the
library file exists; (2) `PlayoutScheduler._settle_after_restart` - the
stays-up check after every planned restart - renders again *without*
Stereo Tool and restarts once more when the outcome had it active and the
instance is gone, setting `STEREOTOOL_LOCKOUT` for the rest of the PLAYOUT
run; (3) the preflight scan `stereotool_unavailable` reports whenever the
setting is on but the last render left it off (`STEREOTOOL_STATE`, written
by the renderer).  The broadcast never depends on the plugin.

**Addendum 2026-10-02 17:20 - live.**  Bench with the real library
(`libStereoTool_64.dll`, 111 MB; the `.lib` beside it is the import library
for compiling, not needed): loads, "Valid license: true" without a key
(free version, no licensed features in use), Stereo Tool 11.05 / API 256,
latency 0.09 s, about +3 % of a core.  `liquidsoap --check` still passes
with a missing DLL.  The operator enabled it in Settings -> Streams; the
fingerprint armed the restart, which ran at the 17:20 show boundary: the old
instance shut down cleanly, the fresh one was back after 3 s with all mounts,
no lockout.  Test show (six tracks, default preset, no licence): every track
-23.3..-23.5 LUFS, whole show -23.4 LUFS, true peak -10.2..-11.6 dBTP (the
default preset limits ~10 dB below the R128 ceiling - preset choice open).
Memory: private bytes ~1000 MB (+10 MB/h as before; the preflight metric),
working set trimmed to 300 MB after the start - the soft restart trigger
(1536 MB in the window) is reached after ~2 days instead of ~6.

**Open.**  The licence (the operator buys one next week), the preset by
ear, the memory trend over a week.  Stage 2 (live regulator, §23.41) only
if still needed afterwards.

**Preset (2026-10-21).**  The library without a preset processes nothing
(offline run: a +2.1 dBTP square passes untouched; live: a line-in at
−14.7 LUFS reached the recording unchanged), so the 2026-10-02 figures
were the programme's own peaks.  The operator wants an R128-conformant
stream without an AGC: `config/stereotool/rastatime-r128-transparent.sts`
enables only the Final Limiter (`Pre-amp` 1.135 = +1.1 dB) with
`[Common] Hard limit output=1`, `Oversample limiters=1` and
`Post amplifier` 0.881 (−1.1 dB): unity gain below the ceiling, true
peaks at −1.0 dBTP.  A preset only sets the keys it names; the keys and
sections are those of the standalone application's `stereo_tool.ini`
(`Pre amplifier=10` there explains a +17 dB first attempt; `[HD] R128
mode` is a loudness ceiling and was rejected).  Loudness conformity
(−23 LUFS) stays with the sources: per-track gain for files, Input Gain
for webstreams and line-ins.  Harness `C:/Temp/optd/stpreset/st_run.liq`
+ `st_measure.sh`; README next to the preset.  The Liquidsoap limiter
ahead of Stereo Tool stays as the safety net of the fallback path.

**Preset "16 LUFS clean" (2026-11-09).**  The transmitter sites (stream
receivers in front of transmitters with their own processing) got a
signal 7-10 dB quieter than before the R128 switch of 2026-09-29.
Operator go for a -16 LUFS stream without an AGC:
`config/stereotool/rastatime-16-clean.sts` = the transparent preset with
`[Common] Pre amplifier` 2.2387 (+7 dB) and `[HD] R128 mode=0`.  The
per-track R128 levelling at -23 LUFS stays (the balance between sources
is unchanged); Stereo Tool lifts the whole bus by 7 dB and holds true
peaks at -1 dBTP.  Offline on 311 s of real programme: -16.0 LUFS,
-1.0 dBTP, LRA 11.8 LU, gain ride 0.0 dB.  Rejected after measuring:
`[HD] R128 mode` (a loudness ceiling: -18.3 LUFS, up to 5.7 dB riding)
and the factory AGC (`[Pre Compressor]`, engages only with >= +12 dB
input gain, rides 1.7-3.4 dB inside a song); its speed keys freeze it at
once in a preset file, so AGC tuning stays in the application.  The
stream leaves R128 conformity; the R128 feed gets a separate mount.
Harness: `st_host.py` loads the library once through ctypes (signatures
from Liquidsoap's `src/stereotool/stereotool.ml`, load type totalinit
10387; `stereoTool_Reset` must come before `stereoTool_LoadPreset`) -
each Liquidsoap harness run left an unkillable process of ~1 GB.

### 23.48 Catch-up after a Planned Restart at a Track Boundary (2026-10-02)

**Observation.**  The 17:20 test show (the first one after the Stereo Tool
activation) ran +3.9 s behind its rows from the first track to the
StationID at its end (envelope correlation of every track head against
the 24/7 recording; the 08:00 block without a restart: +0.30 s).  Stereo
Tool adds 0.09 s, so it was not the cause.

**Cause.**  `_on_file_start` performs an armed boundary restart
synchronously (§23.27: stop, start, back after ~3.8 s) and then pushed the
track at its cue-in, as if no time had passed.  Every later track of the
file chain starts when its predecessor's audio ends (§23.44), so the chain
inherited the delay; a live item or a layout gap would have re-synchronised
it (§23.44 addenda), a pure file chain never does.

**Decision.**  Operator: (a) catch up - the track enters its audio by the
time the restart took, the show keeps its times; (b) leave the chain late
until the next live item - declined.  `_catch_up_after_boundary_restart`
returns the elapsed time since the row's exact start as the catch-up seek
when it exceeds `BOUNDARY_RESTART_CATCHUP_MIN_SECONDS` (0.5 s, timer
granularity); the existing seek path (§23.40) does the rest: cue-in offset,
clip length, chain lag noted at 0.  Nothing changes for a late PLAY without
a restart.  Tests: `test_catchup_offset.py` (restart of 3.8 s -> cue-in
+3.8 s, clip shortened, chain lag 0; 0.3 s -> untouched; no restart ->
untouched).  The nightly restart (§23.27) and the settings restart
(§23.34) use the same path, so a show after the 04:00 window keeps its
times too.

### 23.49 Per-Line-In Input Gain (2026-10-02)

**Request.**  Operator: the webstream input gain (§23.10) for line-ins as
well.  At the R128 level acceptance (2026-10-02) the webstream gain was the
lever that brought every source to −23 ± 1 LUFS; a studio feed could only
be trimmed at the mixer or the interface.

**Decision.**  Operator (option A): the gain lives in Liquidsoap, the same
pattern as `webstream.gain`.  Declined (B): an FFmpeg `volume` filter in
the MME feeder - it would cover the feeder path only (not the dshow
fallback), act in the int16 path before the MP3 encode (a boost clips
there), and change only with a feeder restart (no new value on a
same-device transition, no later live trim).

**Schema / API.**  `rastatime_linein.input_gain_db` FLOAT, default 0
(migration `linein 0005`; a RunPython step keeps the DB default on
PostgreSQL, because Django 4.2 drops it after AddField and an API process
on the previous code would otherwise violate NOT NULL on create).  Domain
`LineIn.input_gain_db`: finite number, −20…+20 dB, kept by every `with_*`
builder, in `to_dict` / `from_dict` (missing key = 0).  REST create and
PATCH accept it optionally (400 outside the range), GET returns it.
Legacy: `Application_Model_Linein::getInputGainDb()`, the dialog field
"Input Gain (dB)" (the webstream dialog's field and strings, translated
DE/FR/ES now for both dialogs), `LineinController::saveAction` clamps like
`WebstreamController`.

**Playout.**  `LineinEvent.input_gain_db` (`None` from an API without the
column = unity).  The .liq wraps the folded arm:
`linein_gain = interactive.float("linein.gain", 1.0)`,
`linein = amplify({linein_gain()}, fallback(…))` - before the bus switch,
so the switch fades, the R128 limiter and Stereo Tool see the trimmed
level.  `engine.linein_set_gain(dB)` converts to linear (unity for
`None` / 0, so no value carries over) and sends `var.set linein.gain`; a
.liq rendered before this answers "variable not found" -> one warning, the
line-in plays at unity.  `PlayoutScheduler._apply_linein_gain` runs on
every path that puts a line-in on air: `_on_linein_start` before its early
returns (a same-device transition keeps the capture but takes the new
value; a DJ-held or pre-warmed line-in opens later with the right one),
the DJ resume (`_resume_scheduled_locked`) and
`_apply_initial_liquidsoap_state` (a fresh Liquidsoap starts at unity).
Not at the T−10 s pre-warm: the gate is closed then and the slot start
sets the value before it opens.

**Effect timing.**  The schedule refresh (120 s) cancels and re-arms every
timer with fresh events, so a changed gain reaches every slot that starts
after the next refresh; a line-in on air keeps its value until its slot
ends (live trim: BACKLOG 💡).

**Tests.**  `tests/unit/audio/test_linein_input_gain.py` (domain range and
type, builders, dict round trip, API create/patch/serialise),
`test_scheduler_linein.py` (start, unity reset, same-device transition,
DJ-held start, resume, fresh Liquidsoap), `test_liquidsoap_engine.py`
(dB -> linear, unity, old script, telnet error, wire form),
`player/test_linein_events.py`, the render test, and the existing
`liquidsoap --check` of the full script with every arm.  Round trip
POST -> PATCH -> GET against a scratch database with the migration,
reverse migration included.

### 23.50 Queue-ahead and Rows Shorter than the Lead Window (2026-10-03)

**Observation.**  The night measurement of 2026-10-02/03 (every file row of
two test shows correlated against the hourly recordings) found the file
chains on their rows to within 0.5 s over seven hours, with one exception:
at 23:36 the layout Sweetlove -> StationID tief (3.2 s) -> StationID Kreisky
(4.9 s) -> Butter aired as Kreisky, tief, 0.2 s of dead air, Kreisky again,
Butter 2.9 s late (and the chain with it to the show end).

**Cause.**  `_on_file_queue_ahead` (§23.44) runs BUFFER + 5 s before a
row's start and, finding a different row on the queue, took it for stale
(a removed or re-cued row) and flushed it.  With rows shorter than those
8 s the queue-ahead of the second jingle fires while the first is queued
and correct, the third's fires while the second is queued; each flush
displaced the real successor, and the displaced rows' own start timers
pushed them afresh behind whatever was playing.  The log shows exactly two
such replacements since the queue-ahead exists, both that night.

**Fix (abbcba2).**  A queued row that is still armed (`_armed_events`,
compared by schedule identity, not key) and starts no later than the new
row stays on the queue; the new row returns and starts the normal way at
its own timer, behind the jingle then playing.  A queued row that vanished
from the armed set, or that moved behind the new row, is still replaced
(the 2026-09-28 re-cue case).  Tests: `test_crossfade_shapes.py` (armed
earlier row stays; vanished row replaced; later row replaced).

### 23.51 Short Jingles, Part Two: Deferred Queue-ahead and the Refresh Race (2026-10-03)

**Observation (test show 12:15, three single StationIDs of 2.7-4.9 s between
tracks).**  The 23.50 fix held: "stays queued ahead" three times, no swap.
Two new defects: (1) behind the 2.7 s jingle 0.6 s of digital silence
(12:40:23) - the music row's own PLAY at its row time left Liquidsoap
0.3 s to resolve the request, cross had no partner; behind the 4.9 s jingle
it worked (+0.21 s, no gap).  (2) At 12:17:55 the 120 s schedule refresh
landed in the start second of a 3.9 s jingle: the refresh declared the
predecessor (end 0.08 s ago) "truncated to past" and stopped it, flushing
the queued jingle, then found the jingle "in progress, started 0 s ago" and
caught it up while its timer PLAY was executing - the jingle aired twice and
the chain ran 3.5 s late until a skip at 12:26.  First occurrence in the
log; with timers on whole seconds and a drifting refresh phase it recurs.

**Fix (1) - deferred queue-ahead.**  `_on_file_queue_ahead` remembers the
row it holds back (`_deferred_queue_ahead`); `_on_file_start` runs
`_queue_deferred_ahead` in its `finally`, which queues that row behind the
now-playing jingle when it is still armed and not the current row.  The
refresh clears the memo (`_cancel_all_timers`); the re-armed queue-ahead
timers rebuild it.

**Fix (2) - the refresh race.**  `_on_file_start` is a wrapper that marks
the row in `_starting` for the duration of `_on_file_start_impl`; the
catch-up branch of `_arm_file_event` skips a row that is starting right now
(schedule identity).  The teardown of a playing row whose end lies less
than 1.5 s in the past is skipped while its successor is queued ahead: the
STOP timer and the queue hand over by themselves.  A row truncated longer
ago (a cancelled show) is still torn down.  Tests: `test_catchup_offset.py`
sections E and F (six tests).


### 23.52 Go-Live Stage 1: Internal URL, Listener Streams via Apache, TLS Host (2026-10-04)

**Context.**  Way A (BACKLOG "Internet-Erreichbarkeit via HTTPS"): the
studio machine itself serves `https://rastatime.example.org` (fixed
public IP), the DJ dial-in stays plain HTTP on :8001.  Stage 0 rotated
every secret and bound PostgreSQL, RabbitMQ and the API to the loopback.
Before stage 2 can point `general.public_url` at the https name, three
things had to stop depending on it.

**Internal URL.**  The backend services called the legacy web app
through `general.public_url` (playout v1 client for the "On Air" light,
DJ login check `check-live-stream-auth`, analyzer import callback
`/rest/media/<id>`, notify).  With a public https name that call would
leave the machine, need hairpin NAT and TLS, and fail when the uplink is
down.  New optional `general.internal_url` in all three schemas (shared
pydantic `GeneralConfig`, legacy Symfony `conf.php` - the `general` node
rejects unknown keys -, `rastatime.conf.example`) and
`GeneralConfig.internal_base_url()`: `RASTATIME_INTERNAL_URL` >
`internal_url` > `http://127.0.0.1` + the path of `public_url`.  The
playout's `_dj_auth_web_url()` follows the same chain (its own YAML read,
no pydantic at that point); `RASTATIME_DJ_AUTH_WEB_URL` still overrides.

**Listener streams.**  `StreamSetting` built `http://host:port/mount`
from the output's Icecast host - `127.0.0.1:8000` for the local one,
useless for any listener.  An output on the local Icecast is now
published as `<public_url>/stream/<mount>`; `infra/apache/
rastatime-stream-proxy.conf` hands `/stream/` to `127.0.0.1:8000` (no
retry blacklisting, 30-s timeout, status/admin/playlists denied), included
by the :80 server and the TLS host (ProxyPass is not inherited).  One
address in the LAN and on the internet, port 8000 never forwarded.
Remote Icecast outputs keep their own URL.

**TLS host as files in the repo.**  `rastatime-https.conf` (443, TLS 1.2/
1.3 with the Mozilla intermediate suite, HTTP/2, HSTS, `X-Forwarded-Proto`,
the API proxies, the stream proxy, http → https redirect only when the
request carries the public host name - the LAN keeps `http://192.168.1.164`)
and `rastatime-acme.conf` (Alias for the Let's Encrypt HTTP-01 challenge
with the front-controller rewrite switched off).  Certificates come from
win-acme's "pemfiles" store into `C:\RASTATIME\certs` (git-ignored).
Apache's `httpd.conf` stays outside the repo; it gains three `Include`
lines (stage 2 for the TLS host).

**Django.**  `ALLOWED_HOSTS` is no longer `*`: public host, internal host,
`localhost`, `127.0.0.1`, `[::1]` and `RASTATIME_API_EXTRA_HOSTS`;
`CSRF_TRUSTED_ORIGINS` from the public origin; `SECURE_PROXY_SSL_HEADER`
and `USE_X_FORWARDED_HOST` so the API behind the proxy knows the real
scheme and host.  Found on the way: the upstream origin slice cut
`http://192.168.1.164` to `http://192.168.1.16` (path `/`), so the CORS origin
never matched; `urlparse` now.  The legacy PHP needs nothing - Apache
terminates TLS natively, `$_SERVER['HTTPS']` is set and
`session.cookie_secure` follows.

**Next.**  Stage 2 (operator): DNS, router 80/443/8001, win-acme, the
three includes, `public_url = https://...`, hairpin NAT or split DNS.
Stage 3: acceptance from outside.

### 23.53 Login Brute-Force Brake (2026-10-06)

**Context.**  With the UI public (go-live 2026-10-06) scanners arrived
within hours.  LibreTime's login counted failures per address
(`cc_login_attempts`) and per user (`cc_subjs.login_attempts`) and never
read either; the per-address INSERT stored the literal `':ip'`.  Windows
has no fail2ban.

**Design.**  Two independent brakes, both without sleeping in the request
(a `sleep()` would pin fcgid workers and be a denial-of-service lever):

- *Per address* (hard): `RASTATIME_LOGIN_IP_LIMIT` = 10 failures inside
  `RASTATIME_LOGIN_IP_WINDOW_MIN` = 15 minutes → `RASTATIME_LOGIN_IP_BLOCK_MIN`
  = 15 minutes.  Fixed window: the counter restarts when the previous
  failure lies outside the window; a block lasts from the last failure.
  `Application_Model_LoginAttempts::blockedSecondsForIp()` and
  `increaseAttempts()` (raw SQL, timestamps compared in the database
  clock via `EXTRACT(EPOCH FROM now() - ts)`).
- *Per user name* (soft): 20 failures inside 60 minutes → 5 minutes
  (`Subjects::increaseLoginAttempts` keeps the window in
  `login_attempt_at`).  Deliberately short so that distributed hammering
  of an administrator's name cannot lock the administrator out.
- `LoginController::indexAction` checks both before any password work on a
  POST and answers **429** with `Retry-After` and a translated message;
  the normal login flow is skipped, the page renders with a fresh CSRF
  hash.  Success clears both counters.  Blocked attempts are logged with
  the address for the planned firewall watcher.
- *DJ harbor*: `dj_auth.RejectThrottle` (limit 5 / window 600 s / block
  900 s, monotonic clock, in-memory per playout process): a blocked
  address is refused before the web application is asked; an accepted
  login clears the address.  A playout restart forgets the state, which a
  brake can afford.

**Schema.**  Legacy migration 0064: `cc_login_attempts.last_attempt`,
`cc_subjs.login_attempt_at` (both TIMESTAMP, nullable); Django models
mirror the columns (`LoginAttempt.last_attempt`, `User.login_attempt_at`),
the API does not use them.  `REMOTE_ADDR` is the real client address:
Apache terminates TLS itself, no proxy in front.

**Addendum (2026-10-06, package c).**  *Reasons:* the legacy check
answers refusals with `X-Rastatime-Auth-Reason` (`no-show`, `not-host`,
`bad-password`); `DjAuthenticator` counts only `bad-password`, so a DJ
dialling in before the show can never be blocked (the header is seen by
the playout only - the client gets accept/deny).  *Visibility:*
`RejectThrottle.snapshot()/unblock()` behind `GET /dj-auth/blocks` and
`POST /dj-auth/unblock` on the loopback listener; the legacy
`Application_Model_BlockedAddresses` merges web (per address / user),
harbor and the watcher's firewall rules for System Status ("Blocked
addresses", unblock per entry, CSRF) and for `rt-blocks.ps1`.  Apache runs
as LocalSystem, so PHP may `Get-/Remove-NetFirewallRule` through
PowerShell (~0.7 s per call; the page refreshes every 30 s).  *Watcher:*
`rt-firewall-watch.ps1` as a 5-minute task (SYSTEM) reads both Apache
access logs and the playout log for the last 10 minutes and creates
`RASTATIME-Block <ip>` rules (24 h, description `until=…; reason=…`),
expiring them itself; private addresses are never blocked.  Still open:
2FA / allow-lists for administrator accounts.

**Addendum (2026-10-08, allow list).**  Operator request after a false
positive locked their home address out: `Application_Model_AllowedAddresses`
(cc_pref `allowed_addresses`, JSON; address or CIDR, IPv4/IPv6 matched by
prefix) is honoured by all three layers - `LoginAttempts` neither counts
nor brakes an allowed address, the playout's `dj_auth.AllowList` (reads the
mirror `config/allowlist.txt` on every mtime change) skips the throttle,
and `rt-firewall-watch.ps1` skips candidates on the list (`skipped … allowed
address`).  System Status: **Allow** on a blocked row (unblock everywhere +
add) and the table *Allowed addresses* (add by hand, Remove); `rt-blocks.ps1`
prints the list.  LAN addresses stay exempt by the watcher's private-address
rule regardless.

### 23.54 Remaining Time: Laid-Out `time_filled` and the Smart-Block Budget in the Show Builder (2026-10-06)

**Context.**  The operator filled a show with a "time remaining" smart
block (three music tracks) and saw −6 s free; a 6-s jingle in the middle
made it +3 s over, at the end 0 s.  The footer was right: rows overlap by
their crossfade (pair rule of 2026-09-29), and the jingle (crossfade 0)
breaks one 3-s overlap.  Wrong was the starting point:
`cc_show_instances.time_filled` was `SUM(clip_length)`, so
`getSecondsRemaining()` - and with it the budget of a "time remaining"
block in the show builder (`Scheduler::retrieveMediaFiles`), the
calendar's fill bar, `getIsFull()` and the Auto DJ threshold - ignored
the overlaps: a sum-exact fill ends (music pairs × 3 s) early.  The
operator's standard hour (3 × 12-minute block, StationID between, "time
remaining" last) rehearsed at 27 s free with `time_filled` = 3600 s
("full").

**Decision.**  (1) `time_filled` is the laid-out length: `MAX(ends) −
starts` of the instance (`CcShowInstances::computeDbTimeFilled`;
`ShowShiftService` writes the same expression), computed after
`calculateCrossfades()` has laid the rows out, so the footer, the fill
bar, "is full" and `getSecondsRemaining()` agree.  (2) The show builder
picks a "time remaining" block the way the autoloading build does:
`Scheduler::pickRemainingBlock()` (moved out of
`AutoPlaylistManager::expandPlaylist`, now shared) raises the budget by
the overlap of the previous pick, up to 8 rounds, and keeps the laid-out
closest fit ≤ budget (the least overbook when nothing fits - the caller
checks the real end).  `laidOutLength()` lays a candidate list out between
the real neighbours of the insertion point (`neighboursOfInsertionPoint`,
the cursor row handed down from `insertAfter`), and the tally over a
playlist's items uses it instead of the clip sum.  Blocks limited by
*Duration in time* keep the sum semantics (an operator's "12 minutes" is
the sum of the tracks); the last block absorbs the difference.

**Rehearsal.**  `remaining_probe.php` (C:\Temp\optd; temporary blocks and
a temporary playlist on a temporary instance of show 534): before, 3600 s
sum / 3573 s laid out / "full"; after, a 12-minute playlist and a bare
"time remaining" block end 0.02 s before the show's end with
`time_filled` 1799.98 s; the autoloading fill is unchanged (3.0 s free on
a 10-minute slot).

**Addendum (2026-10-06, evening).**  *"Duration in time" is on-air
time.*  With the end of the show exact, the operator's station IDs still
drifted 9/18/27 s early in the hour because a 12-minute block counted the
sum of its tracks (three 3-s overlaps lost).  Operator decision: "12
minutes" means 12 minutes on air.  `pickDynamicBlock()` now hands a
"minutes"/"hours" block to `pickRemainingBlock()` with its own duration as
the budget (`$asDuration`), and `Block::getListOfFilesUnderLimit($show,
$timeOverride)` / `getListofFilesMeetCriteria(…, $timeOverride)` let the
raised budget replace the stored duration limit; "number of tracks" blocks
are untouched.  Rehearsal of the standard hour: station IDs at 12:00.0,
24:06.9 and 36:18.8 (each block 720.0 s laid out), 0.02 s free at the
end.  A block's length shown in a playlist (`getDynamicBlockLength`,
the limit itself) now equals what it airs.

### 23.55 Playout History Survives Deleted Tracks (2026-10-08)

**Context.**  The operator noticed in LibreTime that deleting a track from
the library removes its rows from the playout history, and ruled that
deleting a track, a webstream or a line-in must never touch the history.
RASTATIME inherited the cause: `cc_playout_history.file_id` was declared
`ON DELETE CASCADE`, and a file row carried nothing but the show name -
title, creator, length, composer and copyright were read live from
`cc_files` by the report.  Webstream and line-in rows were already safe:
no foreign key, name and label copied into the metadata when they air.

**Decision.**  Two parts in one legacy migration (0065, schema 65): the
foreign key becomes `ON DELETE SET NULL`, and the five file fields the two
default templates show (Log Sheet: title, creator; File Summary: title,
creator, played, length, composer, copyright) are copied into
`cc_playout_history_metadata` for every existing file row that lacks
them.  `HistoryService::insertPlayedItem` writes the same five keys for
every new file row.  A deleted track's row thus falls into the report's
"null file" branch and renders from the metadata, exactly like a webstream
row; the *File Summary* keeps grouping by `file_id`, so it counts tracks
that still exist.  The Django model keeps `on_delete=DO_NOTHING` (the
database rule decides, as before); no Propel regeneration.  The library's
*Play Count* column counts rows with a file reference, unchanged.

**Operation.**  The migration runs on the operator's go, after a fresh
backup and outside a show boundary (`manage.py migrate`, then API
restart); the writer change is live immediately and harmless before the
migration (extra metadata keys).

### 23.56 Settings → Import/Export (2026-10-13)

**Decision (operator 2026-10-11/13).**  Building the calendar through the
New-Show dialog does not scale; the operator asked for a CSV import of
shows with every dialog field, an export of equal rank, logos in a ZIP
(variant a), a `content` column (stage 1: the autoloading playlist), the
custom live password never in the file, and the same for playlists, smart
blocks, webstreams and podcast subscriptions - importable together or one
type at a time.  Menu: Settings → Import/Export (admin resource
`importexport`).

**Shape.**  `ImportexportController` (index, preview, import, export,
template) → `Application_Service_ImportExportService` (bundle parsing,
CSV with delimiter detection and BOM, token staging under the system temp
folder, preview, import, export, template, README) → one
`Application_Service_ImportExportType` per object type: `Webstreams`
(`Webstream::analyzeFormData/save`), `Blocks` (JSON; criteria rebuilt as
the editor's name/value list for `Block::saveSmartBlockCriteria`, read
back via `getCriteria`), `Playlists` (`items` as `kind:ref` list,
`Playlist::addAudioClips`), `Podcasts` (`PodcastService::createFromFeedUrl`
+ imported_podcast options), `Shows` (the dialog's field array →
`ShowFormService::validateShowForms` incl. `checkOverlappingShows` →
`ShowService::addUpdateShow`; logo copied like `Rest_ShowImageController`).
Import order = dependency order webstreams → blocks → playlists →
podcasts → shows; objects created earlier in the same run are resolvable
by later rows ('pending' names in the preview, 'created' ids on import).
Names are the keys; conflict mode skip|replace (never for shows).  Every
row is validated twice: for the preview and right before it is written.

**Why an own ZIP class.**  The station's PHP has no ext-zip and the
feature must run on a plain install: `Application_Common_Zip` writes
deflated entries and reads stored/deflated ones (no ZIP64, no
encryption).  New classes under `application/common/` need `composer
dump-autoload` (Composer classmap), unlike services/controllers/forms,
which the Zend resource autoloader finds - noted in UPGRADE.md.

**Export semantics.**  Shows with an upcoming instance, each row starting
at its next instance (so an export is importable without touching the
past); `repeat_end_date` is inclusive (cc_show_days.last_show is
exclusive); the custom password is omitted.  Podcast episodes are not
exported (the feed delivers them).  Static block contents are not
exported, only their criteria.

**Verified 2026-10-13.**  CLI probe (`C:/Temp/optd/importexport_test.php`,
non-persistent auth + unit-test session): template (7 entries), full
export (5/32/24/4/25 rows), round-trip preview (every existing name
skipped, every existing show refused with the dialog's overlap message),
synthetic bundle imported (webstream with gain, block with two OR groups,
playlist file+stream+block+line-in, 2027 show with Mon/Wed days, 10
instances, DJ, logo, autoloading playlist, random custom password) and the
overlapping second row refused at import time; cleanup left nothing.
Open: content stage 2 (explicit item list per instance), replace for
shows, podcast episodes.

**Addendum 2026-10-14 - smart block rules (operator Go 2026-10-14).**
Two findings in `blocks.json`, both reproduced with throwaway blocks.
(1) The README and the manual said "same group AND, groups OR".
`Block::getListofFilesMeetCriteria` keys the rules by field
(`getCriteria`; the field+group key of `getCriteriaGrouped` only feeds
the editor), sorts each field's rules by group and calls `addOr` while
the group repeats, else `addAnd`: rules of the same field in one group
are alternatives (the editor's "+" rows, which keep the row's field),
everything else is ANDed.  Measured on editor-made blocks: Rock + Indie
in one row 10,312 = 5,210 + 5,102, as two rows 0.  Propel attaches
`addAnd`/`addOr` to the existing criterion of the same column, so a field
in two groups that both carry alternatives nests to the left:
(Rock + Indie) / (Electronic + World) gave 2,923 = World alone, i.e.
((A or B) and C) or D.  That is an editor-level limitation; it is
documented and the query fix deferred (BACKLOG, no live block has the
pattern).  The template example (Pop and BPM in group 0, Electronic in
group 1) selected nothing; it now reads (Pop or Electronic) and BPM > 110
and uploaded in the last 90 days.
(2) `storeCriteriaIntoDb` appends `' ' . $datetimeunit . ' ago'` for
before/after/between, the unit coming from `sp_criteria_datetime_select`,
which the import never posted.  The undefined variable became an
ErrorException (global handler), and because the method deletes the old
rules first and a new block row exists before its rules, the failed row
left a block without rules (= the whole library, 21,651 files); with
*replace* the existing block's rules were gone.  The export wrote the
stored "7 day ago" (which would have stored "7 day ago  ago" = seven days
in the future) and absolute dates in UTC, which the import read as user
time (a round trip moved them by the UTC offset).
Fix, all in `ImportExportBlocks`, `Block.php` untouched: relative dates
travel as `value` + `unit` (+ `extra_unit` for between), the stored and
earlier exported "<n> <unit> ago" is still read; absolute dates are
exported in the user timezone, as the editor shows them; `parse()` runs
the editor's rule checks (modifier fits the criterion's type, empty
value, second value for between / is in the range, relative number +
unit, dates, `HH:MM:SS` durations, numbers, length against the column)
so the preview names them; `create()` runs in one Propel transaction.
Verified with the CLI probe loading the worktree class: all 32 live
blocks pass the checks (replace preview); a round trip of an editor-made
block (after 7 days, between 30 and 7 days, mtime > 2026-01-01) stores
exactly the original rows; the legacy forms ("7 day ago", "30 Days",
"Before"/"Hours") normalise; 13 malformed rules are each named in the
preview; a rule that fails at the INSERT (600 characters) rolls back -
the replaced block keeps its 14 rows, a new block leaves nothing; one
"uploaded in the last 7 days" rule selects 21,330 files, as SQL does.

**Addendum 2026-10-25 - users.csv.**  `Application_Service_ImportExportUsers`
(columns `login, type, first_name, last_name, email, cell_phone, skype,
jabber, password`; the login is the key) is the first type in `ORDER`,
because `shows.csv` names its DJs by login; a show row whose DJ the same
bundle creates gets a note in the preview instead of "DJ not found".  The
export never contains passwords (the column stays empty; the stored values
are unsalted MD5, see BACKLOG).  On import the column sets the password of
new users only, hashed through `Application_Model_User::setPassword`;
without it the account gets a random one.  *replace* updates names,
e-mail, phone, Skype, Jabber and type of an existing login, never its
password; it refuses the super admin, a type change of the importing
admin's own account and taking the admin type from the last admin (checked
again right before each write, so a bundle that demotes both admins stops
at the second).  Type values `admin`, `program_manager`, `dj`, `guest`
(empty = guest); `superadmin` is unknown.  The page stays admin-only (ACL
`importexport`).  Verified with the service in one rolled-back
transaction: export without passwords, create with and without password,
duplicate login, bad e-mail, super admin, skip vs. replace (password hash
unchanged), own account, last admin.  Same day: logos `.webp` are staged
from a bundle and accepted by the show import (WebP logos, 2026-10-25).

### 23.57 Import Format Normalization (2026-10-14)

**Context.**  Operator question 2026-10-14: which files in the library are
FLAC or WAV, and should they be converted and imported again?  A
read-only probe by codec (ffprobe, not the mime column) found two: id 603
(FLAC) and id 604 (WAV).  The import path showed three further gaps.
(1) A raw ADTS `.aac` was filed as it came: ADTS has no index, so its
length is estimated from the bitrate (about 1.9 s too long on the files
that showed it - the row is laid out with the wrong length), it cannot
carry tags, and one with an ID3v2 header failed the import outright
(mutagen `HeaderNotFoundError`).  (2) mutagen's easy mode reads no tags
from a WAV file (it returns raw ID3 frame keys there), no RIFF INFO, no
Vorbis DESCRIPTION and no MP4 freeform atoms; the Expiry reader (§23.11)
only knew the ID3 TXXX frame.  (3) The import-folder scan accepted
`.oga`, `CcFiles::createAndImport` refused it, and the scan then deleted
the refused source (§23.12).

**Decisions (operator 2026-10-14).**

* **Lossless audio is converted on import, to MP3 320 kbps CBR with
  ID3v2.3 tags.**  AAC in M4A was the other candidate (smaller for the
  same quality), but the Expiry tag (§23.11) has no standard home in MP4:
  a `com.apple.iTunes` freeform atom is a best effort that other tools
  drop.  MP3 keeps Expiry as the TXXX frame the reader has always used,
  and almost the whole library is MP3 already.
* **The lossless original is not kept.**  It is deleted once the verified
  conversion is filed in the library; no archive folder.
* **Default on.**  cc_pref `convert_lossless_to_mp3`; while the key is
  absent the setting reads as on.
* **Lossy audio (MP3, AAC, Ogg Vorbis, Opus) is never re-encoded** - lossy
  to lossy only costs quality.
* **Decided by codec, not by extension.**  The codec of the first audio
  stream as ffprobe reports it: PCM (`pcm_*`), FLAC, ALAC, WavPack, APE
  and TTA count as lossless, so an `.m4a` holding ALAC is converted and a
  `.wav` holding MP3 data is not.  Raw ADTS is recognised by the ffprobe
  format name `aac`, whatever the extension.
* **Raw ADTS is always repacked into `.m4a`**, whether the setting is on
  or off: a stream copy, no quality cost, a real index and tags.
* **BELOW_NORMAL priority** for the step's ffmpeg and ffprobe processes:
  a batch import must not take CPU from Liquidsoap and Stereo Tool on the
  on-air machine.  Timeout max(120 s, 1.5 x length); when the length is
  unknown it is estimated from the file size at 100 kB/s.
* **Fallback: import the original unchanged.**  The conversion must never
  cost an import; any error (probe, ffmpeg, output check, tag write) is
  logged as a warning, a partial output is removed, the pipeline goes on
  with the original.
* **Podcasts are out of scope.**  Episodes are downloaded by the API and
  written straight into the library (no analyzer run), and feeds deliver
  MP3 or M4A in practice (BACKLOG).

**Pipeline.**  One new step, `convert_format`
(`rastatime_analyzer/pipeline/convert_format.py`), between
`analyze_metadata` and `analyze_duration`:

```
analyze_metadata -> convert_format -> analyze_duration -> [analyze_cuepoint]
  -> analyze_replaygain -> analyze_loudness -> analyze_playability -> organise_file
```

Every later step measures the file that ends up in the library.  The step
may hand back a new path and file name (`Song.flac` -> `Song.mp3`;
`organise_file` keeps the stem and takes the new suffix).  It writes to a
temporary `<stem>.part-xxxxxxxx<suffix>` next to the target, checks the
result (codec; for MP3 the length within max(1 s, 1 %) of the source - not
for ADTS, whose source length is the estimate being corrected), writes the
tags into the temporary file and renames it with `os.replace` (three
tries 0.5 s apart, a virus scanner may hold a fresh file).  The step
itself never deletes the original: `run_analysis` deletes it
(`remove_original`, same retries) only after `organise_file` has filed the
converted file, and when any later step fails - or the analyzer is
stopping - it removes the converted file (`discard_converted`) and leaves
the original in `organize/` exactly as without the conversion.  So a
failed import keeps the original, and a message RabbitMQ redelivers after
an analyzer restart still finds it (review finding 2026-10-14: the first
version deleted it right after the conversion).  The result carries
`source_md5` (the md5 of the original) and the re-read properties of the
new file (mime, filesize, md5, bit_rate, sample_rate, channels, length,
encoder); a property of the original never survives.  A file without a
title tag gets the name it is filed under as `track_title`
(`Interview.mp3`) - the legacy app titled the row with the hand-over name
(`Interview.wav`), which no longer fits.  MP3 details: `libmp3lame -b:a 320k`, `-map_metadata -1`
plus explicit tags from the metadata dict (title, artist, album, genre,
year, track, composer, copyright, label, ISRC, BPM, language, comment,
Expiry as TXXX), a JPEG / PNG cover copied as APIC "Cover (front)",
32 / 44.1 / 48 kHz kept, other rates resampled to 44.1 kHz, more than two
channels mixed down to stereo.  M4A details: `-c:a copy -movflags
+faststart`, tags via EasyMP4, Expiry, ISRC, LABEL and LANGUAGE as
freeform atoms.

**Tags from every format.**  `analyze_metadata` keeps the mutagen pass
but no longer lets a mutagen exception abort the import; afterwards
ffprobe (format tags merged with the first audio stream's tags, keys
lower-cased) fills every field that is still empty - title, artist,
album, genre, comment / description, year, composer, copyright, label,
ISRC, BPM, language, mood, website, encoder, track number / total - plus
sample rate, bitrate, channels, length and mime when mutagen gave none
(Opus, a raw ADTS file with an ID3v2 header).  Expiry falls back to an
`expiry` tag in any format, validated like the ID3 path.  The MP4 / MKV
stream language `und` is ignored.  Side effect: `encoder` is now filled
for almost every file ("Lavf...", "LAME...").  It prefers TSSE / Vorbis
ENCODER (the software) over TENC ("encoded by", a person) and is cut to
64 characters: `cc_files.encoder` is VARCHAR(64), and the legacy app cuts
only the track editor's fields - a longer TSSE ("Audiograbber 1.83.01,
LAME dll 3.92, 320 Kbit/s, ...") made PostgreSQL reject the import
callback (400, no retry, the row ended as a failed import).
`CcFiles::validateFileArray` cuts `encoder` (64) and `encoded_by` (255)
as well, so the legacy app is safe whatever an analyzer sends.

**Setting and message.**  Settings -> Local Machine -> **Import Format**
(a section above Import Folder): one checkbox, saved through
`POST /preference/import-format-save` (CSRF-checked, returns
`{ok, convert_lossless}`).  `RabbitMq::SendMessageToAnalyzer` puts
`options.convert_lossless` into every import message, so the setting
applies to every import path - upload, import folder, FTP fetch and the
`bulk_import` command all end there - with the next message and without a
restart.  `PipelineOptions.convert_lossless` defaults to `False`: a
message without the option behaves as before.  The loudness-only message
(`run_loudness`, §23.41) never converts.

**Duplicate check: `cc_files.source_md5`.**  After a conversion
`cc_files.md5` is the md5 of the MP3, so a second import of the same WAV
or FLAC would no longer be recognised.  Legacy migration 0066 (schema
66) adds `source_md5 VARCHAR(32)` with the index
`cc_files_source_md5_idx`; NULL means the stored file is the original.
The legacy app stores the analyzer's value in `CcFiles::updateFromArray`
via raw SQL (Propel is not regenerated, precedent 0061), only a
well-formed 32-hex value, and - unlike the loudness precedent - inside a
try/catch: a missing column costs this value, never the import.  The
Django `File` model (unmanaged) gets the field; `bulk_import` counts a
file as imported when its md5 matches `md5` OR `source_md5`.  Because the
file serializer uses `fields="__all__"`, the API selects the column as
soon as it restarts: the migration must run before the API restart.

**Files already in the library: `convert_lossless`.**  A management
command (API package) reusing `probe_audio`, `is_lossless` and
`transcode_to_mp3` of the analyzer module.  Dry run by default; `--yes`
converts, `--ids` restricts, `--root` overrides the library root (default:
`get_storage_root(refresh=True)`, as `storage_flatten`), `--ffmpeg-dir`
because ffmpeg is not on the PATH of an ordinary shell on the station.
Candidates are rows with `file_exists` and `import_status` 0 (pending
rows belong to the analyzer) whose file probes as lossless - the mime
column is ignored; a file that starts with an MPEG audio frame (after an
optional ID3v2 tag) is skipped without a probe, which keeps a dry run over
the whole library at seconds.  Per file: skipped while it is in
`cc_schedule` now or within the next 6 hours (checked before the
conversion and again inside the transaction); transcoded next to the
original as `<stem>.mp3` (`<stem> (2).mp3` when taken) with the tags of
the **database row** (the UI edits only the database, so the row is the
truth) and the cover of the source; one transaction updates filepath,
mime `audio/mp3`, md5, source_md5 (the old md5), filesize, bit_rate,
sample_rate and channels (`-ac 2` can mix down) plus the EBU R128 values
measured on the MP3 with the analyzer's own step (the integrated loudness
barely moves, but the MP3's true peak can sit a few tenths of a dB higher
and the playout caps a positive gain by it).  The id and cue-in stay; the
length changes only when it differs by more than
0.1 s, and a cue-out beyond the new length is pulled back.  In place
rather than delete + re-import because the id carries playlists, smart
block contents, schedule rows and the play history.  The original is
deleted after the commit; a failed database update deletes the MP3 and
keeps the original; a locked original is reported.  Exit code 1 when any
file failed.  Like the analyzer's import callback the update also sets
`name` (the new basename) and `mtime`; a `track_title` that is just the
old file name ("Interview.wav", what an untagged upload gets) becomes the
new one and is not written as TIT2.  `--yes` refuses while the media
library is being moved (`storage.move.JOB.is_locked()`, the guard the
podcast download uses), and a move that starts during the run skips the
remaining files.  The legacy `disk_usage` preference is not adjusted:
nothing reads it (the UI shows the real disk usage).

**Import folder: one extension list, `_failed` instead of delete.**
`FileDataHelper::getUploadAudioExtensions()` is the one list of importable
extensions (`ogg, mp3, aac, m4a, mp4, flac, wav, mp2, mp1, au, opus,
oga`): the upload dialog (`PageLayoutInitPlugin`), `createAndImport`, the
import-folder scan and the FTP fetch use it, so a file a scan picks up can
no longer be refused for its extension.  The scans therefore also take
`.mp4`, `.mp2`, `.mp1` and `.au`, which uploads always accepted (the
alternative, restricting uploads to the old scan list, would have dropped
formats from the upload).  Check the live import folder for such files
before the deploy - a video `.mp4` lying there would be imported as
audio.  A file whose hand-over fails is moved to
`<folder>/_failed/<same relative path>` (" (2)", " (3)" ... on a name
clash, `..` segments dropped); when even that move fails it stays in place
and is tried again by the next scan - nothing is deleted any more.  That
includes the hand-over itself: `StoredFile::moveFileToStor` deleted the
source when its rename into `organize/` failed (meant for an upload's
temporary copy); `createAndImport` passes `$fromImportFolder` through
`MediaService::importFileToLibrary`, so an import-folder file stays and
is quarantined.  The
directory walk (`RecursiveCallbackFilterIterator`) never enters the
top-level `_failed` (any letter case), so its files are never re-tried
and the empty-subfolder clean-up never removes its folders.  The status
line and the Scan Now result report `N failed (moved to _failed)`.  The
FTP fetch only ever deletes its own `.ftp-*.part` temporary files (the
remote original stays for the next cycle) and skips a remote `_failed`
entry.

**Rejected alternatives.**  Keeping the originals in an archive folder
(operator: not wanted; two truths, double space).  Keeping lossless in
the library (the streams are lossy anyway; FLAC or WAV takes about three
to four and a half times the space of a 320 kbps MP3).
AAC / M4A as the target (Expiry, above).  Normalising every file to one
format (lossy to lossy).  Converting in the legacy PHP before the
hand-over (it would hold the upload request and eat the scan's
20-second budget; the analyzer is the one place every import passes).

**Analyzer connection.**  The pipeline runs inside the pika callback of a
`BlockingConnection`, which neither sends nor checks heartbeats while the
callback runs; with the broker's default of 60 s an import that took
longer (an hour-long WAV converted and measured) lost the connection, the
ack failed and RabbitMQ delivered the message again - and the second run,
finding the file gone, reported a failure over the first run's success.
`message_listener` now asks for a heartbeat of 1800 s (RabbitMQ's default
`consumer_timeout`, the limit for an unacknowledged delivery anyway; the
broker runs on the same machine), and a redelivered import (not a
loudness-only message) whose file is no longer in `organize/` is
acknowledged without a report.

**Operation.**  Deploy order: tag `live-YYYY-MM-DD` and a fresh backup.
Run migration 0066 FIRST - from the branch (`PYTHONPATH` on the worktree's
`backend\api`, the API service environment), outside the 03:30 backup;
the running code never reads the new column, so this is invisible, and
the migration sets `lock_timeout` 5 s so it gives up (run it again)
instead of queueing every `cc_files` read behind a long transaction.
Check `schema_version` 66 and the column.  Then merge (legacy PHP is live
at once), restart RASTATIME-API (the file serializer selects
`source_md5` from the restart on; RASTATIME-WORKER also runs Django on
the File model - harmless once 0066 exists), restart RASTATIME-ANALYZER
when the `airtime-uploads` queue is empty and no import is pending, and
restart Apache for the three new strings (.mo).  Merging first and
migrating right after also works; the risk is only an API or worker
restart (or a reboot) inside that window.  The window between the merge
and the analyzer restart is harmless: an analyzer without this change
builds `PipelineOptions(**options)`, and pydantic's default (`extra`
ignored) drops `convert_lossless` - checked against the live package - so
an import in between is filed unconverted, not failed; stopping the
analyzer first (messages wait in RabbitMQ) avoids even that.  Existing files:
`python -m rastatime_api.manage convert_lossless --ffmpeg-dir C:\ffmpeg\bin`
from `backend\api` with the API service environment (dry run), then the
same with `--ids 603 604 --yes`.  The `_failed` folder appears in the
live import folder on the first failed hand-over.

**Verified 2026-10-14 (worktree and scratch only).**  Analyzer: 53 new
tests (`convert_format_test` 42, `analyze_metadata_formats_test` 8,
pipeline 3) on synthetic ffmpeg files, also without `PYTHONUTF8` and with
non-ASCII names; on a copy with regenerated fixtures 271 passed, the 45
failures that existed before unchanged (silence threshold 0.3 s, mono
M4A fixture, a POSIX-only permission test).  API: 21 new tests
(`test_convert_lossless` 18 with a fake converter, `test_bulk_import` 3)
in an SQLite harness, 134 passed, the 6 earlier preference failures
unchanged; one end-to-end run of the command with the real analyzer
module and `C:\ffmpeg\bin` on a temporary root: a FLAC with PNG cover
became a 320 kbps MP3 with cover, title, artist, publisher, track and
Expiry, a 96 kHz / 24-bit / 6-channel WAV a 44.1 kHz stereo MP3, an MP3
stayed untouched.  Legacy: `php -l` on the 8 changed files, helper check
69/69 (extension list, relative paths, `_failed` detection, target names,
real moves, filtered walk), the new section measured in EN/DE/FR/ES at
700/900/1200 px.  Not yet verified: the migration, the live acceptance
(upload of a FLAC, a WAV and a raw AAC; ids 603 / 604), the real "ADTS
1.9 s too long" case (the synthetic files estimate close to the truth).
Review fixes (same day, two independent reviews): analyzer 65 new tests
in all (283 passed on the regenerated-fixture copy, the same 45 earlier
failures), API 26 new tests (139 passed, the same 6 earlier failures),
`test_migration_baseline` 12/12 at legacy 0066, a PHP stub check 10/10
(`moveFileToStor` keeps an import-folder file, `encoder` cut on a
character boundary), the reviewers' end-to-end script unchanged apart
from the refreshed `encoder` of a repacked ADTS file, and their
"fail after the conversion" probe now leaves only the original FLAC in
`organize/`.

**Open.**  Podcast downloads bypass the analyzer (no conversion, no tag
fill).  Expiry in an M4A is a best effort (freeform atom).
`bulk_import --allowed-extensions` appends to the default list, so the
list can only be extended.  Only the new subprocesses run at
BELOW_NORMAL; ReplayGain, EBU R128, silence detection, playability and
the duration probe still run at normal priority.  A `.au` file imported with the setting off gets no mime
type (pre-existing for uploads).  Noticed on the way: the MP3 stream output runs at
48 kHz while the mix is 44.1 kHz; the nightly media mirror lives on D:
like the library, so with no originals kept it does not protect against
a disk failure (both BACKLOG).

**WMA (2026-10-21, operator go).**  Windows Media Audio (`wmav1`,
`wmav2`, `wmapro`, `wmalossless`, `wmavoice`) is transcoded to MP3 320
unconditionally (`is_wma`, before the lossless branch), like raw ADTS is
repacked unconditionally: browsers cannot preview WMA and it would be
the one unnormalised format.  `.wma` is back in the legacy extension
list (the upstream `unset` is gone) and in the bulk importer's default
list.  Trigger: 36 WMA files in the import folder (20 lossless at
1152 kbit/s, 16 v2 at 128 kbit/s) the scanner skipped.

### 23.58 Smart Block Query: One Bracketed Chain per Field; Atomic Import Rows (2026-10-14)

**Decision (operator Go 2026-10-14, from the BACKLOG defer of the same
day).**  Fix the nesting of the smart block query in the core and make
Import/Export *replace* of playlists all or nothing, as for smart blocks
(§23.56 addendum).

**Query.**  `Block::getListofFilesMeetCriteria` keys the rules by field
and sorts them by group.  It used to hand each rule to
`$qry->addAnd()` (new group) or `$qry->addOr()` (same group).  Propel's
`addAnd/addOr` with `preferColumnCondition` attach to the criterion that
already exists for the column, so all rules of a field formed one
left-nested chain: (A or B) and C or D = ((A or B) and C) or D whenever a
later group had alternatives.  Now the loop builds the chain itself with
`getNewCriterion`: the first rule of a group starts a criterion that is
ANDed to the field's chain, its "+" rules are ORed onto that group
criterion, and the finished field criterion goes into the query once
(`addAnd`, so fields stay ANDed).  Propel brackets every criterion that
has clauses, giving ((A or B) and (C or D)).  The rest is unchanged:
value conversion, the "or IS NULL" companion of the first NOT rule of a
field, custom SQL for ranges and relative dates.  A field without that
pattern produces the same SQL string as before, and the measurement
showed it: all 32 blocks on the station return the same tracks (count +
SHA-1 over the sorted file ids, old and new code in two runs); the seven
pattern blocks match their expected SQL counts with the new code, four
of them were wrong before (e.g. two genre rows with alternatives 2,923
instead of 0, a BPM range row with alternatives 180 instead of 3).  The
vendored Propel's debug mode (`useDebug`) fails on PHP 8
(`incrementQueryCount()` returns nothing), hence the result comparison
instead of an SQL diff.

**Atomic import rows.**  `Playlist::deleteAllFilesFromPlaylist` ended with
a bare `$this->con->commit()` and no `beginTransaction()`: harmless alone
(PropelPDO ignores a commit at depth 0), but inside a caller's
transaction it committed that transaction early, so wrapping the
Import/Export replace (delete, then `addAudioClips`) did not protect
anything - measured: a failure after the delete left the playlist empty
with the old model.  The method now has its own balanced transaction
(unchanged behaviour in the editor).  `ImportExportType::atomically($fn,
$peers)` runs a playlist or smart block row in one transaction, rolls
back to the depth it started at - also when a PHP Error (not an
Exception) skipped a nested model method's own rollback - and clears the
instance pools of the given peers, because Propel keeps the objects of
the rolled-back row with the values that failed (a stale `CcPlaylist`
looped `save()` until the memory limit in the probe).
`Block::deleteAllFilesFromBlock` had the same bare commit; it only runs in
the editor ("Empty" and "Generate" of static blocks, outside any
transaction) and was first left as is - balanced as well on the same day
(0.71.1, operator 2026-10-14): measured with a static block inside a
caller's transaction, the old method left depth 0 and the caller's
rollback found 0 of 5 items, the new one keeps depth 1 and the rollback
restores all 5; "Empty" and "Generate" behave as before.  Every method of
`Block.php` and `Playlist.php` now pairs `beginTransaction()` with
`commit()`.

**Verified 2026-10-14** with probes loading the worktree classes:
playlist new / replace / failure after the delete / Exception inside
`addAudioClips` / PHP Error with an open nested transaction / failing new
playlist / editor delete outside a transaction - contents and
description intact after every failure, connection back at depth 0, no
row left by a failed new playlist; the full service path (upload,
preview, import, replace) for a playlist and the smart block round trip
and rollback of §23.56 unchanged; cleanup left nothing.

### 23.59 Month Selection for Monthly Repeats (2026-10-14)

**Decision (operator Go 2026-10-14, chosen over "every 2 / 3 months").**
A monthly repeat (repeat types 2 and 3) gets twelve month boxes next
to *Repeat By*, all ticked by default.  The mask covers the 2- and
3-monthly rhythms and also summer breaks or "January to June".

**Storage.** `cc_show_days.month_mask INTEGER NOT NULL DEFAULT 4095`
(bit m−1 = month m; 4095 = every month = the old behaviour).  Migration
0067 (`legacy`), raw SQL; the Propel class is not regenerated.  Reads and
writes live in `Application_Service_ShowService` (`getMonthMask`,
`setMonthMask`, `monthMaskFromForm`, `monthsFromMask`, `monthSelected`);
the Django `ShowDays` model carries the matching field.  Both helpers
survive a database without the column (every month, a warning on write),
so the live code was safe before the migration ran.

**Generator.** `createMonthlyRepeatInstances` reads the mask once per
rule and adds `monthSelected($mask, $start)` (local time of the show) to
the condition that creates an instance; the loop still advances month by
month, so a skipped month costs nothing.  **Edit.** `setCcShowDays`
writes the mask after the rule's save and, on an update with a mask
below 4095, deletes the future, untouched instances of the deselected
months (`EXTRACT(MONTH FROM (starts AT TIME ZONE 'UTC') AT TIME ZONE
tz)`), the way a removed weekday drops its instances.  **Form.**
`Application_Form_AddShowRepeats` (`add_show_month_check`), shown with
the monthly radio by `add-show.js`; `ShowFormService` pre-fills it from
the mask when editing.  Nothing ticked means every month.

### 23.60 Dangerous Options → Clear Calendar (2026-10-14)

**Decision (operator: variant A).**  "Clear Calendar" empties the
calendar *from now on*: for every show the earliest instance that has
not started yet goes through `deleteShow(instance, false)` - the "this
and all following" path, which marks the instances removed, deletes
their schedule rows, sets `last_show` of the repeat rule and deletes the
show when no instance is left - and a show without any instance left is
deleted.  The instance on air and the past stay, so the Playout History
(instance_id, SET NULL since 0065) keeps its show names.  Variant B
(everything, including the past) was declined because the history
would lose the show names.  `ShowService::clearCalendarFromNow($onlyShowIds
= null)`; the optional restriction serves rehearsals on the test show
(534: temporary future instance removed, the past one and the show
stayed).  Endpoint `preference/clear-calendar` (POST, CSRF, admin), a
confirm dialog and the result in the four languages.

### 23.61 Stream Metadata per File and Track Type (2026-10-14)

**Decision (operator Go 2026-10-14).**  Whether a track's artist and
title reach the listeners' players (ICY) and the Live Text is a choice
per track type (preset) and per file (override), the way the crossover
mode is: the type carries a boolean "Forward Metadata to the Stream"
(`cc_track_types.icy_forward`, default true), the file a three-way
"Stream Metadata" (`cc_files.icy_forward`: NULL = as the track type,
1 = forward, 0 = do not forward).  Two values per file, as first
sketched, would have made the type preset meaningless.  Migration 0068,
raw SQL in `Application_Model_StoredFile` (`icy_mode`, `icyModeOf`) and
`Application_Model_Tracktype` (`setIcyForward` / `getIcyForward`, part
of `save()`'s change report); both tolerate a database without the
columns.  The Django models carry the fields and the file serializer
adds `track_type_icy_forward` next to `track_type_no_fade`, so the
playout gets the preset with the file.

**Playout.**  `_effective_icy_hidden(file)` (schedule.py) resolves the
flag - the file's own value wins, else the type's preset, a feed
without the fields forwards - into `FileEvent.icy_hidden`.
`_track_metadata` then sends the packet without `title` / `artist` but
with `icy_hide=true` and the `show_name`.  **Liquidsoap.**  `label_for`
treats `icy_hide` like a live source without metadata: "Station name -
Show name" (or the station name alone) in every Stream Label format,
before the format branches; `known` includes the flag so the packet is
never ignored.  The Live Text line uses the same label; the Playout
History is written from the schedule and does not change.  Effective
after migration 0068 and a PLAYOUT + LIQUIDSOAP restart (the script is
rendered at PLAYOUT start).

### 23.62 Wall-Clock Show Ends Across DST (2026-10-16)

**Problem.**  Show instances are stored in UTC and generated from a local
definition (`cc_show_days`: first_show, start_time, duration, timezone).
The start of every instance was already a wall-clock time (`DateTime` in
the show's timezone, advanced by `P7D` etc.), but the end was computed as
`start + DateInterval("PT{h}H{m}M")`, which PHP ≥ 8.1 treats as elapsed
time.  A show "22:00 for 8 h" therefore ended at 05:00 local in the
autumn night (one-hour gap before the 06:00 show, fallback source on air)
and at 07:00 local in the spring night (one-hour overlap with the 06:00
show, two instances active at once).  The New-Show form's overlap check
already worked with wall-clock ends (it converts the form's end time), so
validation and generation disagreed on those two nights.

**Change.**  `Application_Service_ShowService::wallClockEnd(DateTime
$localStart, $duration)` adds the duration on a DST-free clock (the local
wall-clock string re-read as UTC), then re-reads the result in the show's
timezone.  `createUTCStartEndDateTime` uses it for every instance it
creates: weekly/biweekly/monthly repeats, single shows, edited shows and
rebroadcasts.  The playout, the autoloading fill and the crossfade logic
are untouched; they consume `cc_show_instances.starts/ends` in UTC as
before.

**Edge cases of the transition hour** (Europe/Berlin, probed with
`C:/Temp/optd/dst_wallclock_probe.php`):

| Definition | Result |
|---|---|
| 22:00 + 8 h, autumn night | ends 06:00 CET, 9 real hours |
| 22:00 + 8 h, spring night | ends 06:00 CEST, 7 real hours |
| 00:00 + 24 h | ends 00:00 next day, 25 / 23 real hours (no gap, no overlap with the next instance) |
| 01:30 + 1 h, autumn | ends at the *first* 02:30 (CEST), 1 h: an ambiguous wall-clock end takes the first occurrence after the start |
| 01:30 + 1 h, spring | ends 03:30 CEST, 1 h: a non-existent end is moved forward by PHP |
| 02:00 + 1 h, spring | start and end collapse to 03:00 CEST → elapsed duration, 1 h; never a zero-length instance |

**Not changed.**  Existing instances are not rewritten (none crossed a
transition on 2026-10-16); the generator produces the new ends for every
instance it creates or re-saves from now on.  `Application_Model_Show::
updateDurationTime` (SQL `ends = starts + duration`) is dead code and was
left alone.  The duration stored by the form for a show *created* on a
transition day is still the wall-clock difference the form computes.

### 23.63 Teaser Automation Stage 1 (2026-10-16)

**Model.**  A jingle announces one or more shows in one way: the link
table `cc_file_teaser (file_id, show_id)` (both FKs `ON DELETE CASCADE`,
migration 0070 - the operator's acceptance of 0069 asked for several
shows per jingle, the hourly "bbc" slots being separate shows) and
`cc_files.teaser_type` (`show` | `today` | `tomorrow`, migration 0069,
which also adds the index `cc_schedule (file_id, starts)`; its
single-show column was carried into the table and dropped by 0070).
`StoredFile::teaserOf` returns the id list and the type, the editors use
a multiselect (`teaser_show_id[]`, collected into a list by both
controllers; a hidden `teaser_shows_sent` marks an empty selection), the
library column aggregates the show names with `string_agg`, and the
criteria test `EXISTS (SELECT 1 FROM cc_file_teaser ft WHERE ft.file_id =
cc_files.id AND ...)` - one fitting linked show is enough.  Propel classes are not regenerated;
`StoredFile::teaserOf / setDbColMetadata` read and write the columns by
raw SQL and `StoredFile::teaserColumnsReady()` (information_schema, cached
per request) keeps the library query and the criteria harmless until the
migration has run.  The Django `File` model gets the two fields
(`FileSerializer` uses `__all__`).

**UI.**  Track editor (`EditAudioMD`): selects *Teaser for show* (shows
with an upcoming instance plus the file's current one, labelled with the
next airing because several shows share a name) and *Teaser type*; the
same two fields in the bulk editor (`''` = unchanged, `none` = clear).
Library column `teaser` (`"Show name (type)"`, LEFT JOIN `cc_show`,
searchable text).  The layout plugin injects `TEASER_SHOWS` (id → label)
next to `TRACKTYPES` for the block editor.

**Criteria.**  Three virtual `BlockCriteria` (`teaser_show`,
`teaser_type`, `teaser_fits`) with new `ModifierType`s; their `peer`
points at a VARCHAR column only so the generic validators have a size.
`Block::getListofFilesMeetCriteria` turns them into SQL
(`Block::teaserCriterionSql`) and feeds it as a `Criteria::CUSTOM`
criterion on `cc_files.id`, so it takes part in the per-field AND / OR
grouping like any rule.  The editor (`SmartBlockCriteria`,
`smart_blockbuilder.js`) renders a select for the value, as for the track
type.  Import/Export maps `teaser_show` to and from the show name.

**Fill context.**  `Block::setFillContext(instanceId, showId, slotUtc)` /
`clearFillContext()` (static, request-scoped).  `AutoPlaylistManager::
fillInstance` sets it around each expansion: show start for the intro,
show end for the outro, the current chain end for the content and
top-up passes (`try / finally`).  `Scheduler::retrieveMediaFiles` sets it
to the end of the row the material is inserted after (else the instance
start) and clears it before returning.  Without a context (editor
"Generate") the slot is now and no show is excluded.

**`teaser_fits` rule.**  With the slot's day *D* in the station timezone
(`(i.starts AT TIME ZONE 'UTC') AT TIME ZONE tz)::date`) and the slot *T*:
`today` ⇔ ∃ instance of the show on *D* with `starts > T`; `tomorrow` ⇔
∃ instance on *D+1*; `show` ⇔ ¬(∃ instance on *D* with `ends <= T` ∧
¬∃ later one on *D*); and `teaser_show_id <> <show being filled>`.
`modified_instance = FALSE` throughout.

**Exclude filters.**  "Exclude tracks played lately" now reads
`((lptime IS NULL OR lptime < slot - H) AND NOT EXISTS (cc_schedule row
of the file with starts in (slot - H, slot + H)))`; the artist variant
adds the same NOT EXISTS over `cc_schedule JOIN cc_files` on
`artist_name`.  Rows an earlier block of the same fill inserted are
already in `cc_schedule` when the next block expands, which is what makes
two teaser blocks in one show disjoint.  The within-block spread
(`applyWithinBlockSpread`, 2026-05-25) is unchanged.

**Verification.**  `C:/Temp/optd/teaser_probe.php` (readiness, live run
of a block with the exclude filter, SQL of the three criteria) and a
psycopg transaction that applies the migration DDL, links three files to
a show airing later that day and checks the matches (today / tomorrow /
show, "over for today" → 0, self-teaser → 0), then rolls back.  Stage 2
(calendar dialog "Teasers…", per-show listing) follows.

**Stage 2 (2026-10-16).**  The calendar context menu gets **Teasers**
(admin / PM, past shows too): `ScheduleController::teaserDialogAction`
renders `schedule/teaser-dialog.phtml` into the usual `json.dialog`
(`buildTeaserDialog` in schedule.js, like the View dialog); the view's
inline script calls `teaser-link` (file, show, optional type - the type is
written to the jingle, `COALESCE(:t, teaser_type, 'show')`), `teaser-unlink`
(a jingle without any show left loses its type) and `teaser-search` (title
/ artist ILIKE, files not yet linked to the show, 20 rows).  Mutations are
POST + CSRF (session namespace token embedded in the dialog) + admin/PM;
helpers `StoredFile::teasersOfShow / teaserLink / teaserUnlink /
teaserSearch` work on `cc_file_teaser` directly and never touch the other
shows of a jingle.

### 23.64 Show Recording Format Selectable (2026-10-18)

**Before.**  `output.file(id="recording")` in `rastatime.liq.template`
carried a fixed `%ffmpeg(format="mp3", ... b="320k")` (operator decision
2026-05-27); only the 24/7 recorder had a format/bitrate choice.

**Now.**  Settings → Local Machine → "Show Recording" stores
`local_recording_format` (mp3 / aac / ogg / opus) and
`local_recording_bitrate` (96–320) in `cc_pref` next to the folder
(`PreferenceController::localRecordingSaveAction`, validated lists).
The template placeholder `${SHOW_RECORDING_ENCODER}` is filled by
`liquidsoap_config._render_show_recording_encoder` from the same
`_ENCODER_FOR_TYPE` table as the stream outputs (Opus clamped to 48 kHz,
unknown formats fall back to MP3 so a bad value never leaves the
station without a recorder).  `read_show_recording_config_from_db`
feeds both the render (`__main__._render_rastatime_liq_outcome`) and the
settings fingerprint, so a change is applied by the planned restart in
the next quiet moment like the other baked-in settings (§23.4x).

**File extension.**  `recording_path.build_output_path(..., extension)`
names the file after the encoder of the *last render*: `__main__` keeps
`_RENDERED_SHOW_RECORDING_FORMAT`, the scheduler receives it as the
`recording_extension` callback and asks at every `SHOW_RECORD_START`.
Reading the setting of the moment instead would mislabel a recording
between Save and the restart (AAC bytes in an `.mp3`).
`/api/v2/recording-folder` returns `format` and `bitrate` for
information only.  Tests: `test_liquidsoap_config.py` (encoder, render,
extension map) and `test_scheduler_recording.py` (extension callback,
fallback to mp3).

### 23.65 Repeat of Show (2026-10-18)

**Model.**  `cc_show.repeat_of_show_id` (FK cc_show, ON DELETE SET NULL,
migration 0071) names the source show A of a show B.  Per instance,
`cc_show_instances.filled_from_instance_id` (FK, SET NULL) records the
A instance the content came from and `repeat_skipped` how many rows were
left out for a missing file.  (A per-type flag `cc_track_types.repeat_copy`
was added by 0071 and dropped again by 0072 the same day - operator: not
needed, jingles travel with the repeat.)  Propel classes
are not regenerated; `Application_Service_RepeatFillService` reads and
writes the columns with raw SQL and every reader tolerates their absence
(`columnsReady()` via information_schema, cached per request).

**Fill.**  `RepeatFillTask` (TaskManager, 60-s poll lock
`repeat_fill_poll_lock`, declared before `AutoPlaylistTask` so one pass
copies first) calls `fillDue()`: B instances starting within
`LEAD_SECONDS` (3900 s, one pass ahead of the 60-min autoloading build)
that are unmodified, no rebroadcast, not yet filled and EMPTY (an
instance filled by hand is never touched).  Source = the last ENDED
instance of A (`ends <= now` and `<= B.starts`); none → the instance is
left to its autoloading ("autoloading only", operator decision).
`copyInstance()` reads A's rows in order, drops line-ins (live input),
counts rows whose file
is missing (`file_exists = FALSE` or import_status ≠ 0), and inserts the
rest through `ShowInstance::addFilesAfter(0, …)` with the aired
`clip_length / cue_in / cue_out / fade_in / fade_out` - the scheduler's
own layout, crossfade and overlap logic apply, B's autoloading then
fills the remaining time, overbooking is cut at B's end as usual.

**Form.**  `AddShowAutoPlaylist` carries the select `add_show_repeat_of`
(options `sourceOptions()` = shows with upcoming instances via
`StoredFile::teaserShows`, InArray validator off; a stored source without
upcoming instance is re-added when the form is populated).
`ShowFormService::validateShowForms` refuses a missing show, self,
loops (`wouldLoop()` walks the chain, 50 steps) and the combination with
"Link" (linked instances would receive the copy per instance).
`ShowService::setCcShow` stores the value; templates
(`ShowTemplateService` whitelist, add-show.js apply) and
Import/Export (column `repeat_of` = show name, resolved against existing
shows, unknown name → note) carry it.

**Delete guard.**  `cc_schedule.file_id / stream_id` cascade on delete,
so a deleted track would silently vanish from the copy.
`neededByPendingRepeat()` finds a future, empty, unfilled B instance
whose source A aired the media in its last ended instance;
`StoredFile::delete` and `Webstream::deleteStreams` refuse with
"Cannot delete: still needed for the repeat "B" on <date>", the
LibraryController shows that message.  (Migration 0065 only protects the
playout HISTORY, not the schedule.)

**Display.**  `ScheduleController::showContentDialogAction` sets
`additionalShowInfo` "Repeat of show A from <date> at <time>" (+ "(N
items of the source were left out: file missing)") from `filledFrom()`.

**Stage 2** - built 2026-10-20, see §23.67 (the recording import of
§23.66 was its precondition).

### 23.66 Copy Show Recordings into the Library (2026-10-19)

**Why.**  The operator wanted the per-show recording folder to act as a
second library folder.  Every one of the 21,700 `cc_files.filepath`
values is relative to the single storage root (`Application_Common_
Storage::root()`, API `storage/root.py`, the playout cache, the
analyzer's `import_directory`, the move job and the backup mirror), so
a second root would touch every reader.  Instead the finished recording
is imported as a copy - which is also precondition 2 of "Repeat of show,
stage 2" (recorded live shows).

**Signal.**  `ShowRecordEvent` now carries `instance_id`
(`generate_show_record_events`).  `PlayoutScheduler._on_show_record_start`
remembers `(instance_id, path)` as `_open_show_recording`;
`_on_show_record_end` stops Liquidsoap's `output.file`, then
`_report_recording_finished` (daemon thread) waits until the file size is
stable (2 s polls, 30 s cap) and POSTs `api/recording-finished`
(`instanceid`, `path`) through the legacy v1 client
(`notify_recording_finished`, Api-Key), three attempts 20 s apart.  A
PLAYOUT restarted mid-show knows no path and only logs.

**Import.**  `ApiController::recordingFinishedAction` ->
`Application_Service_ShowRecordingService::import`.  Gate: preference
`local_recording_copy_to_library` (checkbox in Settings -> Local Machine
-> Show Recording, saved by `localRecordingSaveAction`).  Checks: file
exists and is non-empty, extension mp3/aac/ogg/opus, `realpath` inside
the configured Show Recording folder (case-insensitive); an instance
that already has a recorded file, or a library row whose `md5` or
`source_md5` equals the source's md5, is only (re)linked.  The copy is
tagged with ffmpeg (`-c copy -map_metadata -1`, title
`<show> <YYYY-MM-DD HH:MM>` in station time, artist = show, album
"Show Recordings") into the temp dir and handed to
`CcFiles::createFromRecording` (-> `createAndImport` with a track-type
override: "Recordings", found by name, created on demand with code `recs`) which moves it
to `organize/` and messages the analyzer; without ffmpeg the original is
copied and the analyzer's file-name title applies.  The pending row is
labelled and its `source_md5` set; `ShowInstance::setRecordedFile`
links `cc_show_instances.file_id` (and rebroadcasts).  The file in the
recording folder is never modified.

**Tests.**  `test_scheduler_recording.py` (+5: instance id on both
events, report after settle, three retries, quiet without open
recording/client, failed start leaves nothing open);
`C:/Temp/optd/recording_import_probe.php` (gating, rejections, live
import + duplicate, probe row deleted).  Live: endpoint 401 without
key, 405 on GET, `{"ok":true,"skipped":"disabled"}` with the box off.

### 23.67 Repeat of Show, Stage 2: Live Rows from the Recording (2026-10-20)

**Why.**  A live segment (line-in between two tracks, or a whole live
show) has no rows a repeat could copy; stage 1 left it out and the
repeat had a hole.  With §23.66 the original's recording is in the
library and linked to its instance, so the repeat can play exactly the
live minutes.

**Planning.**  `RepeatFillService::planRows(src)` builds the item list
of `copyInstance`: file and webstream rows as before; a line-in row
becomes the recording (`recordingOf(src)`: `cc_show_instances.file_id`
imported, existing, length > 0) with `cuein`/`cueout` = the row's
`starts`/`ends` minus the instance start (microseconds kept, clamped to
the recording length, rows the recording does not cover stay out); an
instance with no rows at all becomes the whole recording.  The recorder
opens its file at the show start, so the offsets line up within a
second.

**Webstreams (2026-10-21, operator go).**  A webstream row is treated
like a line-in row when the source has a recording - the repeat plays
what went out, not the stream again (stage 1 copied it as a live row,
which replayed, say, BBC News of the repeat's hour).  Without a
recording the webstream is still copied as a live row.  `recordingWait`
counts webstream rows as live rows.

**Waiting.**  `recordingWait(src, dstStarts)`: a recorded source with
live rows (or none) whose recording is not imported yet makes `fillDue`
skip the instance this pass and log why - until five minutes before the
repeat starts (`RECORDING_WAIT_MARGIN_SECONDS`), then the fill goes
ahead without it.  Sources with files only never wait.

**Scheduling.**  `Scheduler::retrieveMediaFiles` now receives the item
and, when it names `cuein`/`cueout` (and `fadein`/`fadeout`), schedules
those instead of the file's defaults.  Stage 1's "aired cue values" were
silently replaced by the file defaults before; copied rows are now
exact, including the recording slice (the playout seeks by `cue_in`).

**Delete guard.**  `neededByPendingRepeat` matches a file when it is a
row of the source's last ended instance OR that instance's recording
(`a.file_id`), left-joining the rows so a rowless live show is covered.

**Verification.**  `C:/Temp/optd/repeat2_probe.php` (planning for
yesterday's instances: 25455 -> track, slice 00:02:22-00:12:22 of
file 22358, track; 13221 without import -> waits with 2 h left, not
with 2 min), `repeat2_e2e_probe.php` (throwaway show B, delete guard on
the recording, fill, rows == plan, guard released, idempotent, B
deleted).

### 23.68 Line-In: a Fresh input.http per Slot (2026-10-21)

**Symptom.**  Two recorded test shows with a line-in between two tracks
(2026-10-20 21:12, 2026-10-21 08:42) went silent for the whole line-in
slot: the FfmpegLineinCapture feeder opened the Tascam device and
streamed ten minutes at 192 kbit/s to `/linein-capture`, but Liquidsoap
logged `Switch to silence_fallback` at the gate opening and no decoder
line for the mount until the slot ended.  The successful slots (2026-10-19
14:32, 2026-10-21 08:15) were each the FIRST start of the companion
source after a Liquidsoap restart; the failing ones were second starts
after a stop.  The reused `input.http` reconnects through one Duppy async
task whose wake-up is unreliable on this Windows build - the finding
that led to Plan A for the webstreams (§23.4x, 2026-09-08).

**Change.**  `_render_linein_input_block` now renders the companion as a
`source.dynamic(id="linein_http")` arm over `linein_http_current`; every
`linein_http.start` creates a fresh `input.http(id="linein_http_in_#{n}",
start=true, format=mp3, max_buffer 1 s, poll_delay 0.5 s)` and sets it,
`linein_http.stop` stops it, drops the arm back to `source.fail()` and
parks a stop that did not take as a zombie (reaped on reconnect inside
`webstream_wd_check`, like the webstream zombies).  `linein_http.status`
is new.  No bridge buffer: the line-in keeps its low latency, the dshow
fallback arm and `fallback(track_sensitive=false, [linein_dshow,
linein_http])` are unchanged, PLAYOUT's engine sequence (`linein.stop`,
`linein_http.stop`, `linein_http.start`, gate) is untouched.

**Verification.**  `test_liquidsoap_config.py` (100 passed, assertions on
the new block), the rendered script passes `liquidsoap --check` with the
same single pre-existing warning as the live file.  Live acceptance: a
recorded show with a line-in after the PLAYOUT restart, then its repeat.

**Addendum 2026-11-01 - the stop must happen while the input is armed.**
`linein_http_stop()` used to call `s.stop()` and immediately swap the
`source.dynamic` arm to `source.fail()`.  Replica probes with Liquidsoap
2.4.6 against a mock mount show why that left zombies: an `input.http`
that falls asleep (detached from every output) never processes a stop,
its status stays `connected` and it keeps streaming.  The old reaper then
fired `start()` + `stop()` on it every watchdog tick, which only
reconnected it - one request per 2 s per zombie since 2026-10-29 (69,000
log lines on 2026-10-30), and after the feeder stopped on 2026-11-01
10:26 a 404 flood (18,000 Icecast lines in 1.5 h) that pushed the
Liquidsoap leak from 21 MB/h to 87 MB/h.  A zombie cannot be rescued
afterwards (re-arming it trips an ffmpeg assertion), so the fix is on
the stop path: the input stays armed, a `thread.run.recurrent` checks
its status every 0.5 s and detaches the arm once it reports `stopped`
(5 s cap, then detached anyway with one WARN).  The gate `linein_live`
keeps the draining input off air.  A `linein_http.start` that arrives
while the previous input drains (PLAYOUT sends stop+start back to back
for the next slot) parks the new input as `linein_http_next` and arms
it when the drain finishes - unarmed, it has not started connecting, so
nothing is lost.  Probe results (`reaper_probe5.liq`): plain stop
detached after one check; stop+start armed the successor after 2 s and
it connected; stop while the mount answered 404 reached `stopped` and
nothing reconnected when the mount returned.  The watchdog no longer
calls a line-in reaper; the webstream path keeps its reaper for now
(no loop seen in its logs since 2026-10-27) and is noted in BACKLOG.md
as the same latent pattern.  Tests: `test_liquidsoap_config.py` asserts
the drain block and the absence of the reaper.

### 23.69 Re-read Tags (2026-10-21)

**Why.**  RASTATIME never re-reads a file after the import; the database is
the truth for the library and the playout.  A file edited in Windows
afterwards kept its old row.  The operator asked for a counterpart of the
"Cue Points" button; an automatic scan was rejected (it would silently
overwrite edits made in the editor).

**Endpoint.**  `POST /api/v2/files/reread-tags` `{"ids": [...]}` (Api-Key,
`storage/views/reread_tags.py`).  Per file: the stored path under the
storage root, `rastatime_analyzer.pipeline.analyze_metadata` (the same
reader and mapping every import uses, mutagen with the ffprobe fallback),
then a comparison against `TAG_FIELDS` (title, artist, album, genre,
year, track number, comment, composer, copyright, label, ISRC, BPM,
language, mood) and `FILE_FIELDS` (md5, size, bit rate, sample rate,
channels).  Changed columns are written in one update with `mtime`; a tag
missing in the file clears its column (the file is the truth the operator
asked for), file facts are never cleared.  RASTATIME-owned columns (track
type, teaser, cue points, loudness, expiry, requests, flags, artwork) are
not in the lists and never touched.  Missing or unreadable files are
reported as skipped; at most 500 ids per call.  Nothing is written to the
file, so a track on air is safe.

**Legacy.**  `LibraryController::rereadTagsAction` (POST `media[]` like
the cue-point action) keeps the ownership rule (admins / programme
managers everything, others their own files), proxies to the API on
localhost with the API key (`rastatimeApi`, the storage-location pattern)
and words the report (`n read, m changed`, changed titles, skipped).  The
button "Re-read Tags" sits next to "Cue Points" in the library toolbar of
the Library and Show Builder pages, enabled for a file selection,
guarded by a confirmation that lists the fields.

**Tests.**  `storage/tests/views/test_reread_tags.py`: tagged copy of the
fixture -> columns follow the tags, teaser/cue stay, md5/size follow;
unchanged and missing files reported; bad input 400.

### 23.70 Schedule Reload: Immediate Reply, Coalesced Refresh (2026-10-22)

**Why.**  Every calendar or show edit calls the playout listener
(`RabbitMq::NotifyPlayoutScheduleChanged`, `POST
127.0.0.1:8770/reload-schedule`, 2-s timeout).  The listener ran
`scheduler.refresh()` before answering.  Since the 24-h window grew on
2026-10-19 a refresh took 2.7-5 s (median), up to 19 s: PHP gave up on
almost every call (140 of 145 on 2026-10-21, WARN + ERR in `legacy.log`),
every save waited 2 s, and a show move fired several reloads within
seconds that ran in parallel with the 120-s poll and the pre-flight scans.
The refresh itself happened anyway.

**Listener.**  `/reload-schedule` answers `200 ok` at once and hands the
work to `_CoalescingRunner` (`source_switcher.py`): one run at a time on a
background thread; requests during a run collapse into exactly one more
run afterwards, so the last edit is always followed by a complete
refresh.  A run is `refresh()` and then a request to a second runner for
the pre-flight rescan (B.4 #2), which coalesces the same way.  Failures
are logged in the playout log only; the reply no longer reports them (PHP
only ever logged it).  `500` stays for a listener without a scheduler.

**Fetch.**  `player.schedule.get_schedule` asked the API for the show
instance and the show of every row: 30 rows of 5 instances were 60 such
requests (~40 ms each).  It now requests each instance and show once per
fetch and gives each row a shallow copy (live shows rewrite the instance
times per row): 35 instead of 91 requests, ~1.3 s instead of ~3.6 s
against the live API.  The cost now grows with the number of shows in the
window instead of the number of rows.

**PHP.**  The `@`-suppressed warning of a failed notify stayed in
`error_get_last()` and `Logging::loggingShutdownCallback()` logged it
again as ERR; `error_clear_last()` after the WARN (also in
`NotifyDisconnectSource`).

**Tests.**  `tests/test_reload_schedule_listener.py` (immediate return,
collapse into one more run, failure logged and later runs, handler 200
before the refresh ends, real HTTP listener with three quick calls -> two
refreshes); `tests/player/schedule_test.py` (one request per instance and
show, including a live show with three rows).

### 23.71 Tagless Folder and JPG-only Artwork (2026-10-24)

**Context.**  Two operator questions of 2026-10-24 about the media
library on disk.  (1) The analyzer's `organise_file` builds the target
path `imported/<artist>/<album>/<file>` from the tags; a file without an
artist tag (and therefore without the album step either, the album is
nested under the artist) landed directly in `imported/`, next to the
artist folders - 63 files, mostly podcast episodes and untagged
recordings.  (2) `FileDataHelper::saveArtworkData` wrote ten files per
embedded cover into `imported/artwork/`: the original picture as a
Data-URI text file (`<name>`, no extension), five JPG sizes
(`<name>-32.jpg` ... `<name>-512.jpg`) and four Data-URI text copies of
those (`<name>-32` ... `<name>-256`).  183,359 files / 8.5 GB, of which
the text copies made up about half the files and 4.35 GB.  The Data-URI
text files were read by exactly one consumer, `getArtworkData` (library
rows 32 px, editor and Now Playing 256 px); the JPGs by the API endpoints
and the widgets.

**Decision.**  (1) Fallback folder `imported/tagless/` (operator's name).
`organise_file` tests the raw artist tag before `safe_component` - the
sanitiser turns an empty component into `_`, so the test has to come
first - and appends `tagless` instead of the artist/album steps.  A file
with an artist but no album tag still goes to `imported/<artist>/`.  (2)
Only the five JPGs are written.  `resizeGroupFromBlob($base, $blob)`
decodes the picture held in memory with GD (`imagecreatefromstring`, so
PNG/GIF/BMP/WebP covers become JPGs as before), scales it to
32/64/128/256/512 px and returns whether the 512 px file exists; an
unreadable picture yields the small "Error loading cover" image as the
legacy did.  `saveArtworkData` (analyzer import), `resetArtwork`
(re-read from the file) and `setArtwork` (upload in the editor, a Data
URI decoded once after the comma) all use it.  `getArtworkData($base,
$size)` builds `data:image/jpeg;charset=utf-8;base64,...` from
`<base>-<size>.jpg`, falls back to the old text file for covers that
still have one, and returns the no-cover URL otherwise.  The API
variants `artwork-data` / `artwork-data-32` now render the 512 / 32 px
JPG instead of the text file.  `resizeGroup($file, $ext)` stays for
callers that hand over a file on disk and delegates to the blob version.

**Migration.**  Two Django management commands in
`storage/management/commands/`, both dry run by default.
`move_tagless` lists the `cc_files` rows whose `filepath` is
`imported/<name>` with nothing in between, and with `--yes` moves each
file to `imported/tagless/` and updates `filepath` inside a transaction
(the file is moved back if the update fails; UUID suffix on a name
collision).  A track with a schedule row from two hours ago to three
hours ahead is skipped, because the playout may hold or queue its path;
the command is rerun later for those.  `artwork_prune_datauri` deletes
the Data-URI text files (`<base>`, `<base>-32/64/128/256`) only where a
`<base>-512.jpg` exists next to them; a cover without its JPG set is
left alone so `getArtworkData`'s fallback still finds it.  Dry runs of
2026-10-24: 63 files to move, none skipped or missing; 91,677 text files
/ 4,353 MB to delete, 91,682 files kept.

**Verification.**  Analyzer: `tests/pipeline/organise_tagless_test.py`
(6 cases on `tmp_path`, no audio fixtures: no tags, empty or
whitespace-only artist, album without artist, artist + album, artist
only).  Legacy: PHP probe
against a real cover (32 and 256 px Data URIs built from the JPGs,
missing cover -> no-cover URL, blob resize of JPG/PNG/garbage into a
temp folder), then in the logged-in UI: library rows carry a JPEG Data
URI of 3,649 characters or the no-cover URL, the editor renders the
256 px cover, Now Playing carries its cover, and
`/api/track?id=N&return=artwork-64|artwork-data|artwork-data-32|
artwork-128|artwork-512` answer 200 image/jpeg.  The analyzer change
takes effect after a RASTATIME-ANALYZER restart.

### 23.72 Role Audit: Role Checks and the Legacy CSRF Check (2026-10-25)

**Context.**  The role audit "who may do what"
(`docs/operator/ROLE_AUDIT_2026-10.md`) found seven immediate holes
(S1-S7) and thirteen role gaps (R1-R13); the operator agreed a target
matrix and five packages.  This section records the conventions the fixes
introduced, so new code follows them.

**Legacy role checks.**  `Application_Model_User::isAdminOrPM()` (Program
Manager, Admin, Super Admin) and `requireAdminOrPM()` (throws a 403
`Zend_Controller_Action_Exception`, logged by the ErrorController) are the
shared check; a controller-wide rule goes into `preDispatch()` (widgets
POST, playout-history edits), an ownership rule next to the object load
(`PlaylistController::requireOwnerOrPM`, the metadata editor).  The ACL
(`configs/ACL.php`) stays the coarse layer: show logos, podcasts,
webstreams and Line-Ins moved from Guest/DJ to Program Manager.  DJs and
guests work with tracks only - the library feed (`searchLibraryFiles`)
returns no webstream/Line-In rows for them and `playlist/add-items` /
`showbuilder/schedule-add` refuse those types.  DJs edit the playout
history of the shows they host (the entry's and the target instance's
show, checked in `PlayouthistoryController::preDispatch`).

**REST and API callers.**  In the REST module a call with the API key has
no Zend_Auth identity (`Application_Model_User::getCurrentUser() ===
null`); role and ownership checks apply to session callers only, and
storage fields (`full_path`, `artwork`) stay with the API key.  In
`ApiController` a session is accepted only for the actions listed in
`SESSION_ACTIONS`; everything else needs the key.  Django function views
without DRF permissions are wrapped in `@internal_only` (Api-Key, or a
loopback caller without `X-Forwarded-For`); Waitress trusts the local
Apache for that header only (`waitress_serve.PROXY_OPTIONS`), so
`REMOTE_ADDR` is the real client.

**Legacy CSRF (package 3).**  The session cookie is `SameSite=Lax;
HttpOnly` (`Zend_Session::setOptions` in `Bootstrap.php`; new cookies, i.e.
from the next login).  Every page defines `CSRF_TOKEN` (the session's
`csrf_namespace` token, `PageLayoutInitPlugin::_initCsrfNamespace`), and
`airtime_bootstrap.js` adds it as `X-CSRF-Token` to every same-origin
jQuery request that is not GET/HEAD/OPTIONS (`$.ajaxPrefilter`).
`Acl_plugin` compares the header (else `csrf_token`, else the form field
`csrf`) for every non-REST write of a logged-in user; the REST check
accepts the header too.  **Phase 1** only logs a write without a valid
token (`CSRF monitor: ...` WARN in `legacy.log`, with controller/action
and Origin), so senders that bypass jQuery (plain form posts, `fetch`)
show up; **phase 2** sets `Acl_plugin::LEGACY_CSRF_ENFORCE` to true (403).
New code that writes without jQuery sends the header itself.

**Phase 2 (0.97, 2026-10-27).**  `LEGACY_CSRF_ENFORCE` is true: a legacy
write of a logged-in user without a valid token gets 403 (`ERROR: CSRF
token mismatch.`) and a `CSRF refused: ...` WARN in `legacy.log`.  The
monitor log of 2026-10-25 to 27 showed one remaining sender: the seven
widget settings pages (`EmbeddablewidgetsController`), plain Zend form
posts.  Their forms carry a `Zend_Form_Element_Hidden('csrf')` with the
`csrf_namespace` token (decorator `ViewHelper` only, so it renders inside
the form), the pattern for every plain form post.  Live: a jQuery POST
passes, a `fetch` POST without the header gets 403 and one `CSRF refused`
line.

**Icecast (package 4, 0.92).**  Icecast carries only output mounts (the
three public streams, their `-standby` fallbacks) and the local
`/linein-capture`.  The input mounts `/main` and `/show` with URL auth
(`public/icecast-source-auth.php`, `icecast-auth.php`,
`api/icecast-listener-allow`) are gone - DJs connect to the Liquidsoap
harbor (8001) and are checked by PLAYOUT `/dj-auth` ->
`api/check-live-stream-auth` on loopback.  Port 8000 serves local clients
only: Apache relays the listener streams (`/stream/`), Liquidsoap and
the playout talk to `localhost`.  Icecast keeps listening on `::` (the
services resolve `localhost`, possibly to `::1`); the inbound firewall
rules for 8000 / icecast.exe are what closes it from outside.

**Four roles (0.93).**  The Airtime role Super Admin (`S`) is retired:
migration `0073_retire_super_admin` turns such accounts into Admins (and
marks a station already in use as set up, since the first-run language /
time zone dialog now goes to Admins), external group mappings (LDAP /
FreeIPA, header auth) sign the super-admin group in as Admins, and the
legacy special cases are gone.  `S` stays in `ACL.php` and `constants.php`
as a harmless alias of `A`; the API v2 never knew it.  What the role used
to protect is now an explicit rule: the installation account `admin`
cannot be deleted - `Application_Model_User::PROTECTED_LOGIN` /
`isProtectedLogin()` in the user page, `PROTECTED_USERNAME` in the API's
`UserViewSet.destroy` (403).

**Verification.**  Read-only CLI probes per role
(`C:/Temp/optd/role_audit_p2_probe.php`, `role_audit_p2b_probe.php`:
ACL matrix G/H/P/A/S, helpers, ownership, history host rules, library
feed per role), API tests for `@internal_only` and the Waitress proxy
options, and live checks: refused paths 401/403 from outside, the admin
UI unchanged; the new cookie carries `HttpOnly; SameSite=Lax`; a jQuery
POST passes the monitor silently, a `fetch` POST without the header
yields one `CSRF monitor` line.

### 23.73 Password Hashes: bcrypt on Both Sides, md5 Migrates on Login (2026-10-27)

**Context.**  Upstream LibreTime stored `cc_subjs.pass` as `md5(password)`
without a salt, and four code paths agreed on it: the web login
(`Zend_Auth_Adapter_DbTable` with `setCredentialTreatment('MD5(?)')`, the
comparison ran inside SQL), the DJ dial-in check in
`ApiController::checkLiveStreamAuth` (`md5($password)` against the stored
value), the Django API (`core.User.set_password` / `check_password` with
`hashlib.md5`, used by DRF's Basic and Session authentication) and every
place that sets a password (users dialog, own profile, password reset by
mail, users import, `create_user`).  Ten accounts, all md5.  A leaked
database or backup ZIP (the nightly backup contains the dump) would have
handed every password over through rainbow tables.

**Decision.**  bcrypt with cost 12 on both sides, one verification rule,
transparent migration.

* PHP: `Application_Model_Password` - `hash()` (`password_hash`,
  `PASSWORD_BCRYPT`, cost 12, prefix `$2y$`), `verify()` (bcrypt via
  `password_verify`, a 32-character hex value via `hash_equals` against
  `md5()`, an empty value never), `isLegacyMd5()`, `isBcrypt()` (prefixes
  `$2a$`/`$2b$`/`$2y$`), `needsRehash()` (anything that is not bcrypt at
  the current cost).
* Web login: `Rastatime_Auth_Adaptor_Password` replaces the DbTable
  adapter.  It fetches the row by login, verifies in PHP, re-hashes and
  saves when `needsRehash()` says so, and offers `getResultRowObject()`
  like the DbTable adapter (the row's columns as a stdClass without the
  password; the session identity needs `id` and `login`).  The
  `Zend_Db::factory` connection the old adapter opened per login is gone;
  the header-auth and FreeIPA adapters are untouched.
* DJ dial-in: `Application_Model_User::verifyPassword()` with the same
  rule and re-hash; `setPassword()` writes bcrypt; the password reset in
  `LoginController` likewise.
* Django: `core.models.user` gains `hash_password` / `verify_password` /
  `is_bcrypt_hash` / `is_legacy_md5_hash` on the `bcrypt` package
  (`$2b$`); `check_password` accepts the legacy md5 once and stores bcrypt
  through an `update()` on the row; `has_usable_password` counts bcrypt and
  legacy md5, nothing else.  PHP verifies `$2b$`, python verifies `$2y$`
  (checked on both sides before the change).
* `manage.py password_hashes` lists every account's hash kind, so the
  operator sees who has not logged in since the change.

**Consequences.**  Login costs one bcrypt verification (~0.25 s at cost
12), which the brute-force brake (§23.53) makes irrelevant for abuse.
Accounts migrate only on a successful login; md5 values survive in backups
taken before the change, so a new password for the admin accounts is the
operator's recommended follow-up.  The composer classmap had to be
regenerated for the two new PHP classes (`composer dump-autoload -o`,
the usual rule for new legacy classes).

**Verification.**  PHP probe on a throw-away account (14 checks: adapter
refuses a wrong password and an unknown login, accepts legacy md5 and
re-hashes to `$2y$12$`, accepts bcrypt and a python `$2b$` hash, result
row without the password, `verifyPassword` on all three hash kinds,
`setPassword` writes bcrypt, empty stored value never matches); Django
tests (`core/tests/models/test_user.py`: bcrypt stored, `$2y$` verified,
legacy md5 accepted and upgraded, empty unusable; API suite 185 green);
HTTPS login with a throw-away md5 account: POST `/login` → 302 to the
dashboard, the row then carries a `$2y$12$` hash.  Live after an API
service restart; the legacy side was live at once.

### 23.74 Deleted Autoloading Playlists: Warn, Detach, Preflight (2026-10-28)

**Context.**  `cc_show.autoplaylist_id`, `intro_playlist_id` and
`outro_playlist_id` reference `cc_playlist` with `ON DELETE SET NULL`.
Deleting a playlist therefore left `has_autoplaylist = TRUE` with no
playlist: the calendar drew the show as autoloading, the builder had
nothing to build, the slot ran silent.  After the library clean-up of
2026-10-23 this hit 34 shows, 20 with upcoming instances (the operator
re-assigned the urgent ones by hand).  The schedule-based Line-In scan
of the preflight never saw them: an empty slot has no schedule rows.

**Decision (operator: both halves).**

* **Warn and detach on delete.**  `Application_Model_Playlist::
  usageByShows(ids)` returns, per playlist, the shows that use it and in
  which role (one SQL over the three FK columns) plus whether it is the
  station default intro / outro (`cc_pref` `intro_playlist` /
  `outro_playlist`).  `LibraryController::playlistUsageAction`
  (`library/playlist-usage`, JSON) serves it; `library.js`
  `confirmDeleteWithUsage` asks it for the selected playlists before the
  delete question and lists the shows ("show (autoloading)", "station
  default outro").  The lookup fails open: an error or an 8 s timeout
  falls back to the plain question, the library is never blocked.
  `deletePlaylists` calls `detachFromShows(ids)` right before the row
  delete: `has_autoplaylist` goes FALSE for the shows whose autoloading
  playlist is being deleted (the FK still nulls the id), the station
  default is reset when it pointed at one of the playlists, both with a
  WARN line in the legacy log.  The editor's own delete (`spl.js
  fnDelete`) only removes untitled empty playlists on tab close and keeps
  no dialog.
* **Preflight warning `autoplaylist_missing`.**  `PreflightChecker.
  _scan_autoplaylist_missing` runs with the other scans every 15 min:
  `GET /api/v2/show-instances?starts_after=now&starts_before=now+48h&
  modified=false` (new `ShowInstanceFilter` on the viewset: `starts`,
  `ends` ranges and `modified`; the plain list was every instance ever
  scheduled), then `auto_playlist_enabled and auto_playlist is None` on
  the cached show.  One warning per instance, severity error, detail
  `show_name` + message.  A 404 (old API) or an unreachable API submits
  nothing, so the type keeps its last state like the storage-root scan.
  `common.js` renders the type ("Autoloading is on, but the show has no
  playlist: *show* - the show would run silent ...").

**Strings.**  Eight new `$.i18n._()` strings registered in
`LocaleController::generalTranslationTableAction` and translated in the
DE/FR/ES `.po` files (`po2mo.py --all`, Apache restart for pick-up).

**Verification.**  PHP probe (throw-away playlist attached to the test
show "tests" and set as default outro: usage lists both, delete clears
the flag and the default, unknown id → empty); playout tests
(`tests/test_preflight_autoplaylist.py`: flagged / healthy / 404 / down /
wired into `scan_once`); API test (`schedule/tests/views/
test_show_instance.py`: range + modified filter, unfiltered list); JS
syntax of `library.js` and `common.js` via `new Function`.  The dialog
itself is accepted by the operator on the throw-away playlist
"pwprobe-autoload"; the scan runs after a PLAYOUT restart.

### 23.75 Failed Imports: Reason, Leftovers, Preflight, Container Repair (2026-10-28)

**Context.**  An upload of 2026-10-20 failed in the analyzer (a RIFF/WAV
file with MP3 payload and a 39 KB ID3v2 block glued in front of the RIFF
header; ffprobe: "invalid start code ID3 in RIFF header").  The row went
to `import_status = 2`, hidden; the original stayed in
`<root>/organize/<id>-<name>` - by design, so a failure loses nothing - and
nobody noticed for eight days.  The Upload page did have a "Failed"
filter, but it carried no count, the newest 25 rows buried the failure,
the row showed no reason (upstream's `StatusReporter.report_failure` wrote
"An error occurred while importing this file" into a field `comment`,
which does not exist - the column is `comments`), and "Clear" deleted the
row only (`StoredFile::delete` removes the physical file for successful
imports, a failed row has no `filepath`).

**Decision (operator: (a)-(d)).**

* **(a) Reason.**  `Pipeline.run_analysis` puts a failure record
  `{import_status: 2, comments: <reason>}` into the result queue before it
  re-raises (`Pipeline.failure` / `Pipeline.describe`: ffprobe/ffmpeg
  stderr tail for `CalledProcessError`, the message of
  `UnplayableFileError`, else `Type: text`, 300 characters);
  `spawn_analyzer_process` takes it from the queue (fallback: the
  exception text) and the usual success report carries it to
  `PUT /rest/media/<id>`.  `report_failure` writes `comments` too.  The
  Upload table renders the reason under "Import failed." (rows arrive
  html-escaped).
* **(b) Leftovers.**  `CcFiles::organizeLeftovers(id)` lists
  `<root>/organize/<id>-*`; `deleteOrganizeLeftovers` removes them, called
  by `StoredFile::delete` for rows with `IMPORT_STATUS_FAILED` ("Clear",
  `DELETE /rest/media/<id>`).  `PluploadController::downloadFailedAction`
  (`plupload/download-failed/id/<n>`) streams the first leftover of a
  failed row to its owner, a Program Manager or an Admin; the Upload table
  shows "Download | Clear" for failed rows.
* **(c) Visibility.**  `recent-uploads` returns `numFailed` / `numPending`,
  the filter labels read "Failed (N)" / "Pending (N)".  New
  `GET /api/v2/storage/imports/failed` (`storage/views/imports.py`): the
  failed rows (id, name, comment, utime, age) and every file in
  `organize/` with size, age and the state of the row its `<id>-` prefix
  names (failed / pending / imported / missing).  `PreflightChecker.
  _scan_imports_failed` turns failures older than an hour and leftovers
  older than a day whose row is not pending into one warning
  `imports_failed` (counts, first names, message); `common.js` renders it
  with a link to the Upload page.  A 404 (old API) submits nothing.
* **(d) Repair.**  `pipeline/repair_container.py` runs first in the
  pipeline: a file that starts with `ID3` and has a `RIFF....WAVE` header
  within the first MB is copied without the leading block; an MP3 payload
  is extracted with `ffmpeg -c:a copy` into `<stem>.repaired.mp3` (original
  filename → `.mp3`), anything else continues as `<stem>.repaired.wav`
  (→ `.wav`, handled by `convert_format` like any WAV).  The pipeline
  treats the repaired file like a conversion: the broken original is
  removed only after `organise_file` filed the copy (`remove_original`),
  a later failure discards the copy and keeps the original; `source_md5`
  is the original's md5 for the duplicate check.  The repair is applied
  whenever the pattern is present, not only when ffprobe fails - small
  blocks ffprobe tolerates, the 39 KB one it did not, and the cut is
  harmless either way.

**Verification.**  Analyzer tests (`repair_container_test.py`: offset
detection, untouched file, MP3 payload copied without re-encode, PCM →
WAV, pipeline files the repaired copy and removes the original, failure
record and `describe`, failing pipeline leaves the record in the queue;
`pipeline_test` adjusted to the record), API tests (`test_imports.py`:
payload with failed row, leftovers of three kinds, key required, missing
folder), playout tests (`test_preflight_imports_failed.py`: counts and
age thresholds, clean state clears, 404, down, wired into `scan_once`),
JS syntax of `plupload.js` / `common.js`; live: `recent-uploads` carries
the counts, `download-failed` answers 404 for unknown and imported rows.
End-to-end (broken file and an ID3-before-RIFF file through the Import
Folder) after the ANALYZER restart.

### 23.76 Calendar: Undo for Ten Seconds after Deleting a Show (2026-10-28)

**Context.**  The calendar's left-click menu offers *Delete*, *Delete
Instance* and *Delete Instance and All Following*.  Each posted
`schedule/delete-show-instance` or `schedule/delete-show` the moment it
was clicked, with no confirmation.  The server side (ShowService::
deleteShow) marks the instance `modified_instance`, hard-deletes its
`cc_schedule` rows, deletes the `cc_show` row (cascading to days, hosts,
teaser links) when no instance is left, removes the show logos from
storage and pushes the schedule to the playout.  A wrong click was final
within seconds.

**Decision.**  Variant A, "delayed delete": nothing changes on the
server; the browser waits.  Variant B (snapshot + restore after a real
delete) was rejected: restoring hard-deleted rows, cascades, logo files
and the series end date is a day or two of work with the failure mode
pointing the wrong way (overlapping instances, half-restored plans, a
running track re-entered).  Variant A fails safe: whatever breaks before
the POST, the show is not deleted and reappears on the next refetch.

**Mechanics (`public/js/airtime/schedule/undo-delete.js`).**
`rtUndoDelete.defer(url, event, mode)` is what the three menu callbacks
in `schedule.js` now call.  It collects the affected instance ids
(`single`: the clicked one; `following`: every FC6 event of the same
show starting at or after it; `show`: every event of the show), adds
`rt-pending-delete` (display:none, `schedule-fc6.css`) to their chips,
appends a toast to `#rt-undo-toasts` (fixed, bottom centre) with the
show title, a one-second countdown from ten and an *Undo* link, and
keeps the job in a pending map.  Countdown end: the original `$.post`
with `{format: json, id}` and `scheduleRefetchEvents` on success; on
failure the chips come back and the calendar refetches.  Undo: timer
cleared, chips shown, nothing sent.  `pagehide`: every pending job goes
out as `navigator.sendBeacon` with `csrf_token` in the body (Acl_plugin
accepts the body token; same pattern as the page-layout save).  FC6
re-renders chips on its own, so `eventDidMount` (`schedule-fc6.js`)
re-applies the class for ids `isPending()`; it also puts the event
title into the chip's `data("event")` for the toast.  *Cancel Show* for
the show on air is untouched: immediate effect is the point there.

**Strings.**  Five JS strings via `LocaleController` and the three .po
files (`po2mo.py --all`); the toast substitutes `%s` by `.replace`, the
convention of `common.js` / `library.js`.

**Verification.**  Harness in the built-in browser with the served
`undo-delete.js`, `schedule-fc6.css`, jQuery and jquery.i18n and a fake
`scheduleFc6`: single hides one chip, undo restores without a POST;
show hides all three chips of the show and none of another; following
hides the clicked and the later instance, not the earlier one; after
ten seconds exactly one POST (`/schedule/delete-show`, id 1) and one
refetch; flushAll sends one beacon per pending job with
`format=json&id=4&csrf_token=…` and removes the toast.  Live: the new
script and stylesheet are served (200).

### 23.77 Brand Stage B: Product Name in Identifiers, Five-Day Bridge (2026-10-29)

**Decision.** Stage A (2026-10-03) renamed what the operator sees; stage B
renames the identifiers with a runtime binding, because the GitHub
publication (§ BACKLOG) makes them visible to other developers.  The
operator chose a bridge over a cut: the former names keep working for five
days (planned until 2026-11-03, moved forward to 2026-11-01/02 on
2026-10-29 after the live switch), then the bridge is removed (publication phase 2).

**Renamed.**  Python packages `rastatime_api`, `rastatime_playout`,
`rastatime_analyzer`, `rastatime_shared`, `rastatime_api_client`
(distributions `rastatime-*`, console scripts `rastatime-api`,
`rastatime-playout-notify`, `rastatime-analyzer`); environment prefix
`RASTATIME_` (`DEFAULT_ENV_PREFIX`, `RASTATIME_CONFIG_FILEPATH`,
`RASTATIME_LOG_*`); configuration file `config/rastatime.conf` and its
`.example`; gettext domain `rastatime` (`locale/<lang>/LC_MESSAGES/rastatime.po/.mo`,
`Locale.php`, `po2mo.py`); PHP classes `Rastatime_Auth_Adaptor_Password/Header/FreeIpa`,
`Rastatime_Model_FreeIpa`, `RastatimeFileNotFoundException` (Composer
classmap regenerated); Zend session namespace `rastatime` (every browser
session is logged out once); `public/js/wavesurfer/rastatime.js`; nssm
installers, `run_tests.ps1`, `backup-auto.ps1`, CI workflows, tests and the
operator docs.  Django app labels are the short last components
(`core`, `legacy`, ...), so the database (migrations, content types) is
untouched.  Not renamed: the upstream reference copies (`docs/upstream`,
`infra/upstream`), the upstream URL constants (`LIBRETIME_*_URL`,
`LIBRETIME_VERSION` = baseline release), the Composer package
`libretime/propel1`, history (CHANGELOG, `docs/dev/history`) and the
product name LibreTime in attribution prose.

**Bridge (2026-10-29 to 2026-11-01, removed in phase 2).**
- *Import names.*  Five stub packages `backend/shared/libretime_*`
  (shipped by `rastatime-shared`) call
  `rastatime_shared.compat.legacy_names.alias_package()`, which installs one
  meta path finder in front of `sys.meta_path` and replaces the stub in
  `sys.modules` with the real package.  The finder answers every
  `libretime_x.y` import with the already-imported `rastatime_x.y` module
  object (same object, so Django sees each model once), restores the real
  `__spec__` after `module_from_spec()`, and implements `get_code()` so
  `python -m libretime_playout` / `-m libretime_api.waitress_serve` still
  start under runpy.  Pickles and `DJANGO_SETTINGS_MODULE=libretime_api.settings.prod`
  load through the same path.
- *Environment.*  `BaseConfig` loads `LIBRETIME_*` underneath `RASTATIME_*`
  (`deep_merge_dict`, the current prefix wins); the click `--config` option
  reads both variable names; `prod.py`, `manage.py`, the playout
  `__main__`, `backup.py` and `dj_auth.py` fall back to the former name;
  `constants.php` and `conf.php` do the same and accept a `libretime.conf`
  when no `rastatime.conf` exists.
- *Commands.*  `libretime-api`, `libretime-playout-notify`,
  `libretime-analyzer` remain as second console-script entry points.
- *Live checkout.*  Until the services restart, four directory junctions
  (`backend/api/libretime_api` -> `rastatime_api`, ...) keep the former
  package paths resolvable for the running processes' lazy imports; they are
  local only (`.git/info/exclude`) and removed by the switch script.
  `find_packages(exclude=["libretime_*"])` in the four `setup.py` files keeps
  them out of the editable installs.

**Switch (operator, quiet window).**  `C:\Temp\optd\stufe_b_switch.ps1`:
back up the nssm parameters, stop PLAYOUT/WORKER/ANALYZER/API, reinstall
`rastatime-analyzer` (its EXE was locked), remove the junctions, set
`-m rastatime_api.waitress_serve`, `-m rastatime_playout`,
`rastatime-analyzer.exe`, `DJANGO_SETTINGS_MODULE=rastatime_api.settings.prod`
and `RASTATIME_CONFIG_FILEPATH=C:\rastatime\config\rastatime.conf`, drop
`libretime.conf` once identical to `rastatime.conf`, start API/ANALYZER/WORKER/PLAYOUT.
Rollback = the old parameters from the backup file (the bridge keeps them
valid).

**Live switch (2026-10-29 14:12-14:16).**  The four Python services run
with `-m rastatime_*`, `rastatime-analyzer.exe`,
`DJANGO_SETTINGS_MODULE=rastatime_api.settings.prod` and
`RASTATIME_CONFIG_FILEPATH=...\rastatime.conf`; the local path junctions
are gone and `libretime.conf` was deleted (hash-identical copy).  The
rendered `rastatime.liq`/`standby.liq` changed in comment lines only, so
Liquidsoap took its planned boundary restart and the standby needs none.
Inventory afterwards: no scheduled task, environment variable, Apache
directive or other service refers to a former name; the analyzer retry
queue is empty; the operator's probe tools in `C:\Temp\optd` were swept.

**Instrumentation (2026-10-29, second half).**  Because nothing in
production needs the bridge any more, its remaining job is to prove that:
`legacy_names.report()` logs one WARNING per process and former top-level
name (`legacy name used (stage B bridge)`) with the requesting file and
line, skipping importlib and the stub packages; `config._base.
report_legacy_env()` logs once which `LIBRETIME_*` variables are present
(names only, never values) from `config_filepath_from_env()` and
`BaseConfig.__init__`; `constants.php` writes `stage B bridge` lines to
the PHP error log (Apache `http-error-*.log`) when a former variable or
`libretime.conf` is used.  Current names stay silent (tested).  Zero hits
across the nightly cycle and a weekend are the go for phase 2.

**Phase 2 (done 2026-11-01, operator go after the log check).**  The
instrumented bridge logged no use between 2026-10-29 14:16 and
2026-11-01 09:30 (three nights with backup, janitor and the weekend;
`Select-String -Pattern "stage B bridge"` over `logs/*.log` empty, the
four service logs free of errors).  Removed: the five stub packages
`backend/shared/libretime_*`, `rastatime_shared.compat` (finder, loader,
probe), `LEGACY_ENV_PREFIX` with `report_legacy_env()` and the second
`EnvLoader` pass in `BaseConfig`, the click `--config` second envvar, the
`LIBRETIME_CONFIG_FILEPATH` / `LIBRETIME_LOG_FILEPATH` fallbacks in
`manage.py`, `settings/prod.py`, `storage/backup.py`, playout `__main__`
and `dj_auth.py`, the PHP fallbacks and `rastatime_bridge_used()` in
`constants.php` / `conf.php`, the `libretime-*` console entry points and
the `find_packages` exclusion in three `setup.py`, the `.gitignore` line
for `config/libretime.conf`, and the bridge tests (shared 45 -> 36).
`config_filepath_from_env()` now reads `RASTATIME_CONFIG_FILEPATH` only.
A process started under a former name fails at import time; a former
variable is not read.  The editable installs were refreshed so the
`libretime-*.exe` launchers are gone; `rastatime-analyzer.exe` was locked
by the running service, so the analyzer dist is re-installed when the
service is restarted (a path entry keeps the package importable until
then).  Rollback: `git revert` of the phase 2 commit + restart of the
four Python services (no migration, no nssm change).

**Verification.**  Suites green after the rename (api 195, playout 845,
unit 739 + the migration baseline moved to 0073, shared incl. four bridge
tests: translation table, same module object, finder on legacy submodule,
`-m` under both names).  Dry runs with the live nssm environment and the
former names: `manage.py check` (both names), `-m libretime_api.waitress_serve --help`,
`libretime-analyzer.exe --help`, `rastatime_worker` import; PHP login page
200 after classmap regeneration, `.mo` catalogs rebuilt (de 1475, es 1440,
fr 1439 entries).

### 23.78 Fresh-Machine Rehearsal Fixes: Stream State to the UI, Main Output Off, Restart Re-Arm (2026-11-02)

**Context.**  GitHub phase 5 installed RASTATIME on a fresh Windows 11 VM
by the letter of INSTALL (`docs/operator/INSTALL_PROBE.md`).  Besides 15
documentation fixes it produced 14 product findings; the operator gave
a Go per finding and all were built the same day.  Three of them changed
the architecture.

**Stream state reaches the UI (finding 6).**  Every rendered
`output.icecast` is now bound to `rt_stream_N` (N = the slot of
`stream_output_N`, carried as `stream_id` by `_read_stream_outputs(numbered=True)`)
and registers two callbacks: `on_connect` posts `ok`, `on_error` posts
the error text (`error.message(err)`; the record form `"#{err}"` carried
the OCaml source positions into the UI) and keeps
the stdlib retry with `restart_in(3.)`.  Both go through
`rastatime_stream_event(n, status, message)`, an `http.post` from a
detached `thread.run` to PLAYOUT's listener
`/stream-event?stream=N&status=ok|error&message=...` (new handler in
`source_switcher._EventHandler`).  `stream_status.StreamStatusReporter`
deduplicates per slot (the error callback fires every retry) and forwards
the message on a daemon thread to the legacy v1 endpoint
`api/update-liquidsoap-status` (stream_id `sN`, boot_time empty so the
legacy "older than the last save" guard never hides it); the web
application stores `cc_pref` `stream_liquidsoap_status:N`, returns it from
`get-liquidsoap-status` whenever Icecast answers but the mount is missing,
and clears all three on every save of the page.  The standby script
renders plain outputs (`status_url=None`).  Why not `output.icecast`'s
deprecated `on_error` argument: 2.4.6 wants the source method, and the
type was verified with `liquidsoap --check` before rendering.

**Main Output "Off" (finding 3).**  `output.portaudio` has no
`on_error` in 2.4.6 and `settings.clock.allow_streaming_errors` no
longer exists, so a PortAudio write error (`Output underflowed`, twice on
the VM's virtual HD Audio) is fatal for the whole engine, Icecast outputs
included; the 2026-09-14 bridge (`buffer.adaptative` + `mksafe`, §23.23)
absorbs underruns on the Liquidsoap side but not the device's own error
codes.  The Main Output picker (Settings -> Local Machine) therefore has
a permanent option **Off - stream only**, stored as `main_output_id =
"none"` (`liquidsoap_service.MAIN_OUTPUT_OFF_ID`).  `__main__` resolves it
to `local_output_enabled=False` with mode `MAIN_OUTPUT_OFF`; the render
emits no `output.portaudio` and the marker `# rastatime-main-output: none`,
which `check.php` reads so the page shows "off (stream only)" as the
active monitor.  The machine variable `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT=false`
renders the same marker.  Headless and virtual installs pick Off; the
studio keeps its Tascam monitor.

**Unplanned Liquidsoap restart re-arms the running item (finding 2).**
The restart detectors (`_maybe_reinit_by_process`, uptime fallback,
§23.27) re-sent `recording.stop`, reopened the gates and forgot the
queued-ahead successor, but kept `_playing_key` / `_current_event`: the
fresh instance sat on `silence_fallback` while the scheduler believed the
item was on air (rehearsal 02:28, ~6 min of silence after the operator's
`nssm restart` landed a few seconds after PLAYOUT's own start catch-up).
`_forget_current_after_restart()` now clears the same bookkeeping the
planned-restart path clears (`_after_liquidsoap_restart`), and because the
detector runs at the top of `refresh()`, the same pass re-arms the item
through the existing catch-up (`Catch-up: in-progress event ... entering
at +N s`).  `_on_file_start` additionally logs an unexpected exception of
its Timer thread instead of losing it to stderr.  The VM's log then
explained the "hang" after `Liquidsoap stop (deferred up to 0.5s)`: the
planned restart at the PLAYOUT start ran concurrently with the start
catch-up (Timer thread), the push landed in the dying instance, and
`_after_liquidsoap_restart` cleared the scheduler's bookkeeping but not
the engine's own mirror (`_current_uri`, `PLAYING`).  The catch-up two
minutes later called `stop()` + `play(<same file>)`, and `play()` took
the deferred-stop idempotency shortcut ("re-issue, keeping current
track") without pushing.  `LiquidsoapPlayoutEngine.forget_playback_state()`
now drops that mirror on both restart paths (planned and detected), and
`_schedule_refresh_soon()` re-arms the running item one second after a
planned restart instead of at the next 120-s poll; for an UNPLANNED
restart the first `/stream-event ok` of a reconnected output calls
`request_refresh_soon()` (coalesced, 2 s), so the detection no longer waits
for the poll (studio probe 12:10: 68 s of silence before this).  The Settings ->
Streams page re-populates its sub-forms from the posted values after a
refused save (`isValid()` cannot map the flat `sN_data[field]` keys onto
`elementsBelongTo`, so the fields came back empty and looked deleted).

**Off-air mark after a gate switch (studio finding 12:15).**  The bus-arm
transition `bus_arm_scheduled` marked off-air at once when `scheduled_q`
was not ready; PLAYOUT closes the previous arm's gate a few ms before it
pushes the next track (webstream -> file), so the mark overtook the
track's title and listeners saw the off-air text for a whole track.  The
check now repeats 0.5 s later (`thread.run(delay=0.5)`) and marks the
silence arm itself (`offair_mark()`) only if the queue is still empty.

**Smaller changes.**  `restart_liquidsoap_service` asks `nssm status`
first and logs INFO for a service that is not registered yet (fresh
install between INSTALL 9d and 9h) instead of three ERROR lines.  A render
without DJ harbor registers `rastatime.source_events` answering `none`;
`_probe_source_events` distinguishes on / none / absent and the
reconciler logs once at INFO.  `stereo()` replaces the deprecated
`audio_to_stereo`; the template no longer registers `flush_and_skip`
(the stdlib's `telnet.liq` does it on the underlying `request.dynamic`).
Settings -> Streams validates enabled streams (mount, port, source
password) and answers `valid` as a real boolean.  `conf.php` creates
`storage.path`.  `install-api.ps1` defaults to 127.0.0.1,
`install-icecast.ps1` refuses a missing or `CHANGEME` `icecast.xml`, all
installers poll up to 30 s for Running, `status.ps1` lists STANDBY, shows
service and child-process uptime with a restart warning, the age of each
log tail, reads UTF-8 and marks WORKER optional; `bootstrap.ps1` runs
`httpd -t` and checks the eight PHP extensions.

**Verification.**  playout suite 863 passed (new
`test_rehearsal_fixes_2026_11.py`: callbacks, Off marker, probe `none`,
`/stream-event`, reporter dedup, restart re-arm, engine mirror reset,
Timer-thread logging;
service probe tests), ruff clean, two rendered scripts (`harbor + line-in
+ webstream`, `no harbor + Off`) type-check with `liquidsoap --check`
2.4.6, `php -l` on six files, `status.ps1` and `bootstrap.ps1` run on the
studio machine.  Rollback: `git revert` of the commit + PLAYOUT restart;
no migration, no nssm change.

### 23.79 Publishing, Stage 1: Editorial Team, Episode Data, Participants (2026-11-03)

**Why.**  The operator publishes every show on cba.media (the Austrian
community-radio archive) by hand and reports the people involved in the
programme once a year.  Stage 1 of the CBA publishing plan (BACKLOG "CBA-
Anbindung", operator go 2026-11-03) stores what a published episode and
the yearly count need; nothing is uploaded yet.  Stage 2 adds the upload
(RASTATIME-WORKER as job runner, CBA credentials under Settings), stage 3
the automatic upload after the recording import (§23.66).

**Model (legacy migration 0074, target 74).**  Four tables, raw SQL in
the legacy frontend (no Propel classes), every reader tolerates their
absence (`PublishingService::tablesReady()`):
`cc_editor_profile` (name, optional email, optional `subjs_id` -> cc_subjs
SET NULL, active), `cc_show_editor_profile` (N:M, both CASCADE),
`cc_show_publishing` (one row per show, created on the first save:
participants 0-999, CBA series id, licence key, CBA category id, up to
three language codes, tags, default teaser, contains_copyright) and
`cc_episode` (one row per instance, CASCADE with the instance: title,
teaser, image path relative to the storage root, image licence and
caption, participants override).  The episode description is the
existing `cc_show_instances.description` ("Instance Description").
Licence keys are those of the CBA zipupload (`copyright`, `cc by-nc-nd`
... `pd`).

**Show form.**  `Application_Form_AddShowPublishing` is a sixth subform
(`ShowFormService::createShowForms()['publishing']`), rendered as section
"Publishing" between Who and Style, not in Edit Instance (the section
is show-level).  The editorial-team boxes travel as a separate
`editorProfiles` parameter like the hosts (a multi-checkbox collapses in
the controller's flat name/value list).  `validateShowForms()` checks the
section only when its fields came along, `ScheduleController::
savePublishing()` stores it after `addUpdateShow()`; a failure there is
logged and does not undo the show save.

**Episode dialog.**  Calendar context menu "Episode..." (CalendarService
`addEpisodeItem`, past and future instances, not legacy rebroadcasts,
admins / PMs / hosts of the show) -> `schedule/episode-dialog` (JSON,
view `episode-dialog.phtml` with inline script, dialog built by
`buildEpisodeDialog` in schedule.js).  Writes are POST + CSRF + role
check (`episodeMutationAllowed`): `episode-save`,
`episode-image-upload` (JPG/PNG by finfo MIME, at most 10 MiB, stored as
`<storage root>/imported/episode-images/<instance>/<stamp>-<rand>.<ext>`,
the previous file is deleted), `episode-image-delete`; `episode-image`
serves the file for the preview.  Episode images sit in the media mirror
of the backup.  Future instances that the calendar recreates after a
change of the repeat pattern lose their episode row (CASCADE) - the
manual tells operators to enter episode data close to the broadcast.

**Pages.**  `PublishingController` (ACL resource `publishing`, Program
Managers and Admins): Settings -> Editorial Team (`editors`, classic
POST + redirect, CSRF by the Acl plugin) and Analytics -> Participants
(`participants`, `participants-csv`).  The overview counts instances of
the year in station time that ended, are not deleted
(`modified_instance`) and are no legacy rebroadcast; per show the show
value, the number of episode overrides and the sum of the effective
values (participations); totals: shows, episodes, sum of the show
values, participations, distinct profiles of the aired shows, shows
without a value.  "Repeat of show" shows (§23.65) carry a tag.

**Verification.**  `C:/Temp/optd/publishing_probe.php <admin> <test show>
[--write]`: show form renders the section (order Who < Publishing <
Style, nine help icons, absent in Edit Instance), validation, context
menu entry, episode dialog (editable and read-only), both pages; with
`--write` profile / show settings / episode / image round trip on the
test show, everything removed again.  API suite 195 passed (test
database migrated through 0074).  Unauthenticated curl on the new routes
302 to the login.  Rollback: `git revert`; the four tables stay unused
(or `DROP TABLE cc_episode, cc_show_publishing, cc_show_editor_profile,
cc_editor_profile` and schema_version 73).

### 23.80 Archiving, Stage 2: CBA Accounts, "Archive Online" by Hand, the Worker as Job Runner (2026-11-03)

**Renamed.**  The operator renamed the feature of §23.79 "Archiving"
("Publish" is My Podcast's word): UI section, menu texts, manual chapter
`ARCHIVING.md`, and in the code `Application_Service_ArchivingService`,
`Application_Form_AddShowArchiving`, `ArchivingController` (routes
`archiving/*`, ACL resource `archiving`), table `cc_show_archiving`
(migration 0075 renames `cc_show_publishing`).

**CBA answer (2026-11-03).**  Upload = `POST cba.media/wp-json/cba/v1/
zipupload`, HTTP Basic with the CBA user name and a WordPress application
password; every show is archived under its own CBA user.  Required meta:
title, content, languages (CBA list, max. 3), production_date (past),
category_id; status defaults to private, licence to CC BY - so RASTATIME
requires a licence.  No endpoint changes or deletes a post.

**Model (migration 0075).**  `cc_cba_account` (label, user name,
application password - write-only in the UI, admins only; never returned
by `accounts()`), `cc_show_archiving.cba_account_id / cba_status`,
`cc_episode.production_date / no_archive / cba_post_id / cba_archived_at`
(caption widened to 500), `cc_cba_upload` (one row per job: status queued
| running | done | failed | unclear | cancelled, attempts,
next_attempt_at, give_up_at = +24 h, last_error, bytes_total/sent, a
partial unique index allows one open job per instance), `cc_pref
cba_upload_kbit` (4000).

**Legacy.**  Settings → CBA Accounts (`archiving/accounts`: save, delete,
test = `GET wp/v2/users/me?context=edit` with the stored credentials by
curl, role check; upload limit).  The Archiving section gains the
account, the visibility, the topic as a list (from `cc_pref
cba_categories_json`, else the number field) and the licence matrix as an
HTML tooltip (`data-rt-tip-html`, bound in add-show.js and the dialog);
the licence list is the specification's (no `cc by-sa`, `cc sampling+`
added).  The Episode dialog gains production date, "do not archive" and
the "Online archive" block: state (polled every 5 s while a job is open),
`precheck()` reasons, "Archive online..." with the audio choice
(recording or a library MP3/OGG/Opus, `archiveFileSearch`), "Link
existing post" (`linkPost`, number or `?p=` address); actions
`episode-archive`, `episode-archive-link` (admins / PMs, POST + CSRF),
`episode-archive-state`, `episode-archive-files`.  Edit Instance no
longer carries the instance description (the dialog is the only place);
`ShowService::editRepeatingShowInstance` keeps the stored text and moves
the episode row and the jobs to the new instance (`moveEpisode`) - Edit
Instance creates a new instance, the stage 1 data stayed on the hidden
original before.

**Worker.**  RASTATIME-WORKER stops being a placeholder (`__main__`):
Django setup with the service's settings (retried every 60 s, tables
checked), `recover_interrupted()` at start (running + no byte sent →
queued, else unclear), every 15 s `refresh_categories()` (daily) and
`run_once()` until no job is due.  `archive_jobs` reads with raw SQL,
`cba.build_meta()` checks and builds the meta (title show + date,
content = episode or show description as HTML paragraphs, teaser
fallback, production date = broadcast day, broadcast date = instance
start in station time, editors from the profiles, image fields only with
an image), `cba.write_body()` writes the ZIP (`audio.<ext>`,
`image.<ext>`, stored) as its own file and copies it into the multipart
body temp file (written straight into the body, `zipfile` keeps absolute
positions - PHP's ZipArchive on cba.media refused that, fixed 2026-11-03),
`ThrottledReader` streams it with Content-Length at the upload limit and
reports progress every 5 s.  Outcome: success → post id on the episode;
connection refused / connect timeout / 429 / 503 → retry after 2, 5, 15,
30, 60, 120, 240 min until give_up_at; 4xx and `success:false` → failed;
5xx, read timeout, connection lost after the first byte → unclear (never
retried automatically: the post may exist and the API cannot remove a
duplicate).  Nothing is logged of the password.

**Verification.**  `tests/unit/worker/test_cba_upload.py` (meta, missing
items, body + ZIP, throttle with a fake clock, classification, upload
outcomes with fake sessions, end-to-end against a local HTTP server:
Content-Length, Basic auth, parts) - worker suite 123 passed.
`C:/Temp/optd/archive_worker_probe.py 534`: the job paths on the live
database with a stand-in session (done, duplicate refused, retry later,
give up, no text, interrupted jobs), state restored.
`C:/Temp/optd/archiving_probe.php 1 534 --write`: 75 checks incl.
accounts (password never rendered or returned), precheck, queue, one open
job, link / unlink, Edit Instance without the description.  Live with the
CBA: accepted 2026-11-03 by the operator - three test episodes archived by
hand (private and public, one post each); on the way the account page lost
its messages (the legacy session is closed before the controller runs:
redirects carry a fixed code now), the role check knew `stationmanager`
only (cba.media says `station_manager`) and the ZIP fix above.  Rollback:
stop RASTATIME-WORKER (uploads pause), `git revert`; the tables stay.

### 23.81 Archiving, Stage 3: Archive Automatically (2026-11-03)

**Decision (operator go 2026-11-03).**  The rules agreed before stage 2
(BACKLOG), plus three answers: (A) a replacement programme that ran
instead of a live show is not recognised - RASTATIME keeps no history of
the on-air source per instance, and building one in the playout was
deferred (the switch is per show and off by default; "only for shows that
run reliably"); (B) the waiting time is one station setting next to the
upload limit; (C) failed, unclear and given-up automatic uploads appear as
a dashboard warning.

**Model (migration 0076).**  `cc_show_archiving.auto_archive` (the
switch) and `auto_since` (UTC like `cc_show_instances.ends`; set when the
switch goes on, kept while it stays on, cleared when it goes off),
`cc_cba_upload.status` + `skipped`, `cc_pref cba_auto_delay_min` (30).

**Worker (`archive_auto`).**  Every 300 s, before the job loop:
`candidates()` = instances of shows with the switch on that ended after
`auto_since` and at least the waiting time ago, not hidden (modified),
no rebroadcast, no "repeat of" show, no "do not archive", no post and
**no job of any kind** - an upload started by hand keeps the automatic
run out, and every instance is decided at most once.  Per candidate:
the recording (`si.file_id`, imported, at least half of the slot), then
`cba.build_meta()` on `load_episode()`.  Nothing missing → a job with
trigger `auto` (the unique index catches a parallel manual job); still
missing 24 h after it was due → a `skipped` row with the reasons; else it
waits (logged once per process).  The job runner of §23.80 uploads it
unchanged.  `refresh_warning()` writes `PreflightWarning` rows of type
`archive_failed` directly through the Django model (the worker has the
API's settings; no playout restart): automatic jobs failed / unclear /
skipped in the last 7 days whose episode has no post and no later job,
at most 10, rewritten only when the set of job ids changed; the dashboard
banner (`common.js`) names the show and the reason and points to
Episode... .

**Legacy.**  Archiving section: "Archive automatically" with "on since"
(station time); validation requires account, topic, language and licence
when it is ticked; `saveShow()` keeps `auto_since` in the upsert (`CASE`
on the old row).  A description is not required there (an episode may
bring its own); a note below the switch says so while the switch is on and
the show's description is empty (`syncArchiveDescriptionHint()` in
`add-show.js`, added after the acceptance, where the first episode waited
for exactly that).  Settings → CBA Accounts: waiting time (0-1440 min).
Episode dialog: one line from `autoState()` (off / archived / job /
never / excluded / before / scheduled with the due time / waiting with
the give-up time and a short-recording note) and the state `skipped`.

**Verification.**  `tests/unit/worker/test_archive_auto.py` (recording
rules, decide, warning rows, delay clamp) - worker suite 135, unit suite
786 passed.  `C:/Temp/optd/archive_auto_probe.py` on the live database in
one rolled-back transaction: candidate selection, queue with the
recording, wait and skip by time, no second decision, warning written /
unchanged / cleared by a linked post, nothing left afterwards.
`C:/Temp/optd/archive_auto_ui_probe.php 1 534 <instance> --write`: form,
validation, `autoState()` cases, `auto_since` set / kept / cleared,
waiting time stored and clamped, restored.  The stage 1/2 probe (75
checks) still passes.  Live: accepted 2026-11-03 by the operator - a test
show with the switch, a recording and a waiting time of 5 min; the episode
first waited with its reason (no description on the episode or the show),
the next scan after the description was added queued it (trigger `auto`)
and the job runner archived it publicly in one attempt.  Rollback: untick
the switch (nothing new is queued) or stop RASTATIME-WORKER; `git revert`;
the columns stay.

### 23.82 Archiving: Finishing Touches after the Acceptance (2026-11-03)

**Operator wishes after stage 3**, no migration.

- **One settings page.**  `archiving/settings` replaces the menu entries
  "Editorial Team" (`archiving/editors`) and "CBA Accounts"
  (`archiving/accounts`): the view `settings.phtml` renders `editors.phtml`
  and, for admins (`isUserType(A)`), `accounts.phtml` as sections.  The
  forms still post to `editors` / `accounts`, so the ACL keeps the split
  (privilege `settings` and `editors` for program managers, `accounts`
  admins only); both redirect back with a `?done=` code (account forms
  with `#cba-accounts`) or render the page through `renderSettings()`
  with their state (`teamForm` / `accountForm`: a failed form, the
  connection test).  A GET on the old routes redirects to the page.
- **One team per show.**  The profiles of §23.79 are editorial *teams*
  now; the show form offers them as a dropdown (`- none -` first) instead
  of a multi-checkbox.  `cc_show_editor_profile` stays a link table (no
  migration; no show had more than one); `saveShow()` takes the scalar
  through its `(array)` cast, the controller reads it from the form data
  (the separate `editorProfiles` parameter only from a page loaded
  earlier).  The worker still joins all linked names as `editors`.
- **Description fallback.**  `cba.build_meta()`: episode description,
  else the show's, else the **show name** - the CBA needs a text, and the
  first automatic episode of the acceptance waited for one.  The legacy
  precheck no longer lists a missing description; the dialog shows the
  show name as the placeholder; the note of §23.81 below the switch now
  explains the fallback.
- **Wording.**  Context menu "Episode..." → "Archive Online" (key
  `episode` unchanged, icon `icon-archive-online`, a cloud with an
  arrow), dialog button "Archive online now", a tooltip on "Link existing
  post", "Contains copyrighted music" without "(AKM)"; the Archiving
  section of the show form starts collapsed (`collapseAddShowSections`,
  opened by `showErrorSections` on an error).

**Verification.**  Worker suite 136 (new: show-name fallback), unit
suite 787.  CLI probes: `C:/Temp/optd/archive_settings_probe.php` (the
action as admin and as program manager: sections, form targets, `done`
messages in four languages), `archive_team_probe.php` (dropdown value,
`- none -`, restore), `archiving_probe.php` (stages 1 and 2),
`archive_auto_ui_probe.php`, `archive_auto_probe.py`; JS parsed in the
browser.  Rollback: `git revert` (legacy live at once; worker restart for
the fallback).

### 23.83 Yearly Report: Programme Minutes of Own Productions (2026-11-03)

**Why.**  Community stations report to the authorities how many minutes
of their own programme they broadcast per year; the operator wanted that
figure prepared, next to the participants overview of the archiving
module (§23.79 ff.), on one page with one year selector.

**Model.**  `cc_show.own_production BOOLEAN NOT NULL DEFAULT FALSE`
(migration 0077), a checkbox in the "What" section of the show form
(`AddShowWhat`, `ShowFormService::populateFormWhat`,
`ShowService::setCcShow` raw SQL), carried by show templates
(`ShowTemplateService::FIELDS_TO_CAPTURE`, add-show.js apply) and by
Import/Export (column `own_production`).  Propel is not regenerated; the
readers use `to_jsonb(cc_show) ->> 'own_production'`, which is NULL until
the migration ran, so form, export and report work before and after it
(`Application_Service_YearlyReportService::columnReady()` only gates the
write and the warning on the page).

**Report.**  `YearlyReportService::minutesReport($year)` counts, like the
participants report, the instances that aired in the year in station
time (`modified_instance = FALSE`, `rebroadcast = 0`, `starts` in the
year, `ends <= now`) with their scheduled duration (`ends - starts`),
rounded to minutes per show (`ROUND(SUM(secs) / 60)`) and per month
(`EXTRACT(MONTH FROM starts AT TIME ZONE 'UTC' AT TIME ZONE <station tz>)`).
Shows with `repeat_of_show_id` (§23.65) are reported as repeats; the
totals carry first broadcasts, repeats, their sum, and the minutes of
unflagged shows for reference.  `YearlyreportController` (ACL resource
`yearlyreport`, Program Managers and Admins; navigation entry "Yearly
Report" replaces "Participants", whose page stays reachable for the
"shows without a value" filter) renders both reports and the CSV
`minutes-csv` (per show, totals, per month; UTF-8 BOM).

**Verification.**  `C:/Temp/optd/yearly_probe.php <year>` (service,
view render, What form); route check `curl -I /yearlyreport`.

### 23.84 Alerts, Stage 1: Dead Air, Services, Pre-flight by E-mail and Telegram (2026-11-03)

**Why.**  Dead air that nobody notices is the most expensive failure of
a 24/7 station; the operator asked for push messages (go 2026-11-03,
stage 1 = SMTP mail and Telegram; Signal, WhatsApp and SMS stay in the
BACKLOG).  PHP's `mail()` cannot authenticate on Windows, so the alerts
have their own SMTP client.

**Shared core** (`rastatime_shared.alerts`, standard library only):
`AlertSettings` from the `cc_pref` keys `alerts_*` (`settings_from_entries`,
defaults in `DEFAULTS`), the senders `send_mail` (smtplib, STARTTLS /
SSL / none, optional login) and `send_telegram` (Bot API `sendMessage`
per chat id, urllib), and `AlertManager`: `raise_alert(key, title,
detail)` sends once per open alert (and retries on the next `tick()`
when no channel took it), `clear_alert` sends the all-clear only when the
raise went out, `tick()` repeats open alerts every `repeat_minutes`,
`suppress(seconds)` holds raises (clears still go) around planned
restarts, `RATE_LIMIT_PER_HOUR` = 20 per channel.  Messages: `[Station]
ALERT|STILL OPEN|OK|TEST: title`, time, detail, "Reported by".

**Playout** (`rastatime_playout.alerts.PlayoutAlerts`, thread, 60 s):
dead air from `blank.detect(id="dead_air", max_blank=<alerts_dead_air_seconds>,
min_noise=2., threshold=-50., track_sensitive=false)` on the bus in
rastatime.liq (`${ALERT_BLANK_BLOCK}`, rendered by
`liquidsoap_config._render_alert_blank_block`; `on_blank` / `on_noise`
post `/audio-event?state=blank|noise` to the listener, 127.0.0.1:8770);
services (API `/api/v2/version`, Apache `/login`, Icecast
`status-json.xsl` over HTTP, Analyzer and Worker via `sc query`, two
misses raise, one hit clears); pre-flight warnings (`/api/v2/preflight/
warnings`, one alert per `warning_type`, cleared when the type is gone).
`/alert-test?channel=mail|telegram` (POST) sends a test with the stored
settings.  The scheduler's `_perform_planned_restart` calls
`suppress(180)`.  The dead-air threshold is part of the settings
fingerprint, so a change re-renders and restarts in a quiet moment.
Settings are re-read every 30 s (Django ORM, `Preference.site`).

**API** (`rastatime_api.core.alert_watchdog.PlayoutWatchdog`, started by
`waitress_serve.serve()` only; `RASTATIME_ALERT_WATCHDOG=0` disables): the
playout cannot report its own death, so the API checks `/source-state`
of the listener or `sc query RASTATIME-PLAYOUT` once a minute.

**Legacy** (`AlertsController`, `Application_Service_AlertService`,
`alerts/settings.phtml`, ACL resource `alerts` = admins, navigation
Settings -> Alerts): validation (port, addresses, chat ids, 5-3600 s,
0-1440 min), secrets write-only (empty field keeps the stored value),
test buttons POST `alerts/test` which calls the playout listener.
`Application_Model_Preference::getAlertSetting / setAlertSetting` are
limited to the `alerts_` prefix.

**Tests.**  `backend/shared/tests/alerts_test.py` (13: settings, state
machine, rate limit, suppression, senders), `backend/playout/tests/
test_alerts_playout.py` (10: monitor, listener, render),
`backend/api/rastatime_api/tests/test_alert_watchdog.py` (5).
Probe `C:/Temp/optd/alerts_probe.php` (service, view).  Rollback: `git
revert`; the Liquidsoap block disappears with the next render.

### 23.85 Autoloading per Episode: "Edit Instance" Overrides the Show (2026-11-03)

**Why.**  A special episode of a series (a themed night, a guest mix)
needs another autoloading playlist, or none, without touching the show;
"Edit Instance" used to disable the whole section.  Operator go
2026-11-03 with the rule "only before the fill".

**Model.**  `cc_show_instances.autoplaylist_override` (default FALSE),
`autoplaylist_id` (NULL = no autoloading playlist), `autoplaylist_repeat`,
`intro_playlist_id` / `outro_playlist_id` (NULL = station default), all
by migration 0078 with `ON DELETE SET NULL` to `cc_playlist`.  Propel is
not regenerated: `AutoPlaylistManager::instanceOverride()` reads the row
through `to_jsonb(cc_show_instances)` (keys missing before the
migration), `saveInstanceOverride()` writes raw SQL and is a no-op until
`instanceColumnsReady()`.

**Build.**  `_upcomingAutoPlaylistShows()` is one SQL query: instances of
the next hour, not built, `CASE WHEN override THEN autoplaylist_id IS NOT
NULL ELSE show.has_autoplaylist END`, loaded with `findPks`.
`effectiveAutoloading(instanceId)` resolves the playlist, repeat, intro
and outro either from the override (intro / outro NULL -> station
default) or from the show, exactly as before; `buildAutoPlaylist` uses
it, `fillInstance` is unchanged.  "Repeat of show" (§23.65) is not
affected.

**Form.**  `AddShowAutoPlaylist` carries the checkbox
`add_show_autoplaylist_inherit` (ticked = follow the show); the view
renders it only when the form attribute `rtInstanceEdit` is set, which
`ShowFormService::populateInstanceFormAutoPlaylist` does instead of the
former `disable()`: show values, overlaid by the instance's own when it
has any, "Repeat of show" disabled (show-level).  A filled instance
(`autoplaylist_built`) gets `rtInstanceBuilt`: a note and a disabled
section.  add-show.js greys the fields while the checkbox is ticked.
`ShowService::editRepeatingShowInstance` calls `saveInstanceOverride`
inside its transaction; inherit = `autoplaylist_override FALSE`, else the
fields (has_autoplaylist off -> `autoplaylist_id NULL`).  Zend's
checkbox posts the hidden `0` and the ticked `1`; the controller's
serializeArray loop keeps the last value.

**Verification.**  `C:/Temp/optd/instance_autoloading_probe.php`
(override read, effective resolution, upcoming query identical to the
former Propel filter while nobody overrides, instance form with the
block, show form without it, save no-op before the migration).

### 23.86 Archive Status: Uploads, What Lies Ahead, Problems, History (2026-11-04)

**Why.**  Without an overview a failing automatic archiving was noticed
by chance (the banner of §23.81 only lists automatic failures, the
dialog one episode).  Operator go 2026-11-04: one page under Analytics,
cancel only for waiting uploads.  No migration, no service restart.

**Page.**  `archiving/status` (ACL resource `archiving`, privileges
`status`, `status-data`, `status-op`, `status-csv` for program managers;
admins have the whole resource), menu Analytics -> Archive Status.
`ArchivingService`:

- `openJobs()` - `queued` and `running`, the running one first;
- `plannedEpisodes(7)` - the rules of `archive_auto.candidates()` read
  from the other end: shows with `auto_archive`, instances from "due +
  24 h not yet passed" to "starts within 7 days", no post, no job, no
  rebroadcast, no repeat show.  States `upcoming` / `scheduled` (before
  the due time; the reasons are what the show lacks, `showProblems()`,
  split out of `precheck()`), `due` / `waiting` (after it: `precheck()`
  plus the short-recording check of `autoState()`), `excluded`
  (`no_archive`).  Nothing is written; the worker decides as before;
- `problemJobs(30)` - the newest job of an instance is `failed`,
  `unclear` or `skipped`, finished within 30 days, the episode has no
  post (manual and automatic, unlike the banner);
- `jobHistory(year, month, status, trigger, show, limit)` - newest
  first, `created_at` in station time; the page shows 500, the CSV all.

**Actions** (`status-op`, POST with the CSRF token the Acl plugin checks;
the filter travels in a `back` field and the redirect keeps it):

- **Cancel** - `UPDATE ... SET status = 'cancelled' WHERE id = ? AND
  status = 'queued'`.  The worker claims with `FOR UPDATE SKIP LOCKED`:
  either it took the row first (it is `running`, nothing changes, the
  page says so) or it never sees it.  A running upload is never touched.
  The automatic run leaves an instance with any job alone, so a
  cancelled automatic episode stays cancelled.
- **Archive again** - `retryJob()`: only `failed`, `unclear`, `skipped`,
  `cancelled`; a new manual job through `enqueueUpload()` (pre-check,
  one open job per instance) with the same file, the recording when it
  is gone.  The page asks first after `unclear` (the post may exist).
- **Link post** - `linkPost()` on the job's instance.

**Live part.**  The page polls `status-data` (5 s while uploads are open,
else 30 s): the percent is updated in place; when the signature
`id:status:attempts` of the open jobs changes the page reloads (not while
a filter field has the focus).  The banner line of `archive_failed`
links to the page for program managers and admins (`userType`).

**Wording.**  The editorial teams of §23.82 are called **Producers** in
the UI (DE Produzenten) - most shows are one person.  Table
`cc_editor_profile`, routes and the CBA field `editors` stay.  The
yearly report and the participants page count no teams any more
(`participantsReport()` without the total).

**Verification.**  `C:/Temp/optd/archive_status_probe.php` (page, JSON,
CSV in four languages; `--write`: a waiting test job due tomorrow is
cancelled, "again" refused by the pre-check, link and unlink, nothing
left), `archive_status_states.php` (inside a rolled-back transaction:
upcoming / scheduled / waiting / excluded, a failed job moves the episode
from "ahead" to "problems", a newer job or a linked post clears it),
`archive_producer_label.php`; JS parsed in the browser; live page
checked as admin.  Rollback: `git revert` (legacy live at once).

### 23.87 Operator Cosmetics: Analytics Split, People in "What", Archiving in Edit Instance, Alert Channels (2026-11-04)

Operator list of 2026-11-04 after the acceptance of §23.79-§23.86; the
open points decided with the recommended options.

**Analytics.**  The "Yearly Report" of §23.83 is split into two menu
entries: **People Involved** (`archiving/participants`, ACL privilege
`participants` of resource `archiving`, the page that existed for the
"shows without a value" filter) and **Programme Minutes**
(`yearlyreport/index`, only the minutes part).  No route changed, the
CSVs stay.

**People involved = own productions.**  The show field moved from the
Archiving subform to `Application_Form_AddShowWhat`, right below
`add_show_own_production`, label "Number of involved people", shown by
`add-show.js` `syncOwnProduction()` while the box is ticked (or while the
field carries a validation error).  Validation is a Zend `Regex`
`^\d{1,3}$` on the element.  Storage stays
`cc_show_archiving.participants`, written by the new
`ArchivingService::saveParticipants()` (upsert of that column only);
`saveShow()` no longer touches it.  A cleared tick keeps the value -
`participantsReport()` filters `WHERE s.own_production` (every show while
migration 0077 is missing), so it simply stops counting.  Both rows of
What use `form/add-show-tip-row.phtml`: label, help icon from the
element's description, the field.

**Archiving in Edit Instance.**  The section is rendered for an
instance too, populated with the show's values and disabled
(`AddShowArchiving::disable()` sets `$readOnly`, the view shows a note
pointing to Archive Online).  Disabled fields are not posted, so
`ArchivingService::sectionPosted()` - "did `add_show_cba_status` come
along" - replaces the old check on `add_show_participants` (which What
now posts in Edit Instance as a read-only field).  The instance action
never calls `saveArchiving()`; its failure path re-populates and
disables the section too.  CSS: the archiving labels are not floated
any more (narrow selects slid up beside the label and touched its help
icon).

**Alert channels.**  `cc_pref` keys `alerts_mail_enabled` and
`alerts_telegram_enabled` replace the master switch in the UI.
`rastatime_shared.alerts.settings_from_entries()`: a key never saved
(empty) follows `alerts_enabled`, so settings from §23.84 keep working;
`AlertSettings.enabled` = any channel on (the service/pre-flight checks
run only then), `mail_active` / `telegram_active` = switch and set up,
`_send()` uses them; the test message ignores the switches.  The legacy
save writes `alerts_enabled` = any channel on for services still running
the older code, refuses a switched-on channel that cannot send, and
`load()` derives the switches for the form from the master switch and
the channel's data until the first save.  The per-channel behaviour
needs a PLAYOUT and API restart.

**Verification.**  `C:/Temp/optd/show_form_cosmetics_probe.php` (What
rows, Archiving without the field, Edit Instance read-only with the show
values, validation 0-999; EN/DE/FR), `participants_save_probe.php`
(rolled back: save paths, own productions only, value kept),
`alerts_switch_probe.php` (rolled back: stored switches, refusals),
`backend/shared/tests/alerts_test.py::test_channel_switches_2026_11_04`;
live as admin: form (gaps measured), Edit Instance route, both
Analytics pages, Alerts page.  Rollback: `git revert` (legacy live at
once; the Python part after the restart).

### 23.88 Per-Webstream Clock-Bridge Buffer (2026-11-05)

**Why.** The operator takes the hourly 5-minute BBC World Service
bulletin live and heard the presenter ~8 s after the entry.  Measured
on the 07:00 slot of 2026-11-05 (BBC direct + own Icecast recorded in
parallel, cross-correlated on a wall-clock axis, probe
`C:/Temp/optd/wslat/`): our output lags the BBC server by 13.8 s.
Composition: the server's connect burst (3.6 s, sits in the
`input.http` generator and plays out first) + the clock bridge, which
nobody consumes before the gate opens and which therefore fills up to
`max` (10 s) during the 10 s prepare lead.  `max_buffer` of
`input.http` is NOT a lever (10 vs 1 s: same delay; the generator
throttles the reader, it never drops).  A test process with `mksafe`
pulling the bridge showed 8.8 s (bridge held at `buffer` = 5 s), which
is why the first estimate was wrong.  Delay = buffered audio = reserve
against dropouts; every second gained is a second of reserve lost.

**What.** Two nullable columns on `cc_webstream` (migration 0079):
`bridge_seconds` (fill before output, keep ~1 s below max) and
`bridge_max_seconds` (fill level at the gate = added delay).  NULL =
the template defaults `DEFAULT_WEBSTREAM_BRIDGE_SECONDS` 5 /
`DEFAULT_WEBSTREAM_BRIDGE_MAX_SECONDS` 10.

- Legacy: webstream dialog fields **Buffer (s)** / **Buffer max (s)**
  (number inputs, `p.description` → help-icon tooltips via
  `$.rtDescriptionTooltips(..., {only: ["bridge", "bridgemax"]})` in
  `spl.js` `mod.init`), controller clamps 0.5–30 / 1–60 and rejects
  bridge > max (`#bridge-error`), `Webstream::save` writes the columns
  with raw SQL and `getBridgeForId` reads them, both tolerating the
  columns' absence (warning) so the live UI works before the migration.
  Import/Export `webstreams.csv` carries both columns.
- API: `Webstream.bridge_seconds` / `bridge_max_seconds`
  (`FloatField(null=True)`), serializer `__all__`.
- Playout: `WebStreamEvent.bridge_seconds` / `bridge_max_seconds` from
  the schedule payload; `engine.webstream_start(uri, gain_db,
  bridge_seconds, bridge_max_seconds)` at both call sites (prepare at
  T-10 s and the direct start); the same-stream hand-over keeps the
  source only when the bridge values match too.
  `LiquidsoapPlayoutEngine.webstream_start` resolves None to the
  defaults, clamps max ≥ bridge and sends
  `var.set webstream.bridge = <s>` / `var.set webstream.bridge_max = <s>`
  before `webstream.start` (`LiquidsoapTelnetClient.webstream_set_bridge`).
- Template: `webstream_bridge = interactive.float("webstream.bridge",
  5.0)`, `webstream_bridge_max = interactive.float("webstream.bridge_max",
  10.0)`; `webstream_start()` reads both, `bm = if bm < bb then bb else
  bm end`, and builds `buffer(id="webstream_bridge_#{n}", buffer=bb,
  max=bm, s)`.  Verified with `liquidsoap --check` on a patched copy of
  the live script.

**Numbers for the BBC slot** (delay = 3.6 s + max): max 10 → 13.6 s,
bulletin +8.5 s after the gate, exit cuts ~3 s; max 5 → 8.6 s, +3.5 s;
max 3 → 6.6 s, +1.5 s, row 5:02 ends in the pause after the bulletin;
max 2 → 5.6 s, +0.5 s.  Recommendation 2/3 with row 5:02; DJ streams
keep the defaults (10 s reserve).  Not built: `self_sync=true` (drops
the burst via the bridge overrun, 1.6 s measured, new path on the
Windows build) and `max_buffer` as a setting (no effect).

**Rollout.** Migration 0079 (operator backup + quiet window), restart
API → PLAYOUT (renders rastatime.liq) → LIQUIDSOAP; legacy live at once.
Rollback: `git revert`; the columns may stay.

### 23.89 Restart Detection on Telnet Reconnect, Adopting the Running Request, Clock Sanity in PLAY (2026-11-05)

**Incident (11:00 bbc-test show).** PLAYOUT was restarted at 10:29:23
(migration 0079 rollout); it re-rendered rastatime.liq and performed its
planned Liquidsoap restart at 10:29:29-34 with a correct catch-up.  At
10:30:05 the operator restarted LIQUIDSOAP by hand as well.  The
process-table detector runs on the ~2-minute poll and noticed the fresh
instance only at 10:31:29; in between (10:30:09) the queue-ahead for
'Transatlantic Love Affair' had landed in the fresh, empty queue and
played at once.  The detector then assumed "the fresh instance plays
nothing" (`_forget_current_after_restart`, the 2026-11-02 silence fix)
and re-armed the same track as a catch-up at +75 s - `play()` pushes,
so the copy queued BEHIND the playing one and played from 10:35:59.
From there the file chain ran 4:27 late; every PLAY found "more audio
left than the predecessor can have" and took the no-skip branch ("the
queue is on the successor").  At 11:00:00 'World News' of the previous
show kept playing, the three jingles queued behind it, the clock-driven
webstream gate opened at 11:01:05 and `webstream_start`'s queue clear
dropped them.

**Fix (three guards, `playout_scheduler.py`, `liquidsoap_engine.py`,
`liquidsoap_telnet.py`).**

1. *Reconnect hook.* `LiquidsoapTelnetClient` counts reconnects inside
   `send_command` (attempt 2) and fires `on_reconnect` on a daemon
   thread; the engine forwards `set_reconnect_listener`; the scheduler
   registers `_on_engine_reconnected`, which runs
   `_maybe_reinit_after_liquidsoap_restart()` after 1 s (coalesced, at
   most every 20 s - Liquidsoap drops idle telnet connections) and
   schedules a refresh when a restart was handled.  The detector
   functions now return bool.
2. *Adopt instead of re-arm.* `_forget_current_after_restart` first asks
   `engine.running_after_restart()`: `scheduled.remaining` gives the
   playing RID and seconds, `request.metadata <rid>` its `filename`;
   `uri_match` compares with the file the engine believed on air.  On a
   match (or, without a file name, when the remaining is within
   BUFFER + 3 s of what the rows predict) `engine.adopt_running(rid)`
   binds the mirror to that RID and flushes the pending queue; the
   scheduler keeps its bookkeeping.  Otherwise the old path (forget +
   catch-up) runs.
3. *Clock sanity.* In PLAY's "cannot belong to the predecessor" branch
   the remaining is also checked against the successor: more than its
   clip + max(BUFFER + 2, `STALE_CHAIN_SLACK_SECONDS` = 20) means the
   engine plays something stale - the PLAY keeps the measured value, so
   the normal overbook logic cuts to the row (adopt_queued with
   skip_current, or play with skip).  The 20 s slack keeps the 20:05:35
   case (214.9 s reported for a successor cross had pulled) untouched.

**Tests.** `backend/playout/tests/test_restart_adopt.py` (reconnect
listener, rate limit, adopt by file / by timing, re-arm when nothing or
another file plays, engine parsing, stale cut, successor trust).

**Rollout.** PLAYOUT restart only (rastatime.liq unchanged).  Operating
rule: after a PLAYOUT restart do not restart LIQUIDSOAP by hand; the
playout restarts it at the next track boundary when the script changed.

### 23.90 Public Read API: Metadata Allow-List, Schema Behind Login (2026-11-05)

**Inventory (operator question "may we offer the API publicly?").**
`/api/v2/` is behind session/basic auth or the Api-Key (403 without),
except version, info (station name), now-playing and the song-request
search/submit (by design).  The legacy `/api/*` read endpoints
(live-info, live-info-v2, week-info, station-metadata, show-schedules,
shows, show-tracks, track, track-types, show-logo, stream-m3u) are public
while Settings → General "Public RASTATIME API" is on - the embed widgets
depend on that switch; everything else needs the single Api-Key
(`general.api_key`, full access, no per-client tokens).  No throttling on
the read endpoints.

**Finding.** live-info(-v2) returned the whole cc_files row of the
playing track (filepath = server path, owner_id, md5, comments, lyrics,
import_status, lptime ...), an upstream inheritance, to every visitor.
The OpenAPI schema (211 KB) and the Swagger UI were readable without a
login.

**Change.** `WidgetHelper::PUBLIC_TRACK_FIELDS` (credit information:
title, artist, album, year, genre, length, track/disc number, composer,
conductor, lyricist, label, copyright, ISRC, bpm, mood, urls, artwork,
track_type_id, description) applied by `restrictLiveInfo()` to the
previous/current/next metadata of both live-info variants;
`PUBLIC_SHOW_FIELDS` for `/api/shows` (no autoplaylist / intro / outro
ids).  `EmbedController` builds its own `now-playing-data` from the
Schedule model and is untouched; `/api/track` only serves artwork.
`urls.py`: the two Spectacular views get `permission_classes=[IsAuthenticated]`
(Django test client: 403 anonymous, 200 as admin).

**Not changed (BACKLOG).** Manual chapter API ×4, per-client read
tokens, cache/throttle for week-info, `/api/v2/now-playing` reporting
idle while a show plays (side finding).

### 23.91 /api/v2/now-playing from the Schedule (2026-11-05)

The endpoint (T7 prototype era) read `playout.now_playing.default_state`,
a process-level singleton filled only when the engine runs inside the
API process; production runs two services, so it always answered idle.
Nobody consumed it (no widget, no JS, no playout call); the contract
tests only required 200 + the three keys.  Now `now_playing._snapshot()`
reads cc_schedule (`starts_at <= now < ends_at`, instance not modified,
newest first, the first row with a file / webstream / line-in) with
`select_related`, the show from the row's instance (or the instance
covering `now` when no row plays), the next row, and the source from the
playout's `/source-state` (0.5 s timeout, fail-soft "scheduled").  Public
fields follow `WidgetHelper::PUBLIC_TRACK_FIELDS` (type, id, title,
artist, album, genre, year, length_seconds, starts_at, ends_at,
has_artwork).  Any exception degrades to the idle shape (the contract
tests run without a database).  Keys: is_playing, now, source,
started_at, item, show, next.  Django 5 note: `django.utils.timezone.utc`
is gone - `datetime.timezone.utc`.

### 23.92 Strict Show Boundary Unless the Show Allows a Delayed Start (2026-11-06)

**Rule (operator 2026-11-06).** A track may run past the show end only
when the show that starts has "Allow delayed start"; otherwise it ends
at the boundary.

**Before.** At a show boundary PLAY cut the predecessor only when it had
more than BUFFER (3 s) + SKIP_TOLERANCE (1.5 s) of audio left; below that
the "show" transition played the whole buffered tail (2 s + 1 s fade),
so a show could start up to ~4.5 s late.  Planned overbooking was
already handled elsewhere (autoloading clips the last row at the show
end; the ShowShift moves delayed-start shows 15 min ahead); runtime lag
and hand-scheduled overhang slipped through.

**Now.**
- API: `Show.allow_delayed_start` (cc_show column of migration 0056) in
  the show payload; `FileEvent.allow_delayed_start` from it.
- `PlayoutScheduler._strict_boundary(prev, nxt)`: file -> file, different
  instance, successor's show without the flag.  `_skip_threshold`: 0.3 s
  (`STRICT_BOUNDARY_TOLERANCE_SECONDS`) at a strict boundary, BUFFER +
  1.5 s elsewhere.
- Queue-ahead (T-7.9 s): `_boundary_cut()` = how far the predecessor will
  run past the successor's row start - from the engine's remaining while
  cross has not pulled the successor yet (rows as the fallback).  Above
  the tolerance it travels as the 4th component of the mode string
  (`show/-/-/1.20`); `LiquidsoapPlayoutEngine._set_cross_mode` sets
  `var.set rt_cut` (0.00 otherwise, so nothing leaks).
- Template (`_render_crossfade_block`): `rt_cut = interactive.float`; in
  mode "show" with cut > 0.05 the tail plays `rem - cut - 0.3` s, fades
  0.3 s and the new show starts at the boundary (cut >= rem - 0.3: a
  0.05-s hand-over at once); `show_skip` uses a 0.3-s fade instead of the
  show crossfade when cut > 0.  Verified with `liquidsoap --check`.
- PLAY at the boundary: remaining > 0.3 s (strict) -> skip with the
  short fade; remaining 0 (cross already on the shaped tail) -> nothing
  to do.

**Rollout.** Restart API first (without the field every boundary counts
as strict), then PLAYOUT (re-renders rastatime.liq; planned Liquidsoap
restart at the next track boundary).  Rollback: `git revert` + the same
restarts.

### 23.93 Library Feed: UNION ALL, Teaser Join, Covers as URLs, One Draw on Open (2026-11-06)

**Operator question (2026-11-06).** "Loading the library takes rather
long - can anything be optimised?"  Measured on the machine with 100
rows per page: a draw 0.25 s (server 0.18 s), 330 KB of JSON per draw of
which 72 % were cover Data URIs, page open 1.26 s, two identical feeds
when the page was opened without a hash.

**Feed SQL (`StoredFile::searchLibraryFiles`).**
- `UNION ALL` instead of `UNION`: every branch (playlist, block, file,
  stream, line-in) selects its own id plus an ftype literal, so no two
  rows can ever be equal; the duplicate elimination sorted all 25,000
  rows x 39 columns (8 MB on disk) per feed for nothing.
- The teaser column ("Show name (type)") as a grouped `LEFT JOIN`
  (`tz`: file_id, string_agg of the linked show names) instead of a
  scalar subquery per file row.  The derived table exposes only two
  columns, so the bare `genre` / `description` of the file branch stay
  unambiguous (cc_show has both too - the reason the subquery was chosen
  in §23.63).  Equality checked over all 24,962 files: 51 teasers, 0
  differences.
- Default page: rows 178 -> 46 ms, count 176 -> 39 ms.  A search
  ("love", ILIKE over all searchable columns) stays at ~210 ms - that
  is the ILIKE, not the UNION.

**Covers (`LibraryController::artworkAction`).**  `artwork_data` of a
file row is now a URL, `library/artwork?id=<file>&size=32&v=<8 hex of
md5(path|mtime)>`, or null without a cover (the renderer then shows
no-cover.jpg without a request).  The action serves `<base>-<size>.jpg`
from under the storage root (realpath check), `Cache-Control: private,
max-age=31536000, immutable`, `Last-Modified`, 304 on
`If-Modified-Since`; a missing file answers with no-cover.jpg and one
hour of cache (never an empty 200, which leaves an `<img>` hanging).
The PHP session start adds `Pragma: no-cache` and `Expires: 1981`;
`header_remove()` takes them off, otherwise Chrome fetched every cover
anew on every draw.  `v` changes with the cover (set / remove artwork
touch mtime), so a cached image can never be stale.  Feed 339 -> 92 KB;
on the second draw all 66 covers of a page come from the cache in
19 ms.  `loading="lazy"` was tried and dropped: in the library's scroll
container Chrome did not load the covers of the visible rows.

**Open (`main_builder.js`, `common.js`, `UsersettingsController`).**
- Without a hash the dashboard set `location.hash = "tracks"`, the
  `hashchange` handler redrew the library on top of the table's own
  first draw: two identical feeds.  Now `history.replaceState(null, "",
  "#tracks")` (no event); `libraryInit` reads the hash itself.
- `applyColumnProfile` fetched the per-type column profiles with a
  second synchronous request while the first feed was running.  With
  only two warm php-cgi workers that request waited ~1.1 s for a fresh
  process (see below) and blocked the page meanwhile.  The profiles now
  travel inside the layout response (`rtColumnProfiles`, both for the
  dashboard and for the Schedule Tracks dialog `table=builder`);
  `rtDatatableServerState(getUrl, setUrl, params, onLoad)` hands the raw
  response to the caller first, library.js takes the profiles out.
- Page open on the machine: 1.26 s -> 0.70 s, one feed.

**Side finding: mod_fcgid serves bursts in 1-second steps.**  With h2
the browser fires all 66 cover requests at once.  Cold (after
`FcgidIdleTimeout 60` reaped the pool to the minimum) they came back in
waves of ~1.1 s (1.3 / 2.2 / 3.3 / 4.3 / 5.3 s): a request that finds
no free php-cgi process sleeps one second before it tries again, and
every new process costs ~1 s to start.  Warm (26 processes) the same 66
took 1.4 s; cached, 19 ms.  The same mechanism delays every parallel XHR
of a page open after a quiet minute.  Lever (operator decision, Apache
conf outside the repo): `FcgidMinProcessesPerClass` 6-8 and
`FcgidIdleTimeout` 300 keep a warm pool; noted in BACKLOG.

**Rollback.** `git revert`; no restart (OPcache off, assets versioned by
mtime).

### 23.94 A Show Never Starts Before Its Row: Held Silence at the Boundary (2026-11-07)

**Rule (operator 2026-11-07).** A show must never start before its row
start; silence in the gap is right.  (§23.92 covers the other
direction - the predecessor running past the boundary.)

**Finding (00:00, 2026-11-07).** The predecessor's last row ended at
23:59:56.99 (autoloading had left 3.0 s free), the successor's row
began at 00:00:00.  The queue-ahead put the first track of the new show
behind the playing one and `cross` handed over at the old track's audio
end: the new show was on air from ~23:59:57, three seconds early.  The
chain log said "-1.00 s behind the rows" - the clamp in
`_carry_file_chain_lag`, not the real value (~-3 s).  Mechanics:
`_on_file_queue_ahead` enqueues as soon as the predecessor still has
>= 0.5 s of audio; a gap between the rows was swallowed.  Gaps longer
than the lead window (BUFFER + 5 s, ~8 s) were already silence plus a
normal start.

**Now.**
- `_show_boundary(prev, nxt)` (file -> file, different instance) next
  to `_strict_boundary` (= show boundary without the flag).
- Queue-ahead: after the cache copy the engine's remaining is read
  once; at a strict boundary it yields the cut (§23.92), otherwise
  `_boundary_hold()` = successor row start - predecessor audio end
  (rows as the fallback).  Above `SHOW_HOLD_TOLERANCE_SECONDS` (0.3 s)
  it travels as the 5th component of the mode string
  (`show/-/-/0.00/3.00`); `_set_cross_mode` sets `var.set rt_hold`
  (0.00 otherwise, so nothing leaks into the next transition).  The
  hold applies with and without "Allow delayed start" - early is never
  right.
- Template (`_render_crossfade_block`): `rt_hold = interactive.float`;
  mode "show" with hold > 0.05 renders
  `sequence([fade.out(old tail), blank(duration=hold), new.source])` -
  the show fade-out stays, the new show begins on its row.  A `blank`
  inside a `sequence` plays exactly one track of that length (the
  track-shape wait branch uses the same construct).  `blank.detect`
  (dead-air alert) counts from 30 s and ignores holds of a few seconds.
  Verified with `liquidsoap --check` against the live script.
- The hold rides with the transition, which cross builds when the old
  track enters its tail window (BUFFER before its end) - set after that
  it is ignored.  With less than BUFFER + `SHOW_HOLD_WINDOW_MARGIN_SECONDS`
  (1 s) of the predecessor left at the queue-ahead the successor is NOT
  queued: it starts the normal way at its row (silence in the gap, no
  show fade-out, ~0.25 s push lag).  With the 8-s lead window this
  covers gaps of roughly 4-8 s; the common autoloading rest of 0-3 s
  takes the hold.
- Adopt at the row start: `_queued_ahead_hold` is carried into
  `_carry_file_chain_lag` - the held gap is no longer a swallowed one,
  the lag stays on the rows instead of clamping to -1.00.
- Gaps between rows inside a show stay gapless (not part of the rule).

**Rollout.** Restart PLAYOUT (re-renders rastatime.liq; the planned
Liquidsoap restart follows in the next quiet moment - never start
Liquidsoap by hand, §23.89).  Acceptance: the next show boundary with a
gap - log "Queue-ahead ...: show boundary - ... ends X s before the
show start, the queue holds silence until the boundary", Liquidsoap
`[rt_cross] show/-/3.0/0.0/X`, PLAY lag ~0.0 s instead of -1.00.
Rollback: `git revert` + PLAYOUT restart.

### 23.95 Scheduler Transactions Lock the Show Instance First; Fill Pass Skips a Busy Show (2026-11-07)

**Finding (2026-11-06 16:07-16:13; reading corrected 2026-11-07 - no
operator was involved).** The autoloading run of the 17:07 8-minute
show produced nothing (its autoloading playlist is empty: 480 s free),
so the Auto DJ fill pass ("Automatically fill any show", every cycle,
every show of the next hour with > 5 s unfilled) appended the Auto DJ
playlist.  The show is *linked*, and `insertAfter` spreads an insert
into a linked show over ALL its future instances: 429 instances up to
2028-01-09, 1,092 "adjusting start, end times" lines, a 5.5-minute
transaction.  The task-manager lock (`cc_pref task_manager_lock`) is a
30-s timestamp, not a held lock: the next requests started further
cycles while the first still ran, so several fill passes of the same
show raced each other and failed four times on `UPDATE cc_files SET
is_scheduled ... WHERE id IN (...)` - `40P01 deadlock detected` (3x),
`40001 could not serialize access due to concurrent update` (1x) -
until the pass of 16:13:11 won and wrote everything (three parallel
cycles ended in the same second).  All paths run the same
`Application_Model_Scheduler` transaction (SERIALIZABLE, no explicit
row locks); which side loses is chance - an operator's drop into the
same show would fail just as well.  Nothing reached the air; the
side effects (429 pre-filled instances, 982 files flagged
`is_scheduled`) are a finding of their own (BACKLOG, awaiting a Go).

**Now.**
- `Scheduler::lockInstances(items)` - called first thing in every
  scheduler transaction (`scheduleAfter`, `scheduleFilesAfter`,
  `moveItem`, `removeItems`; `cancelShow` goes through `removeItems`):
  `SELECT id FROM cc_show_instances WHERE id IN (...) ORDER BY id FOR
  UPDATE` over the instances of the request (a linked show: all its
  future instances).  Two editors of one show are now serialized: the
  second waits for the first instead of racing it to the file rows.
- `setSkipBusyInstances(true)` (the fill pass, via
  `ShowInstance::addPlaylistToShow(..., $skipIfBusy)`) adds `NOWAIT`:
  a held instance raises `55P03`, translated into an `Exception` with
  code `Scheduler::ERR_INSTANCE_BUSY` (55003) before anything was
  read or written.  `AutoDjService::runFillPass` logs it at INFO
  ("is being edited right now - left alone until the next pass") and
  moves on; its next minute tries again.
- `Scheduler::lockFilesInOrder(ids, con)` - `SELECT id FROM cc_files
  WHERE id IN (...) ORDER BY id FOR UPDATE` before the two writers of
  `is_scheduled` (the insert in `insertAfter`, the sweep in
  `StoredFile::updatePastFilesIsScheduled`).  An `UPDATE ... WHERE id
  IN (...)` locks rows in scan order, not list order; the explicit
  ordered select makes two editors of *different* shows that share a
  track lock the files in the same order - no deadlock there either.
  The remaining residue - a SERIALIZABLE abort of the operator's
  transaction when the fill pass flips a file it has just read - is
  rare and surfaces as an ordinary error in the calendar; the fix
  would be excluding hand-planned shows from the fill pass (BACKLOG).
- Probe `C:/Temp/optd/fill_lock_probe.php` (second PDO connection
  holds a future instance; everything rolled back): skip mode refuses
  after 10 ms with 55003, wait mode blocks (lock_timeout 700 ms ->
  55P03), after the release it locks at once, `addPlaylistToShow`
  surfaces 55003 with no open transaction, `lockFilesInOrder` returns
  the distinct ids sorted.

**Rollout.** Legacy PHP only, live on the next request (OPcache off);
no migration, no restart.  Rollback: `git revert`.

### 23.96 Boundary Cut and Hold Measured on the Rows Model, Not on the Queue's Remaining (2026-11-07)

**Finding (08:07 and 08:15, 2026-11-07 - the first live boundaries with
the hold of §23.94).** At the 08:07 queue-ahead the scheduler computed
a hold of 3.07 s ("ends 3.1 s before the show start") while the rows
said 0.95 s; Liquidsoap held 3.07 s of silence and the show began
about 2 s late.  At 08:15 the chain therefore ran ~2-3 s behind the
rows, yet the strict cut of §23.92 did not fire (`rt_cross
show/-/3.0/0.0/0.0`).  Both come from the same source:
`<queue>.remaining` (telnet) reports the request queue's position, and
the `cross` operator reads the queue BUFFER (~3 s) ahead of the air
to keep its tail buffer.  The in-show PLAY lines have shown it all
along: "predecessor has 0.2-0.8 s of audio left (engine), rows said
2.6-3.2 s".  So the engine value under-states the remaining audio by
~2.5 s: the hold came out too long, an overrun of up to ~2.5 s stayed
invisible to the cut - which is why the cut path had never fired live
since 2026-11-06.

**Now.** `_boundary_cut` and `_boundary_hold` take the predecessor's
audio end from the rows model `_file_audio_end` (exact row start +
clip + the measured chain lag, the same model the lag bookkeeping and
the gate timing use); the queue-ahead no longer reads the engine for
them, and the tail-window guard of §23.94 uses the same model.  The
PLAY-time skip decision keeps its engine check (there the queued rid
and the BUFFER + 1.5 s threshold absorb the offset).  Unit tests pin
the chain lag explicitly (0.25 s default when unknown).

**Rollout.** PLAYOUT restart only (no template change).  Acceptance:
the next file -> file boundaries - 12:15 (expected hold of the
autoloading rest, show on its row), 17:15 (rows run 3 s past the
boundary: the first live strict cut, `rt_cross show/.../3.0x/0.0`).
Rollback: `git revert` + PLAYOUT restart.

### 23.97 People Involved: Hosts Once per Show, Guests per Episode (2026-11-07)

**Why.**  Operator 2026-11-07: the yearly figure is about unique
persons.  Until now `participantsReport()` (§23.83/§23.87) took the
show value (`cc_show_archiving.participants`) once per show as "people
involved" and, per episode, `COALESCE(cc_episode.participants, show
value)` as "participations" - an episode value *replaced* the show
value.  A weekly show with two hosts counted 2 people, but a guest
episode overwrote the hosts instead of adding the guest.

**Now.**  Same two columns, new meaning, no migration:

* `cc_show_archiving.participants` = **Hosts involved** (show form,
  What, below *Own production*; label was "Number of involved
  people").  Counted once per show and year if the show aired at
  least once.
* `cc_episode.participants` = **Guests involved** (Archive Online;
  label was "People involved").  Summed over the aired episodes of
  the year, on top of the hosts.
* People involved = hosts + guests, per show and in the totals.
* Shows with `repeat_of_show_id` (§23.65) rebroadcast the same people:
  listed with the *Repeat* tag, `people = 0`, left out of the host and
  guest totals and never "without a value" (`missing` = own, not a
  repeat, hosts NULL).  The legacy-rebroadcast filter
  (`rebroadcast = 0`) is unchanged.

`participantsReport()` returns per row `hosts` (NULL = not set),
`guests`, `episodes_with_guests`, `people`, `missing`, `is_repeat`;
totals `shows`, `episodes`, `hosts`, `guests`, `people`, `missing`
(the keys `participants`, `overrides`, `person_episodes` are gone; the
only readers were `archiving/participants.phtml` and
`ArchivingController::participantsCsvAction`).  The CSV columns are
Show name, Episodes aired, Hosts involved, Guests involved, People
involved, Repeat, Producer (+ a Total row).  The episode dialog shows
placeholder `0` and "Hosts of the show: N" instead of the show value as
a placeholder.

The figures are counts, not identities: a person who hosts two shows
counts twice, a returning guest once per episode.  True de-duplication
would need names per show and episode (not planned).

**Data at the switch.**  No episode had a value, so the totals did not
move (2026: 46 hosts, 0 guests, 46 people involved); "without a value"
went from 19 to 4 because the 15 repeat shows dropped out.

**Rollout.**  Legacy PHP only (live on the next request, OPcache off);
the new strings (DE/FR/ES) after an Apache restart.  Proof:
`participants_report_probe.php` (totals, hosts + guests = people),
`participants_guest_probe.php` (guest values written in a transaction
that is rolled back: 1 host + 3 + 2 guests = 6, a repeat with guests
stays 0), live: page, CSV, show form (`populate-show-form`) and
episode dialog (`episode-dialog?format=json`) 200 with the new labels.
Rollback: `git revert` (tag `live-2026-11-07b`).

### 23.98 Track Disabled by Hand (2026-11-08)

**Why.**  Operator 2026-11-08: `cc_files.disabled` could only be set by
the hourly `TrackExpiryTask` (expiry date passed, §Track Expiry
2026-05-16); there was no way to disable a track by hand or to see the
flag in the editor, and re-enabling worked only through a later expiry
date (which works - the date counts from 00:00 of that day, so a date of
today keeps a track disabled).

**Now.**  No schema change.

* Edit Track has a checkbox **Track disabled** (`disabled`, raw SQL like
  `expires_at`); the bulk editor a select *Leave unchanged / Yes - disable
  / No - enable*.
* Save rule (`StoredFile::setDbColMetadata`): with the flag posted,
  `disabled = flag OR (expires_at < NOW())`; without it (bulk
  "unchanged", other callers) a track disabled by hand (disabled while its
  expiry has not passed - `disabledState()`) stays disabled, one the
  expiry disabled is enabled again when the expiry moves ahead or is
  cleared.  No reason column: "by hand" is inferred from the state before
  the save; a track disabled by hand whose expiry later passes counts as
  disabled by the expiry.
* Unticked + a passed expiry date is refused by both forms
  (`EditAudioMD::enableWithPassedExpiry`); bulk *No* without an expiry
  change clears the passed expiry dates per track (count in the result).
* The dialog script (edit-file-md.phtml) keeps the two fields in step
  before the save, using the database's date (`data-today`) and whether
  the expiry caused the flag (`data-by-expiry`).
* Edit Track (spl.js) closes only after a successful save; a refused save
  lists the form messages above the fields.  Before, every save closed the
  tab as if it had worked.
* Meaning unchanged: disabled tracks are left out of new smart block
  evaluations (`Block.php`, `disabled = false`); scheduled rows keep
  playing; manual scheduling stays possible.

Probe `C:/Temp/optd/track_disabled_probe.php` (one transaction, rolled
back; 27 checks).

### 23.99 Enabled From, Disabled by Hand, Availability at Air Time (2026-11-08)

**Why.**  Operator go 2026-11-08 (option A + the slot-time addition): a
track should stay disabled until a date ("Enabled From"), also from a
tag on import, and the expiry tag should be read under the name "Expiry
Date" too.  §23.98 inferred "by hand" from the state (disabled while the
expiry has not passed); with an enable date a still-waiting track looks
the same, and the hourly run could never free it.

**Now.**  Migration 0080: `cc_files.disabled_by_hand BOOLEAN NOT NULL
DEFAULT FALSE` (backfill: disabled and expiry not reached - 1 track) and
`cc_files.enabled_from TIMESTAMP` (00:00 of the day, like `expires_at`).

* `disabled` stays the column everything reads and is derived:
  `StoredFile::DISABLED_SQL` = by hand OR `expires_at <= NOW()` OR
  `enabled_from > NOW()` (session time zone, as before).  Every save and
  the import callback recompute it; `TrackExpiryTask` updates the rows
  where it differs, in both directions (log: disabled n, enabled m).
* Save rule (`setDbColMetadata`): the single editor posts a hidden
  `disabled_by_hand` its dialog keeps (a box ticked by the dates looks
  like one ticked by hand), unless the box comes unticked; bulk *Yes* /
  *No* = by hand / not; a date change alone keeps the stored value.
  Refused: unticked while a date disables, enable date not before the
  expiry.  Bulk *No* clears reached expiry dates and enable dates ahead.
* Smart blocks (`Block::availableAtSql`) judge at the fill context's slot
  instead of the stored flag: `NOT disabled_by_hand AND (expires_at IS NULL
  OR expires_at > slot) AND (enabled_from IS NULL OR enabled_from <= slot)`.
  Autoloading fills about an hour ahead, so the flag at build time was
  wrong for slots after midnight.  Without a fill context the slot is now.
* The analyzer reads the custom tags through one table
  (`analyze_metadata._CUSTOM_TAGS`): names compared without case, blanks,
  underscores and hyphens; dates `YYYY-MM-DD` or `YYYYMMDD`, anything
  else one warning; ID3 TXXX first, ffprobe tags only for files without
  an ID3v2 tag.  The format conversion writes `Enable Date` and `COUNTRY`
  back.  Re-read Tags never touches the two dates (operator).
* Everything tolerates the absence of the columns before 0080
  (`StoredFile::fileColumnReady`, one catalogue query per request).

Probes `C:/Temp/optd/enabled_from_probe.php` (40 checks) and
`track_disabled_probe.php` (27), both in a rolled-back transaction.

### 23.100 Country and Music by Country (2026-11-08)

**Why.**  Operator go 2026-11-08: the COUNTRY tag (5,512 files) into the
database and a yearly overview of the music's origin ("music quota"),
tracks of type Music only, tracks without a country as "No country",
combinations such as "Germany/Switzerland" as rows of their own.

**Now.**  Migration 0081: `cc_files.country VARCHAR(64)`.

* Import: the analyzer sends `country`; the callback fills it only when
  empty (blanks collapsed, 64 characters).  Existing files:
  `manage.py backfill_country [--yes] [--ids]` reads the tag without
  ffprobe or checksum (`read_custom_tags`) and fills empty values only,
  mtime unchanged.  Re-read Tags has `country` in `TAG_FIELDS` (replaces,
  a missing tag clears).
* Edit Track / bulk editor field with a datalist of the values in use;
  library column (searchable); smart block criterion *Country*, virtual
  like the teaser criteria (`Block::countryCriterionSql`, quoted, `is` /
  `is not` exact, patterns case-insensitive with literal `%` / `_`, the
  negations include NULL).
* Analytics → Music by Country (`YearlyreportController::countryAction`,
  `Application_Service_MusicCountryReportService`): `cc_playout_history`
  joined to the file and its track type (code `music`), seconds from
  starts to ends, station-time year and month; the country as it is today.
  Plays, minutes and shares per country, months, the 25 most played
  untagged music tracks, CSV with a country x month matrix.  Live music
  (DJs, line-ins, webstreams) and deleted files are not in the history.
* The library's column picker and default sort use column names instead
  of LibreTime's fixed indices, which had drifted.

Probes `C:/Temp/optd/country_probe.php` (22 checks, rolled back),
`country_block_probe.php`, `music_country_probe.php` (read-only).

### 23.101 Track Type from the Media Type Tag (2026-11-09)

**Why.**  Operator go 2026-11-09: a file whose *Media Type* tag (ID3
`TMED`) names a track type RASTATIME knows lands in exactly that type;
an unknown or empty value is dropped.  Code and name both count; Re-read
Tags follows the same rule.  The genre (`TCON`, which the ID3 standard
calls "Content type") stays the genre.  A full scan on 2026-11-09 found
the tag on none of the 24,979 library files.

**The catch.**  The track type is known before the analysis starts:
`RabbitMq::SendMessageToAnalyzer` turns it into `analyze_cue_points`.
Changing the type only in the callback would analyse a News upload
tagged Music without cue points.  So the analyzer resolves the tag, not
the callback.

**Now.**

* `rastatime_shared.track_types.match_track_type(value, types)`: blanks
  collapsed, case folded; codes first, then names; a name two types share
  names nothing.  Used by the analyzer and the API.
* Legacy: the import message gets `options.track_types` = id, code, name,
  `analyze_cue_points` of every visible type
  (`Application_Model_Tracktype::analyzerTrackTypes`, visible = what the
  upload dialog offers; empty on a database error).
* Analyzer: `_CUSTOM_TAGS["media_type"]` = `tmed` / `mediatype` /
  `media` (TMED frame read before the TXXX frames; Vorbis / MP4 freeform
  names; the `tmed` key ffprobe gives a WAV ID3 chunk).  After
  `convert_format` (which writes TMED / freeform MEDIATYPE into a
  converted file) `pipeline.tagged_track_type` pops the raw text, matches
  it, sets `track_type_code` and lets that type's `analyze_cue_points`
  replace the option.  Without `track_types` (older legacy) nothing
  changes; an older analyzer ignores the new option (pydantic drops
  unknown fields).
* Callback (`CcFiles::updateFromArray`): `track_type_code` is taken only
  while it is a visible type (`Tracktype::visibleIdByCode`, exact code)
  and set after `fromArray`, over the type chosen on upload or the upload
  default the import folder uses; anything else is logged and dropped, a
  failed lookup never fails the import.
* Re-read Tags (`storage/views/reread_tags.py`): the matched visible type
  replaces `track_type_id` (reported as `track_type` with both codes); an
  unknown, hidden or missing tag leaves the type, unlike the text tags.

No migration.  Tests: shared 19, analyzer (names, MP3 / FLAC / M4A / WAV,
TMED before TXXX, conversion, cue decision with a spied
`analyze_cuepoint`), API 10 more Re-read Tags cases.  Probe
`C:/Temp/optd/tracktype_tag_probe.php` (19 checks, rolled back).

### 23.102 Metadata at Transitions: New Arm First on the Bus, Metadata Guard in the Queue (2026-11-09)

**Finding (2026-11-07/08).** The first track after a show boundary often
left the stream title, the Live Text and the recording tags on the
previous track, and the BBC slots showed the off-air text.  Statistics
2026-11-03..09 (every queue transition in the Liquidsoap log against
Icecast `/admin/metadata`, window -1..+6 s):

| transition shape | ok | lost |
|---|---|---|
| overlap, new track first in `add` | 1346 | 0 |
| track_skip | 17 | 0 |
| no-overlap jingle (`sequence([old_s, new.source])`) | 366 | 447 |
| show shapes (`sequence`) | 85 | 56 |
| first track after webstream / line-in (bus switch) | 21 | 72 |

The telnet histories `output.icecast.metadata`, `recording_hourly.metadata`
and `output.portaudio.metadata` were identical: the packet was lost in
the shared chain, before the outputs.

**Bus switch (cause found).** `bus_transition`, `bus_dj` and
`bus_instant` were `add([fade.out(old), fade.in(new)])`.  `add`
forwards the metadata of its FIRST source only (bench 2026-09-28): the
first track of the incoming file arm lost its packet, and the off-air
mark that the outgoing file arm's silence fallback inserts when the
queue runs empty travelled on and overwrote the show-name packet of a
starting webstream.  Now the new arm is first; `normalize=false`
without weights makes the order audio-neutral.  Replica (second
Liquidsoap 2.4.6 instance generated from the live blocks, queue ->
cross -> fallback -> bus switch -> limit -> Stereo Tool -> icy_rewrite
-> blank.detect, telnet 1239, `C:/Temp/optd/meta_replica_*`): first
track after a webstream 0/3 before, 3/3 after.

**Queue sequences (cause open).** The `sequence` shapes lost about half
of the packets live, but none in the replica (with and without Stereo
Tool, full tag decoding, the live shape variables).  Instead of a
blind rewrite of the shapes a guard:
- `rt_transition` computes `at`, the moment the new track becomes
  audible in the chosen shape (show: `rem`, `rem + hold`, `rem - cut`;
  no-overlap track: `rem`; blank-first add: `wait`; else 0), binds the
  shape to `s` and returns `rt_meta_guard(s, at, new.metadata)`.
- `rt_meta_guard` schedules a check `at + 1 s` later
  (`thread.run(delay=...)`): if the newest rid seen on the bus
  (`rt_seen_max`, set by `bus.on_metadata(rt_meta_seen)` at the Live
  Text tap) is below the new track's rid, it re-inserts the metadata on
  the transition source and logs `[rt_meta] ... (crossfade output:
  yes/no) - re-inserted`; `rt_x_max` (set at the cross output) tells
  whether the packet left cross.  rids grow monotonically: a newer
  track already on the bus is never overwritten.
- Replica: without loss no re-insert (no duplicate); with the metadata
  dropped artificially in every shape (`source.drop.metadata(s)`)
  every title arrived through the guard at the audible start (+1 s).

**Measurement.** The `[rt_meta]` lines count the losses live and say
whether they happen inside cross or between cross and the bus; the
statistics script (Icecast log per shape) should show no loss after
the rollout.

**Rollout.** PLAYOUT restart (re-renders rastatime.liq; the planned
Liquidsoap restart follows at a track boundary - never by hand,
§23.89).  Rollback: `git revert` + PLAYOUT restart.

### 23.103 Radioplayer Feed for ORF Sound (2026-11-10)

**Need.**  ORF Sound lists private stations that are not on the
Radioplayer platform from a JSON endpoint it polls (partner requirements
page, status 08/26): the Radioplayer v4 "events" lookup -
`results.previous` / `now` / `next`, `total`, `pollNext`; per item
`name`, `artistName` (songs), `description` (type `PI`),
`serviceDescription` (type `SI`), `startTime` / `stopTime` (Unix
seconds), `imageUrl`, `type` `PE_E` / `PI` / `SI`.  The "service"
lookup is deprecated there (configured by hand).

**Decision (operator Go 2026-11-10, way A of three).**  A legacy endpoint
`GET /embed/radioplayer-events` (`EmbedController::
radioplayerEventsAction`), not a file written by PLAYOUT (way B: closer
to air, but cover / show logic again in Python, the history list empty
after every restart, a change in the on-air path) and not API v2 (way C:
login-only, no cover logic).

- **previous** - the last N file plays from `cc_playout_history` (24 h,
  `ends <= now`, duration >= threshold, title or artist set), oldest
  first, all `PE_E`.  Webstream rows are left out.
- **now** - `Application_Model_Schedule::GetPlayOrderRange()` like the
  Stream Player: the running file track (`PE_E`) unless it is shorter
  than the threshold (a jingle) or has no file (webstream / line-in);
  then the running show (`PI`, name, description without tags, show
  times); nothing on air: `SI` with the station logo.
- **next** - the next file track of the running show, else the next
  show (`PI`).
- **imageUrl** - track artwork (`api/track?return=artwork-512`), else the
  show image (`api/show-logo`), else the default cover
  (`embed/default-cover`).  Artwork and show images only while the
  public API switch serves them (they answer 401 otherwise).  Absolute
  URLs from `Config::getPublicUrl()`.
- Timestamps are strings, as in the partner's example; `rpId` from the
  setting or empty; `pollNext` = setting x 1000 ms.

**Settings** (Settings -> General -> Radioplayer Feed, SubForm
`Application_Form_RadioplayerPreferences`, prefs `radioplayer_*`):
switch (off = 404), optional access key (`?key=`, `hash_equals`, 403),
rpId, serviceDescription (empty = station description), previous count
0..20 (7), short-track threshold 0..600 s (60), pollNext 5..120 s (6).
Independent of Live Text Info and of the public API switch.

**Load.**  5 s `Cache-Control`; one build is ~50 ms (two schedule
queries + one history query).  The partner polls every ~6 s.

**Risk.**  Read-only; playout and Liquidsoap are not touched.  The data
is the same the public widgets already show.  Rollback: switch off or
`git revert`.

### 23.104 Delay for Live Text and the Radioplayer Feed (2026-11-10)

**Need.**  The in-band stream title (ICY) is in step with the audio.
The out-of-band consumers are not: the Live Text file changes when
Liquidsoap reports the metadata, the Radioplayer feed when the schedule
row starts - the listener hears the change seconds later (Stereo Tool,
Icecast burst, the provider's relay, player buffers; one webstream path
measured ~8.6 s on 2026-11-05).  Operator Go 2026-11-10 for both, after
an evaluation.

**Live Text** (`LiveTextWriter`, PLAYOUT).  New pref `live_text_delay`
(0..60 s, default 0; `LiveTextConfig.delay_seconds`).  With 0 the path
is unchanged (one write thread per line, older lines dropped as stale).
With a delay each new line goes into a queue `(due, seq, line, cfg)`
and one daemon worker (`live-text-delay`, started lazily) writes it at
its due time.  Lines are not dropped because a newer one arrived - a
jingle followed by the next track within the delay still shows for its
turn; a worker that falls behind (slow FTP) writes only the newest due
line.  A shorter delay drops queued lines due later than the new line;
switching to 0 clears the queue; `_written_seq` keeps a delayed line
from overwriting a newer written one.  Lines still waiting are lost on
a PLAYOUT restart (the next change sets the file again).  Liquidsoap is
not touched; the setting is read per update.

**Radioplayer feed** (`EmbedController::_buildRadioplayerEvents`).  New
pref `radioplayer_delay` (0..60 s, default 0).  The feed builds
everything as of `now - delay`: the history query (`ends <= ref`) and
`Application_Model_Schedule::GetPlayOrderRange($utcTimeEnd, $shows,
$utcNow)`, which takes an optional reference time now (default: now,
all other callers unchanged).  The partner's polling and the 5 s cache
already delay the feed, so the field says "start with 0".

**Risk.**  Low.  The live-text worker catches every exception like the
existing write path; a wrong value shows the text too early or too late,
nothing stops.  The feed stays read-only.  Rollback: set 0 or
`git revert`.

### 23.105 Show Category and Programme Minutes by Genre / Category (2026-11-10)

**Need.**  The operator wants the programme minutes also per genre and
per category of the shows (and combined), on screen and as CSV.  The
show had a genre (free text) but no category.

**Decision (operator 2026-11-10).**  Category is **free text with
suggestions** like the genre (not a managed list, not a fixed list);
the evaluation keeps the split of the existing report (own productions
first broadcasts / repeats, other shows, total).

- **Schema:** `cc_show.category VARCHAR(255) NULL` (legacy migration
  0082).  Propel is not regenerated: read through
  `to_jsonb(cc_show) ->> 'category'` (NULL before the migration), written
  with raw SQL (`Application_Service_YearlyReportService::setCategory`).
  The show form adds the field only once the column exists, so nothing
  typed in is dropped before the migration.  The Django model is not
  touched (same as `own_production`).
- **Form:** Edit Show -> What, after Genre.  Genre and category carry
  `data-rt-suggest` (JSON of the values in use, one spelling per value
  ignoring case and blanks, most used first); add-show.js builds a
  `<datalist>`.  Show templates and Import/Export (`category` column)
  carry it; a form without the field leaves the stored value alone.
- **Report:** `minutesReport()` returns `groups.genre|category|both` -
  grouped by `lower(btrim(value))`, label = the most used spelling
  (`mode()`), empty = own row; columns episodes own / other, minutes
  first / repeat / other / total, rounded per group from the summed
  seconds (sums can differ from the per-show totals by a minute).
  Analytics -> Programme Minutes shows the grouping chosen under
  "Group by"; `yearlyreport/groups-csv?group=genre|category|both`.
  The per-show table and the minutes CSV gained genre and category
  (CSV: appended columns).

**Risk.**  Low; the migration adds a nullable column (lock_timeout 5 s);
every reader works before and after it.  Rollback: `git revert`, the
column can stay.

### 23.106 Self-Sizing Widgets (2026-11-12)

**Request.**  Operator: an iframe needs a fixed height, so the widgets
follow neither the screen size nor changing content.  Evaluated
2026-11-12 (A iframe with a height message, B JavaScript widget without
iframe, C viewport height in the snippet only); operator Go for A,
stages 1 and 2.

**Decision.**  The widgets stay iframes - isolation and same-origin
data, the reasons of §23.22 - and report their height.

- **Widget side:** `js/airtime/embed/autoheight.js`, loaded by all nine
  `/embed/` views.  Inert until the embedding page says hello; then
  `<html class="rt-autoheight">`, a ResizeObserver plus a re-measure
  every second (browsers pause rendering, and with it the observer, in
  off-screen cross-origin frames), and `postMessage({rtWidget: 1,
  type: 'height'})` to the origin that said hello.  `<body
  data-rt-autoheight="off">` opts out (player bar).
- **Page side:** `public/embed/widgets.js`, a static file next to the
  routes (Apache serves existing files before the front controller).
  Its origin is the script's own origin; it reads messages from that
  origin only, finds the iframe by `contentWindow`, clamps the height to
  24..30000 px and sends `viewport` (visible part, window height) on
  scroll and resize.  Idempotent per origin (`window.RastatimeWidgets`).
  The handshake runs both ways (`ready` from the widget; `hello` on the
  scan and on every iframe load), so script order and in-frame reloads
  (week navigation) do not matter.  Without the script nothing changes:
  the `height` attribute stays the fallback.
- **CSS** (`now-playing-widget.css`, the song request inline): under
  `.rt-autoheight` no 100vh layout and no inner scroll box (weekly day
  panel, track history list, song request table).  Multi-View follows
  the visitor's window instead of the content (a time grid is 24 hours):
  `clamp(400px, 80 % of --rt-parent-vh, 1000px)`, FullCalendar
  `updateSize()` on the events.  Dialogs centre in the visible part
  (`--rt-vp-top`, `--rt-vp-height`).
- **Embed codes** on the seven Widgets pages: `width="100%"` with a
  `max-width`, the script line, a note; the previews load the script.

Tested against the worktree with PHP's built-in server and a host page
on another origin: all nine widgets, the bar opting out, an iframe with
`data-rt-autoheight="off"` staying fixed, week navigation, a dialog in
a 1781 px Track History, phone width.

**Side findings fixed in the same change.**

- Track History forwarded `min_seconds`, the controller reads the
  documented `min_sec`: the widget JS sends `min_sec`, the controller
  accepts `min_seconds` as an alias.
- The `/embed/` frame rule (§23.22, `RT_EMBED_ANCESTORS`) is
  case-insensitive (`m#...#i`): `/Embed/song-request`, as the manual
  wrote it, kept SAMEORIGIN.  Active after the next Apache restart.
- Legacy API: `shows`, `show-schedules`, `show-tracks`,
  `item-history-feed` and `show-history-feed` had no
  `GetAllow3rdPartyApi() || checkAuth()` gate, contrary to §23.90 and the
  manual - `ApiController::publicReadAllowed()`.  `show-tracks` exposed
  a web stream row's source URL (title and `file_id`) and the studio
  login of its creator: name only, `file_id` for files only.
  `show-history-feed` answered empty for anonymous callers
  (`getCurrentUser()` threw in strict session mode, the action swallowed
  it): the API calls `getShowList(..., $currentUserFilter = false)`; the
  debug logging of the whole show list on every call is gone.
- Manual: WIDGETS §6 showed 400 x 560 (the page: 670 x 670); API §2 said
  the widgets read `live-info` and stop without the switch - they read
  `/embed/*-data`, only the covers depend on it.

**Risk.**  Low.  The broadcast is untouched (legacy PHP / JS only, no
migration, no service restart; the Apache rule waits for the next
restart).  Existing embed codes behave exactly as before until the
website adds the script line.  Failure mode: a wrong height on the
website (clamped).  Rollback: drop the script line on the website, or
`git revert` (tag `live-2026-11-12b`).

### 23.107 Auto DJ Buffer Track for Small Leftover Gaps (2026-11-13)

**Request.**  2026-11-11 13:44: an episode filled with one podcast
episode ended 30.8 s early; the Auto DJ playlist (one "time remaining"
block, no overflow) had nothing short enough - the only track under 31 s
was artist-blocked - so the fill pass inserted nothing (it never
overbooks) and the slot ended in silence with a dead-air alert.
Operator idea 2026-11-13: a buffer track, long and produced to be faded
at any moment, that may run past the show end and is cut or faded
there.  Evaluated (seven points, BACKLOG); the overflow checkbox of the
smart block was checked as a no-code alternative and rejected - it
switches the block from the subset-sum best fit (`SSPSolution`) to
random picks until the limit is exceeded, so every fill would end with a
cut track, and a follow-up show with "Allow delayed start" would be
moved by the overrun.  Go for stages 1 and 2 with: a playlist of buffer
tracks, threshold 5 s, fade up to 3 s, any show content, rows recognised
by the file ("variant a").

**Settings** (Settings -> Auto DJ -> Buffer Track, `cc_pref`):
`auto_dj_buffer_playlist_id` ('' = off), `auto_dj_buffer_max_gap`
(6..600 s, default 60), `auto_dj_buffer_end_mode` (`cut` | `fade`),
`auto_dj_buffer_fade_seconds` (0.5..3.0, written with `%.1F`).  The page
shows the playable tracks of the playlist and the longest, or a warning
when none outlasts the maximum gap + 5 s.

**Fill pass** (`AutoDjService::runFillPass` -> `appendBufferTrack`).
After the Auto DJ playlist (also without one) the rest of the episode is
measured fresh from `cc_schedule` (instance end minus the end of the
last row - `time_filled` may lag the insert).  5 s < rest <= maximum gap
-> `pickBufferTrack`: a playable file of the playlist (`file_exists`,
not hidden, not disabled) whose clip is longer than rest + 5 s
(`BUFFER_MARGIN_SECS`: the crossfade overlap it is laid out with, at
most the 3-s cross buffer, plus a margin), least recently played first
(`lptime NULLS FIRST`, then random).  Appended after the last row with
`ShowInstance::addFilesAfter(..., $skipIfBusy = true)` (prepared row
from the playlist entry, so its cue points).  Not for linked shows - an
insert there lands in every linked instance (BACKLOG "Fill-Pass auf
einer verknuepften Sendung", B2 open).  Not again when the last row
already is a buffer file.

**A buffer row** is a `cc_schedule` row whose file is in the buffer
playlist and that runs past its instance end (no column of its own).
`AutoDjService::bufferFileIds()` (once per request),
`isBufferFile()`, `bufferAwareEndSql($row, $showEnds)` = `CASE WHEN
file_id IN (...) THEN LEAST(ends, show end) ELSE ends END` (plain
`ends` without a buffer).  Read by:

- `CcShowInstances::computeDbTimeFilled` and `ShowShiftService::
  finishShift`: the episode counts as exactly full (calendar, fill-pass
  threshold, show builder budget);
- `ShowShiftService::applyDelayedStarts` (trigger query) and
  `fillShiftedTail`: the buffer track never shifts or clears a show with
  "Allow delayed start" (12 shows have it);
- `RepeatFillService::planRows`: a repeat does not copy the source's
  buffer row;
- the show builder: `buffer` flag (class `sb-buffer`, a note instead of
  the boundary colour), footer content end capped at the show end
  (`sched_file_id` in `Schedule::GetScheduleDetailItems`).

**API.**  `Schedule.get_cue_out` of an overbooked row returns cue in +
(show end - start): the cue out is a file position, upstream returned
the time to the show end alone, so every overbooked row ended its cue in
early (0.03 s on 2026-11-07 17:15; up to the 0.17 s cue in of a buffer
track).  `ReadScheduleSerializer.buffer_fade_out`: the fade seconds for
a buffer row in fade mode (bounded to 0.1..3.0), else null; the settings
are read once per request (`schedule/buffer.py`).  `GET
/api/v2/auto-dj/buffer` (internal only): active, playlist exists,
tracks / playable / usable, longest.

**Playout.**  `FileEvent.buffer_fade`; at a show boundary
`_cross_mode` sends it as the third component (`show/-/2.50`, capped at
the cross buffer) and drops the old side's no-fade flag.  The template's
show shapes read `rt_dur` as the fade of the ending track: `sd` = the
house show crossfade at -1, else `min(rt_dur, buf)`; `s_out` = `sd`,
`s_delay` = `buf - sd`; `sd` < 0.05 plays the old track out (the former
render for show = 0).  The cap of the cue out ends the track at the
boundary by itself, the natural show shape fades it.  Before a
webstream, a line-in or silence there is no queue transition: the
buffer track ends at the cue out without a fade (deferred, BACKLOG).
Preflight `auto_dj_buffer_unusable` (playlist gone, empty or nothing
longer than maximum gap + 5 s), alert title, dashboard banner.

**Verified.**  API 44 tests (cue out, buffer field in fade / cut / no
preferences, fade bound, status); playout 919 (mode strings, event
parsing, preflight, renderer, `liquidsoap --check` of the full render).
Bench (Liquidsoap 2.4.6, rendered block, two sine files, A cue out
10 s): rt_dur 3.0 fades A from 7.0 to 10.0 s, 1.5 from 8.5 s, -1 the
house 1 s from 9.0 s; B starts at 10.0 s at full level.  Legacy probe
`C:/Temp/optd/buffer_probe.php` on a temporary instance (buffer file ids
injected for the process only): max-gap refusal, append after 30.3 s
free (row 3 s before the end of the last track, status 2, 2:42 past the
end), `time_filled` 260/260 s, Show-Shift content end = show end, second
call refused, repeat plan without the buffer row, show builder flag and
footer 0 s; everything deleted again.

**Risk.**  Low for stage 1: legacy PHP, inert until a buffer playlist is
set (`bufferAwareEndSql` returns plain `ends`, the fill pass skips the
step).  Failure mode: a buffer track at a show end where none belongs;
rollback: Buffer Playlist "- No buffer track -" (immediate, no restart)
or `git revert` (tag `live-2026-11-13`).  Stage 2 (cue-out fix, fade)
needs the API restart, then PLAYOUT (renders the template, planned
Liquidsoap restart at a track boundary); medium - the show shapes of
every boundary are re-rendered, the house value path is unchanged
(bench, tests); rollback: the previous template / `git revert`.

### 23.108 Day Teasers "soon" and "now" (2026-11-13)

**Request.**  Operator 2026-11-13: a "today" day teaser ("today you will
hear ...") right before its show sounds wrong.  Two more teaser types -
"soon" ("coming up shortly") and "now" - and a "today" teaser must not
play as the last item before its show, nor when only one show or less
than 15 minutes lie in between.  Evaluated (seven points, BACKLOG), Go
with both limits as settings and a 60-minute cap on the one-show rule.

**Design.**  No schema change: `cc_files.teaser_type` is VARCHAR(16)
without a check (migration 0069); `StoredFile::TEASER_TYPES` gains
`soon` and `now` (`TEASER_DAY_TYPES` = the types the library column
names).  The operator's block filters only "Teaser: fits the schedule",
so the rule change is all in `Block::teaserFitsSql()` (split out of
`teaserCriterionSql`).  Everything is measured against **nx**, the next
instance of each linked show at or after the slot (LATERAL `min(starts)`):

| Type | Fits when |
|---|---|
| now | the jingle ends at most `TEASER_NOW_TOLERANCE_SECS` (15 s) before nx starts |
| soon | not "now", and nx starts in less than `teaser_soon_minutes` (15), or exactly one other instance starts between the slot and nx and nx starts within `teaser_soon_one_show_minutes` (60) |
| today | as before (an instance on the slot's day after the slot) and neither of the two cases above |
| tomorrow, show | unchanged |

A limit of 0 drops its rule.  "Between" counts instances with
`starts >= slot AND starts < nx`, the instance being filled excluded.

**Fill context.**  The slot used to be one moment per playlist
expansion.  Two additions, read only by the teaser rule (the planned-rows
exclusion and `availableAtSql` keep the context slot):

- `anchor`: `'end'` for the fixed outro of `AutoPlaylistManager::fillInstance`
  (its slot is the show end, the rows end there): the jingle's end is the
  slot itself.  Every other caller is start-anchored: the jingle ends at
  slot + clip length (`cueout - cuein`).
- `offset`: `expandPlaylist` passes the laid-out length of the items
  gathered so far before each dynamic block (`setFillSlotOffset`), so a
  teaser block behind a music block is measured where it will play
  (`Block::teaserSlot()`).

**Settings.**  Settings → General → Automation: "Day Teaser "soon":
Minutes Before the Show" and "... One Show in Between, up to (min)"
(`Preference::getTeaserSoonMinutes` / `getTeaserSoonOneShowMinutes`,
0..1440, defaults 15 / 60).

**Consequences.**  Until a show has "soon" / "now" jingles it is not
announced in those positions (the block draws another show's jingle).
A "tomorrow" teaser is not barred by the new cases (a show right after
midnight).  The show builder's manual insert keeps the end of the row
it inserts after as slot (no offset inside a dropped playlist).

**Verification.**  `C:/Temp/optd/teaser_soon_now_probe.php` (read-only:
the type is substituted in a derived table named `cc_files`): six real
links, five slots each, expectation computed independently - 91 checks,
0 mismatches; the rule equals the old one for today's library (no
"soon" / "now" files, no barred "today" at that moment); whole-library
query 58 ms.  `teaser_pool_probe.php` lists the pool at the outro of the
next news episodes; `teaser_settings_probe.php` renders the form and
checks the validators.  Settings page checked in the browser (fields,
values, help icons).

**Risk.**  Low: legacy PHP only, effective for episodes filled from now
on; no restart except Apache for the new translations (PHP gettext
caches the catalogue per process).  Rollback: `git revert` (tag
`live-2026-11-13b`).

### 23.109 Record Start: Offset of a Show Recording (2026-11-13)

**Request.**  Operator 2026-11-13: the Line Input reaches the bus a few
seconds late, so a live show's recording begins with the tail of the
programme before and misses its own last seconds.  First idea pre- /
post-record with two values; evaluated: the recording is ONE
`output.file(id="recording")`, only one file can be open, so two
recorded shows in a row cannot overlap.  Operator's simplification, Go
2026-11-13: one value "Record Start" that moves start AND end.

**Design.**
- Setting: Settings → Local Machine → Show Recording → "Record Start
  (s)", cc_pref `local_recording_start_offset`, -60..60, one decimal,
  positive = later (`Preference::parseLocalRecordingStartOffset`, save
  action `preference/local-recording-save`, which pushes the schedule
  when the value changed).
- API: `GET /api/v2/recording-folder` adds `record_start_offset`
  (`LocalRecordingFolderView.record_start_offset`, clamped, 0 when unset).
- Playout: `player.schedule.fetch_record_start_offset` (one request per
  fetch, only when the window holds a recorded show; 0.0 on any error);
  `generate_show_record_events(..., offset_seconds)` shifts both events
  and their keys, `show_starts_at` (file name) stays the show start.
  Every refresh re-arms all timers, so a changed value applies to the
  recordings that have not started yet.

**Two consequences handled in the scheduler.**
1. *END behind the show end.*  With a positive offset the END fires
   after the show's last row has ended; the schedule fetch
   (`ends_after = now`) no longer returns the instance, and a refresh in
   that window cancelled the timer for good - the file stayed open until
   the next recorded show.  `_record_end_events` remembers the END
   events per instance; after the arming loop
   `_rearm_open_recording_end` arms the one of the open recording again
   (entries older than an hour are dropped).
2. *Hand-over order.*  START of the next show and END of the previous
   one fire in the same instant on two timer threads.  Both handlers run
   under `_recording_lock`.  START first: `engine.recording_start`
   (stop, set path, start) closes the previous file, START reports it
   (`recording-finished`) and the late END sees another instance's
   recording open and stops nothing.  END first: as before.  Before, an
   END running second would have stopped the new recording; the order
   was only kept by the timers' creation order.

**Verification.**  Playout suite 926 passed (7 new tests: offset on both
events, negative offset and the hand-over instant, the fetch helper,
both hand-over orders, the kept END timer, forgetting it at the end);
API parsing test; the changed view called in-process against the live
database (`record_start_offset: 0.0`); Local Machine page in the browser
(field, limits, tooltip) and the save action's refusal of 999 / "abc"
(nothing written).  `C:/Temp/optd/record_start_probe.php` checks the
legacy parser.  Open: operator restarts API and PLAYOUT, sets the value
and checks the next recorded Line Input show.

**Risk.**  Low: with the value 0 the events are where they were; a
failing lookup records on the show times; the worst case is a missing
or shifted recording, never the programme.  The hand-over change is the
only behaviour change at 0 and is covered by tests.  Rollback:
`git revert` (tag `live-2026-11-13c`) + restart API and PLAYOUT.

### 23.110 Loudness Analysis per Track Type, Fixed Gain (2026-11-13)

**Request.**  Operator 2026-11-13: the spoken event spots are speech
over an always identical sound bed.  The per-file loudness measurement
levels each spot by its speech, so the bed comes out louder or quieter
from spot to spot.  Wanted: switch the loudness analysis off per track
type (like "Analyze cue points") and give the type one fixed gain.
Evaluated (seven points); decisions: a fixed gain in dB per type, valid
also for tracks of the type measured earlier, and such tracks are left
out of "Measure missing files" and its counter.

**Schema** (legacy migration 0083): `cc_track_types.analyze_loudness
BOOLEAN NOT NULL DEFAULT TRUE`, `fixed_gain_db NUMERIC(5,2) NOT NULL
DEFAULT 0` (-30..30).

**Order independence.**  No Propel regeneration and no Django model
field: every reader uses `to_jsonb(cc_track_types) ->> 'column'`, which
is NULL while the column does not exist.  Writers (track type editor)
and the two form fields wait for `Tracktype::loudnessColumnsReady()`.
So the code can be live before the migration and API, analyzer and
playout may restart before or after it - an unplanned API restart
between deploy and migration cannot break the schedule fetch (an ORM
field would).

**Path of the value.**
- Legacy: `Application_Model_Tracktype` (get/set `AnalyzeLoudness`,
  `FixedGainDb`, `parseFixedGainDb`, `loudnessOffSql`), form
  `AddTracktype` ("Analyze loudness", "Fixed Gain (dB)"), controller
  (pushes the schedule when either changed), `tracktype.js`.
  Import message: `options.analyze_loudness` (type chosen on upload) and
  `track_types[].analyze_loudness` (Media Type tag).  "Measure missing
  files" / "Re-measure all" and "Measured: N of M" exclude
  `loudnessOffSql`.
- Analyzer: `PipelineOptions.analyze_loudness` /
  `TrackTypeOption.analyze_loudness` (default True); off = neither
  `analyze_replaygain` nor `analyze_loudness` runs, the columns stay NULL.
- API: `storage/track_type_gain.py` reads `{type id: gain}` of the types
  with the analysis off (cached 5 s); `FileSerializer` adds
  `track_type_fixed_gain_db` (null for every other type).
- Playout: `file_gain_db` returns the fixed gain in the modes
  `replaygain` and `r128` before it looks at any measurement; `off` stays
  unity.  Decided by the file's CURRENT type at every schedule fetch, so
  existing tracks of the type follow at once and a track moved to
  another type is measured again by "Measure missing files".

**Verification.**  Analyzer 413 passed (5 new), playout 927 passed (1
new), API parser tests; the API reader and the legacy code were run
against the live database as it is (no columns: defaults, form without
the fields, queries unchanged) and inside a transaction that added the
columns and was rolled back (`C:/Temp/optd/track_type_gain_probe.php`:
save, read back, editor data, analyzer types, statistics 25,019 ->
25,007 without the 12 files of the type, form validation;
`gain_api_probe.py`: `{4: -6.5}`, serializer -6.5 / null).  Open: the
migration and the restarts by the operator, then the editor in the
browser and a first spot on air.

**Risk.**  Low to medium.  Nothing changes until a type is unticked.
Then its tracks play with the fixed gain: at 0 dB a spot produced at
about -16 LUFS is ~7 dB louder than the -23 LUFS programme, so the
value has to be set once by ear or from the 24/7 recording; a positive
gain can run into the bus limiter (R128 mode).  Rollback: tick the box
again (measurements stay in the database), or `git revert` (tag
`live-2026-11-13d`); the two columns may stay.

### 23.111 Widgets -> Song Request Page, Search Box in the Song Request Widget (2026-11-13)

**Request.**  Operator question 2026-11-13: why is there no entry for
the song request widget under Widgets?  A gap, not a decision: the
widget pages came on 2026-05-22, the widget (`/embed/song-request`) on
2026-06-07 as phase 4 of song requests with only the pool picker under
Settings -> General.  The evaluation found the larger problem: the
widget had no search box and listed at most 500 tracks
(`AVAILABLE_LIMIT`, by artist) - the pool had 5,124, the listing ended
at the letter A.  Go for A (page) and C (search box); B (own texts per
field) not wanted.

**Page** (`EmbeddablewidgetsController::songRequestAction`, menu entry
after Track History, `embeddablewidgets` ACL resource as the siblings).
Read-only: `Application_Service_SongRequestStatus::overview()` - pool
blocks, requestable tracks (the catalogue filter: `requestable`, on
disk, not disabled), open requests (`pending` / `queued`) and the last
one in station time, smart blocks with the `use_requests` criterion and
the shows whose autoloading playlist holds one (request shows), covers
(`third_party_api`).  Preview with `theme=dark` and the embed code with
the script line; no `/embed/widgets.js` on the page itself (the list
would grow to 500 rows).  English like the other widget pages.

**Widget.**  A search input above the list; from 2 characters
(`SEARCH_MIN_CHARS`) `GET /api/v2/song-requests/search?q=` 300 ms after
the last keystroke (throttle 60/min per IP), a sequence number drops
answers that arrive after a newer one; fewer characters show the kept
listing again.  `data-total` (the requestable count from the embed
controller) feeds the placeholder ("Search 5,124 tracks...") and the
note "Showing the first 500 of 5,124"; with a query the note "refine"
appears when the answer reaches its `limit`.  The answer to a request
moved from a status line under the table to a row under the track
clicked: with the self-sizing frame (section 23.106) the list is the
page and the line sat after 500 rows.  A long title widened the table
past the frame and cut the Request button off (`.sr-track { width:
100%; max-width: 0 }` - ellipsis).  The listener texts got de / fr / es
translations (there were none; widgets follow the default language).

**API.**  `SEARCH_LIMIT` 25 -> 50; the search answer carries the cap it
applied (`limit`).  Tests: `tests/test_song_request_search.py` (5).

**Verified.**  Browser (logged-in Chrome, read-only): listing 500 with
the note, "zappa" / "qxqxqx" no matches, "love" 25 matches (50 after
the API restart), one character and clearing back to the listing; a
request answer under the clicked row with the submit stubbed (201 /
409); page status, preview without horizontal overflow, embed code.

**Risk.**  Low: the admin page and the public widget only, no playout
path.  Failure mode: the widget does not load or the search runs into
the throttle (429 -> "request limit" message).  Rollback: `git revert`
(tag `live-2026-11-13e`), legacy live at once; the API change needs a
restart (until then the search answers with up to 25 tracks and no
`limit`, which the widget handles).

### 23.112 Own Listener Texts in the Song Request Widget (2026-11-14)

**Request.**  Option B of the evaluation of section 23.111, first not
wanted, Go on 2026-11-14: the operator wants own texts.  The widget
shows twelve listener texts - search box, loading, empty pool, no
matches, the note under a cut listing, the note on many matches, the
button, the answers (received, already requested, limit, error) and
"unavailable".

**Storage.**  One preference `widget_song_request_texts`, JSON key =>
text, written only with the keys that hold a text (empty = the
standard text again).  One row instead of twelve: the widget reads it
on every load and `Preference::getValue` costs two queries per key.
`Application_Service_SongRequestTexts` owns the keys, the standard
texts (gettext, so they follow the station language), the length
limits (button 40, others 200 characters, cut on save and checked by
the form) and `effective()` - own text or standard text.

**Counts as tokens.**  The standard texts carry gettext placeholders
(`%s`, `%1$s` / `%2$s`); the service turns them into `{total}` (tracks
in the pool) and `{shown}` (rows listed) so the widget script fills one
format, the same one an operator writes.  Tokens it does not know stay
as typed.

**Page.**  Widgets -> Song Request gets a *Listener texts* form between
status and preview (`Application_Form_WidgetSongRequest`, fields
`sr_<key>`, help icons via `$.rtDescriptionTooltips`).  The placeholder
of each field is the standard text in the station language, not in the
language of the person on the page: `stationDefaults()` switches
gettext to the default locale for the twelve strings and back
(`configureLocalization()` without argument, as `PageLayoutInitPlugin`
sets it).  An own text is shown as typed in every station language.

**Widget.**  `EmbedController::songRequestAction` passes `effective()`;
the template writes the texts into the `data-label-*` attributes and
the "unavailable" box (escaped, the script inserts via `textContent`).

**Verified.**  CLI: standard texts with tokens in de / fr / es; form
with 12 fields and 6 help texts, 41-character button rejected; save ->
read -> `effective()` inside a rolled-back transaction (trim, unknown
key dropped, empty = standard).  Browser (logged-in Chrome, nothing
saved): page with aligned fields and tooltips, no console errors; a
copy of the widget with own texts in a test frame - placeholder and
note filled with 5,124 / 500, an unknown token kept, `<b>` shown as
text.  `curl /embed/song-request` 200 with the standard texts.

**Risk.**  Low: admin page and public widget only, no playout path.
Failure mode: a broken JSON row -> standard texts (decode guarded).
Rollback: `git revert` (tag `live-2026-11-14`), legacy live at once;
the preference row may stay.

### 23.113 Published Until for My Podcast (2026-11-14)

**Request.**  A track published to the station podcast (My Podcast)
should stay published only up to a date.  Evaluated with three options
(A filter at read time, B withdraw by a task, C JSON preference); Go for
B on 2026-11-14: date inclusive, download blocked with the episode.

**Storage.**  `podcast_episodes.published_until DATE NULL` (legacy
migration 0084), NULL = no end.  Propel classes are not regenerated and
the Django model does not carry the column: readers use
`to_jsonb(pe) ->> 'published_until'` (NULL before the migration),
writers check `information_schema` first
(`PodcastEpisodeService::publishedUntilReady`).  The code may be live
before the migration; a date sent before it is refused before anything
is written, publishing without a date keeps working.

**Withdrawal.**  `StationPodcastExpiryTask` (TaskManager, every 5
minutes) unpublishes every station episode whose date lies before
today in the station time zone (`Config general.timezone`) - through
Propel like the Unpublish button, one log line each.  The row going is
the one truth for feed (`createStationRssFeed`), download
(`Acl_plugin::isVerifiedDownload` -> `hasEpisodeForFile`), public page
and dialog, so none of them needed a filter.  The TaskManager runs
inside the playout's legacy API calls (`push-stream-stats` every 2
minutes, measured 2026-11-14), so an episode goes at the latest about
7 minutes after midnight; "before today" catches a missed run up.

**Writing.**  `PublishService::publish` takes the date, validates it
(`normalizeUntil`: real YYYY-MM-DD, not before the station's today) and
accepts only the actions publish / unpublish / update - the action name
used to be called as a method name as sent.  Episode and date are
written in one transaction.  `rest/media/{id}/publish` answers a date
the operator can fix with 400 and a JSON message (shown in the dialog).
`unpublish` no longer fails on an episode already gone.

**Dialog.**  "Published until:" (datepicker, minimum = station today
rendered by the server, help icon) under Publish to; a published track
shows its date with "Save date" (enabled once changed).  The source
list carries `published_until`.

**My Podcast list (fixed on the way).**  `initPodcastEpisodeDatatable`
deep-merged the imported-podcast columns over the station table's own
columns and set no source, so the page showed "Imported? / Author /
Link" and no episode at all.  A caller's own columns are kept now, the
station table loads its episodes (`reload`) and reloads after
Unpublish; new column "Published until".

**Verified.**  CLI probe (`pod_until_probe.php`, writes rolled back)
before the migration: 22 checks (validation, refused actions, refused
date before 0084 with nothing written, publish / unpublish without a
date, double unpublish, expiry no-op, task registered).  The task ran
live (last run stamped, no log error).  Browser (logged-in Chrome, PUT
intercepted, nothing published): dialog field, datepicker with past
days blocked, help icon, request bodies for publish and update, error
line; My Podcast list with both episodes and the new column, no
console errors.  After the migration (operator, 2026-11-14) the probe
runs its other branch: 27 checks - publish with a date, update to
today and to no end, expiry keeps today (inclusive) and removes
yesterday, feed / download check agrees, no other episode touched,
update on an unpublished track refused.  The probe's rolled-back
expiry still writes its log line (episode 344, 15:42:53) - that
withdrawal never happened.

**Risk.**  Low: station podcast only, no playout path (the task is one
query on ~215 rows inside the playout's API calls, errors caught).
Failure mode: a wrong date comparison withdraws too much or too little
- limited to episodes WITH a date, each withdrawal logged, files stay
in the library, re-publishing possible.  Rollback: `git revert` (tag
`live-2026-11-14c`), legacy live at once; the empty column may stay.

### 23.114 Copy Finished Recordings to a Second Folder (2026-11-14)

**Request.**  Operator 2026-11-14: hand show recordings to the show
makers right after the show.  Evaluated (seven points, BACKLOG): a
robocopy mirror, a mailed download link with a calendar entry, or the
station podcast with a one-week end date.  Operator's decision: the show
makers already collect their material from one folder of a network
drive - copy new recordings there; the target as a setting, the Windows
account not.

**Why not robocopy /MIR.**  The target holds other people's files (1,649
on the day of the build): a mirror would delete them.  Robocopy also has
no minute-level age filter, so a running recording would be copied half,
again and again, and a file a show maker moved away would be put back.

**Design.**
- Setting: Settings → Local Machine → Show Recording → "Copy finished
  recordings to" (`cc_pref local_recording_copy_folder`, empty = off).
  `Preference::localRecordingCopyFolderError` accepts a UNC path by form
  (the web server runs as SYSTEM and cannot look into a share) and a
  drive-letter path only if it exists there - a mapped drive letter does
  not, and the task would not see it either; the recording folder and
  anything inside it are refused.  A changed folder sets
  `local_recording_copy_since` to now ("only recordings finished from now
  on") and clears the status.
- Logic: `storage/recording_copy.py` (pure functions on paths and a state
  dict; `run_from_settings` is the only part that touches cc_pref) and
  `manage.py recording_copy`.  A pass walks the recording folder and
  takes audio files that are at least 64 KiB, were last written at or
  after the since mark and at least 15 s ago, are not in the ledger and
  are not open for writing (`is_locked`: CreateFileW with share mode
  READ - a writer makes it fail, readers such as the library import are
  neither counted nor disturbed).  Each is copied flat as `<name>.part`,
  size-checked, renamed; a same-named file of the same size counts as
  copied, a different one is kept and the copy gets " (2)".  The first
  failed copy ends the pass (the share is gone); the next pass retries.
- State: `local_recording_copy_state` (JSON): last run, ok, message,
  pending, last file, total, and the ledger `{relative path: {at,
  size}}`, pruned when the recording leaves the recording folder.
- Task: `scripts/recording-copy.ps1` (logs copied files and errors to
  `logs/recording-copy.log`, silent when idle), registered by
  `infra/scripts/register-recording-copy.ps1 -User <account>`: every two
  minutes, also after boot, `IgnoreNew`, logon type Password - Windows
  asks for the password and keeps it; RASTATIME never handles it.  The
  trigger has no UTC offset.
- Status line under the field: waiting for the first run / last run and
  last file / the error / red when the last run is older than ten
  minutes.

**Verification.**  14 tests on temporary folders (flat copy and name,
what is left out, once only after the file was taken away, no overwrite,
same size counts, unreachable target, failed copy retried, leftover
`.part`, short copy refused, ledger pruning, order, time helpers, the
open-file probe with a writer and a reader).  The logic copied a real
415 MB recording with an umlaut in its name from the recording folder
to a local test folder (0.5 s; second pass 0 files).  Path check probed
with twelve example paths (`C:/Temp/optd/recording_copy_probe.php`); the
page and the refusal of a mapped drive, a relative path and a folder
inside the recording folder checked in the browser.  The task
definition is valid XML; the runner exits 0 with the setting empty.
Open: registration of the task and the first copy to the share by the
operator (write permission of the account there is untested).

**Risk.**  Low.  Nothing on air depends on it; the copy reads finished
files only.  Failure modes are a missing copy (share offline, password
changed - visible in the status line) and disk use at the target, where
nothing is pruned.  Rollback: empty the field, or
`Unregister-ScheduledTask -TaskName RASTATIME-RecordingCopy`;
`git revert` (tag `live-2026-11-14e`).

### 23.115 Energy and Brightness, Stage 1 (2026-11-14)

**Request.**  Operator, backlog item "Metadaten Energy, Tempo, Key,
Timbre": descriptive values per track for programming.  Evaluated
2026-10-21 (librosa bench, deferred over the dependency chain) and again
2026-11-14 (seven points, BACKLOG): the library has practically no
reference tags (bpm on 37 of 25,020 tracks, no key column, 0 key tags in
1,500 sampled files), Essentia has no Windows wheels, ffmpeg 9's
`aspectralstats` measures spectral shape and change in 0.1 s per track
without a new dependency.  Online BPM portals were checked as a source
for tempo: only the GetSongBPM API is usable (key, mandatory backlink),
the library has no ISRC - kept for stage 2 as a referee.  Operator's go
2026-11-14: stage 1 (energy + brightness, ffmpeg), then stage 2 (tempo +
key with librosa in its own venv).

**Why level-corrected.**  The first probe showed raw spectral flux
tracking the master loudness (0.004 at -25 LUFS, 0.07 at -8 LUFS).  Every
excerpt is therefore brought to -23 LUFS with the track's integrated
loudness (R128, measured on import) before anything is measured; the
master loudness enters the energy score once, with half weight.

**Design.**
- Columns (migration 0085): `cc_files.energy`, `brightness` (SMALLINT,
  CHECK 1..10, NULL = none) and `audio_features` (JSONB: version, scale
  version, time, excerpt start, LUFS / LRA used, centroid, rolloff,
  flatness, flux, onsets/s, RMS mean / spread, energy score and the two
  levels the measurement produced; or `{error}`; NULL = not measured).
- Measurement (`storage/audio_features.py`, pure Python - the production
  venv has no numpy): 30 s centred in the cue range, ffmpeg graph
  `aresample=22050, mono, volume=-23-LUFS, asetnsamples=1024,
  aspectralstats (centroid, rolloff, flux, flatness), astats RMS per frame,
  ametadata=print`; frames below -60 dBFS are pauses; at least 50 audible
  frames.  Onsets: flux peaks above a moving median + 3 MAD, 0.1 s apart.
- Energy score: robust z-scores (median / IQR of a stratified calibration
  sample of 823 music tracks) of flux (1.0), onsets (0.5), flatness
  (0.75), loudness range of the whole track (-0.5) and master loudness
  (0.5).  Levels: deciles of the sample (`ENERGY_EDGES`; since 2026-11-15
  scale 2 = deciles of all 24,209 measured music tracks); brightness: the
  level-weighted spectral centroid, deciles likewise.  Calibration
  sample: electronic and R&B median 8-9, rock / pop 5, the quietest
  weekly playlist 1.
- Hand values: a level that differs from the one in `audio_features` was
  set by hand (Edit Track) and is never replaced - neither by a new
  measurement (`--ids`, new `FEATURE_VERSION`) nor by a new scale
  (`--rescale` recomputes the levels from the stored raw values without
  ffmpeg).  One SQL `CASE` per column decides it.
- Runner: `manage.py analyze_audio_features` (newest first, `--limit`,
  `--max-seconds`, `--ids`, `--retry-failed`, `--rescale`, `--dry-run`,
  `--ffmpeg-dir`), one run at a time (advisory lock), `lock_timeout 2s`
  per row (a row the fill pass holds is retried next run), single-row
  autocommit updates, ffmpeg `-threads 1` below normal priority.  Only
  tracks with a loudness value (types without loudness measurement get
  none); unreadable / silent tracks keep an `{error}` document.
- Task: `scripts/audio-features.ps1` every ten minutes as SYSTEM
  (`infra/scripts/register-audio-features.ps1`, IgnoreNew, priority 7,
  no UTC offset), log `logs/audio-features.log` only when it did
  something.  Import and playout do not depend on it.
- Legacy: library columns Energy / Brightness (hidden by default,
  numeric, range search; NULL::int in the playlist / block / stream /
  line-in branches of the union), Edit Track fields (digits 1..10, empty
  clears, the help icon names the measured value), smart block criteria
  `energy` / `brightness` (virtual like the country, INTEGER peer for the
  validator, `Block::audioFeatureCriterionSql`: is, is not incl. NULL,
  greater, less, range).  All raw SQL behind `fileColumnReady`, so code
  and migration may come in either order.  Propel and the Django File
  model are unchanged.

**Verification.**  16 API tests (parsing incl. -inf frames, excerpt
start, ffmpeg graph, onsets, silence, score, levels, the document; the
database pass: newest first, failures kept and retried on request, no
loudness = not measured, hand values survive re-measuring and rescaling,
dry run, command output).  Legacy probe before 0085
(`C:/Temp/optd/audio_features_probe.php`, 11/11: feed sorted by both
columns for files and all types, text search, fields hidden, criterion
SQL `FALSE`); the library page loaded with the new columns and no
console error.

**Risk.**  Low.  Nothing on air depends on it: the values are read by
smart blocks only.  A block filtering on energy before the library is
measured finds fewer tracks (tracks without a value never match) - the
first pass therefore runs right after the migration, before blocks use
the criteria.  CPU: about 0.1 s per track, one thread, below normal
priority.  Adding two library columns makes DataTables 1.13 discard each
user's saved layout once (column order, sort, rows per page - a state
with another column count is ignored); the visible columns come from the
per-type column profiles, which are keyed by column name, and stay.
Rollback: `Unregister-ScheduledTask -TaskName
RASTATIME-AudioFeatures`; `git revert` (tag `live-2026-11-14f`); the
columns may stay.

### 23.116 Tempo and Key, Stage 2 of the Audio Features (2026-11-15)

**Request.**  Stage 2 of the backlog item "Metadaten Energy, Tempo, Key,
Timbre" (operator's go 2026-11-14 together with stage 1).  A 237-track
sample (2026-11-14, the 37 tracks with a BPM tag + 200 at random) showed:
librosa on the stage-1 excerpt decoded by ffmpeg takes 0.31 s per track
(the October bench with `librosa.load` needed ~2 s); the beat tracker
alone sits on a ~5 % grid (hop 512: 117.5 / 123.0 / 129.2 ...), a
straight-line fit through the beat times removes it at no cost; 28 of
the 37 tags agree within 3 % including the octave, only 11 in the same
octave - the tags are almost all reggae written in half time, the
tracker counts double time.  Key: plausible distribution (C / G / D / A /
E major, A / E / D minor in front), unverifiable without references.
Operator's decisions 2026-11-14: (1) a separate environment is fine,
(2) the tempo octave stays as measured, (3) the key shows as "8A · Am".

**Design.**
- Environment: `.venv-features` next to the production `.venv`, created
  from the same base interpreter by `infra/scripts/install-features-venv.ps1`
  (pinned `backend/features/requirements.txt`: librosa 1.0.0, numpy,
  scipy, numba, llvmlite, scikit-learn, soundfile, soxr; ~415 MB), which
  also smoke-tests the worker.  The production environment and its
  services never import numpy / numba.
- Worker (`backend/features/tempo_key.py`, runs with `-I`): one process
  per pass, JSON lines - a ready line after the numba warm-up
  (`{"ready", "v", "librosa"}`), then one answer per job
  `{"id", "path", "start"}`.  ffmpeg decodes 30 s from the stage-1
  `start_s` at 22050 Hz mono (read-only, below normal priority);
  `beat_track` on the onset envelope, tempo = 60 / slope of a line
  through the beat times (grid tempo below 8 beats; 30..300 BPM or an
  error); key = best of the 24 Krumhansl-Kessler profiles against the
  mean CQT chroma, written as a Camelot code, with correlation, margin
  and runner-up.  OMP / BLAS / numba threads 1.
- Driver (`storage/audio_features.py`, production venv): `TempoKeyWorker`
  starts the worker (BELOW_NORMAL, no window, stderr discarded), a reader
  thread feeds a queue so the ready line (180 s) and every answer (120 s)
  have timeouts; a wrong version, a dead or mute worker is a
  `WorkerError` that ends the pass (logged once), a track's own error is
  stored.  `run_tempo_key` takes tracks with a stage-1 result and no
  current `tk` (newest first), starts the worker only when there is work.
- Storage: the answer under `audio_features->'tk'` (`v`, `src`, `at`,
  `tempo`, `bpm`, `key`, `tempo_grid`, `beats`, key correlation / margin /
  runner-up, or `{v, at, error}`).  `bpm` and the new `musical_key`
  (migration 0086: VARCHAR(3), CHECK `^(1[0-2]|[1-9])[AB]$`) follow it
  with the stage-1 rule - a column that differs from the previous `tk`
  value was set by hand (or, for BPM, came from the file's tag) and
  stays; BPM 0 (the legacy importer's "unknown") counts as empty.  The
  stage-1 write now keeps `tk` (`|| jsonb_build_object('tk', ...)`), so
  re-measuring or rescaling energy does not orphan the tempo / key.
  Re-read Tags gives the measured tempo when the file has no BPM tag
  (otherwise the empty column would count as a hand value for good).
- Runner: the same `manage.py analyze_audio_features` and task; after
  energy / brightness, in the time left of `--max-seconds`.
  `--tempo-key-only`, `--no-tempo-key`; `--ids`, `--retry-failed`,
  `--dry-run` apply to both parts; one summary line per part.  Skipped
  silently while the environment or migration 0086 is missing.
- Legacy: `StoredFile::MUSICAL_KEYS` (Camelot code => chord name, wheel
  order), `musicalKey()` (code, "8A · Am" or chord name incl. enharmonic
  spellings => code), `musicalKeyLabel()`; library column *Key* (hidden,
  text, rendered "8A · Am" from `MUSICAL_KEYS` injected by the layout
  plugin; the column filter matches a code or chord name exactly, the
  text sort walks the wheel 10..12, 1..9); Edit Track select of the 24
  keys and a BPM help text, both naming the measured value; smart block
  criterion `musical_key` as a select type (`ModifierType::MUSICAL_KEY`,
  is / is not, options via `Block::teaserCriteriaOptions`, SQL
  `Block::musicalKeyCriterionSql`, validated against the list, block
  import accepts a code or chord name).  All raw SQL behind
  `fileColumnReady`.

**Verification.**  22 tests in `test_audio_features.py` (6 new: the
document, the pass with hand / tag / zero BPM and a hand key, stage-1
re-measure and rescale keep `tk`, failures and retry, a dead worker ends
the pass, dry run, the real `TempoKeyWorker` against a fake script -
ready, answers, exit, old version, timeout, missing interpreter - and
the command with both parts) plus a Re-read Tags test; API suite 270.
The real worker through `TempoKeyWorker`: ready in 2.6 s, ~0.3 s per
track, same values as the sample.  Legacy probe before 0086
(`C:/Temp/optd/tempo_key_probe.php`, 18/18); library page without
console errors, column and select present.

**Risk.**  Low.  Nothing on air reads tempo or key; smart blocks do.
The worker is a separate process at below normal priority with one
thread (~300 MB while a pass runs, ended after it).  A broken
environment only skips tempo / key.  Adding the *Key* column makes
DataTables 1.13 discard each user's saved order / sort / page length
once (visibility stays, as in §23.115).  The tempo octave follows the
beat tracker (reggae mostly at double time) - by decision, documented in
the manual.  Rollback: `git revert` (tag `live-2026-11-15`), remove
`.venv-features`; the column may stay.

### 23.117 Audio Features per Track Type (2026-11-15)

**Request.**  Operator 2026-11-15, during the first tempo / key stock
pass: tempo, key, brightness and energy are only needed for tracks of
the track type *Music*.  Stage 1 (§23.115) had measured every track with
a loudness value - 24,209 music tracks and 674 others (jingles, shows,
recordings, news, tracks without a type) - and the stock pass of stage 2
(§23.116) was measuring them too.  Operator's decisions (asked
2026-11-15): (1) a checkbox per track type rather than a fixed code,
(2) the values already measured for other types are removed, (3)
tracks without a type are not measured.

**Design.**
- Migration 0087: `cc_track_types.analyze_audio_features BOOLEAN NOT
  NULL DEFAULT FALSE`, set TRUE for the code `music`; a new type starts
  without it.
- One selection rule (`audio_features.SELECTED_TYPE`, legacy
  `Application_Model_Tracktype::featuresOnSql`):
  `COALESCE((to_jsonb(type)->>'analyze_audio_features')::boolean,
  type.code = 'music')` - before the migration the stock music type
  stands in, so code and migration may come in any order (as §23.110).
  Both pending queries (energy / brightness, tempo / key) carry it,
  `--ids` as well; a track without a type never matches.
- `analyze_audio_features --clear-unselected` (with `--dry-run`): for
  tracks with a measurement whose type is not selected, energy,
  brightness, BPM and key go back to NULL where they still equal the
  measurement, `audio_features` becomes NULL; a value set by hand or a
  BPM tag (differs from the measurement) stays.  Not part of the
  regular task on purpose - unticking a type by mistake must not empty
  smart blocks with energy / key criteria on air; ticking it again
  re-measures what was cleared.  Edge case: a BPM tag that happened to
  equal the measured tempo is cleared too (Re-read Tags restores it).
- Legacy: Settings → Track Types checkbox *Analyze audio features* with
  help (shown once the column exists), saved by `Tracktype::save`; the
  Edit Track help of BPM / Key / Energy / Brightness names the setting;
  DE / FR / ES strings.

**Verification.**  2 new tests (only analysed types and `--ids`, the
'music' fallback with the column dropped inside the test transaction;
clearing keeps hand and tag values and is idempotent), API suite 272.
Probe `C:/Temp/optd/tracktype_features_probe.php` before 0087: 7/7
(data, getter, selection = music, form without the field, help texts,
.mo).  Live 2026-11-15: dry run 674 tracks, 0 hand values; rows saved to
`C:/Temp/optd/clear_unselected_backup_2026-11-15.json`, then cleared;
per type afterwards only *Music* holds values.  The stock pass was
stopped at 13:28 and restarted music-only at 13:40 (~0.3 s per track);
it finished at 15:24: all 24,209 music tracks have tempo and key, 0
failures, ~0.28 s per track.  Keys: D, G, Em, C, A, Am in front, 54 %
major; tempo median 121.6 BPM (middle half 106-136).  32 BPM tags or hand
values that differ stayed (17 an octave apart, 6 within 3 %, 9 other).
Migration 0087 ran at 13:45; the operator ticked *Jingles* as well, the
task measures them after the stock pass.

**Risk.**  Low.  Nothing on air reads the values; smart blocks do, and
music keeps all of them.  Before 0087 the behaviour equals the default
after it.  Rollback: `git revert 7bf1f8b2` (tag `live-2026-11-15c`); the
cleared values can be re-measured (`--ids ...` after ticking the type)
or restored from the JSON backup; the column may stay.

### 23.118 Off Air Text after 5 s of Silence, Line-In Connected at the Gate (2026-11-16)

**Finding.**  Found 2026-11-16 in the title history of the public relay
while analysing missing station logos: " - Back on air soon" at 08:15
(line-in show start), and on public title lists at nearly every news
hour.  Two causes:
- *Off Air text.*  The `scheduled` fallback marked the silence off-air
  at once on every fall into `silence_fallback` (`scheduled_offair`);
  only `bus_arm_scheduled` re-checked after 0.5 s (since 2026-11-02).
  A planned hand-over falls into silence for a few ms or a second:
  10:01 PLAYOUT opened the web stream gate exactly at the end of the
  news intro ("0.93 s of audio left - the gate opens in 0.93 s", gate
  10:01:05.986), the queue ran dry a few ms earlier, and ICY title and
  Live Text read "Back on air soon" for ~140 ms.  2026-11-15/16: 17
  falls into the silence arm, mostly at hh:01:05.
- *Line-in start gap.*  PLAYOUT pre-warms a line-in 15 s ahead
  (`linein_start_http`, feeder streaming at once), yet Liquidsoap
  opened the decoder 1-2 s AFTER the gate opened (08:15:00.085 ->
  08:15:02; the same at all seven line-in starts 2026-11-13..16).  The
  fresh `input.http` inside `source.dynamic` (2026-10-21) only starts
  when something pulls it; with the gate closed nothing did.  The web
  stream has its `buffer()` bridge with its own clock for this, the
  line-in had nothing.

**Design.**
- Template: `offair_after()` replaces the immediate mark.  It bumps a
  sequence number and checks 5 s later (`offair_delay = 5.0`, fixed,
  operator decision) that it is still the newest check, that the bus is
  still on the scheduled arm (`bus_on_scheduled`) and that the queue is
  still empty; only then `offair_mark()`.  `scheduled_keep` (a track
  takes over) bumps the sequence and so cancels a pending check.
  `bus_on_scheduled` starts true (the first selection fires no
  transition and is always the scheduled arm); every live arm wrapper
  sets it false, `bus_arm_scheduled` sets it true and calls
  `offair_after()` when the queue is empty (the 0.5 s re-check is gone).
  The bus check matters: a mark inserted while a live arm is on air
  would wait in the unpulled silence arm and surface at the next short
  gap.  The start-up mark stays immediate.  The Live Text follows (it is
  built from the same metadata).
- Line-in block: `output.dummy(id="linein_http_warm", fallible=true,
  linein_http_raw)` pulls the armed input from `linein_http.start` on,
  so the pre-warmed input is connected when the gate opens.  No buffer,
  no added latency; with nothing armed (`source.fail()`) it idles.

**Verification.**  Playout suite 927 passed / 2 skipped (render tests
for the delayed mark, the flags in all arms, the warm output).  Production
render with the live settings into a temp file
(`C:/Temp/optd/prod_render_check.py`): `liquidsoap --check` rc 0 for both
scripts, the diff against the live script is exactly these changes,
standby unchanged.  Replica of the off-air logic
(`C:/Temp/optd/offair_delay_probe/`, the rendered block copied): track
ends, live arm 1 s later -> no mark; live arm leaves with an empty queue
-> mark after 5.0 s; 2 s gap between two tracks -> no mark, after the
last one 5 s.  Line-in replica (`C:/Temp/optd/linein_warm_probe/`, the
production line-in block with a harbor test mount, own ports): without
the output the pre-warmed input stays "stopped" and connects at the
gate; with it "connected" 8 s before the gate and the switch in the same
second.  Stop after air, two slots in a row, replacement of an on-air
input and a show end with the feeder stopped first: no zombie.  Two edge
cases: a pre-warmed input stopped before it was ever on air (pre-warm
undone) does not reach "stopped" within the 5 s drain and stays a
"stopping" zombie - the same harmless state every line-in end reaches
today (2026-11-15 00:00, 17:00, 19:00, 2026-11-16 10:00); a start within
that drain waits for it (up to 5 s).

**Rollout.**  A PLAYOUT restart writes the new script; Liquidsoap loads
it at its next restart (nightly / planned restart), no manual Liquidsoap
start.  Acceptance: the next line-in starts (decoder open vs. gate in
the Liquidsoap / PLAYOUT log, no `Switch to silence_fallback` at the
start) and the news hours (no "Back on air soon" in the Live Text and in
the public title history).

**Risk.**  Low (off-air) / medium-low (line-in): a script error is caught
by `--check` before; wrong off-air logic is cosmetic; the warm output
could change stop behaviour in a path the probe did not cover - worst
case a silent line-in slot, which the dead-air alert reports.
Rollback: revert the commit (tag `live-2026-11-16`), PLAYOUT restart,
Liquidsoap restart in a quiet moment.

### 23.119 Early Show-DJ Login, 5 Minutes Before the Show (2026-11-16)

**Request.**  Operator 2026-11-16 after a test of the DJ function from a
school: the encoder tried from 10:00:52 every ~2 s (157 refusals
"not-host", not counted), was accepted at the show start 10:07:00 and on
air only at 10:07:05 (harbor pre-buffer 5 s).  Decision: a host of the
NEXT show may connect up to 5 minutes early (fixed), stays off air until
the show starts, and the header shows "waiting until ...".

**Findings that shaped the design.**
- Liquidsoap runs the harbor auth BEFORE it checks whether the mount is
  taken (`harbor.ml handle_source_request`: auth, then `relay` ->
  `Mount_taken`).  A hold set in the auth would let a refused early login
  hold the DJ who is on air, so the gate is set in `on_connect`.
- `input.harbor` is an active source: it keeps reading while no arm pulls
  it (`output` per clock cycle), so a waiting DJ needs no extra output.
- PLAYOUT treats a connected show DJ as on air (`_dj_on_air`: exact-time,
  pre-warm and track-end holds are skipped; a removed row kicks the DJ).
  A waiting DJ must not trigger that before the start.

**Design.**
- Legacy `ApiController::checkLiveStreamAuthAction`: the show rules moved
  into `showLoginMatches()` (unchanged: hosts with station logins or the
  custom live login; reason `bad-password` / `not-host`).  If the show on
  air does not match and the caller sends `early=1`, the next episode
  starting within `EARLY_SHOW_LOGIN_SECONDS` = 300
  (`Application_Model_Show::getShowStartingWithin`, deleted episodes
  excluded) is checked; a match answers 200 + `icecast-auth-user: 1` +
  `X-Rastatime-Hold-Until: <unix start>`.  Refusal reason: a host name
  with a wrong password counts (`bad-password`), otherwise `not-host` /
  `no-show` as before.  `early=1` guards the rollout order: an older
  PLAYOUT would put an early DJ on air at once.
- PLAYOUT `dj_auth.py`: posts `early=1`; an accepted show login with a
  hold answers `ok <unix time>` (a hold more than 600 s ahead refuses the
  login; `hold_until_from`).  `SourceSwitcher`: `on_show_connect(hold)`
  keeps the state SCHEDULED until the hold (timer re-evaluates at the
  start -> SHOW), a disconnect while waiting fires no callback (no DJ-off
  resume), `/source-event ...&from=` carries the hold, `/source-state`
  reports `show_hold_until`, the telnet reconciler reads
  `var.get show_dj_from` (PLAYOUT restarted while a DJ waits).
- Liquidsoap render (only with the PLAYOUT login check and a show harbor):
  `show_dj_hold_pending = ref(0.)`, `show_dj_from =
  interactive.float(...)`.  The auth parses `ok <n>` into the pending
  value (static fallback: 0); `show_dj.on_connect` moves it into
  `show_dj_from` and posts it, `on_disconnect` resets it; the show arm is
  `source.is_ready(show_dj) and time() >= show_dj_from()`, so Liquidsoap
  opens it at the start on its own (no PLAYOUT timing at the boundary).
  `rastatime_source_event` takes the hold as a third argument.
- Dashboard: `Preference::GetPlayoutSourceState` reads `show_hold_until`;
  `GetSourceSwitchStatus('live_dj')` stays off while waiting;
  `getCurrentPlaylist` / the layout pass `live_dj_waiting` ("waiting until
  10:07", user time zone); `dashboard.js` shows it in place of "Show
  Source" (the 170-px status block has no room for a line), full text in
  the tooltip, italic accent colour.  DE / FR / ES strings.

**Verification.**  Playout suite 942 passed / 2 skipped (new
`test_early_show_login.py`; harbor render tests incl. `liquidsoap --check`
with both harbors).  Legacy probe `C:/Temp/optd/early_dj_auth_probe.php`
(temporary user / show / episode in a rolled-back transaction): 17/17 -
next episode found within 300 s, not outside, not when started or deleted;
host / custom login rules; the whole action: early host login 200 + hold =
episode start, wrong password 401 bad-password, no `early=1` -> no early
login, stranger 401 not-host, 6 min ahead refused.  Replica probe
`C:/Temp/optd/early_show_probe/` (the rendered auth, show harbor, events
and gated arm in a temporary Liquidsoap, a fake PLAYOUT, ffmpeg as
encoders): early DJ connected 12:59:02, programme on until the hold, on
air 12:59:15 at the hold; a DJ on air, an early login accepted by the auth
but refused with 403 (mount taken) -> gate stays 0, the DJ on air stays;
an early DJ leaving while waiting -> gate 0, source event off.  Production
render into a temp file: `--check` rc 0, diff exactly these changes,
standby unchanged.  Browser: the label shows "wartet bis 13:07" in 100 px
without overflow, the row height unchanged.

**Rollout.**  The legacy part is live at once but inert until PLAYOUT
sends `early=1`.  A PLAYOUT restart writes the new script and (changed
script at the playout start) restarts Liquidsoap at once - about 10-15 s
off air, so in a quiet moment.  Apache restart for the translations.
Acceptance with a planned school test (connect 3-5 min early).

**Risk.**  Medium (top-priority arm).  Failure modes and guards: DJ on air
too early (gate not applied) - render tests + replica; DJ not on air at
the start (gate never opens) - Liquidsoap opens it by time, dead-air alert
as the net; DJ on air held by a refused early login - excluded by setting
the gate in `on_connect`, replica S2.  Residual: two DJs connecting in the
same instant could swap their pending holds (negligible).  Limitation: one
client per mount, so nobody connects early while the DJ of the show on air
is connected.  Rollback: revert (tag `live-2026-11-16b`), PLAYOUT restart.

**Addendum 2026-11-17 - the waiting DJ replaced the playing item.**  The
first test (an early login 5 min before a show) showed "waiting until" as
planned, but the header's ON AIR light went off and on during the wait.
Cause: `Application_Model_Schedule::_getSource()` (Master > Show >
Scheduled for the play-order lookups) asked `GetSourceStatus('live_dj')`,
i.e. *connected*.  While the DJ waited it reported the show source, and
`getPreviousCurrentNextMedia()` replaced the playing item with the
`<show> - Live stream` placeholder (`media_item_played` false); the
switch was correctly off, so the dashboard light had no source and went
dark after its 4 s grace - and lit for a few seconds at each track change,
when the browser advanced to the next track locally until the next poll.
The same placeholder reached the header title, the now-playing widget and
live-info / live-info-v2.  Fix: `_getSource()` uses
`GetSourceSwitchStatus('live_dj') == 'on'` (connected and not waiting),
the rule the switch already followed; master unchanged.  From the hold on
everything shows the live stream as before.  `Preference` keeps its
per-request source-state cache in a static property with
`setPlayoutSourceState()` for CLI probes.  Probe
`C:/Temp/optd/source_state_probe/source_probe.php` 21/21 (nobody, waiting,
on air, hold passed, master with and without a waiting DJ, dashboard
data, live-info, real playout).  Legacy PHP, live without a restart;
risk low (display and read APIs only, not the audio).  Rollback: revert
(tag `live-2026-11-17`).

### 23.120 Show Types (2026-11-16)

**Request.**  Operator 2026-11-16: Analytics -> Programme Minutes counted a
show as a repeat when it was set up as "Repeat of another show"
(`cc_show.repeat_of_show_id`, §23.65), so counting depended on the content
copy feature.  Wanted: a show type per show (dropdown), the list kept in
the settings, repeats counted by the type only; the values the station
had typed into the genre field (Musik / Music, Live, Aufzeichnung,
Wiederholung, News, Partnershow - 356 of 853 shows) moved into the type,
the genre emptied for real genres.  Decisions: the list on the Track Types
page, renamed "Track/Show Types"; start list Musik, Live, Aufzeichnung,
Wiederholung (counts as repeat), News, Partnershow; Music and Musik ->
Musik; genre emptied after the transfer.

**Design.**
- Migration 0088: `cc_show_types` (id, code unique 16, type_name 64,
  counts_as_repeat, sort_order), seeded with generic English defaults
  (Music, Live, Recording, Repeat - counts as repeat -, News, Partner
  show; a station renames them); `cc_show.show_type_id` -> cc_show_types
  ON DELETE SET NULL, indexed.
- `Application_Model_Showtype` (raw SQL; `ready()` checks the table, the
  show column is read through `to_jsonb`, so code and migration may come
  in any order): list with usage counts, save with validation (code
  lower-cased, unique, `[a-z0-9_-]{1,16}`; label 1-64; order integer),
  delete, `forShow` / `setForShow`, `idByLabel` (label or code). A new
  class: the legacy autoload is a Composer classmap, so
  `composer dump-autoload` is part of the rollout.
- Settings -> Track/Show Types (menu renamed, DE "Track-/Show-Typen"):
  below the track types a server-rendered panel
  (`tracktype/showtypes.phtml`, `showtype.js`, delegated handlers because a
  track type save replaces `#content`), actions
  `TracktypeController::save-showtype` / `remove-showtype` (ACL resource
  `tracktype`, CSRF by the global jQuery header).
- Edit Show -> What: select **Show Type** (with help icon) after Genre,
  shown once the table exists; populated by `ShowFormService`, stored by
  `ShowService` (only when the field was sent), kept in show templates;
  Import / Export column `show_type` (label or code; unknown = row error,
  like an unknown timezone).
- Programme Minutes: `is_repeat = show_types.counts_as_repeat` (before 0088
  nothing is a repeat; the page says so); new grouping **Show type** (the
  default once the types exist), a show type column in the show list and
  in both CSVs.  "Repeat of another show" stays the content copy (People
  Involved and archiving: see the addendum below).
- `manage.py transfer_genre_to_show_type` (core app): `--map GENRE=TYPE`
  (label or code; without a map the genre must equal a type's label or
  code), `--clear-genre`, `--overwrite`, `--dry-run`, `--backup PATH`
  (JSON of id, name, genre, type before the change); one transaction.

**Verification.**  API suite 276 (4 new command tests: dry run, label /
code match, map + clear + backup + typed shows + overwrite, bad maps);
migration baseline (leaf 0088, 112 nodes, 87 legacy).  Legacy probe
`C:/Temp/optd/showtype_probe.php` 28/28: the migration SQL inside a
rolled-back transaction (lock held 0.9 s) - seeded order, validation,
update, show type stored / read / unknown id, panel count, form select
with help icon, settings panel, report row / repeat flag / grouping /
untick, delete leaves no type; rolled back.  Before 0088 (live): report
without repeats and with the hint, no form field, the panel hint.  2026
own productions, old rule (Repeat of) vs. new rule (genre "Wiederholung",
the future type): identical - 7,407 min first broadcasts, 1,766 min
repeats, 0 shows classified differently.  Browser: menu "Track/Show
Types", track type list intact, show type panel; Programme Minutes page
with the new heading, column and hint.

**Rollout.**  Migration 0088 (operator), Apache restart (translations);
`composer dump-autoload` already run on the studio PC.  Then the
transfer: dry run, rename the four seeded labels to the station's terms,
`--map Musik=music --map Music=music --map Live=live --map
Aufzeichnung=recording --map Wiederholung=repeat --map News=news --map
Partnershow=partner --clear-genre --backup ...`.

**Risk.**  Low to medium, nothing on air reads it.  Failure modes: show
save broken (probe, field only sent when present), report figures shift
(identical for 2026), a wrong transfer (dry run, JSON backup, one
transaction).  Rollback: revert (tag `live-2026-11-16c`); the table and
the column may stay; the backup restores genre values.

**Addendum 2026-11-16 (operator): People Involved and the CBA archiving
follow the show type too.**  `Application_Model_Showtype::repeatSql($alias)`
is the one rule (a show whose type counts as a repeat); before migration
0088 it falls back to `repeat_of_show_id`, so an update never archives
repeats by mistake (Programme Minutes keeps "no repeats" before 0088, as
documented).  Used by `ArchivingService::episode()` (`repeat_show` ->
state *never*), `plannedEpisodes()` (the archive status page) and
`participantsReport()`; the worker's own candidate query
(`backend/rastatime_worker/archive_auto.py`, `repeat_filter()`, cached
table check) uses the same condition - the worker reads it after its next
restart.  Effect checked before: the shows where old and new rule differ
are six old test shows with "Repeat of" and no type (no future episodes,
no auto archive) and three "Wiederholung" shows without "Repeat of" (no
auto archive, not own productions) - no change in archive or people
counts today.  Probe `C:/Temp/optd/archive_repeat_probe.php` 6/6, worker
test, live read of the candidate query (0 candidates).  "Repeat of" stays
the content copy (RepeatFillService, Auto DJ) only.

**Addendum 2026-11-16 (operator): Show Types is a menu item of its own.**
The panel moved from the Track Types page (briefly "Track/Show Types") to
Settings -> **Show Types** directly below Track Types
(`TracktypeController::showTypesAction`, view `tracktype/show-types.phtml`
rendering the same `showtypes.phtml`; ACL resource `tracktype`); the menu
item Track Types has its old name again (DE translation corrected to
"Track-Typen").

### 23.121 The Show Source Ends with the Show (2026-11-18)

**Finding.**  2026-11-17: a school streamed 09:45-10:00 over the Show
Source and stopped sending about one second after the hour.  The harbor
played out its 5-s buffer and needed its 5-s timeout to notice
(10:00:06.2).  Until then the hour jingle was held back behind the DJ;
PLAYOUT then resumed it at second 6 of 10.  The next show lost its
opening.  Root cause: the schedule builder emits `switch_off` /
`kick_out` ActionEvents at the end of a live show, but the scheduler
never handled ActionEvents (they count under "other") - nothing ended a
Show Source at the boundary.  Operator Go 2026-11-18.

**Design.**  Mirror image of the early login (§23.119): there a Unix
time opens the show arm, here one closes it.

- *Legacy* (`ApiController::checkLiveStreamAuthAction`): an accepted
  show login answers `X-Rastatime-On-Air-Until` (Unix time) and
  `X-Rastatime-On-Air-Instance`.  `liveChainEnd()`: the end of the
  episode the login goes on air for (the running one, or the upcoming
  one of an early login); when the episode that starts in the very same
  instant accepts the same user and password (`showLoginMatches`), the
  end of that one, and so on (at most 12).
- *PLAYOUT `dj_auth`*: answers `ok <hold> <until> <instance>`
  (`on_air_until_from` trusts an end up to 48 h away; otherwise no end).
  The listener keeps the episode (`SourceSwitcher.note_show_grant`) and
  hands Liquidsoap `ok <hold> <until>`.
- *Liquidsoap*: the auth parses both numbers into
  `show_dj_hold_pending` / `show_dj_until_pending`; `on_connect` moves
  them into `show_dj_from` / `show_dj_until` and posts `from=` and
  `until=`.  Show arm: `source.is_ready(show_dj) and time() >=
  show_dj_from() and (show_dj_until() <= 0. or time() < show_dj_until())`.
  The hand-back uses `bus_dj` as before: the programme starts at once,
  the DJ fades out under it.
- *`SourceSwitcher`*: `_show_until`; SHOW only while `now < until -
  SHOW_END_LEAD_SECONDS` (0.5 s).  The lead makes PLAYOUT treat the first
  row of the next show - whose start timer fires at the boundary - as
  ordinary scheduled content instead of holding it back behind the DJ.
  That transition carries `last_transition_reason = "show-end"`;
  `PlayoutScheduler.switch_audio_source` then does NOT resume (a resume
  would push the last half second of the row under the live show).
  `SHOW_END_KICK_AFTER_SECONDS` (1.5 s) after the end
  `show_end_callback` runs `kick_dj_source("show")`.  A DJ found
  connected after the end (PLAYOUT restarted across it) is disconnected
  at once.
- *Moved end*: every schedule refresh calls
  `PlayoutScheduler.follow_show_end()` while a show DJ with a known
  episode is connected - one `get_show_instance`, and on a change
  `engine.show_dj_until_set()` (`var.set show_dj_until`) plus
  `switcher.set_show_until()`.
- The Master Source has no end.  A login accepted by the static harbor
  password (PLAYOUT unreachable) has none either.

**Gates are not reset on disconnect (fix found by the replica probe).**
`on_disconnect` used to clear `show_dj_from` (and, in the first draft,
`show_dj_until`).  The harbor stays ready while its buffer drains, so
the reset reopened the arm for the buffered seconds: a DJ cut at the
show end came back on air after the disconnect, and - since §23.119 - a
DJ who left while waiting went on air for the first time.  Both values
now stay until the next `on_connect` sets them anew.

**Verification.**  Playout suite 967 passed (25 new in
`test_show_source_end.py`: headers, answers, switcher timeline with real
timers, grant binding, moved end, listener, reconciler, no resume,
`follow_show_end`, engine).  Legacy probe
`C:/Temp/optd/show_end_auth_probe.php` 16/16 in a rolled-back
transaction (chain over two shows of one host, a gap, a deleted
follower, the whole action), the early-login probe still 17/17.
Liquidsoap 2.4.6 type-checks the render.  Replica
`C:/Temp/optd/show_end_probe/run_show_end_probe.py` (own ports, fake
PLAYOUT, ffmpeg DJ, arm changes logged per frame): the arm closes 0.02
to 0.08 s after `until` for `ok 0 <until>`, `ok <hold> <until>` and an
end moved over telnet; `show_dj.stop` ends the encoder; after the kick
the arm stays closed; `ok` without an end behaves as before; a waiting
DJ who leaves never goes on air.  NOT covered end to end: the real
PLAYOUT scheduler at a real boundary (the first row of the next show
starting behind a still-connected DJ) - acceptance with a test show.

**Risk.**  Medium: the change sits in the on-air path of live shows.
Nothing changes for file shows, webstreams, Line-In and the Master
Source; a show DJ who disconnects on their own goes the old way.  Worst
case of a fault: a DJ is cut at a wrong moment or not at all (the old
behaviour).  Rollback: `git revert` (tag `live-2026-11-18`) and a
PLAYOUT restart (the script changes back, Liquidsoap restarts with it).

#### Addendum 2026-11-18 - the paused queue (first acceptance failed)

**Finding.**  Acceptance 10:00 with a test DJ who connected at 09:58:37,
one second after a track had started, and stayed connected.  The show
part worked to the second: switcher SHOW -> SCHEDULED at 09:59:59.5
without a resume, the hour jingle pushed at 10:00:00.2, the client
disconnected at 10:00:01.5, the reconnect refused.  On air, however,
the previous show's track played from 10:00:00 to 10:01:06 in place of
jingle, teaser and intro.

**Cause.**  The bus is a `switch(track_sensitive=false)`: an arm that is
not selected is not pulled.  Under a DJ the request queue therefore
stands still - the track that was on air at the takeover stays the
queue's current request at the position it had, and `cross` keeps the
3 s it had read ahead.  The moment the show arm closes, the scheduled
arm is pulled again and that track simply continues; the next show's
first row has no file predecessor in the scheduler's books (its STOP ran
under the DJ and only cleared the bookkeeping), so it is pushed
*without* a skip - behind the old track.  The old way back (the DJ
disconnects, `_resume_scheduled_locked` pushes the row with an offset
and skips) replaced the paused request as a side effect; §23.121 took
the resume away at the show end and with it the skip.

**What the replica showed** (`C:/Temp/optd/show_end_probe/queue_probe.py`:
the real `request.queue_sync`, track gain, `cross` + `rt_transition` and
fallback block of the rendered script, a 220-Hz "DJ" behind a switch
with the real `bus_dj` transitions, the bus written to a WAV and read
back per 50 ms):

- R0 reproduces the failure.
- A skip sent while the queue is paused is taken when the arm is pulled
  again, but the 3 s in `cross` still go on air (R1-R3) - `cross` hands
  them to the transition function as the old track, or plays them out
  when no next track is there.
- Push first, with a shape that cuts the old side, then skip (R4/R5):
  the new track starts in the same 50-ms window in which the arm
  returns, the old tail is limited to 50 ms; without a paused request
  the skip is a no-op and the pushed track plays.
- A filler shorter than the cross buffer does not work: `cross` takes
  its "track shorter than the crossfade" path and plays the old tail in
  full (R6); a 3.2-s filler ends in the queue 0.2 s after its start and
  a track pushed later waits behind what `cross` still holds (R8).  A
  10-s filler is still the current request when the next file row comes
  (R12 gap, R13 a live arm on air after 1 s) and has drained when it
  ran out (R14).

**Design.**

- `PlayoutEngine.replace_paused(uri, ..., queued_ahead, skip)`
  (`LiquidsoapPlayoutEngine`): cancel a pending deferred stop,
  `scheduled.flush`, the shape `PAUSED_CUT_SHAPE = "show_skip/both"`
  (new side at full level at once, old tail `max_duration` 0.05 s),
  push, `scheduled.skip`.  The engine's mirror goes to STOPPED / nothing
  current; with `queued_ahead` the request id is kept for
  `adopt_queued`.
- `PlayoutScheduler._hand_over_at_show_end_locked()` runs in the
  show-end branch of `switch_audio_source` - half a second before the
  end, while the show arm still holds the air.  It clears a row that is
  still current and the queue-ahead bookkeeping, then:
  - **a file row starts at the end** (start within
    `SHOW_END_FIRST_ROW_WINDOW_SECONDS` = 0.5 s, start timer alive):
    `replace_paused(row)`, `_queued_ahead = (key, row)`, chain lag =
    boundary - row start.  The row starts in the frame Liquidsoap closes
    the show arm - exact to the frame instead of timer + telnet - and
    its own start timer takes the existing adopt path (no push, no skip).
  - **no file row** (webstream, line-in, another DJ, a gap):
    `replace_paused(filler, queued_ahead=False)` with
    `PAUSED_FILLER_SECONDS` = 10 s of silence (a WAV written once into
    the cache directory, labelled `icy_hide` like a jingle) and
    `_paused_leftover = True`.
- `_start_over_paused_leftover()`: the first file start with no file
  predecessor after a filler replaces it the same way - asks
  `scheduled.remaining`, skips only when more than
  `PAUSED_LEFTOVER_SKIP_SECONDS` (1 s) is left (an idle queue would lose
  the track just pushed; when the engine cannot be asked the clock
  decides), adopts, and only then closes the live predecessor's gate,
  so the track starts in the frame the scheduled arm comes back.
- `_on_file_start_impl` waits for a hand-over in progress
  (`_show_end_handover`, a few telnet commands).
- The DJ-off resume of a file row passes `PAUSED_CUT_SHAPE`: the paused
  rest used to be mixed with the resumed track in whatever shape was set
  last.
- A fresh Liquidsoap instance clears `_paused_leftover`.
- A hand-over that was held up past the end (scheduler lock) finds the
  next show's first row already started - pushed behind the paused
  request - and resumes it over the paused queue (offset, cut, skip).

**Verification.**  Playout suite 985 passed (18 new: the telnet order of
`replace_paused`, its bookkeeping and failure paths; first file row
queued and adopted; filler for no row / a row 2 s later / a dead timer /
a live item, the WAV itself; fallback to the filler; never raises; the
five skip decisions of the leftover start and its order
replace-adopt-close; the cut on resume; a hand-over held up past the
end resumes the row that has started).  `engine_probe.py` drives the
same replica with the real engine class and the real filler: E1 file
row at the end, E2 filler + live arm + first file row, E3 filler run
out, E4 resume - in each the next track starts in the window in which
the arm returns and the old track is audible for at most one 50-ms
window.  The rendered script is unchanged.

**Second acceptance 2026-11-18 12:00 (live).**  The test DJ joined
mid-track at 11:55:21 and stayed connected.  11:59:59.5 SHOW ->
SCHEDULED, 11:59:59.8 `paused queue replaced` with the hour jingle,
12:00:00 Liquidsoap: `rt_cross show_skip/both: <paused track> -> <hour
jingle> (tail 2.98 s)`, the row's start timer adopted it (`takes over
from '-'`), kick at 12:00:01.5, the reconnect refused.  In the 24/7
recording the jingle's envelope starts at 12:00:00.1 (0.25-s windows
against the file: spread 1.9 dB from second 2 on; the first second
carries the DJ fading out under it); teaser and intro on their rows.
The same test showed the resume cut live: the DJ's connection stalled
at 11:57 and the resume ran `show_skip/both` into the row's position.

**Known limits.**  (1) A file row that starts between 0.5 s and 10 s
after a show end without a file row at the end replaces the filler at
its own start - fine - but one that starts in the filler's last 3 s
waits for it to run out.  (2) A DJ who disconnects on their own while
nothing is to be resumed (the row ended under the DJ, or a live item is
current) still leaves the paused track in the queue; it comes back when
the scheduled arm is pulled.  Same remedy, not built - BACKLOG.

**Risk.**  As above; additionally a fault in the hand-over is caught and
logged, the next show then starts on its own timers as in the first
build.  Rollback: `git revert` (tag `live-2026-11-18b`) and a PLAYOUT
restart.

### 23.122 The Schedule Keeps Running under a DJ - Stage 1 (2026-11-19)

**Finding.**  The bus is `switch(track_sensitive=false, ...)`, and a
switch does not pull an arm it has not selected.  Under a DJ the request
queue therefore stood still: the track that was on air at the take-over
stayed paused where it was, the cross operator kept the 3 s it had read
ahead, and PLAYOUT only book-kept the file rows.  Every hand-back had to
repair that state: a resume with an offset when the DJ left
(`_resume_scheduled_locked`), a replacement of the paused queue when the
show source ended with its show (§23.121 addendum).  Two findings in two
days came out of it - the track from the take-over on air for 66 s
(2026-11-18 10:00) and 2.5 s of it while a DJ's connection stalled
(11:57: the harbor buffer ran dry before the timeout reported the
disconnect) - and a third one is in the backlog (a DJ who leaves while
nothing is to be resumed).

**Idea.**  Keep the scheduled chain running under the DJ, unheard, in
step with the rows.  Then nothing is ever paused, and the hand-back is
the bus switch alone: the programme is on air at its position in the
frame the DJ arm closes.

**Decision (operator Go 2026-11-19).**  Stage 1: file rows only, behind
an environment switch for the trial; the switch goes away once the
behaviour is accepted.  Stage 2 (keep a pre-warmed line-in open under a
DJ) and stage 3 (keep a webstream connected under a DJ - needs its own
silent consumer and touches the watchdog and the latency) are deferred.

**Switch.**  `RASTATIME_SCHEDULE_UNDER_DJ` in the environment of
RASTATIME-PLAYOUT (`liquidsoap_config.schedule_under_dj_enabled()`;
"1" / "true" / "on" / "yes").  `__main__` hands it to the renderer and
to the scheduler, so script and scheduler always change together; the
changed script makes the PLAYOUT restart restart Liquidsoap once.
Without the switch the rendered bus block is byte-identical to the one
before (checked against the running script).

**Liquidsoap.**  `_render_bus_source_block(..., schedule_under_dj=True)`
appends, behind the bus switch:

```
def bus_dj_on_air() =
  (source.is_ready(master_dj)) or (source.is_ready(show_dj) and time() >= show_dj_from() and (show_dj_until() <= 0. or time() < show_dj_until()))
end
scheduled_under_dj = switch(id="scheduled_under_dj_gate", track_sensitive=false,
  [(bus_dj_on_air, scheduled)])
output.dummy(id="scheduled_under_dj", fallible=true, scheduled_under_dj)
```

The conditions are the ones of the DJ arms that exist, built from the
same strings, so the consumer pulls exactly while a DJ arm is selected:
not during an early show login that still waits (the bus itself pulls
the programme then), and not after the show's end.  A source with two
consumers in one clock produces each frame once, so the 1-s fade of the
outgoing programme at the take-over and the consumer do not double the
speed.  The same construction has kept the line-in warm since
2026-11-16 (§23.118).  The bus switch replays the metadata of the
running track when it comes back to the scheduled arm
(`replay_metadata`, default), so the stream title follows without a
push; under the DJ nothing of the hidden chain reaches the bus.

**PLAYOUT** (`PlayoutScheduler(schedule_under_dj=...)`).

- `_dj_pauses_files()` = a DJ is on air and the switch is off.  It
  replaces the plain DJ check where file rows are concerned: the
  short-circuit in `_on_file_start_impl`, `_on_file_queue_ahead`,
  `_wait_for_exact_time`, `_let_file_run_out`, the engine part of
  `_on_stop` for a file row, and `_close_predecessor_source`.  With the
  switch a file row under a DJ runs through the very code of a row
  without a DJ.
- Webstream and line-in rows are still held back under a DJ and start
  at the DJ-off resume.  New with the switch: a file row in front of
  them is ended in the unheard chain when they are due
  (`_end_file_under_dj`: queue-ahead book-keeping cleared,
  `engine.stop()`), and a file row behind them closes their source like
  any file start - a live arm outranks the scheduled arm and would
  otherwise take the air at the hand-back.
- `_file_chain_in_step(what)` - asked at every hand-back, not assumed.
  `scheduled.remaining` is the audio left in the queue's current
  request; the queue runs the cross read-ahead (3 s) in front of the
  air and reports 0 once the request is in the cross tail or cross has
  pulled the successor.  With a file row on air the value must fit the
  row's audio end (`_file_audio_end`: rows + chain lag) minus the
  read-ahead within `UNDER_DJ_STEP_TOLERANCE_SECONDS` (1.5 s); without
  one the queue must be idle.  A queue that stood still is off by the
  DJ's time on air.
- DJ off (`_resume_scheduled_locked`, file row): in step - nothing is
  pushed.  Not in step - a warning, then the resume of 0.152 (offset,
  cutting shape).
- Show end (`_hand_over_at_show_end_locked`): in step - nothing is
  replaced; the last row of the ending show and the first row of the
  next one hand over like at any show boundary (queued ahead, cut or
  held by the boundary rules).  Not in step - a warning, then the
  replacement of 0.152 (first file row or the silent filler).

**Verification.**
- `under_dj_probe.py` (evaluation): the real queue / cross block with a
  switched "DJ" - the remaining time runs on in real time under the DJ,
  a track queued ahead crosses unheard, the hand-back has the running
  track on air at once and replays its title, a 2.5-s stall shows the
  programme at once, an empty queue stays silent and the next push
  starts at once.
- `under_dj_real_probe.py` (the code under test): the real harbor block
  with a DJ fed by ffmpeg, the real queue / cross block and the bus
  block from the renderer.  V1 show DJ over the show end while staying
  connected: A -> B crossed under the DJ, at the end B is on air within
  0.1 s at its running position, the DJ fades out under it.  V2 early
  show login: the programme stays on air while the DJ waits, the
  remaining time is continuous through wait, DJ and hand-back.  V3
  master DJ: the same.
- The live script with the block spliced in passes `liquidsoap --check`
  (2.4.6); the block without the switch is byte-identical to the live
  script's.
- `tests/test_schedule_under_dj.py`: 42 tests - switch parsing, the
  rendered block per arm combination, each scheduler path with and
  without the switch, the in-step decision at DJ off and at the show
  end including the fallbacks.  Suite: 1027 passed.

**Acceptance 2026-11-19 (live, switch on).**
- Show end 14:15 with the test DJ connected: the successor was queued
  ahead and the running track ended in the unheard chain at its row end;
  the check reported in step, nothing was replaced; the next show's
  first element is in the 24/7 recording at T+0.1..0.2 s, no level gap.
- Hand-back in the middle of a show 14:38: a track change happened
  under the DJ (track shape, 3 s); the DJ stopped sending, Liquidsoap
  went back to the programme when the harbor buffer ran empty (2 s
  before the timeout reported the disconnect); in step (queue 125.4 s
  against 125.2 s expected), nothing pushed; the track that started
  under the DJ is in the recording at its running position (100.7 s
  against 100.8 s), no level gap.
- As expected, the metadata guard (§23.102) logs `no packet on the bus
  ... re-inserted` for a track change under a DJ: it inserts into the
  scheduled chain, which the bus does not carry at that moment - no
  title of the hidden chain reaches the stream.
- Not exercised live: the master source, the fallback when the chain is
  not in step, the title replay on the stream at the hand-back.

**Known limits.**  (1) Live rows under a DJ behave as before (stage 2/3).
(2) A webstream or line-in row that ENDS under a DJ still leaves its
source to the next start, as before - finding in the backlog.  (3) A
planned Liquidsoap restart that waits for a file-to-file boundary
(§23.27) is not aware of a DJ, with or without the switch - finding in
the backlog; resolved 2026-11-30 (§23.141: the restart waits while a DJ
is connected).

**Risk.**  Medium.  The path runs at every live show.  Worst case: the
programme after a DJ is wrong or late, as on 2026-11-18 10:00 - the
in-step check exists to turn that into the proven fallback.  The DJ's
own audio is not touched: the DJ arms and the bus are unchanged, the
consumer only reads the scheduled chain.  Switching on costs one
Liquidsoap restart (about 12 s).  Rollback: remove the variable and
restart PLAYOUT (the script goes back to the byte-identical one,
Liquidsoap restarts once more); code rollback `git revert`, tag
`live-2026-11-19`.

**Standard since 2026-11-30 (operator Go after the trial).**  Trial review
2026-11-29 over the playout logs 2026-11-18..29: 11 DJ sessions (5 show ends
with the DJ connected, 6 hand-backs in the middle of a show, all on the show
source), every hand-back `in step` or `idle as expected`, largest offset 0.9 s
(tolerance 1.5 s), no listening complaint.  `schedule_under_dj_enabled()` is
now on unless the variable says "0" / "false" / "off" / "no": the variable
stays as an emergency off with the behaviour before (the queue stands still,
file rows are held back), and `__main__` logs a WARNING while it is off.  The
rendered script did not change - the comment inside the rendered block still
names the trial switch on purpose, so the PLAYOUT restart that loads the new
code finds `rastatime.liq` up to date and does not restart Liquidsoap.  The
fallback paths (`NOT in step`, paused-queue resume, `replace_paused`) stay.
Still not exercised live: the master source under a DJ and the `NOT in step`
fallback.  Rollback: `RASTATIME_SCHEDULE_UNDER_DJ=0` and a PLAYOUT restart
(Liquidsoap restarts once); code `git revert`, tag `live-2026-11-30b`.

### 23.123 The Import Refuses Damaged or Cut-Short Files (2026-11-21)

**Trigger.**  Two dead-air alarms from library files that stop decoding
long before their declared end: 2026-11-18 00:58 a damaged M4A (218.5 s
declared, every AAC frame after 165.7 s invalid, 41 s of silence) and
2026-11-21 00:08 a truncated MP3 (293.4 s in its header, 2.2 MB instead
of ~7 MB, decodable 87.9 s, 198 s of silence).  The playout trusts the
length the analyzer stored (cue-out = declared length), so when the
audio ends early the queue is empty until the next row is queued ahead
of its own start time.  Liquidsoap logs it as `End of track reached at
X before cue-out point at Y`.

**Finding.**  Both files passed the import.  `analyze_playability`
(§ADR-002 follow-up, 2026-05-14) already decoded every file completely
(`ffmpeg -v error -i <file> -f null -`) but judged only the exit code:
decoder messages are a soft warning (they are common and harmless at
the very end of many MP3s - 37 of a sample of 400 library files print
them and decode fully), and a file cut at a frame boundary prints
nothing at all.  The decoded length was never compared with the
declared one (`length_seconds`, ffprobe, set by `analyze_duration`).

**Decision (operator Go 2026-11-21, variant "refuse").**  The same
decode run now reports its progress (`-progress pipe:1`, highest
`out_time_us`).  When the audio ends more than `TRUNCATION_TOLERANCE_S`
(2 s) AND more than `TRUNCATION_TOLERANCE_RATIO` (1 %) of the declared
length early, the step raises `TruncatedFileError`, a subclass of
`UnplayableFileError`.  The pipeline's existing failure path (§23.75)
does the rest: the import fails with the reason *"The file could not be
played: it decodes only 87.9 of its 293.4 s (damaged or cut short)"* on
the Upload page's Failed rows, the original stays in `organize/`
(Download / Clear), nothing is filed.  Variant b (import with the
decodable length and Disabled) was not chosen: a song that stops in the
middle is of no use on air.

**Details.**
- The decode runs on the audio only (`-vn`): an embedded cover is not
  played either, and a damaged cover picture no longer adds decoder
  messages.  Below-normal priority like the other import tools.
- The timeout was a fixed 120 s, after which the file went through
  unchecked; it is now `max(120 s, 0.5 × declared length)`.
- Fail-open as before: no ffmpeg, a timeout, no declared length or no
  progress output -> no comparison (logged), the import goes on.
- A file that decodes LONGER than declared is fine (an estimated length
  of a VBR MP3 without a header is often a little short: up to 0.66 s
  in the sample).
- Sample before the decision: 400 random library files (394 MP3, 6
  M4A), none decoded more than 0.5 s short of its declared length; both
  known damaged files would have been refused.

**Not covered.**  Files already in the library (25,335) are not checked
again - a one-off library scan with the same functions is a separate
backlog item, as is the playout starting the next row at once when a
track ends well before its cue-out.

**Tests.**  `analyze_playability_test.py` with synthetic files: a full
and a 40 %-cut MP3, a 60 %-cut M4A, a 0.5 % shortfall (accepted),
garbage after the audio (accepted), a VBR MP3 without a Xing header
(accepted), the tolerance table including both real cases, the
progress parser; `pipeline_test.py` checks the failure record (reason
text, status 2) and that nothing is filed.

**Risk.**  Low.  Analyzer only; the broadcast path is not touched and
the change takes effect with a restart of RASTATIME-ANALYZER (no air
gap).  Failure mode: a good file refused - it stays in `organize/`, the
Failed row names the lengths.  Rollback: `git revert` and an analyzer
restart; tag `live-2026-11-21b`.

### 23.124 The Calendar View as PDF (2026-11-21)

**Request.**  Operator 2026-11-21: export the current calendar view (day,
week, month) as a PDF from a button above the grid, left of Day / Week /
Month - variant 1 like the calendar / the Multi-View widget, variant 2 the
day as a list like the Weekly Schedule / On Air Today widgets.

**Options weighed.**  (A) the browser's print dialog with a print style
sheet - looks like the screen, but no export button (the PDF comes from
"Save as PDF"), and the scrolling time grid and the dark theme need print
CSS; (B) pdfmake in the browser - a direct download with real text, the
layout built from the calendar's data; (C) a screenshot made into a PDF -
new libraries, a raster image; (D) a PDF made on the server (Edge
headless, dompdf, reportlab) - a new process or dependency on the
broadcast machine.  Decision (operator Go 2026-11-21): B in two stages,
columns time + show, A4 landscape, no month grid.

**Build.**
- `schedule-fc6.js`: an FC6 custom button `rtPdf` (no text - an export
  icon, `images/icon_export.svg`, as a CSS mask in the button colour on
  `::before`, since the button rules set the `background` shorthand; the
  first build said "PDF", changed the same day at the operator's request;
  hint "Export
  the current view as PDF") in the right toolbar chunk before the view
  buttons.  Its own click handler is empty: `calendar-pdf.js` registers a
  delegated `$.contextMenu` (trigger left, the calendar menu's class) on
  `.fc-rtPdf-button`, so the menu survives FC6 rebuilding the toolbar.
  Items: *List* and *Calendar*; the month view offers *List* only.
- `calendar-pdf.js` reads the events the calendar has loaded
  (`getEvents()`) within the view's current range (`currentStart` /
  `currentEnd`, not the padding days), leaves out a delete still counting
  down (§23.76), and builds the document definition:
  - *List*: one page per day, rows "08:00 - 09:00 | show" with a colour
    strip in the show's background colour; a show that runs into the
    first day is listed first, a show across midnight on its start day.
  - *Calendar*: one page with absolutely positioned canvas rectangles and
    texts.  Week: seven columns of 24 h (≈ 20.8 pt per hour).  Day: four
    columns of six hours each, so a 7-minute news slot still gets a line
    (152 of 395 shows in the next two weeks are shorter than 10 min).
    Positions use wall-clock minutes (a clock-change day still maps
    0..1440); a block that continues from the previous column or day
    carries the show's own times, as the calendar chips do since
    2026-10-27.  Text colour: the show's, else black / white by the
    background's luminance; labels are shortened by an estimated width.
- Header: station name (`rtStationName`, from the controller) and the
  FC6 view title; footer: creation time (station time) and page x / y.
  File name `calendar-<list|grid>-<first>[_<last>].pdf`.
- pdfmake 0.1.70 and its Roboto fonts (vendored for the Playout History
  export, ~2.2 MB) are loaded by script tags on the first export only; the
  controller hands their `Assets::url()` (cache-busted) to the page as
  `rtPdfLibs`.  A failed load shows "The PDF could not be created." and the
  next click tries again.
- New strings (the hint, List, Calendar, the error) in the JS
  translation table and the three .po / .mo catalogues; they show
  translated after the next Apache restart (gettext caches the .mo per
  process).

**Verified live (2026-11-21).**  Button and menu in the week view; week
grid (one page, 39 KB), day grid (four columns, 19 KB) and day list (24
rows, 17 KB) rendered in the browser's PDF viewer without a download;
month view: menu with *List* only, `exportPdf('grid')` falls back to the
list, `calendar-list-2026-11-01_2026-11-30.pdf`, 30 day pages, 134 KB; no
console errors.

**Risk.**  Low: browser only, no server or broadcast path involved, the
calendar loads nothing more until the first export.  pdfmake 0.1.70 is
old (2020); its known issue concerns server-side use, not the browser -
an update to 0.2.x is a COMPONENTS matter for both exports together.
Rollback: `git revert`; tag `live-2026-11-21c`.

**Addendum 2026-11-21 (afternoon) - export dialog.**  Operator request:
the list with orientation and a period (a day, a week, any period), the
grid with orientation.  The menu item now opens a jQuery UI dialog in
the dark calendar frame (`schedule-tracks-dialog`, backdrop via
`markScheduleDialogOverlay`):
- *Orientation* landscape / portrait for both; the last choice per
  layout is kept in `localStorage` (`rtCalendarPdf.<kind>.orientation`,
  try/catch - a private window simply starts with landscape).
- List only: *Day* / *Week* (both from one *Date* field; the week starts
  on `calendarPref.weekStart`, Settings → General) or *Custom period*
  *From* / *To* (jQuery UI datepickers, `yy-mm-dd`), at most 92 days;
  invalid or reversed dates and longer periods are refused in the
  dialog.  Defaults follow the view: day view → Day, week view → Week,
  month view → Custom period with the month; the date fields start with
  the view's date / range.
- The list no longer reads the loaded events: it asks the calendar's
  own feed `Schedule/event-feed` for the chosen period (same parameters
  as FC6's event source, `makeTimeStamp` of the station wall clock), so
  any period works.  Measured: three days of the following week, 92
  rows, 237 ms; the counts matched `week-info`.
- Grid in portrait: the week keeps seven 24-hour columns (≈ 31 pt per
  hour instead of ≈ 21, so 15-minute shows get a line); the day uses
  three columns of eight hours (portrait) instead of four of six.
- Strings: Export, Orientation, Landscape, Portrait, Period, Custom
  period, Date, From, To and three error texts (de/fr/es; none of the
  short msgids was used elsewhere in the legacy code).
Verified live: dialog (list, custom period), the three refusals with the
dialog left open, datepicker above the dialog (z-index 1003 / 1002),
portrait list of a period outside the view (3 pages), portrait week
grid and portrait day grid (3 × 8 h) in the PDF viewer; the operator's
week view restored afterwards.  Tag `live-2026-11-21e`.

### 23.125 The Firewall Watcher Honours an Unblock and a Successful DJ Login (2026-11-21)

**Finding (2026-11-21 midday).**  A DJ on the show source was cut off
four times after one to three minutes.  His encoder sent a wrong
password at 12:10 and 12:48 and retried at once - five rejections in
about 2 s each time, so the playout's brake (5 in 10 min, 15 min) fired
at once.  The firewall watcher (`infra/scripts/rt-firewall-watch.ps1`,
every 5 min, looks back 60 min, 5 x "DJ bad password" -> a Windows
Firewall rule for 24 h) turned that into a rule at 12:12.  After every
Unblock in System Status (which clears all layers, including the rule)
the DJ connected with the right password - and the next watcher run
counted the same old lines (still inside its window, x10) and blocked
again; the running stream stopped 5-6 s later (Liquidsoap "Timed out
after waiting for 5 s": 12:52:08 -> 12:52:13, 12:57:06 -> 12:57:12,
13:02:06 -> 13:02:12).  Only an allow-list entry ended the loop.  The
watcher knew neither the operator's Unblock nor a successful login
after the failures.

**Decision (evaluation 2026-11-21, operator Go for (a) and (b)).**
- (a) Every Unblock - System Status (`Application_Model_BlockedAddresses::
  unblock()` -> `recordUnblock()`) and `rt-blocks.ps1 -Unblock` - writes
  `<address> <ISO time with offset>` into `<config dir>/unblocked.txt`
  (one line per address, the newest wins, lines older than two days are
  dropped on every write, a failed write never fails the Unblock; the
  legacy log line says "watcher told / NOT told").  The watcher reads the
  file and skips that address's lines up to that time in all three
  counters (4xx, scanner paths, DJ wrong passwords).  A file rather than
  the existing legacy.log line, so the script does not depend on a log's
  wording and the PowerShell tool has the same path.
- (b) The watcher also reads the "accepted" DJ login lines of the
  playout log and starts an address's wrong-password count afresh at each
  one (the log is in time order) - the playout's own brake already forgets
  an address's rejections on a successful login.
- When only (a) / (b) kept an address below its limit, the run logs
  `spared <ip> (<reason> in the window, not counted: unblocked by the
  operator at ...; DJ login accepted at ...)`.
- For tests the watcher got parameters with production defaults: `-Now`
  (replay a past run), `-PlayoutLog`, `-HttpLogs`, `-LogFile`, plus an
  upper time bound (`ts > now` is skipped) so a replay does not count
  lines after its clock.  `config/unblocked.txt` is git-ignored like the
  allow list.

**Verification.**  Replay of the real logs of 2026-11-21 with `-DryRun`
at the watcher's run times 12:12:06 / 12:52:08 / 12:57:06 / 13:02:06:
the old behaviour (no accepted lines, no unblocks) reproduces the real
blocks exactly (x5, x10, x10, x10); with (a)+(b), (a) alone or (b) alone
only 12:12 blocks and the other three runs log "spared".  Synthetic
counter-checks: five wrong passwords AFTER a successful login still
block; scanner paths after an Unblock still block, those before it are
spared; without the file the old behaviour holds.  PHP probe
`recordUnblock` 12/12 (format, pruning, newest per address, IPv6,
refusal of non-addresses, unwritable path, PowerShell reads it back).
The production runs continue normally (`run:` lines, no errors).

**Not covered.**  The first block (12:12) still happens: five failures
in 2 s from one wrong password with a fast-retrying encoder.  Counting a
retry burst as one failure was idea (d), not part of this change.
`rt-blocks.ps1 -Unblock` was parse-checked, not run (needs elevation and
the database).

**Risk.**  Low.  The broadcast path is untouched; the watcher reads the
new code on its next run, the PHP is live on the next request.  Failure
mode: a watcher bug stops blocking (fail-open) or blocks wrongly - the
replay above and the production log after the change.  Security: only
the operator (signed in, CSRF) or a local administrator can write an
Unblock; failures after it count from zero; (b) gives a client with a
valid DJ login no more than the playout's brake already does.  Rollback:
`git revert` (the watcher picks it up on its next run); tag
`live-2026-11-21f`.

### 23.126 A Live Row That Ends under a DJ Releases Its Source (2026-11-21)

**Finding (read in the code 2026-11-19, backlog).**  When a webstream or
line-in row ended while a DJ was on air, `_on_stop` cleared only the
bookkeeping and returned: gate and source stayed as they were until the
next start closed them.  If the DJ then left into a gap (no row, or a
row the switch does not pull), the live arm - ranked above the schedule
in the bus - would have gone back on air although its row was over; the
input also kept pulling the stream.  With the trial switch a following
FILE row already closed the predecessor source (§23.122); the gap case
stayed.  The playout logs since 2026-11-10 hold no such case (the only
live row stopped with a DJ "on" - 2026-11-17 09:45 - ended while the
early DJ was still waiting off air and was released normally).

**Change (operator Go 2026-11-21, separate from stages 2/3).**  The DJ
branch returns early only for a FILE row whose chain stands still under
the DJ (`_dj_pauses_files()`); a webstream / line-in row runs on into the
normal release - `_release_webstream` / `_release_linein`: gate closed at
once, source (and line-in capture) stopped after the drain.  Inaudible:
the DJ arm ranks above.  Unchanged: the back-to-back hand-overs (same
stream / same device starting within the window keep the source), the
generation guards (a newer source started in the meantime is spared), a
live row DUE under a DJ (still held back, starts when the DJ leaves),
file rows with and without the switch.

**Tests.**  `test_schedule_under_dj.py`: webstream and line-in release
under SHOW and MASTER, with and without the switch; the drained stop
spares a newer stream; a same-stream follow-up keeps the source; file
rows unchanged.  Playout suite 1036 passed.

**Risk.**  Low: the release path is the one every live row end takes;
new is only "also under a DJ".  Active after a PLAYOUT restart (the
rendered script is unchanged - no Liquidsoap restart).  Rollback:
`git revert` and a PLAYOUT restart; tag `live-2026-11-21g`.

### 23.127 Library Scan for Damaged or Cut-Short Files (2026-11-21)

**Why.**  The import check (§23.123) only protects new imports; both
dead-air files (2026-11-18, 2026-11-21) were already in the library, and
about 18,000 library tracks had never been scheduled.  Operator Go
2026-11-21, variant "report only".

**Build.**  `rastatime-api scan_damaged_files` (API management command,
`storage/management/commands/scan_damaged_files.py`):
- reads `cc_files` (file exists, not hidden) in id order - read-only;
- decodes each file once: `ffmpeg -v error -progress pipe:1 -i <file>
  -vn -f null -`, below normal priority, timeout max(120 s, half the
  length); the decoded length comes from `out_time_us`;
- judges it against the end the playout uses - the cue-out, else the
  stored length - with the import check's own functions
  (`rastatime_analyzer.pipeline.analyze_playability.decoded_seconds` /
  `is_truncated`: more than 2 s AND more than 1 % missing);
- writes the problems only - `truncated`, `unplayable` (ffmpeg exit != 0),
  `missing`, `timeout` - into a CSV (`;`, UTF-8 with BOM for Excel):
  id, status, artist, title, path, length, cue-out, decoded, missing,
  ffmpeg tail; default `<logs>/damaged-files-YYYY-MM-DD.csv` (the logs
  folder next to the config folder);
- `<report>.progress` holds the last checked id, `--resume` continues
  after it; `--ids`, `--limit`, `--ffmpeg-dir`; a PostgreSQL advisory
  lock keeps it to one run.
A file cut after its cue-out is fine (the playout never reaches the
missing part).  Nothing in the library changes; the operator decides
per file (Disabled, replace, delete).

**Measured.**  50 files in 6 s on the studio machine (SSD RAID, 10 cores,
17 % load): the full library (25,336 files, 1,962 h) takes about 50 min
on one core.

**Tests.**  `test_scan_damaged_files.py` without a database: full / cut
MP3, cut M4A, a cut file whose cue-out lies inside the audio, missing and
undecodable files, the report (header, only problems, resume appends
without a second header, progress id), the default report path.

**Risk.**  Low: read-only; one core below normal priority; stoppable at
any time (`--resume`).  No restart needed (a management command).

### 23.128 Automated Fillers Fill One Instance of a Linked Show; One Task Cycle at a Time (2026-11-21)

**Finding (2026-11-07, backlog).**  `Scheduler::insertAfter` spreads an
insert into a linked show to every future instance of the show - the
linked-show feature for an operator's edit.  The Auto DJ fill pass used
the same path: on 2026-11-06 it filled the empty linked 17:07 show and
wrote two or three tracks into all 429 future instances (until
2028-01-09); they were full, so the show's autoloading planned nothing
there, and 982 files were flagged scheduled.  The same path is taken by
the autoloading build and the repeat fill (`ShowInstance::addFilesAfter`)
- harmless so far only because no linked show had an autoloading
playlist with content.  Second mechanism: `TaskManager` spaced the
starts of its cycles 30 s apart with a timestamp but held nothing while
a cycle ran; a longer cycle let the next request start a second one
(three cycles in the same second, 16:13:12 - behind the deadlock fixed
in §23.95).  State 2026-11-21: the operator had unlinked that show and
its instances are empty again; none of the 22 linked shows has an active
future instance - the fix is preventive.

**Change (operator Go 2026-11-21, options B2 + C; A - the clean-up - was
no longer needed).**
- B2: `Scheduler::setLinkedExpansion(bool)` (default on) and
  `targetInstances()`: with expansion off an insert lands in the cursor's
  instance only, also in a linked show.  Off for the automated fillers:
  the Auto DJ fill pass (`addPlaylistToShow(..., $linkedExpansion =
  false)`), `ShowInstance::addFilesAfter` (autoloading build, repeat
  fill, buffer track).  Operator edits keep it on.
- C: after the timestamp check `TaskManager::runTasks` takes
  `pg_try_advisory_lock(hashtext('rastatime_task_manager_cycle'))` and
  releases it in `finally`; a request that does not get it skips the
  cycle.  The connection is not persistent, so a fatal error still frees
  the lock at the end of the request; a failing lock query runs the
  tasks as before (logged).

**Verification.**  Read-only probe `C:/Temp/optd/linked_expansion_probe/
probe.php` 8/8 (a show with 415 future instances: linked + expansion ->
415, expansion off -> the one instance, the callers' flags);
`cycle_lock_probe.php` 5/5 (a second session holding the lock makes the
cycle skip; released, it may run; released at the end).  Production
after the change: task cycles continue (17:17:41 -> 17:18:32), no lock
held between cycles.

**Note.**  The Auto DJ buffer track still skips linked shows (§23.107);
with `addFilesAfter` no longer spreading, that guard could go - left as
it is.

**Risk.**  Low.  Legacy PHP, live with the next request (the tag
`live-2026-11-21g` precedes it).  B2 changes nothing for unlinked shows;
C at worst skips a cycle that would have run beside another one.
Rollback: `git revert`.

### 23.129 Automatic Level of the Live DJ Inputs (2026-11-21/22)

**Finding (2026-11-18).**  The DJ arms had no gain stage: library files
reach the bus at -23 LUFS (EBU R128 gain per file, stage 1 of 2026-09-29),
webstreams and line-ins have their own Input Gain, Master / Show Source
played at whatever the DJ's encoder sent.  Stereo Tool (preset "16 LUFS
clean": fixed +7 dB, final limiter, no AGC) processes the DJ arms too but
does not even them out.  24/7 recording 2026-11-17: a school DJ at
-9.0 LUFS / +1.6 dBTP on the stream (every minute -8..-12 LUFS, peaks at
or over 0 dBFS) against -16..-17.5 LUFS for line-in and schedule.
Evaluation 2026-11-18: variant 3 (automatic level on the DJ arms) Go,
variant 2 (fixed gain per show) deferred; operator Go 2026-11-21 with
the switch on by default and the target fixed at -23 LUFS.

**Build.**
- `liquidsoap_config._render_dj_level_block` renders, in front of the bus
  switch, `rt_dj_level(lid, s) = amplify(id=lid, 1., normalize(id=
  "#{lid}_norm", lufs=true, window=2.0, target=-23.0, up=10.0, down=0.7,
  gain_min=-24.0, gain_max=12.0, threshold=-45.0, track_sensitive=false,
  enabled=dj_level_enabled, s))` for `master_dj` / `show_dj` (as
  `master_dj_lv` / `show_dj_lv`).  The arms use the levelled sources; the
  arm conditions, harbor callbacks and telnet commands keep the raw
  harbors.  `normalize` hands its id to two inner operators (the second
  becomes `<id>.1`), so a unity `amplify` carries the id the transitions
  compare (`source.id(old) == "master_dj_level"` / `"show_dj_level"`).
  `track_sensitive=false`: a DJ's ICY title change must not reset the
  gain.
- `dj_level_enabled = interactive.bool("dj_level.enabled", <setting>)` -
  `var.set dj_level.enabled = false` takes the level off without a
  restart; the default comes from the setting at render time.
- Setting: cc_pref `dj_auto_level` (missing = on), Settings -> Streams ->
  DJ Hand-over checkbox "Level live DJ inputs" (help icon, de/fr/es);
  `__main__._resolve_dj_auto_level()` reads it, it is part of the render
  settings fingerprint (a change re-renders and restarts Liquidsoap in a
  quiet moment), `write_rastatime_liq(dj_auto_level=...)`.  Callers that
  do not pass it (`dj_level=None`) render the bus byte-identical to
  before.

**Offline probe (C:/Temp/optd/levelprobe).**  A throw-away Liquidsoap
with a harbor on port 18101, fed in real time with a 350 s test signal
(hot masters -9.6 / -8.4, a show recording with speech -11.2, a quiet DJ
-29.9, silence, hot -9.2, very quiet -44).  Three runs:

| run | window / up / down / threshold | hot, settled | speech peak | quiet DJ | hot after quiet, first s | very quiet |
|---|---|---|---|---|---|---|
| A | 3 / 6 / 1.5 / -45 | -23.1 | -16.3 | -23.6 | -4.5 | -32.5 |
| B | 2 / 15 / 0.7 / -40 | -23.3 | -19.6 | -25.1 | -6.4 | -57.4 |
| C | 2 / 10 / 0.7 / -45 | -23.3 | -18.1 | -24.3 | -4.7 | -32.6 |

C was chosen.  B's threshold -40 froze a source below it at the gain of
the loud passage before (-57 LUFS).  Every run keeps the first ~2 s of a
hot source after a quiet one loud - inherent to an automatic gain
control; the bus limiter (-1 dBTP) and Stereo Tool's final limiter catch
the peaks.  A DJ starts at 0 dB: the first ~2 s of a hot DJ are loud as
well.  The probes ran on Liquidsoap 2.4.4 (`libs/audio.liq` identical to
2.4.6); the production script with the new bus block passes `--check` on
2.4.6 with the switch on and off (the same six warnings as before).

**Tests.**  `test_dj_level.py` (17): bus unchanged without the setting,
levelled arms, transition ids, parameters, only existing DJ arms, no DJ
arm no level, the schedule-under-DJ consumer keeps the raw conditions,
the setting parser.  Playout suite 1053 passed.

**Acceptance (open).**  After the PLAYOUT restart (Liquidsoap restarts
once, ~12 s): measure the next DJ show on the 24/7 recording - target
about -16 LUFS on the stream (-23 + Stereo Tool's +7 dB), peaks at
-1 dBTP.

**Risk.**  Low to medium: only DJ shows are affected.  Wrong parameters
would pump or raise noise; the live switch takes it off at once
(`var.set dj_level.enabled = false`), the checkbox takes it off for good
(planned restart).  Rollback: `git revert` + PLAYOUT restart; tag
`live-2026-11-21g`.

### 23.130 Analyzer Ready for ffmpeg 9.1; Raw ADTS Measured from Its Packets (2026-11-22)

**Finding.**  The GitHub runner received ffmpeg 9.1.0 from Chocolatey and
two analyzer tests failed; CI was pinned to 9.0.2 at once (`34c224db`).
Reproduced with a 9.1 essentials build in a test folder, two causes:

1. ffprobe 9.1 keeps the language of an ID3 COMM frame in the tag key:
   `comment-eng` where 9.0 said `comment`.  A frame with a description
   becomes `comment-<description>-<language>` (9.0: the description
   alone, e.g. `iTunNORM`); a frame with the undefined language `XXX`
   stays `comment`; several COMM frames are all listed (9.0 kept one).
   mutagen reads the comment of an MP3 itself, but the ID3 chunk of a
   WAV file is read by ffprobe only - its comment would have been lost.
2. Not ffprobe: the AAC encoder of 9.1 starts with smaller frames, and
   raw ADTS has no length header - ffprobe and mutagen both estimate the
   duration from the bit rate of the first frames.  Both ffprobe versions
   read the 9.1-encoded 3 s test tone as 3.50 s.  The estimate was never
   sound: 3 s of silence before 3 s of noise read as 90 s (ffprobe) and
   91 s (mutagen) with either encoder.

**Comment key.**  `_probe_with_ffprobe` adds `comment` from the first key
matching `comment-[a-z]{3}` (keys are lower-cased) when the plain key is
missing.  Keys with a description stay out, as before.

**Raw ADTS length.**  `_ffmpeg.probe_packet_totals` sums the packet
durations and sizes of the first audio stream in one ffprobe pass that
demuxes without decoding (`-show_entries stream=time_base:packet=duration,size
-of csv`; about 0.5 s for an hour).  It returns None rather than guessing
(a packet without duration, no time base, ffprobe failed).  Used by
`analyze_metadata` (`_measure_raw_adts`: length and bit rate of a file with
ffprobe format `aac`, replacing the mutagen or ffprobe estimate) and by
`probe_duration` (which `analyze_duration` uses; it now asks ffprobe for
`format_name,duration` as JSON).  `is_raw_adts_format` is shared with
`convert_format.is_raw_adts`.  The import still repacks raw ADTS into M4A
and reads the length from there; the measurement matters where the ADTS
file itself is kept (a failed repack) - a far too long estimate would
make `analyze_playability` (§23.123) reject it as cut short.

**Tests.**  `ffprobe_compat_test.py` (no ffmpeg needed): the comment keys
of both versions, the packet totals parser and its give-up cases.
`analyze_metadata_formats_test.py`: a quiet-start ADTS with and without
ID3 header (length 6 s, bit rate plausible) and `probe_duration` on it.
Analyzer suite 454 passed on ffmpeg 9.0.1 and on 9.1.  CI installs 9.0.2
for py3.11 and 9.1.0 for py3.13 (pinned; raise with
`docs/operator/COMPONENTS.md`).

**Risk.**  Low.  `probe_duration` runs for every import; the JSON form
is covered by the fixture tests on both versions.  Effective after a
restart of RASTATIME-ANALYZER; rollback `git revert` + restart, tag
`live-2026-11-22`.

### 23.131 Comment and Date per Allowed Address (2026-11-23)

**Context.**  The allow list (§23.53, addendum 2026-10-08) holds bare
addresses.  After a few months nobody knows whose address an entry is
or why it was allowed; a stale entry (an old home address of a DJ)
switches every brake off for whoever gets that address next.  Operator
request 2026-11-06, Go for option A on 2026-11-23.

**Decision (option A).**  The comment lives apart from the list: a
second cc_pref key `allowed_address_notes`, a JSON object
entry -> `{comment, added}` (`Application_Model_Preference::
GetAllowedAddressNotes` / `SetAllowedAddressNotes`).  `allowed_addresses`
stays a JSON list of strings and `config/allowlist.txt` stays one entry
per line, so the three readers (`LoginAttempts`, the playout's
`dj_auth.AllowList`, `rt-firewall-watch.ps1`) and `rt-blocks.ps1` are
untouched - a format change in the mirror could have made them misread
the list and brake allowed addresses again (lockout 2026-11-06).
Option B (list of objects) was rejected for that reason.

**Model.**  `Application_Model_AllowedAddresses`:
- `add($entry, $comment = null)`: a new entry gets today's date in the
  station time zone; a non-empty comment is stored, on an existing entry
  it replaces the old one; an empty or missing comment keeps it, so
  **Allow** in the blocked list never wipes a note.
- `setComment($entry, $comment)`: only for an entry on the list
  (matched in normalised form); `''` clears the comment, the date stays.
- `remove()` drops the note with the entry; every write prunes notes of
  entries no longer listed and empty notes.
- `cleanComment()`: one line, control characters removed, spaces
  collapsed, at most 200 characters (multibyte-safe).
- `details()`: the list in its order with comment and date.

**Endpoints** (System Status, admin only, POST + CSRF as before):
`allow-address` takes an optional `comment`; new
`allowed-address-comment` (entry, comment; `not-listed` for an entry
not on the list); `blocked-addresses`, `allow-address` and
`disallow-address` return `allowed_details` next to the unchanged
`allowed` list.

**UI.**  The table *Allowed addresses* gets the columns Comment and
Added and a comment field next to Add (Enter in either field adds).
A click on a comment (or the grey "Add a comment") edits it in place:
Enter / Save stores, Escape / Cancel drops.  While an editor is open the
30-s refresh leaves the table alone, so typing is not thrown away.
Comments are escaped on output.  The section tooltip names the purpose.
Entries from before 2026-11-23 have no date.

**Tests.**  Probe `C:/Temp/optd/allow_comment/allow_comment_probe.php`
against the live database with TEST-NET-3 addresses, restoring both keys
and the mirror: 17 checks (date, keep / replace / clear, unlisted entry
refused, normalised match, remove drops the note, mirror without
comments, Unicode).  JS behaviour checked against mocked responses
(edit, refresh while typing, Enter, Escape, Cancel, add with comment,
HTML escaping); view rendered from the CLI.  TEST_PLAN A5.6.

**Risk.**  Low.  No migration; PHP and JS are live on the next request,
the translations after an Apache restart.  Rollback `git revert`, tag
`live-2026-11-23b`; the extra cc_pref key is ignored by the old code.

### 23.132 The Import Asks Liquidsoap Whether It Can Decode a File (2026-11-24)

**Context.**  Dead air 2026-11-23 19:07-20:00, a whole show: the
autoloaded MP3 was refused by Liquidsoap when it was queued
(`Audio_converter.Channel_layout.Unsupported`, "Available decoders cannot
decode"), the bus fell to `silence_fallback` until the next show.  The
import check (§23.123) had passed it: the standalone ffmpeg 9 decodes it
without a message.  Liquidsoap 2.4.6 links its own FFmpeg, which took that
one file for an MPEG program stream; a lossless remux (`-map 0 -c copy`)
made it decodable.  Only Liquidsoap can answer for Liquidsoap.

**Decision (operator Go 2026-11-24, variant a; remux, then refuse).**
New analyzer step `check_liquidsoap_decode` (`pipeline/check_liquidsoap.py`)
after `analyze_playability`, before `organise_file`:
- A short-lived `liquidsoap.exe` (not the playout instance: no Stereo Tool,
  no output, no telnet) runs a generated probe script that resolves each
  file of a UTF-8 list file with `request.resolve(content_type=<PCM stereo
  source>)` - the check that failed on air - and prints `RESULT <n>
  true|false`.  Start ~0.5 s, then ~12 ms per file; below normal priority.
- Binary: `RASTATIME_LIQUIDSOAP_EXE`, else the `Application` of the
  RASTATIME-LIQUIDSOAP NSSM service (registry), else `liquidsoap` on PATH -
  a Liquidsoap upgrade is checked with the new decoder at once.
- `false` -> `<stem>.remux<ext>` next to the file, checked again; decodable
  -> it is filed instead (md5 / filesize of the remux, `source_md5` keeps
  the upload's md5 for the duplicate check, an existing `source_md5` of a
  conversion wins); the file it was made from is removed after filing like
  a converted file's original.  Still `false` ->
  `LiquidsoapUndecodableError` (an `UnplayableFileError`): Failed upload,
  reason "the playout engine (Liquidsoap) cannot decode it, not even after
  a lossless remux", the upload stays in `organize/`.
- Fail-open: no binary, a timeout or a missing answer let the file through
  (logged); a remux whose second check has no answer is taken.

**Library scan.**  `rastatime-api scan_liquidsoap_decode` (storage app)
asks the same probe about every imported, existing, visible file in
batches of 200 per process; report `logs/liquidsoap-decode-DATE.csv`
(undecodable / missing / unknown).  `--repair` remuxes the undecodable
ones in place when the remux decodes and the file is not scheduled within
6 h: original -> `<storage>/_replaced/remux-DATE/<id>-<name>`, md5 /
filesize / source_md5 / mtime updated in one transaction.  Advisory lock.

**Not done (BACKLOG 🟡).**  The same probe in the preflight for the files of
the next 48 h (would also catch files a future Liquidsoap makes
unreadable); PLAYOUT noticing a refused request at playout time.

**Tests.**  Analyzer `check_liquidsoap_test.py` (12: parsing, fail-open,
remux / refusal / source_md5, pipeline filing and refusal, real Liquidsoap
with a non-ASCII path when present); API `test_scan_liquidsoap_decode.py`
(6, no database).  Real file: the 2026-11-23 MP3 is remuxed and accepted.

**Risk.**  Low.  Imports take ~0.5 s longer; the playout and the running
Liquidsoap are untouched.  Active after a RASTATIME-ANALYZER restart.
Rollback `git revert`.

**Addendum 2026-11-24 - second remux variant without the picture.**  The
first full library scan (25,311 files, 564 s) found 2 undecodable files:
the MP3 of 2026-11-23 and one MP3 that stays undecodable after the full
remux - its embedded cover picture (mjpeg) made Liquidsoap's FFmpeg take
it for an MPEG program stream; remuxed without the picture it decodes.
`REMUX_VARIANTS` now tries `-map 0` and then `-map 0:a` (operator Go):
the audio and the tags stay, only the embedded picture leaves the file.
The library cover is not lost - `FileDataHelper::saveArtworkData` stores
it from the upload before the analyzer runs; only a later *Reset
Artwork* finds no picture in such a file.  `remux_until_decodable` is
shared by the import and `--repair`; `--repair` replaces a library file
only on a clear "decodes" (no fail-open).  Refusal reason "... not even
after a lossless remux (also tried without the embedded picture)".

### 23.133 Host Names per Show (2026-11-24)

**Context.**  "Hosts involved" (§23.83, Edit Show → What) was a number per
show, counted once per show and year in Analytics → People Involved.  A
person who hosts two own productions therefore counted twice; the manual
said so ("the figures are numbers, not names").  The operator wants the
yearly figure to count each person once.

**Decision (operator Go 2026-11-24, option B of three; templates and the
show import/export carry the names; guests with names deferred).**
- Migration 0089: `cc_person` (id, name 128, unique on `lower(name)`) - one
  register of persons; `cc_show_person` (show_id, person_id, sort_order;
  both ON DELETE CASCADE).  One name = one person; two people with the
  same name are told apart in the name.  Option A (free text per show)
  was rejected because a typo would count twice again; option C (user
  accounts, the *Who* section) because most hosts have no account.
- Edit Show → What → **Host names** (below *Own production*, shown with
  it): a hidden JSON list, drawn as chips by `add-show.js setupHostNames`;
  the input suggests the register (jQuery UI autocomplete, list embedded
  in the form), a known name is taken in its stored spelling, a typed
  name is added on Enter, ";", blur and before save / Save as Template.
  With names, *Hosts involved* shows their count read-only and the server
  stores the same count in `cc_show_archiving.participants` - every other
  reader of that number (episode dialog, archive status) stays unchanged.
  Without names the number works as before.  Edit Episode shows the names
  read-only (`makeReadonly`), an unchanged list writes nothing.
  `ScheduleController::saveArchiving` stores the names after the show and
  after the number; a failure is logged and does not undo the show.
- `ArchivingService`: `parseNames` (JSON list, ";" list or array;
  whitespace collapsed, case-insensitive duplicates dropped, ";" always
  separates, at most 50 names of 128 characters), `saveShowPeople`,
  `showPeople`, `allPeopleNames`, `peopleList`, `renamePerson` (refused
  when another person has the name), `mergePerson`, `deletePerson` (a show
  left without names gets no value and appears under *Shows without a
  value*).  `peopleReady()` checks the tables, so code and migration may
  come in any order; without the migration nothing is shown.
- `participantsReport`: per show `names`; a show with names counts them,
  the total counts the distinct persons of all counted shows plus the
  numbers of shows without names (`hosts`), keeps the old sum
  (`hosts_per_show`), the difference (`hosts_once`), the shows counting
  with a number only (`unnamed`) and the persons in several shows
  (`several`).  People involved = hosts + guests on the total; a row still
  shows its own hosts + guests.  Page: column *Host names*, card *Shows
  without host names*, list *Hosts in several shows*; CSV: column *Host
  names*, rows for the added-up sum and the persons in several shows.
- Analytics → People Involved → **Host Names** (`archiving/people`,
  `archiving/people-op`, ACL like People Involved): every name with its
  shows; rename, merge into another name, delete.
- Templates: `add_show_participants` and `add_show_people` in
  `FIELDS_TO_CAPTURE` (the number was not captured before); applying a
  template sets both.  Import / Export (shows): columns `hosts_involved`
  and `host_names` (";"-separated); the import stores them after the show.
- Episode dialog (Extras → People Involved): the hint "Hosts of the show"
  lists the names.

**Not done (BACKLOG).**  Guests with names per episode (would let a host
of one show who is a guest in another count once, too).

**Tests.**  CLI probe `host_names_probe.php` (49 checks, migration SQL in a
rolled-back transaction: parsing, save / spelling / refusal, report
totals and the several list, form row / order / read-only, templates,
import parse and export, both pages, rename / merge / delete); migration
baseline test (legacy 0089).

**Risk.**  Low for the broadcast (no playout part).  The show save path is
touched only after the show is stored, inside the existing try/catch.
Migration additive; rollback `git revert`, the tables can stay.

**Addendum (2026-11-24, 0.165): Programme Minutes per host name.**
`YearlyReportService::minutesReport` adds `groups['host']` (only when
`peopleReady()`): the instances joined to `cc_show_person` / `cc_person`,
grouped by person, shows without names in the row with the empty label
(last).  Operator decisions: a show with several hosts counts fully for
each of them (the rows add up to more than the total), and a show counts
only with its own names (a repeat show is not mapped to the names of the
show it repeats via `repeat_of_show_id`).  The footer of this grouping is
`host_total` - the same query without the join, every show once, rounded
per group like the rows - instead of the sum of the rows; page and CSV
add a note.  Group `host` in the page select and `groups-csv?group=host`.
Probe `host_minutes_probe.php` (16 checks, test names in a rolled-back
transaction).

### 23.134 The Link of a New CBA Post by E-mail to the Producers (2026-11-24)

**Context.**  After an upload to cba.media (§23.80, §23.81) the
producers of a show had to ask the station for the link of their
episode, or look it up themselves.  The producers (`cc_editor_profile`,
§23.79) already carry an e-mail address.

**Decision (operator Go 2026-11-24: all producers of the show, no fixed
copy address, a new upload of the same episode mails again).**
- `rastatime_worker/archive_jobs.py` `process()`: after the `done`
  outcome (job finished, `cc_episode.cba_post_id` written)
  `send_link_mail()` e-mails `https://cba.media/?p=<post id>` (the address
  Archive Status uses) to every **active** producer of the show with an
  address - one e-mail per producer (each sees only their own address and
  is greeted by name).  Every finished upload sends, also **Archive
  again**; linking a post by hand (`ArchivingService::linkPost`) does not.
- Settings -> Archiving -> **Link by e-mail** (admins, in the CBA
  Accounts part): switch (off by default), subject, text and a sentence
  added for a post with the visibility *private* (its link works only for
  the CBA account).  cc_pref `cba_link_mail_enabled|subject|body|private`;
  a text equal to the default is stored empty, so a better default later
  reaches it.  Placeholders `{name} {show} {title} {date} {time} {link}
  {station}`, replaced literally (any other brace stays).  Defaults in
  English, the same in `ArchivingService::LINK_MAIL_DEFAULTS` and the
  worker (the probe compares them).
- Sending: `rastatime_shared.alerts.send_mail(..., recipients=[...])` -
  the SMTP server and sender of Settings -> Alerts (§23.84); with own
  recipients the alert recipients are not needed.  The section warns when
  server or sender are missing.
- Migration 0090 (shared with §23.135): `cc_cba_upload.link_mail_at`,
  `link_mail_note` - "link e-mailed to ...", "link e-mail failed: ..."
  or why not (no producer with an address, no SMTP).  Archive Status
  shows the note in the column Note, the CSV in *Link e-mail*.  Before the
  migration the worker only logs it (column check per finished job), the
  page reads it through `to_jsonb(j)`.

**Risk.**  None for the broadcast (worker only).  `send_link_mail` never
raises: a failed e-mail leaves the job `done`; one refused address does
not stop the others.  SMTP timeout 15 s per producer - the worker loop
waits that long at most once per producer.  First e-mails to external
addresses over the station's SMTP: a test with the operator as producer
of a test show first.  Rollback: switch off, or `git revert`; the columns
can stay.

**Checks.**  `tests/unit/worker/test_link_mail.py` (10, no DB/SMTP),
`alerts_test.py` (recipients), probe `showtype_colors_linkmail_probe.php`
(settings round trip, page, Archive Status note).

### 23.135 Colours per Show Type (2026-11-24)

**Context.**  Every show has its own background and text colour (Edit
Show -> Style), typed in by hand.  The operator wants the colours to
follow the show type (§23.120), e.g. all live shows in one colour.

**Decision (operator Go 2026-11-24, with "apply to all shows of the
type").**
- Migration 0090: `cc_show_types.background_color`, `color` VARCHAR(6)
  NULL (hex without "#", like `cc_show`).  `Application_Model_Showtype`:
  `colorsReady()`, `normalizeColor()`, `colorMap()`, `applyColors()`;
  `save()` takes the two colours (validated, "#" and capitals accepted).
- Settings -> Show Types: column Colours (the label on its colours), the
  two fields with the colour picker of the show form, row action **Apply
  colours** (`Tracktype/apply-showtype-colors`, after a question) - every
  show of the type gets the colours of the type, a colour the type leaves
  empty stays.
- Show form: the type select carries `data-rt-colors` (the colour map);
  `add-show.js` fills `#add_show_background_color` / `#add_show_color` on
  a **change by hand** of the type - also under Edit Show (the operator
  changes the type deliberately).  Opening Edit Show and applying a
  template never recolour (no change event; the template's own colours
  follow).  The colours stay per show: the calendar, widgets and exports
  read `cc_show` as before.
- Found on the way: show templates captured `add_show_category` and
  `add_show_type` since 2026-11-10/16 but `applyShowTemplate` never wrote
  them back - now it does.

**Risk.**  None for the broadcast.  Migration additive; before it ran
the page and the form show no colours.  Rollback `git revert`.

**Checks.**  Probe `showtype_colors_linkmail_probe.php` (29 checks,
migration SQL in a rolled-back transaction: save/validate, colour map,
apply incl. empty colour, page, show form attribute).

### Addendum to 23.100 (2026-11-24, 0.167): Re-read Tags Keeps the Country without a Tag

Re-read Tags (§23.69) replaced every tag column with what the file
carries, so a file without a COUNTRY tag cleared the country.  Most
countries are set in RASTATIME - by hand, and now from the artist
research (operator wish 2026-11-24: about 18,700 music tracks without a
country, filled after review) - and rarely tagged in the files, so a later
Re-read would have wiped them.  Operator decision, option B of three (A:
leave it, C: write COUNTRY tags into the audio files - rejected, it would
change 18,000 files and their checksums): `reread_tags.KEEP_WITHOUT_TAG =
{"country"}` - an absent tag leaves the column, a present tag still wins.
Test `test_reread_without_a_country_tag_keeps_the_country`.  Active after
an API restart.

### 23.136 File Rows of One Timer Second Start in Row Order; a Lost Row Is Caught Up (2026-11-26)

**Context.**  2026-11-25 23:25:01-23:25:41, 39 s of dead air (alert at
23:25:31).  A music track with a 3.06 s clip (a 5.94 s file, the rest
digital silence) stood before a 310 s track.  Rows overlap by the 3 s
crossfade, so the successor's row started 0.064 s after it; both start
timers fired on the same whole second, and `threading.Timer` keeps no
order.  The successor ran first and adopted the queue; the short row then
took the successor for its predecessor, saw 0.0 s left (engine) against
310 s (rows), stopped the engine and pushed itself - the stop flushed the
successor.  After its 3 s nothing was armed (the successor counted as
started, the next row was 5 min away) until the schedule refresh caught
the successor up at +43 s.  The two queue-ahead timers had raced as well
(23:24:50.051, both rows queued behind the teaser).  The same pair had
come up on five dates since 2026-11-06; on 2026-11-15 the timers fired in
the right order.

**Decision (operator Go 2026-11-26, A + B of the evaluation).**
- **A1 - the file callbacks take turns.**  `_on_file_start` and
  `_on_file_queue_ahead` wait for `_file_chain_lock` (re-entrant: a start
  queues the held-back row and may start an earlier row first, on the
  same thread).  A callback that does not get its turn within
  `FILE_CHAIN_LOCK_TIMEOUT_SECONDS` (2 s) goes ahead without it - the
  behaviour before - so a slow start (planned restart at a track
  boundary, a hanging telnet call) never holds the next one up longer.
- **A2 - row order at the start** (`_start_in_row_order`, start timers
  only; a catch-up with an offset is not affected): a row that is on air
  already (the row after it started it) is not started again; a row whose
  later row plays (`_precedes_playing`, the guard the catch-up path has
  used since 2026-09-28) is skipped and leaves the engine alone; an armed
  file row that starts at most `SAME_SECOND_START_WINDOW_SECONDS` (1 s)
  earlier and has not started (`_earlier_rows_due`) starts first.  Both
  timer orders now give the same result: short row adopted, successor
  queued behind it, successor adopted, cross hands over.
- **A3 - queue-ahead in row order**: with nothing queued, a queue-ahead
  waits for an armed file row between the track on air and itself that
  has not started yet (`_earlier_row_waiting`) and is held back
  (`_defer_queue_ahead`) until that row starts - the 2026-10-03 path.  The
  held-back slot keeps the earliest row (several short rows used to
  overwrite each other, and the last one was queued first).
- **B - safety net** (`_catch_up_lost_file_row`, at the end of
  `_on_stop` for a file row): nothing on air, nothing queued, no DJ
  holding the files back - a later armed file row that is on air by the
  clock, has at least `LOST_ROW_CATCH_UP_MIN_SECONDS` (2 s) left before
  its row end (clipped at a show end) and whose own start timer is not
  due or running is caught up at its offset via `_arm_file_event` (no API
  round trip).  Before, such a row waited for the next refresh (up to
  2 min).

**Not done (option C of the evaluation).**  Capping the crossfade to a
part of the clip in the legacy timeline, so two rows never share a start
second - a change to every schedule's timing, not needed once the
playout copes with the case.

**Limits.**  B fires at the row end of the ended row: when cross pulled
that track early (the crossfade before it), its audio ended up to one
crossfade length before the row end, and that much silence remains
(probe: 2.9 s).  The skipped late start writes no cue mark and no
media-started notice of its own; its audio plays from the queue as it is.

**Risk.**  A sits in the path of every file start; the lock has a time
limit, the skip reuses a proven guard and only fires when a later row
already plays.  B is new behaviour; its failure mode is a row caught up
that should not play any more (narrow conditions, tested).  No migration,
no Liquidsoap script change: active after a PLAYOUT restart, Liquidsoap
keeps running.  Rollback: tag `live-2026-11-26`, `git revert`, PLAYOUT
restart.

**Checks.**  `tests/test_same_second_starts.py` (18 tests: both timer
orders of 2026-11-25 / 2026-11-15, skip and no double start, earlier row
outside the timer second, catch-up offset, lock time limit, queue-ahead
in both orders, earliest held-back row, ordinary tracks unchanged, B and
its limits); playout suite 1071 passed.  Probe against a temporary
Liquidsoap 2.4.6 with the replica chain (cross 3 s, telnet 1297) and the
real scheduler and engine, teaser -> 3.06 s row (32 kHz, 3 s of digital
silence) -> long row 64 ms later (`C:/Temp/optd/same_second_probe`):
old code with the 2026-11-25 order - silence after the long track was
flushed; new code with the forced wrong order and with the natural order
- no silence; lost long row - new code catches it up at +3.0 s (2.9 s of
silence, see Limits), old code silent to the end.

### 23.137 Cue Points for Downloaded Podcast Episodes (2026-11-26)

**Context.**  2026-11-26 11:25:44-11:26:51, 66.6 s of dead air (alert at
11:26:14).  The repeat of a podcast episode filled its show with one row
of 4,790 s; the last 65.4 s of the file are digital near-silence (mean
−85 dB, peak −61 dB), and the cue out stood at the full length.  The
playout worked as planned.  At the first airing the show ended 27 min
before the file did, the strict show boundary cut, and the silence never
played; the repeat's slot matched the file length.  Cause:
`podcasts/download.py` (`download_episode`) writes the file and its
`cc_files` row itself with cue in 0 / cue out = length and, since
2026-10-24, sends the analyzer only the loudness measurement
(`loudness_only`) - the analyzer's `analyze_cuepoint` never ran for a
downloaded episode.  The library-wide re-measurement (2026-11-01,
`cue_redetect_all.php`) covered the episodes downloaded until then, and
the Library button "Cue Points" skips files over 15 min.  The 97 episodes
downloaded since were never measured; 44 of them have silence to cut,
three more than 30 s at the end (65 s, 161 s and 2,244 s - the last one
has 8.4 min of audio, likely broken at the source).

**Decision (operator Go 2026-11-26, A + B of the evaluation).**
- **A - measure in the download** (`podcasts/cue_points.py`): before the
  row is written, `measure_cue_points` runs ffmpeg with the analyzer's
  filter (`highpass=frequency=80,silencedetect=noise=-60dB:duration=0.3`,
  both log prefixes) and its rule (`cues_from_silences`: only a silence at
  the top moves the cue in, only one that reaches the end - within 0.1 s
  of the stored length, or still open - moves the cue out; clamped like
  `CuePoints::clamp`).  Only when the podcast's default track type has
  `analyze_cue_points`, as an upload's type decides it (no type, no
  analysis).  Measuring before the row exists means no schedule row can
  hold the old values; the analyzer route was rejected because its
  callback (`/rest/media` -> `CcFiles::updateFromArray`) does not carry a
  cue change into scheduled rows.  ffmpeg as the analyzer finds it
  (`FFMPEG_PATH`, `PATH`) plus the legacy fallback `C:/ffmpeg/bin` - the
  API service has neither; below-normal priority, 180 s limit.  No
  ffmpeg, a failed run or a timeout keeps cue 0 / length: the download
  never fails here.  A tail over 30 s is logged as a warning.
- **B - the existing episodes once**, with the existing bulk tool
  (`frontend/legacy/scripts/cue_redetect_all.php`, no new code): an input
  report listing every episode of a cue-analysed track type that still
  carries cue 0 / length (197, including those measured on 2026-11-01
  without silence) as `skipped` rows -> `--dry-run <csv>` -> review -> `--apply
  --skip-flagged`; the outliers (tail over 30 s) are decided by hand.
  The tool propagates into upcoming rows and lays the instances out
  again; `--restore` writes the old values back.  Run 2026-11-26: 197
  measured in 431 s, 42 changed, 0 differences to the analyzer's logic;
  39 written (one upcoming instance laid out again), the three outliers
  left to the operator (report `logs/cue_redetect-20261126-203613.csv`).
  On 2026-11-27 the operator had the three written with their measured
  values as well (`--apply` with the three-row report
  `logs/cue_redetect-20261127-outliers.csv`; 25715 2.905 / 506.412 s,
  25716 0 / 2740.916 s, 25740 4.401 / 4724.641 s; none was scheduled).

**Not done (option C).**  The Library button for files over 15 min - a
synchronous request under `FcgidIOTimeout 120` would need a time budget
per click; rarely needed once A and B are in.  Backlog, Defer.

**Limits.**  A shortened episode turns silence in the file into free time
in the show: Auto DJ / the buffer track (up to 60 s) can fill it, silence
inside a file never.  A show cut exactly to the file length keeps a gap
when nothing fits.  The download takes a few seconds longer (about 4-10 s
per hour of audio).

**Risk.**  Low: the measurement sits in the download only, after the file
is in place, and every failure falls back to the old values.  Active
after an API restart (no PLAYOUT or Liquidsoap restart).  Rollback: tag
`live-2026-11-26b`, `git revert`, API restart; B with `--restore`.

**Checks.**  `podcasts/tests/test_cue_points.py` (parsing, the analyzer's
rule on the episode of 2026-11-26, failures, ffmpeg lookup, a real ffmpeg
run, the download with and without cue analysis); read-only comparison of
the new code with the analyzer's logic over all 199 episodes at cue 0 /
length (`C:/Temp/optd/podcast_cues/parity_check.py`).

### 23.138 Device Buffer of the Local Output - PortAudio Underflow No Longer Ends the Engine (2026-11-27)

**Context.**  Since 2026-09-02 Liquidsoap died six times with
`Failure("Portaudio error in write_stream: Output underflowed")`
(2026-09-17, 11-05, 11-16, 11-19, 11-22, 11-26 - four in eleven days).
Each time the clock thread of `output.portaudio` failed, the main loop
exited and NSSM restarted the engine (exit 2): 10-15 s without streams,
recording and Tascam, the playout caught the running title up, no
dead-air alert (under 30 s).  Not memory (instances 4-87 h old), not the
version (2.4.6 since 2026-10-10).

**Mechanism** (Liquidsoap 2.4.6 `portaudio_io.ml`, `clock.ml`; PortAudio
19.7 `pa_win_wmme.c`).  `output.portaudio(device_name=...)` resolves the
first name match - the Tascam's MME entry - and, without `latency`, opens
it with the device's default high output latency of 0.18 s.  When the
OCaml threads stall as a whole (runtime lock, GC) the portaudio clock
cannot write while winmm keeps playing the queued buffers; once all of
them are done, `Pa_WriteStream` returns `paOutputUnderflowed` - only a
notice, the data is still written.  Liquidsoap's `handle` turns every
PortAudio error of `write_stream` into a `Failure`, and
`Clock.wrap_errors` without an `on_error` handler re-raises it: the
whole process exits.  The 2 s bridge (`portaudio_clock` since 2026-05-28,
mksafe and buffer.adaptative since 2026-09-14) absorbs a late main clock only - days with many main-clock
delays ≥ 0.18 s passed without a crash.  The production stalls were
0.20-0.54 s; three of five November crashes fell in the exact second the
playout queued the next title ahead (request resolution), the real cause
of the stalls is not proven.  Upstream (main) is unchanged.

**Decision (option A, Go 2026-11-27).**  The renderer writes
`latency=1.0` into `output.portaudio` whenever a device is selected (by
name or by index; PortAudio's default stream ignores the value, so the
os-default path stays without it).  Machine setting
`RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_LATENCY`: seconds (0.05-5.0, clamped,
comma accepted), `default` / `none` / `off` = no argument (PortAudio's
own value, the old behaviour); an unusable value is logged and replaced
by 1.0.  `liquidsoap_config.parse_local_output_latency`,
`_render_local_output_block(latency=)`, pass-through in
`render_rastatime_liq` / `write_rastatime_liq` and the CLI
(`--local-output-latency`), read in `__main__._local_output_latency`;
the start log names the value.  The Tascam plays about 0.8 s later than
before (operator: not relevant).

**Probe 2026-11-27** (`C:/Temp/optd/crash_pa`, temporary Liquidsoap
2.4.6 with the rendered block on the Realtek MME entry, silence).
Freezing the process (`NtSuspendProcess`, up to 6 s) never underflowed:
winmm's feeder runs inside the process and freezes with it - not the
production picture.  Forced GC stalls (`runtime.gc.full_major` /
`compact` over a large heap, `gc_probe.py`) stop only the OCaml threads:
the default buffer died at a 0.19 s stall with the production message;
`latency=1.0` rode out stalls of 0.63, 0.67, 0.74, 0.76-0.99 and 1.06 s.
A minimal script without the renderer (`output.portaudio` straight on
the main clock) behaves alike: default died at the second 0.63 s
compaction, `latency=1.0` rode out ten of 0.63-0.69 s.
Open probe on the Tascam itself (second MME client, silence, 10 s,
`latency=1.0`): opened, self-synced, clean exit; the production instance
was not affected.  One-hour run with `latency=1.0` (Realtek, 11:04-12:04,
120 samples): the bridge held 1.94-2.14 s after the start, `safe_blank` only once at
the start, no `Buffer emptied`.

**Live since 2026-11-27 11:21.**  PLAYOUT restart by the operator; the
rendered `rastatime.liq` has `latency=1.0`, the start log says `device
buffer 1.0 s`, Liquidsoap restarted by plan at the playout start
(about 8 s until the catch-up of the running row - the quiet-moment
path, not a track boundary), its audio session is active on the Tascam,
one `safe_blank` at the start and none after it.

**Not done.**  (B) `on_error` on `portaudio_clock` - the process would
survive, but Liquidsoap detaches the output and the Tascam stays silent
until the next restart.  (C) upstream issue (log `paOutputUnderflowed`
in `write_stream` and keep going, like `output.alsa`'s underrun
recovery) - text drafted, posted by the operator.  (D) smaller stalls,
(E) a separate feeder process - deferred.

**Limits.**  A stall longer than about one second still ends the engine
as before; the stalls themselves remain (streams and recording do not
notice them).

**Risk.**  Low: the open on the Tascam with `latency=1.0` was probed
before activation; worst case MME would refuse the value at start
(engine loop) - rollback `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_LATENCY=default`
or tag `live-2026-11-27b` + `git revert`, each with a PLAYOUT restart.
Active after a PLAYOUT restart (Liquidsoap restarts by plan because
rastatime.liq changed).

**Checks.**  `tests/test_local_output_bridge.py` (default 1.0 after the
device line, float literal, `default` omits it, index fallback, no value
on the os-default stream, render/write pass-through, parser incl.
clamping and NaN, machine setting with warning, `liquidsoap --check` of a
render with `latency`); playout suite 1099 passed.

### 23.139 Settings Forms Save Only When Complete - Auto DJ and General (2026-11-28)

**Context.**  On 2026-11-27 two dead-air alerts (15:59, 17:00) came from
leftover gaps of 21.4 s and 6.0 s inside the range of the Auto DJ buffer
track (§23.107) - but `cc_pref auto_dj_buffer_playlist_id` was empty.  The
daily backups show all four buffer keys at their defaults at once from
2026-11-17 on (2026-11-16 03:30: 715 / fade / 60 / 3.0; 2026-11-17 03:30:
empty / cut / 60 / 3.0); the last buffer track was queued on 2026-11-16
14:30, followed by two saves of Settings -> Auto DJ (the second 5 s after a
reload, an aborted page request before it).

**Mechanism.**  `autoDjAction` stored the default for every POST field
that was missing (`$values['auto_dj_buffer_playlist_id'] ?? ''` and so
on).  The Save buttons (top and bottom, HTML5 `form=` attribute) are
clickable while the page is still loading, and a browser keeps a page
whose loading was cut off on screen with working buttons; the form then
holds only the fields parsed so far.  The page was ~785 KB because the
saved logo (PNG 397 KB) was inlined as a base64 data URI (~530 KB) right
ahead of the Buffer Track fieldset.  Settings -> General has the same
shape: its Save sits at the top of the form, and `indexAction` reads the
Live Text, FTP and Radioplayer fields with `?? default` - a cut-off post
would have emptied them before the first plainly read missing field
(`$values['enable_tunein']`) raised an `ErrorException` (legacy error
handler) and aborted the rest.  My Profile is safe: `cu_login` is a
required element and the other fields are read with `isset()`.

**Decision (A + B, Go 2026-11-28).**
- (A) A hidden field `form_complete=1` is the last field of each form.  A
  POST without it saves nothing, logs `post without form_complete (N
  fields) - page not fully loaded, nothing saved` and shows a red note
  (gettext, DE/FR/ES): "Not saved: the page had not finished loading.
  Wait until it has loaded completely and save again."
  - Auto DJ: `preference/auto-dj.phtml` after the Buffer Track fieldset.
    With `form_complete` present, a missing select / number / text field
    keeps its stored value (a tab opened before that field existed);
    the checkboxes keep "missing = off".  Every accepted save logs one
    line with the changed values (`Auto DJ settings saved:
    buffer_playlist 715 -> none, buffer_end_mode fade -> cut`, the
    description only as `show_description changed`, or `no change`),
    from `PreferenceController::autoDjSettingsSnapshot()` before and
    after.
  - General: `form/preferences.phtml`, after the submit and inside THAT
    form tag - `preference/index.phtml` wraps the ViewScript in a second
    form tag; the browser ignores the nested start tag and the inner
    `</form>` ends the form, so a field after `echo $this->form` would
    never be sent.  The check runs before `$form->isValid()`.
- (B) The logo preview loads from the new action
  `preference/auto-dj-logo?v=<mtime>` (ACL: Program Manager, like the
  other Auto DJ actions).  It takes no parameter, reads only the path in
  `cc_pref auto_dj_logo_path`, answers 404 unless the file is a readable
  image, and sends `Cache-Control: private, max-age=86400` and
  `nosniff`.  The view script shrank from ~640 KB to 107 KB.
  Follow-up the same day: the access log showed the logo fetched in
  full on every page view - the session start had added `Pragma:
  no-cache` and `Expires: 1981`.  The action now removes both (as
  `LibraryController::artworkAction()` does for the covers), sends
  `Last-Modified` and answers `If-Modified-Since` with 304.

**Probe 2026-11-28** (CLI, controller actions called directly, log to a
scratch file, no front-controller dispatch).  Auto DJ: the rendered form
ends with `form_complete`, no data URI, logo src = the new action; a post
cut after the first fieldset is refused and changes nothing; a complete
post from a page without the buffer fields (inside a rolled-back
transaction) changed only the edited genre, the buffer settings stayed,
the log line named exactly that change; the logo action answered 200,
`image/png`, 396,699 bytes = the file.  General (in-memory session
handler): `form_complete` is the last of 218 fields before the first
`</form>`; a cut-off post is refused before validation, `cc_pref`
unchanged (checksum).  Unauthenticated `curl` on the three routes: 302 to
the login, no 500.

**Limits.**  The guard only knows "complete or not": a complete post
from a much older page version still saves the checkboxes it shows.
Other pages with a plain POST were not changed (they are small or
already validate required fields).

**Risk.**  Low.  Worst case the hidden field gets moved out of its form
later and every save of that page is refused - visible at once, nothing
on air changes; the TEST_PLAN entry covers it.  PHP is live on save
(OPcache off); the translations need an Apache restart (English until
then).  Rollback: tag `live-2026-11-28` + `git revert`.

**Checks.**  TEST_PLAN A2.15; the probes
`C:/Temp/optd/form_guard/autodj_probe.php`, `general_probe.php` and
`logo_cache_probe.php`.

### 23.140 Cue Points at the On-Air Level - Long Fade-Outs No Longer Reach the Dead-Air Detector (2026-11-28)

**Context.**  Between 2026-11-18 and 2026-11-28 the dead-air detector
raised seven short alarms (12-14 s) in the middle of music shows, each
followed by a cue out set by hand.  The transitions were on time; the
outgoing track faded out over ~20 s.  The cue detection (§23.45,
`CuePoints::detect`, analyzer `compute_silences`, podcasts §23.137) puts
the cue out where a file becomes digitally quiet: ffmpeg `silencedetect`
at -60 dB PEAK.  The detector (`blank.detect`, threshold -50 dB, 8 s)
measures RMS after the per-track gain: a fade-out stays above the -60 dB
peak for many seconds while it is already under -50 dB on air, and the
3 s track crossfade cannot hide that.  A read-only count (3,000 of 23,988
music tracks, RMS per 100 ms + R128 gain): quiet tail under -50 dB on air
> 4 s 12.6 %, > 8 s 1.4 % (~340 tracks), > 12 s 0.4 %; quiet head > 3 s
2.4 %.

**Constraint.**  The playout must not decide by level on air: the
timeline only holds when every row plays its full length (lesson of the
quiet tail, 2026-10-01).  `cross` buffers 3 s of each track end, so a mix
point with the tail running under the successor (option C-b) would need a
~20 s buffer or two players - weeks of work and a high risk.  The quiet
part therefore goes into the cue points, measured in advance.

**Decision (option C-a, Go 2026-11-28: -50 dB, cue in included, every
track type that analyses cue points).**  One rule on top of the silence
detection's cue points ("base"), in `rastatime_shared.cue_levels` (Python)
and `Application_Model_CuePoints` (PHP twin):
- RMS per 100 ms window: the same decode as the silence detection, a
  second `-filter_complex` branch `aresample=22050,asetnsamples=2205,
  astats (Overall RMS_level),ametadata=print` - both channels, full-scale
  square = 0 dB, reported on stderr.  About +0.4 s per 6-minute track.
- On-air level = RMS + the gain the playout applies (`file_gain_db`):
  the track type's fixed gain when its loudness analysis is off, R128
  target - integrated loudness (a boost capped by the true peak), or
  ReplayGain + modifier; Settings -> Streams decides.
- Cue out = end of the last window >= -50 dB + 1 s; cue in = start of
  the first such window - 0.5 s.  Only when the point moves by more than
  3 s (the crossfade covers less) and by no more than 30 s at the end /
  15 s at the top - a longer quiet passage may be meant: it is left alone
  and reported (`tail-over-cap` / `head-over-cap`).  No window at
  -50 dB (`no-signal`): base cue points.
- Both twins answer the cases of `backend/shared/tests/cue_level_cases.json`
  (21 cue cases, 10 gain cases, 3 parser cases): `cue_levels_test.py`
  and `frontend/legacy/scripts/cue_levels_check.php`.

**Where it runs.**
- Library button "Cue Points" (`redetectCuePointsAction`): with the
  file's gain from `CuePoints::onAirGainForFile()`; the log line names the
  silence detection's values, the rule's note and the gain.
- Bulk run `cue_redetect_all.php --dry-run --all`: only track types with
  "Analyze cue points" (`--types` overrides), report columns `type`,
  `gain`, `base_in/out`, `level` (the note).  Cue points set by hand stay:
  a file whose stored pair matches neither the base nor the new values nor
  the untouched 0 / length gets the flag `manual` and no change.
  `--apply` / `--restore` read the reports as before (also the
  2026-11-01 ones).
- Analyzer import: `analyze_cuepoint(levels=True)` keeps the windows,
  `apply_level_cues` runs after the loudness steps with
  `import_gain_db()`.  The legacy import message carries
  `options.level_cues` (mode, target, ceiling, ReplayGain modifier),
  `options.fixed_gain_db` and `track_types[].fixed_gain_db`; without them
  (an old message) the analyzer keeps the silence detection's values, and
  an old analyzer ignores the new fields (pydantic).  A failing combined
  run falls back to the silence detection alone.
- Podcast download (`podcasts/cue_points.py`): the combined graph adds an
  `ebur128` branch for the integrated loudness unless the track type has
  a fixed gain; no usable summary -> base cue points.

**Not changed.**  Playout, Liquidsoap, the dead-air detector, the database
schema; the track editor still accepts any cue point by hand.

**Probe 2026-11-28** (read-only).  PHP and Python on the same five library
files: identical cue points (309.100, 5.700-92.000, over the cap, 354.200,
387.400).  The two tracks of the 02:12 and 04:42 alarms would have got
354.2 s and 387.4 s (the operator's hand values 359.737 / 389.643 stay).
Library action called directly on three unchanged files: 3 measured,
0 changed.  Speed: PHP read ffmpeg's ~600 KB of level lines through a
pipe in 2.3 s, through a temporary file in 0.87 s - stderr now goes to a
temporary file.

**Limits.**  The level is measured before Stereo Tool, which lifts quiet
passages a little: the rule trims slightly more than the detector would
need (the 02:12 calibration: model 14.4 s, detector ~11 s).  The audible
part of a long fade stays (under -40 dB for more than 8 s: 8.6 % of the
sample).

**Risk.**  Low to medium: the bulk run moves ~3,000 cue outs (mean
1.2 s); only rows of shows that have not started follow, and music is
scheduled shortly before air.  An import never fails because of the rule.
Rollback: `--restore <report>`, tag `live-2026-11-28c` + `git revert`,
ANALYZER / API restart.

**Checks.**  TEST_PLAN A2.16; `cue_levels_check.php`; the probes
`C:/Temp/optd/fade_count/php_probe.php`, `twin_check.py`,
`button_probe.php`.

### 23.141 Planned Liquidsoap Restart - Start after a Slow Stop, Wait for a Connected DJ (2026-11-30)

**Context.**  On 2026-11-28 22:00 the hard memory limit (§23.27) armed a
planned restart, which ran at the show boundary between a line-in row
and the first file of the next show.  The station was silent for about
47 s.  Windows event log (nssm 1040/1011/1023) and the Liquidsoap log
show the sequence.  Liquidsoap's own shutdown was complete at once
(`>>> LOG END`).  The process then hung in the Stereo Tool library at
exit ("Waining for instance 1 to enter Disabled state..."; once in nine
exits since 2026-11-16).  The NSSM service host killed it after its
default stop methods (Ctrl-C 1.5 s + WM_CLOSE 1.5 s) at 3.03 s.
`nssm restart` had already given up at 2.85 s ("Unexpected status
SERVICE_STOP_PENDING in response to STOP control") and starts nothing
after such a stop.  `restart_liquidsoap_service` then waited 30 s for a
fresh instance that nobody started (`_liquidsoap_restarted_recently`)
and 5 s before attempt 2, which started the service at 22:00:43.  The
DJ of the ending show was still connected (until 22:00:01.5); the
switcher was already back on the schedule.  A probe (a private instance
stopped the way NSSM stops it, `C:/Temp/optd/restart_gap/run_probe.py`)
measured Ctrl-C to exit at 0.3 s without and up to 1.6 s with Stereo
Tool, with or without a connected source client and after 1,000
rejected logins: never killed.  The connected DJ was not the cause; the
hang is rare, and Stereo Tool alone takes most of the 2.85 s window.

**Decision A (operator Go 2026-11-30) - start after a slow stop.**  In
`restart_liquidsoap_service`, only after a non-zero `nssm restart`:
`_start_after_slow_stop` reads `nssm status`
(`liquidsoap_service_status`, UTF-16 NULs dropped).
- SERVICE_STOP_PENDING: poll every 0.25 s for at most 20 s until
  SERVICE_STOPPED.
- SERVICE_STOPPED (at once or after the poll): `nssm start`.  Exit 0 ends
  the restart as a success, like a successful `nssm restart`.
- Any other state (RUNNING, START_PENDING, PAUSED, unreadable), a stop
  that does not finish within 20 s, or a failed start: the existing
  verification (`verify`) and retries run unchanged.

The normal path (exit 0) never reads the state.  The 2026-09-07 case
(SERVICE_PAUSED after a start that did happen) still goes to the
verification.  On 2026-11-28 the start would have followed at about
3.1 s; with Liquidsoap's own start that is about 8 s instead of 47 s.

**Decision B (operator Go 2026-11-30) - wait while a DJ is connected.**
`PlayoutScheduler._restart_waits_for_dj(reason)` is True while the
switcher reports a master or show DJ connected
(`is_master_connected()` / `is_show_connected()`).  It deliberately
does not check "a DJ is on air" (`_dj_on_air`), because on 2026-11-28 the
switcher state was already SCHEDULED while the DJ was still connected.
It is checked in three places:
- `_on_file_start`: an armed `_boundary_restart_pending` stays armed and
  waits for the next file-to-file boundary after the DJ has disconnected.
  Since the schedule keeps running under a DJ (§23.122, standard since
  2026-11-30), file rows start under a DJ too, so a track boundary alone
  no longer means nobody is live.
- `_maybe_nightly_restart` and `_maybe_settings_restart`: with a DJ
  connected they return without restarting and without arming, and are
  checked again on the next cycle.  A DJ show without file rows looks
  quiet to `_quiet_for_restart_locked`, and the quiet-moment path would
  otherwise restart at once and cut the DJ off.

The warning "Planned Liquidsoap restart (...) waits: a DJ is connected"
is logged once per wait.  The hard memory limit waits too.  Memory grows
by about 19 MB/h on a music day; a flood of rejected logins ends once
the DJ is accepted (BACKLOG); the machine has 15.4 GB.

**Kept (C).**  `_on_stop` clears `_current_event` when a row ends, so the
first file after a webstream or line-in row whose STOP came first counts
as a boundary (`prev_event is None`).  The live row is over and the gap
is as good as file-to-file, so the behaviour stays; only the docstring
of `_boundary_allows_restart` now says so.  The NSSM stop times are not
shortened (D, no-go): Stereo Tool needs up to 1.6 s for a normal exit,
and a kill after 1.5 s would hit almost every stop.

**Not changed.**  The rendered script, Liquidsoap, the standby source,
the restart triggers, "Apply now" (an explicit operator action), the
boot-window restart.  Live after a PLAYOUT restart only; Liquidsoap does
not restart.

**Risk.**  Low.  A only changes the failure branch, and its worst case is
today's retry.  With B the restart comes later by the length of the DJ's
connection.  A real SERVICE_STOP_PENDING cannot be produced without a
throwaway NSSM service (administrator).  The acceptance is therefore the
next real case: playout log "stopped ... after nssm gave up on the stop -
starting it" and "started after the slow stop".  Rollback: tag
`live-2026-11-30c` + `git revert`, PLAYOUT restart.

**Checks.**  `tests/test_liquidsoap_service.py` (slow-stop cases: wait
then start, already stopped, running -> verification, other states, stop
that never finishes, failed start, success without a state read) and
`tests/test_restart_waits_for_dj.py` (master/show/neither, connected but
not on air, boundary waits and follows after the disconnect,
quiet-moment and hard-limit paths not armed, settings path without the
30-minute hold, one log line per wait), TEST_PLAN A2.17.  BACKLOG "Geplanter
Liquidsoap-Neustart an der Sendungsgrenze".

### 23.142 Warning about a DJ Login Rejected Again and Again (2026-12-01)

**Context.**  Every rejected harbor login costs Liquidsoap memory that it
never gives back: 46-62 KB in the probe of 2026-11-30 (BACKLOG "Abgelehnte
DJ-Logins treiben Liquidsoaps Speicher hoch", probe (a)), 52 KB measured in
production on 2026-12-01.  The leak sits in the harbor itself, not in the
round trip to PLAYOUT.  An encoder with automatic reconnect that is left
running before or after its show dials in every 2-3 s for as long as
nobody stops it.  On 2026-11-28 one did so for 68 min (3,846 attempts, +1.4
GB, the hard limit restart of §23.141 followed); on 2026-11-24 another one
for 26 min after the end of its show.  Nobody noticed: the rejections are
refusals without a password check (`not-host`, `no-show`), so the
brute-force brake rightly ignores them, and the memory warning only comes
at its threshold, without the cause.  The Liquidsoap log since October
holds 20 runs: the short ones (a DJ a few minutes early, a typo) lasted 1-6
min with up to 185 attempts; only the two harmful ones lasted longer (26
and 68 min).

**Decision (variant A of the evaluation, operator Go 2026-12-01).**
- `dj_auth.RejectionRuns` keeps, in memory, one run per source, login and
  address: first and last rejection, count, the reason of the latest one.
  A run ends after 5 min without a rejection or when the same login from
  the same address is accepted.  `DjAuthenticator` records every rejection
  of a known source (`not-host`, `no-show`, wrong password also from an
  allowed address, an address under the brake, an empty user or password,
  an implausible early-login hold); an unreachable web application
  (`error`) is no rejection.  Recording never raises.
- The preflight scan (every 15 min, `_scan_dj_login_rejections`) turns
  every run that is still going on and lasted at least 15 min with at least
  100 attempts into one warning `dj_login_rejections` (severity warning):
  source, login, count, minutes, start time, reason and a message for the
  alerts.  The first scan after the end of the run clears it.  The object
  is created once in `__main__` and handed to both.
- The warning **never names the address**: the banner is shown to every
  logged-in role (ACL `api` for Guest), and the message goes out by e-mail
  and Telegram.  The address stays in the playout log (`dj-auth: ... from
  ...`).  The message is kept under 200 characters, the part of a
  preflight warning the alert text quotes.
- Banner (`common.js`) and alert title ("DJ login rejected again and
  again") as for the other types; the banner strings are in the legacy
  catalogue (de/fr/es).

**Thresholds.**  15 min and 100 attempts, chosen from the runs in the log:
no short run reaches them, both harmful ones do.  With the 15-minute scan
the warning comes 15-30 min after the start of a run; a run that ends by
itself within 15 min stays silent (2026-12-01: 11 min after the show,
296 attempts).

**Not changed.**  The brake, the allow list, the firewall watch, the
harbor and the rendered script.  The leak itself stays (a fix belongs in
Liquidsoap; keeping the connections away from the harbor is idea (c) of
the BACKLOG entry).  Live after a PLAYOUT restart (Liquidsoap does not
restart); the German, French and Spanish banner texts after an Apache
restart (gettext keeps the catalogue per process).

**Risk.**  Low.  The recording sits in the login check, but only in memory,
under a lock and without exceptions.  A DJ who dials in more than 20 min
before the show also gets a warning - that costs memory too.  The
thresholds rest on 20 runs.  Rollback: tag `live-2026-12-01` + `git
revert`, PLAYOUT restart.

**Checks.**  `tests/test_dj_login_rejections.py` (runs: long, short, few
attempts, pause, ended, accepted, kept apart, order, never raises;
recording at every rejection, not for `error` or an unknown source; scan:
warning without the address, master source and unknown reason, clearing,
no runs, alert text <= 200 characters, alert title), TEST_PLAN A2.18.

### 23.143 Show Values after the Show Ended: Category, Own Production, Hosts (2026-12-02)

**Context.**  Category (§23.105), Own production (§23.83), Host names
(§23.133) and Hosts involved (§23.97) are edited in Edit Show → What.  The
calendar context menu offers Edit Show only on episodes that have not ended
(`CalendarService::makeContextMenu`); an ended episode gets View and Extras.
A show with future episodes could still be corrected through one of them,
a one-off show or an ended series not at all - but the reports (Programme
Minutes per category, People Involved) are mostly completed afterwards.

**Decision (operator Go 2026-12-02).**
- **Extras → Category** (new, admins and program managers): a small dialog
  with the category of the episode's show, free text with the categories in
  use as suggestions (as in Edit Show).  Actions `schedule/category-dialog`
  and `schedule/category-save` (POST, CSRF, admin / PM, else 403); stored
  with `YearlyReportService::setCategory`.
- **Extras → People Involved** gets the values of the show above the guests:
  Own production, Host names (the chips of Edit Show: `add-show.js
  setupHostNames` takes the elements as a second argument now) and Hosts
  involved, shown while Own production is ticked as in Edit Show.
  `people-save` with `show_fields=1` writes them through
  `ArchivingService::saveEpisodePeople`, which checks every value (hosts
  0-999, names, guests) before it writes anything and keeps the order of
  Edit Show (with names, Hosts involved becomes their number).
- **Rights (operator):** the values of the show are changed by admins and
  program managers only (as in Edit Show); hosts see them read-only and a
  post of them by a host gets 403.  The guests stay with admins, program
  managers and hosts; Archive Online stays with admins, program managers and
  hosts; Teasers and Category with admins and program managers.
- The values belong to the show: a change from any episode applies to all
  its episodes and, since the reports read the current values, to the
  reports of every year.  The dialogs say so.  Values per year or per
  episode would be a different data model (BACKLOG idea).
- Not chosen: offering Edit Show on ended episodes.  The form always posts
  times and repeats too, and `ShowService` lays out the episodes again - for
  a show in the past that endangers its history.

**Not changed.**  The database (no migration), Edit Show, Edit Episode,
the reports.  Live with the next page load; the German, French and Spanish
texts after an Apache restart.

**Risk.**  Low.  Writes only the four values (plus the guests as before),
behind CSRF and the role check.  The one shared piece is the host-name chip
code of Edit Show; its call without the second argument is unchanged.
Rollback: tag `live-2026-12-02` + `git revert`.

**Checks.**  `C:/Temp/optd/show_values_probe.php <show> <host user>` (36
checks: Extras per role, both dialogs for admin and host, saves, refusals,
403 for a host, nothing written on a refused value, all writes in a
rolled-back transaction); TEST_PLAN A2.19.

### 23.144 External Mount Points in the Listener Statistics (2026-12-02)

**Context.**  The collector of the playout (`history/stats.py`, every
120 s) polled only the station's own Icecast mounts (`/admin/stats.xml`,
Settings -> Streams).  On the reference machine the stream is relayed
by a provider (AzuraCast): its server pulls the local mount, the
listeners connect there.  Measured on 2026-12-02: the local mount had 6
connections - two provider relays and four monitoring clients, all
behind the HTTPS proxy with the address 127.0.0.1 - and not one
listener; the provider's mounts had 9.  Over the 30 days before, the
local mount averaged 1.67 "listeners" (82 % of the samples <= 1).

**Decision (operator Go 2026-12-02, part 2 of the evaluation).**
- **Settings on Analytics -> Listener Stats**, box "External Mount
  Points" (Super Admin / Admin).  Not on Settings -> Streams: every save
  there re-renders the playout script.  Two cc_pref values, no
  migration: `listener_stats_external` (JSON list of {url, type,
  enabled}) and `listener_stats_relay_agents` (one per line).  Action
  `listenerstat/external-save` (POST, CSRF, admin, else 403) checks
  every address against its type, refuses duplicates, at most 10 mounts
  and 20 user agents of up to 100 characters.
- **External statistics without passwords:** AzuraCast through the
  station's public now-playing API (`https://server/listen/<station>/
  <mount>` -> `/api/nowplaying/<station>`, `station.mounts[].listeners.
  current` = connections like Icecast, not unique addresses), Icecast
  through `status-json.xsl`, Shoutcast through `statistics?json=1`.  One
  request per statistics page per poll, 10 s timeout, after the local
  mounts.  The name in `cc_mount_name` is server[:port] + mount
  (`external_mount()`, PHP twin `ListenerStat::externalName()`).
- **Relays left out by user agent** (operator choice): behind the proxy
  the address cannot tell a relay from a listener, so the collector reads
  `/admin/listclients` of each local Icecast mount (same admin login as
  `stats.xml`) and subtracts the connections whose user agent contains
  one of the patterns (case-insensitive; Icecast 2.4 `UserAgent`, 2.5
  `useragent`), never below 0.  A missing relay subtracts nothing.  The
  playout log names the left-out connections whenever they change.  An
  unreadable client list keeps the raw count (warning).  The suggestion
  before the first save is `Liquidsoap`; provider and device names are
  entered by the operator, never in the repository.
- **Status:** each external mount reports `ext<position>` into the
  existing `stream_stats_status:*` rows (`OK`, or `kind|UTC|detail`
  with the new kind `missing` = the server no longer lists the mount);
  the status box shows one line per active external mount.
- **Total line** (operator): with more than one mount in the range,
  `ListenerStat::getDataPointsWithinRange` adds "Total", the sum per poll
  (the collector pushes every mount of a poll with the same timestamp).
  Show Listener Stats already summed all mounts.

**Not changed.**  Settings -> Streams, the stream outputs, Liquidsoap,
the database.  Numbers before 2026-12-02 keep the relays and lack the
provider's listeners - not comparable with later ones.  Live after a
PLAYOUT restart (Liquidsoap does not restart) and, for the translations,
an Apache restart; the box itself is live with the next page load.

**Risk.**  Low to medium, statistics only.  The collector thread is
outside the audio path; every request is caught.  A slow provider costs
at most 10 s per poll after the local mounts.  The provider can change
its API - the status line then shows it.  One extra local request per
mount and poll (`listclients`).

**Checks.**  `pytest backend/playout/tests/history/external_stats_test.py`
(23: addresses, prefs, answers of the three types, relays in both
Icecast spellings, unreadable client list, never below 0, one request
for several mounts, server down, no JSON, other shape, missing mount,
status once per change); `C:/Temp/optd/external_mounts_probe.php
<host user>` (41: name twin, save and refusals, page for admin and host,
save action, status lines, Total = sum per poll, all writes rolled back);
TEST_PLAN A2.20.

### 23.145 Show and DJ in the Dead-Air Alert (2026-12-03)

**Context.**  The dead-air alert (§23.84) said only "No audio on the
broadcast bus for N s."; whoever received it had to open the calendar
to find out which show (and whom) to call.

**Decision (operator Go 2026-12-03).**  `PlayoutAlerts.context_provider`
(set in `__main__` once the source switcher exists) is called with the
Unix time the silence began (the time of the `blank` event minus the
threshold) and returns one or two sentences that are appended to the
alert and, unchanged, to its all-clear:
- **the show in the calendar**: the episode of `cc_show_instances`
  covering that moment (not deleted, `modified_instance = false`),
  `Show on air: Name (HH:MM-HH:MM).` in station time, or `No show in the
  calendar.`  From the calendar, not from the schedule: an episode
  without content - a common cause of dead air - is named too (the
  `bus_show` of the scheduler knows only episodes with items);
- **a connected DJ** (operator): `Master DJ 'login' connected.` /
  `Show DJ 'login' connected.` while the source switcher reports the
  source connected.  The login is the one `DjAuthenticator` accepted last
  for that source (`last_accepted()`, new); the Show Source takes one
  client at a time.  Without a known login: `A Show DJ is connected.`

Each part is left out on its own when it cannot be determined (logged);
the alert goes out in any case.  The DJ login appears in alerts as with
§23.142; show names and logins go only to the station's own channels and
never into the repository.

**Not changed.**  Detection (blank.detect in rastatime.liq), threshold,
suppression, the other alerts.  Live after a PLAYOUT restart (Liquidsoap
does not restart).

**Risk.**  Low.  One small database query when an alert is raised, in
the listener thread, behind try/except.

**Checks.**  `tests/test_dead_air_context.py` (14: texts of alert and
all-clear, the moment asked, no provider, failing provider, next silence,
station time, naive times, no show, DJ states and logins, refused login
not remembered, parts left out); read-only check against the calendar
(2026-11-25 23:25 named the right episode); TEST_PLAN A2.21.

### 23.146 Duplicate Webstreams and Line Inputs (2026-12-03)

**Context.**  The library offered Duplicate for playlists and smart
blocks only.  The two existing actions accepted any request of any
logged-in user (no method or rights check; a Guest could create
playlists that way) and did not catch a missing original.

**Decision (operator Go 2026-12-03, with the hardening).**
- **Duplicate Webstream** (`library/duplicate-webstream`): Propel
  `copy()` of `cc_webstream` under "Copy of …" (255 characters), owned by
  the current user, fresh utime / mtime, no lptime; the columns Propel
  does not know (`input_gain_db`, `bridge_seconds`,
  `bridge_max_seconds`) copied by SQL from the original (the buffer
  tolerated before migration 0079, as `Application_Model_Webstream::save`).
- **Duplicate Line Input** (`library/duplicate-linein`):
  `Application_Model_Linein::duplicate()` reads the line-in from the
  API (`GET /api/v2/audio/linein/<pk or uuid>`) and creates the copy there
  (`POST`, as the edit dialog does): device, device name, channels, input
  gain, default length, description, enabled, priority; "Copy of …" (128
  characters).  A copy is an ordinary new row - nothing changes for the
  playout until it is scheduled.
- **Rights = Edit** (operator): webstream, playlist and smart block for
  admins / program managers or the creator, line inputs for admins and
  program managers.  The context menu shows the entry only then, and
  every duplicate action - the two old ones included - answers only POST
  (405), 404 for a missing original and 403 without the rights.  The
  context menu shows the server's message on a refusal.
- The German "Duplicate Playlist" and the Spanish "Duplicate Smartblock"
  were translated as participles; corrected.

**Not changed.**  The copy logic of playlists and smart blocks (a
static smart block's fixed tracks are still not copied - no static block
exists on the reference machine; BACKLOG).

**Risk.**  Low.  New rows only; the playlist / smart block copies are
now refused for users who could create them before without the rights of
Edit.

**Checks.**  `C:/Temp/optd/duplicate_probe.php <host user>` (27: menu
per role, 403 / 405 / 404 for all four actions without writing, the
webstream copy with every column in a rolled-back transaction, the
line-in read through the API); TEST_PLAN A2.22.

### 23.147 A Repeated Wrong DJ Password Counts Once; Firewall Block for DJ Passwords 1 Hour (2026-12-06)

**Context.**  2026-11-21 a DJ's encoder sent a wrong password and retried
at once - five rejections in about 2 s, twice.  The playout brake
(`RejectThrottle`, 5 wrong passwords in 10 min → 15 min) blocked the
address, and the firewall watcher (`rt-firewall-watch.ps1`, 5 lines
`rejected (bad password)` in 60 min) turned the same lines into a Windows
Firewall rule for 24 hours, which also closes the web site for that
address.  §23.125 stopped the re-blocking after Unblock and after a
successful login (items a, b); the first block remained.  Since the
go-live the watcher blocked for DJ passwords only in that case (and once
for a test address), never for a real guesser.

**Decision (operator Go 2026-12-06, items c and d of the BACKLOG entry).**
- **(d) Repetition counts once.**  `DjAuthenticator` computes a keyed
  fingerprint of login and password (HMAC-SHA256, key
  `secrets.token_bytes(32)` per process, memory only; neither password nor
  fingerprint is logged or shown).  `RejectThrottle.first_in_window(address,
  fingerprint)` answers False for the same fingerprint from the same
  address inside the brake window (10 min since its first sighting; a
  repetition does not extend it).  A repetition is logged as
  `rejected (bad password, repeated - not counted)` and does not reach
  `rejected()`; the watcher's pattern needs `(bad password)` right after
  the address, so it does not count it either.  Accept and Unblock forget
  the fingerprints of the address.  Different passwords are counted as
  before; the dj_login_rejections runs (§23.142) still see every
  rejection.
- **(c) Milder firewall block for DJ passwords.**  New parameter
  `-BadPasswordBlockHours` (default **1**); scanner paths and 4xx keep
  `-BlockHours` 24.  An address that is a candidate for several reasons
  gets the scanner / 4xx reason and its 24 hours.
- Not chosen: leaving DJ passwords to the playout brake alone - the
  firewall is the only layer that keeps a hammering client away from
  Liquidsoap (every rejected harbor login costs it memory, §23.142) and it
  survives a PLAYOUT restart.

**Consequences.**  An encoder that keeps dialling with an old password
counts again every 10 minutes: the playout brake (5 in 10 min) no longer
triggers on it, the watcher (5 in 60 min) blocks it after about 40 minutes
for 1 hour, and the dj_login_rejections warning names it after 15 minutes.
A guesser trying different passwords is braked after 5 as before.

**Risk.**  Low.  A repetition gives an attacker nothing; the fingerprint
key never leaves the process.  The watcher change is live at its next
run; the playout part needs a PLAYOUT restart (rastatime.liq unchanged,
Liquidsoap keeps running).

**Checks.**  `backend/playout/tests/test_dj_auth_repeat.py` (9: repetition
inside / after the window, stale entries, accept / unblock, an encoder
burst counts once and the watcher's pattern matches one line, different
passwords and other logins still braked, a stuck encoder counts again,
nothing secret in log or snapshot, key per instance); dry run of the
watcher on synthetic logs (DJ passwords → 1 h, scanner → 24 h, repeated
lines not counted); TEST_PLAN A2.23.

### 23.148 Duplicate Copies a Smart Block's Tracks (2026-12-06)

**Context.**  `LibraryController::duplicateBlockAction` copied type,
description and criteria (§23.146 left the copy logic alone): the copy of
a static smart block had no tracks.  No static block exists on the
reference machine (222 dynamic), so the fix comes before anyone needs it.

**Decision (operator Go 2026-12-06, with the preview).**
- The rows of `cc_blockcontents` are copied as they are by one
  `INSERT … SELECT` (file, position, crossfade offset, clip length, cue in /
  out, fades).  `addAudioClips()` was not used: it takes the cue points
  from the file and the default fades, so a block's own cue / fade values
  would be lost.
- For every type: a dynamic block brings its "Generate" preview along (15
  blocks hold one); the playout draws a dynamic block afresh when it is
  scheduled, so the copy only looks the same in the editor.
- `cc_block.length` is taken from the original by SQL: for a static block
  the sum of its rows, for a dynamic one whatever it held (its displayed
  length comes from the limit criterion).
- The whole copy runs in one transaction on Propel's default connection
  (the model's own saves nest inside it); a failure is logged
  ("Library: copy of smart block … failed") and leaves no half copy.

**Not changed.**  Rights, method check and refusals (§23.146); the
playlist copy.

**Risk.**  Low.  Only Duplicate on smart blocks is affected, PHP takes
effect at once; at worst the copy fails and the original stays untouched.

**Checks.**  `C:/Temp/optd/block_dup_probe.php` (17, all inside one
rolled-back transaction: a dynamic block with a 19-row preview - name,
type, criteria, rows, length; the same block made static with its own
cue / fades / offset on a row - rows identical, length = sum, model reads
the copy; GET still 405; counts unchanged after the rollback); live route
answers (302 to the login without a session); TEST_PLAN A2.24.

### 23.149 Sections of an Archived Episode; Hosts Archive (2026-12-06)

**Context.**  The cba.media upload (§23.80 ff.) sent one audio file and
its text.  The zipupload API also takes `regions[]` - start / end in
seconds of the audio, type `music` | `spokenword`, licence, title, author,
description, link - which cba.media shows as chapters, and
`remove_copyright_regions`, which cuts every region licensed `copyright`
out of a second file for the download and the RSS feed (the player keeps
the whole file).  The API has no update endpoint: what goes along with
the upload stays until someone edits the post on cba.media.

**Decision (operator Go 2026-12-06, option B = derived sections plus an
editor).**
- *Storage* (migration 0091): `cc_episode_region` (instance FK ON DELETE
  CASCADE, position, `start_sec` / `end_sec` NUMERIC(10,3), type CHECK,
  licence, title, author, description); `cc_episode.regions_saved_at`
  (NULL = never saved; an empty saved list means "send none") and
  `remove_copyright`; `cc_show_archiving.log_regions`;
  `cc_cba_upload.regions_sent` / `regions_source` (`saved` | `log`).
  Every reader checks table and columns first
  (`ArchivingService::regionsReady()`, `archive_jobs.regions_ready()`),
  so code and migration may come in any order.
- *Derivation from the broadcast log* (`rastatime_api.archiving_regions`,
  one source for the dialog and the worker): history rows overlapping
  the slot, in seconds from its start.  A library file of track type
  `music` becomes a music region (licence `copyright`, title and creator;
  a crossfade overlap ends it where the next title begins; less than 1 s
  left = dropped).  What lies between music and unknown parts becomes a
  spoken-word region under the show's licence from 20 s on (operator:
  "music plus word gaps") - jingles, news, ads, teasers and empty time.
  Rows without a file (live DJ, line-in, webstream) and files of type
  `show` / `recs`, deleted files and files without a type are *unknown*
  and get no region: calling them spoken word under the show's licence
  would declare third-party music in them as the station's own work.
  Only when the recording covers the slot within 5 s (recordings match
  their slots within 0.3 s on the reference machine); otherwise the
  reason `partial-recording` / `no-recording` is returned.
- *Editor* (calendar → Extras → Archive Online, block "Sections"): an
  `<audio>` player of the recording (`/api/get-media/file/<id>`), one
  two-line row per section (start / end as m:ss or h:mm:ss with tenths,
  "take the player position", type, licence - the type preselects
  `copyright` or the show's licence -, play from here, remove; title,
  creator, description), "Add section", "Fill from the broadcast log"
  (legacy `GET schedule/episode-regions-log` → internal-only
  `GET /api/v2/archiving/episodes/<id>/log-regions`), "Forget saved
  sections".  The sections are posted with **Save** only when changed
  (`regions_dirty`), validated server-side (500 at most, end > start ≥ 0,
  end ≤ recording + 1 s, known type and licence, 255 / 1000 characters,
  no overlap) and replace the stored list in one transaction.  Read-only
  once the episode has a post; the upload start is refused while changed
  sections are unsaved.
- *Upload* (worker `load_episode` → `cba.build_meta`): sections go along
  only when the job's file is the episode's recording - the saved ones,
  else the log's when the show has "Sections from the broadcast log",
  manual and automatic uploads alike.  `build_meta` checks them again
  (problems are listed like missing fields), leaves out empty optional
  texts and sets `remove_copyright_regions` only when the box is ticked
  and at least one region is licensed `copyright`.  The job row records
  how many went along and from where; the dialog shows it.
- *Hosts archive* (operator 2026-12-06): the hosts of the show may start
  the upload and link a post (`archiveMutationAllowed()` =
  `episodeMutationAllowed()`), with the recording or a library file they
  own (file search filtered by `owner_id`; a foreign `file_id` → 403),
  and edit sections and the remove box like Admins and Program Managers.

**Not changed.**  The upload itself, the automatic run's conditions
(§23.81), Archive Status (§23.86), the show defaults other than the new box.

**Risk.**  Low to medium.  Nothing about sections shows or runs before
migration 0091; the worker sends regions only after its restart and a
faulty region list keeps the job from starting (reported like a missing
field) instead of sending a broken upload.  The host rights take effect
at once (PHP).  On the reference machine 46 of 57 recorded episodes of
the last 30 days were live / line-in for the whole slot (no regions from
the log - the editor is the tool there), 11 automated music slots got
their titles.

**Checks.**  `tests/unit/worker/test_archive_regions.py` (classification,
derivation incl. crossfades, the 20 s threshold, unknown parts, clipping,
build_meta); `C:/Temp/optd/regions_probe.php` (51: the real 0091 SQL in a
transaction of its own, rolled back; then, in one rolled-back
transaction with the schema without its FK: validation cases, save /
empty / forget / move, show form, save action incl. refusal on an
archived episode, dialog for admin and host, log fill, host file search
and a foreign file → 403, host of another show → 403); the API view
in-process (200 loopback, 404 missing episode, 403 remote and via the
proxy); TEST_PLAN A2.25.

### 23.150 Copy the 24/7 Hours Too; Delete the Original After a Verified Copy (2026-12-06)

**Request.**  Operator 2026-12-06 (evaluation in BACKLOG, Go for P1):
the "Copy finished recordings to" of §23.114 also for the 24/7 recording
(Record-per-Hour), and for both a choice whether the original stays on the
studio machine.  Step one of three; the SFTP export of the 24/7 hours to
the catch-up player (P2) and history-synced sections (P3) follow.

**Design.**
- *One module, two jobs.*  `storage/recording_copy.py` gains a `Job`
  (settings keys, `hourly` layout, look-back): `SHOW_JOB` keeps the keys
  of §23.114; `HOURLY_JOB` reads `local_247_recording_folder` and
  `local_247_recording_copy_{folder,since,state,delete_original}`.
  `manage.py recording_copy` runs `run_all()` - both jobs, one after the
  other, an exception in one is logged and does not stop the other; exit
  1 when either reports an error.  24/7 log lines start with `24/7: `.
  The Windows task RASTATIME-RecordingCopy and its runner are unchanged.
- *24/7 layout.*  Candidates are the audio parts (`<YYYY-MM-DD HH>-00
  [.N].<ext>`) and the `.cues.json` sidecar (exempt from the 64 KiB
  minimum).  A file is taken only after its hour - parsed from the name,
  local wall clock like the recorder - has ended plus 90 s (the recorder
  rotates on the hour, the cue writer writes the last marks), on top of
  the settle and open-file tests.  Copies keep the `YYYY-MM-DD` day
  folder; hours go in order, the sidecar after its audio (it is written
  during the hour and is older).  A 14-day look-back bounds both the walk
  and the ledger, so the ledger of a recorder that writes 48 files a day
  does not grow without end.
- *Verified copy (both jobs).*  The `.part` is written through a hashing
  reader (SHA-256 of the bytes read from the original), read back and
  compared before the rename; a mismatch removes the `.part` and fails
  the pass like any copy error.  A same-named file at the target counts
  as copied only with the same size and the same checksum (before: same
  size), otherwise " (2)".  Ledger entries now carry `{at, size, mtime,
  sha256, verified}`; the state gains `deleted_total`, `last_deleted`,
  `waiting`.  Old states load unchanged.
- *Delete the original* (`..._delete_original`, off by default, saved
  only when sent so an older open page cannot switch it off).  After the
  copies, each ledger entry is deleted from the recording folder only
  when it is verified with a checksum, the file still has the size and
  mtime of the copy (±1 s), its last write is ≥ 600 s old (24/7: and the
  hour is over), nobody has it open, and the job's condition holds.  For
  the show job with "Copy Show Recordings into Library" on, that is
  `library_import_done()`: the episode starting at the stamp in the file
  name (local → UTC, ±2 s) must link a library file with
  `import_status = 0` and `file_exists` - the synchronous ffmpeg import
  copies the original at the end of the show, the analyzer fallback reads
  it later, so the original must stay until then.  The 24/7 job has no
  condition yet; P2 adds "uploaded to the catch-up player".  A deleted
  original leaves the ledger (it is gone, nothing to re-copy); a refused
  unlink is an error and is retried next pass.  Entries copied before
  this version have no checksum and are never deleted.  Nothing is ever
  deleted at the target.
- *Settings UI.*  Local Machine → 24/7 Recording: "Copy finished hours
  to" with the status line and "Delete the original after the copy";
  Show Recording: the same checkbox under the copy folder.  The status
  line is one closure for both (deleted originals, originals kept for
  now).  `Preference` keeps the public show methods and delegates to
  private ones keyed by the prefix (`RECORDING_COPY_SHOW` /
  `RECORDING_COPY_247`); `recordingCopyFolderError($value,
  $recordingFolder)` is the shared check.  The controller validates the
  24/7 target against the stored and the posted 24/7 folder.  A
  checkbox is disabled while its copy folder is empty.

**Finding while building.**  The show recording of 2026-12-06 14:07 has
no library copy: the file ends at the PLAYOUT restart (14:55), and the new
PLAYOUT instance did not know the recording its predecessor had started
("no open recording known for instance ... - nothing reported to the
library"), so no "recording finished" call came and the import never ran.  With
deletion on, `library_import_done()` keeps such an original ("kept for
now").  The missing import after a cut recording is a separate issue
(BACKLOG).

**Risk.**  Low for the copy (same task, new code read-only on the
originals until a checkbox is ticked).  Deleting is the one irreversible
step: recordings are not in the backup, so with deletion on the copy is
the last file.  The conditions above, the default off and the
library-import check make an unintended loss unlikely; the manual says
to point the copy folder at a backed-up or redundant drive.

**Checks.**  `storage/tests/test_recording_copy.py` 32 (the 14 of
§23.114 plus verified checksum, same size other content → " (2)", a copy
that reads back different, hour names and end, the hourly layout with
sidecar and running hour, order, look-back, delete after grace / waits /
off by default / changed or unverified / job condition / open file /
refused unlink / hourly audio and sidecar, old state, run_from_settings
per job keys, run_all).  Read-only probe on the real folders
(`library_import_done` for the last twelve show recordings: eleven True,
the cut one False; the 24/7 candidates of six hours in order); the save
actions with the new parameters in one rolled-back transaction (20:
store, keep when absent, refusals, switch off, status keys); TEST_PLAN
A2.26.

### 23.151 Catch-up Export of the 24/7 Recording to RASTAREWIND by SFTP (2026-12-06)

**Why.**  Operator Go for P2 (2026-12-06): the catch-up player
RASTAREWIND (a separate project on its own VPS) receives the finished
24/7 hours plus a data extract.  Window = today plus N full days before,
N a setting (operator: "eventuell 30 Tage"), default 7, at most 60.  The
interface is fixed in `docs/integration/RASTAREWIND_EXPORT.md` (contract
version 1, draft revision b: configurable window, hours without a cue
file).

**Design.**
- *Where it runs.*  `rastatime_worker/rewind_export.py`, a daemon thread
  of RASTATIME-WORKER started once Django is set up (`loop(stop)`, every
  60 s, `close_old_connections()` around each run), so an upload of
  several hours never holds up the cba.media jobs.  While the export is
  off nothing is read beyond cc_pref.
- *Settings.*  cc_pref `rewind_export_{enabled, host, port, user, inbox,
  host_key, window_days, kbit}`; the report in `rewind_export_state`
  (JSON: last_run, ok, message, pending, last_hour, last_delivered_at,
  delivered_total, last_extract_at, destination).
- *Hours.*  The day folders of `local_247_recording_folder` from the
  window start (local date minus N days) on; an hour = the audio parts
  and cue sidecar(s) with the same `<day> <HH>-00` stamp.  It is due when
  every file passes the tests of the recording copy (§23.150, reused:
  `hour_finished` = hour over + 90 s, `SETTLE_SECONDS`, `is_locked`); an
  hour with one blocked file waits as a whole.
- *Delivery.*  One `sftp.exe` session (Windows OpenSSH) per hour with a
  batch file: `-mkdir "<inbox>/<day>"`, then per file `put` to
  `<name>.part` and `rename` (the OpenSSH client uses
  `posix-rename@openssh.com` when the server offers it, so a rename
  replaces), in the order audio parts -> their meta files -> cue file(s).
  Paths are quoted; a path with a quote, backslash, glob or control
  character is refused rather than escaped.  Options `-F none`, `-i
  <key>`, `IdentitiesOnly=yes`, `UserKnownHostsFile=<config>/rewind/
  known_hosts`, `StrictHostKeyChecking=yes`, `UpdateHostKeys=no`,
  ConnectTimeout 20, ServerAlive 15 s x 4, `-l <kbit>` with a limit;
  timeout 300 s + three times the transfer time at the limit (or at
  1 Mbit/s).
- *Meta file.*  Built per audio part when it is sent: size, SHA-256,
  created (`st_birthtime`), modified (mtime), RFC 3339 with milliseconds
  and the offset of the station zone (`general.timezone`).
- *Cue file.*  An allow-list (top keys; parts `file, start, offset`;
  marks `t, kind, event, show, item, title, artist`, `name` only for
  `kind = show`), so a webstream `uri` and a line-in `name` never leave;
  unreadable JSON = the hour goes without cue file (logged).
- *Ledger.*  `cc_rewind_upload` (legacy migration 0092: path
  `<day>/<name>` unique, kind audio | meta | cues, size, sha256,
  uploaded_at).  Rows are written only after the whole batch of an hour
  succeeded; a failed batch is sent again as a whole on the next run, and
  a run stops at the first failing hour (order kept).  Rows before the
  window start are pruned.  A change of user, host, port or inbox
  (`state.destination`) clears the ledger, so the window goes to the new
  target again.
- *Extract.*  `rastatime-export.json` after a run that delivered an hour
  and at least hourly: station name, `general.timezone`, the shows of the
  listed episodes (id, name, description, genre, url, colours), the
  episodes overlapping the window with `modified_instance = false`, the
  history rows starting in the window - title / artist / composer from
  cc_files, else from the history metadata snapshot (streams), album
  from the file, the track type code for files only, source library |
  external, episode_id only when that episode is listed.
- *Host key pinning.*  `ssh-keyscan -p <port> -T 15 <host>`; the SHA256
  fingerprints are computed in Python (unpadded base64 of the SHA-256 of
  the key blob, the OpenSSH form); only keys with the configured
  fingerprint go into known_hosts (`[host]:port` when the port is not 22)
  under a header line with host, port and fingerprint - reused until one
  of them changes.  "Host key verification failed" from sftp deletes the
  file, so the next run scans again.  No match = an error that lists the
  offered fingerprints; nothing is sent.
- *Key pair.*  `<config dir>/rewind/id_ed25519(.pub)` next to
  rastatime.conf (`.gitignore`).  Created by the web server (SYSTEM, like
  the worker) from the settings page: `ssh-keygen -q -t ed25519 -N ""
  -C rastatime-export` into `.new`, `icacls /inheritance:r /grant:r
  *S-1-5-18:F *S-1-5-32-544:F` (OpenSSH refuses a key others may read),
  then moved in place; *Replace* asks first.  RASTATIME never reads, logs
  or returns the private key; the page shows the public line and its
  fingerprint (`Application_Model_RewindExport`).
- *Hold for the 24/7 copy.*  `recording_copy.run_from_settings` gives
  HOURLY_JOB `may_delete = rewind_delivered`: while the export is on, a
  24/7 original is deleted only when its `<day>/<name>` is in
  cc_rewind_upload or its day lies before the window; ledger table
  missing = keep.
- *Logging.*  An error once per new message, "working again" after it,
  one line per delivered hour.
- *Settings UI.*  Local Machine: section "Catch-up Export (RASTAREWIND)"
  between 24/7 Recording and Show Recording - Enable with the status
  line, SFTP server + port, user name, inbox folder, host key
  fingerprint, window (days), upload limit, key pair (public key,
  fingerprint, Create / Replace); a hint when "Delete after (days)" of
  the 24/7 recording is below window + 1.  Saved as a section of the page
  Save (`preference/rewind-export-save`), the key button posts to
  `preference/rewind-export-key` (POST + CSRF, admins).  The validation
  mirrors the worker (host `[A-Za-z0-9.-]`, user, inbox without quotes,
  backslashes, globs and `..`, fingerprint form, window 1-60, limit
  0-1,000,000); switching on needs host, user, fingerprint, the key pair
  and the 24/7 folder.  44 strings DE/FR/ES.

**Finding while building.**  An hour in which no item started or ended
(one show running through, e.g. 2026-12-06 11-00) has no cue sidecar:
the cue writer creates one only with its first mark.  Contract revised
(section 5: an hour may come without a cue file).

**Risk.**  Low for the broadcast: a thread of the worker that only reads
the 24/7 files; remotely it creates folders, writes `.part` files and
renames them, never deletes.  Server unreachable = status error and a
catch-up within the window later.  A retention ("Delete after (days)")
shorter than window + 1 loses hours after an outage (hint on the page).
The private key is protected by its ACL; replacing it locks the export
out until the VPS has the new public key.

**Checks.**  `tests/unit/worker/test_rewind_export.py` 35: settings and
window, hour selection (parts, open or fresh file, no audio), meta, cue
filter, extract, fingerprint, pinning (cache, mismatch, unreachable),
batch text and quoting, sftp options, runs (order + extract, second
pass, failed hour not recorded and stop, unreadable cues, ledger prune
and new target, refusals, host key mismatch, error logged once and the
recovery) and end to end with the real `sftp.exe` against
`tests/unit/worker/fake_sftp_server.py` (SFTP v3 on stdin/stdout via
`sftp -S`): files, contents and order on the "server", only posix
renames, no remove, a failing batch records nothing, a missing inbox
fails.  `test_recording_copy.py` 33 (`rewind_delivered`), migration
baseline 116 / 91, worker suite 228, storage suite 211.  CLI probes: key
creation in a scratch folder (fingerprint = `ssh-keygen -l`, ACL,
refuse / replace, 18 validation cases: 28 ok), the save and key actions
in a rolled-back transaction (20 ok), the page render (elements, JScript
parse), read-only on the real 24/7 folder (42 hours of two days, reduced
cue file, extract 255 KB).  A real SFTP run waits for the VPS data;
TEST_PLAN A2.27.

### 23.152 Archiving: the Station Time Zone Comes from rastatime.conf (2026-12-06)

(§23.151 is the catch-up export to RASTAREWIND, built in parallel and
documented with its own commit.)

**Finding.**  `archive_jobs.station_timezone()` read a cc_pref row
`timezone` (subjid NULL).  No such row exists: the station time zone is
`general.timezone` of rastatime.conf, which the legacy frontend reads
through `Application_Model_Preference::GetDefaultTimezone()`
(`Config::get('general.timezone')`); cc_pref holds only the per-user
`user_timezone`.  The function therefore always fell back to UTC, and
`load_episode()` built `cba.Episode.starts_local` and `today_local` in
UTC.  Every post since stage 2 (§23.80, 2026-11-03) carried
`broadcast_date` one hour early in winter and two in summer; for an
episode starting shortly after local midnight the broadcast day - and with
it the default production date, the fallback title "<show> <day>" and the
production-date-in-the-future check - would have been the day before.
The link mail (§23.134) takes date and time from the same value.  On the
reference machine this affected the four test posts of the stage 2/3
acceptance on 2026-11-03 (13:15-18:00 local, no day change); no other
upload has run since.

**Fix.**  `station_timezone()` reads `settings.CONFIG.general.timezone`
(validated by the config model at start).  A missing config (dev
settings) or an unknown name still falls back to UTC, the latter with a
warning in the worker log.  No other backend code reads a cc_pref
`timezone` key.  The CBA API has no update endpoint, so posts already on
cba.media are not touched; the operator keeps the four test posts as they
are (2026-12-06).  Takes effect after restarting RASTATIME-WORKER.

**Checks.**  `tests/unit/worker/test_archive_timezone.py` 6 (zone from
the config without a cc_pref read, unknown name and missing config ->
UTC, winter start 12:15 UTC -> 13:15 Europe/Berlin, summer start 22:30
UTC -> 00:30 the next day with broadcast date, production date, fallback
title and today in the station zone, a UTC station unchanged); worker
suite 181 passed.  Read-only check on the live database: no cc_pref
`timezone` row, config zone Europe/Berlin, five upload jobs, four posts.

### 23.153 Sections in Step with the Broadcast Log (P3 B, 2026-12-06)

**Context.**  §23.149 stores the sections of an episode as a list of their
own: "Fill from the broadcast log" copies the music titles once, and from
then on the copy and the broadcast log (`cc_playout_history`, also the
source of Playout History, the yearly report and the RASTAREWIND extract
§23.151) drift apart - a title corrected in one place stays wrong in the
other.  P3 option B of the 24/7 / segments evaluation (operator Go
2026-12-06, "P1, P2, P3 B in this order"): one truth for the music.

**Decision.**
- *The music sections ARE the history rows.*  The dialog reads every
  music row of the log inside the recording and writes changes back into
  it.  `cc_episode_region` keeps only what the log has no field for:
  the spoken-word sections (`history_id` NULL, with their own times as
  before) and, per history row, an *extra* row (`history_id` set, no
  times) with `hidden`, the licence and the description.  An extra row is
  stored only when it carries something (hidden, a licence other than
  `copyright`, a description).
- *Removing a music section only marks it* "not a chapter" (`hidden`);
  the history row stays (operator: as proposed).  "Make it a chapter
  again" takes the mark back.
- *Record Start* (§23.109) is part of every time: second 0 of the
  recording is the show's start plus the offset, in the dialog, the
  upload and the times written back.
- *Rights unchanged* (§23.149): Admins, Program Managers and the show's
  hosts.  After the CBA upload the block is read-only as before - cba.media
  has no update endpoint, so later changes in the log do not reach it.

**Storage (migration 0093, `lock_timeout` 5 s).**
`cc_playout_history.by_hand` BOOLEAN NOT NULL DEFAULT FALSE (an entry
typed in by hand: Playout History editor or the dialog);
`cc_episode_region.history_id` (FK ON DELETE CASCADE) and `hidden`;
`start_sec` / `end_sec` nullable with a new CHECK (free row: both set,
0 ≤ start < end; extra row: both NULL); partial unique index
(`history_id`, `instance_id`); indexes on `cc_playout_history.starts` and
`cc_playout_history_metadata.history_id` (the window query of the
dialog).  Existing history rows get `by_hand` FALSE - on the reference
machine all 1,162 rows without a file were written by the playout (live,
line-in, webstream).  `historyLinkReady()` (PHP) and
`history_link_ready()` (Python) check the three columns; before 0093
everything works as in §23.149.

**Classification** (`archiving_regions.kind_of`): a library file of track
type `music`, or a row without a file and `by_hand` → music (origin
*library* / *hand*); rows of the playout without a file stay *unknown*
(§23.149), word types stay spoken word.

**The model** (`episode_sections()`, internal-only
`GET /api/v2/archiving/episodes/<id>/sections`, one source for the dialog
and the worker).  *Linked* when 0093 is in and the recording matches the
slot within 5 s (or there is no recording yet: slot length); a partial
recording stays *unlinked* (free sections as in §23.149).  Linked: each
music row clipped to the recording, a visible row shortened where the
next visible one starts (the crossfade), less than 1 s left =
*overlapped* (shown greyed, not a chapter); extras merged in by
`history_id`; spoken word = the saved free rows, or - never saved - the
gaps the log leaves (≥ 20 s), as the upload of an unsaved episode would
send them.  Every row carries `raw_start` / `raw_end` (its own unclipped
times), `origin` and `own` (the row belongs to this episode; a title of
the episode before or after that reaches into the recording is shown but
not editable).  The answer also carries `offset`, `starts_utc`,
`length`, `saved` and `log_words` (what "Fill from the broadcast log"
offers: in linked mode only the spoken word, the music is in the list
already).

**Dialog.**  A line says the music sections are entries of the broadcast
log; each log row has a note (library file / typed in / other episode /
not a chapter / overlapped).  Times editable for rows of this episode,
title and creator only for rows typed in by hand (a library file's texts
are changed in the library; 128 characters, the size of
`cc_playout_history_metadata.value`), type fixed to music, ✕ = hide.  A
free section typed as music becomes a new log entry on Save (note
"becomes an entry of the broadcast log").  When the API does not answer
the block is read-only with a hint; before 0093 the legacy frontend builds
the unlinked model itself (`unlinkedSections()`), so the API restart is
not needed for the old behaviour.

**Save** (legacy `schedule/episode-save`, `regions_linked` = 1).  The
dialog sends every log row with `orig` (raw times, title, creator as
loaded), `times_changed`, `text_changed`, `hidden`, plus the `offset` it
used.  The server fetches the model again and refuses with "changed in
the meantime - open the dialog again" when a row is gone, sent twice or
its `orig` differs, when the offset changed or the episode is no longer
linked (optimistic concurrency; the log is also written by the playout and
the history editor).  Checks: times only for own rows (end > start ≥ 0,
end ≤ recording + 1 s), texts only for own hand rows (title required),
a new music section needs a title and must not lie in the future, no
overlap among visible rows (a row left overlapped and unchanged is not
checked), the §23.149 limits.  One transaction: changed times → UPDATE
`cc_playout_history` (`WHERE id AND instance_id`), changed texts → the
metadata rows `track_title` / `artist_name`, new music → INSERT history
row (`by_hand` TRUE, `instance_id` = the episode) + metadata, then the
region rows of the episode replaced (free rows, extras) and
`regions_saved_at` set.  The legacy log line counts times, texts and new
entries.  The history editor marks rows it creates `by_hand` (after 0093).

**Upload** (worker `archive_jobs.episode_regions`).  A saved episode:
`upload_regions(episode_sections()["sections"])` - visible, not
overlapped music from the log of the moment, then every free section cut
around it (music the log gained after saving wins; pieces under 1 s are
dropped), sorted, without overlaps.  Not saved: the log mode of §23.149
unchanged.  `cba.build_regions` now also refuses overlapping regions (a
safety net, listed like a missing field).

**Rollout order.**  Code first (works before and after 0093), then the
migration, then **RASTATIME-API at once** (with 0093 in and the old API
running, the dialog finds no `/sections` route and shows the block
read-only), then RASTATIME-WORKER (upload) and Apache (.mo, 21 strings
DE / FR / ES).

**Not changed.**  The rights, the upload start and its conditions, the
automatic run, Playout History itself, sections of unlinked episodes.

**Risk.**  Medium: the dialog now writes into the broadcast log.  Guards:
writes only rows of the episode (`instance_id` in the WHERE), library
texts never, every write checked against a fresh model in one
transaction, hide instead of delete.  A wrong time typed in moves the log
row (visible in Playout History; correct it there or in the dialog).

**Checks.**  `tests/unit/worker/test_archive_regions.py` 41 (13 new:
by_hand, history ids, merge saved / unsaved / hidden / overlapped /
outside, upload cuts and pieces, overlap refused), worker suite 229,
migration baseline (117 nodes, legacy 92); `C:/Temp/optd/p3b_probe.py`
30 + 6 (the real 0093 SQL on TEMP copies of the three tables -
`search_path = pg_temp` - classification, merge, offset, upload) and
`p3b_probe.php` 45 (validation incl. every refusal, save with time / text
/ new entry / hide / restore, by_hand from the history editor,
unlinked fallback, live tables untouched); the dialog rendered from the
CLI in three modes (unlinked, linked, API down) and run in a browser
harness with stubbed requests: locks per row, hide / restore, new music
row, payload of Save, answer and error, Fill replacing only spoken word;
TEST_PLAN A2.28.

### 23.154 Database Connections: Covers Without the Application, a php-cgi Cap, Threads Close Their Connections (2026-12-08)

**Context.**  `legacy.log` held 4,152 lines "FATAL: remaining connection
slots are reserved for roles with the SUPERUSER attribute" in three
windows (2026-11-15 14:10-14:51, 2026-11-22 08:32-08:37, 2026-12-02
22:10-22:15; near misses 2026-12-01 and 2026-12-06).  Analysis
(read-only, 2026-12-08): in every window ONE browser on `/showbuilder`
loaded thousands of `/library/artwork` requests, peaks of 104-136 per
second over HTTP/2 - the library table allows up to 2000 rows per page
and every row fetches its cover (§ library feed, 2026-11-06).  Each such
request ran the whole application and held two connections (the
`Zend_Db` session handler on `sessions` and Propel for `findPk`).
mod_fcgid had no class limit (default 100 php-cgi).  At the same time
PLAYOUT held 19 to 31 connections, most of them left behind by
short-lived threads.  `max_connections` is 100, 3 reserved: 97 for the
role.  When the database was full, DJ logins (harbor -> PLAYOUT
`/dj-auth` -> legacy PHP) and API calls failed as well (2026-11-22
08:37, the API answered 500).  No dead air could be traced to it.
Operator Go 2026-12-08 for packages 1-3 of the evaluation.

**Decision 1 - covers without the application** (the cause).
`Application_Common_CoverUrl` signs the cover of a feed row:
`cover.php?r=<storage root>&f=<cc_files.artwork>&v=<version>&t=<mac>`,
MAC = HMAC-SHA256 over the JSON array `[root, artwork, version]`,
truncated to 128 bit, base64url; the key is derived from
`general.secret_key` (`HMAC(secret, "rastatime-library-cover-v1")`).
`public/cover.php` (served directly, the front-controller rewrite
passes existing files) loads only `conf.php` and the helper: no Zend
bootstrap, no session, no database.  It checks the MAC with
`hash_equals`, the size against 32/64/128/256/512 (else 32), and that
the `realpath` of `<root>/<artwork>-<size>.jpg` lies under the
`realpath` of the root (separator-aware, case-insensitive on Windows).
The root has to travel in the URL because it is a cc_pref setting
(`local_storage_folder`, §storage location) that cover.php cannot read
without the database.  Answers as `library/artwork` did: the cover with
`Cache-Control: private, max-age=31536000, immutable`, `Last-Modified`
and 304 on `If-Modified-Since`; anything else (wrong MAC, missing file,
no parameters) gets the no-cover image with `max-age=3600` - **never a
4xx**, because the firewall watcher blocks an address after 50 4xx per
hour and a page asks for up to 2000 covers.  The URL is a capability:
whoever has it sees that one cover without a sign-in (the feed itself
still needs one).  A new `secret_key` or a storage move turns old URLs
into the no-cover image until the next draw hands out new ones.
`library/artwork` stays for links already in browsers.  The feed loads
`CoverUrl.php` with `require_once`: the composer classmap of an installed
`vendor/` knows a new class only after `composer dump-autoload` - without
it the feed failed with "class not found" for about a minute after the
rollout (10b7c377; nobody drew the library in that minute).  Cost: the feed
row grows from ~40 to a median 119 characters (max 299).

**Decision 2 - `FcgidMaxProcessesPerClass 25`** (the guard).  At most
25 php-cgi, 25 x 2 = 50 connections, the rest is left to PLAYOUT, API
(waitress, 8 threads), worker and analyzer.  A request that finds all
25 busy waits for one (mod_fcgid retries in 1-s steps) instead of
failing at the database.  `FcgidMinProcessesPerClass 8` (§ warm pool)
stays.  In `httpd.conf` and `docs/operator/INSTALL_APACHE.md`; raise it
only together with `max_connections`.

**Decision 3 - PLAYOUT threads close their connections**
(`rastatime_playout/db_threads.py`).  Django's connection handler is
thread-local; a thread that read `cc_pref` (a `threading.Timer` per
start / stop / queue-ahead, live text, ICY metadata, TuneIn, alerts, one
thread per request of the source switcher's HTTP listener) left its
connection open after it ended, because the `DatabaseWrapper` sits in a
reference cycle - only the cyclic garbage collector closed it, minutes
or hours later (oldest idle 8 h).  `install()` wraps
`threading.Thread.run` and `threading.Timer.run` once, right after
`django.setup()` and before any thread starts: after the thread's work
`connections.close_all()` closes that thread's initialised connections.
Long-lived threads keep their one connection; subclasses with their own
`run` (stats collector, recording retention) are long-lived and not
wrapped.  A failure to close is logged at debug and never ends the
thread with an error.

**Not done.**  `max_connections` 200 (Defer: PostgreSQL restart, PLAYOUT,
API and worker afterwards; only moves the limit), `idle_session_timeout`
(No-Go: would cut the long-lived PLAYOUT connections), one connection for
Zend_Db and Propel (Defer: session writes and Propel transactions would
interleave), `application_name` per service (idea) - all in BACKLOG.
Persistent PDO connections and `CONN_MAX_AGE` were no cause (PDO is not
persistent, the API runs with 0).

**Rollout.**  Code (legacy PHP is live on the next request), then the
Apache restart (`rt-apache-restart.ps1`, httpd.conf), then a PLAYOUT
restart in a quiet window (Liquidsoap starts itself only if
`rastatime.liq` changed).

**Risk.**  Low.  Covers: the path cannot be chosen by a visitor (MAC);
a fault shows the no-cover image, never an error page.  The cap: big
library pages draw a little slower if PHP is busy elsewhere.  Threads:
a thread that hands a live cursor to another thread would lose it (none
does); every thread that touches the database now opens a fresh
connection, which it did before as well.

**Checks.**  `backend/playout/tests/test_db_threads.py` 9 (closed once in
the worker thread, Timer, cancelled Timer, work raising, close failing,
install twice, inherited `run`, hook order in `main()`), PLAYOUT suite
1202; `C:/Temp/optd/db_threads_probe.py` against PostgreSQL (prod
settings, garbage collector off): 5 threads -> 5 backends alive after
join without the hook, 0 with it; `C:/Temp/optd/cover_url_probe.php`
over all 18,388 cover rows (new resolution identical to the old one,
MAC / version / path / root changed, array and NUL parameters, sizes,
`../` out of the root and a sibling folder with the root as name prefix,
another secret key); `C:/Temp/optd/cover_cgi_test.sh` through php-cgi
(cover, 304, bad MAC and no parameters -> no-cover 200, size 64, HEAD);
TEST_PLAN A2.29.

### 23.155 Password Policy for User Accounts; Disabled Tracks Greyed Out in the Library (2026-12-09)

**Context.**  Up to now RASTATIME only checked that a password was not
empty (the reset link: 6-80 characters).  Passwords are set in four
places, all in the legacy PHP: Settings -> Users (`AddUser`), My profile
(`EditUser`, placeholder `xxxxxx` = unchanged), the reset link of the
login page (`PasswordChange`) and the `users.csv` import (new accounts
only; empty = random password).  The API sets no passwords; only the
management commands (`createsuperuser`, `changepassword`) run Django's
`AUTH_PASSWORD_VALIDATORS`.  A measured side finding: PHP's
`password_hash` cuts bcrypt input after 72 bytes without a word (PHP
8.5.12), while Python `bcrypt` 5.0 refuses it (`verify_password` ->
False) - an account with a longer password could log in on the web but
not through the API's Basic Auth.  Second request: tracks with *Track
disabled* (§23.98-23.100) were not visible as such in the library unless
the hidden *Disabled* column was switched on.  Operator Go 2026-12-09 for
both ("12 characters"); the 24/7 recorder from the same evaluation stays
Defer (BACKLOG).

**Decision 1 - one policy class** (`Application_Model_PasswordPolicy`,
a model so Zend autoloads it without the composer classmap).
`problems($password, $context, $minLength = null)` returns the
translated reasons, empty = acceptable:
- at least *Minimum Password Length* characters (cc_pref
  `password_min_length`, Settings -> General -> Station, default 12,
  clamped to 8-64; counted with `mb_strlen`);
- at most 72 bytes (`strlen`) - the bcrypt limit, which also removes the
  PHP / Python difference above;
- not one of the 19,640 common passwords Django 5.2 ships
  (`application/data/common-passwords.txt.gz`, copied from the local
  Django install - no download - with its BSD licence beside it),
  compared lowercased; also not when the "core" (letters only, digits /
  symbols / spaces stripped at both ends, 4+ characters) is on the list
  (`password1234`, `iloveyou2026!`);
- not containing the login, first name, last name or the part of the
  e-mail address before `@` (each from 4 characters on, case-insensitive);
- at least 5 different characters, not digits only, not one run of
  +1 / -1 steps over the whole string, not one short part repeated.

No rules about capitals, digits or symbols, spaces allowed, no expiry:
pass phrases are the intended strong password (current NIST SP 800-63B
direction).  The password itself is never logged or returned; an
unreadable list only logs a warning and skips that check.

**Decision 2 - checked where a password is set, never at login.**
`AddUser::isValid` (new user, or an existing one whose field is not the
placeholder; the login of an existing user is read from `cc_subjs`
because the field is read-only), `EditUser::isValid` (not the
placeholder), `PasswordChange` (`setAccount()` from
`LoginController::passwordChangeAction`; the old `StringLength(6, 80)`
is gone - the policy covers the bounds), and
`ImportExportUsers::validate` (a new user with a password; the reasons
come back as `password: ...` and the preview refuses the row).  The
reasons appear under the field as form errors.  Stored passwords stay
valid: a DJ's streaming software keeps its password, and the rules apply
the next time a password is set.  Prompting at the next login to change a
weak password (stage 2 of the evaluation) is not built.

**Decision 3 - the Django side follows.**  `MinimumLengthValidator`
gets `min_length: 12` in `settings/_internal.py`, so `createsuperuser`
asks for the same minimum.  The other Django validators (similarity,
common, numeric) were already active there.

**Decision 4 - greyed-out rows** (`library.js`, `media_library.css`).
The library feed carries `disabled`, `expires_at` and `enabled_from` in
every row, also when the column is hidden.  The table's
`fnRowCallback` toggles `tr.lib-disabled` (the row class, because
ColReorder's invalidate rewrites cell content), CSS
`tr.lib-disabled > td:not(.library_checkbox) { opacity: 0.45 }` - the
checkbox stays fully visible and a selected row keeps its colour.  The
*Disabled* column gets a renderer: *Yes (expired)* when the expiry date
is reached, *Yes (not yet enabled)* when the enable date lies ahead,
otherwise *Yes (by hand)* (both dates can apply), compared with the
browser's date.  This covers the tables built by `libraryInit()`: the
Library page / dashboard and the calendar's Schedule Tracks dialog.

**Rollout.**  PHP, JS and CSS are live with the next request (asset URLs
carry a checksum).  The new translations (`rastatime.mo` de / fr / es)
need the Apache restart (php-cgi caches the catalog); until then the new
texts appear in English.  The Django setting matters only for the next
`createsuperuser`.

**Risk.**  Low.  Only newly set passwords are affected; nobody is locked
out.  An admin who types a short password for a new user gets the
reasons under the field instead of a saved account.  The list check is a
hash lookup (19,640 entries, read once per request that sets a
password).  The greying is presentation only.

**Checks.**  `C:/Temp/optd/password_policy_probe.php [de_DE]` 48/48
(22 policy cases incl. umlauts, 72 bytes, core, context, run, repetition;
clamp; stored minimum; `AddUser` new / placeholder / existing user with
the login from the database; `EditUser`; `PasswordChange` with the
rendered reasons; `users.csv` validate; the settings element and its view
script; nothing written); the JS cause logic checked in the browser
against the served `library.js` (12 cases); 195 disabled tracks in the
library at the time (194 expired, 1 by hand).  TEST_PLAN A2.30.

### 23.156 Deleted Episodes and Show Edits That Recreate All Episodes (2026-12-10)

**Finding.**  On 2026-12-24 a special (10:07-12:00) and an episode of a
show that repeats every 2 weeks (11:00-12:00) overlapped.  The 2-weekly
episode of that day had been deleted on 2026-12-01 to make room for the
special (`modified_instance = true`, backup of 2026-12-09 03:30).  On
2026-12-09 22:09 the operator saved Edit Show with the start date 10.12.
(stored first date 29.10.).  Correction of 2026-12-10: when the first
episode lies in the past, `ShowFormService::populateFormWhen()` fills in
the next live episode as start date, so even an unchanged save differs
from the stored first date and counts as a new start date.  Accepted as
TEST_PLAN A2.31 on 2026-12-10.  Open (BACKLOG): shows that repeat monthly
by weekday rebuild on every save through a path this fix does not cover
(`day` is stored NULL for monthly repeats, the weekday comparison in
`delegateInstanceCleanup()` then always reports a change).

Two parts inherited from LibreTime disagree:

- `Application_Model_Schedule::checkOverlappingShows()` (the form's
  check, `AddShowWhen::checkReliantFields`) returns "no overlap" for a
  date on which the edited show has a deleted episode: the deleted
  episode was meant to stay deleted.
- `ShowService::delegateInstanceCleanup()` deletes ALL future episodes
  (CC-2351) when the start date of a 2/3/4-weekly or monthly repeat
  changes, when the repeat type changes, and (all repeats) when repeat
  is switched on or off.  `delegateInstanceCreation()` then creates the
  pattern anew - the deleted episode came back as a new row
  (`created` 2026-12-09 21:09:18 UTC) on top of the special.

Weekly shows were not affected: their edit updates the existing rows,
deleted ones keep their flag (`getInstance()` finds them).

**Fix.**

- `ShowService::editRebuildsEpisodes($showId, $formData)` mirrors the
  three cases of `delegateInstanceCleanup()`.  The form computes it once;
  for such an edit `checkOverlappingShows(..., $keepDeletedEpisodes =
  false)` skips the "deleted own episode" shortcut, so every date of the
  new pattern is checked.  The operator's requirement: such a plan must be
  refused with "Cannot schedule overlapping shows".  The shortcut stays
  for every other edit, where it is correct.
- `rememberDeletedEpisodes()` (before each delete-all in
  `delegateInstanceCleanup()`) records the local dates (show timezone) of
  the future deleted episodes; `restoreDeletedEpisodes()` (in
  `addUpdateShow()` after `delegateInstanceCreation()`, same
  transaction) deletes the recreated episode of such a date again -
  `modified_instance`, its `cc_schedule` rows, the rebroadcasts of a
  recorded one; not `deleteShowInstances()`, whose "delete the show when
  nothing is left" step must not run here.  Matched by local date, so a
  changed start time keeps the deletion too.  Logged as "edit recreated
  all episodes, deleted episodes kept deleted".
- `checkOverlappingShows()` keeps the episode it found in
  `Application_Model_Schedule::$lastOverlap`; `AddShowWhen::overlapErrors()`
  adds a second message "%1$s, %2$s-%3$s: overlaps "%4$s" (%5$s-%6$s)"
  (date and times in the show's timezone, the other show's times with
  its date when that differs).  The form view echoes messages unescaped,
  so the show name is escaped there.  New msgid in de / fr / es.

**Repair of the case.**  The 24.12. episode was deleted again through
`ShowService::deleteShow($id, true)` (the calendar's Delete Episode).  A
read-only scan of all future episodes found no other overlapping pair,
and comparing the 4,625 future deleted episodes of the 2026-12-09 backup
with the live table found no other one that had come back.

**Rollout.**  PHP is live with the next request; the second message line
is English until the next Apache restart loads the new `rastatime.mo`.
No migration.

**Risk.**  Low.  The validator becomes stricter only for edits that
recreate all episodes; an operator who meets the refusal moves the start
date or the other show first.  The restore step touches only fresh rows
of the edited show on dates that were deleted before.

**Checks.**  `C:/Temp/optd/overlap_rebuild_probe.php` 25/25 in one
rolled-back transaction with the operator's form data of 2026-12-09:
shortcut on/off at unit level, `$lastOverlap` and its reset,
`editRebuildsEpisodes` for unchanged form / start date / repeat type /
repeat off / start time only / a weekly show, the form refusing the
first-date and the repeat-date conflict with the named special, a start
date outside the conflict accepted, and the save path recreating
24.12. and 07.01. as deleted episodes; after the rollback the calendar
was unchanged.  `overlap_scan_future.php` 0 pairs.  The edit dialog
loads in the browser (populate-show-form 200).  TEST_PLAN A2.31.

### 23.157 Monthly Repeats No Longer Rebuild on Every Save (2026-12-10)

**Finding.**  After A2.31 the operator asked whether the 24.12. case
(§23.156) can happen with shows that repeat monthly.  It can, more
often, and through a path §23.156 did not cover.  `setCcShowDays()`
stores the show day of a monthly repeat without a weekday when a show is
edited (`day = NULL`, both monthly types, inherited from LibreTime).
`delegateInstanceCleanup()` skipped its weekday comparison only for
"monthly by date" (type 2).  For "monthly by weekday" (type 3) it
compared the form's weekday with NULL, found "day removed", and
`deleteRemovedShowDayInstances()` deleted every future episode on that
weekday - all of them - before `delegateInstanceCreation()` created the
pattern anew.  So every save after the first edit of such a show
recreated all future episodes: deleted episodes came back (also on top
of other shows), content scheduled into future episodes was lost
(`cc_schedule` references the episode with ON DELETE CASCADE), and
neither the remember/restore step nor the strict form check of §23.156
ran on this path.  A rolled-back save of an unchanged form recreated 13
of 13 episodes and brought a deleted one back live.  Evidence: 108
running type-3 show days with `day = NULL` (one never edited show still
has its weekday); `legacy.log` holds 223 Edit Show saves of monthly
shows since 2026-10-24, 163 of them recreated episodes.  At the time,
31 future deleted episodes of 5 such shows waited for the next save, 29
of them under another show.  Compared with the backups of 11.11., 18.11.,
25.11., 02.12., 06.12. and 09.12., no deleted date is live; the future
calendar has no overlap.

**Fix.**

- `ShowService::isMonthlyRepeat()` (types 2 and 3); the weekday
  comparison in `delegateInstanceCleanup()` runs only for other repeat
  types.  The weekday of a monthly-by-weekday show follows from its start
  date (a change there is the CC-2351 case), and the form hides the day
  check boxes for monthly repeats.  A save without a new start date now
  updates the existing rows through `createMonthlyRepeatInstances()` /
  `getInstance()` like a weekly show: ids, deleted flags and scheduled
  content stay.  `setCcShowDays()` already finds the monthly show day
  without a weekday filter, so no duplicate show day appears.
- Net (A): `rememberDeletedEpisodes()` also runs before
  `deleteRemovedShowDayInstances()`; `editRebuildsEpisodes()` reports a
  repeating, non-monthly show day without a weekday (that path deletes and
  recreates every episode on the weekday), so the form checks every date
  there too.  No such show day exists today.

**Not changed (B2, separate step).**  When the first episode lies in the
past, `ShowFormService::populateFormWhen()` fills in date and time of
the next live episode - also one of a one-off show day of the same show.
For 2/3/4-weekly and monthly shows the save then differs from
`first_show` and takes the CC-2351 path: all future episodes recreated
(deleted ones stay deleted since §23.156, scheduled content is lost).  In
one probed show the prefilled time came from a one-off episode, so the
unchanged form is refused with an overlap on a later date - correctly,
the prefill is the cause.

**Rollout.**  PHP, live with the next request; no migration, no new
messages.

**Risk.**  Low to medium (core path of the calendar).  The change narrows
when episodes are deleted; the update-in-place path is the one weekly
shows use.  Probed for every show at risk.

**Checks.**  `C:/Temp/optd/monthly_rebuild_probe.php` 89/89, each case
in its own rolled-back transaction: the five monthly shows with future
deleted episodes, the never edited monthly show and three controls
(weekly with one day, weekly with five days, 2-weekly); per show the
unchanged form and "end 15 minutes earlier" through the real flow (form
check, save only when it passes): no rebuild when the first episode lies
ahead, all ids kept, live series episodes updated in place, scheduled
content kept, deleted episodes keep their row, none comes back, no
overlap; refusals name the conflict; a weekly day change still removes
and adds the days.  `net_null_day_probe.php` 6/6 (weekly show day
without weekday: rebuild reported, the deleted episode deleted again
after the save).  `overlap_rebuild_probe.php` (§23.156) 25/25.
`overlap_scan_future.php` 0 pairs.  TEST_PLAN A2.32, accepted by the
operator on 2026-12-10 (cross-check: the save recreated no episode,
the deleted ones stayed deleted).

### 23.158 Unchanged Edit Show Is No New Start Date (B2, 2026-12-10)

**Finding** (B2 of §23.157).  When a repeating show's first episode lies
in the past, `ShowFormService::populateFormWhen()` fills in the next
live episode as start date and time (`getNextFutureRepeatShowTime()`).
The save compared the form's start date with the stored `first_show`
only, so an unchanged form always looked like a new start date:

- 2/3/4-weekly and monthly: the CC-2351 case deleted and recreated all
  future episodes on every save - scheduled content was lost (deleted
  episodes stayed deleted since §23.156);
- weekly: "start date pushed forward" deleted the rows before the next
  episode (one-off episodes of the same show, deleted episodes).

The prefill also took ANY next live episode - one of a one-off show day
of the same show or a delayed one - and its time became the series time
on save.  One show could not be saved unchanged at all: the one-off
15:07 episode set the series (15:30) to 15:07, which overlapped another
show on a later date.

**Fix.**

- `ShowService::nextEpisodeForForm(CcShow)`: the next live episode of
  the repeating series - matched by the series start time on
  `COALESCE(delayed_start_from, starts)` in the show's timezone - with the
  series' start time and length; fallback: the next live episode as
  before.  `getNextFutureRepeatShowTime()` delegates to it, so the dialog
  shows the series date and time.
- `ShowService::formStartReference()`: the date the dialog filled in
  (null when it shows the stored first date).  `delegateInstanceCleanup()`
  runs the CC-2351 delete-all only when the start date differs from
  `first_show` AND from this value; the weekly branch deletes the rows
  before the start date only when it lies beyond both.
  `editRebuildsEpisodes()` mirrors the CC-2351 condition, so the strict
  overlap check of §23.156 applies exactly when a save will rebuild.
- An unchanged save sets `first_show` to the filled-in date (as before):
  a date of the same series, so the pattern, the update-in-place lookup
  and the monthly weekday rule stay the same.  A start date moved on
  purpose behaves as before.

**Rollout.**  PHP, live with the next request; no migration, no new
messages.  Race left as is: an episode that starts between opening the
dialog and saving makes the filled-in date differ from the server's
value, and the save rebuilds as before (protected by §23.156).

**Risk.**  Low to medium (core path of the calendar).  Fewer deletions;
the time the dialog fills in can differ from before for shows with
one-off or delayed episodes ahead (now the series time).

**Checks.**  `C:/Temp/optd/monthly_rebuild_probe.php` 134/134 (as in
§23.157, now every unchanged save without rebuild, the dialog showing
the series time; the 2-weekly show of the 24.12. case and the show with
the one-off 15:07 episodes saved unchanged with all ids and the
scheduled content kept, one-off episodes untouched).
`push_forward_probe.php` 6/6 (weekly: a start date pushed two weeks
beyond the filled-in date drops the episodes before it, later ones keep
their ids; 2-weekly: still a CC-2351 rebuild).  `net_null_day_probe.php`
6/6, `overlap_rebuild_probe.php` 25/25, `overlap_scan_future.php` 0
pairs.  TEST_PLAN A2.33, accepted by the operator on 2026-12-10
(cross-check: the dialog filled in the series date and time, the save
recreated no episode, one-off episodes and scheduled content stayed).

### 23.159 Catch-up Export: Pictures of Shows and Tracks (Contract Revision d, 2026-12-10)

**Why.**  The RASTAREWIND side proposed a revision d of the export
contract (2026-12-10): its player shows the picture of a show and, at a
later stage, the cover of a track.  Operator Go the same day after the
evaluation (no migration, no new dependency, switches off by default).
The text is taken into `docs/integration/RASTAREWIND_EXPORT.md`
(section 13, additions to sections 1, 4, 7, 10-12).

**Design.**
- *Switches.*  cc_pref `rewind_export_show_images` (pictures of the
  shows of the extract and the station logo) and
  `rewind_export_track_covers` (covers of played library files), both
  `false` until set; saved with the section (`rewind-export-save`), the
  worker reads them with the other keys every minute.
- *Which file.*  Show: `cc_show.image_path`, root-relative or absolute,
  resolved like `Application_Common_Storage::toAbsolute` with
  `get_storage_root()`.  Cover: `cc_files.artwork` + `-512.jpg` (the
  version the analyzer always writes).  Logo: cc_pref `logoImage`
  (base64, a `data:` prefix tolerated).  Only `history` rows with a file
  get a cover.
- *Name.*  `<sha256>.<jpg|png|webp>`, the kind from the first bytes
  (JPEG `FF D8 FF`, PNG signature, `RIFF....WEBP`), never from the old
  name; another kind, an empty file or one above 2,097,152 bytes is left
  out - no conversion (no Pillow in the venv; none of the stock needs
  it), no scaling (1024 px is a SHOULD; four show pictures are larger,
  all below 2 MB).  `PictureIndex` keeps `(path, size, mtime_ns) ->
  name` for the life of the worker (cap 50,000), so a run hashes only
  new or changed files: 935 pictures named in 1.0 s cold, 0.02 s warm.
- *Extract.*  `station.image`, `shows[].image`, `history[].image`
  (library only) are always present, `null` with the switch off or
  without a usable picture.  About 13 % more bytes (1.18 MB instead of
  1.05 MB for 7 days).
- *Delivery.*  Whenever the extract goes (after a delivered hour, at
  least hourly): `name_pictures()` -> `deliver_pictures()` -> the
  extract.  Pictures go in sessions of their own (`-mkdir "<inbox>/
  images"`, `put` `.part` + `rename`, at most 32 MB or 200 files per
  session), copied first to the temp folder under their hash name (no
  path of the studio in the batch; content checked against the name -
  a file changed since naming waits for the next round).  A name counts
  as on the server once its session succeeded and is written at once to
  `<config dir>/rewind/images_delivered.json` (`destination` + names);
  after the extract the file keeps only the names this extract has, so
  a picture that leaves the extract is sent again when it comes back.
  Another target, a lost file or a switch turned off and on sends
  everything again (contract 13.3).
- *Failures.*  A failed picture session ends the picture round but not
  the run: the extract still goes (the receiver copes with a name whose
  file is missing), the run stays OK, and the state carries
  `images_message`, shown in orange in the status line ("Pictures not
  sent: ..."), logged once per new message; the pictures follow with the
  next extract.  `images_named` = pictures named by the last extract
  (shown in the status line).  A stop of the service between sessions
  skips the extract of that run.
- *Settings UI.*  Local Machine -> Catch-up Export: row "Pictures" with
  the two boxes and their tooltips (rtTooltip), 7 strings DE/FR/ES.

**Rollout.**  PHP live with the next request; the worker part after a
restart of RASTATIME-WORKER.  Nothing goes out until a box is ticked,
which waits for the RASTAREWIND side to report that its receiver in
operation takes pictures (contract section 12).

**Risk.**  Low.  Pictures run after the hours, in their own sessions;
no picture problem can hold up an hour or the extract.  The first
delivery with covers is about 150 MB (measured 142 MB + 6.6 MB) under
the upload limit.  Rights to covers are the station's decision (the
switch stays off otherwise).

**Checks.**  `tests/unit/worker/test_rewind_export.py` 48 (13 new: kind
and name, storage path, logo, index cache, the two switches, extract
keys, pictures before the extract and once, a picture that comes back,
a new target, a failed picture session that does not stop the
extract, several sessions and a changed file, switches off = no file,
and end to end with `sftp.exe` against the fake server: `images/`
holds the three pictures with their content, no `.part`, no remove).
`C:/Temp/optd/rewind_pictures_settings_probe.php` 7/7 (validate, set /
get round trip and stored values in a rolled-back transaction, status
keys).  Read-only dry run on the live data (`pictures_dry.py` in the
session scratchpad): 88 of 113 shows of the window with a picture (32
files + logo, 6.6 MB), 1,969 history rows with a cover (902 files,
142 MB).  The page live-checked in the browser (row, boxes off, the
tooltips).  TEST_PLAN A2.34.

### 23.160 Analytics -> Listen Again: Listening Figures from RASTAREWIND (Contract Revision e, 2026-12-10)

**Why.**  The RASTAREWIND side proposed (2026-12-10) to leave the sums
of the plays of its player in `outbox/stats.json` for the studio to
fetch - the first thing that goes from RASTAREWIND to RASTATIME.
Operator Go the same day after the evaluation: storage option A
(tables by migration, queryable and in the database backup) and a
switch of its own in addition to the export.  The manual `get` of S11.3
with the studio account from the studio machine worked the same day
(3.2 KB, format `rastarewind-stats` version 1, counting since
2026-12-09, sums consistent).  The text is taken into
`docs/integration/RASTAREWIND_EXPORT.md` (section 14, additions to
sections 1, 3, 4, 10-12).

**Design.**
- *Switch.*  cc_pref `rewind_export_stats`, saved with the section
  (`rewind-export-save`); the worker reads it with the other keys.
  `Application_Model_Preference::getRewindStatsEnabled()` hides the
  menu entry (`menu.phtml`, navigation id `listen_again`) while off; the
  page itself stays reachable and shows what was kept.
- *Fetch.*  `deliver_extract(ctx, document, fetch_stats)` appends
  `-get "<inbox>/outbox/stats.json" "<tmp>/fetched/stats.json"` after
  the rename of the extract - the same session, no extra connection, no
  listing.  The leading minus keeps the session successful when file or
  folder are missing (end to end with `sftp.exe` against the fake
  server).  `stats_due()`: at most every 900 s (`stats_checked_at` in
  the export state), so in practice with the hourly extract; an hour
  delivered within those 15 minutes sends its extract without the get.
- *Check.*  `parse_stats()`: at most 20 MB, JSON, format and version 1,
  `first_day` <= `last_day` at most 400 days apart, `generated` with a
  time zone, every day of `days[]` / `episodes[]` inside the span,
  counts whole numbers >= 0 (a bool is none), a repeated (day, episode)
  added up, unknown keys ignored; `hours` (24 integers),
  `counted_since`, `counted_until`, `utc_offset` and `rules` kept when
  well formed, else `null`.
- *Storage.*  Legacy migration 0094 (`lock_timeout` 5 s):
  `cc_rewind_stats_day` (day PK; plays, seconds, mobile_plays,
  listeners, visitors, fetched_at) and `cc_rewind_stats_episode` (PK
  day + episode_id; show_id, starts, plays, seconds; index show_id,
  day).  No foreign keys: an episode or show deleted in RASTATIME stays
  an entry (contract 14.4).  `save_stats_to_db()` in one transaction:
  DELETE both tables `BETWEEN first_day AND last_day`, INSERT the rows
  of the file, write cc_pref `rewind_stats_state` (the file's info +
  `fetched_at`, `checked_at`, `message`).  Without the tables (migration
  not applied) nothing is stored and the message says so.  A missing or
  refused file changes only `checked_at` / `message`; the figures stay.
- *Failures.*  `take_stats()` never raises: no file, a refused file or a
  database error become `stats_message` in the export state - orange in
  the status line ("Listening figures: ..."), logged once per new
  message; the run and the hour stay OK.
- *Page.*  `ListenagainController` + `Application_Service_
  ListenAgainService` (read only; `require_once` in the controller
  because of the composer classmap) + `listenagain/index.phtml`: period
  7/30/90/365 days or all, ending with the newest day with figures;
  totals (plays, delivered hours, phone/tablet share, listeners per day
  as an average and the busiest day - never a sum over days); a flot
  chart per day (plays as bars, delivered hours as a line on a second
  axis); shows ranked by plays (LEFT JOIN `cc_show`, deleted ->
  "Show #id (deleted)", top 50); the 20 episodes played most (start in
  station time, days with plays); days after the broadcast as
  `day - (starts AT TIME ZONE <station zone>)::date` in buckets 0..6,
  7+; plays by hour from the state (the days of the last file, whatever
  period); a table per day; the age (`generated`, `fetched_at`,
  `counted_since`), the note that hours are delivered, not heard, and
  warnings for the switch off, missing tables, the last problem and
  figures older than three hours.  ACL resource `listenagain` allowed
  for H, like `listenerstat`.  Own msgids "Catch-up plays", "Share of
  catch-up plays" and "Show name", because "Plays" already means
  broadcasts (yearly report) and "Show" is a verb in the Spanish
  catalogue; 43 strings DE/FR/ES.
- *Settings UI.*  Local Machine -> Catch-up Export: row "Statistics"
  with its box and tooltip (rtTooltip); the status line adds the last
  fetch or the last problem of the figures.

**Rollout.**  The operator applies migration 0094 (`manage.py migrate`),
then restarts RASTATIME-WORKER (worker part) and Apache (translations);
the PHP pages are live with the next request.  Nothing is fetched until
the box is ticked.

**Risk.**  Low.  The get rides in the session of the extract, after
everything else; a failed get, a refused file or a database error never
fails a run, an hour or the extract.  The tables are new and touched by
nothing else; the migration takes no lock on existing tables.  The page
reads only.

**Checks.**  `tests/unit/worker/test_rewind_export.py` 67 (19 new:
parse and normalise, 11 refusals, odd extras tolerated, the 15-minute
gap, get in the session of the extract and only when due, switch off or
no storage = no get, a missing or refused file and a storage failure
keep the delivery OK, end to end with `sftp.exe`: no `outbox/` -> the
session stays OK and the extract arrives, then the file is fetched, no
violation, nothing written in `outbox/`).  `tests/unit/api/
test_migration_baseline.py` (leaf 0094).  `C:/Temp/optd/
rewind_stats_db_probe.py` 15/15 with the fetched file in a rolled-back
transaction (tables created inside it: window replaced, an older day
kept, rows and state as in the file, a missing file keeps the rows; all
23 episode ids of the file are RASTATIME episodes with the same show and
start).  `listen_again_probe.php` 19/19 rolled back (service for every
period, deleted show, buckets add up to the plays, the average is no
sum, the page renders with both charts and four tables) and
`rewind_stats_settings_probe.php` 10/10 rolled back (validate, round
trip, `getRewindStatsEnabled()`, the settings view with the box).
TEST_PLAN A2.35.

### 23.161 Catch-up Export: `delivered_until` in the Extract (Contract Revision f, 2026-12-11)

**Why.**  An hour in which nothing started or ended - typically a whole
hour inside a long evening show - has no cue file: the cue writer of the
playout (`cue_writer.py`) writes only on marks.  RASTAREWIND took such
an hour as complete only once the next hour had arrived (contract
section 5), i.e. about an hour late.  The ledger showed 8 of 189
delivered hours without a cue file, 6 of them between 20 and 22 h.  The
RASTAREWIND side asked (2026-12-11) for `delivered_until` in the
extract (preferred; its receiver reads it already, covered by its
tests) or a cue file for every hour.  Evaluation the same day: the
first is smaller, worker only, and also covers a failed or unreadable
cue file and recorder gaps; the second would have to rebuild the cue
writer's parts logic in the export or touch the running playout
(BACKLOG, Defer).  Operator Go for the first.

**Design.**
- *Held hours.*  `find_hours(..., held=set)` adds the stamps of the
  hours it leaves out because a file is still running, not settled or
  locked (so far they were simply dropped).
- *Value.*  `delivered_until(complete, open_hours, tz, generated)`:
  with an open hour (held, still due, or left by a stop) the start of
  the earliest one, otherwise the end of the latest complete hour (all
  its files in the ledger); never later than `generated`; None without
  any hour - then the key is left out.  An hour without any file is no
  gap.  `hour_bounds(stamp, tz)` reads the file-name stamp in the
  station zone with `fold=0`: the repeated autumn hour (both passes
  share one stamp) starts at its earlier instant, the hour before the
  spring gap ends when the clock jumps; returned in UTC (PEP 495: an
  aware time in the fold never compares equal across zones).
- *Extract.*  `extract_document(..., until=)` puts `delivered_until`
  right after `generated` (RFC 3339 in the station offset, like
  `generated`).  `content_digest()` leaves it out like the other time
  stamps.  The order the contract asks for was already there: the
  extract goes in the same run after the hours it delivered, a run that
  fails on an hour sends none, and a stop request skips the extract.
- *State.*  `delivered_until` of the last delivered extract is kept in
  the export state (UTC, `Z`) for diagnosis; the page does not show it.
- *Contract.*  Revision f: section 5 (an hour is complete once it ended
  by `delivered_until` or the next hour arrived), section 7 (the key and
  its rule), sections 1 and 12.  Additive, `schema_version` stays 1.

**Rollout.**  Restart RASTATIME-WORKER; the next extract carries the
key.  No migration, no setting, no new dependency.

**Risk.**  Low.  A value too late would let RASTAREWIND publish an hour
before all its parts are there - hence the start of the earliest open
hour (held hours included) and the early reading of ambiguous wall
times; a value too early only keeps today's behaviour (waiting for the
next hour).  Fallback: leave the key out (`until=None`).

**Checks.**  `tests/unit/worker/test_rewind_export.py` 75 (8 new: held
hours reported, hour bounds normal / summer / autumn repeat / spring
gap, the rules of the value, the run with an hour without a cue file
and a running hour, a held older hour, no hours = no key, a failed hour
and a stop send no extract; the extract document with the key and the
digest without it; end to end with `sftp.exe`: the key on the server
and the extract renamed after the hours).  Worker suite 269.  A read-only
dry run against the live 24/7 folder and ledger: 189 complete hours,
the running hour held, `delivered_until` = its start.  TEST_PLAN A2.36.

### 23.162 Catch-up Export: the Extract Time Is When It Was Sent (2026-12-13)

**Why.**  While checking TEST_PLAN A2.27 for RASTAREWIND (2026-12-13)
the line under *Enable* read, for example, "Last hour delivered:
2026-12-13 10-00 (11:04) ... Data extract sent 11:01": the extract
seemed to have gone out before the hour, against the order of the
contract.  The order was right (worker log: hour 11:04:15, extract
after it); the state stored the start of the run as `last_extract_at`.
The same check measured the delivery time: over 105 hours since
2026-12-09 an hour was on the server 3.8-5.7 minutes after its end
(median 4.2) - the run starts about two minutes after the end, the
transfer of about 86 MB at 192 kbps takes about two more.  The manual
(x4) and A2.27 said "about two minutes"; the contract was right ("2-3
minutes plus the transfer time").

**Design.**
- `Context.clock` (default `time.monotonic`): `run()` notes it at the
  start; after the extract is on the server `last_extract_at` = start
  of the run + elapsed time.  Monotonic, so a clock step during the run
  changes nothing; injectable for the tests (the run tests use a fixed
  `now`).
- The hourly extract (`EXTRACT_EVERY`) now counts from the send - a few
  minutes later than before, which is harmless.
- `generated` in the extract stays the start of the run (it bounds
  `delivered_until`, section 7 of the contract); `last_run` too.
- Manual section 6.6 (x4) and A2.27: about five minutes after the hour.
  The tooltip of the page ("Runs ... about two minutes after an hour
  ended") stays - it names when the run starts.

**Rollout.**  Restart RASTATIME-WORKER; the line shows the right time
from the next extract on.  No migration, no setting.

**Risk.**  Very low: one state field and the start of the hourly
re-send.  Fallback: `utc_iso(now)` again.

**Checks.**  `tests/unit/worker/test_rewind_export.py` 76 (1 new: two
transfers of 150 s each - the extract time is the start + 300 s, the
hourly extract is due 3600 s after that, not after the start).  Worker
suite 270.

### 23.163 Legacy PHP: Numbers With a Decimal Point in Every Interface Language (2026-12-14)

**Why.**  An Admin with a German interface could not save the cue
points of a track: "The metadata could not be saved.", four POSTs to
`library/edit-file-md` with 500.  PostgreSQL refused the cue-in as
`00:00:00,000000` ("invalid input syntax for type interval").
`Application_Model_Locale::configureLocalization()` sets `LC_ALL` to
the interface language (`de-DE` is the variant Windows accepts), and
PHP's `sprintf("%f")` follows `LC_NUMERIC` - a decimal comma under
German, French and Spanish.  `Application_Model_CuePoints::formatSeconds()`
(§23.45) formats both cue fields on every save of
the track editor, because the form always posts them; Propel saw a
string different from the stored one and wrote it.  So every save of
the track editor failed for a user with such an interface, whatever
field changed, and the library button "Cue Points" as well.  Two
accounts use German; all cue saves in the logs so far came from
English interfaces.  The same comma dropped inline CSS widths such as
the disk-usage bar (`width:45,3%`).

**Design.**
- A: `formatSeconds()` uses `%F` (never locale-aware) - the cue
  points are right whatever locale the process carries.
- B: `configureLocalization()` sets `LC_NUMERIC` back to `C` right
  after `LC_ALL`, next to `LC_CTYPE` (kept at `C` since 2026-10-09).  gettext follows
  `LANGUAGE`, dates and texts keep the interface language; the few
  numbers PHP formats for the interface (disk usage, measured tempo,
  archive sizes) now show a decimal point in every language.  B also
  covers an fcgid worker that carries the locale of an earlier request.

**Rollout.**  Live at once (OPcache off).  No migration, no setting,
no restart.

**Risk.**  Very low.  A writes the interval string the database always accepted;
B only changes the decimal separator of server-formatted numbers.
Fallback: tag `live-2026-12-14`.

**Checks.**  `tests/unit/test_legacy_numeric_locale.py` (2 new, run the
real PHP files with the PHP CLI under a German locale, skip without
PHP or without a German locale; both fail on the code before).  Probe
`C:/Temp/optd/cue_locale_probe.php <file_id> [locale]`: interface
language applied, `LC_NUMERIC` C, the track editor's save path with
unchanged cue points inside a rolled-back transaction - 8/8 under
`de_DE`, `fr_FR`, `es_ES` and `en_US`.

### 23.164 Legacy Interface: German Complete, Template Texts and JS Dictionary (2026-12-15)

**Why.**  An operator using the German interface reported about 120
texts that were English or wrongly translated - smart block options,
the widgets pages, Auto DJ, Backup, Show Templates, playout history,
podcasts, users, track types.  The cause was older than RASTATIME:
upstream's `locale/Makefile` extracted with
`find $(SRC) -name "*.phtml" -o -name "*.php" -type f -print0`; without
parentheses `-print0` binds only to the `.php` test, so no `.phtml`
template was ever extracted, and `msgmerge` marked template texts
obsolete (`#~`).  The catalogs came in that state with the baseline
import (2026-04-24).  Counted against the code: 2,834 gettext texts in
legacy PHP, templates and menu labels, 635 of them without an active
German translation (112 of these only as obsolete entries); French and
Spanish have the same gap.  Separately, 99 `$.i18n._('...')` texts of
the legacy JS were missing from the dictionary
`LocaleController::generalTranslationTableAction`, so they stayed
English in every language.

**Design.**
- `frontend/legacy/scripts/i18n_check.py <lang> [--list]` reads the code
  itself: `_()` / `gettext()` literals in `application/**/*.php|phtml`
  (comment lines skipped) plus the `label` entries of
  `configs/navigation.php` (translated at render time in `menu.phtml`),
  and compares them with the active, non-fuzzy entries of the catalog.
  A second check lists `$.i18n._()` texts of the JS and of inline
  template scripts that the JS dictionary lacks (a short allow-list for
  separators and the table base class placeholder).  Exit 1 on any gap.
- German catalog: 642 entries written - 7 changed, 112 obsolete ones
  revived, 523 new.  Sie-form as in the rest of the catalog; operator
  wording where given (e.g. *Sendungen Hörerstatistiken*, *Darstellung*,
  *Sendung bearbeiten*, *Musikwünsche*); the range modifier stays
  *bis* (`is in the range X to Y`).
- JS dictionary: 99 texts added, grouped by JS file; two keyless entries
  (`': activate to sort column ascending'` / `descending`) got their key.
- Code, so that texts can be translated at all: sentences around a form
  input are one msgid with `%s` (*Exclude tracks played in the last %s
  minutes*, artists likewise - German needs words after the number);
  `ngettext` in the smart block preview became two msgids (the catalogs
  carry no plural forms); `_(sprintf(...))` in the track editor became
  `sprintf(_(...))`; the Auto DJ page's inline JS gets its texts from PHP
  gettext via `json_encode`; a few bare texts in templates (*Remove*,
  *seconds*, *to*, titles, the permission page, system status) are
  wrapped; a template text with `D:\rastatime-backups` now escapes its
  backslash.
- `locale/Makefile`: `find` with parentheses, domain `rastatime`.
- German manual: bold English labels that are German now follow the
  interface (77 places in 15 chapters, plus menu paths in WIDGETS).

**Rollout.**  Templates and the JS dictionary live at once (OPcache
off); the new `.mo` only after a restart of RASTATIME-APACHE (PHP caches
the catalog per process).  No migration, no setting.

**Risk.**  Low.  Texts only; every changed template renders under
German in the probe, placeholders checked by the test.  English is
untouched (msgids unchanged except the sentence merges).  Fallback: tag
`live-2026-12-15`.

**Checks.**  `tests/unit/test_legacy_i18n_german.py` (4 new: no German
gap, no JS dictionary gap, placeholders `%s` / `%1$s` / `_TOTAL_` /
`{shown}` kept, tracked `.mo` = compiled `.po`).  Probe
`C:/Temp/optd/i18n_de_probe.php`: Auto DJ, Backup, smart block form and
preview, permission page, track editor, system status and the JS
dictionary rendered with German, 19/19.  Open: French 638 and Spanish
637 texts without translation (same checker).

### 23.165 Legacy Interface: French and Spanish Complete (2026-12-15)

**Why.**  §23.164 closed the German gap; the checker listed the same
gap for French (638 texts) and Spanish (637).  The operator asked for
both to be closed the same way.

**Design.**
- Texts whose obsolete (`#~`) entry carried an upstream translation of
  exactly the same English were revived with it (French 191, Spanish
  172), reviewed: broken line breaks and spaces, typos, wrong meanings
  (e.g. *unmute* as "deactivate") and the address form fixed.  The rest
  (French 447, Spanish 465) was translated machine-assisted from the
  English source with the German as a reference for meaning, following
  the catalog's glossary (French *vous*, *émission*, *piste*, *bloc
  intelligent*; Spanish *usted*, *programa*, *pista*, *bloque
  inteligente*).  Every translation keeps the placeholders, HTML tags,
  line breaks and leading/trailing spaces of its source.
- Consistency fixes of existing entries that clashed with the new
  texts: French *Track Types* "Types de flux" → "Types de piste";
  Spanish *Fade In / Fade Out* ("Unirse" / "Desaparecer") → "Fundido de
  entrada / salida", *Cue In / Cue Out* → "Punto de entrada / salida".
- `es_ES/rastatime.po` lacked the blank line between two entries.
  msgfmt and `po2mo.py` read both, but the checker split the catalog at
  blank lines and saw one merged entry - two false gaps.  The blank line
  is back, and `i18n_check.load_catalog()` now also ends an entry at a
  comment or `msgid` line after a `msgstr`; checker and `po2mo.py` read
  exactly the same entries in all three catalogs.
- Test renamed to `tests/unit/test_legacy_i18n_complete.py`,
  parametrized over `de_DE`, `fr_FR`, `es_ES`.
- Manual: I18N chapter (×4) - status table (all complete), the legacy
  compiler is `frontend/legacy/scripts/po2mo.py` (not
  `scripts/compile_messages.py`, which builds the Django catalogs), a
  new `.mo` needs a restart of RASTATIME-APACHE (not a browser refresh),
  JS texts come from the LocaleController dictionary (`common.json` is
  an unused scaffold), the checker and the no-plural rule.  French and
  Spanish manuals: bold English labels that are French / Spanish now
  follow the interface (67 / 70 places, menu paths of the widget pages).

**Rollout.**  The new `.mo` files after a restart of RASTATIME-APACHE.
No migration, no setting.

**Risk.**  Low - texts only.  A lost `%s` would make `sprintf()` throw
under PHP 8; the test and the probe check every printf-style
translation.  Fallback: tag `live-2026-12-15b`.

**Checks.**  `tests/unit/test_legacy_i18n_complete.py` (10: three
languages × gap / placeholders / `.mo` = compiled `.po`, plus the JS
dictionary).  Probe `C:/Temp/optd/i18n_lang_probe.php <locale>`:
Auto DJ, Backup, Show Templates, smart block form and preview, track
editor, system status, users, track types rendered with sample texts
looked up through gettext, the minutes sentence around its input, all
277 printf-style catalog texts formatted, JS dictionary - 13/13 for
`de_DE`, `fr_FR` and `es_ES`.

### 23.166 Show Form: Required Fields and the Boxes a Show Type Ticks (2026-12-16)

**Why.**  Analytics (Programme Minutes per type, category and genre), the
CBA archiving and the feeds live on the values of the show form, yet a
show could be saved with the placeholder name and every other field
empty.  And some show types are nearly always own productions that are
recorded, but the ticks were forgotten.  Operator wish and evaluation
2026-12-16 (BACKLOG), decisions: the setting under Settings -> General,
refuse "Untitled Show", apply the rules to the show import, a button
that applies "Own production" to the shows of a type (none for
"Record").

**Design.**
- Setting `cc_pref show_required_fields`, a comma list out of `url`,
  `genre`, `type`, `category`, `description`
  (`Application_Model_Preference::SHOW_REQUIRABLE_FIELDS`, unknown keys
  dropped); no migration.  Settings -> General has a new collapsed
  segment *Add/Edit Show* with the multi-checkbox `showRequiredFields`.
  No box ticked posts nothing; the `form_complete` guard (§23.139) tells
  a cut-off page apart, so absent = none.
- `Application_Form_AddShowWhat::applyShowRules(?array $required)`,
  called by `init()` with the stored setting: the chosen elements become
  required with the gettext NotEmpty validator (blanks count as empty).
  An element the form does not have (category before 0082, type before
  0088) and *Show Type* while no type exists stay optional.  The name
  gets a Callback validator that refuses "Untitled Show" and its
  translation in the current language (trimmed, any case).
  `relaxShowRules()` undoes both and runs for Edit Episode in
  `ShowFormService::delegateShowInstanceFormPopulation()` (the dialog)
  and `ScheduleController::editRepeatingShowInstanceAction()` (the
  save): an episode stays savable while its show lacks a value.  New
  Show, Edit Show and `ImportExportShows::validate()/create()` use the
  same `createShowForms()`, so the rules apply there; the import preview
  names the field (`genre: Value is required ...`).  Moving shows in the
  calendar, templates and the Extras dialogs do not go through the form.
- Asterisk: the label of a required element carries the class `required`
  (Zend's Label decorator; `form/add-show-tip-row.phtml` and
  `form/add-show-block.phtml` pass it now), `add-show.css` draws " *" in
  the accent colour inside `#schedule-show-what` only.  The name is
  always required, so Edit Episode shows the asterisk on the name alone.
- Migration 0095: `cc_show_types.auto_own_production` and `auto_record`,
  BOOLEAN NOT NULL DEFAULT FALSE.  `Application_Model_Showtype`:
  `autoReady()`, `all()` reads both through `to_jsonb()` (false before
  0095), `autoMap()`, `save(..., $autoOwn = null, $autoRecord = null)`
  (null keeps the stored value), `applyOwnProduction($id)` (`UPDATE
  cc_show SET own_production = TRUE WHERE show_type_id = :id AND
  own_production IS NOT TRUE`, only for a type that ticks it; never
  unticks) and `showsWithoutOwnProduction($id)`.
- Show form: `add_show_type` carries `data-rt-auto` (`{id: {own, rec}}`).
  The `add-show.js` change handler fires only on a change by hand, like
  the colours of §23.135 (templates set the value without an event), and
  not while the select is read-only (Edit Episode).  It ticks
  `add_show_own_production` and triggers `change` (syncOwnProduction
  shows the host fields), and clicks `add_show_record` natively when it
  is unticked and enabled, so the record click handler shows
  *Rebroadcast* and unticks and locks *Link* as by hand.  Choosing
  another type unticks nothing.
- Settings -> Show Types: column *Ticks automatically*, two boxes in the
  form (posted only when they exist; absent = keep), row action *Apply
  own production* while the type ticks it and some of its shows lack
  the tick -> `Tracktype/apply-showtype-own-production` after a question
  that says past years' figures change too.  No such action for
  "Record": it would switch on the recording of every coming episode.
- 13 new texts in German, French and Spanish; Manual CALENDAR, SETTINGS,
  IMPORT_EXPORT (x4); TEST_PLAN A2.37.

**Rollout.**  PHP and JS are live at once (no OPcache).  The required
fields work at once (nothing ticked = as before, except the name rule).
The boxes per type need migration 0095 (fresh backup, outside a show
boundary); the readers check the columns, so the order does not matter.
The translations after a restart of RASTATIME-APACHE.

**Risk.**  Low.  A required field blocks Edit Show of an existing show
without that value until it is filled in (intended; the message is under
the field).  The name rule applies at once: a show still named "Untitled
Show" needs a name at its next Edit Show, import rows named so fail.
Ticking "Record" by type unticks "Link" (as by hand; the tip says so).
"Apply own production" changes the figures of past years (asked first).
Fallback: tag `live-2026-12-16`; the columns of 0095 may stay.

**Checks.**  `php C:/Temp/optd/show_rules_probe.php [de_DE]` (read only;
the field list is handed in, the panel gets view data): name rule,
all five required with errors and labels, blanks, unknown type, apply
twice, relax, Edit Episode / Edit Show population, `data-rt-auto`, model
before 0095, Show Types panel, General element - 45/45 in English and
German.  `php C:/Temp/optd/show_rules_import_probe.php de_DE`: an import
row named "Untitled Show" fails with `name: ...`, a named one passes.
`pytest tests/unit/test_legacy_i18n_complete.py
tests/unit/api/test_migration_baseline.py` (22).  `add-show.js` and
`showtype.js` parsed in the browser as served.

### 23.167 Login Page: Account Language and a Lasting Language Cookie (2026-12-16)

**Why.**  An account's interface switched from German to English in the
middle of the work.  The login page has a language field; every login
wrote its value into the account (`user_locale`).  It was preset with
the browser's `airtime_locale` cookie, without one with the station
language - so the same account logged in from a second browser without
choosing a language set the account to that language, and the session
already open showed it at its next page.  The cookie was a session
cookie (js.cookie without expiry): after every browser restart the login
page came up in the station language.  Finding and operator Go
2026-12-16 (BACKLOG, variant A + C).

**Design.**
- `Application_Form_Login`: the select's first entry is `''` =>
  *Account language*, preselected; the four languages follow (the
  form's InArray validator still refuses anything else).
- `LoginController::indexAction` writes `user_locale` only when the
  posted value is a listed language; afterwards it calls
  `Application_Model_Locale::rememberLocale(GetUserLocale())`: the cookie
  `airtime_locale` = the account's language, one year, path `/`,
  SameSite=Lax, not HttpOnly (My Profile sets it from JS as well).
- `Application_Model_Locale::cookieLocale()`: the login, restore and
  password-change pages take the cookie only when it names a listed
  language, else the station default (an unknown value used to reach
  `configureLocalization()` as it was).
- `login.js` sets the cookie only for a chosen language (empty = keep),
  `dashboard.js` (My Profile) with one year as well.
- One new text in German, French and Spanish; Manual USERS_AND_ROLES
  section 4, I18N FAQ, SETTINGS (Default Language rows) x4.

**Rollout.**  Live at once (no OPcache); the translation of the new
entry after a restart of RASTATIME-APACHE.  Existing session cookies
stay until the browser closes and are replaced at the next login.

**Risk.**  Low.  A user who relied on the login field preset from the
cookie now keeps the account's language - which is what the field
showed in nearly every case.  Fallback: tag `live-2026-12-16b`.

**Checks.**  `php C:/Temp/optd/login_lang_probe.php` (read only): cookie
values (listed, empty, unknown, injected) -> language, form options and
preselection, empty choice valid, unknown refused, the write rule, the
texts in German.  Live: `/login` 200 with the new first entry for every
cookie; `login.js` and `dashboard.js` parsed in the browser as served.

### 23.168 "Forgot your password?" over the SMTP Server of the Alerts (2026-12-16)

**Why.**  `Application_Model_Email::send` called PHP `mail()`, which on
Windows talks to `localhost:25`; no mail server runs there, the warning
became an ErrorException (legacy error handler) and the page ended with
HTTP 500 (twice on 2026-12-16 08:53/08:54).  PHP `mail()` cannot log in
or speak TLS anyway.  The alerts already send over SMTP with login and
STARTTLS/SSL (§23.84, Python, certifi - Python TLS on this machine needs
it).  Operator Go 2026-12-16: send over the SMTP settings of the alerts.

**Design.**
- API: `POST /api/v2/auth/password-reset-mail`
  (`rastatime_api/password_reset_mail.py`), plain Django view, **Api-Key
  only** (also on loopback - stricter than `internal_only`, a mail goes
  out).  Body `{user_id, subject, body}`; subject folded to one line, at
  most 200 characters, body at most 4,000.  The address is the one stored
  on the account (`cc_subjs.email`) - never one the caller names, so the
  route cannot relay mail.  Settings from `read_alert_settings()`;
  needs server and sender only (`alerts_mail_enabled` and the alert
  recipients do not matter, like the CBA link mail §23.134); sent with
  `rastatime_shared.alerts.send_mail(recipients=[...])`.  Answers 200
  `{ok}`, 403, 400, 422 `no-email`, 503 `not-configured`, 502
  `send-failed`; the log names the user id and the exception type, not
  the address.
- Legacy: `Application_Model_Email::sendPasswordReset()` posts there
  with the API key (curl, 3 s connect, 25 s total) and maps the answer
  to SENT / NO_EMAIL / NOT_CONFIGURED / FAILED (also 404 before the API
  restart, unreachable API).  `mail()` is gone.
- `Application_Model_Auth::sendPasswordRestoreLink()`: one mail per
  account every `RESTORE_MAIL_PAUSE_MINUTES` (10) - a younger
  `password.restore` token means one went out, the request then answers
  SENT without sending (the public form must not flood an inbox); a mail
  that did not go out drops its token again; signed with the station
  name; "valid for two days" and "ignore if you did not ask" lines; the
  support line to the issue tracker is gone; the link takes scheme, host
  and port from `public_url` and the path from the route (it carries the
  base path; before: a double slash).  `generateToken()` no longer logs
  the token.
- `LoginController::passwordRestoreAction`: every outcome is a message
  under the e-mail field; a Throwable is logged and shown as "could not
  be sent".  Unchanged: the token check, its lifetime (P2D), the
  invalidation after a new password, the "not found" message.
- Five new texts in German, French and Spanish; Manual USERS_AND_ROLES
  section 8 *Forgot your password?*, SETTINGS (Alerts SMTP row) x4;
  TEST_PLAN A2.39.

**Rollout.**  PHP live at once: until RASTATIME-API is restarted the
route is unknown (404) and the page says the mail could not be sent -
no HTTP 500 any more.  After the API restart mails go out; the texts in
German etc. after the Apache restart.

**Risk.**  Low.  A reset mail can now actually reach a mailbox - the
existing "not found" message still tells whether an address belongs to
an account (unchanged, noted).  The 10-minute pause applies per account,
not per address of the requester.  Fallback: tag `live-2026-12-16b`;
the API route is additive.

**Checks.**  `pytest backend/api/rastatime_api/tests/test_password_reset_mail.py`
(17: key required even on loopback, GET refused, bad bodies, one-line
capped subject, no address, no server or sender, send failure without
the address in the log).  `php C:/Temp/optd/login_lang_probe.php`: the
API answer for a missing user (no mail either way), the texts, no token
log line, no `mail()` call.  Live: POST `/login/password-restore` with an
unknown address -> 200 and the German "not found" message.

### 23.169 Show Recording File Name from Blocks (2026-12-17)

**Why.**  Operator wish 2026-12-17: the per-show recording was always
named `<YYYY-MM-DD HH-MM-SS> - <show>`; the station wants to choose the
name in the settings - blocks for show name, genre, category and show
type, date and time in several forms.  Decisions after the evaluation
(BACKLOG): Variant A (a text template with buttons and a preview, not a
drag-and-drop list), single blocks for every date and time part plus
shortcut buttons for complete forms, an own language choice for month and
weekday names next to the template, a 12-hour clock, an empty show value
drops out with the text in front of it, the day folder stays.

**Design.**
- Template in cc_pref `local_recording_name_template` (empty = default
  `{YYYY}-{MM}-{DD} {hh}-{mm}-{ss} - {show}`, the old name) and
  `local_recording_name_language` (en / de / fr / es; empty = the
  station's default language).  Blocks: `YYYY YY MM M MMMM MMM DD D dddd
  ddd hh h hh12 h12 AM am mm ss show genre category type`; text outside
  the braces is literal.  At most 200 characters, at least one block, no
  lone brace, no unknown block - checked in PHP
  (`Application_Model_Preference::recordingNameTemplateError`) and in
  Python (`rastatime_api.recording_name.parse`); a test keeps the two
  block lists equal.
- Rendering in the API (`rastatime_api/recording_name.py`): date and time
  from the wall-clock start the playout sends (`starts`, the clock that
  names the day folder) or the episode's start in station time; show
  values from `cc_show` (`category` and `show_type_id` through
  `to_jsonb`, the type name from `cc_show_types`).  An empty show block
  takes the text in front of it along (the text after it when no block
  came before).  NTFS-illegal characters become `_`; `$(` becomes `_(`
  (Liquidsoap's `output.file` expands `$(...)` as metadata - probe on a
  throw-away Liquidsoap 2026-12-17; `%` is kept literally); the stem is
  cut at 150 characters, trailing dots and spaces dropped, Windows device
  names get a leading `_`.  Nothing left -> the default template.
- `GET /api/v2/recording-folder?instance_id=&starts=` adds `name` (no
  extension); any failure leaves it out and the folder answer stands.
  `POST /api/v2/recording-name-preview` (Api-Key only, plain view):
  `{template, language, sample}` -> the example name (sample values,
  Sunday 7 March 2027 19:05:00) and the name of the next recorded episode
  (the last one when none is coming).
- Playout (`PlayoutScheduler._show_record_start_locked`):
  `_fetch_recording_target` asks with the episode id and its local start;
  `recording_path.build_named_output_path` (day folder + name) when the
  name is usable (`usable_stem`), else `build_output_path` as before.
  `free_path` adds ` (2)`, ` (3)`, ... when the file exists - only a
  second start of the SAME episode keeps its open file (back-to-back
  episodes with the same name would otherwise reopen and overwrite the
  previous recording; found by a test).
- "Delete the original after the copy" (§23.150): `library_import_done`
  first looks for a library row whose `md5` or `source_md5` is the MD5 of
  the original (computed once, kept in the copy task's ledger entry -
  `delete_originals` now hands the entry to the condition), then, for old
  files, the start time in the name as before.  This replaces the
  migration the evaluation proposed (recording path per episode): no
  schema change, independent of the name.
- Legacy: Settings -> Local Machine -> Show Recording gets *File name*
  (field, rows of block buttons with examples, *Date, complete* /
  *Time, complete* shortcuts, *Default name*, live preview through
  `preference/recording-name-preview`, which checks the template and
  asks the API with the Api-Key) and *Month and weekday names*; saved
  with the section (`name_template`, `name_language`; absent = keep).
  21 texts in German, French and Spanish; Manual LOCAL_MACHINE,
  RECORD_PER_SHOW section 3 (rewritten: it still described a config
  `filename_template` that never existed), RECORD_PER_HOUR x4; TEST_PLAN
  A2.40.

**Rollout.**  PHP is live at once: the fields can be saved, the preview
says "not available" until RASTATIME-API is restarted; the name is used
from the first recording after the restart of RASTATIME-API and
RASTATIME-PLAYOUT (quiet window); the texts after the Apache restart.  The
default template gives exactly the old name, so nothing changes until the
operator edits the template.

**Risk.**  Low to medium - recordings are critical.  Every error path
ends in the default name; a file is never overwritten; probes only on
temporary data.  A template without date or time makes episodes of one
day share a name (" (2)"), and a template without the show name makes
files of different shows hard to tell apart - both are the operator's
choice, the manual says so.  Fallback: tag `live-2026-12-17`.

**Checks.**  `pytest backend/api/rastatime_api/tests/test_recording_name.py`
(53: every block, 12-hour clock around midnight and noon, four languages,
empty blocks, Windows rules, bad templates, the episode name with and
without the playout's clock, preview with and without an episode, Api-Key,
the folder view with and without a name, PHP and Python block lists),
`backend/api/rastatime_api/storage/tests/test_recording_copy.py` (36:
MD5 lookup, ledger memo, fallback to the time in the name),
`backend/playout/tests/test_scheduler_recording.py` (42: the rendered
name, nine unusable names fall back, no episode no name, " (2)" / " (3)",
back-to-back episodes, helpers); whole playout suite 1216 passed.
`php C:/Temp/optd/recname_probe.php` (read only, one save rolled back):
page elements, button blocks, template checks, preview and save answers.

**Fix 2026-12-17 (operator finding).**  The page showed "csrf" under the
buttons: the first preview ran while the inline script executed, before
the hidden `#csrf` field further down the page existed, so it went out
without a token.  The first preview now runs on DOM ready (`$(refresh)`);
a refused token answers with the translated "Session expired - reload
the page." instead of the code.  The probe checks the message.

### 23.170 24/7 Recording Split Interval (2026-12-17)

**Why.**  Operator wish 2026-12-17: the 24/7 recording started a new
file only at every full hour, so a show reached the copy folder and the
catch-up export (RASTAREWIND, §23.151) up to ~65 minutes after it ended.
The interval becomes a setting - 60, 30, 15 or 10 minutes - and the copy
task and the export follow it.  Target value 15 minutes (measured over
1,215 episodes: the wait from the end of a show to the end of its file
drops from 25.8 min on average / 59 at most to 2.6 / 14).  The default
stays 60, so nothing changes until the operator switches; with the
export on, RASTAREWIND confirms contract revision g first.

**Design.**
- `rastatime_shared.recording_segments` (new, pure functions; PHP twin in
  `Application_Model_Preference`): the plan of changes in cc_pref
  `local_247_recording_interval_plan`, a JSON list
  `[{"from": "<full UTC hour>Z", "minutes": n}]` (no entry = 60).  A
  choice takes effect at the first full hour at least 600 s after the
  save (`effective_at`), so no piece is ever cut short - all four
  lengths divide the hour.  A pending change is replaced by the next
  choice; choosing the length in force drops it; entries older than 90
  days go (the one in force stays), at most 50.  `minutes_at(plan, t)`
  gives the length of the piece containing `t`; every consumer asks it
  for the start of a piece, so they agree right after a change.
- Recorder (`liquidsoap_config._render_hourly_recording_block`): three
  interactive floats `rec247.minutes` (before the last change),
  `rec247.change_minutes`, `rec247.change_at` (epoch of that change);
  `rec247_length(t)` (only 60/30/15/10, else 3600),
  `rec247_start_of(t) = floor(t / l) * l` on the UTC clock; the reopen
  predicate compares piece starts; `rec247_path` names the file after
  the start of the piece it opens in (`time.string(time=start,
  "%H-%M")`), also after a restart in the middle of a piece.  60 minutes
  gives the old `<HH>-00` names.  The variables are rendered also while
  the recorder is off (var.set never fails).  The values name the last
  change, not "the one in force", so they change only when the operator
  saves - the script switches at `change_at` by itself.
- No Liquidsoap restart: the plan is NOT part of
  `read_hourly_recording_config_from_db` (the settings fingerprint);
  `read_247_interval_plan_from_db` seeds the rendered defaults, and
  `PlayoutScheduler._sync_247_interval` pushes the values once per
  refresh when they changed (`LiquidsoapPlayoutEngine.
  recording_247_interval`: minutes, then change_at, then change_minutes
  - every state in between is right for the running piece), again after
  a Liquidsoap restart; a failed push is repeated.  The 600-s lead
  covers the 120-s refresh.
- Cue writer: one sidecar per piece (`get_plan` reader; the piece of the
  mark's instant), base name `HH-MM`; `hour_start` / `hour_start_utc` =
  start of the piece (names kept for revision f receivers), new key
  `segment_minutes`; repeated autumn hour and parts as before, per piece.
- Copy task (`recording_copy`): `HOUR_NAME` with a minute group;
  `hour_end(name, plan)` = start + `minutes_at`; the plan is read once
  per run for the 24/7 job.  The cleanup deletes day folders - unchanged.
- Export (`rewind_export`): `HOUR_FILE` `HH-MM`; `hour_bounds`,
  `delivered_until` and "finished" per piece; meta file adds
  `segment_start` / `segment_minutes`; the cue filter keeps
  `segment_minutes`.  Contract `RASTAREWIND_EXPORT.md` revision g
  (proposal: sections 2, 4-12).
- Legacy: Settings -> Local Machine -> 24/7 Recording -> *Split every*
  (select, tooltip, an orange line "until hh:mm every 60 minutes, from
  hh:mm every 15" while a change is pending, a hint when the catch-up
  export is on); saved with the section (`interval`, absent = keep;
  other values refused).  Two tooltips reworded (pieces, `HH-MM`); 8
  texts in German, French and Spanish.  Manual RECORD_PER_HOUR (§3.1
  new, §2/4/4.1/5/6.5/6.6/9) and LOCAL_MACHINE x4; TEST_PLAN A2.41.

**Probe.**  Throw-away Liquidsoap 2.4.6 (own folder, telnet 12999, sine
source), the rendered block scaled 1 min = 1 s: first open at 13:23:22
named `13-23-00`; `var.set` 60 -> 15 from 13:24:00 gave `13-24-00`,
`-15`, `-30`, `-45` of equal size, 15 -> 10 from 13:25:00 gave 10-s
pieces.  A second run showed that `reopen_delay` is checked before the
predicate: a boundary inside the delay after an open is not lost but
late (the file is still named after its piece).  In production the delay
is 120 s and the shortest piece 600 s, so this only affects a restart in
the last two minutes before a boundary - known since 2026-11-19
(BACKLOG), now more frequent with shorter pieces; no audio is lost, the
cue sidecar's `audio_start_offset` says by how much the next piece
starts late.

**Rollout.**  PHP is live at once (the setting can be saved and shows
its note); the Liquidsoap block, the push and the cue writer need a
RASTATIME-PLAYOUT restart in a quiet window (re-renders and restarts
Liquidsoap: the block changed); the export needs RASTATIME-WORKER; the
copy task (Windows task) takes the code at its next run; the texts need
the Apache restart.  Until the operator switches, the names and
behaviour stay those of the hourly recorder.

**Risk.**  Medium - the 24/7 recording is the gapless archive.  60
minutes renders the same rotation and names; the change instant is a
full hour on every side; an unreadable plan means 60 minutes
everywhere; unknown lengths fall back to an hour in the script.
RASTAREWIND must read `HH-MM` pieces and join them (96 seams a day at
15 minutes); the copy folder gets more files.  Fallback: set *Split
every* back to 60 (from the next full hour), or tag `live-2026-12-17d`.

**Checks.**  `pytest backend/shared/tests/recording_segments_test.py`
(15), `backend/playout/tests/test_liquidsoap_config.py` (rendered block,
plan seeds, stub defines the variables), `test_cue_writer.py` (23: pieces,
change at a full hour, unreadable plan, parts per piece),
`test_recording_247_interval.py` (7: push order, once per change,
repeat after failure and restart), `backend/api/rastatime_api/storage/
tests/test_recording_copy.py` (39), `tests/unit/worker/
test_rewind_export.py` (81: piece names, bounds, meta, run with
`delivered_until`); whole playout suite 1231 passed;
`php C:/Temp/optd/interval_probe.php` (rolled back: page, the PHP plan
gives the Python twin's text, save, refusal);
`python -I C:/Temp/optd/rec247_interval_probe.py main|delay`.

### 23.171 24/7 Recorder: 5-s Reopen Delay, Checked var.set Answers (2026-12-17)

**Why.**  Finding 2026-11-19 (BACKLOG): after a Liquidsoap restart shortly
before the full hour, the next hourly file started up to 120 s late - the
first seconds of the hour sat at the end of the previous file.  With
*Split every* (§23.170) a boundary comes every 15 minutes, so the case
gets more frequent.  Evaluation 2026-12-17 (operator Go): of 80 Liquidsoap
starts since 2026-10-01, 8 opened a file within 120 s before a 15-minute
boundary (late by ~68 s on average); with 5 s, one (≤ 5 s).

**Design.**
- `reopen_delay={5.}` on `recording_hourly` instead of `{120.}`.  The 120 s
  was Liquidsoap's default, taken over on 2026-06-05; it suits level
  predicates such as `{0m}`, which are true for a whole minute.
  `rec247_reopen` is edge-triggered (true once per boundary, it moves
  `rec247_seg` itself), so the delay only bounds a misbehaving predicate to
  one file per 5 s.  Liquidsoap checks the delay before calling the
  predicate (probe §23.170), so a boundary within 5 s after an open comes
  late by the rest of the 5 s, never lost.  Windows clock steps (System log,
  Kernel-General event 1) were 6 in 60 days, all ≤ 1.03 s: a backward step
  across a boundary falls within the delay after its open.
- `LiquidsoapPlayoutEngine.recording_247_interval` counts a variable as set
  only when Liquidsoap answers `Variable <name> set.` (Liquidsoap 2.4.6;
  an unknown variable or a bad value answers `Syntax error or variable not
  found.`).  Otherwise it logs the answer and returns False, and the
  scheduler pushes again at its next refresh - before, the push counted as
  done even when an older running script did not know the variables.

**Rollout.**  Needs a RASTATIME-PLAYOUT restart (quiet window); the
re-rendered `rastatime.liq` then restarts Liquidsoap at a track boundary
(~5 s gap), best together with a restart that is due anyway.  No change to
names, cue files, copy task or export.

**Risk.**  Low.  The predicate cannot fire twice for one boundary; the copy
task and the export still wait for a settled, unlocked file.  Fallback: tag
`live-2026-12-17e`.

**Checks.**  `backend/playout/tests/test_liquidsoap_config.py` (the block
renders `reopen_delay={5.}`), `test_recording_247_interval.py` (10:
confirmed answers, unknown variable, an answer naming another variable,
push again after an unconfirmed answer); whole playout suite 1234 passed.
`python -I C:/Temp/optd/rec247_interval_probe.py delay` (real block, 10-s
pieces, real 5-s delay): opened 4.25 s before a boundary, the next piece
came 0.75 s late, the following ones on time; answers measured as above.
`... main`: 60 -> 15 -> 10 at the change instants as before.

### 23.172 Calendar Show Slot Font Size (2026-12-17)

**Why.**  Operator wish 2026-12-17: the time and the name in the show slots
of the calendar are small (FullCalendar's `--fc-small-font-size`, .85em of
the calendar text); make the size a setting for the whole station under
Settings -> General.

**Design.**
- cc_pref `calendar_slot_font_size` (station-wide): 85 (default, today's
  size), 100, 115 or 130 - percent of the calendar text.
  `Application_Model_Preference::getCalendarSlotFontSize()` answers 85 for
  anything else; the setter refuses unknown values
  (`InvalidArgumentException`).  No migration (key-value table).
- Settings -> General -> *Styling*: select `calendarSlotFontSize` after the
  secondary colour, with a tooltip (`p.description` -> help icon); saved
  with the General page (absent = keep; the select's InArray validator
  refuses other values).  3 texts in German, French and Spanish.
- `ScheduleController::indexAction` adds `calendarPref.slotFontSize`;
  `schedule-fc6.js` sets `--rt-slot-font-size` (e.g. `1.15em`) on
  `#schedule_calendar` unless it is 85.  `schedule-fc6.css` gives
  `.fc-timegrid-event`, `.fc-timegrid-more-link` and `.fc-daygrid-event`
  `font-size: var(--rt-slot-font-size, var(--fc-small-font-size))`.  Not
  FC6's own variable: FC6 sizes the time inside the event with it again
  (`.fc-timegrid-event .fc-event-time`), so changing it would grow the time
  faster than the name; this way the inner sizes keep their ratio.  The
  month view's "+n more" link keeps its size.
- Not affected: the PDF export and the public widgets (own styles).

**Rollout.**  PHP, JS and CSS are live at once; the texts need the Apache
restart.  The default renders exactly as before (no inline variable, the
rule falls back to FC6's value).

**Risk.**  Low.  Larger text is cut off sooner in very short shows (the row
height follows the slot interval, not the font); the manual points to a
finer slot interval.

**Checks.**  `php C:/Temp/optd/slotfont_probe.php` (rolled back, all OK):
options 85/100/115/130 with 85 preselected, label and tooltip text, placed
after the secondary colour in *Styling*, the select refuses 20 and `abc`,
German label and default option, set 115/130, 20 refused, a stored 999
reads as 85, cc_pref unchanged afterwards, the calendar page script carries
`calendarPref.slotFontSize`.  `i18n_check.py` de/fr/es: 0 missing;
`tests/unit/test_legacy_i18n_complete.py` passed.  curl: `/schedule` and
`/preference` 302 to the login, the served CSS and JS carry the variable.

### 23.173 Widgets: `theme=auto` follows the embedding page (2026-12-18)

**Why.**  Finding 2026-12-18: the Weekly Schedule widget on the station
website was barely readable in Brave (dark text) but fine in Chrome and
Firefox.  The website embeds it without `theme`, i.e. `auto`, and `auto`
followed the visitor's browser (`prefers-color-scheme`) while the widget
background is transparent.  The website is dark by default and has its own
light/dark switch, so every visitor whose browser reports "light" got dark
text on a dark page (and the reverse on the light variant).  Operator chose
option B (BACKLOG): `auto` follows the page.

**Design.**
- `public/embed/widgets.js` (the loader the website already runs for the
  automatic height, §23.106): for every iframe of this server's `/embed/`
  it walks from the iframe up to `<html>` and takes the first computed
  `background-color` with alpha >= 0.5 (rgb()/rgba() parsed, other
  notations such as `oklch()` through a 1x1 canvas); relative luminance
  < 0.18 -> `dark`, else `light` (0.18 = the background on which the
  widgets' #1a1a1a and #f0f0f0 text have equal contrast); no colour (a
  picture only) -> `''`.  `data-rt-scheme="dark|light"` on the iframe
  overrides.  Message `{rtWidget: 1, type: 'scheme', scheme}`: always on
  the widget's `ready` and on every iframe `load`, otherwise only when the
  result changes.  Re-checks: MutationObserver on the document (class,
  style, data-theme, data-bs-theme, data-scheme, data-mode,
  data-rt-scheme; 100 ms and again 800 ms after, for colour fades),
  `transitionend`, the `prefers-color-scheme` media query and every 5 s.
  Iframes with `data-rt-autoheight="off"` get the scheme too (height and
  colour are separate now: `servesUs()` vs `isOurs()`).  Registry
  version 2.
- `public/js/airtime/embed/autoheight.js` (all nine widgets): on `scheme`
  from `window.parent` (any origin - the page around the frame decides its
  look anyway) every element that came with `np-theme-auto` gets
  `np-theme-dark` / `np-theme-light`, `''` brings `np-theme-auto` back.  So
  all existing theme rules apply (player and song request with their own
  variables, the light modals of Multi-View and Track History); explicit
  `theme=dark` / `theme=light` are never touched.
- No server change, no setting: an embed without the script, or an old
  cached `widgets.js` (served without Cache-Control, heuristic caching),
  behaves as before.

**Rollout.**  Static files, live at once; `autoheight.js` is versioned by
`Assets::url`, `widgets.js` reaches visitors within their browser's
heuristic cache time.

**Risk.**  Low.  A page whose real background is a picture with a light or
dark colour underneath could be judged by that colour; `data-rt-scheme`
fixes it.  Cost: a few `getComputedStyle` calls per widget on page changes.

**Checks.**  Built-in browser on a RASTATIME page (same origin, nothing
written): an injected container with the weekly widget (auto), a
`theme=light` one and the player bar with `data-rt-autoheight="off"`, plus
`widgets.js`.  Dark container #1b1b1b -> auto and the player bar dark,
`theme=light` unchanged; #f4f4f4 -> light; a body class switching the
container to `oklch(0.25 0.02 260)` via a style sheet -> dark; no colour
anywhere -> back to `np-theme-auto`; `data-rt-scheme="dark"` -> dark;
screenshots readable in both.  Manual x4: theming table, `theme`
parameter, automatic height, troubleshooting.

### 23.174 Next Shows: repeat dates (2026-12-18)

**Why.**  Operator request 2026-12-18: when a show is repeated by other
shows, the Next Shows widget on its page should list those dates as well,
switchable.  Go "nur Next": Latest Shows stays without repeats.

**Design.**
- The link is `cc_show.repeat_of_show_id` ("Repeat of show", §23.65).
  `EmbedController::_repeatShowIds()` collects the shows that repeat the
  requested ones with a recursive CTE (`repeat_of_show_id = ANY(:sids)`,
  depth < 10, so a repeat of a repeat counts too); guarded by
  `Application_Service_RepeatFillService::columnsReady()`.  Show types
  play no part - a show only typed as repeat, without "Repeat of show",
  is not listed.
- `_fetchShowInstances()` merges those ids into the query (one query,
  start order, `limit` counts all rows) and marks each row
  `repeat = true` when its show is not one of the requested ones.  The
  row id leaves the server only as part of a link (§23.175), never as a
  field.
- `_showsListOptions($direction)`: repeats only for `next`, from
  `?repeats=0|1`, else cc_pref `widget_shows_repeats` (default off);
  label from cc_pref `widget_shows_repeat_label` (whitespace collapsed,
  at most 40 characters), empty = `_('Repeat')` in the station language.
  The refresh URL keeps `repeats`.
- Rendering: server side in `embed/shows-list.phtml` (rows complete
  without scripts, §23.106) and in `shows-list-widget.js` for the
  refresh; `<li class="np-list-row np-list-repeat">` with
  `<span class="np-list-tag">` between date and time (muted, gives way
  with an ellipsis before the date does).
- Settings -> Widgets -> Next/Latest Shows: checkbox **Show repeat dates
  (Next Shows)** and **Repeat label**, descriptions as help icons.

### 23.175 Latest Shows: catch-up links into RASTAREWIND (2026-12-18)

**Why.**  Operator request 2026-12-18: episodes that can be heard again in
RASTAREWIND should be linked from the Latest Shows widget to the player
page of the station website.  Go "selbes Fenster".

**Design.**
- The player on the station page reads `#e=<episode id>` from the
  address (also on in-page hash changes); the episode id is
  `cc_show_instances.id` (RASTAREWIND contract §7).  It has no per-show
  filter, so the link opens the episode, not a show list.
- Availability without asking RASTAREWIND:
  `Application_Model_RewindExport::deliveredRange()` = export enabled and
  a `delivered_until` in the status (§23.161); from = 00:00 station time
  minus `window_days` (status, else settings, 1..max) - the window
  RASTAREWIND keeps; until = `delivered_until`.  An episode gets a link
  when it starts >= from and ends <= until, i.e. only episodes held in
  full; the running one never.  `getRewindExportStatus()` now also
  returns `delivered_until` and `window_days`.
- Address: cc_pref `widget_shows_rewind_url`, only `http(s)://` and
  `FILTER_VALIDATE_URL`, `#fragment` removed, at most 300 characters;
  the station's address lives only in the database, never in the code.
  Empty = no links.  `?rewind=0` turns them off per embed; Next Shows
  never links.
- Link `<a class="np-list-listen" target="_top" href="<page>#e=<id>">`,
  text from cc_pref `widget_shows_rewind_label`, empty =
  `_('Listen again')`.  `_top` because the iframe sits inside the player
  page's own site; with `sandbox` the page must allow
  `allow-top-navigation-by-user-activation`.  Rows without a link get a
  hidden placeholder of the same width (`.np-list-listen-none`,
  `aria-hidden`), so the times stay in one column.  The script accepts
  only `http(s)://` links from the JSON.
- Settings -> Widgets -> Next/Latest Shows: **Catch-up page
  (RASTAREWIND)** (validated, refused with a message) and **Catch-up link
  text**.

**Rollout (both).**  PHP/JS/CSS live at once; the new texts need the
Apache restart for the `.mo`.  Nothing changes until the operator switches
the repeats on and enters the catch-up page.  No migration (cc_pref).

**Risk.**  Low.  Repeats: off by default; the CTE is bounded.  Links: a
wrong address only produces dead links (the setting is the operator's);
the range is computed from what RASTATIME delivered, so a link can only
point to an episode RASTAREWIND has - unless RASTAREWIND removed it early.

**Checks.**  CLI probe `C:/Temp/optd/widget_shows_probe.php` (every write
rolled back, cc_pref unchanged afterwards): repeat rows only with the
setting or `?repeats=1`, own label, `?repeats=0` wins, Latest never;
JSON with `repeat`, no id; delivered range, links only with an address,
every linked episode in the range, `?rewind=0`, export off -> no range and
no links, placeholders; URL normalisation (javascript:, ftp:, spaces,
quotes refused; fragment removed); settings page in German, bad address
refused, save and reload.  Built-in browser: repeat label on Next Shows;
the refresh path (`rebuildList`) with patched JSON - links with `_top`,
a `javascript:` link dropped, placeholders hidden, times aligned.

### 23.176 Latest Shows: only the episodes RASTAREWIND holds (2026-12-18)

**Why.**  Operator request 2026-12-18: Latest Shows should optionally list
only past episodes that can still be played in RASTAREWIND.  Go with "normal
list" as the fallback.

**Design.**
- Same test as the catch-up links (§23.175), moved into the query: with the
  mode on, the `latest` query gets `si.starts >= from AND si.ends <= until`
  of `RewindExport::deliveredRange()`, so `limit` counts only playable
  episodes and the running one drops out.
- Switch: cc_pref `widget_shows_rewind_only` (default off).  `?rewind=`
  now takes `0` (no links), `1` (links, whole list - also overrides the
  setting), `only`; absent = the settings.  The refresh URL keeps it.
- Empty text: cc_pref `widget_shows_no_rewind_label` (whitespace collapsed,
  at most 80 characters), empty = `_('Nothing to listen again right now')`;
  "No past shows" would be wrong here.  Server side only (view and JSON
  `labels.noLatestShows`), no script change.
- Fallback (operator's choice): the mode applies only with a catch-up page
  and a range whose `until` is current - `deliveredRange()` now returns
  `current` = `delivered_until` at most `RANGE_CURRENT_SECONDS` (2 h)
  behind now.  In normal running it lags about an hour (a 60-minute part
  is sent after it ended).  Much more means an outage, or a backfill after
  the window was raised: the worker then reports the start of the oldest
  hour still due (§23.161), which would shrink the range to nothing.  In
  those cases the normal list is shown, with links only where they hold.
- Settings -> Widgets -> Next/Latest Shows: checkbox **Only episodes
  playable in RASTAREWIND (Latest Shows)** and **Text when nothing can be
  heard again**.

**Rollout.**  PHP live at once, texts after the Apache restart (`.mo`).
Nothing changes until the switch or `?rewind=only` is used.  No migration.

**Risk.**  Low.  Shows aired less often than the window is long show the
empty text most of the time (2026-12-18, window 7 days: 111 of 405 shows of
the last 90 days have a playable episode; with 28 days 211).  A newly ended
episode appears only once its last hour is delivered.

**Checks.**  `C:/Temp/optd/widget_shows_probe.php` (rolled back, 72 checks):
a show with exactly one playable episode - 5 rows / 1 link normally, 1 row
with `?rewind=only` and with the setting, `?rewind=1` and `?rewind=0` the
whole list; a daily show lists its 8 playable episodes; a show without any
gets the own empty text (also in JSON), `?rewind=1` the normal text; no
catch-up page or export off -> the normal list; a report 3 h old is not
current; settings page fields, German labels, save.  HTTP: the Latest Shows
widget of a weekly show 5 rows/2 links, `?rewind=only` 2/2, `?rewind=0`
5/0, refresh URL keeps `rewind=only`.

### 23.177 Next / Latest Shows: own heading and number of episodes (2026-12-18)

**Why.**  Operator request 2026-12-18: an own heading inside the widget (in
its font, size and colour; so far only a HTML heading on the website page,
styled by the website template) - optional; Go for variant 3 (setting plus
URL parameter) with the placeholder `{show}`.  Same day: the number of
episodes of Next Shows as a setting (so far only `?limit=`).

**Design.**
- Heading: cc_pref `widget_shows_next_heading` / `widget_shows_latest_heading`
  (whitespace collapsed, at most 60 characters), '' = the show name as before.
  `?heading=` per embed (same normalisation; arrays ignored) wins over the
  setting; `{show}` is replaced by the show name, so `heading={show}` gives
  the plain name although a text is set.  Without a show (unknown id) the
  heading stays the empty text.  The existing switch (`widget_shows_show_title`,
  `?title=0|1`) still decides whether the heading row exists; its label is now
  **Show a heading**.
- The server resolves the text (`EmbedController::_showsHeading()`): view
  (`data-label-heading`, title row) and JSON `labels.heading`; the script
  paints `labels.heading || show.name`, so a changed setting reaches an open
  widget with its next refresh.  The refresh URL keeps `?heading=`.  Plain
  text only (`htmlspecialchars` / `textContent`).
- Number of episodes: cc_pref `widget_shows_next_limit` / `widget_shows_latest_limit`
  (1..20; blank, 0 or text = the old defaults 4 / 3).  `?limit=` still wins.
  The refresh URL carries `limit` only when the embed sets it, so the JSON
  refresh follows a changed setting.
- Settings -> Widgets -> Next/Latest Shows: **Number of episodes (Next / Latest
  Shows)** after the empty texts, **Heading text (Next / Latest Shows)** after
  **Show a heading**; the parameter list names `heading=Text`.

**Rollout.**  PHP and script live at once, texts after the Apache restart
(`.mo`).  Nothing changes until a field is filled (defaults 4 / 3, blank
heading = the show name).  No migration.

**Risk.**  Low.  A text applies to every show page; `?heading=` covers the
exceptions.  A heading needs **Show a heading** (or `?title=1`) - on a station
that switched it off the text alone shows nothing.

**Checks.**  `C:/Temp/optd/widget_heading_probe.php` (rolled back, 38 checks):
limit clamping, defaults 4/3 rows and the show name, settings 2/6 rows and
headings with `{show}`, `?limit=` / `?heading=` override, `heading={show}`,
escaping, array parameters, 60-character cut, `?title=0`, unknown show, JSON
`labels.heading` and limit, settings page fields with German labels and
defaults, POST (blank = default).  HTTP: next-shows 4 rows, `limit=2&heading=`
2 rows with the text, JSON `labels.heading`.  Browser: the heading stays after
the refresh, refresh URL without `limit`, no console error.

### 23.178 Deleting a show recording keeps its episode (2026-12-20)

**Why.**  Operator report 2026-12-20: three past episodes vanished from the
calendar right after a show was edited.  The edit was not the cause (it only
stored the next episode as the start date).  Minutes before and after it, the
library copies of the three recordings had been deleted.  The link from an
episode to its library recording (`cc_show_instances.file_id`, set by Copy
Show Recordings into Library, §23.66) carried the LibreTime rule
`cc_recorded_file_fkey ... ON DELETE CASCADE`: deleting the recording deleted
the episode, with its `cc_schedule` rows and, by the next cascades, its
sections (`cc_episode_region`), archiving rows (`cc_cba_upload`) and episode
data (`cc_episode`).  The broadcast log kept its rows with `instance_id` NULL.
A scan of those orphaned history rows found four more aired episodes of one
show lost the same way on 2026-12-14 (seven in all since November).  Go for
variant A (database rule); the lost episodes are not restored (operator's
choice).

**Design.**
- Legacy migration 0096: drop `cc_recorded_file_fkey` (IF EXISTS) and add it
  again with ON DELETE SET NULL.  Every way of deleting a file (library single
  and bulk delete, API, any task) now only clears the link; the episode stays
  in the calendar and the history, like an episode recorded with the import
  switched off.
- `schema.sql` (fresh installs), Propel `schema.xml` and both table maps carry
  the same rule; Propel itself relies on the database here (no emulated
  cascade), so nothing is regenerated.  The Django field stays DO_NOTHING with
  a comment (the database decides; no model drift).
- No re-import: the recording import runs once, on the playout's
  `recording-finished` report; a deleted library copy does not come back.
  Repeats built from a recording keep their own delete lock (§23.67); the
  deletion of originals after the copy (§23.150) still requires a library
  copy and therefore keeps an original whose copy was deleted.

**Rollout.**  Run the migration (`manage.py migrate legacy`, schema 96) with a
fresh backup and outside a show boundary; `lock_timeout` 5 s - if the table is
busy, run it again.  No restart.

**Risk.**  Low.  Code that reads `file_id` already handles NULL (episodes
recorded without the import, older episodes).

**Checks.**  `C:/Temp/optd/recording_fk_probe.php` (one rolled-back
transaction, 15 checks): with today's rule deleting a recording deletes its
episode (the report reproduced); after the UP SQL of 0096 (run twice) the
rule is SET NULL, two episodes stay with `file_id` NULL and keep their
scheduled and history rows, Propel loads them; after the rollback the rule
and the links are as before.  Migration graph tests (33) pass.  Migration run
by the operator on 2026-12-20 (schema 96, rule SET NULL, probe again all OK).
TEST_PLAN A2.49 accepted by the operator on 2026-12-20: the episode of the
deleted recording kept its scheduled and history rows, `file_id` NULL.

### 23.179 Calendar: past episodes judged by the broadcast log (2026-12-20)

**Why.**  Operator 2026-12-20 (acceptance of §23.178): after a track was
deleted from the library, the past episode that had aired it showed the red
"Show is empty" mark.  `cc_schedule.file_id ... ON DELETE CASCADE` removes the
file's rows from every episode, past ones included, while the broadcast log
keeps its row (migration 0065).  The mark is a planning warning and was wrong
there.  Go for variant B (judge by the broadcast log) over A (never mark past
episodes): an ended episode that aired nothing at all keeps the mark.

**Design.**
- `Application_Model_ShowInstance::getAiredEndedInstances($start, $end)`:
  episodes overlapping the window that have ended (`ends <= now`) and have at
  least one `cc_playout_history` row.  The history index is on `starts`, so the
  rows are bounded by the window widened by two days (an episode's rows lie
  inside it); 2-3 ms for a six-week view.
- `Application_Model_Show::getFullCalendarEvents()`: for those episodes
  `show_empty = 0` and `show_partial_filled = false`; everything else (future
  and running episodes, ended ones without history, the overbooked mark) is
  unchanged.  No script change: `schedule-fc6.js` draws no mark then.
- The cascade itself stays: deleting a track must take it out of future
  episodes.

**Rollout.**  PHP, live at once (OPcache off).  No migration, no restart.

**Risk.**  Low.  An ended episode whose content was replaced by fallback music
(nothing scheduled, but the fallback was logged) shows no mark; that is what
aired.

**Checks.**  `C:/Temp/optd/past_icon_probe.php` (read only, 8 checks): the
reported episode (no rows, history kept) is neither empty nor partially
filled; an ended episode that aired nothing is still empty; in a past week all
193 aired episodes carry no mark; in the next three days "empty" matches
"no rows" for all 86 episodes.  Live: the operator's open calendar fetched
`/Schedule/event-feed` with 200 after the change, no error in the log.  TEST_PLAN
A2.50, accepted by the operator on 2026-12-20 (no mark on the reported episode).

### 23.180 Show types: "Category required" per type (2026-12-20)

**Why.**  Operator request 2026-12-20: Category is a required field of the
show form (Settings -> General -> Add/Edit Show, §23.166), but some shows
belong to no category.  Whether Category is required shall be chosen per show
type, with a checkbox under Settings -> Show Types.

**Design.**
- Migration 0097: `cc_show_types.category_required BOOLEAN NOT NULL DEFAULT
  TRUE` - every existing type keeps today's rule until it is unticked.  The
  readers check the column first (`categoryReady()`, `to_jsonb`), so code and
  migration may come in any order; before the migration every type counts as
  "required".
- The per-type flag refines the station rule, it does not replace it: only
  while "category" is among the required fields does an unticked type free its
  shows.  A show without a type follows the station rule.
- Server: `Application_Form_AddShowWhat::isValid()` drops the requirement of
  `add_show_category` for this one validation when the submitted
  `add_show_type` is a type with the flag off (`Showtype::categoryOptional()`)
  and puts it back afterwards.  New Show, Edit Show and the show import all
  validate through it; Edit Episode had relaxed the rules already.
- Form: `add_show_type` carries `data-rt-category-optional` (ids of the freed
  types); `rtSyncCategoryRequired()` in add-show.js switches the label class
  `required` / `optional` of Category on load, on a type change and after a
  template - only when the server made the field required.
- Settings -> Show Types: checkbox **Category required:** (help icon; new
  types ticked), column **Category required** Yes / No; `save()` takes
  `$categoryRequired` (null keeps it), the save action posts
  `category_required` only once the box exists.  German label as the operator
  asked: "Kategorie-Wahl erforderlich".

**Rollout.**  PHP and scripts live at once; nothing changes before the
migration (`manage.py migrate legacy`, schema 97) and before a type is
unticked.  Texts after the Apache restart (`.mo`).

**Risk.**  Low.  Unticking a type lets its shows be saved without a category;
Analytics -> Programme Minutes lists them under "no category", as before the
category existed.

**Checks.**  `C:/Temp/optd/category_required_probe.php` (one rolled-back
transaction, 24 checks): before 0097 nothing is optional; after the UP SQL
(twice) every type is required by default, one type unticked (other fields
kept, a save without the flag keeps it), the form accepts a missing category
for that type only - another type and no type are refused, a category is
accepted, the field is required again afterwards; with Category not among the
required fields nothing changes; the form attribute and the Settings panel
(checkbox, Yes / No, row data).  Browser: add-show.js and showtype.js parse;
`rtSyncCategoryRequired()` on a test form switches the asterisk with the type
and leaves a field the server did not require alone.  Migration graph tests
(33) pass; translations de/fr/es 0 gaps.  Live: migration 0097 run and Apache
restarted on 2026-12-20 (schema 97, every type ticked); TEST_PLAN A2.51
accepted by the operator the same day (four types unticked, the type saves
were answered with 200, no error in the log).

### 23.181 Catch-up export: the days ahead (2026-12-22)

**Why.**  RASTAREWIND wants to tell listeners when their favourite shows
are on air next and proposed a revision h of the interface contract
(2026-12-22).  Its receiver knows nothing past the moment the extract is
made.  Operator Go the same day for the list, the setting "Days ahead" and
an automatic fill of the calendar; an extra extract right after a change of
plan was offered and is not wanted.

**Design.**
- Extract: optional key `upcoming` = `{"end", "episodes"}` with every episode
  that starts from `window.end` (= `generated`) up to 00:00 station time of
  the day after the last of the X days; the entries are built like those of
  `episodes`, `shows` gets the shows that are only ahead (and, with the
  switch on, their pictures).  `schema_version` stays 1.  X = 0 (default):
  no key, and the extract is byte for byte what it was.
- Worker (`rewind_export.py`): `Settings.upcoming_days`, `upcoming_end()`,
  `ahead_rows_from_db()`, `with_shows_ahead()`; the run reports
  `upcoming_episodes` and `upcoming_end` in `rewind_export_state` for the
  status line.  It only reads: `ahead_until()` cuts the list at cc_pref
  `shows_populated_until` where the calendar is not filled that far, so the
  list is complete up to the end it names; nothing filled = no key.
- Calendar: repeated shows exist as dates only up to `shows_populated_until`,
  which so far moved when somebody opened a later day.  `CalendarFillTask`
  (TaskManager, driven by the playout's legacy API calls every two minutes)
  calls the same function as the calendar
  (`createAndFillShowInstancesPastPopulatedUntilDate`) when the end of the
  days ahead lies beyond it, and goes a week further
  (`RewindExport::FILL_RESERVE_DAYS`), so it has work about once a week.
  Chosen over a call from the worker into the web interface (a new
  dependency between two services) and over filling on a change of plan only
  (a quiet week would let the list thin out).
- Settings -> Local Machine -> Catch-up Export: field **Days ahead** (0-60).
  No migration, playout and Liquidsoap unchanged.

**What the other side has to know** (contract sections 15.3, 15.7): "Edit
Episode" and a changed repeat rule replace a planned episode by a new row,
so its id is only fixed once it is on air; one programme name can belong to
several shows (one per slot); a repeat is a show of its own.

**Rollout.**  PHP live at once, texts after the Apache restart (`.mo`), the
list after the restart of RASTATIME-WORKER and once "Days ahead" is above 0.
Either side can go first.  Way back: 0.

**Risk.**  Low.  The only write is the calendar fill, by the function the
calendar has always used, in its own SERIALIZABLE transaction.

**Checks.**  `pytest tests/unit/worker/test_rewind_export.py` (limits, clock
change, cut at the end of the calendar, one list only, shows and pictures of
shows that are only ahead, switched off again).  Read-only against the
station database (`C:/Temp/optd/rewind_upcoming_probe.py`): with 0 identical
to the old extract (3.28 MB), with 30 days 846 episodes and 49 more shows
(3.42 MB), query 4 ms, every one of the 31 days covered.
`C:/Temp/optd/rewind_upcoming_probe.php` (32 checks, rolled back): settings,
page and status line, the task is found, has nothing to do on a calendar
filled until 2028, fills a short one, makes no date twice; a fill of 31 days
beyond the calendar made 890 episodes in 0.5 s.  Translations de/fr/es 0
gaps.  TEST_PLAN A2.52.  Live since 2026-12-22: WORKER and Apache restarted,
"Days ahead" = 28; the first extract with the list went out at 12:03 right
after the piece 11:30, with 786 planned episodes until 2027-01-20 00:00 (the
number the database gives) and the one picture of a show that is only ahead.
TEST_PLAN A2.52 accepted by the operator the same day.

### 23.182 Catch-up export: the type of a show (2026-12-23)

**Why.**  Operator request 2026-12-23: the show types (§23.120) go to
RASTAREWIND as well.  The player lists the shows there is something to
listen to of, and a station wants to keep some kinds out of that list,
repeats above all.  The RASTAREWIND side proposed a revision i of the
interface contract for it the same day.

**Design.**
- Extract: `shows[].type` = `{"code", "name"}` or null, for every show the
  extract lists - the shows of the window and those that are only ahead
  (§23.181), both of which come from `_shows_of()`.  `schema_version` stays
  1.  Without the new key the extract is byte for byte what it was.
- Worker (`rewind_export.py`): `_shows_of()` joins `cc_show_types`;
  `show_type()` makes one line of each word, without control characters
  and at most 64 characters (what the import could let through, the
  contract forbids).
- No switch: a type is a word of the programme and names no person, and
  the receiver decides what it does with it (it keeps the type, the page of
  the player does not get it).  The station's own widgets do not show the
  type.  No migration and no change in the web interface, playout or
  Liquidsoap.
- Not sent: "counts as repeat" (the proposal does not ask for it), and
  nothing per episode - the studio keeps one type per show.

**What the other side has to know** (contract section 16.3): the code stays
when the label is changed, but the page Show Types lets a station change
the code as well; the manual says so.

**Rollout.**  With the restart of RASTATIME-WORKER, in the first extract
after it.  Either side can go first.  Way back: revert and restart.

**Risk.**  Low: one joined table in a read-only query, one additive key.

**Checks.**  `pytest tests/unit/worker/test_rewind_export.py` (both words,
one alone, none, control characters, length; shows of the window and ahead,
two of the same name).  Read-only against the station database
(`C:/Temp/optd/rewind_show_type_probe.py`): without the key identical to the
old extract; all 256 shows carry the type of the database, 56 of them only
ahead; 16 KB more in 3.9 MB, query 1.4 ms.  TEST_PLAN A2.53.  Live since
2026-12-23: WORKER restarted 13:21, the first extract with the types went
out at 13:33 after the piece 13:00.

### 23.183 Edit Show: changes apply from the edited episode on (2026-12-29)

**Why.**  Finding 2026-12-29: a show that repeats every 2 weeks was to run
longer from a later episode on.  The dialog filled in the next episode
(§23.158); with the longer time the save was refused for an overlap on
that date.  With the start date set by hand to the later episode the save
went through - and deleted the upcoming episode before it and created the
26 later ones anew.  Inherited meaning of the field: the start date is the
beginning of the series, a later date means "the series begins later"
(`deleteAllInstances` for 2-/3-/4-weekly and monthly, CC-2351;
`deleteInstancesBeforeDate` for weekly).  Operator's rule: a change of a
repeating show concerns the episodes from the edited one on, never those
before it.  Of three options (A "from this date on" in the same show, B
split the series into two shows, C only a confirmation) the operator chose
A - one show id stays, which statistics, archiving, the catch-up export,
repeat references and logins hang on.

**Rules.**
1. Edit Show opened from the calendar fills in the date of the clicked
   episode, with the series' times, and a hint line under the start date.
2. When / Repeats unchanged: exactly the path of before - no episode is
   touched, the stored series start does not wander to the clicked date.
3. When / Repeats changed: applies from the start date of the form on.
   Upcoming episodes before it are neither deleted nor moved nor part of
   the overlap check.  From the date on: updated in place when the rhythm
   stays; rebuilt from the date on only for another repeat type or weekday
   or a date off the rhythm (deleted episodes stay deleted, §23.156).
4. The episodes left standing stay episodes of the show (show values apply)
   and later edits of the series do not reach them: every delete and the
   shift of scheduled content is bounded "from the date on".  Singly via
   Edit Episode / Delete Episode.

**Design** (`frontend/legacy`, no migration, no service besides Apache).
- `ShowFormService::populateFormWhen`: for a repeating show whose start
  fields are not locked, `ShowService::clickedEpisodeForForm()` replaces
  the legacy date when the clicked episode is later; the hint is the
  description of `add_show_start_date`, printed by `add-show-when.phtml`
  (`#add_show_start_date-hint`, one msgid, de/fr/es).
- `clickedEpisodeForForm()` accepts an episode only when it is an upcoming
  live episode of the series: slot (`COALESCE(delayed_start_from, starts)`)
  at the series time, local date not before the stored `first_show`, no own
  `cc_show_days` row (`repeat_type -1`) on that date.  Else the dialog shows
  what it showed before (§23.158).
- `ScheduleController::editShowAction` calls
  `ShowService::normalizeEditStart()` before the validation: when the form
  equals what the dialog filled in for the clicked episode (`whenUnchanged`:
  repeats flag, date, time, time zone, repeat type, length, weekdays or
  month mask, end), the start date goes back to the series' dialog date
  (`seriesDialogDate`) and the one-day end date moves with it.  In doubt
  the form counts as changed.
- `ShowService::delegateInstanceCleanup`: the start date of the form is the
  bound (`$editFromDate`, in the series' time zone, local slot date
  `LOCAL_SLOT_DATE_SQL`) of `deleteAllInstances`,
  `deleteRemovedShowDayInstances`, `deleteExcludedMonthInstances` and
  `rememberDeletedEpisodes`.  The CC-2351 rebuild (2-/3-/4-weekly, monthly
  with a new start date) happens only when no episode of the series lies on
  that date (`hasSeriesEpisodeOn`, also used by `editRebuildsEpisodes` for
  the overlap check).  `deleteInstancesBeforeDate` is gone; the save logs
  how many upcoming episodes stay before the date.
- `storeInstanceIds` leaves the episodes before the date out, so
  `adjustSchedule` does not shift their scheduled content.
- The overlap check needed no change: it has always started at the start
  date of the form.

**Not part of it.**  Dragging and resizing in the calendar (one episode, as
before).  Switching Repeats on or off (`deleteAllRepeatInstances`, the whole
show, as before).  A bound in the other direction ("only until") is the end
date of the series, as before.

**Rollout.**  PHP live with the files; the Apache restart only loads the
translations of the hint.  Way back: revert (tag `live-2026-12-29`).

**Risk.**  Medium - the save path of every show edit.  Bounded by: the
bound equals the old behaviour whenever nothing upcoming lies before the
start date (the usual case: dialog opened from the next episode); an
unchanged When part is taken out before any of it runs.

**Checks.**  `php C:/Temp/optd/edit_from_probe.php` (134 checks, every case
rolled back, against the station database: weekly on one and on several
weekdays, 2-weekly with the series start in the past and in the future,
monthly; shorter / later start from the third upcoming episode - episodes
before untouched, ids from the date on kept; unchanged save from the fourth
episode - nothing changes, series start stays; second change of the series
leaves the earlier episodes alone; other week, other weekday, weekly to
2-weekly from a date with deleted episodes on both sides; month boxes
unticked from a date; another show
overlapping an earlier episode does not block the edit from a later one),
`edit_from_rows_probe.php` (scheduled rows move only from the date on),
`edit_from_ctrl_probe.php` (dialog and save through the real controller
actions, English and German hint), `monthly_rebuild_probe.php` (89, as
before).  `i18n_check.py` de/fr/es 0.  TEST_PLAN A2.54.

### 23.184 The start mark in the error logs (2026-12-29)

**Why.**  NSSM appends what a service writes to stderr to
`logs/<service>-stderr.log` and cuts the file at 10 MB (since
2026-09-18).  What lands there has no date: the traceback of an uncaught
exception, the "--- Logging error ---" block of the logging module,
warnings of libraries (the schema generator of the API).  The error log of
the API grows by about 0.3 MB a month - the 10 MB are years away - so the
end of the file showed old database errors when the services were
restarted for release 1.22.0, and they read like a failed restart.  PostgreSQL's own log of the day settled it.  The size is no
problem; the missing date is.

**Options.**  A: mark every start in the file.  B: let the log janitor ask
NSSM for a rotation once a month (slices go to the archive as before; whether
NSSM 2.24 rotates on demand below the size limit is not probed).  C: leave
it.  Emptying on a schedule without an archive was ruled out: it removes
the lines one needs after a crash.  The operator chose A; B stays an idea
(BACKLOG).

**Design.**  `rastatime_shared.startup.write_start_mark(service)` writes one
flushed ASCII line to stderr:

```
=== RASTATIME-API started 2026-12-29 19:11:12 +0100 (pid 4711, version 1.22.0) ===
```

Local time with its UTC offset, process id, version of the shared package
(all packages carry the release version).  It never raises - a service must
not fail to start because of its error log.  Called first thing in the four
entry points: `rastatime_api.waitress_serve.serve`, `rastatime_playout.
__main__.main`, `rastatime_worker.__main__.main` (the worker runs from the
source tree; a missing shared package is tolerated), `rastatime_analyzer.
main.cli` (the analyzer's own lines go to stderr with a time; tracebacks
and library warnings beside them do not).  Apache, Liquidsoap and Icecast
are not ours to mark; their logs carry dates.

**Not changed.**  The rotation (NSSM at 10 MB, log janitor 03:50), the
content of the logs, the stdout logs.

**Rollout.**  With the next restart of each service; no migration, no
setting.  A file without a mark is from before that restart.

**Risk.**  Low - one write to stderr before anything else, guarded.

**Checks.**  `backend/shared/tests/startup_test.py` (format, local time,
ASCII, one flushed line, a stream that cannot be written, no stderr),
`tests/unit/test_service_start_mark.py` (the four entry points call it
before their first log line; the operator guide shows the line).
TEST_PLAN A2.55.  Operator docs: RESTART_ORDER.md section 9,
CRASH_RECOVERY.md.
