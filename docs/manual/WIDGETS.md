# Public Embed Widgets

> **Where you are in the manual.** This chapter covers the
> drop-in widgets that an external website (your station's
> public homepage, a partner site, an info screen) can
> embed via a plain `<iframe>`. The widgets pull from
> RASTATIME's live data and require no login — they are
> designed to be visible to the public.  The **Widgets**
> pages in RASTATIME (embed codes, widget settings) are for
> Program Managers and Admins; Guests and DJs do not see the
> menu (since 2026-10-25).

RASTATIME ships a small family of HTML widgets that
external sites can embed to show what is currently on
air, what is coming up next, the weekly programme, and so
on. Each widget is a self-contained iframe URL that you
drop into your homepage's HTML.

This chapter is the operator reference: which widgets
exist, what URL parameters they accept, and how to embed
them on an external site.

---

## 1. The widget family

| Widget | URL | Purpose |
|---|---|---|
| **Now Playing — Show** | `/embed/now-playing-show` | Two-line text widget. Current show name + remaining duration; next show name + start–end times. |
| **Now Playing — Track** | `/embed/now-playing-track` | Two-line text widget. Current track "Artist - Title" + remaining duration; next track + start–end times. |
| **Next Shows** | `/embed/next-shows` | List widget. Show title + chronological list of upcoming episodes of one recurring show. |
| **Latest Shows** | `/embed/latest-shows` | List widget. Show title + reverse-chronological list of most recent past episodes of one recurring show. |
| **On Air Today** | `/embed/on-air-today` | Day-grid widget. Header band + today's current + upcoming shows, each row "HH:MM – HH:MM   Show name (link)". |
| **Weekly Schedule** | `/embed/weekly-program` | Seven-day tab widget. Header with ◀ / ▶ week-navigation + date-range label; day tabs; per-tab row list with HH:MM – HH:MM + show name (link). Optional background-image via `?bg=URL`. |
| **Multi-View Schedule** | `/embed/multi-view-schedule` | Calendar-style widget powered by FullCalendar 6 (locally hosted). Operator-switchable Day / 2-Day / Week views via in-widget buttons or `?view=`. Show slots coloured from `cc_show.background_color`. Click → modal with show description + URL button. Auto-scrolls to the now-line. |
| **Track History** | `/embed/track-history` | Recent-track playout log (last 7 days). HTML5 date-picker + time-picker + Now button + pagesize dropdown (10/20/50/100). Rows show "HH:MM - HH:MM Artist - Title"; click → modal with show context + URL link. Load-more button capped at 1000 rows total. |
| **Stream Player** | `/embed/player` | Listen-live button with now-playing / next lines and a volume slider. Card and full-width bottom-bar layouts. Picks the first browser-decodable stream, falls back if one is down. |
| **Song Request** | `/embed/song-request` | Listener request widget: a search box over the whole song request pool, a list of its first 500 tracks, a **Request** button per track. Set-up and request shows: [Song Requests](./SONG_REQUESTS.md). |

More widgets are planned (see [BACKLOG.md](../../BACKLOG.md)).

**Language.**  Since 2026-10-25 all widgets use the **station
language** (Settings → General → Default Language), not the
language of the visitor's browser: dates, month and weekday
names and their abbreviations, the date order, and the buttons
(Today, Day / 2 Days / Week).  Only the date and time pickers of
the Track History widget are drawn by the browser itself and
keep the visitor's format.  A changed station language shows
with the next load of the widget (after the `cache` time at the
latest).

---

## Automatic height (since 2026-11-12)

An iframe needs a height, and a fixed height never fits every screen:
on a phone the rows wrap and the bottom is cut off, a day with many
shows does not fit, and `?limit=` or covers make a widget taller than
its frame.  Every embed code on the **Widgets** pages therefore has a
second line:

```html
<iframe src="https://your-station.example/embed/weekly-program"
        width="100%" height="670" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 670px;">
</iframe>
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

The same line lets widgets with `theme=auto` take the light or dark of the page behind them (section 11).

With the script line the widget tells the page how tall its content
is and the iframe follows it, also when the content changes (another
day tab, **Load more**, a longer list, a narrower screen).  Without the
line the iframe keeps the `height` of the code, exactly as before; that
height also stays the fallback for visitors without JavaScript.

- **Once per page is enough.**  The script finds every widget iframe of
  your RASTATIME host on the page, older embed codes without the line
  included: they keep their width and get the automatic height.
  Including the line several times does no harm.
- **Width:** `width="100%"` with a `max-width` lets the widget follow a
  narrow screen; the embed codes use this form since 2026-11-12.
- **Per widget:**

  | Widget | Height with the script line |
  |---|---|
  | Now Playing, Next / Latest Shows, On Air Today, Player card, Song Request | as tall as the content |
  | Weekly Schedule | the whole selected day, without a scrollbar of its own (before: a 520 px box) |
  | Multi-View Schedule | 80 % of the visitor's window height (400 to 1000 px): a time grid is 24 hours tall, the hours scroll inside as before |
  | Track History | every loaded row; **Load more** makes it taller |
  | Player bar | keeps the height you give it (56 px) |

  The dialogs of Multi-View and Track History open in the part of the
  widget the visitor sees, even when the widget is taller than the
  window.
- **Opt out** a single iframe with `data-rt-autoheight="off"`.
- **What the script does:** it reads messages from your RASTATIME host
  only, sets the height of that host's widget iframes and tells each
  widget which part of it is visible.  It sets no cookies and loads
  nothing else.
- **Your website has to allow the script** like the frame (section 13):
  a CMS that removes `<script>` from articles needs a module or template
  that keeps it (Joomla: a *Custom* module whose editor does not filter
  scripts), a cookie consent tool has to release the RASTATIME host for
  scripts as well, and a `Content-Security-Policy` of your website needs
  the host in `script-src` too.

---

## 2. Now Playing — Show widget

Drop-in iframe:

```html
<iframe src="https://your-station.example/embed/now-playing-show"
        width="100%" height="50" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 340px;">
</iframe>
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

### What it shows

Two lines, each with a name on the left and a time on the right:

```
Morning Show                                              -25:14
Music Hour                                          10:00 - 11:30
```

- **Line 1**: current show name + countdown to end (`-MM:SS` or `-H:MM:SS`)
- **Line 2**: next show name + its `HH:MM - HH:MM` window

The countdown updates every second on the client side, so
the display looks smooth. The underlying data refreshes
every 60 seconds (configurable — see §7).

### URL parameters

| Param | Values | Default | Effect |
|---|---|---|---|
| `theme` | `auto`, `dark`, `light` | `auto` | Text colour. `auto` follows the embedding page (section 11), else the browser's `prefers-color-scheme`. Background is always transparent. |
| `cache` | integer seconds, 10–3600 | `60` | Server-side HTTP cache TTL. Lower = fresher data + more backend hits. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | What to do with show / track names wider than the 340 px widget. `ellipsis` truncates with `…`; `marquee` scrolls left over 24 s so the operator can read the whole title. |
| `timezone` | any standard timezone (`Europe/Berlin`) | station default | All times rendered in this zone. |

> **Note.** The widget body is capped at **340 px wide** to fit
> common sidebar layouts on station websites.  Set the iframe
> width to 340 in the embedding HTML for a flush fit; a wider
> iframe will show white space around the widget.  (Next-Shows /
> Latest-Shows widgets are capped at 300 px — they serve a
> narrower sidebar use-case.)

---

## 3. Now Playing — Track widget

Drop-in iframe:

