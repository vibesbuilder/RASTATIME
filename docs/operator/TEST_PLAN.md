# TEST_PLAN.md — RASTATIME Acceptance Checklist, Recurring Checks, Rehearsal Tools

**Status:** Accepted (BACKLOG point 14, operator go 2026-10-06)
**Date:** 2026-10-06
**Scope:** the production machine (192.168.1.64, `https://radio.example.org`)

Three parts: **A** the acceptance checklist to run after any larger change
(and once before the first "real" broadcast day), **B** the recurring
checks that keep the station honest, **C** the rehearsal tools with their
calls.  Every row names the expected result and where to look; a check that
only reads logs or status pages can be done from the machine, "operator"
means ears, hands or an external device are needed.

Rules while testing (live-operation rules, BACKLOG 17b): rehearse on **temporary
instances** of a test show (e.g. show 534 "testautoloading"), never on a
real one; tag before a live change (`git tag live-YYYY-MM-DD`); migrations
only with a fresh backup (03:30 run) and outside show boundaries.

---

## A. Acceptance checklist

### A1 Services and boot

| # | Check | How | Expected |
|---|---|---|---|
| A1.1 | All services running | `Get-Service RASTATIME-*, postgresql-x64-17, RabbitMQ` | 10 × Running, start type Automatic |
| A1.2 | Boot without hands | restart in a quiet window, do not touch the keyboard (WINDOWS_24_7 §7) | `studio` signed in automatically, all services Running within ~2 min, Tascam resolved **by name** in `playout-stdout.log` ("rendered by name"), preflight "no warnings active" |
| A1.3 | Playout health gate | `playout-stdout.log` after a start | `Health gate: API healthy`, `Liquidsoap config ... up-to-date` or a rendered + restarted Liquidsoap, telnet connected |
| A1.4 | Internal URL | `playout-stdout.log` | `Legacy v1 API client base URL: http://127.0.0.1`, `DJ logins are checked ... http://127.0.0.1` |
| A1.5 | Loopback binds | `netstat -an` listeners | 5432, 5672, 8765, 1234, 8770 only on 127.0.0.1 / ::1; 80, 443, 8000, 8001 on 0.0.0.0 |

### A2 Schedule and playout

