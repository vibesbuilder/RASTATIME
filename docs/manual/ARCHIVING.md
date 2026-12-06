# Archiving: Producers, Episodes, Online Archive, People Involved

> **Where you are in the manual.** Settings → **Archiving** (producers,
> CBA accounts); Calendar → show form, section **Archiving**;
> Calendar → right-click an episode → **Extras** → **Archive Online**; Analytics →
> **People Involved** and **Archive Status**.  Read [Calendar](./CALENDAR.md) and
> [Record-per-Show](./RECORD_PER_SHOW.md) first - the audio of an
> archived episode is the show's recording.
>
> **What this feature does.** It archives the episodes of your shows on
> [cba.media](https://cba.media) (the archive of the Austrian community
> radios) without uploading them by hand, and counts the people who make
> the programme for the yearly statistics.
>
> **Why "Archiving".** "Publish" in RASTATIME means the station podcast
> (My Podcast).  Putting an episode on cba.media is called *archiving
> online* to keep the two apart.

An *episode* is one occurrence of a show in the calendar: next Monday's
"Morning Show" is one episode, the Monday after is the next.

**Where the stages stand.**

| Stage | What | State |
|---|---|---|
| 1 | Producer, show defaults, episode data, participants | since 2026-11-03 |
| 2 | Archive an episode online by hand from the calendar | since 2026-11-03 |
| 3 | Archive every episode automatically after the recording | since 2026-11-03 |

---

## 1. Producers

**Settings → Archiving** lists in its upper part, **Producers**, who
makes the shows - one person or a team each.  Each show chooses one
producer (§3).  (Until 2026-11-04 *Editorial Teams*; cba.media calls
them *editors*.)

| Field | Meaning |
|---|---|
| **Name** | As it should appear on cba.media (as editor) and in the statistics. |
| **Email (optional)** | For your own reference. |
| **User (optional)** | Links the producer to a RASTATIME login, e.g. of the person in charge. A producer needs no login. |
| **Active** | Only active producers are offered in the show form.  Switching one off keeps it in the shows that have it already. |

**Edit** fills the form above the table with the producer; **Delete**
removes the producer from every show after a confirmation.  The column
**Shows** counts the shows of a producer.

Program Managers and Admins open this page; Program Managers see only
this part.

---

## 2. CBA accounts

Every show is archived under a cba.media user - the episodes appear
under that user's name.  The lower part of **Settings → Archiving**,
**CBA Accounts**, holds these users; only Admins see it.

| Field | Meaning |
|---|---|
| **Account name** | Your name for the account, e.g. the person or the station. |
| **CBA user name** | The user name on cba.media. |
| **Application password** | Created on cba.media in the profile of the user (WordPress *application password*, not the login password). RASTATIME stores it and never shows it again; leave the field empty to keep the stored one. |

* **Test connection** asks cba.media with the stored data who the user
  is and whether the user may upload (roles admin, author, podcaster,
  station manager, channel manager).  Nothing is uploaded.
* **Delete** removes the account; the shows using it have no account
  any more until you choose another.
* **Upload limit** - the upload shares the internet line with the
  listener streams, so RASTATIME sends at most this rate (default
  4 Mbit/s: one hour of 320 kbit/s audio takes about five minutes).
* **Automatic archiving** - how many minutes after the end of an episode
  the shows with *Archive automatically* (§3) upload it (default 30):
  time to complete the episode or to tick *Do not archive this episode
  automatically*.
* **Link by e-mail** (since 2026-11-24) - when an upload has finished,
  every active producer of the show with an e-mail address (§1) gets the
  link to the new post, one e-mail per producer.  Off until you tick
  *E-mail the link to the producers*.  Subject and text are yours, with
  the placeholders `{name}` (the producer), `{show}`, `{title}` (of the
  post), `{date}` and `{time}` (of the episode), `{link}` and
  `{station}`; an empty field takes the default text.  For a post with
  the visibility *private* the text *Added for a private post* follows,
  because such a link works only for the CBA account itself.  The
  e-mail goes out after every finished upload, also after **Archive
  again** - not when a post is linked by hand (§7).  It is sent over the
  SMTP server and sender of Settings → [Alerts](./SETTINGS.md) §6; without
  them the section says so and nothing is sent.  A failed e-mail never
  changes the upload; Archive Status shows the outcome (§7).

---

## 3. Show defaults: section "Archiving"

