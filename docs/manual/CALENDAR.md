# Calendar

> **Where you are in the manual.** This is one of the
> **Day-to-day broadcast operation** chapters. Many other
> chapters in the manual end with "drag from the library onto
> a show in the calendar" — this is the chapter that explains
> the receiving side. Read [Library](./LIBRARY.md) first if you
> have not yet.

The **Calendar** is where you plan what goes on air. Every
slot of broadcast time is either:

- A **show** you put on the calendar, or
- Air the [Auto DJ](./AUTO_DJ.md) fills (when enabled), or
- The configured fallback / silence (when neither of the above
  applies).

This chapter covers everything you can do *with* the calendar.
What plays *inside* a show — tracks, smart blocks, playlists —
is covered in [Library](./LIBRARY.md) and per-feature chapters.

---

## 1. The Calendar page

Calendar → opens the week view by default.

```
  ┌──────────────────────────────────────────────────────────────────────┐
  │  ◀ Today ▶              May 18 – 24, 2026             [day][week][month] │
  ├──────┬──────────┬──────────┬──────────┬──────────┬──────────┬──────────┤
  │      │   Mon 18 │   Tue 19 │   Wed 20 │   Thu 21 │   Fri 22 │   Sat 23 │
  ├──────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
  │ 08   │■ Morning ■        │■ Morning  │■ Morning  │■ Morning  │          │
  │      │■ Show    ■        │■ Show     │■ Show     │■ Show     │          │
  │ 09   │           │           │           │           │           │          │
  │ 10   │■ Music    │           │           │■ News     │■ Music    │          │
  │      │■ Hour     │           │           │■ Brief    │■ Hour     │          │
  │ 11   │           │           │           │           │           │          │
  │      │           │           │           │           │           │          │
  └──────┴──────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
```

### Switching views

| Button | What you see |
|---|---|
| **Day** | One day, hour rows, large gaps for empty slots. Best for "what is on today" planning. |
| **Week** | Seven days, default. Best for weekly programme planning. |
| **Month** | A month grid, shows shown as coloured bars across days. Best for "is the week of X full?" overview. |

The arrow buttons step by the visible range (one day / one week
/ one month at a time). The **Today** button jumps back to the
current period.

A show that runs past midnight appears in two pieces in the day
and week views, one on each day. Both pieces show the show's full
time (e.g. *23:08 - 0:08*), not the part that falls on that day.

The size of the time and the name in the show slots is set for the
whole station under **Settings → General → Styling → Calendar Show
Slot Font Size** (since 2026-12-17; 85 % by default).

### Exporting the view as PDF (since 2026-11-21)

The export button left of *Day / Week / Month* (a page with an arrow,
tooltip *Export the current view as PDF*) offers two layouts.  Each
opens a small dialog, then **Export** saves the PDF (A4):

| Layout | Dialog | Content |
|---|---|---|
| **List** | *Orientation* (*Landscape* / *Portrait*) and *Period*: a **Day** or the **Week** around a *Date*, or a **Custom period** *From* - *To* (at most 92 days) | one page per day: time from - to and the show, with the show's colour |
| **Calendar** (day and week view) | *Orientation* | the day or week on screen as a time grid: the week with seven days on one page, the day in columns of six hours (landscape) or eight hours (portrait) |

The date fields start with the period on screen, so **Export** right
away gives the view you are looking at; the week follows the station's
week start (Settings → General).  The list need not be on screen: it
reads the shows of any period.  The dialog remembers the last
orientation in this browser.

Times are station time; the file name says the layout and the dates
(e.g. `calendar-list-2026-11-21.pdf`).  In the week grid, shows shorter
than about 20 minutes (landscape) or 15 minutes (portrait) are a
coloured line without text, as on screen; the day grid has room for a
line of text even for a short news slot.  The PDF is made in your
browser - nothing is sent to the server.

### What the colours mean