| # | Check | How | Expected |
|---|---|---|---|
| A2.1 | Show starts on time | a file show at a full minute; `grep "PLAY " playout-stdout.log` | first PLAY within 0.1 s of the row start |
| A2.2 | Track crossfade | two music tracks; `crossfade_rehearsal.py` or ears | overlap = house crossfade (3 s), no gap, no cut; jingles (`No Fade`) butt to butt |
| A2.3 | Show boundary | file show → next show; log `show/old` | successor takes over at the boundary (`takes over from ... predecessor has 0.0 s left`), no silence |
| A2.4 | Autoloading fill | `ap_fill_test.php --live 534 "<local start>" 10` | intro → outro → playlist, "free at the end" ≤ 4 s, never overbooked, instance deleted afterwards |
| A2.5 | Show move keeps layout | `move_probe.php 534 "<local start>" 10 600` | 0 mismatches, round trip identical |
| A2.6 | Webstream slot | a show with a webstream row | `PLAY (web stream)` at the row start, `bus_show` set, released at the slot end, ICY title on the mount (`watch_window.py`) |
| A2.7 | Line-In slot | a show with a Line-In row, signal at the Tascam | audible within 2 s of the start (0.15 s when pre-warmed), `/linein-capture` mounted, released at the end |
| A2.8 | Cue points | Library → Cue Points on a jingle; `cue_dryrun.php` | cue-out ≤ length, future rows follow the change |
| A2.9 | Loudness | a quiet and a loud track back to back | both at −23 LUFS ± 1 on the stream (Stereo Tool meter or ears) |
| A2.10 | Planned Liquidsoap restart | wait for the window or set `RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS`; log | restart "in a quiet moment / at a track boundary", catch-up seek, listeners stay on the standby mounts |
| A2.11 | Remaining time in the show builder | `remaining_probe.php --live 534 "<local start>" 60 music:12,jingle,music:12,jingle,music:12,jingle,remaining` | "free at the end" within ~1 s, each 12-minute block 720 s on air (station IDs at 12:00 / 24:xx / 36:xx), `time_filled` = the laid-out length, `getSecondsRemaining()` = the footer's free time, never overbooked |
| A2.12 | Short track before a long one (same start second) | `C:/Temp/optd/same_second_probe/probe.py new inverted` / `new natural` / `new lost` (temporary Liquidsoap, telnet 1297) | no silence in both timer orders (`starting it first`, `already plays ... skipped`); a lost row is caught up at its offset (`nothing follows ... catching it up now`) |
| A2.13 | Cue points of downloaded podcast episodes | download an episode of a podcast whose default track type analyses cue points; read-only comparison `C:/Temp/optd/podcast_cues/parity_check.py` | the new row has cue in / cue out from the audio (API log `podcast episode N: cue points ...`); the comparison shows 0 differences to the analyzer's rule |
| A2.14 | Device buffer of the local output (PortAudio underflow) | `C:/Temp/optd/crash_pa/gc_probe.py ELEMENTS default` and `... 1.0` on a temporary Liquidsoap (Realtek MME, silence, forced GC stalls); after the PLAYOUT restart read the rendered `rastatime.liq` and the playout start log | `default` dies at a stall of about 0.2 s with `Output underflowed`, `1.0` rides out stalls up to about 1 s; the live `output.portaudio` has `latency=1.0`, the start log says `device buffer 1.0 s`, the Tascam session is on the Tascam and no `Switch to safe_blank` / `Buffer emptied` follows the start |
| A2.15 | Settings forms save only when complete (Auto DJ, General) | `php C:/Temp/optd/form_guard/autodj_probe.php`, `general_probe.php` and `logo_cache_probe.php` (the accepted Auto DJ save runs in a rolled-back transaction, log lines go to a scratch file); in the browser open Settings -> Auto DJ, wait until it has loaded, Save | both forms end with `form_complete`; a cut-off post is refused ("Not saved: the page had not finished loading ...") and changes nothing; a complete post from a page without some fields keeps their values; every Auto DJ save writes `Auto DJ settings saved: ...` to legacy.log; the logo preview loads from `preference/auto-dj-logo`, a second page view does not fetch it again (or gets 304) |
| A2.16 | Cue points at the on-air level (long fade-outs) | `php frontend/legacy/scripts/cue_levels_check.php` and `pytest backend/shared/tests/cue_levels_test.py` (shared cases); read-only probes `php C:/Temp/optd/fade_count/php_probe.php <ids>` and `python C:/Temp/optd/fade_count/twin_check.py <id:gain:in:out>`; `cue_redetect_all.php --dry-run --all --limit 50`; in the library select a track with a long fade-out, Cue Points | both twins pass every case and give the same cue points on the same file; a fade-out quieter than -50 dB on air for more than 4 s ends 1 s after its last louder 100 ms window, a fade-in starts 0.5 s before its first; a tail over 30 s / head over 15 s is left alone (`tail-over-cap`); hand-set cue points get the flag `manual` in the dry run and stay; legacy.log names the silence detection's values, the rule's note and the gain |
| A2.17 | Planned restart: slow stop and connected DJ | `pytest backend/playout/tests/test_liquidsoap_service.py backend/playout/tests/test_restart_waits_for_dj.py`; read-only probe `C:/Temp/optd/restart_gap/run_probe.py st 3` (temporary Liquidsoap, stopped like NSSM); live: the next planned restart in `playout-stdout.log` | no restart while a DJ is connected (`waits: a DJ is connected` once, the restart after the disconnect); after `nssm restart` gives up on SERVICE_STOP_PENDING: `stopped ... after nssm gave up on the stop - starting it` and `started after the slow stop` within a few seconds, no 30-s wait |
| A2.18 | Warning: DJ login rejected again and again | `pytest backend/playout/tests/test_dj_login_rejections.py`; live: the next encoder that keeps dialling in for 15 min (`preflight: Show login '...' rejected ...` in `playout-stdout.log`) | banner *Show login '...' rejected N times in M min since HH:MM (reason)* within 15-30 min, no address in banner, mail or Telegram; it clears within 15 min after the last rejection; runs under 15 min or under 100 attempts stay silent |
| A2.19 | Show values after the show ended (Category, Own production, Hosts) | `php C:/Temp/optd/show_values_probe.php <show id> <host user id>` (writes rolled back); in the browser right-click an episode that has ended → Extras | as admin / PM: Extras offers Teasers, Archive Online, People Involved and Category; Category saves the show's category (suggestions as in Edit Show); People Involved shows *The show (all episodes)* with Own production, Host names, Hosts involved above the guests and saves them, with names Hosts involved shows their number; as host: Extras offers Archive Online and People Involved, the values of the show are read-only, the guests can be saved; Programme Minutes / People Involved show the new values |
| A2.20 | External mount points in the listener statistics | `pytest backend/playout/tests/history/external_stats_test.py`; `php C:/Temp/optd/external_mounts_probe.php <host user id>` (writes rolled back); Analytics -> Listener Stats as admin: enter the external listen addresses and the user agents, Save; after the PLAYOUT restart wait 2-4 min | the status box shows *External: server/mount: OK*; the chart gets one line per external mount and a line Total; `playout-stdout.log` names the left-out connections (`listener stats: /mount - N connection(s) not counted (...)`) and the local line drops by that number; a host sees no box and gets 403 on a save; a wrong address is refused with its number |
| A2.21 | Show and DJ in the dead-air alert | `pytest backend/playout/tests/test_dead_air_context.py`; live: the next dead-air alert (or the alerts test button for the channels) | the alert reads `No audio on the broadcast bus for N s. Show on air: Name (HH:MM-HH:MM).` (or `No show in the calendar.`), with a connected DJ also `Show DJ 'login' connected.`; the all-clear repeats the same sentences after `Audio is back (after N s).` |
| A2.22 | Duplicate webstreams and line inputs | `php C:/Temp/optd/duplicate_probe.php <host user id>` (webstream copy rolled back); in the library as admin: right-click a webstream and a line input -> Duplicate | *Copy of ...* appears with every setting of the original (webstream: address, length, gain, buffer; line input: device, channels, gain, length); a host sees Duplicate only on their own playlists, smart blocks and webstreams, never on line inputs |
| A2.23 | A repeated wrong DJ password counts once; DJ-password firewall block 1 h | `pytest backend/playout/tests/test_dj_auth_repeat.py`; dry run of `infra\scripts\rt-firewall-watch.ps1 -DryRun -Now ... -PlayoutLog <file> -HttpLogs <file> -LogFile <file>` on synthetic lines; live: an encoder with a wrong password from outside the studio network (not on the allow list) | `playout-stdout.log` shows one `rejected (bad password)` and then `rejected (bad password, repeated - not counted)` for the retries, no brake; five different wrong passwords are still braked; a watcher block for DJ passwords carries `until=` one hour ahead, scanner blocks 24 hours |
| A2.24 | Duplicate a smart block with its tracks | `php C:/Temp/optd/block_dup_probe.php` (everything in one rolled-back transaction: a dynamic block with its preview, the same block made static with its own cue / fades / crossfade offset); in the library as admin: right-click a static smart block -> Duplicate | *Copy of ...* holds the same tracks in the same order with the same cue points, fades and length; a dynamic block's copy shows the same preview and criteria |
| A2.25 | Sections (cba.media regions) of an episode; hosts archive | `pytest tests/unit/worker/test_archive_regions.py`; `php C:/Temp/optd/regions_probe.php` (the 0091 SQL rolled back at once, the rest in one rolled-back transaction); after migration 0091 and restarting API + WORKER: calendar -> past episode with a recording -> Extras -> Archive Online as admin and as a host of the show | The block *Sections* shows a player of the recording; *Fill from the broadcast log* lists the music titles (live / line-in parts get none), *Save* keeps them, the line says they go along; an overlap or a missing licence is refused with the section number; after the upload the archive block says *Sent with n section(s)* and the post on cba.media shows the chapters; a host can start the upload, the file search lists only their own files |
| A2.27 | Catch-up export to RASTAREWIND (SFTP) | `pytest tests/unit/worker/test_rewind_export.py` (incl. end to end with `sftp.exe` and the fake server); `php C:/Temp/optd/rewind_key_probe.php <scratch dir>`, `php C:/Temp/optd/rewind_ui_probe.php` (rolled back), `python -I C:/Temp/optd/rewind_probe.py` (read-only); after migration 0092 and restarting WORKER + Apache: Settings -> Local Machine -> *Catch-up Export* -> *Create key pair*, give the public key to RASTAREWIND, enter server, port, user, inbox and host key fingerprint from RASTAREWIND, window 7, *Enable*, Save | `icacls C:\rastatime\config\rewind\id_ed25519` lists only SYSTEM and Administrators; about five minutes after the next full hour (four to six at 192 kbps) the line under *Enable* names the last hour delivered and when the data extract was sent - not before that hour (§23.162); on the server `<inbox>/<day>/` holds audio, `.meta.json` and `.cues.json` without `.part` leftovers, `rastatime-export.json` at the top; a wrong fingerprint stops the export with the offered fingerprints in the line; `logs\worker-stdout.log` has `delivered <hour>` lines; the first run sends the window still in the 24/7 folder, oldest first |
| A2.26 | Copy the 24/7 hours; delete the original after a verified copy | `pytest backend/api/rastatime_api/storage/tests/test_recording_copy.py`; `php C:/Temp/optd/recording_copy_ui_probe.php` (save actions in a rolled-back transaction); then Settings -> Local Machine -> 24/7 Recording -> *Copy finished hours to* = a test folder, Save, wait two finished hours; afterwards (optionally) *Delete the original after the copy* on a test folder pair only | Within about two minutes after each hour the audio and its `.cues.json` appear in `<target>\<YYYY-MM-DD>\`, the line under the field names the last copied file, `logs\recording-copy.log` has `24/7: copied ...` lines; the running hour is never copied; with deletion on, an original goes only ten minutes after its hour and only after a verified copy, the line counts deleted and kept originals; a show recording without its library copy stays |
| A2.28 | Sections in step with the broadcast log (P3 B) | `pytest tests/unit/worker/test_archive_regions.py`; `python -I C:/Temp/optd/p3b_probe.py` and `php C:/Temp/optd/p3b_probe.php` (the 0093 SQL on TEMP copies, writes rolled back); after migration 0093 and restarting API at once, then WORKER + Apache: calendar -> a past automated episode with a recording that has not been uploaded -> Extras -> Archive Online; then Analytics -> Playout History for the same hour | The line above the list says the music sections are entries of the broadcast log; library titles show their note and locked title / creator; ✕ greys a title out (*not a chapter*), *Make it a chapter again* restores it; a corrected end time of a title of this episode is saved and shows up in Playout History; a new section of type *Music* with a title becomes a Playout History entry; a title typed into Playout History by hand shows up in the dialog after reopening, its text editable there; changing the same entry in Playout History while the dialog is open makes *Save* refuse with *changed in the meantime*; after the upload the post on cba.media has the visible titles as chapters, none overlapping |
| A2.29 | Database connections: covers, php-cgi cap, PLAYOUT threads | `pytest backend/playout/tests/test_db_threads.py`; `php C:/Temp/optd/cover_url_probe.php <checkout>`; `bash C:/Temp/optd/cover_cgi_test.sh`; after the Apache restart and the PLAYOUT restart: open Library on `/showbuilder` with 2000 rows per page, page through it; `SELECT count(*) FROM pg_stat_activity` (read-only) before, during and an hour after; `legacy.log` | Covers appear as before; the browser loads them from `cover.php?r=...&f=...&v=...&t=...` (200 or 304, no `/library/artwork`); the connection count stays far below 97 during the paging and `legacy.log` gets no "remaining connection slots" line; PLAYOUT's share no longer grows across show changes (stays around its long-lived threads); `https-access` shows no 4xx for `cover.php` |
| A2.30 | Password policy and greyed-out disabled tracks | `php C:/Temp/optd/password_policy_probe.php [de_DE]` (nothing written); after the Apache restart: Settings -> General -> Station shows *Minimum Password Length* = 12; Settings -> Users -> New user with the password `password1234`, then with a pass phrase of 12+ characters; My profile with a short password; Library with the column *Disabled* switched on | The weak password is refused with the reasons under the field (common password with digits added), the pass phrase is accepted; My profile refuses the short one; an existing user saved without touching the password keeps it; disabled tracks are faint in Library, on the dashboard and in the calendar's Schedule Tracks dialog, a selected disabled row still shows the selection colour; the *Disabled* column says *Yes (expired)*, *Yes (by hand)* or *Yes (not yet enabled)* |
| A2.31 | Deleted episodes and edits that recreate all episodes | `php C:/Temp/optd/overlap_rebuild_probe.php` (one transaction, rolled back); `php C:/Temp/optd/overlap_scan_future.php` (read only); in the browser: Edit Show of a show that repeats every 2 weeks and has an episode deleted for another show, move the start date so the deleted date stays in the pattern, Save | The save is refused: "Cannot schedule overlapping shows" and a second line with date, times and the show in the way; with a start date that keeps the deleted date in a free slot the save goes through and that episode is still deleted afterwards; `overlap_scan_future.php` reports 0 pairs |
| A2.32 | Monthly-by-weekday show saved without a new start date | `php C:/Temp/optd/monthly_rebuild_probe.php` and `php C:/Temp/optd/net_null_day_probe.php` (each case rolled back); in the browser: Edit Show of a show that repeats monthly by weekday and whose first episode lies ahead, change only the description, Save; then look at an episode deleted before and at one with scheduled content | The save goes through; the episodes keep their place and content, a deleted episode stays deleted (no new episode on that date); the probes report 0 failed |
| A2.40 | Show recording file name from blocks | `pytest backend/api/rastatime_api/tests/test_recording_name.py backend/api/rastatime_api/storage/tests/test_recording_copy.py backend/playout/tests/test_scheduler_recording.py` and `php C:/Temp/optd/recname_probe.php --api` (read only); after restarting RASTATIME-API, RASTATIME-APACHE and, in a quiet window, RASTATIME-PLAYOUT: Settings -> Local Machine -> Show Recording -> *File name*: insert a single block, a complete date and `hh12-mm AM` with the buttons, switch *Month and weekday names*, type `{xyz}`, Save; then a template you want, Save; let a recorded test episode run; finally *Default name* if you want the old name back | the preview follows every change (example and next recording); `{xyz}` shows its message and Save refuses it; the test episode's file in the day folder carries the new name (a name that exists gets " (2)"); with *Copy Show Recordings into Library* and *Delete the original after the copy* on, the original goes once its library copy exists; *Default name* gives today's name again; the probe reports all OK |
| A2.39 | "Forgot your password?" over the SMTP server of the alerts | `pytest backend/api/rastatime_api/tests/test_password_reset_mail.py` and `php C:/Temp/optd/login_lang_probe.php` (no mail goes out); after restarting RASTATIME-API and RASTATIME-APACHE: Settings -> Alerts has a server and a sender; log out, *Forgot your password?* with the e-mail address of your own account; open the link of the mail and set a new password; ask again right away; then an address that belongs to no account | the confirmation page appears and one mail arrives (signed with the station name, "valid for two days", the link opens the new-password page); the new password logs in and the link does not work a second time; asking again within 10 minutes shows the confirmation but sends no second mail; the unknown address gets the message under the field; never an HTTP 500 |
| A2.38 | Login page keeps the account's language | `php C:/Temp/optd/login_lang_probe.php` (read only); after the Apache restart: log out - the login page is in the language of the last login and the language field shows *Account language*; log in without choosing; log in with the same account in a second browser (or a private window) without choosing, then load a page in the first; log out, choose another language at login; close and reopen the browser | logging in without a choice keeps the account's language, also in the first browser after the second login; choosing a language at login switches the account; after the browser restart the login page is still in the last language; the probe reports all OK |
| A2.37 | Show form: required fields, placeholder name, boxes a show type ticks | `php C:/Temp/optd/show_rules_probe.php de_DE` and `php C:/Temp/optd/show_rules_import_probe.php de_DE` (read only); after migration 0095 and the Apache restart: Settings -> General -> *Add/Edit Show*, tick *Genre*, Save; Calendar -> New Show, leave the name and genre, Save; Edit Episode of any show, Save; Settings -> Show Types: a test type with *Ticks "Own production"* and *Ticks "Record this show"*, then New Show -> choose that type by hand; untick *Genre* again afterwards and delete the test type | New Show refuses "Untitled Show" and the empty genre with the message under each field, the labels carry an asterisk; Edit Episode saves without them; choosing the test type ticks *Own production* (host fields appear) and *Record this show* (*Rebroadcast* appears, *Link* unticked and locked); choosing another type unticks nothing; opening Edit Show of a show of that type changes no box; the type row shows *Own production, Record* under *Ticks automatically*; the probes report all OK |
| A2.36 | Catch-up export: `delivered_until` in the extract (contract revision f) | `pytest tests/unit/worker/test_rewind_export.py`; after restarting RASTATIME-WORKER wait for an hour without a cue file (one show or stream running through the whole hour, e.g. inside a long evening show) and the export run a few minutes after its end; read `delivered_until` in `cc_pref rewind_export_state` (or in the extract on the server) | the extract's `delivered_until` is the end of the last delivered hour (or the start of the hour still running), never later than `generated`; the hour without a cue file is listed at RASTAREWIND a few minutes after its end, not only after the next hour; hours with a cue file behave as before; the export status line stays OK |
| A2.35 | Analytics -> Listen Again (listening figures of RASTAREWIND, contract revision e) | `pytest tests/unit/worker/test_rewind_export.py`; `python -I C:/Temp/optd/rewind_stats_db_probe.py <stats.json>`, `php C:/Temp/optd/listen_again_probe.php <stats.json>`, `php C:/Temp/optd/rewind_stats_settings_probe.php` (all rolled back); after migration 0094 and restarting RASTATIME-WORKER + Apache: Settings -> Local Machine -> *Catch-up Export* -> tick *Statistics* (*Fetch the listening figures*), Save; after the next hourly extract open Analytics -> Listen Again, change the period | Analytics shows the entry *Listen Again* (gone again with the box off); within the next hour the line under *Enable* shows "Listening figures fetched ..."; `logs\worker-stdout.log` has `listening figures fetched (N bytes)`; the page shows the age of the figures, the totals of the period agree with the RASTAREWIND page, the shows carry their names, no sum of listeners over days; nothing appears in `<inbox>/outbox/` from the studio; with the file absent on the server the line says so in orange and the hours keep going |
| A2.34 | Catch-up export: pictures of shows and tracks (contract revision d) | `pytest tests/unit/worker/test_rewind_export.py`; `php C:/Temp/optd/rewind_pictures_settings_probe.php` (rolled back); after restarting RASTATIME-WORKER and once RASTAREWIND reports that its receiver takes pictures: Settings -> Local Machine -> *Catch-up Export* -> tick *Send show pictures and the station logo* (and, if the station decides so, *Send track covers*), Save | Within the next hour the line under *Enable* shows "Pictures in the extract: N"; on the server `<inbox>/images/` holds `<sha256>.png/.jpg` files without `.part` leftovers; `rastatime-export.json` has `station.image` and `shows[].image` (and `history[].image` with covers); `logs\worker-stdout.log` has a `pictures: N sent` line; the next hourly extract sends no picture again; the player of RASTAREWIND shows the show pictures |
| A2.33 | Edit Show of a repeating show whose first episode lies in the past | `php C:/Temp/optd/monthly_rebuild_probe.php`, `push_forward_probe.php`, `overlap_rebuild_probe.php` (each case rolled back); in the browser: Edit Show of a 2-weekly or monthly show whose first episode lies in the past (ideally one with a one-off episode at another time ahead), look at start date and time, change only the description, Save | The dialog shows the next episode of the series at the series time; the save goes through, the episodes keep their place and content, deleted episodes stay deleted; a start date moved on purpose still drops the episodes before it; the probes report 0 failed |

### A3 DJ dial-in (Master / Show source)

| # | Check | How | Expected |
|---|---|---|---|
| A3.1 | Host login during the show | BUTT, `radio.example.org:8001`, mount `show`, UI login of a host | `dj-auth: ... accepted`, `scheduled -> show` within ms, audio after the 5-s harbor buffer |
| A3.2 | Too early | same login before the show | refused, log `rejected (no-show, not counted)` — **never** blocked |
| A3.3 | Wrong password ×5 | within 10 min | `address blocked for 15 min`, System Status → Blocked addresses lists it, Unblock clears it |
| A3.4 | Clean disconnect | BUTT disconnect | timeout 5.00 s → `Resume scheduled ... at +N s` |
| A3.5 | Hard disconnect | kill BUTT | `ECONNRESET` → resume within ~1 s, audio back after the buffer |
| A3.6 | Master source | Settings → Streams master credentials, mount `main` | accepted, `scheduled -> master` |

### A4 Streams, HTTPS, outside world

| # | Check | How | Expected |
|---|---|---|---|
| A4.1 | Three mounts | `https://radio.example.org/stream/rastatime`, `-aac`, `-ogg` from a mobile network | 200, audio, ICY title |
| A4.2 | UI from outside | login, Calendar, Library (API page) | works with the padlock; `http://` redirects |
| A4.3 | LAN | `http://192.168.1.64/` and `https://radio.example.org/` from a LAN PC | both work (gateway resolves the name) |
| A4.4 | Icecast internals hidden | `https://.../stream/`, `/stream/status-json.xsl`, `/stream/admin/...`, `/stream/<mount>.m3u` | 403 (the mounts themselves: 200) |
| A4.5 | Certificate | `openssl s_client` or the browser | Let's Encrypt, > 30 days left; renewal log `logs\cert-renewal.log` after 2026-11-29 |
| A4.6 | Widgets | `https://.../embed/player`, `embed/weekly-program` | render, stream URLs carry the https name |
| A4.7 | Sensitive paths | `/.git/config`, `/.env`, `/config/rastatime.conf` over https | login redirect, never content |
| A4.8 | Public pages quiet | `curl -sD - https://.../login` and `/`, `/embed/player` | headers `Server: Apache` only, no `X-Powered-By`, `X-Robots-Tag: noindex, nofollow`; the login page names neither the product nor shows (`TEASER_SHOWS`, `TRACKTYPES` absent) |