Edit a show (calendar → right-click → **Edit Show**, or a new show) and
open the section **Archiving**, between **Who** and **Style** - like
the other sections it comes up collapsed; click its heading.  The values
apply to every episode of the show unless an episode sets its own.

| Field | Meaning |
|---|---|
| **Producer** | Who makes the show - one person or a team, chosen from the list (one per show, §1). The name is sent to cba.media as editor and appears in Analytics → People Involved. |
| **CBA account** | The CBA user the episodes are archived under (§2). |
| **Visibility on cba.media** | *Public* (listed), *Unlisted* (reachable by its address only) or *Private* (visible to the CBA user only). |
| **CBA podcast ID** | The number of the podcast (series) on cba.media the episodes belong to. Without it, cba.media keeps the post private. |
| **Licence** | Licence of the episodes. The help icon shows which licence answers the questions of the CBA web form (see below). |
| **CBA topic** | The topic (category) on cba.media, chosen from the list RASTATIME fetches once a day. Before the first fetch the field takes the number. |
| **Languages** | Up to three language codes the CBA knows, e.g. `de, en`. |
| **Tags** | Comma-separated tags for cba.media. |
| **Default teaser** | Used for every episode without a teaser of its own. |
| **Contains copyrighted music** | The episodes usually contain music subject to copyright (AKM); cba.media then restricts the download. |
| **Archive automatically** | Archive every new episode on cba.media by itself (§5, *Automatically*). Needs a CBA account, topic, language and licence; next to the box: since when it is on. If the show has no description, a note below the box says that an episode without its own then gets the show name as its text. |
| **Sections from the broadcast log** | Since 2026-12-06 (shown after the database migration 0091). An episode whose sections nobody saved in Archive Online (§4) gets them from the broadcast log when it is uploaded: every music title with its title and creator, gaps of 20 seconds or more as spoken word under the licence of the show. Only with the recording, and only when it covers the whole show. |

**Which licence?**  The CBA web form asks three questions; the licence
answers them:

| Licence | Credit the author? | Commercial use? | Adaptations? |
|---|---|---|---|
| CC BY | yes | yes | yes |
| CC BY-NC | yes | no | yes |
| CC BY-ND | yes | yes | no |
| CC BY-NC-ND | yes | no | no |
| CC0 | no | yes | yes |

*All rights reserved* allows none of it without asking; *CC Sampling+*
lets others reuse samples, the whole work only non-commercially;
*Public domain* keeps no rights at all.

The number of people involved is not in this section any more (since
2026-11-04): it sits in the section **What**, below **Own production**,
as **Hosts involved** (0-999; called *Number of involved people* until
2026-11-07), and appears once **Own production** is ticked - it counts
in Analytics → People Involved (§6).

In **Edit Episode** the section is shown **read-only** with the values
of the show (since 2026-11-04; before, it was not shown): it belongs to
the whole show.  The data of a single episode is edited in **Archive
Online** (§4).

> **Where does the podcast number come from?**  Open the podcast on
> cba.media; the number is part of its address or listed on its page
> (the CBA lists the podcasts of a station only to signed-in users).

---

## 4. Episode data: "Archive Online"

Right-click an episode in the calendar → **Extras** → **Archive Online** (until
2026-11-03 *Episode...*).  The entry is
there before and after the show aired - you can add the image after the
broadcast - for Admins, Program Managers and the hosts of the show.

**Guests involved** has its own window since 2026-11-10: right-click the
episode → **Extras** → **People Involved**.  The guests of this one
episode (0-999), counted on top of the show's hosts (since 2026-11-07;
before, the field was called *People involved* and replaced the show's
value).  Empty means no guests; the line below the field shows the
show's hosts.  Open to the same users as Archive Online (Admins,
Program Managers, hosts of the show).

| Field | Meaning |
|---|---|
| **Title** | Empty: the show's name and the date, shown greyed as a suggestion. |
| **Teaser** | A short summary. Empty: the show's default teaser. |
| **Description** | The text of the episode, on cba.media the text of the post. Empty: the description of the show, or the show name when the show has none (shown greyed). This is the only place to edit it (Edit Episode no longer shows it). |
| **Production date** | Required by cba.media. Empty: the day of the broadcast. Set it when the episode was produced earlier. |
| **Do not archive this episode automatically** | For tests, cancelled episodes or rights problems. Takes effect with automatic archiving (§5); archiving by hand stays possible. |
| **Episode image** | Optional, JPG or PNG up to 10 MB. Choosing a file uploads it at once; **Remove image** deletes it. Without an image, cba.media shows the image of the podcast. |
| **Image licence** / **Image caption** | Licence and credit of the image (e.g. the photographer), caption up to 500 characters. |