```html
<iframe src="https://your-station.example/embed/now-playing-track"
        width="100%" height="50" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 340px;">
</iframe>
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

### What it shows

Same two-line layout as the show widget, but for tracks:

```
The Beatles - Hey Jude                                    -02:14
Pink Floyd - Comfortably Numb                       16:00 - 17:30
```

- **Line 1**: current track `Artist - Title` + countdown to end
- **Line 2**: next track `Artist - Title` + its `HH:MM - HH:MM` window

If a track has no artist metadata, only the title is shown
(and vice versa). If neither is available, the line shows
"No track playing" / "No upcoming track" in muted style.

### URL parameters

Same as the show widget — see §2.

---

## 4. Next-Shows / Latest-Shows widgets

Sister widgets that list multiple episodes of **a single recurring
show** rather than the "what is on right now" envelope of the two
Now-Playing widgets.  Useful for a show-detail page on your station
site: drop the widget in the sidebar and listeners see the next four
episodes (or the last three, depending on which widget you embed).

Drop-in iframe (next shows):

```html
<iframe src="https://your-station.example/embed/next-shows?show_id=42"
        width="100%" height="140" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 300px;">
</iframe>
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

Drop-in iframe (latest shows):

```html
<iframe src="https://your-station.example/embed/latest-shows?show_id=42"
        width="100%" height="120" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 300px;">
</iframe>
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

### Next and Latest Shows side by side

On a show page both widgets fit next to each other, as in the preview
on the settings page.  When the column is too narrow, Latest Shows
moves below Next Shows:

```html
<div style="display: flex; flex-wrap: wrap; gap: 2em; align-items: flex-start;">
  <div style="flex: 1 1 260px; max-width: 300px;">
    <iframe src="https://your-station.example/embed/next-shows?show_id=42"
            width="100%" height="140" frameborder="0" scrolling="no"
            style="border: 0; background: transparent;"></iframe>
  </div>
  <div style="flex: 1 1 260px; max-width: 300px;">
    <iframe src="https://your-station.example/embed/latest-shows?show_id=42"
            width="100%" height="120" frameborder="0" scrolling="no"
            style="border: 0; background: transparent;"></iframe>
  </div>
</div>
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

- Each widget is at most 300 px wide and shrinks to 260 px before the
  two wrap: side by side from a column width of about 550 px
  (2 × 260 px plus the `2em` gap), below each other under that.
  Change `260px` to move that point.
- The script line is needed only once per page, also with several
  widgets.
- The preview on the settings page uses `theme=dark`; this code
  follows the page (`theme=auto`).  Add `&theme=dark` to both `src`
  addresses for a fixed look.
- A heading per widget goes into the inner `<div>` before the iframe,
  for example `<h4>Next episodes</h4>` - or let the widget show its
  own heading (see *Own heading and number of episodes* below).
- Some website editors remove `style` attributes or add `sandbox=""`
  to an iframe: insert the code in the code view or with a custom HTML
  module and check the page source after saving (see
  *Troubleshooting*).

### What it shows

```
Morning Show
Tue 21 May                                  06:00 - 08:00
Wed 22 May                                  06:00 - 08:00
Thu 23 May                                  06:00 - 08:00
Fri 24 May                                  06:00 - 08:00
```

- **Title row**: the show's name from `cc_show.name`, or an own
  heading text (see below); can be hidden (setting **Show a
  heading**, or `?title=0` for one embed)
- **Font size and text colour**: settings **Font size (px)**
  and **Text color** (colour picker; **Theme colors** empties
  the field and the theme decides again), per embed `?size=`
  and `?color=` (since 2026-11-10)
- **Bold text**: setting **Bold text**, per embed `?bold=1`
  (since 2026-11-10)
- **Font**: setting **Font** - System font (default), Archivo,
  Arial, Verdana, Georgia, Times New Roman, Monospace; per
  embed `?font=`.  Archivo (SIL Open Font License) is served
  from `public/fonts/archivo` on this server, so the widget
  sends no request to a font CDN (since 2026-11-10)
- **Background colour**: setting **Background color**
  (colour picker; **Transparent** empties the field and the
  embedding page shows through again), per embed `?bgcolor=`
  (since 2026-11-10)
- **List rows**: one line per episode, the date on the left,
  `H:MM - H:MM` on the right
- **Date format** (since 2026-11-10): chosen under Settings →
  Widgets → Next/Latest Shows → **Date format**, for both
  widgets.  Four variants, written in the station language
  (Settings → General → Default Language); the German
  examples: `Di., 15. Dez.` (default), `Di, 15. Dez`,
  `Di, 15.12.`, `15.12.` - in English `Tue, Dec 15`,
  `Tue, Dec 15`, `Tue, 12/15`, `12/15`.  The dropdown shows
  each variant in the station language.
- Date and time are written by the server, in the station
  timezone or `?timezone=`.  The rows are therefore complete
  even where the embedding page blocks scripts (some CMS
  editors add `sandbox=""` to an iframe by themselves); only
  the automatic refresh needs scripts - without them the list
  is updated when the page is loaded again.

The list refreshes every `cache` seconds (see §7).  When the topmost
row of a Next-Shows widget slips into the past (the show has
actually started), an early refresh fires within ~1 s so the widget
drops the row without waiting out the cache TTL.

### Own heading and number of episodes (since 2026-12-18)

Settings → Widgets → Next/Latest Shows has two settings per widget:

- **Heading text (Next Shows)** / **Heading text (Latest Shows)**:
  the text of the heading row, in the widget's own font, size and
  colour, instead of the show name (up to 60 characters).  `{show}`
  inserts the show name, for example `Next dates - {show}`.  Blank =
  the show name, as before.  The heading row appears only with
  **Show a heading** switched on (or `?title=1`).
- **Number of episodes (Next Shows)** / **Number of episodes (Latest
  Shows)**: how many episodes the widget lists, 1 to 20; blank = 4
  (Next) or 3 (Latest).

Both apply at once to every embed, also to the ones already on your
website.  Per embed, `?heading=` and `?limit=` override them, for
example:

```html
<iframe src="https://your-station.example/embed/next-shows?show_id=42&title=1&heading=Next%20dates&limit=6" ...></iframe>
```

In the address, write a space as `%20`; `{show}` works as it is or as
`%7Bshow%7D`.  `heading={show}` shows the plain show name although a
heading text is set.  A widget already open in a browser takes over
changed settings with its next refresh (see `cache`).

### Repeat dates (Next Shows, since 2026-12-18)