### A5 Protection

| # | Check | How | Expected |
|---|---|---|---|
| A5.1 | Web login brake | 11 wrong logins from one address (e.g. from the machine itself, then unblock) | 10 × "Wrong username or password", 11th: **429**, `Retry-After`, "Too many failed login attempts ..." |
| A5.2 | Unblock | System Status → Blocked addresses → Unblock, or `rt-blocks.ps1 -Unblock <ip>` | entry gone on every layer |
| A5.5 | Allow list | System Status → Blocked addresses → **Allow** on a blocked address; then 11 wrong logins and 5 wrong DJ passwords from it; `rt-firewall-watch.ps1 -DryRun` | unblocked everywhere and listed under Allowed addresses; never braked, throttled or a watcher candidate (`skipped … allowed address` in the log); **Remove** puts it back under the brakes |
| A5.6 | Comment per allowed address | System Status → Allowed addresses: add `203.0.113.9` with a comment, click the comment, change it, Enter; Escape on a second edit; **Allow** on a blocked address that is already listed; **Remove** | comment and today's date shown, the change stays after F5, Escape keeps the old text, **Allow** keeps the comment, **Remove** drops entry and comment; `config/allowlist.txt` never contains a comment |
| A5.3 | Firewall watcher | `rt-firewall-watch.ps1 -DryRun -WindowMinutes 1440` | lists the scanners of the day; real runs in `logs\firewall-watch.log` every 5 min |
| A5.4 | Secrets | `rastatime.conf`, `icecast.xml`, Streams outputs, UI admins | no default values (classification script: all "custom"); passwords in `rastatime.conf` quoted |