The right column shows what the episode takes from the show (producer,
CBA account, podcast, licence, visibility); the line at the top
tells whether the episode aired and whether its recording is in the
library.

**Save** stores the text fields; the image is stored as soon as it is
chosen.  Episode images live in the library folder under
`imported/episode-images/<instance>/` and are part of the media mirror
of the [Backup](./BACKUP.md).

> **Plan close to the broadcast.**  When the repeat pattern of a show
> changes, the calendar recreates its future episodes, and their
> episode data goes with them.  (**Edit Episode** of a single episode
> keeps it.)  Enter titles and images for the next few weeks rather
> than months ahead.

### Sections (chapters on cba.media)

Since 2026-12-06 (after the database migration 0091) **Archive Online**
has the block **Sections (chapters on cba.media)** below the fields: the
music titles and spoken-word parts of the episode with their times in
the recording.  cba.media shows them as chapters of the post.  With
**Remove copyrighted music from download and podcast feed** it also
cuts the copyrighted music out of the file for the download and the
podcast feed; the player on cba.media keeps the whole episode.

* **The player** at the top plays the recording of the episode (shown
  when the recording is in the library; the line next to it gives its
  length).
* Each section has a **start** and an **end** in the recording
  (minutes:seconds such as `12:34`, or `1:02:34`, tenths allowed), a
  **type** (*Music* or *Spoken word*), a **licence**, and optionally a
  **title**, **creator** and **description**.  Choosing the type sets
  the usual licence: *All rights reserved* for music, the show's licence
  for spoken word.
* **⏱** next to a time takes the position of the player, **▶** plays
  the section from its start, **✕** removes it (a music section from
  the broadcast log only stops being a chapter, see below).
* **Add section** adds one after the last section (or at the player
  position), one minute long.
* **Fill from the broadcast log** fills the list from what aired (see
  below).  Check the sections, then **Save**.
* **Save** stores the sections together with the other fields; they go
  along with the next upload of the recording.  Saving an empty list
  means "send no sections".  **Forget saved sections** removes them;
  the upload then takes the broadcast log's if the show is set to
  (*Sections from the broadcast log*, §3).
* Hosts of the show may edit the sections and tick the box, like
  Admins and Program Managers.

The line below the heading tells what goes along: the saved sections,
those of the broadcast log, or none.  After the upload it says how many
were sent.  From then on the block is read-only, because the CBA
interface cannot change a post; change the chapters on cba.media.

**What the broadcast log gives**

| In the broadcast log | Section |
|---|---|
| A library file of track type *Music* | *Music*, *All rights reserved*, with the title and creator of the file.  Where the next title is crossfaded in, the section ends where the next one begins. |
| Jingles, news, ads, teasers and time with nothing in the log | Together, from 20 seconds on: *Spoken word* under the licence of the show. |
| Live DJs, line inputs, webstreams, pre-produced show files (track type *Show*), recordings, deleted files, files without a track type | **No section.** The log does not know what they contain; calling them spoken word would claim that there is no third-party music in them. |

The log fits the recording only when the recording covers the whole show
(within 5 seconds); otherwise the dialog says so and fills nothing.  A
live show that went out through a line input or a DJ connection
therefore gets no sections from the log.  Enter them by hand with the
player.

> **Remove copyrighted music** only cuts music that is a section.  Music
> without a section stays in the cut file.  Tick the box only when every
> piece of third-party music is a section.  Spoken-word sections with
> the licence *All rights reserved* are cut out as well; the dialog
> warns when there are any.

**Music sections are entries of the broadcast log**

Since the database migration 0093 (2026-12-06) the music sections are
no longer a copy: they *are* the entries of the broadcast log (Playout
History) inside the recording.  A line above the list says so.  What
you change in the dialog changes the broadcast log, and what is changed
in the broadcast log shows up in the dialog.  The times take **Record
Start** (Settings → Local Machine) into account.

* Each music section shows where it comes from: *library file*, *typed
  in* (by hand), *the episode before or after* (a title that reaches
  into this recording).