If other shows repeat this one (Edit Show → Autoloading → **Repeat
of show**, see [Calendar](./CALENDAR.md#repeat-of-another-show-since-2026-10-18)),
Next Shows can list their dates too, mixed in by start time and
marked with a small label between date and time:

```
Morning Show
Tue 21 May                                  06:00 - 08:00
Tue 21 May            Repeat                20:00 - 22:00
Wed 22 May                                  06:00 - 08:00
```

- Switch it on under Settings → Widgets → Next/Latest Shows →
  **Show repeat dates (Next Shows)** (off by default), or per embed
  with `?repeats=1` (`?repeats=0` turns it off for one embed).
- **Repeat label**: the text of the label, at most 40 characters.
  Empty = "Repeat" in the station language.
- A repeat of a repeat counts as well.  The `limit` counts the
  repeat dates too.
- Latest Shows never lists repeats.

### Catch-up links (Latest Shows, since 2026-12-18)

When your station sends its recordings to the catch-up player
RASTAREWIND (Settings → Local Machine → **Catch-up Export**, see
[24/7 recording, section 6.6](./RECORD_PER_HOUR.md#66-catch-up-export-to-rastarewind-since-2026-12-06)),
Latest Shows can link each past episode to it:

```
Morning Show
Mon 20 May              06:00 - 08:00   ▶ Listen again
Sun 19 May              06:00 - 08:00   ▶ Listen again
Sat 18 May              06:00 - 08:00
```

- Under Settings → Widgets → Next/Latest Shows enter the address
  of the page of your website that carries the RASTAREWIND player
  in **Catch-up page (RASTAREWIND)**.  Empty = no links.
- A link appears only for episodes RASTAREWIND holds in full: from
  the start of its window (00:00 station time, the number of days
  set for the export) up to the last hour delivered.  Older episodes
  and the one still running get no link.
- The link opens the page in the **same window** (the whole page,
  not only the iframe) with `#e=<episode>`; the player starts that
  episode.  An iframe with `sandbox` must allow
  `allow-top-navigation-by-user-activation`.
- **Catch-up link text**: at most 40 characters.  Empty = "Listen
  again" in the station language.
- `?rewind=0` turns the links off for one embed.
- **Only episodes playable in RASTAREWIND (Latest Shows)** (off by
  default, per embed `?rewind=only`): Latest Shows lists only the
  past episodes RASTAREWIND holds, each with its link; `limit` counts
  only those.  When none is left, the widget shows **Text when nothing
  can be heard again** (empty = "Nothing to listen again right now" in
  the station language).  With this mode, a weekly show shows about
  one or two episodes with a window of 7 days.
- While RASTATIME does not know what RASTAREWIND holds - no catch-up
  page, the export switched off, or its last report more than two
  hours old (an outage, or the backfill after the window was raised) -
  the widget shows the normal list, so it never turns empty because of
  the export.
- A newly ended episode appears in this mode only once its last hour
  is delivered to RASTAREWIND (with parts of 60 minutes up to about an
  hour later).

### URL parameters

| Param | Values | Default | Effect |
|---|---|---|---|
| `show_id` | integer (cc_show.id) | — | Identifies the show. Stable across renames and across recurring-episode changes — every episode of a recurring show shares this id. **Recommended over `show`.** |
| `show` | string (cc_show.name) | — | Fallback when `show_id` is absent.  Case-sensitive exact match — **matches every show that shares the name**, so a station with one "BBC News" show per weekday can list them all with a single `?show=BBC%20News` embed.  `show_id` wins when both are set. |
| `limit` | integer 1..20 | setting **Number of episodes** (4 next, 3 latest) | How many episodes to list.  Without the parameter the setting of the widget applies (since 2026-12-18). |
| `theme` | `auto`, `dark`, `light` | `auto` | Same as the two-line widgets — see §2. |
| `cache` | integer seconds 10..3600 | `60` | Same as the two-line widgets — see §7. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Behaviour of the show title when wider than 300 px. |
| `title` | `0`, `1` | setting **Show a heading** (on) | `0` hides the heading (e.g. on the show's own page), `1` shows it.  Without the parameter the setting under Widgets → Next/Latest Shows applies (since 2026-11-10). |
| `heading` | text, URL-encoded, up to 60 characters | setting **Heading text** of the widget (blank = the show name) | Own heading text for this embed; `{show}` inserts the show name, `heading={show}` shows the plain show name although a text is set.  Needs the heading to be shown (`title`) (since 2026-12-18). |
| `size` | integer px 10..32 | setting **Font size (px)** (14) | Font size of the whole widget; heading and rows scale with it.  Without the parameter the setting applies (since 2026-11-10). |
| `bold` | `0`, `1` | setting **Bold text** (off) | `1` sets the rows in bold (the heading one step heavier), `0` normal.  Without the parameter the setting applies (since 2026-11-10). |
| `font` | `system`, `archivo`, `arial`, `verdana`, `georgia`, `serif`, `mono` | setting **Font** (`system`) | Font of the whole widget.  `archivo` is served by RASTATIME itself (no font CDN), the others are on practically every device.  Without the parameter the setting applies (since 2026-11-10). |
| `color` | hex `rrggbb` (with or without `#`, `#` as `%23`) | setting **Text color** (empty = theme colours) | Text colour of the whole widget, overrides the theme colours; the empty-state text uses it at 70 %.  Without the parameter the setting applies (since 2026-11-10). |
| `bgcolor` | hex `rrggbb` (with or without `#`, `#` as `%23`) | setting **Background color** (empty = transparent) | Background of the whole iframe; without a colour the embedding page shows through.  Without the parameter the setting applies (since 2026-11-10). |
| `repeats` | `0`, `1` | setting **Show repeat dates (Next Shows)** (off) | Next Shows only: `1` also lists the dates of the shows that repeat this one, marked with the repeat label; `0` does not.  Without the parameter the setting applies (since 2026-12-18). |
| `rewind` | `0`, `1`, `only` | setting **Only episodes playable in RASTAREWIND** (off = `1`) | Latest Shows only: `0` turns the catch-up links off for this embed, `1` links the whole list, `only` lists only the episodes RASTAREWIND holds (since 2026-12-18).  Without a **Catch-up page** under Widgets → Next/Latest Shows there are no links, and `only` shows the normal list. |
| `timezone` | any standard timezone | station default | All times rendered in this zone. |

> **Tip.** Pick the show from the dropdown in the Settings page
> (next section) rather than typing the id by hand — the page
> shows a live preview and copies a ready-made iframe snippet with
> the id pre-filled.

### Modified / cancelled episodes

Single episodes that the operator moved or cancelled
(`cc_show_instances.modified_instance = TRUE`) are filtered out
of the list, matching the convention `Application_Model_Show::
getNextShows` uses on the internal Dashboard.  A single
postponed episode therefore does not leave a phantom row in
the public widget.

---

## 5. On-Air-Today widget

A compact day-grid widget that lists today's schedule from the
currently-airing show through the next few upcoming shows —
capped at the station's midnight so the widget never spills
into tomorrow's programme.

Drop-in iframe:

```html
<iframe src="https://your-station.example/embed/on-air-today"
        width="100%" height="250" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 340px;">
</iframe>
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

### What it shows

```
On Air Today                       ← header band
────────────────────────────────
16:00 - 16:30    Newslink           ← current row (bold)
16:30 - 17:00    Pages of History (EN)
17:00 - 17:30    L'Info Chez-Vous
17:30 - 04:00    Pages d'histoire
18:30 - 19:00    Choices (EN)
19:00 - 19:30    L'Info chez vous (FR)
```

- **Header**: the title set on the Widgets page (default "On Air
  Today"), or "On Air *<date>*" when a specific day is pinned via
  the `?day` parameter
- **Rows**: `HH:MM - HH:MM` on the left, show name on the
  right.  The currently-airing row is rendered in **bold**
  so the operator (and listener) sees at a glance which row
  is live right now.
- **Links**: a show with a configured **Show → Edit → URL**
  renders its name as a clickable link that opens in a new
  tab (`target="_blank" rel="noopener noreferrer"`).  Shows
  without a URL render as plain text.

The list refreshes every `cache` seconds (see §7).  When the
currently-airing row's end-time passes, an early refresh fires
within ~1 s so the bold highlight migrates to the next row
without waiting out the cache TTL.

### URL parameters

| Param | Values | Default | Effect |
|---|---|---|---|
| `limit` | integer 1..20 | `6` | Total rows (current + upcoming).  Default = 1 current + 5 upcoming. |
| `day` | `YYYY-MM-DD` | today | Pin a specific day (in the resolved timezone) to render historical or upcoming day overviews.  When omitted or equal to today, the widget filters out shows that have already aired; for any other day it lists every show whose start falls inside that day's 24-hour window. |
| `theme` | `auto`, `dark`, `light` | `auto` | Same as the other widgets — see §2. |
| `cache` | integer seconds 10..3600 | `60` | Same as the other widgets — see §7. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Behaviour of show names wider than 340 px. |
| `link` | `underline`, `plain` | `plain` | Link rendering for show names: `plain` (default) drops the underline so the names blend into the bold row text; `underline` opts back into the classic hyperlink affordance.  With `plain` the link affordance survives only through the cursor pointer on hover. |
| `timezone` | any IANA zone | station default | Defines "today" and renders all times in this zone. |

> **Day boundary.** "Today" is the station's calendar day —
> 00:00 to 24:00 in the station's timezone (or in `?timezone`
> when overridden).  A show that started yesterday 23:30 and
> is still on air at 14:00 today counts as the current row.
> A show that starts tomorrow 00:30 is **not** listed even if
> the `limit` would otherwise leave room — the cap is hard.

### Modified / cancelled episodes

Same convention as the Next-Shows / Latest-Shows widgets —
rows with `cc_show_instances.modified_instance = TRUE` are
filtered out so a single postponed / cancelled episode does
not leave a phantom row in the public widget.

### Settings page

**Settings → Widgets → On Air Today** hosts:

- **Title** (since 2026-10-25): the header text; blank = "On Air
  Today" in the station language.
- The empty-state label (default `No shows on air today`, falls
  back to the English default when blank).
- A live preview iframe on a dark backdrop.
- The ready-made `<iframe>` embed code with the station's
  absolute URL pre-filled.

No show picker — the widget pulls from the live schedule
for the whole station day automatically.

---

## 6. Weekly Schedule widget

A 7-day tab widget — the modernised replacement for the legacy
jQuery + Handlebars schedule embed.  Compact header with
◀ / ▶ navigation, day-of-week tabs, and a per-day row list of
shows.

Drop-in iframe:

```html
<iframe src="https://your-station.example/embed/weekly-program"
        width="100%" height="670" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 670px;">
</iframe>
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

### What it shows

```
◀  21 May – 27 May 2026                ▶            ← header band
MON  TUE  WED  THU  FRI  SAT  SUN                   ← day tabs
 21   22   23   24   25   26   27                      (today is circled)
─────────────────────────────────────────────────
06:00 - 08:00    Morning Show                       ← row list
08:00 - 10:00    Newslink                              (per active tab)
...
```

- **Header band**: ◀ button → previous week, week-range label
  centred (e.g. "21 May – 27 May 2026"; year-boundary windows
  show the year twice), ▶ button → next week.  Clicking a
  button updates the iframe URL's `week_offset` parameter in
  place via `history.pushState` and reloads — browser cache
  deduplicates back-and-forth navigation.
- **Day tabs**: 7 tabs (Mon … Sun in the station language).
  Today's tab is decorated with a subtle pill ring on the
  day-of-month number.  Clicking a tab swaps the visible
  panel — no network round-trip.
- **Row list**: per tab, one row per scheduled show.  Time
  on the left, show name on the right.  Names linked to a
  configured `cc_show.url` render as click-through links
  opening in a new tab.

### URL parameters

| Param | Values | Default | Effect |
|---|---|---|---|
| `week_offset` | integer -2..4 | `0` | Pin the rendered window to ±N weeks from the current week.  Default 0 = the current week, which starts on the day set under Settings → General → Week Starts On (since 2026-10-25; before, the window began with today).  Tight clamp (-2 / +4) because public-homepage use-cases rarely need a wider range; the ◀ / ▶ buttons disable at the boundary so the operator sees they've hit the limit. |
| `theme` | `auto`, `dark`, `light` | `auto` | Same as the other widgets — see §2. |
| `cache` | integer seconds 10..3600 | `60` | Same as the other widgets — see §8. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Behaviour of show names wider than the 400 px widget body. |
| `link` | `underline`, `plain` | `plain` | Show-name link rendering (see the On-Air-Today widget §5 for details — same convention). |
| `bg` | URL of an image | none | Optional background image (cover-positioned) instead of the default transparent fill.  Operator hosts the image themselves — typically on the station's own site.  Cross-origin image loads work fine for CSS backgrounds. |
| `bgcolor` | hex colour, e.g. `#222222` | none | Optional background colour as a hex string (3, 6, or 8 chars including alpha — e.g. `#fff`, `#112233`, `#11223388`).  Renders behind `?bg` when both are set (useful as a fallback while the image loads, or to fill transparent regions of a PNG).  Non-hex values are rejected for security. |
| `timezone` | any IANA zone | station default | All times rendered in this zone. |

> **Today's day-tab + active state.**  The day-of-week tab
> matching today's calendar date is filled with the
> accent colour (default LibreTime teal `#459B8F`) so the
> operator sees at a glance where they are in the week.
> The currently-active panel's tab gets an accent-coloured
> underline.  Hovering any tab or the ◀ / ▶ buttons lights
> up the same accent at low alpha as a subtle interactive
> cue.

> **Auto-scroll to the currently-airing show.**  When the
> active tab is today, the widget scrolls the show that
> is on air right now into the centre of the panel
> viewport — so the visitor lands directly on "what's
> playing now" instead of having to scroll past the early-
> morning programme.  The same show is marked with an
> accent left-border so the visitor can spot it after the
> scroll.  No-op when today has a programme gap (no
> currently-airing show), or when the active tab is any
> other day.

> **Width.** The Weekly Schedule widget body is **670 px wide**
> (raised from 400 px on 2026-05-25 per operator request — all
> fonts, paddings, and the day-panel max-height scaled
> proportionally).  The recommended embed snippet uses
> `width="100%"` with `max-width: 670px` and `height="670"` as
> the fallback; with the script line the height follows the
> selected day (see *Automatic height*).  Before 2026-11-12 the
> snippet in this chapter still said 400 × 560.
>
> **Phones.** Below 670 px the widget follows the iframe width; it
> fits a 350 px phone screen (iframe `width="100%"`).  Since
> 2026-10-25 time and show name use a smaller type (about 14 px
> instead of 19 px), so most names fit on one line; a very long name
> ends in an ellipsis.

### Modified / cancelled episodes

Same convention as the other widgets — rows with
`cc_show_instances.modified_instance = TRUE` are filtered out
so a moved / cancelled episode doesn't leave a phantom row.

### Settings page

**Settings → Widgets → Weekly Schedule** hosts the empty-state
label customisation ("No shows scheduled on this day" by
default), a live preview iframe on a dark backdrop, and the
ready-made `<iframe>` embed code with the station's absolute
URL pre-filled.

---

## 7. Multi-View Schedule widget

A calendar-style widget powered by **FullCalendar 6.1.10**
(locally vendored, no CDN dependency).  Three operator-
switchable views: **Day**, **2-Day**, **Week**.  Sits next to
the Weekly Schedule widget as a richer alternative: time-grid
layout with coloured show slots, a "now" indicator line,
auto-scroll to the currently-airing show, and a click-to-open
modal with show description + URL link.

Drop-in iframe (~600 px tall so the 24-hour grid fits
comfortably):

```html
<iframe src="https://your-station.example/embed/multi-view-schedule"
        width="100%" height="600" frameborder="0"
        scrolling="no" style="border: 0; background: transparent;">
</iframe>
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

### What it shows

```
Today  ◀  Fri 22 May 2026             ▶   [DAY 2DAY WEEK]   ← header
─────────────────────────────────────────────────────────
06:00  ┌──────────────────────────────┐
       │ Morning Show                 │  ← coloured slot
07:00  │ 06:00 – 08:00                │     from cc_show.background_color
       └──────────────────────────────┘
08:00  ┌──────────────────────────────┐
══════ │ Newslink                     │ ════ now-indicator line
       │ 08:00 – 08:30                │      (accent colour)
08:30  └──────────────────────────────┘
...
```

- **Header band**: **Today** button at the far left (snaps
  the view back to now and re-runs the auto-scroll), ◀ / ▶
  navigation, centred date-range label, and the view switcher
  (DAY / 2-DAY / WEEK).  The WEEK view starts on the day set
  under Settings → General → Week Starts On.
- **Time grid**: 24-hour, 15-min slots, 60-min hour labels.
  Now-indicator line in the accent colour.
- **Show slots**: rendered from `cc_show_instances` JOIN
  `cc_show`.  Background colour comes from the show's
  configured `background_color` (Calendar → Show → Edit →
  Style); empty colours fall back to a soft accent fill.
  The currently-airing show gets an accent ring.
- **Click**: opens a modal with the show's name, time
  range, description, and a click-through link to the
  show URL (if one is configured).

### URL parameters

| Param | Values | Default | Effect |
|---|---|---|---|
| `view` | `day`, `2day`, `week` | `day` | Initial view.  The visitor can still switch via the in-widget buttons; this only controls the starting state. |
| `theme` | `auto`, `dark`, `light` | `auto` | Same as the other widgets — see §2. |
| `clock` | `24`, `12`, `auto` | `24` | Time-of-day format on the hour axis, in show slots, and in the modal.  `24` forces `17:00`-style regardless of locale; `12` forces `5 PM`-style; `auto` lets FullCalendar pick from the resolved locale (so e.g. `en` gets AM/PM and `de` gets 24h). |
| `cache` | integer seconds 10..3600 | `300` (5 min) | Server-side HTTP cache TTL for the JSON event feed.  Higher default than the other widgets — the schedule rarely shifts mid-day and the payload is larger, so a 5-min cache is appropriate. |
| `bg` | URL of an image | none | Same as the Weekly Schedule widget — see §6. |
| `bgcolor` | hex colour | none | Same as the Weekly Schedule widget — see §6. |
| `timezone` | any IANA zone | station default | All times rendered in this zone; also defines what "today" means for the auto-scroll. |

> **Day-boundary semantics.**  The grid is 00:00 to 24:00
> in the resolved timezone.  Shows that span midnight
> appear in both days they overlap.

### Data feed

Internal JSON endpoint at `/Embed/multi-view-schedule-data`,
called by FullCalendar's lazy-loading callback for the
currently-visible date range.  Output shape matches
FullCalendar's documented event format:

```json
{
  "success": true,
  "events": [
    {
      "id": 620,
      "title": "Morning Show",
      "start": "2026-05-22T06:00:00+02:00",
      "end":   "2026-05-22T08:00:00+02:00",
      "url":   "https://...",
      "backgroundColor": "#1f8a70",
      "borderColor":     "#1f8a70",
      "textColor":       "#ffffff",
      "extendedProps": { "description": "...", "showId": 42 }
    }
  ]
}
```

Modified / cancelled episodes (`modified_instance = TRUE`)
are filtered out, matching the convention all the other
widgets use.

### Settings page

**Settings → Widgets → Multi-View Schedule** hosts:
- the operator-configurable empty-state label,
- a live preview iframe on a dark backdrop,
- ready-made `<iframe>` embed-code snippets for all
  three default views (Day / 2-Day / Week).

### Performance notes

- **FullCalendar locally hosted**: `/js/libs/fullcalendar/
  index.global.min.js` (~282 KB) + `locales-all.global.min.js`
  (~26 KB).  No CDN round-trip, no external network
  dependency, works behind corporate firewalls and in
  air-gapped environments.  See
  `frontend/legacy/public/js/libs/fullcalendar/VERSION.txt`
  for the pinned version + upgrade instructions.
- **CSS is bundled into the JS** by FullCalendar 6 (injected
  into `<head>` at runtime) — no separate stylesheet load.
- **Browser cache** absorbs the initial 308 KB hit after the
  first page-view of any visitor.
- **Lazy event-fetch**: FullCalendar requests events for
  exactly the visible date range, not the whole month —
  keeps each round-trip small.

---

## 8. Track History widget

Recent-track playout log — the visitor picks a day from the
last 7, chooses a page size (10 / 20 / 50 / 100), and the
widget renders the tracks that played in chronological-
descending order.  Click any row → modal popover with the
track's full metadata + show context + click-through link
to the show's URL when one is configured.

Drop-in iframe (~500 px tall to comfortably show 10 rows
plus header + load-more footer):

```html
<iframe src="https://your-station.example/embed/track-history"
        width="100%" height="500" frameborder="0"
        scrolling="no" style="border: 0; background: transparent;">
</iframe>
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

### What it shows

```
[2026-05-22 ▾] [22:30 ▾] [Today] [10 ▾]             ← header
──────────────────────────────────────────────
22:14 - 22:18   Leyya - Butter
22:09 - 22:12   78plus - Hurrycan
22:04 - 22:08   Pizzera & Jaus - Nochbarn
...
                  [ Load more ]                     ← footer
```

- **Header**: HTML5 date-picker (capped to last 7 days),
  HTML5 time-picker (upper-bound for which tracks to list),
  Now shortcut button (snaps BOTH date and time to the
  current wall-clock),
  and a page-size dropdown.  Changing any of them resets
  to page 1 and re-fetches.
- **Rows**: `HH:MM - HH:MM Artist - Title` — start + end
  time on the left in tabular numerics, then the artist /
  title in bold.  Title-only / artist-only tracks render
  with just the available field.  Empty-both rows are
  filtered server-side, as are tracks shorter than the
  `min_sec` threshold when the exclude-short filter is on.
- **Load more**: appends another page (same size) below the
  existing list.  Hidden when there are no more rows;
  disabled while a fetch is in flight.  Hard-capped at
  10 pages × 100 pagesize = 1000 rows total.
- **Scrolling**: the widget fills exactly the iframe height;
  when the rows do not fit (larger page size, Load more),
  the list scrolls with its own scrollbar while the header
  and the Load-more footer stay visible (since 2026-11-10).
  With the script line (see *Automatic height*) the iframe grows
  with the rows instead and the page scrolls.
- **Modal**: opens on row click with title, artist, time
  range, a **"Played in the show:"** caption + the show
  name, and an "Open show page →" button when the parent
  show has a configured URL.  The show name itself stays
  plain text — only the dedicated button is the click
  affordance.  When a webstream entry has no episode
  binding, the show-context block is hidden entirely.

### URL parameters

| Param | Values | Default | Effect |
|---|---|---|---|
| `date` | `YYYY-MM-DD` | today | Day to load.  Clamped to `[today - 6 days, today]` — values outside snap to the nearest valid bound rather than erroring. |
| `time` | `HH:MM` (24h) | now (today) / 23:59 (past day) | Upper-bound time-of-day.  The widget shows tracks that ended BEFORE this point, most recent first.  Default seeds the picker to "now" so the widget opens on the most-recently-played slice. |
| `pagesize` | `10`, `20`, `50`, `100` | `10` | How many tracks load per page.  The visitor can still change it in-widget; this only controls the initial state. |
| `exclude_short` | `0`, `1` | Preference (default `1`) | Drop tracks shorter than `min_sec` seconds — catches jingles / station IDs / silence-tail entries.  When the URL parameter is absent the operator-configured Preference (Settings → Widgets → Track History) wins. |
| `min_sec` | integer 1..3600 | Preference (default `60`) | Duration threshold in seconds for the exclude-short filter.  Only relevant when `exclude_short=1`. |
| `theme` | `auto`, `dark`, `light` | `auto` | Same as the other widgets — see §2. |
| `cache` | integer seconds 10..3600 | `60` | Server-side HTTP cache TTL for the JSON feed. |
| `bg` | URL of an image | none | Same as the Weekly Schedule widget — see §6. |
| `bgcolor` | hex colour | none | Same as the Weekly Schedule widget — see §6. |
| `timezone` | any IANA zone | station default | All times rendered in this zone. |

> **7-day cap rationale.**  The widget is meant for "what
> just played" curiosity, not a long-term archive.
> Operators with a deeper history-browser need would use the
> internal Playout History dashboard instead, which has no
> public-facing scope cap.

### Data feed

Internal JSON endpoint at `/Embed/track-history-data`,
called by the JS runtime on every date / pagesize change
and on Load-more.  Output shape:

```json
{
  "success": true,
  "tracks": [
    {
      "id": 820,
      "title": "Butter",
      "artist": "Leyya",
      "starts": "2026-05-22T20:55:36+02:00",
      "ends":   "2026-05-22T20:59:04+02:00",
      "show": {
        "id":    322,
        "name":  "Auto DJ",
        "url":   "",
        "color": "#919088"
      }
    }
  ],
  "hasMore":  true,
  "page":     1,
  "pagesize": 10,
  "dayLocal": "2026-05-22",
  "timezone": "Europe/Berlin"
}
```

Source: `cc_playout_history` LEFT JOIN `cc_files`
(track_title, artist_name) LEFT JOIN
`cc_show_instances` → `cc_show` for the show context.
**Six kinds of rows** land in the table:

1. **Scheduled file plays** (`file_id IS NOT NULL`) —
   title / artist live on `cc_files` and the JOIN picks
   them up directly.
2. **Scheduled webstream items** (`file_id IS NULL`,
   metadata-only) — written by
   `HistoryService::insertPlayedItem()` when Liquidsoap
   fires `notifyMediaItemStartPlayAction` for a
   `cc_schedule` item with `stream_id`.  Writes a
   synthetic "block" entry with `title =
   cc_webstream.description` (falls back to `name` if
   description is empty) and `artist =
   cc_webstream.name` so the slot is recorded even
   when the stream server sends no ICY data (operator
   example: title="Tägliche Event-Ansagen für die
   kommende Woche" / artist="Event Calendar").
3. **Scheduled line-in items** (`file_id IS NULL`,
   metadata-only — **RASTATIME-only**, requires
   migration 0047 column `cc_schedule.linein_id`) —
   written by `HistoryService::insertPlayedItem()` when
   Liquidsoap fires `notifyMediaItemStartPlayAction` for
   a `cc_schedule` item with `linein_id` (operator
   dragged a line-in from the Library into a show
   schedule, e.g. "Jabra-Mikro").  Writes a synthetic
   "block" entry with `title =
   rastatime_linein.description` (free-text context,
   e.g. "Drahtloses Bluetooth-Headset im Studio A",
   falls back to the short name when description is
   empty) and `artist = rastatime_linein.name` (short
   label, e.g. "Jabra-Mikro").  `linein_id` is read
   via raw SQL because the Propel ORM sources were
   generated before the RastaTime migration and don't
   know the column.
4. **Webstream tracks** (`file_id IS NULL`, metadata-
   only) — written by
   `HistoryService::insertWebstreamMetadata()` when
   Liquidsoap calls `/api/notify-webstream-data`.
   Per-track granularity: when the upstream stream
   forwards ICY-/Now-Playing metadata, each metadata
   change produces one row.  The two webstream paths
   coexist — operators see both the "block" entry for
   the whole slot AND any per-track entries inside.
5. **Live-Show sessions** (`file_id IS NULL`, metadata-
   only) — written by
   `HistoryService::ensureLiveShowLogged()` as a
   side-effect on every `/api/live-info(-v2)` call.
   Catches `cc_show_instances` rows with `time_filled =
   '00:00:00'` (= operator created the show slot but
   scheduled no items, so Liquidsoap auto-switches to
   master_dj for the slot duration).  `artist = "Live
   Show"` distinguishes this path from the manual
   Dashboard-switch path below.  Idempotent — guarded
   by an `instance_id + file_id IS NULL` lookup.
6. **Manual Dashboard source switches** (`file_id IS
   NULL`, metadata-only) — written by
   `HistoryService::insertLineInLog()` when the
   operator toggles a Master Source or Show Source
   switch in the Dashboard.  `artist = "Master Source"`
   for master_dj, `"Show Source"` for live_dj, so a
   future UI pass could differentiate the two.

For all six kinds the optional show binding (via
`instance_id`) drives the "Played in the show:" caption
in the modal.  The display label (used as `track_title`
for kinds 5 + 6) is operator-configurable under
**Settings → Widgets → Track History → "Line-Input
label"** (default `"Line Input"`).  Kind 3 uses the
per-line-in `name` from `rastatime_linein` instead,
which the operator sets in the Line-In Library.

### Settings page

**Settings → Widgets → Track History** hosts:
- The operator-configurable empty-state label,
- **Load more button text** — the caption of the Load-more
  button (empty = the translated default of the station
  language, e.g. "Mehr laden"; since 2026-11-10),
- An **Exclude short tracks** checkbox (default on) plus
  the corresponding **Exclude tracks shorter than (s)**
  threshold (default 60 s, shown only when the checkbox is
  on — same Auto-Expiry-style toggle as the podcast
  settings),
- A live preview iframe on a dark backdrop,
- Two ready-made embed-code snippets (pagesize 10 + 50).

Per-embed `?exclude_short=` and `?min_sec=` URL parameters
override the Preference for a specific iframe without
changing the global setting.

---

## Stream Player widget (`/embed/player`)

> Rebuilt 2026-09-18 in the wave style — the 2015 jQuery player is
> gone.  Old embed URLs keep working unchanged.

Listen-live button for the public homepage.  Plays the streams
enabled under **Settings → Streams**: the widget prefers mobile
streams on small screens, keeps only formats the visitor's browser
can decode, and automatically falls back to the next stream when
one is down.  The now-playing line, the current-show line and the
**Next** line refresh themselves from the widget data endpoint
(no public-API toggle needed); a localhost-configured Icecast host
is rewritten to the page host for remote listeners.

Two layouts:

* **card** (default) — compact panel, same footprint family as the
  Now-Playing widgets; includes a volume slider (remembered per
  browser).
* **bar** — full-width 56-px bar, meant to sit fixed at the bottom
  of the page (the station homepage uses it).

URL parameters (all optional):

| Parameter | Values | Meaning |
|---|---|---|
| `title` | text | Header text; without it the header row is hidden. |
| `theme` | `auto` / `dark` / `light` | Same theming as every widget. |
| `layout` | `card` / `bar` | Layout; the legacy `style=premium` still maps to `bar`. |
| `stream` | `auto` / stream name | Pin one configured stream instead of the automatic pick. |
| `cache` | `10`..`3600` | Metadata-poll cache in seconds. |

Embed codes with a live preview are on **Settings → Widgets →
Player**.  The empty-state wording of the metadata lines is shared
with the Now-Playing widgets (section 9).

---

## Song Request widget (`/embed/song-request`)

The listener side of [Song Requests](./SONG_REQUESTS.md): listeners
search the tracks of the song request pool and ask for one with a
click.  Pool, request shows and guardrails are described in that
chapter, §6.

**Settings → Widgets → Song Request** (since 2026-11-13) hosts:
- a **Status** block: the pool (with a link to Settings → General),
  how many tracks listeners can request, open requests and the last
  one, the request shows (shows whose autoloading playlist holds a
  smart block with *Use requests*), and whether covers are shown
  (Public RASTATIME API);
- **Listener texts** (since 2026-11-14): one field per text the
  widget shows - search box, loading, empty pool, no matches, the two
  notes, the button, the four answers and "unavailable".  An empty
  field keeps the standard text, shown greyed in the field;
- a live preview on a dark backdrop - a click on **Request** in it
  files a real request;
- the ready-made embed code with the script line.

The only URL parameter is `theme` (`auto` / `dark` / `light`).

**Own texts.**  The standard texts follow the station language
(Settings → General → Default Language; translated since 2026-11-13),
and the greyed text in each field shows them in that language.  An own
text is shown exactly as typed, whatever the station language - write
it in the language of your website.  Three texts take numbers: in the
search box `{total}` becomes the number of tracks listeners can request
(*Search {total} tracks…*), in the note under the list `{shown}` the
tracks listed and `{total}` the pool, in the note on many matches
`{shown}` the matches listed.  The button takes up to 40 characters,
every other text up to 200.  To go back to the standard text, empty the
field and save.  After saving, the preview on the page shows the new
texts.

---

## 9. Customising the empty-state labels

When there is no current or upcoming show / track, the widget
falls back to a short placeholder text.  Operators can customise
all four placeholders without touching code under:

**Settings → Widgets → Current Show/Track**

| Setting label | Default value |
|---|---|
| No show on air: | `No show on air` |
| No upcoming show: | `No upcoming show` |
| No track playing: | `No track playing` |
| No upcoming track: | `No upcoming track` |

Edits are persisted in `cc_pref` and picked up by the widget
within one cache TTL (default 60 seconds).  Leave a field blank
to fall back to the English default shown in its placeholder.

The same Settings page hosts:

- a **live preview** of both widgets side-by-side so you can
  see how a label change looks immediately after saving;
- the **ready-made `<iframe>` embed code** for each widget
  with the station's absolute URL pre-filled, ready to paste
  into the homepage HTML.

The Next-Shows / Latest-Shows widgets have their own labels page
under:

**Settings → Widgets → Next/Latest Shows**

| Setting label | Default value |
|---|---|
| No upcoming shows: | `No upcoming shows` |
| No past shows: | `No past shows` |

That page also hosts a **show picker dropdown** that drives the
preview iframes and the embed-code snippets — pick the show, hit
Save, and copy the generated `<iframe ...>` block with the
`show_id` already baked into the URL.

---

## 10. The `cache` parameter — what is the right TTL?

The server caches the underlying data for `cache` seconds
before regenerating it. The JS poll inside the iframe
matches this cadence, so under heavy load each visitor hits
the **browser cache** rather than your backend.

Recommended values:

| `cache=` | When |
|---|---|
| `30` | High-accuracy display, e.g. lobby screen at the station. Burns ~2 backend hits/min per browser. |
| `60` (default) | Public homepage with moderate traffic. Good balance of freshness and load. |
| `120`–`300` | Very high-traffic embed (popular news site referring listeners). Trade up to 5 min staleness for an order of magnitude fewer backend hits. |
| `> 600` | Not recommended — the displayed show / track will often already have ended by the time the browser polls again. |

> **Operator tip.** The widget compensates for stale data:
> when the current item's end-time passes (computed
> client-side from the absolute timestamps in the payload),
> the JS fires an immediate poll without waiting for the
> next interval. So a `cache=300` embed still flips to the
> next track within ~1 s of it actually starting — the
> staleness only affects the first display after a long
> idle pause.

> **How it works under the hood.** Both widget endpoints
> set `Cache-Control: public, max-age=<cache>`. Apache
> serves the iframe HTML; the in-iframe JS polls
> `/embed/now-playing-data` (same cache TTL) for refresh
> payloads. The JSON endpoint pulls from
> `Application_Model_Schedule::GetPlayOrderRange()` — the
> same source `/api/live-info` uses — but trimmed to ~1-2
> kB of payload so the round-trip stays cheap.

---

## Cover artwork (`?art=`)

> Added 2026-09-18.

Two widgets can show the cover of the running track:

| Widget | Default | How to change it |
|---|---|---|
| Stream Player | set by the checkbox **Show cover artwork** on Settings → Widgets → Player (on out of the box) | per embed: `?art=on` / `?art=off` |
| Now Playing — Track | **off** | per embed: `?art=on` |

The player checkbox is a saved setting, so it also governs embeds
that carry no `art` parameter — including the bottom bar on the
station homepage.  An explicit `?art=` in an embed URL always wins.

Now Playing stays *off* by default on purpose: that widget is
documented with `height="50"`, so covers are opt-in and no existing
embed changes on its own.  With `?art=on` the box grows to about
48 px — give the iframe `height="56"` or more, or add the script
line (see *Automatic height*), then the height follows by itself.

The Track History shows no covers.

What to expect:

* **A track's own cover first, then the show's image.**  A track
  with artwork shows its cover.  For anything else — a webstream, a
  Line-In, a track without artwork — the widget shows the **image of
  the running show** (Calendar → show → *Show image*) since
  2026-09-30, so a live relay such as the BBC hour carries the
  picture you gave that show.  Without a show image the **default
  cover** is shown (Settings → Widgets → Player, since 2026-10-01;
  scaled to 256 px on upload), and without one the picture is simply
  left out and the text moves into its place.  The show image is
  served as uploaded (no thumbnail), so keep it modest — a few
  hundred KB at most.
* **The Stream Player follows the Stream Label.**  With *Artist -
  Title* or *Show - Artist - Title* (Settings → Streams) the player
  works as above.  With *Station name - Show name* the listener is
  not told the track, so the player (since 2026-10-01) names the show
  in its headline with the station name underneath, shows the show's
  image or the default cover — never a track cover — and its *Next*
  line names the next show.  The Now Playing — Track widget keeps the
  track-first order; it is a track widget by definition.
* **Covers need the public API.**  They are served by the same
  endpoint the Song-Request widget uses, gated by Settings →
  Preferences → *Public API*.  With that toggle off the widgets keep
  working, just without pictures.

If covers rarely appear, the cause is almost always the library, not
the widget: only files whose artwork was imported have one.

---

## 11. Theming

Three modes, controlled via the `theme` URL parameter:

| `theme=` | Effect |
|---|---|
| `auto` (default) | Follows the embedding page: with the `widgets.js` line on the page (section *Automatic height*) the widget reads the colour of the page behind it - light text on a dark page, dark text on a light one - and follows a light/dark switch of the page at once. Without the script, or where the page behind it has only a picture, the visitor's browser setting (`prefers-color-scheme`) decides. |
| `dark` | Force light text (use this if your embedding page is dark themed but the visitor's OS is set to light). |
| `light` | Force dark text. |

Since 2026-12-18 `auto` follows the page, not the visitor's
browser: before, a dark website showed dark text to every
visitor whose browser was set to light.  A page whose colour
the script cannot read (a background picture) can say it
itself with `data-rt-scheme="dark"` or `"light"` on the
iframe; changing the attribute switches the widget too.

The widget's background is **always transparent** so it
blends into whatever the embedding page looks like. The
font stack defaults to the embedding page's system font so
the widget feels native to its surroundings rather than
imposing a typography.

If you need custom CSS, the simplest path is to wrap the
iframe in your own styled container and rely on the
transparent background:

```html
<div class="my-station-now-playing-card">
    <iframe src=".../embed/now-playing-show?theme=dark" ...></iframe>
</div>
```

---

## 12. Authentication

None. The Now-Playing widgets are intentionally public:
the whole point is that any visitor on your station's
public website can see what is on air. There is no API key,
no session cookie, no per-visitor auth.

This is safe because the widgets expose only the data a
listener would see in the player anyway (show / track name
+ times). They do **not** expose:

- Listener counts
- Stream source state (Show DJ / Master DJ / Auto DJ)
- Operator names
- Recording state
- Internal IDs

If you need a richer authenticated widget (e.g. showing
which DJ is on air right now), open the password-protected
[Dashboard](./DASHBOARD.md) instead.

---

## 13. Cross-origin embedding

Two settings decide whether a browser shows a widget
inside another website.  Both have to allow it, otherwise
the browser shows a placeholder instead of the widget
(Firefox: "may not open this embedded page").

1. **RASTATIME side (the public HTTPS host).** The studio
   interface is sent with `X-Frame-Options: SAMEORIGIN`
   so that no other site can embed it.  For the widgets
   under `/embed/` this is replaced by
   `Content-Security-Policy: frame-ancestors 'self' <sites>`
   as soon as the allowed websites are listed in
   `config\apache-site.conf` (since 2026-11-10):
   ```
   Define RT_EMBED_ANCESTORS "https://radio.example.org https://www.radio.example.org"
   ```
   Space-separated, each with `https://`; then restart
   Apache (`RASTATIME-APACHE`; the listener streams under
   `/stream/` reconnect, so choose a quiet moment).
   Without the line the widgets can only be shown by the
   RASTATIME host itself.  The plain-http LAN address
   sends neither header.
2. **Your website's side.** If your website sends a
   `Content-Security-Policy` header of its own, it must
   allow frames from the RASTATIME host, e.g.
   `frame-src 'self' https://rastatime.example.org;`.
   A policy with only `default-src 'self'` blocks every
   embedded widget.  This is set on the web server or in
   the CMS of your website, not in RASTATIME.

Check: open the website, then the browser console (F12).
"Refused to display … X-Frame-Options" or "frame-ancestors"
points to side 1, "violates … frame-src / default-src"
to side 2.

If you previously tried embedding via JavaScript snippet
and ran into CORS errors, switching to the iframe approach
(this chapter) sidesteps the problem entirely.  The script
line of *Automatic height* is not such a snippet: it only
sizes the iframes and fetches no data, so it needs no CORS -
but your website's policy has to allow it as a script
(`script-src`).

---

## 14. Troubleshooting

### "Widget shows 'No show on air' but a show is running"

- Verify the show is actually playing — check the
  internal [Dashboard](./DASHBOARD.md) or the
  station's main stream.
- The server-side cache may still have stale data.
  Wait up to `cache` seconds (default 60) or hard-reload
  the iframe's parent page.

### "Widget shows nothing at all (blank iframe)"

- Verify the iframe URL is reachable from the embedding
  page's browser context. Open the URL directly in a new
  tab — it should render the widget standalone.
- Check the browser console (right-click iframe → Inspect
  Element → Console) for JS errors.
- Ensure RASTATIME's Apache is serving the iframe URL on
  the public hostname configured under Settings →
  General Preferences. The URL must be reachable from
  the visitor's browser, not just from the station's LAN.

### "The widget keeps its fixed height / is cut off"

- Is the `<script src=".../embed/widgets.js">` line on the
  published page?  Some editors remove `<script>` when the
  article is saved - check the page source.
- Browser console (F12): a blocked script ("Refused to load
  the script", a consent tool) means side 2 of section 13 -
  release the RASTATIME host for scripts.
- The iframe must not carry `data-rt-autoheight="off"`, and
  its `src` has to point to the same RASTATIME host as the
  script.

### "Dark text on a dark page (or light text on a light one)"

The widget runs with `theme=auto` and cannot see the page:
add the `<script src=".../embed/widgets.js" async=""></script>`
line (section *Automatic height*), or set `?theme=dark` /
`?theme=light`.  If the page behind the widget has only a
picture, put `data-rt-scheme="dark"` (or `"light"`) on the
iframe.

### "Widget background is white but I want dark"

Add `?theme=dark` to the iframe URL. If you want it to
follow the visitor's OS preference, use `?theme=auto`
(the default).

### "Countdown shows -00:00 and stays there"

The current item's end-time has passed but the widget has
not yet picked up the new data. This auto-recovers within
~1 s thanks to the early-poll mechanism. If it persists
longer, the playout engine may have stopped — check
`Get-Service RASTATIME-PLAYOUT`.

### "On Air Today widget is empty even though shows are scheduled"

- Check that *today* in your station's timezone still has
  upcoming shows: late at night the widget legitimately becomes
  empty until the next station-midnight rolls over.  If you
  want to look ahead, pin a specific day via
  `?day=YYYY-MM-DD`.
- Verify the shows are actually scheduled in the Calendar —
  cancelled (`modified_instance = TRUE`) episodes are
  filtered out by design.
- If the iframe URL contains `?timezone=...`, that overrides
  the station timezone for the "today" boundary calculation.
  A `?timezone=Asia/Tokyo` embed will show Tokyo's today,
  which may already be tomorrow at the station.

### "Next / Latest Shows widget shows the empty placeholder"

- Verify the iframe URL contains `?show_id=N` (preferred)
  or `?show=Name`.  The Settings page (§5) generates the
  snippet with the id baked in — copy it from there rather
  than hand-crafting the URL.
- Confirm the show actually has future episodes in the
  Calendar (for Next Shows) or has aired at least once
  (for Latest Shows).  A brand-new show with no aired
  episodes shows the empty placeholder on the Latest
  widget until the first episode finishes.
- `modified_instance = TRUE` rows are filtered out by
  design (matches the internal Dashboard).  A show whose
  only upcoming episode has been moved or cancelled
  shows empty until a fresh episode is generated.

### "The catch-up link does nothing when clicked"

The address shows when the mouse is over the link, but a click does
not open the page: the iframe on your website carries a `sandbox`
attribute (some website editors add `sandbox=""` to an iframe by
themselves).  A sandboxed frame may not change the page around it, and
the browser drops the click without a message.  Remove the attribute
in the code view of the editor, or allow what the widget needs:

```html
sandbox="allow-scripts allow-same-origin allow-top-navigation-by-user-activation"
```

Without `allow-scripts` the widget does not refresh, size itself or
follow the page colours either.  Check the page source after saving -
if the editor puts `sandbox=""` back, insert the iframe in a way that
bypasses the editor (for example a custom HTML module).

### "The website editor reports an error for the script line"

Embedding code copied before 18 December 2026 ends with
`async></script>`, an attribute without a value.  That is valid HTML,
but some website editors (for example Joomla) refuse it when the
article is saved.  Write `async=""` instead - the settings pages have
handed out the code this way since then:

```html
<script src="https://your-station.example/embed/widgets.js" async=""></script>
```

---

## Where to go next

* [Dashboard](./DASHBOARD.md) — the internal version of
  the same data, with full operator controls.
* [Streams](./STREAMS.md) — the underlying audio
  streams the widgets describe.
* [BACKLOG.md](../../BACKLOG.md) — upcoming widget waves
  (Next Shows / Latest Shows, Weekly Program enhancements,
  Track History).