### A6 Data safety

| # | Check | How | Expected |
|---|---|---|---|
| A6.1 | Nightly backup | `D:\backups`, `logs\backup-auto.log` | today's ZIP + media mirror synced, exit 0 |
| A6.2 | Restore drill (quarterly) | newest ZIP from `D:\backups` into the scratch database `rastatime_restore` per `docs\operator\BACKUP.md` §7.4 (no service stopped, live database untouched) | `pg_restore` without errors, schema version = live, counts plausible, today's shows present; scratch database dropped |
| A6.3 | Storage root | Settings → Local Machine | `D:/stor`, preflight `storage_root_unavailable` quiet |
| A6.4 | Log growth | `log_growth.py` or `logs\` sizes | ≈ 1.5 MB/day, janitor task 03:50 rotating |

---

## B. Recurring checks

| When | What | Where |
|---|---|---|
| **Daily** (morning) | backup of the night, exit 0 | `logs\backup-auto.log`, `D:\backups` |
| Daily | playout clean overnight: no `Traceback`, planned restart if due | `logs\playout-stdout.log` |
| Daily | blocked addresses: anything legitimate caught? | System Status → Blocked addresses |
| **Weekly** | Liquidsoap memory banner (`2048 MB` evening value is normal, restart every 7 days resets) | Liquidsoap log, Task Manager |
| Weekly | firewall watcher log: blocks of the week, false positives | `logs\firewall-watch.log` |
| Weekly | certificate days left (> 30) | browser padlock / `openssl s_client` |
| Weekly | podcast imports: no `Podcast download failed` warning, newest feed episodes present | banner / System Status, Library → Podcasts |
| Weekly | Windows Update: install pending updates by hand in the maintenance window after 03:30 | Settings → Windows Update, then WINDOWS_24_7 §3 |
| **Monthly** | A1.2 boot test in a quiet window | WINDOWS_24_7 §7 |
| Monthly | disk space C: and D: (> 100 GB free) | System Status → Disk Space |
| Monthly | DJ dial-in from outside (A3.1, A3.4) with a real client | BUTT |
| **Quarterly** | restore drill (A6.2) | BACKUP.md |
| Quarterly | review of past shows: delete what is no longer needed (operator decision 2026-10-03) | Calendar |
| **Before each renewal date** (first 2026-11-29) | certificate renewed, Apache restarted by the script | `logs\cert-renewal.log` |

---

## C. Rehearsal tools

All under `C:\Temp\optd\` unless noted; run from `C:\RASTATIME` with the
project interpreter (`.venv\Scripts\python.exe`) or `C:\Tools\PHP\php.exe`.
They never touch real shows - temporary instances are deleted again.

PowerShell scripts from a plain shell need
`powershell -NoProfile -ExecutionPolicy Bypass -File <script>` (the
machine's execution policy is Restricted; the scheduled tasks already pass
the flag).  First full run of the read-only part of A: 2026-10-06 13:00–13:15,
all green, see BACKLOG "Live-Readiness".  First restore drill (A6.2):
2026-10-07, ZIP of 03:30 into `rastatime_restore` in 1 s, schema 64, all
counts identical to live, scratch database dropped - passed.

| Tool | Call | What it proves |
|---|---|---|
| `ap_fill_test.php` | `php ap_fill_test.php --plan <instance> <intro\|0> <outro\|0> <auto\|0>` (read-only) / `--live <show_id> "<local start>" <minutes> [--keep]` | exact autoloading fill, free tail, never overbooked |
| `remaining_probe.php` | `php remaining_probe.php --live <show_id> "<local start>" <minutes> <blocks> [--bare <block>] [--keep]` (`music:<min>`, `jingle`, `remaining` = temporary blocks, or block ids) | the show builder's remaining time with a playlist of smart blocks: laid-out fill, `time_filled`, a block dragged in after the last row |
| `move_probe.php` | `php move_probe.php <show_id> "<local start>" <minutes> <secs>` | moving a show keeps microseconds and crossfade layout |
| `crossfade_rehearsal.py` | `python crossfade_rehearsal.py` (see header for the show ids) | show-boundary crossfade shapes, queue-ahead, hand-over times |
| `shift_rehearsal.py` | `python shift_rehearsal.py` | show shift + filler on an overbooked show |
| `cue_dryrun.php` | `php cue_dryrun.php` | cue-point detection and propagation, rolled back |
| `xf_layout_dryrun.php` / `xf_relayout.php` | `php xf_layout_dryrun.php <instance>` | per-pair crossfade layout of an instance (dry / apply) |
| `ws_length_apply.php` | `php ws_length_apply.php <stream_id>` | webstream length into future rows, reports rows past the show end |
| `watch_window.py` | `python watch_window.py <start> <end>` | ICY titles on the mounts during a show window |
| `dj_client.py` | `python dj_client.py 8001 show <password> 20` | a scripted DJ source against the harbor (auth + switch) |
| `log_growth.py` | `python log_growth.py` | log growth per day |
| `cue_check.py` | `python cue_check.py <hour>` | 24/7 recording cue sidecars |
| `infra\scripts\rt-blocks.ps1` (repo) | `.\rt-blocks.ps1` / `-Unblock <ip\|user:login>` | blocked addresses on every layer, plus the allow list |
| `infra\scripts\rt-firewall-watch.ps1` (repo) | `.\rt-firewall-watch.ps1 -DryRun [-WindowMinutes N]` | what the watcher would block |
| `infra\scripts\apache-cert-renewed.ps1` (repo) | run elevated | config test + Apache restart (the renewal step) |
| `scripts\backup-auto.ps1` (repo) | registered task "RASTATIME-Backup" | nightly backup |
| `frontend\legacy\scripts\po2mo.py` (repo) | `python po2mo.py --all` | compile the four catalogues after a string change (Apache restart to pick up) |
| Unit tests | `.venv\Scripts\python.exe -m pytest tests/unit -q --basetemp=<scratch>` (PYTHONPATH `backend/api;backend/shared;backend/playout;.`) and `-m pytest backend/playout/tests -q -o log_cli=false` (add `backend/playout`) | 739 passed / 38 skipped and 819 passed / 2 skipped (2026-10-22); `--basetemp` is required on this machine |
| `scripts\run_tests.ps1` (repo, since 2026-10-16) | `.\scripts\run_tests.ps1 -Suite api|playout|unit|all [-Path <tests>] [-- -k name]` | sets `RASTATIME_CONFIG_FILEPATH` (a pre-set value wins, e.g. from a git worktree), `PYTHONUTF8=1`, `PYTHONPATH`, `--basetemp` and `-o log_cli=false` for you; the API suite needs the real `rastatime.conf` because Django builds the test database with its credentials. Expected 2026-10-22: api 151 passed, playout 819 passed / 2 skipped, unit 739 passed / 38 skipped. Do not pass `-p ...` (ambiguous with the script's own parameters) |

Secrets are never printed by any of these tools; the database password
is read from `rastatime.conf` into the environment for the call only.