* **Times** can be changed for entries of this episode.  **Title and
  creator** can be changed only for entries typed in by hand; those of a
  library file are changed in the library.  The broadcast log takes 128
  characters for title and creator.
* **✕** on a music section makes it *not a chapter*: it is greyed out
  and does not go to cba.media, but the entry stays in the broadcast
  log.  **Make it a chapter again** takes that back.  A title that
  the next one overlaps almost completely (crossfade) is greyed out as
  well.
* A new section of type *Music* becomes a new entry of the broadcast log
  when you click **Save** - enter its title; it must not lie in the
  future.
* Spoken-word sections, the licence and the description stay with the
  section, as before.  **Fill from the broadcast log** only replaces the
  spoken-word sections; the music is in the list already.
* If someone changed the broadcast log of the episode while the dialog
  was open, **Save** refuses and asks you to open the dialog again.

When the recording does not cover the whole show, the times of the log
do not fit it: the sections stay free (not linked) as described above.

---

## 5. Archive online

The bottom block of **Archive Online** - **Online archive (cba.media)** -
shows the state of the episode on cba.media.  Admins and Program
Managers archive from here, and since 2026-12-06 the hosts of the
show too (before, hosts only saw the state).

1. Fill in what the block lists under *Before this episode can be
   archived* - typically the CBA account, topic, language and licence of
   the show.  A description is not required: without one on the episode
   or the show, the show name becomes the text of the post.
2. Click **Archive online now**, choose the audio:
   * **The recording of this episode** - the copy that
     [Record-per-Show](./RECORD_PER_SHOW.md) put into the library;
   * **A library file** - search by title or creator, e.g. the
     pre-produced file without jingles (MP3, OGG and Opus only; the CBA
     takes no M4A).  Hosts find only files they own.
3. **Start upload**.  The background service (RASTATIME-WORKER) picks
   the job up within about 15 seconds; the block shows the progress and
   then the link to the post.  While changed sections (§4) are not
   saved, the dialog asks to save them first.

Title, teaser, description, image, sections and the show's defaults are
read when the upload starts.  **Changes after the upload are made on
cba.media** - the CBA interface has no way to change or replace a post.

The sections go along only with **the recording**, not with another
library file: the saved ones, or, if nobody saved any, those of the
broadcast log when the show has *Sections from the broadcast log* (§3).

| State | Meaning, what to do |
|---|---|
| *Waiting for the upload* | Queued; the worker starts it shortly. |
| *Uploading to cba.media: n %* | Running, limited to the upload limit (§2). |
| *Archived on cba.media as post n* | Done; the number links to the post. |
| *Waiting for another attempt* | cba.media could not be reached or was busy; RASTATIME tries again after 2, 5, 15, 30 minutes ... for up to 24 hours. |
| *The upload failed: reason* | Missing data, or cba.media refused (e.g. wrong application password, unknown topic). Fix the cause and **Archive online now** again. |
| *Unclear whether the post was created* | The connection broke off during the upload. The post may exist - look on cba.media, then **Link existing post** or archive again. RASTATIME never repeats this case by itself, so no episode appears twice. |

**Link existing post** is for a post that is on cba.media already -
uploaded there by hand, or after an *unclear* upload.  Enter its number
(or its address with `?p=<number>`) and click the button: RASTATIME
marks the episode as archived and uploads nothing.  An empty field
removes the link.  The help icon next to the button says the same.

> **Stopping the worker** only pauses the uploads; the broadcast is not
> affected.  A job that was running is checked after the restart: if no
> byte had left, it starts again, otherwise it ends as *unclear*.

### Automatically

With **Archive automatically** ticked in the section *Archiving* of the
show (§3), RASTATIME archives every new episode by itself, always with
the recording:

1. The episode ends; [Record-per-Show](./RECORD_PER_SHOW.md) puts the
   recording into the library within seconds (the show must record, and
   *Copy Show Recordings into Library* must be on under Settings → Local
   Machine).
2. After the waiting time (Settings → Archiving, default 30 minutes)
   the background service checks the episode and queues the upload,
   with the visibility of the show.
3. If something is still missing (the recording, a topic ...), the
   episode waits and is checked again every five minutes, for up to 24
   hours.  Then the run gives up; the dialog shows *The automatic
   archiving gave up* with the reason.

The sections go along as with an upload by hand (above).

Never archived automatically:

* episodes that ended **before** the box was ticked - nothing is caught
  up; archive older episodes by hand;