Each show carries its own background colour and text colour
(set on the show's edit form). Use this to:

- Distinguish recurring shows from one-offs (e.g. all recurring
  shows on a dark background).
- Highlight programmes by genre (news = red, music = blue,
  community = green).
- Mark special programming (live remote = yellow).

The colour has no functional meaning — it is purely visual.

### The per-show fill bar

Inside each show block is a thin horizontal bar at the bottom.
It shows the **fill level** — what percentage of the show's
duration is actually scheduled.

| Fill bar | Meaning |
|---|---|
| (empty) | 0 % scheduled — the show will fall through to fallback / silence |
| Half-filled | About half the duration is scheduled |
| Full | 100 % — every second of the show has content |
| Solid red tip | Over 100 % — items would have run past the slot end and were trimmed |

> **Operator tip.** The fill bar refreshes automatically every
> 60 seconds, so when an [Autoloading
> Playlist](./AUTOLOADING_PLAYLISTS.md) builds a show in the
> background you can watch the bar move from empty to full
> without reloading the page. Pre-2026-05-20 you had to
> reload manually; this was fixed in 9484db6.

> **How it works under the hood.** The bar's percentage is
> `cc_show_instances.time_filled / (ends_at − starts_at)` ×
> 100, fetched via the `/Schedule/event-feed` JSON endpoint.
> The 60 s refresh is `setInterval(refetchEvents, 60_000)` in
> `full-calendar-functions.js`, gated on
> `$cal.is(":visible")` so the AJAX poll pauses when the
> operator is on a different tab.

> Since 2026-10-06 `time_filled` is the laid-out length (show start to
> the end of the last row, crossfade overlaps included), so a show the
> bar calls full really is full.

### Warning marks on past episodes (since 2026-12-20)

The red mark "Show is empty" and the yellow mark "Show is partially
filled" are planning warnings.  An episode that has ended is judged by
the broadcast log instead: if anything was aired in it, it shows
neither mark - also when a track it played was deleted from the
library afterwards (deleting a file removes it from every episode's
scheduled content, past ones included; the history keeps the entry).
An ended episode in which nothing was aired at all keeps the red mark.

---

## 2. Creating a show

Two routes:

### 2.1 From the calendar grid

Click any empty cell on the calendar.

- Single click on a **week** or **day** view cell opens
  **New Show** at that hour.
- Single click on a **month** view day opens **New Show** at
  that day's 09:00.
- Right-click any empty cell shows a context menu with
  **New Show** + **Apply Template**.

### 2.2 From the toolbar

Calendar → **+ New Show** in the top-right of the page.
Defaults to "now + 1 hour" with a 60 minute duration.

### The New-Show form

The form is divided into collapsible sections. **What** and
**When** are mandatory; the rest can be left at defaults.

| Section | Purpose |
|---|---|
| **Templates** | Pre-fill the form from a saved [Show Template](./SHOW_TEMPLATES.md), or save the current form as a template after you finish. Hidden when editing a single episode of a repeating show. |
| **What** | Name, URL, genre, description, hosts, background / text colours, show image. The visible label on the calendar. |
| *Required fields* | Fields with an asterisk must be filled in before the show can be saved (since 2026-12-16): always the **Name**, which must not stay *Untitled Show*, and the fields chosen under Settings → [General](./SETTINGS.md#addedit-show-since-2026-12-16) → *Add/Edit Show* (URL, Genre, Show Type, Category, Description).  A missing value is named under its field when you save.  Edit Episode is not affected: there the fields of the show are read-only.  Since 2026-12-20 *Category* is not required for a show whose type has **Category required** unticked (Settings → Show Types); the asterisk follows the chosen type. |
| **When** | Start date / time, duration, end date, repeats, **Allow delayed start** (let this show begin late when the previous one overran — see [Delayed Show Start](./DELAYED_START.md)). |
| **Live Stream Input** | Allow remote hosts to take the show via Show DJ (per-show username + password). |
| **Record** | Tick to record the show's on-air output to a file. See [Record-per-Show](./RECORD_PER_SHOW.md).  Since 2026-12-16 a show type can tick **Record this show** for you (see *Show Type*); like a click by hand, that unticks **Link**. |
| **Genre** / **Category** | Free text; both offer the values already used by other shows as suggestions (a different spelling still makes its own group, so pick a suggestion where one fits).  The category exists since 2026-11-10 (it appears once the database migration 0082 ran).  Analytics → [Programme Minutes](./ANALYTICS.md) evaluates the minutes per genre, per category and per genre and category.  After the show has ended, Edit Show is no longer offered: the category is then changed under Extras → Category (since 2026-12-02). |
| **Show Type** | One of the show types under Settings → [Show Types](./SETTINGS.md) (since 2026-11-16; appears once the database migration 0088 ran).  Analytics → [Programme Minutes](./ANALYTICS.md) adds up the minutes per show type and counts the show as a repeat when its type is marked *Counts as repeat*.  Since 2026-11-24 a type with colours fills *Background Colour* and *Text Colour* (Style) when you choose it; you can still change them.  Since 2026-12-16 a type can also tick **Own production** and **Record this show** when you choose it (Settings → [Show Types](./SETTINGS.md), after the database migration 0095).  Only a choice by hand does that: choosing another type unticks nothing, and opening Edit Show or applying a template changes no box. |
| **Own production** | Tick for the station's own productions: the show's aired minutes count in Analytics → [Programme Minutes](./ANALYTICS.md), its people in Analytics → People Involved (since 2026-11-03).  Sits in the section **What**; the help icon next to it explains it in short.  After the show has ended: Extras → People Involved (since 2026-12-02).  A show type can tick it for you (since 2026-12-16, see *Show Type*). |
| **Host names** | Appears with **Hosts involved** while **Own production** is ticked (since 2026-11-24, after the database migration 0089): the names of the hosts who take part in every episode. Pick a name from the suggestions or type a new one and press Enter; the × removes a name. One name stands for one person: a person who hosts several shows counts **once** in Analytics → [People Involved](./ANALYTICS.md). With names, **Hosts involved** shows their number and cannot be typed. Names and number are saved in templates; Edit Episode shows the names read-only. All names: Analytics → People Involved → **Host Names**. |
| **Hosts involved** | Appears below **Own production** once it is ticked (since 2026-11-04; called *Number of involved people* until 2026-11-07): how many hosts take part in every episode, 0-999. Counts once per year in Analytics → [People Involved](./ANALYTICS.md), however many episodes aired; the guests of a single episode are entered under Extras → People Involved (**Guests involved**) and added on top. Removing the tick keeps the number, it just stops counting. With **Host names** (since 2026-11-24) the field counts the names.  After the show has ended: Extras → People Involved (since 2026-12-02). |
| **Autoloading Playlist** | Attach a playlist to fill every episode automatically. See [Autoloading Playlists](./AUTOLOADING_PLAYLISTS.md). |
| **Who** | Additional hosts beyond the primary one set under What. |
| **Archiving** | Producer, CBA account, the cba.media defaults and automatic archiving of the show (read-only in Edit Episode since 2026-11-04). See [Archiving](./ARCHIVING.md). Since 2026-11-03. |
| **Style** | Background colour, text colour, show image (visible only here for one-off shows; for recurring shows these stay constant across episodes). |

> **Operator tip.** If you are about to fill in the same name,
> hosts, colours, and autoloading playlist as last week, stop
> and check the **Templates** dropdown first. If the template
> exists, picking it pre-fills six of the seven sections in
> one click. If it does not, create it now via the **Save as
> Template** button at the bottom of the section.

### Why the form rejects your save

Common reasons:

| Error | Cause |
|---|---|
| "Cannot schedule overlapping shows." | Another show already occupies one or more seconds of the slot. RASTATIME does not allow overlapping shows. Since 2026-12-10 a second line names the conflict: date and times of the episode, the show in the way and its times. |
| "Start time must be in the future." | One-off shows must start at least 1 minute from now. |
| "End time must be after start time." | Self-explanatory; check duration and end date. |
| "You are not allowed to schedule show *X*." | You tried to add content to a show you are not a host of. DJs schedule into the shows they host; Program Managers and Admins into every show. |

If the form rejects with a generic "Save failed" toast and no
visible per-field message, check the operator log
(`C:\rastatime\logs\error.log`). RASTATIME 2026-05-17 added
diagnostic logging for the sub-form pass/fail state so
"validateShowForms FALSE: what=1 when=0 …" should appear,
pointing at the offending sub-form.

---

## 3. Editing an existing show

Click the show → context menu → choose an action.

### Action menu

| Action | Effect | Available when |
|---|---|---|
| **Schedule Tracks** | Open the show-builder to add / remove / re-order items. | Always |
| **Apply Template** | Stamp a [Show Template](./SHOW_TEMPLATES.md) onto this show; replaces the form fields. | Future shows only |
| **Save as Template** | Save the current show settings as a new template. | Always |
| **View** | Read-only view of the show's metadata + schedule. Each row's *Start* and *Length* are the laid-out schedule row (Length = cue-out minus cue-in, as in the show builder; since 2026-10-23); the totals at the bottom are the laid-out content length (incl. cue points and crossfade overlaps) against the show's duration. | Always |
| **Extras → Teasers** | Since 2026-11-10 in the submenu **Extras** (with Archive Online, People Involved and, since 2026-12-02, Category).  The jingles that announce this show - change types, unlink, link more; see [Teaser Automation](./TEASERS.md). Since 2026-10-16. | Admin / PM |
| **Extras → Archive Online** | Title, teaser, description and image of this one episode, before or after it aired, and "Archive online now" to cba.media; see [Archiving](./ARCHIVING.md). Since 2026-11-03 (first named *Episode...*). | Admin / PM / hosts of the show (archiving: Admin / PM) |
| **Extras → People Involved** | Two parts.  **The show (all episodes)**: **Own production**, **Host names** and **Hosts involved** - the same values as in Edit Show → What, here also for a show that has ended (since 2026-12-02); names and hosts appear while Own production is ticked.  They belong to the show: a change applies to all its episodes, past ones included, and to the reports of every year.  **This episode**: the guests of this one episode (**Guests involved**, 0-999), counted on top of the show's hosts in Analytics → [People Involved](./ANALYTICS.md).  Since 2026-11-10 (before, the guests were part of Archive Online). | Admin / PM / hosts of the show (the values of the show: Admin / PM; hosts see them read-only) |
| **Extras → Category** | The category of the show - free text with the categories in use as suggestions, as in Edit Show - also for a show that has ended, when Edit Show is no longer offered (since 2026-12-02).  It belongs to the show: a change applies to all its episodes, past ones included, and to Analytics → [Programme Minutes](./ANALYTICS.md) of every year. | Admin / PM |
| **Edit → Edit Episode** | Edit only this one episode of a recurring show. An episode edited this way offers only **Edit Episode**. | Recurring shows only |
| **Edit → Edit Show** | Edit the show definition (name, time, repeats, etc.). A one-off show shows **Edit Show** directly. | Future or current shows |
| **Cancel Show** | End the show *now* — only meaningful for the currently-playing show. | Current show only |
| **Delete** | Remove a one-off show. | One-off shows, future only |
| **Delete → Delete Episode** | Remove only this one episode of a recurring show. An edited episode offers only **Delete Episode**. | Recurring shows, future only |
| **Delete → Delete Episode and All Following** | Remove this episode and every later one; the series ends before it. | Recurring shows, future only |
| **Clear Schedule** | Wipe the show's scheduled content but keep the empty slot. | Future shows only |

> **Why "Edit Show" vs "Edit Episode".** A weekly show is one
> *definition* with many *episodes*. Editing the definition
> changes every future episode (e.g. moving the show from
> Mondays to Tuesdays). Editing a single episode creates a
> per-episode override (e.g. this one week, the host is
> different). The episode override survives the next
> definition edit but does not propagate to siblings.
> (*Edit Episode* / *Delete Episode* were called *Edit Instance* /
> *Delete Instance* until 2026-11-10.)

### Changes apply from the edited episode on (since 2026-12-29)

**Edit Show**, opened from an episode of a repeating show, fills in the
date of that episode as start date, at the series time; a line below the
date says what that means.  What you change under **When** and
**Repeats** - date, time, length, weekdays, repeat type, months - applies
**from that start date on**:

- **Upcoming episodes before the start date stay as they are.**  They
  are not deleted and not moved, and the overlap check does not look at
  their dates.  They remain episodes of the show - name, hosts, colour
  and the other values of the show still apply to them - but later
  changes of date, time or repeats no longer reach them.  Change or
  remove such an episode on its own with **Edit Episode** or **Delete
  Episode**.
- **Episodes from the start date on take the change.**  They are updated
  in place when the rhythm stays (same weekdays and repeat type, start
  date on a date of the series); content scheduled into them moves with a
  new start time.  With another repeat type or weekday, or a start date
  that is not a date of the series, they are deleted and created anew
  from the start date on, under the two rules of the next section.
- **Nothing changed under When and Repeats** - for example only the
  description or the hosts - is no change of the series; it does not
  matter from which episode you opened the dialog.
- To change the whole upcoming series, open **Edit Show** from its next
  episode, or set the start date back to that episode.

Example: a show every 2 weeks is to run 15 minutes longer from
13 January on, and on 30 December another show follows it directly.  Open
**Edit Show** from the episode of 13 January and change the end time: the
episode of 30 December keeps its length, every episode from 13 January on
gets the new one.

Not covered: moving or resizing an episode with the mouse in the calendar
(as before, that concerns this one episode), and switching **Repeats** on
or off (as before, that rebuilds the show).

Until 2026-12-29 a later start date meant "the series begins later": the
upcoming episodes before it were deleted.

### Deleted episodes when you edit the show (since 2026-12-10)

Some changes in **Edit Show** delete the future episodes from the
start date on and create them anew: a **start date** that is not a date
of the series for a show that repeats every 2, 3 or 4 weeks or monthly,
a different **repeat type**, and switching **repeats** on or off (which
concerns all future episodes).  Two rules apply to such a change:

- **Every date is checked.**  If a new episode would overlap another
  show, the form refuses with "Cannot schedule overlapping shows" and
  names the date - also on a date where you had deleted the episode
  (for example to make room for a special).  Move the start date or
  the special first.
- **Deleted episodes stay deleted.**  An episode removed with
  **Delete → Delete Episode** is deleted again on the same date after
  the save, so it does not come back in a free slot either.

When the show's first episode lies in the past, the dialog fills in an
episode of the series as start date, at the series time - the episode you
opened it from (see above), otherwise the next one, not a one-off or
delayed episode of the same show (since 2026-12-10).  Leaving
that date unchanged is not a new start date: the episodes are updated in
place.  Before, saving a show that repeats every 2, 3 or 4 weeks or
monthly recreated all its future episodes in that case, and content
scheduled into them was lost.

A show that repeats **monthly by weekday** (for example every 4th
Thursday) no longer recreates its episodes when you save it without a
new start date (since 2026-12-10): the episodes are updated in place,
deleted episodes and scheduled content stay.  Before, every save
deleted and recreated all future episodes of such a show, and deleted
episodes came back.

Until 2026-12-10 such an edit could bring a deleted episode back on
top of another show: the check skipped the date because of the
deleted episode, the save created the episode anew.

### What "Edit Episode" cannot do

- Cannot apply a Show Template. Templates only apply to entire
  shows because stamping a template onto one episode would
  either silently propagate to siblings (violating the one-way
  stamp model) or have no effect on them (which would mislead
  the operator). RASTATIME 2026-05-19 suppresses the Templates
  section in the Edit-Episode form for this reason.
- Cannot change the start/end of the episode to a time outside
  the parent show's repeat pattern.
- Cannot change the **Archiving** section: it shows the show's values
  read-only (since 2026-11-04).  This episode's description and image
  are edited in **Extras → Archive Online**, its guests in **Extras →
  People Involved**.

---

### What "Edit Episode" can change since 2026-11-03: the autoloading

The **Autoloading Playlist** section of the episode form is editable.
**Use the show's autoloading settings** (ticked by default) keeps the
episode on the show's playlist, intro, outro and repeat setting.  Untick
it and the fields below apply to this episode only - a different
playlist, no autoloading at all, another intro or outro.  **Repeat of
show** stays a setting of the show.

The rule **"only before the fill"**: the autoloading build runs about an
hour before the start.  Once the episode is filled, the section shows a
note and can no longer be changed; clear the episode in the Show
Builder and it is filled again with the current settings.

---

## 4. Recurring shows

A recurring show is one definition with many episodes eagerly
materialised out to a configurable horizon (default ~3 months).

### Creating a recurring show

In the **When** section, tick **Repeats**. Three sub-fields appear:

| Field | Meaning |
|---|---|
| **Repeat Type** | Weekly / Bi-Weekly / Tri-Weekly / Monthly. |
| **Select Months** (since 2026-10-14) | Monthly repeats only: tick the months in which the show takes place, all twelve by default. Untick July and August for a summer break, or keep every third month for a quarterly show. Combined with *Repeat By* (day of the month / day of the week). Deselecting a month on an existing show removes its future episodes in that month. |
| **Days** | Which days of the week (for Weekly / Bi-Weekly / Tri-Weekly). |
| **End Date** | Optional — when the recurrence stops. Leave blank to recur indefinitely. |

> **Operator tip.** A monthly show that recurs "on the third
> Friday" is *not* directly supported. The closest is "weekly,
> Friday, but linked to a 4-week cycle" — easier to schedule
> the four monthly occurrences as one-off shows.

### Editing a recurring show

- **Edit Show** changes the definition: every future episode
  picks up the change. Past episodes stay as they were.
- **Edit Episode** creates a per-episode override (see
  above).
- **Delete Episode** removes only that one episode.
- **Delete Episode and All Following** removes this episode and
  every later one of the series.
- **Undo after deleting** (since 2026-10-28): a delete from the
  calendar's menu does not reach the server at once. The show
  disappears from the calendar and a toast at the bottom of the
  page counts down ten seconds with an **Undo** link. Click it and
  the show comes back untouched; let the countdown run out and the
  delete is carried out as before. Closing the page inside the ten
  seconds still sends the delete. *Cancel Show* for the show on
  air is not delayed, it acts at once as it always did.

> **How it works under the hood.** Recurring shows write one
> `cc_show` row + one `cc_show_days` row per repeat-day +
> `cc_show_instances` rows for every materialised
> occurrence. The materialisation horizon is configured under
> Settings → General Preferences. Extending the horizon is
> O(N) on existing recurring shows; the upgrade runbook
> covers how to handle this.

---

### Repeat of another show (since 2026-10-18)

> **Not a counter since 2026-11-16.**  This setting only copies content.
> Whether a show counts as a repeat in Analytics → Programme Minutes
> depends on its **Show Type** (*Counts as repeat*) - the same for People
> Involved and the automatic CBA archiving.

Many shows air once and are repeated once, on a different weekday
or in a different week.  Open the repeat's **Edit Show** form,
section **Repeat** (right above Autoloading Playlist), and pick the
original under
**Repeat of show**.  From then on every episode of the repeat is
filled automatically:

- **Which shows the list offers** *(since 2026-10-27)*: every show
  that is still to come or on air now, and a show that has already
  aired (within the last 60 days) only if its last episode can be
  repeated completely - tracks only, or its recording is imported.
  A past live show without a recording is not offered: pick the
  original before it airs.  A source that is already stored stays
  selectable.
- **When**: shortly before the repeat starts (about an hour, the
  same lead as the autoloading build), not at the end of the
  original - so corrections made to the original after it aired are
  carried over.
- **What**: the content of the original's **last ended** episode -
  files and webstreams in their order with the aired cue points and
  fades, jingles included.  The autoloading playlist fills the
  remaining time afterwards.
- **Live inputs and webstreams** *(since 2026-10-20, webstreams since
  2026-10-21)*: when the original is recorded
  and **Copy Show Recordings into Library** is on (Settings → Local
  Machine → Show Recording), every line-in or webstream row of the
  original is replaced by the matching slice of its recording - cue in and cue out
  are the row's offsets from the show start, so the repeat plays
  exactly what went out live between the tracks.  An original without
  any rows (a pure live show) is repeated from the recording alone.
  The fill waits for the recording to be imported, but not past five
  minutes before the repeat starts; without a recording a webstream is
  copied as a live row and a line-in is left out, as before.  The recording is protected from deletion while
  a pending repeat needs it.
- **If the original has not aired yet** (first week, cancelled
  episode): the repeat is left to its autoloading playlist.
- **Length**: a shorter repeat is cut at its end like any
  overbooked show; a longer one is topped up by its autoloading
  playlist.
- **Chains** are allowed (C repeats B, B repeats A); a loop is
  refused when you save.  "Repeat of show" cannot be combined with
  **Link**.
- **Deleting a track** that the original aired is refused while a
  repeat still waits for it ("still needed for the repeat ... on
  ...").  A file that disappeared from disk outside RASTATIME is
  skipped and counted.

In the calendar a repeat carries a **repeat icon** (two arrows,
since 2026-10-21) instead of the red "empty" or "partially filled"
mark, like the clock of an autoloading show - it is filled on its
own; hover the icon for the original's name.

**View Show** on a filled repeat says "Repeat of show A from
<date> at <time>" and, if rows were skipped, how many.  An episode
that already has content (filled by hand) is never overwritten.
Live shows that were recorded cannot be repeated this way yet
(stage 2, see BACKLOG).

## 5. Drag-and-drop

Two kinds of drag are supported on the calendar:

### 5.1 Move a show

Click and drag any future show block to a different time / day.

- The show snaps to the grid interval chosen in the dropdown at
  the top left of the time grid (1, 5, 10, 15, 30 or 60 minutes;
  10 minutes unless you picked another, saved per user).
- The drag respects the no-overlap rule: dropping onto an
  occupied slot is rejected with a red flash.
- For a recurring show, only *this episode* is moved — the
  rest of the series stays.

### 5.2 Resize a show

Hover the bottom edge of a show; the cursor turns into a
double-arrow. Drag down to lengthen, up to shorten.

- It snaps to the same grid interval as a move.
- A resize cannot push the show past a neighbouring show
  (would overlap) or below 5 minutes (the minimum show
  duration).

### What cannot be dragged

- Past shows (cannot retroactively change history).
- The currently-on-air show (use **Cancel Show** instead).
- Any show, unless you are a Program Manager or Admin (DJs
  do not move or resize shows).

---

## 6. The calendar context menu — full reference

Right-click any show:

| Group | Items |
|---|---|
| Content | Schedule Tracks, Clear Schedule |
| Editing | Edit Episode, Edit Show, Apply Template, Save as Template |
| Lifecycle | Cancel Show (current only), Delete (one-off shows), Delete Episode, Delete Episode and All Following |
| Info | View Show, View Recorded File (if a recording exists) |
| Extras | Teasers, Archive Online, People Involved, Category |

The menu adapts to the show's state — e.g. **View Recorded
File** only appears after the recording finished writing.

---

## 7. The Now Line

A thin red line crosses the calendar at the current time. The
line updates every minute. Shows fully to the left of the line
are past; shows the line is currently crossing are on air.

> **Operator tip.** If you are debugging "why is the wrong
> show playing now" — eyeball the now-line against the
> calendar. The on-air show is whichever block the now-line
> intersects. If there is no block, the [Auto DJ](./AUTO_DJ.md)
> takes over (if enabled) or fallback / silence plays.

---

## 8. Bulk operations

Calendar → **Bulk Actions** dropdown at the top-right:

| Action | Effect |
|---|---|
| **Apply Template to selected shows** | Tick multiple future shows on the grid; the bulk action restamps each from the same template. |
| **Delete selected shows** | Delete each selected show. Confirmation summary lists each one. |

For larger reschedules (e.g. "shift everything next week one
hour later because of daylight-saving"), the calendar does
not currently support a bulk-shift action. The workaround is
to define the shifted week as a separate Show Template and
apply it.

---

## 9. Frequently-asked

### "I scheduled a show but nothing plays at the start time."

Three possibilities:

1. The show is empty (fill bar shows 0 %). Open Schedule
   Tracks and add at least one item.
2. The show has an [Autoloading Playlist](./AUTOLOADING_PLAYLISTS.md)
   but the playlist is empty.
3. The **RASTATIME-PLAYOUT** service is not running. Check
   with `Get-Service RASTATIME-PLAYOUT`. See
   [`CRASH_RECOVERY`](../operator/CRASH_RECOVERY.md) if so.

### "Can a show contain another show?"

No. Shows are flat. A show contains schedule items (tracks,
smart blocks, webstreams, line-ins). To group related content,
use a playlist (which can be nested inside another playlist
via reference).

### "Can two shows overlap if they are different DJs?"

No. The "no overlap" rule is station-wide because there is
only one output. To handle "two simultaneous productions",
use two output streams: each show targets a specific stream.

### "What is the maximum show duration?"

Technically 24 hours. Operationally you should split anything
over a few hours into multiple shows — the show-builder is
designed for shows of typical duration (15 min – 4 h).

### "What happens on the night the clocks change?"

Shows are defined in local time and stay at their local time: a show
at 08:00 runs at 08:00 on both sides of the change.  A show that runs
*across* the change ends at its local end time: "22:00 for 8 hours"
ends at 06:00 on the autumn night (nine real hours, the autoloading
fills the extra hour) and at 06:00 on the spring night (seven real
hours).  There is no gap and no overlap with the following show.
Inside the transition hour itself (02:00–03:00): a show that would end
at a time that does not exist in spring ends an hour later; a show that
lies entirely in the skipped hour keeps its duration; an end time that
occurs twice in autumn is taken at its first occurrence.  Since
2026-10-16; before, a show across the change ended an hour early
(autumn) or an hour late (spring).

### "Can I import / export the calendar as ICS?"

Yes — read-only ICS export at `/Calendar/ics/format/ics`.
Useful for syndicating the public programme schedule to a
website or another calendar system. Import is not supported.

---

## Where to go next

* [Show Templates](./SHOW_TEMPLATES.md) — stop typing the same
  show settings every week.
* [Autoloading Playlists](./AUTOLOADING_PLAYLISTS.md) — let
  shows fill themselves from a playlist.
* [Auto DJ](./AUTO_DJ.md) — let the system fill calendar gaps
  for you.
* [Record-per-Show](./RECORD_PER_SHOW.md) — capture what went
  on air to a file.