* rebroadcasts and shows whose **Show Type** counts as a repeat (Settings →
  Show Types; until 2026-11-16 shows set up as *Repeat of another show*);
* episodes with **Do not archive this episode automatically** (§4);
* episodes that are archived or linked already, or that someone started
  by hand - the automatic run leaves those alone;
* episodes whose recording covers less than half of the show (e.g. a
  recording that broke off).

**Archive Online** shows in the block *Online archive* what the automatic
run plans for the episode, e.g. *Archived automatically from
2026-11-10 14:30, once nothing below is missing*.

When an automatic upload fails, stays unclear or is given up, the
warning banner at the top of the page lists the episode for seven days,
until it is archived by hand or its post is linked; Program Managers
and Admins find a link to **Analytics → Archive Status** (§7) there.

> **Not recognised:** a replacement programme that ran instead of a live
> show (the presenter did not come) is archived like the show.  Switch
> the automatic run on for shows that run reliably; when it happens,
> delete the post on cba.media.

---

## 6. People Involved

**Analytics → People Involved** counts the people involved per own
production and year (station time) - the figures for the yearly
statistics.  Only shows with **Own production** (Edit Show → What)
count.  A show whose tick is removed keeps its numbers but is left out.

Since 2026-11-07 the count follows the people, not the episodes:

* **Hosts involved** (Edit Show → What, right below **Own production**)
  are the people who are the same in every episode.  They count **once
  per show and year**, however many episodes aired.
* **Host names** (since 2026-11-24, right below **Own production**) name these hosts.  A person whose name is entered counts **once per year**, even if they host several shows; a show with names counts their number, a show without names its *Hosts involved*.
* **Guests involved** (Extras → People Involved in the calendar) are the guests of
  one episode.  They count **in every episode** and add up.
* **People involved** = hosts + guests.

Example: a weekly show with 2 hosts aired 40 times; three episodes had
guests (1, 2 and 1).  People involved: 2 + 4 = 6.

* **Year** - the current year shows the count so far.
* **Only shows without a value** - the own productions that aired but
  have no *Hosts involved* yet.  Work through this list once; set `0`
  for automated or relayed programmes.
* **Download CSV** - the table and the totals as a spreadsheet file.

Counted are the episodes that **aired** in the year (ended, not
deleted).  Rebroadcasts of the old LibreTime kind are left out.  Shows
whose **Show Type** counts as a repeat (since 2026-11-16; before, shows set
up as [Repeat of another show](./CALENDAR.md)) are listed with the
tag **Repeat** and count nothing: their people were already counted
with the original.  They never appear under *Shows without a value*.

| Column / total | Meaning |
|---|---|
| **Own productions aired** (total) | Own productions with at least one aired episode in the year, repeats included. |
| **Episodes aired** | Episodes of the show in the year. |
| **Hosts involved** | The show's hosts, once per year: the number of its names, or its number when it has no names.  The total counts every named person once, plus the numbers of the shows without names. |
| **Host names** | The names of the show's hosts (since 2026-11-24). |
| **Guests involved** | The guests of all aired episodes of the show added up. |
| **People involved** | Hosts + guests; the total is the figure for the statistics. |
| **Shows without a value** (total) | Own productions (no repeats) without *Hosts involved*; shown in orange while there are any. |
| **Shows without host names** (total) | Own productions that still count with a number only - a host of such a show who also hosts another show is counted twice. |

A person whose name is entered counts once, however many shows they host; the page lists them under **Hosts in several shows (counted once)** and says what the hosts added up per show would be.  Shows without names still count once per show - RASTATIME cannot tell that two of them share a host.  A guest who comes back counts in every episode.  The producers are not counted.  The CSV has the names and the persons in several shows.

**Host Names** (button on the page, since 2026-11-24) lists every name with its shows.  **Edit** opens a form: rename the name in every show; **Same person as** + **Merge** joins two spellings of one person (the shows of the first get the second); **Delete** removes the name from every show - a show left without names has no *Hosts involved* value then and appears under *Only shows without a value*.  Two different people with the same name are told apart in the name, e.g. "Alex Example (B)".

Program Managers and Admins open this page.

---

## 7. Archive Status

**Analytics → Archive Status** (since 2026-11-04) shows on one page
whether the episodes reach cba.media.  Program Managers and Admins open
it; the warning banner links to it.

* **Running and waiting** - the upload in progress (the share sent,
  updated every few seconds) and those waiting: for the background
  service, or for another attempt after a connection problem (time and
  reason).  **Cancel** stops a waiting upload.  A running upload cannot
  be cancelled - it belongs to the background service until it ends.
* **Ahead (automatic archiving)** - the episodes of shows with *Archive
  automatically* from the next 7 days and those that aired but are not
  queued yet, with the time they are due:

  | Status | Meaning |
  |---|---|
  | *Not aired yet - due ...* | The episode is still to come. |
  | *Aired - due ...* | The waiting time (Settings → Archiving) runs. |
  | *Due - queued at the next check* | Nothing is missing; the background service queues it within five minutes. |
  | *Waiting, at the latest until ...* | Something is missing (column **Missing**); after that time the automatic run gives up. |
  | *Not archived automatically: ...* | *Do not archive this episode automatically* is ticked. |

  Before the broadcast, **Missing** already lists what the show lacks
  (CBA account, topic, language, licence) - time to complete the show.
* **Problems (last 30 days)** - uploads by hand or automatic that
  failed, stayed unclear or were given up, as long as the episode has no
  post.  **Archive again** queues the same audio once more (the
  recording, if that file is gone).  After an *unclear* upload the page
  asks first, because the post may exist: look on cba.media and use
  **Link post…** (number or address) if it is there.  The line goes
  away once the episode is archived or linked.
* **History** - every upload with time, show, episode, who started it
  (*Automatic* or the login), state, link to the post, audio, size,
  duration and note.  Filter by year, month, state, started by and show
  name; **Download CSV** takes the whole filtered list (the page shows
  the newest 500).

Since 2026-11-24 the note of a finished upload also says to whom the
link was e-mailed, or why not (*Link by e-mail*, §2); the CSV has it in
the column *Link e-mail*.

The page reloads by itself when an upload starts or ends.

---

## 8. Frequently asked

### "Archive online now is missing."

The button is shown to Admins and Program Managers, and only while the
episode is neither archived nor waiting for an upload.

### "Test connection says the user name or password is refused."

Use the *application password* from the profile on cba.media, not the
password you sign in with; spaces in it do not matter.  Check the user
name for typos.

### "The topic is a number field, not a list."

The background service fetches the topic list once a day.  After a new
installation or before RASTATIME-WORKER ran, the field takes the number.

### "Comments on cba.media?"

The CBA upload interface has no setting for comments; the default of the
CBA user applies.

### "I chose a producer but the show does not appear in the overview."

The overview only lists shows that **aired** in the chosen year.  A new
show appears after its first episode has ended.

### "The Archiving section is greyed out."

In **Edit Episode** it is read-only - the section belongs to the whole
show; use **Archive Online** for one episode.  It is greyed out too when
you are not a Program Manager or Admin.

### "An episode was not archived automatically."

Open **Archive Online**: the block *Online archive* says why - the switch is
off, the box *Do not archive* is ticked, the episode ended before the
switch was turned on, it waits for something, or the run gave up and
why.  Archive it by hand from there.  **Analytics → Archive Status**
(§7) lists all such episodes at once.

### "Fill from the broadcast log finds no sections."

The dialog says why: there is no recording in the library, the recording
does not cover the whole show, or the show ran live, from a line input,
a webstream or one pre-produced file - parts the log knows nothing
about (§4, *What the broadcast log gives*).  Enter the sections by hand
with the player.  *The API did not answer* means the RASTATIME-API
service is not reachable; try again later.

### "Save says the broadcast log was changed in the meantime."

The music sections are entries of the broadcast log (§4).  While the
dialog was open, someone changed or deleted one of them in Playout
History, or **Record Start** was changed.
Close the dialog, open it again and repeat your change; nothing was
saved.

### "Where are Editorial Team and CBA Accounts?"

Since 2026-11-03 both are on one page, **Settings → Archiving**: the
producers on top (until 2026-11-04 called *Editorial Teams*), the CBA accounts with the upload limit and the
waiting time below (Admins only).

---

## Where to go next

* [Calendar](./CALENDAR.md) - the show form and the context menu.
* [Record-per-Show](./RECORD_PER_SHOW.md) - the recording that becomes
  the episode's audio.
* [Analytics](./ANALYTICS.md) - the other statistics pages.
* [Settings](./SETTINGS.md) - every page of the Settings menu.
