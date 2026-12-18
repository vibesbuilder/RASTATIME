# Öffentliche Embed-Widgets

> **Wo Sie sich im Handbuch befinden.** Dieses Kapitel
> behandelt die Drop-in-Widgets, die eine externe Website
> (Ihre Stations-Homepage, eine Partner-Seite, ein
> Info-Bildschirm) per einfachem `<iframe>` einbetten
> kann. Die Widgets ziehen RASTATIMEs Live-Daten und
> benötigen keine Anmeldung — sie sind für die
> Öffentlichkeit sichtbar.  Die **Widgets**-Seiten in
> RASTATIME (Embed-Codes, Widget-Einstellungen) sind für
> Program Manager und Admins; Gäste und DJs sehen das Menü
> nicht (seit 25.10.2026).

RASTATIME liefert eine kleine Familie von HTML-Widgets,
die externe Seiten einbetten können, um anzuzeigen, was
gerade auf Sendung ist, was als Nächstes kommt, das
Wochenprogramm usw. Jedes Widget ist eine eigenständige
iframe-URL, die Sie in das HTML Ihrer Homepage einfügen.

Dieses Kapitel ist die Operator-Referenz: welche Widgets
existieren, welche URL-Parameter sie akzeptieren und wie
Sie sie auf einer externen Seite einbetten.

---

## 1. Die Widget-Familie

| Widget | URL | Zweck |
|---|---|---|
| **Läuft gerade — Sendung** | `/embed/now-playing-show` | Zwei-Zeilen-Text-Widget. Aktueller Sendungsname + verbleibende Dauer; nächster Sendungsname + Start-End-Zeiten. |
| **Läuft gerade — Titel** | `/embed/now-playing-track` | Zwei-Zeilen-Text-Widget. Aktueller Track "Künstler - Titel" + verbleibende Dauer; nächster Track + Start-End-Zeiten. |
| **Next Shows** | `/embed/next-shows` | Listen-Widget. Sendungstitel + chronologische Liste der kommenden Episoden einer wiederkehrenden Sendung. |
| **Latest Shows** | `/embed/latest-shows` | Listen-Widget. Sendungstitel + umgekehrt-chronologische Liste der letzten Episoden einer wiederkehrenden Sendung. |
| **On Air Today** | `/embed/on-air-today` | Tages-Grid-Widget. Header-Band + heutige laufende + kommende Sendungen, jede Zeile "HH:MM – HH:MM   Sendungsname (Link)". |
| **Weekly Schedule** | `/embed/weekly-program` | Sieben-Tage-Tab-Widget. Header mit ◀ / ▶ Wochen-Navigation + Datums-Range-Label; Tagestabs; Zeilenliste pro Tab mit HH:MM – HH:MM + Sendungsname (Link). Optionales Hintergrundbild via `?bg=URL`. |
| **Multi-View Schedule** | `/embed/multi-view-schedule` | Kalender-Widget basierend auf FullCalendar 6 (lokal gehostet). Operator-umschaltbare Day / 2-Day / Week Views via In-Widget-Buttons oder `?view=`. Show-Slots eingefärbt aus `cc_show.background_color`. Klick → Modal mit Sendungs-Beschreibung + URL-Button. Auto-Scroll zur Now-Linie. |
| **Titelverlauf** | `/embed/track-history` | Tracker-History-Log (letzte 7 Tage). HTML5 Date-Picker + Time-Picker + Now-Button + Pagesize-Dropdown (10/20/50/100). Zeilen "HH:MM - HH:MM Künstler - Titel"; Klick → Modal mit Show-Kontext + URL-Link. Load-More-Button, hart-gecappt bei 1000 Zeilen. |
| **Stream-Player** | `/embed/player` | Listen-Live-Knopf mit Now-Playing-/Next-Zeile und Lautstärkeregler. Karten- und Bottom-Bar-Layout. Wählt den ersten im Browser dekodierbaren Stream, fällt bei Ausfall auf den nächsten zurück. |
| **Musikwünsche** | `/embed/song-request` | Wunsch-Widget für Hörer: Suchfeld über den ganzen Song-Request-Pool, Liste seiner ersten 500 Titel, je Titel ein Wunsch-Knopf. Einrichtung und Wunsch-Sendungen: [Song Requests](./SONG_REQUESTS.md). |

Weitere Widgets sind geplant (siehe [BACKLOG.md](../../../BACKLOG.md)).

**Sprache.**  Seit 25.10.2026 verwenden alle Widgets die
**Stationssprache** (Einstellungen → Allgemein → Standardsprache),
nicht die Sprache des Browsers der Besucher: Datum, Monats- und
Wochentagsnamen samt Abkürzungen, die Reihenfolge im Datum und die
Knöpfe (Today, Day / 2 Days / Week).  Nur die Datums- und
Zeitauswahl des Track-History-Widgets zeichnet der Browser selbst;
sie behält das Format der Besucher.  Eine geänderte Stationssprache
erscheint beim nächsten Laden des Widgets (spätestens nach der
`cache`-Zeit).

---

## Automatische Höhe (seit 2026-11-12)

Ein iframe braucht eine Höhe, und eine feste Höhe passt nie auf jeden
Bildschirm: Auf dem Handy brechen die Zeilen um und unten wird
abgeschnitten, ein Tag mit vielen Sendungen passt nicht hinein, und
`?limit=` oder Cover machen ein Widget höher als seinen Rahmen.  Jeder
Embed-Code auf den **Widgets**-Seiten hat deshalb eine zweite Zeile:

```html
<iframe src="https://ihre-station.example/embed/weekly-program"
        width="100%" height="670" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 670px;">
</iframe>
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

Dieselbe Zeile lässt Widgets mit `theme=auto` das Hell oder Dunkel der Seite hinter ihnen übernehmen (Abschnitt 11).

Mit der Script-Zeile teilt das Widget der Seite mit, wie hoch sein
Inhalt ist, und das iframe folgt ihm, auch wenn sich der Inhalt ändert
(anderer Tages-Tab, **Load more**, eine längere Liste, ein schmalerer
Bildschirm).  Ohne die Zeile behält das iframe die `height` aus dem
Code, genau wie bisher; diese Höhe bleibt auch der Rückfall für
Besucher ohne JavaScript.

- **Einmal pro Seite genügt.**  Das Script findet jedes Widget-iframe
  Ihres RASTATIME-Hosts auf der Seite, auch ältere Embed-Codes ohne die
  Zeile: Sie behalten ihre Breite und bekommen die automatische Höhe.
  Mehrfach eingebunden schadet es nicht.
- **Breite:** `width="100%"` mit einem `max-width` lässt das Widget
  einem schmalen Bildschirm folgen; die Embed-Codes nutzen diese Form
  seit 2026-11-12.
- **Je Widget:**

  | Widget | Höhe mit der Script-Zeile |
  |---|---|
  | Now Playing, Next / Latest Shows, On Air Today, Player-Karte, Song Request | so hoch wie der Inhalt |
  | Weekly Schedule | der ganze gewählte Tag, ohne eigenen Scrollbalken (vorher: eine 520-px-Box) |
  | Multi-View Schedule | 80 % der Fensterhöhe des Besuchers (400 bis 1000 px): Ein Zeitraster ist 24 Stunden hoch, die Stunden scrollen wie bisher innen |
  | Track History | jede geladene Zeile; **Load more** macht es höher |
  | Player-Leiste | behält die Höhe, die Sie ihr geben (56 px) |

  Die Dialoge von Multi-View und Track History öffnen sich in dem Teil
  des Widgets, den der Besucher sieht, auch wenn das Widget höher als
  das Fenster ist.
- **Abschalten** für ein einzelnes iframe mit `data-rt-autoheight="off"`.
- **Was das Script tut:** Es liest nur Nachrichten Ihres
  RASTATIME-Hosts, setzt die Höhe der Widget-iframes dieses Hosts und
  teilt jedem Widget mit, welcher Teil von ihm sichtbar ist.  Es setzt
  keine Cookies und lädt nichts nach.
- **Ihre Website muss das Script erlauben**, wie den Frame (Abschnitt
  13): Ein CMS, das `<script>` aus Beiträgen entfernt, braucht ein Modul
  oder Template, das es behält (Joomla: ein Modul *Custom* / *Eigenes
  HTML*, dessen Editor keine Scripts filtert), ein Cookie-Consent-Tool
  muss den RASTATIME-Host auch für Scripts freigeben, und eine
  `Content-Security-Policy` Ihrer Website braucht den Host auch in
  `script-src`.

---

## 2. Now Playing — Show Widget

Drop-in-iframe:

```html
<iframe src="https://ihre-station.example/embed/now-playing-show"
        width="100%" height="50" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 340px;">
</iframe>
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

### Was es anzeigt

Zwei Zeilen, jede mit einem Namen links und einer Zeit
rechts:

```
Morgensendung                                             -25:14
Music Hour                                          10:00 - 11:30
```

- **Zeile 1**: aktueller Sendungsname + Countdown zum Ende (`-MM:SS` oder `-H:MM:SS`)
- **Zeile 2**: nächster Sendungsname + dessen `HH:MM - HH:MM` Fenster

Der Countdown aktualisiert sich jede Sekunde clientseitig,
sodass die Anzeige flüssig wirkt. Die zugrunde liegenden
Daten werden alle 60 Sekunden aktualisiert (konfigurierbar
— siehe §7).

### URL-Parameter

| Parameter | Werte | Standard | Effekt |
|---|---|---|---|
| `theme` | `auto`, `dark`, `light` | `auto` | Textfarbe. `auto` folgt der einbettenden Seite (Abschnitt 11), sonst dem `prefers-color-scheme` des Browsers. Hintergrund ist immer transparent. |
| `cache` | Ganzzahl Sekunden, 10–3600 | `60` | Server-seitige HTTP-Cache-TTL. Niedriger = frischere Daten + mehr Backend-Anfragen. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Was passiert mit Sendungs- / Tracknamen, die breiter als das 340-px-Widget sind. `ellipsis` kürzt mit `…`; `marquee` scrollt den Text 24 s lang nach links, damit der vollständige Titel lesbar wird. |
| `timezone` | beliebige Standard-Zeitzone (`Europe/Berlin`) | Stations-Standard | Alle Zeiten in dieser Zone gerendert. |

> **Hinweis.** Der Widget-Body ist auf **340 px Breite** begrenzt,
> damit er in typische Sidebar-Layouts auf Stations-Websites
> passt.  Setzen Sie die iframe-Breite im einbettenden HTML auf
> 340, dann passt es bündig; ein breiteres iframe zeigt Leerraum
> um das Widget.  (Next-Shows / Latest-Shows Widgets sind auf
> 300 px gekappt — sie bedienen einen schmaleren Sidebar-
> Use-Case.)

---

## 3. Now Playing — Track Widget

Drop-in-iframe:

```html
<iframe src="https://ihre-station.example/embed/now-playing-track"
        width="100%" height="50" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 340px;">
</iframe>
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

### Was es anzeigt

Gleiches Zwei-Zeilen-Layout wie das Show-Widget, aber für
Tracks:

```
The Beatles - Hey Jude                                    -02:14
Pink Floyd - Comfortably Numb                       16:00 - 17:30
```

- **Zeile 1**: aktueller Track `Künstler - Titel` + Countdown zum Ende
- **Zeile 2**: nächster Track `Künstler - Titel` + dessen `HH:MM - HH:MM` Fenster

Wenn ein Track keine Künstler-Metadaten hat, wird nur der
Titel angezeigt (und umgekehrt). Wenn weder Künstler noch
Titel verfügbar sind, zeigt die Zeile "No track playing" /
"No upcoming track" in gedämpftem Stil an.

### URL-Parameter

Gleich wie das Show-Widget — siehe §2.

---

## 4. Next-Shows / Latest-Shows Widgets

Schwester-Widgets, die mehrere Episoden **einer einzelnen
wiederkehrenden Sendung** auflisten anstatt des "Was läuft gerade"-
Rahmens der beiden Now-Playing-Widgets.  Nützlich für eine
Sendungs-Detailseite auf Ihrer Stations-Website: Widget in die
Sidebar, und Hörer sehen die nächsten vier Episoden (oder die
letzten drei, je nachdem welches Widget Sie einbetten).

Drop-in-iframe (Next Shows):

```html
<iframe src="https://ihre-station.example/embed/next-shows?show_id=42"
        width="100%" height="140" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 300px;">
</iframe>
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

Drop-in-iframe (Latest Shows):

```html
<iframe src="https://ihre-station.example/embed/latest-shows?show_id=42"
        width="100%" height="120" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 300px;">
</iframe>
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

### Next und Latest Shows nebeneinander

Auf einer Sendungsseite passen beide Widgets nebeneinander, wie in der
Vorschau auf der Einstellungsseite.  Ist die Spalte zu schmal, rutscht
Latest Shows unter Next Shows:

```html
<div style="display: flex; flex-wrap: wrap; gap: 2em; align-items: flex-start;">
  <div style="flex: 1 1 260px; max-width: 300px;">
    <iframe src="https://ihre-station.example/embed/next-shows?show_id=42"
            width="100%" height="140" frameborder="0" scrolling="no"
            style="border: 0; background: transparent;"></iframe>
  </div>
  <div style="flex: 1 1 260px; max-width: 300px;">
    <iframe src="https://ihre-station.example/embed/latest-shows?show_id=42"
            width="100%" height="120" frameborder="0" scrolling="no"
            style="border: 0; background: transparent;"></iframe>
  </div>
</div>
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

- Jedes Widget ist höchstens 300 px breit und schrumpft bis 260 px,
  bevor die beiden umbrechen: nebeneinander ab etwa 550 px
  Spaltenbreite (2 × 260 px plus der Abstand von `2em`), darunter
  untereinander.  Ändern Sie `260px`, um diesen Punkt zu verschieben.
- Die Script-Zeile braucht es nur einmal pro Seite, auch bei mehreren
  Widgets.
- Die Vorschau auf der Einstellungsseite nutzt `theme=dark`; dieser
  Code folgt der Seite (`theme=auto`).  Hängen Sie `&theme=dark` an
  beide `src`-Adressen an, wenn Sie ein festes Aussehen möchten.
- Eine Überschrift je Widget kommt in das innere `<div>` vor das
  iframe, zum Beispiel `<h4>Nächste Sendungen</h4>` - oder das Widget
  zeigt eine eigene Überschrift (siehe *Eigene Überschrift und Anzahl
  der Episoden* weiter unten).
- Manche Website-Editoren entfernen `style`-Attribute oder setzen
  `sandbox=""` an ein iframe: Fügen Sie den Code in der Code-Ansicht
  oder über ein eigenes HTML-Modul ein und prüfen Sie nach dem
  Speichern den Seitenquelltext (siehe *Fehlerbehebung*).

### Was es anzeigt

```
Morgensendung
Di. 21. Mai                                 06:00 - 08:00
Mi. 22. Mai                                 06:00 - 08:00
Do. 23. Mai                                 06:00 - 08:00
Fr. 24. Mai                                 06:00 - 08:00
```

- **Titelzeile**: Sendungsname aus `cc_show.name`
- **Überschrift**: der Sendungsname oder ein eigener Text (siehe
  unten); lässt sich ausblenden (Einstellung **Überschrift
  anzeigen** oder `?title=0` für eine einzelne Einbettung); die Schriftgröße setzt **Schriftgröße
  (px)** bzw. `?size=`, die Textfarbe **Textfarbe**
  (Farbwähler; **Theme-Farben** leert das Feld, dann gilt
  wieder das Theme) bzw. `?color=` (seit 2026-11-10)
- **Fettschrift**: Einstellung **Fette Schrift** bzw. `?bold=1`
  (seit 2026-11-10)
- **Schriftart**: Einstellung **Schriftart** - Systemschrift
  (Standard), Archivo, Arial, Verdana, Georgia, Times New
  Roman, Monospace; bzw. `?font=`.  Archivo (SIL Open Font
  License) liegt unter `public/fonts/archivo` auf diesem
  Server, das Widget fragt also kein Schrift-CDN an (seit
  2026-11-10)
- **Hintergrundfarbe**: Einstellung **Hintergrundfarbe**
  (Farbwähler; **Transparent** leert das Feld, dann scheint
  wieder die einbettende Seite durch) bzw. `?bgcolor=` (seit
  2026-11-10)
- **Listenzeilen**: eine Zeile pro Episode, das Datum links,
  `H:MM - H:MM` rechts
- **Datumsformat** (seit 2026-11-10): unter Einstellungen →
  Widgets → Nächste/Letzte Show → **Datumsformat** für beide
  Widgets wählbar.  Vier Varianten in der Stationssprache
  (Einstellungen → Allgemein → Standardsprache); auf Deutsch:
  `Di., 15. Dez.` (Standard), `Di, 15. Dez`, `Di, 15.12.`,
  `15.12.`.  Die Auswahlliste zeigt jede Variante in der
  Stationssprache.
- Datum und Uhrzeit schreibt der Server, in der Zeitzone der
  Station bzw. `?timezone=`.  Die Zeilen sind deshalb auch
  vollständig, wenn die einbettende Seite Scripts sperrt
  (manche CMS-Editoren setzen von sich aus `sandbox=""` an ein
  iframe); nur die automatische Aktualisierung braucht
  Scripts - ohne sie wird die Liste beim erneuten Laden der
  Seite aktualisiert.

Die Liste aktualisiert sich alle `cache` Sekunden (siehe §7).
Wenn die oberste Zeile eines Next-Shows-Widgets in die
Vergangenheit rutscht (die Sendung hat tatsächlich begonnen),
feuert innerhalb von ~1 s ein Early-Refresh, damit die Zeile
ohne Abwarten der Cache-TTL verschwindet.

### Eigene Überschrift und Anzahl der Episoden (seit 2026-12-18)

Unter Settings → Widgets → Next/Latest Shows gibt es je Widget zwei
Einstellungen:

- **Überschrift-Text (Next Shows)** / **Überschrift-Text (Latest
  Shows)**: der Text der Überschrift, in Schrift, Größe und Farbe des
  Widgets, statt des Sendungsnamens (bis 60 Zeichen).  `{show}` setzt
  den Sendungsnamen ein, zum Beispiel `Nächste Termine - {show}`.
  Leer = der Sendungsname wie bisher.  Die Überschrift erscheint nur,
  wenn **Überschrift anzeigen** eingeschaltet ist (oder mit
  `?title=1`).
- **Anzahl der Episoden (Next Shows)** / **Anzahl der Episoden
  (Latest Shows)**: wie viele Episoden das Widget auflistet, 1 bis 20;
  leer = 4 (Next) bzw. 3 (Latest).

Beide gelten sofort für alle Einbettungen, auch für die, die schon auf
Ihrer Website stehen.  Je Einbettung übersteuern `?heading=` und
`?limit=` sie, zum Beispiel:

```html
<iframe src="https://ihre-station.example/embed/next-shows?show_id=42&title=1&heading=Kommende%20Termine&limit=6" ...></iframe>
```

In der Adresse schreiben Sie ein Leerzeichen als `%20`; `{show}`
funktioniert direkt oder als `%7Bshow%7D`.  `heading={show}` zeigt den
reinen Sendungsnamen, obwohl ein Überschrift-Text eingestellt ist.  Ein
Widget, das schon in einem Browser offen ist, übernimmt geänderte
Einstellungen mit seiner nächsten Aktualisierung (siehe `cache`).

### Wiederholungstermine (Next Shows, seit 2026-12-18)

Wenn andere Sendungen diese wiederholen (Sendung bearbeiten →
Autoloading → **Wiederholung von Sendung**, siehe
[Kalender](./CALENDAR.md#wiederholung-einer-anderen-sendung-seit-2026-10-18)),
kann Next Shows deren Termine mit anzeigen, nach Beginn einsortiert
und mit einer kleinen Bezeichnung zwischen Datum und Uhrzeit:

```
Morning Show
Di 21. Mai                                  06:00 - 08:00
Di 21. Mai          Wiederholung            20:00 - 22:00
Mi 22. Mai                                  06:00 - 08:00
```

- Einschalten unter Einstellungen → Widgets → Next/Latest Shows →
  **Wiederholungstermine anzeigen (Next Shows)** (standardmäßig aus)
  oder je Einbettung mit `?repeats=1` (`?repeats=0` schaltet es für
  eine Einbettung ab).
- **Bezeichnung der Wiederholung**: Text der Bezeichnung, höchstens
  40 Zeichen.  Leer = „Wiederholung“ in der Stationssprache.
- Auch die Wiederholung einer Wiederholung zählt.  Das `limit`
  zählt die Wiederholungstermine mit.
- Latest Shows zeigt nie Wiederholungen.

### Nachhör-Links (Latest Shows, seit 2026-12-18)

Wenn Ihre Station ihre Aufnahmen an den Nachhör-Player RASTAREWIND
schickt (Einstellungen → Lokale Maschine → **Nachhör-Export**, siehe
[24/7-Aufnahme, Abschnitt 6.6](./RECORD_PER_HOUR.md#66-nachhör-export-an-rastarewind-seit-2026-12-06)),
kann Latest Shows jede vergangene Episode dorthin verlinken:

```
Morning Show
Mo 20. Mai              06:00 - 08:00   ▶ Nachhören
So 19. Mai              06:00 - 08:00   ▶ Nachhören
Sa 18. Mai              06:00 - 08:00
```

- Unter Einstellungen → Widgets → Next/Latest Shows die Adresse der
  Seite Ihrer Website mit dem RASTAREWIND-Player in **Nachhör-Seite
  (RASTAREWIND)** eintragen.  Leer = keine Links.
- Einen Link bekommen nur Episoden, die RASTAREWIND vollständig hat:
  vom Beginn seines Fensters (00:00 Stationszeit, die für den Export
  eingestellte Zahl an Tagen) bis zur zuletzt gelieferten Stunde.
  Ältere Episoden und die gerade laufende bekommen keinen Link.
- Der Link öffnet die Seite im **selben Fenster** (die ganze Seite,
  nicht nur das iframe) mit `#e=<Episode>`; der Player startet diese
  Episode.  Ein iframe mit `sandbox` muss
  `allow-top-navigation-by-user-activation` erlauben.
- **Text des Nachhör-Links**: höchstens 40 Zeichen.  Leer =
  „Nachhören“ in der Stationssprache.
- `?rewind=0` schaltet die Links für eine Einbettung ab.
- **Nur in RASTAREWIND abspielbare Episoden (Latest Shows)**
  (standardmäßig aus, je Einbettung `?rewind=only`): Latest Shows zeigt
  nur die vergangenen Episoden, die RASTAREWIND hat, jede mit ihrem
  Link; das `limit` zählt nur diese.  Ist keine mehr übrig, zeigt das
  Widget **Text, wenn nichts nachzuhören ist** (leer = „Zurzeit nichts
  zum Nachhören“ in der Stationssprache).  Bei einem Fenster von 7
  Tagen zeigt eine Wochensendung in diesem Modus etwa ein bis zwei
  Episoden.
- Solange RASTATIME nicht weiß, was RASTAREWIND hat - keine
  Nachhör-Seite, der Export ausgeschaltet oder seine letzte Meldung
  älter als zwei Stunden (eine Störung oder das Nachliefern, nachdem
  das Fenster vergrößert wurde) -, zeigt das Widget die normale Liste.
  So wird es nie wegen des Exports leer.
- Eine gerade beendete Episode erscheint in diesem Modus erst, wenn
  ihre letzte Stunde an RASTAREWIND geliefert ist (bei Teilen von 60
  Minuten bis zu etwa einer Stunde später).

### URL-Parameter

| Parameter | Werte | Standard | Effekt |
|---|---|---|---|
| `show_id` | Ganzzahl (cc_show.id) | — | Identifiziert die Sendung. Stabil über Umbenennungen und über Änderungen an einzelnen Episoden — jede Episode einer wiederkehrenden Sendung teilt sich diese ID. **Empfohlen gegenüber `show`.** |
| `show` | String (cc_show.name) | — | Fallback, wenn `show_id` fehlt.  Case-sensitive exakter Treffer — **matched alle Shows, die den Namen teilen**, sodass eine Station mit einer "BBC News"-Show pro Wochentag alle auf einmal mit einem einzigen `?show=BBC%20News`-Embed listen kann.  `show_id` gewinnt, wenn beide gesetzt sind. |
| `limit` | Ganzzahl 1..20 | Einstellung **Anzahl der Episoden** (4 next, 3 latest) | Wie viele Episoden aufgelistet werden.  Ohne Parameter gilt die Einstellung des Widgets (seit 2026-12-18). |
| `theme` | `auto`, `dark`, `light` | `auto` | Wie die Zwei-Zeilen-Widgets — siehe §2. |
| `cache` | Ganzzahl Sekunden 10..3600 | `60` | Wie die Zwei-Zeilen-Widgets — siehe §7. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Verhalten des Sendungstitels, wenn breiter als 300 px. |
| `title` | `0`, `1` | Einstellung **Überschrift anzeigen** (an) | `0` blendet die Überschrift aus (z. B. auf der Seite der Sendung selbst), `1` zeigt sie.  Ohne Parameter gilt die Einstellung unter Widgets → Nächste/Letzte Show (seit 2026-11-10). |
| `heading` | Text, URL-kodiert, bis 60 Zeichen | Einstellung **Überschrift-Text** des Widgets (leer = Sendungsname) | Eigener Überschrift-Text für diese Einbettung; `{show}` setzt den Sendungsnamen ein, `heading={show}` zeigt den reinen Sendungsnamen, obwohl ein Text eingestellt ist.  Die Überschrift muss eingeschaltet sein (`title`) (seit 2026-12-18). |
| `size` | Ganzzahl px 10..32 | Einstellung **Schriftgröße (px)** (14) | Schriftgröße des ganzen Widgets; Überschrift und Zeilen wachsen mit.  Ohne Parameter gilt die Einstellung (seit 2026-11-10). |
| `bold` | `0`, `1` | Einstellung **Fette Schrift** (aus) | `1` setzt die Zeilen fett (die Überschrift eine Stufe kräftiger), `0` normal.  Ohne Parameter gilt die Einstellung (seit 2026-11-10). |
| `font` | `system`, `archivo`, `arial`, `verdana`, `georgia`, `serif`, `mono` | Einstellung **Schriftart** (`system`) | Schriftart des ganzen Widgets.  `archivo` liefert RASTATIME selbst aus (kein Schrift-CDN), die übrigen sind auf praktisch jedem Gerät vorhanden.  Ohne Parameter gilt die Einstellung (seit 2026-11-10). |
| `color` | Hex `rrggbb` (mit oder ohne `#`, `#` als `%23`) | Einstellung **Textfarbe** (leer = Theme-Farben) | Textfarbe des ganzen Widgets, ersetzt die Theme-Farben; der Leer-Text nutzt sie zu 70 %.  Ohne Parameter gilt die Einstellung (seit 2026-11-10). |
| `bgcolor` | Hex `rrggbb` (mit oder ohne `#`, `#` als `%23`) | Einstellung **Hintergrundfarbe** (leer = transparent) | Hintergrund des ganzen iframes; ohne Farbe scheint die einbettende Seite durch.  Ohne Parameter gilt die Einstellung (seit 2026-11-10). |
| `repeats` | `0`, `1` | Einstellung **Wiederholungstermine anzeigen (Next Shows)** (aus) | Nur Next Shows: `1` zeigt auch die Termine der Sendungen, die diese wiederholen, mit der Bezeichnung der Wiederholung; `0` nicht.  Ohne Parameter gilt die Einstellung (seit 2026-12-18). |
| `rewind` | `0`, `1`, `only` | Einstellung **Nur in RASTAREWIND abspielbare Episoden** (aus = `1`) | Nur Latest Shows: `0` schaltet die Nachhör-Links für diese Einbettung ab, `1` verlinkt die ganze Liste, `only` zeigt nur die Episoden, die RASTAREWIND hat (seit 2026-12-18).  Ohne **Nachhör-Seite** unter Widgets → Next/Latest Shows gibt es keine Links, und `only` zeigt die normale Liste. |
| `timezone` | beliebige Standard-Zeitzone | Stations-Standard | Alle Zeiten in dieser Zone gerendert. |

> **Tipp.** Wählen Sie die Sendung aus dem Dropdown auf der
> Einstellungs-Seite (nächster Abschnitt) statt die ID
> handschriftlich einzutippen — die Seite zeigt eine
> Live-Vorschau und kopiert einen vorgefertigten iframe-Snippet
> mit der ID schon eingebaut.

### Geänderte / abgesagte Episoden

Einzelne Episoden, die der Operator verschoben oder
abgesagt hat (`cc_show_instances.modified_instance = TRUE`),
werden aus der Liste herausgefiltert — passend zur
Konvention, die `Application_Model_Show::getNextShows` im
internen Dashboard verwendet.  Eine einzelne verschobene
Episode hinterlässt also keinen Phantom-Eintrag im
öffentlichen Widget.

---

## 5. On-Air-Today Widget

Kompaktes Tages-Grid-Widget, das das heutige Programm
auflistet — von der aktuell laufenden Sendung bis zu den
nächsten paar Sendungen, gedeckelt an Stations-Mitternacht,
damit das Widget nie ins morgige Programm überläuft.

Drop-in-iframe:

```html
<iframe src="https://ihre-station.example/embed/on-air-today"
        width="100%" height="250" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 340px;">
</iframe>
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

### Was es anzeigt

```
On Air Today                       ← Header-Band
────────────────────────────────
16:00 - 16:30    Newslink           ← aktuelle Zeile (fett)
16:30 - 17:00    Pages of History (EN)
17:00 - 17:30    L'Info Chez-Vous
17:30 - 04:00    Pages d'histoire
18:30 - 19:00    Choices (EN)
19:00 - 19:30    L'Info chez vous (FR)
```

- **Header**: der Titel von der Widgets-Seite (Default „On Air
  Today“), oder "On Air *<Datum>*", wenn ein bestimmter Tag via
  `?day` gepinnt ist
- **Zeilen**: `HH:MM - HH:MM` links, Sendungsname rechts.
  Die aktuell laufende Zeile wird **fett** gerendert, damit
  Operator (und Hörer) auf einen Blick sieht, welche Zeile
  gerade live ist.
- **Links**: eine Sendung mit konfigurierter **Sendung →
  Bearbeiten → URL** rendert ihren Namen als anklickbaren
  Link, der in einem neuen Tab öffnet (`target="_blank"
  rel="noopener noreferrer"`).  Sendungen ohne URL rendern
  als Plain-Text.

Die Liste aktualisiert sich alle `cache` Sekunden (siehe §7).
Wenn die Endzeit der aktuell laufenden Zeile passiert, feuert
innerhalb von ~1 s ein Early-Refresh, damit das Bold-Highlight
zur nächsten Zeile wandert, ohne die Cache-TTL abzuwarten.

### URL-Parameter

| Parameter | Werte | Standard | Effekt |
|---|---|---|---|
| `limit` | Ganzzahl 1..20 | `6` | Gesamt-Zeilen (current + kommend).  Default = 1 current + 5 kommend. |
| `day` | `YYYY-MM-DD` | heute | Pinnt einen bestimmten Tag (in der aufgelösten Zeitzone), um historische oder zukünftige Tagesübersichten zu rendern.  Wenn weggelassen oder gleich heute, filtert das Widget bereits ausgestrahlte Sendungen aus; für jeden anderen Tag listet es alle Sendungen, deren Start ins 24-Stunden-Fenster fällt. |
| `theme` | `auto`, `dark`, `light` | `auto` | Wie die anderen Widgets — siehe §2. |
| `cache` | Ganzzahl Sekunden 10..3600 | `60` | Wie die anderen Widgets — siehe §7. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Verhalten bei Sendungsnamen breiter als 340 px. |
| `link` | `underline`, `plain` | `plain` | Link-Darstellung für Sendungsnamen: `plain` (Default) entfernt die Unterstreichung, sodass die Namen in den fetten Zeilentext eingehen; `underline` aktiviert wieder die klassische Hyperlink-Affordance.  Bei `plain` überlebt die Link-Affordance nur noch über den Cursor-Pointer beim Hover. |
| `timezone` | beliebige IANA-Zone | Stations-Standard | Definiert "heute" und rendert alle Zeiten in dieser Zone. |

> **Tagesgrenze.** "Heute" ist der Stations-Kalendertag —
> 00:00 bis 24:00 in der Stations-Zeitzone (oder in
> `?timezone`, falls überschrieben).  Eine Sendung, die
> gestern 23:30 startete und um 14:00 heute noch läuft, gilt
> als aktuelle Zeile.  Eine Sendung, die morgen 00:30
> startet, wird **nicht** gelistet, auch wenn das `limit`
> sonst Platz lassen würde — die Deckelung ist hart.

### Geänderte / abgesagte Episoden

Gleiche Konvention wie bei den Next-Shows / Latest-Shows
Widgets — Zeilen mit `cc_show_instances.modified_instance =
TRUE` werden herausgefiltert, damit eine einzelne
verschobene / abgesagte Episode keinen Phantom-Eintrag im
öffentlichen Widget hinterlässt.

### Einstellungs-Seite

**Einstellungen → Widgets → On Air Today** enthält:

- **Title** (seit 25.10.2026): der Text der Überschrift; leer =
  „On Air Today“ in der Stationssprache.
- Das Empty-State-Label (Default `No shows on air today`, fällt
  auf englischen Default zurück bei leerem Feld).
- Eine Live-Vorschau-iframe auf dunklem Backdrop.
- Den vorgefertigten `<iframe>`-Embed-Code mit absoluter
  Stations-URL.

Kein Show-Picker — das Widget zieht automatisch aus dem
Live-Schedule für den ganzen Stations-Tag.

---

## 6. Weekly Schedule Widget

Ein 7-Tage-Tab-Widget — der modernisierte Ersatz für das
Legacy-jQuery+Handlebars-Schedule-Embed.  Kompakter Header mit
◀ / ▶ Navigation, Wochentag-Tabs und Zeilenliste der Sendungen
pro Tag.

Drop-in-iframe:

```html
<iframe src="https://ihre-station.example/embed/weekly-program"
        width="100%" height="670" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 670px;">
</iframe>
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

### Was es anzeigt

```
◀  21 May – 27 May 2026                ▶            ← Header-Band
MON  TUE  WED  THU  FRI  SAT  SUN                   ← Tagestabs
 21   22   23   24   25   26   27                      (heute eingekreist)
─────────────────────────────────────────────────
06:00 - 08:00    Morgensendung                      ← Zeilenliste
08:00 - 10:00    Newslink                              (pro aktivem Tab)
...
```

- **Header-Band**: ◀ Button → vorige Woche, Wochen-Range-Label
  zentriert (z.B. "21 May – 27 May 2026"; Wochen über
  Jahresgrenzen zeigen das Jahr zweimal), ▶ Button →
  nächste Woche.  Klick auf einen Button aktualisiert den
  `week_offset`-Parameter der iframe-URL in-place via
  `history.pushState` und lädt neu.
- **Tagestabs**: 7 Tabs (Mo … So in der Stationssprache).
  Heutiger Tab ist mit einem subtilen Pill-Ring um die
  Tagesnummer dekoriert.  Klick auf einen Tab tauscht das
  sichtbare Panel — kein Netzwerk-Round-Trip.
- **Zeilenliste**: pro Tab eine Zeile pro Sendung.  Zeit
  links, Sendungsname rechts.  Namen mit konfigurierter
  `cc_show.url` rendern als Click-Through-Links, die in
  einem neuen Tab öffnen.

### URL-Parameter

| Parameter | Werte | Standard | Effekt |
|---|---|---|---|
| `week_offset` | Ganzzahl -2..4 | `0` | Pinnt das Fenster auf ±N Wochen von der aktuellen Woche.  Default 0 = die aktuelle Woche, die mit dem Tag aus Einstellungen → Allgemein → Woche beginnt am anfängt (seit 25.10.2026; vorher begann das Fenster mit heute).  Enger Cap (-2 / +4) weil Public-Homepage-Use-Cases selten eine weitere Range brauchen; die ◀ / ▶ Buttons deaktivieren sich am Limit. |
| `theme` | `auto`, `dark`, `light` | `auto` | Wie die anderen Widgets — siehe §2. |
| `cache` | Ganzzahl Sekunden 10..3600 | `60` | Wie die anderen Widgets — siehe §8. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Verhalten bei Sendungsnamen breiter als 400 px. |
| `link` | `underline`, `plain` | `plain` | Show-Name-Link-Darstellung (siehe On-Air-Today Widget §5 für Details). |
| `bg` | URL eines Bildes | keine | Optionales Hintergrundbild (cover-positioniert) statt transparenter Fülle.  Operator hostet das Bild selbst. |
| `bgcolor` | Hex-Farbe, z.B. `#222222` | keine | Optionale Hintergrundfarbe als Hex-String (3, 6 oder 8 Zeichen inkl. Alpha — z.B. `#fff`, `#112233`, `#11223388`).  Rendert hinter `?bg` wenn beide gesetzt sind.  Nicht-Hex-Werte werden aus Sicherheitsgründen abgewiesen. |
| `timezone` | beliebige IANA-Zone | Stations-Standard | Alle Zeiten in dieser Zone gerendert. |

> **Today-Tab + aktive Zustand.**  Der Wochentag-Tab, der
> dem heutigen Kalendertag entspricht, wird in der
> Akzentfarbe (Default LibreTime-Teal `#459B8F`) gefüllt,
> sodass der Operator auf einen Blick weiß, wo er in der
> Woche ist.  Der aktuell-aktive Panel-Tab bekommt eine
> akzentfarbene Unterstreichung.  Hover über einen Tab
> oder die ◀ / ▶ Buttons leuchtet die gleiche Akzentfarbe
> mit niedriger Alpha auf — subtiler Interaktivitäts-Cue.

> **Auto-Scroll zur laufenden Sendung.**  Wenn der aktive
> Tab heute ist, scrollt das Widget die gerade ausgestrahlte
> Sendung in die Mitte des Panel-Viewports — so landet der
> Besucher direkt auf "was läuft jetzt", statt erst durch das
> Morgenprogramm scrollen zu müssen.  Die laufende Sendung
> bekommt zusätzlich einen akzentfarbenen Left-Border, damit
> der Besucher sie nach dem Scroll sofort erkennt.  Kein
> Effekt, wenn heute gerade eine Programmlücke ist (keine
> laufende Sendung) oder wenn ein anderer Tag aktiv ist.

> **Breite.** Das Weekly-Schedule-Widget ist **670 px breit**
> (hochgesetzt von 400 px am 2026-05-25 auf Operator-Wunsch — alle
> Schriften, Padding und die Day-Panel-Maxhöhe wurden proportional
> mitskaliert).  Das empfohlene Embed-Snippet nutzt
> `width="100%"` mit `max-width: 670px` und `height="670"` als
> Rückfall; mit der Script-Zeile folgt die Höhe dem gewählten Tag
> (siehe *Automatische Höhe*).  Bis 2026-11-12 stand im Snippet
> dieses Kapitels noch 400 × 560.
>
> **Smartphones.** Unter 670 px folgt das Widget der iframe-Breite;
> es passt auf einen 350 px breiten Smartphone-Bildschirm (iframe
> `width="100%"`).  Seit 25.10.2026 haben Uhrzeit und Showname eine
> kleinere Schrift (etwa 14 px statt 19 px), sodass die meisten Namen
> in eine Zeile passen; ein sehr langer Name endet mit „…“.

### Geänderte / abgesagte Episoden

Gleiche Konvention wie bei den anderen Widgets —
`modified_instance = TRUE` werden herausgefiltert.

### Einstellungs-Seite

**Einstellungen → Widgets → Weekly Schedule** enthält die
Empty-State-Label-Anpassung ("No shows scheduled on this day"
default), eine Live-Vorschau-iframe auf dunklem Backdrop und
den vorgefertigten `<iframe>`-Embed-Code.

---

## 7. Multi-View Schedule Widget

Ein Kalender-Widget basierend auf **FullCalendar 6.1.10**
(lokal eingebettet, keine CDN-Abhängigkeit).  Drei operator-
umschaltbare Views: **Day**, **2-Day**, **Week**.  Steht
neben dem Weekly-Schedule-Widget als reicherer Alternative:
Time-Grid-Layout mit eingefärbten Show-Slots, Now-Indikator-
Linie, Auto-Scroll zur aktuell laufenden Sendung und Klick-
zum-Öffnen-Modal mit Sendungs-Beschreibung + URL-Link.

Drop-in-iframe (~600 px hoch, damit das 24-Stunden-Grid
bequem reinpasst):

```html
<iframe src="https://ihre-station.example/embed/multi-view-schedule"
        width="100%" height="600" frameborder="0"
        scrolling="no" style="border: 0; background: transparent;">
</iframe>
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

### Was es anzeigt

- **Header-Band**: **Today**-Button ganz links (springt
  zurück zu jetzt und triggert erneut den Auto-Scroll),
  ◀ / ▶ Navigation, zentriertes Datums-Range-Label,
  View-Switcher (DAY / 2-DAY / WEEK).  Die WEEK-Ansicht
  beginnt mit dem Tag aus Einstellungen → Allgemein → Woche
  beginnt am.
- **Time-Grid**: 24h, 15min Slots, 60min Stundenlabels.
  Now-Indicator-Linie in der Akzentfarbe.
- **Show-Slots**: aus `cc_show_instances` JOIN `cc_show`.
  Hintergrundfarbe aus dem konfigurierten `background_color`
  der Sendung (Kalender → Sendung → Bearbeiten → Stil);
  leere Farben fallen zurück auf einen weichen Akzent-Fill.
  Die aktuell laufende Sendung bekommt einen Akzent-Ring.
- **Klick**: öffnet Modal mit Sendungsname, Zeit-Range,
  Beschreibung und Click-Through-Link zur Show-URL
  (falls konfiguriert).

### URL-Parameter

| Parameter | Werte | Standard | Effekt |
|---|---|---|---|
| `view` | `day`, `2day`, `week` | `day` | Initial-View.  Visitor kann via In-Widget-Buttons weiter wechseln; dies steuert nur den Start-Zustand. |
| `theme` | `auto`, `dark`, `light` | `auto` | Wie die anderen Widgets — siehe §2. |
| `clock` | `24`, `12`, `auto` | `24` | Uhrzeit-Format auf der Stunden-Achse, in Show-Slots und im Modal.  `24` erzwingt `17:00`-Stil unabhängig vom Locale; `12` erzwingt `5 PM`-Stil; `auto` lässt FullCalendar nach Locale entscheiden (`en` → AM/PM, `de` → 24h). |
| `cache` | Ganzzahl Sekunden 10..3600 | `300` (5 min) | Server-seitige HTTP-Cache-TTL für JSON-Event-Feed.  Höherer Default als bei den anderen Widgets — Schedule verschiebt sich selten mittags, Payload ist größer. |
| `bg` | URL eines Bildes | keine | Wie das Weekly-Schedule-Widget — siehe §6. |
| `bgcolor` | Hex-Farbe | keine | Wie das Weekly-Schedule-Widget — siehe §6. |
| `timezone` | beliebige IANA-Zone | Stations-Standard | Alle Zeiten in dieser Zone gerendert; definiert auch was "heute" für den Auto-Scroll bedeutet. |

### Datenfeed

Interner JSON-Endpoint unter `/Embed/multi-view-schedule-data`,
aufgerufen vom FullCalendar-Lazy-Loading-Callback für den
aktuell sichtbaren Datums-Bereich.  Output entspricht dem
FullCalendar-Event-Format mit `id`, `title`, `start`, `end`,
`url`, `backgroundColor`, `borderColor`, `textColor`,
`extendedProps.{description, showId}`.  Modified / abgesagte
Episoden werden herausgefiltert.

### Einstellungs-Seite

**Einstellungen → Widgets → Multi-View Schedule** enthält:
- Operator-konfigurierbares Empty-State-Label,
- Live-Vorschau-iframe auf dunklem Backdrop,
- Vorgefertigte `<iframe>`-Embed-Code-Snippets für alle
  drei Default-Views (Day / 2-Day / Week).

### Performance

- **FullCalendar lokal gehostet** unter
  `/js/libs/fullcalendar/` (~282 KB JS + ~26 KB Locales).
  Kein CDN-Round-Trip, keine externe Netzwerk-Abhängigkeit,
  funktioniert hinter Firmen-Firewalls und in air-gapped
  Umgebungen.  Version-pinning siehe
  `frontend/legacy/public/js/libs/fullcalendar/VERSION.txt`.
- **CSS ist im JS gebündelt** (FullCalendar 6 injected es
  zur Laufzeit ins `<head>`) — kein separater Stylesheet-
  Load.
- **Browser-Cache** absorbiert den initialen 308 KB Hit
  nach dem ersten Page-View jedes Visitors.
- **Lazy Event-Fetch**: FullCalendar holt nur die Events
  für die aktuell sichtbare Range, nicht den ganzen Monat.

---

## 8. Track History Widget

Recent-Track-Playout-Log — Besucher wählt einen Tag aus den
letzten 7, wählt eine Seitengröße (10 / 20 / 50 / 100), und
das Widget rendert die gespielten Tracks chronologisch
absteigend.  Klick auf eine Zeile → Modal mit Track-Metadaten
+ Show-Kontext + Click-Through-Link zur Show-URL falls
konfiguriert.

Drop-in-iframe (~500 px hoch, damit 10 Zeilen + Header +
Load-More-Footer reinpassen):

```html
<iframe src="https://ihre-station.example/embed/track-history"
        width="100%" height="500" frameborder="0"
        scrolling="no" style="border: 0; background: transparent;">
</iframe>
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

### URL-Parameter

| Parameter | Werte | Standard | Effekt |
|---|---|---|---|
| `date` | `YYYY-MM-DD` | heute | Zu ladender Tag.  Gecappt auf `[heute - 6 Tage, heute]` — out-of-range snappt auf den nächsten gültigen Wert statt 500. |
| `time` | `HH:MM` (24h) | jetzt (heute) / 23:59 (vergangener Tag) | Obere Schranke der Uhrzeit.  Das Widget zeigt Tracks die VOR diesem Zeitpunkt endeten, neueste zuerst.  Default seed auf "jetzt" → Widget öffnet auf dem zuletzt gespielten Slice. |
| `pagesize` | `10`, `20`, `50`, `100` | `10` | Anzahl Tracks pro Seite.  Besucher kann es in-widget ändern. |
| `exclude_short` | `0`, `1` | Preference (default `1`) | Tracks kürzer als `min_sec` Sekunden ausblenden — fängt Jingles / Station-IDs / Silence-Tails ab.  URL-Param überschreibt die Stations-Preference. |
| `min_sec` | Ganzzahl 1..3600 | Preference (default `60`) | Schwelle in Sekunden für den Exclude-Short-Filter. |
| `theme` | `auto`, `dark`, `light` | `auto` | Wie die anderen Widgets — siehe §2. |
| `cache` | Ganzzahl Sekunden 10..3600 | `60` | Server-seitige HTTP-Cache-TTL. |
| `bg`, `bgcolor` | URL bzw. Hex-Farbe | keine | Wie die anderen Widgets — siehe §6. |
| `timezone` | beliebige IANA-Zone | Stations-Standard | Alle Zeiten in dieser Zone. |

**Zeilen-Format**: `HH:MM - HH:MM Artist - Title` — Start + End-Zeit links in Tabular-Numerics, dann Artist / Title in **fett**.

**Einstellungs-Seite** unter *Widgets → Titelverlauf* enthält zusätzlich die Checkbox **Kurze Titel auslassen** + zugehöriges **Sekunden-Feld** (Auto-Expiry-Stil — Sekunden-Feld erscheint nur wenn Checkbox aktiv).

> **7-Tage-Cap-Begründung.**  Das Widget ist für "was hat
> gerade gespielt"-Neugier gedacht, nicht als
> Langzeit-Archiv.  Tieferer History-Browser-Bedarf wird
> durch das interne Playout-History-Dashboard abgedeckt.

### Datenfeed

Interner JSON-Endpoint unter `/Embed/track-history-data`.
Quelle: `cc_playout_history` LEFT JOIN `cc_files` LEFT JOIN
`cc_show_instances → cc_show` mit Fallback auf
`cc_playout_history_metadata`.  Sechs Row-Arten:

1. **Scheduled File Plays** (`file_id IS NOT NULL`) —
   Title / Artist aus `cc_files`.
2. **Scheduled Webstream-Items** (`file_id IS NULL`) —
   geschrieben von `insertPlayedItem()` bei Schedule-Items
   mit `stream_id`.  Synthetischer "Block"-Eintrag mit
   `title = cc_webstream.description` (Fallback auf
   `name` wenn description leer) und `artist =
   cc_webstream.name` — auch wenn der Stream-Server
   keine ICY-Metadata sendet.
3. **Scheduled Line-In-Items** (`file_id IS NULL`,
   **RASTATIME-only**, benötigt Migration 0047
   `cc_schedule.linein_id`) — geschrieben von
   `insertPlayedItem()` bei Schedule-Items mit
   `linein_id` (Operator hat Line-In aus der Library in
   eine Show gezogen, z.B. "Jabra-Mikro").  Synthetischer
   "Block"-Eintrag mit `title =
   rastatime_linein.description` (Free-Text-Kontext,
   Fallback auf den kurzen Namen wenn description leer)
   und `artist = rastatime_linein.name` (kurzes Label).
   `linein_id` wird per Raw-SQL gelesen, weil die
   Propel-ORM-Klassen vor der RastaTime-Migration
   generiert wurden.
4. **Webstream-Tracks** (`file_id IS NULL`) — geschrieben
   von `insertWebstreamMetadata()` bei eingehender
   ICY-Metadata.  Per-Track-Granularität.
5. **Live-Show-Sessions** (`file_id IS NULL`) — neu
   2026-05-23.  Geschrieben von `ensureLiveShowLogged()`
   als Side-Effect bei `/api/live-info(-v2)`.  Catched
   Episoden mit `time_filled = '00:00:00'`
   (Operator hat Slot ohne Items angelegt, Liquidsoap
   schaltet automatisch auf master_dj).  Artist = "Live
   Show".
6. **Manual Dashboard Source Switches** (`file_id IS NULL`)
   — geschrieben von `insertLineInLog()` bei Operator-
   Toggle im Dashboard.  Artist = "Master Source" /
   "Show Source".

Label für Arten 5+6 konfigurierbar unter Settings →
Widgets → Titelverlauf → "Line-Input label".  Art 3
nutzt stattdessen den per-Line-In `name` aus
`rastatime_linein`, den der Operator in der Line-In-
Library setzt.

Im Modal: über der Show-Zeile steht jetzt die Beschriftung
**"Played in the show:"**.  Bei Webstream-Einträgen ohne
Episoden-Bindung wird der Show-Kontext-Block ausgeblendet.

### Einstellungs-Seite

**Einstellungen → Widgets → Titelverlauf** enthält:
- Operator-konfigurierbares Empty-State-Label,
- **Load more button text** — die Beschriftung des
  Load-More-Knopfs (leer = übersetzter Standard der
  Stationssprache, z. B. „Mehr laden"; seit 2026-11-10),
- Live-Vorschau-iframe auf dunklem Backdrop,
- Zwei vorgefertigte Embed-Code-Snippets (Pagesize 10 + 50).

Das Widget füllt genau die Höhe des iframes.  Passen die
Zeilen nicht hinein (größere Pagesize, Load more), scrollt
die Liste mit eigenem Scrollbalken; Kopfzeile und
Load-More-Knopf bleiben sichtbar (seit 2026-11-10).
Mit der Script-Zeile (siehe *Automatische Höhe*) wächst das
iframe stattdessen mit den Zeilen, und die Seite scrollt.

---

## Stream-Player-Widget (`/embed/player`)

> Neu gebaut am 18.09.2026 im Wellen-Stil — der jQuery-Player von
> 2015 ist Geschichte.  Alte Embed-URLs funktionieren unverändert.

Listen-Live-Knopf für die öffentliche Homepage.  Spielt die unter
**Settings → Streams** aktivierten Streams: Das Widget bevorzugt
Mobile-Streams auf kleinen Bildschirmen, behält nur Formate, die
der Browser des Besuchers dekodieren kann, und fällt bei Ausfall
automatisch auf den nächsten Stream zurück.  Now-Playing-Zeile,
Sendungs-Zeile und die **Next**-Zeile aktualisieren sich über den
Widget-Datenendpunkt (kein Public-API-Schalter nötig); ein als
localhost konfigurierter Icecast-Host wird für entfernte Hörer auf
den Seiten-Host umgeschrieben.

Zwei Layouts:

* **card** (Standard) — kompaktes Panel in der Größenfamilie der
  Now-Playing-Widgets; mit Lautstärkeregler (pro Browser gemerkt).
* **bar** — 56 px hohe Leiste über die volle Breite, gedacht fix am
  Seitenfuß (die Stations-Homepage nutzt sie).

URL-Parameter (alle optional):

| Parameter | Werte | Bedeutung |
|---|---|---|
| `title` | Text | Kopfzeile; ohne ihn wird die Kopfzeile ausgeblendet. |
| `theme` | `auto` / `dark` / `light` | Theming wie bei jedem Widget. |
| `layout` | `card` / `bar` | Layout; das alte `style=premium` mappt weiter auf `bar`. |
| `stream` | `auto` / Stream-Name | Einen konfigurierten Stream festnageln statt der Automatik. |
| `cache` | `10`..`3600` | Metadaten-Poll-Cache in Sekunden. |

Embed-Codes mit Live-Vorschau stehen unter **Settings → Widgets →
Player**.  Die Empty-State-Texte der Metadaten-Zeilen teilen sich
das Widget mit den Now-Playing-Widgets (Abschnitt 9).

---

## Song-Request-Widget (`/embed/song-request`)

Die Hörerseite der [Song Requests](./SONG_REQUESTS.md): Hörer
durchsuchen die Titel des Song-Request-Pools und wünschen sich einen
mit einem Klick.  Pool, Wunsch-Sendungen und Schutzmechanismen
beschreibt dieses Kapitel in §6.

**Settings → Widgets → Song Request** (seit 2026-11-13) enthält:
- einen **Status**-Block: den Pool (mit Link zu Settings → General),
  wie viele Titel gewünscht werden können, offene Wünsche und den
  letzten Wunsch, die Wunsch-Sendungen (Sendungen, deren
  Autoloading-Playlist einen Smart Block mit *Use requests* enthält)
  und ob Cover angezeigt werden (Public RASTATIME API);
- **Texte für Hörer** (seit 2026-11-14): je Text des Widgets ein Feld -
  Suchfeld, Laden, leerer Pool, keine Treffer, die beiden Hinweise,
  der Knopf, die vier Antworten und „nicht verfügbar“.  Ein leeres
  Feld behält den Standardtext, der grau im Feld steht;
- eine Live-Vorschau auf dunklem Hintergrund - ein Klick auf den
  Wunsch-Knopf darin legt einen echten Wunsch an;
- den fertigen Einbettungscode mit Script-Zeile.

Einziger URL-Parameter ist `theme` (`auto` / `dark` / `light`).

**Eigene Texte.**  Die Standardtexte folgen der Sendersprache
(Settings → General → Default Language; übersetzt seit 2026-11-13); der
graue Text in jedem Feld zeigt sie in dieser Sprache.  Ein eigener Text
erscheint genau so, wie Sie ihn eingeben, unabhängig von der
Sendersprache - schreiben Sie ihn in der Sprache Ihrer Website.  Drei
Texte nehmen Zahlen auf: im Suchfeld wird `{total}` zur Zahl der
wünschbaren Titel (*{total} Titel durchsuchen…*), im Hinweis unter der
Liste `{shown}` zur Zahl der gelisteten Titel und `{total}` zur Größe
des Pools, im Hinweis bei vielen Treffern `{shown}` zur Zahl der
gelisteten Treffer.  Der Knopf nimmt bis zu 40 Zeichen auf, jeder
andere Text bis zu 200.  Um zum Standardtext zurückzukehren, leeren Sie
das Feld und speichern.  Nach dem Speichern zeigt die Vorschau auf der
Seite die neuen Texte.

---

## 9. Empty-State-Labels anpassen

Wenn keine aktuelle oder kommende Show / Track vorhanden ist,
zeigt das Widget einen kurzen Platzhalter-Text. Operator können
alle vier Platzhalter ohne Code-Eingriff anpassen unter:

**Einstellungen → Widgets → Current Show/Track**

| Einstellungs-Label | Standard-Wert |
|---|---|
| No show on air: | `No show on air` |
| No upcoming show: | `No upcoming show` |
| No track playing: | `No track playing` |
| No upcoming track: | `No upcoming track` |

Bearbeitungen werden in `cc_pref` persistiert und vom Widget
innerhalb einer Cache-TTL (Standard 60 s) übernommen. Lassen Sie
ein Feld leer, um auf den englischen Default im Placeholder
zurückzufallen.

Dieselbe Einstellungs-Seite enthält auch:

- eine **Live-Vorschau** beider Widgets nebeneinander, sodass
  Sie eine Label-Änderung sofort nach dem Speichern sehen;
- den **vorgefertigten `<iframe>`-Embed-Code** für jedes
  Widget mit absoluter Stations-URL, bereit zum Einfügen in
  den HTML-Code der Homepage.

Die Next-Shows / Latest-Shows Widgets haben eine eigene
Labels-Seite unter:

**Einstellungen → Widgets → Nächste/Letzte Show**

| Einstellungs-Label | Standard-Wert |
|---|---|
| No upcoming shows: | `No upcoming shows` |
| No past shows: | `No past shows` |

Diese Seite enthält außerdem ein **Show-Picker-Dropdown**, das
die Preview-iframes und die Embed-Code-Snippets steuert —
Sendung auswählen, Speichern drücken und den generierten
`<iframe ...>`-Block kopieren, mit der `show_id` schon in der
URL eingebaut.

---

## 10. Der `cache`-Parameter — welche TTL ist richtig?

Der Server cached die zugrunde liegenden Daten für `cache`
Sekunden, bevor er sie regeneriert. Die JS-Abfrage im
iframe entspricht dieser Kadenz, sodass unter hoher Last
jeder Besucher auf den **Browser-Cache** trifft anstatt
auf Ihr Backend.

Empfohlene Werte:

| `cache=` | Wann |
|---|---|
| `30` | Hochpräzise Anzeige, z.B. Lobby-Bildschirm in der Station. Verbraucht ~2 Backend-Anfragen/Min pro Browser. |
| `60` (Standard) | Öffentliche Homepage mit moderatem Traffic. Gute Balance zwischen Frische und Last. |
| `120`–`300` | Sehr hochfrequentierte Einbettung. Tausche bis zu 5 Min Veraltung gegen eine Größenordnung weniger Backend-Anfragen. |
| `> 600` | Nicht empfohlen — die angezeigte Sendung / der Track ist oft bereits beendet, wenn der Browser erneut abfragt. |

> **Operator-Tipp.** Das Widget gleicht veraltete Daten
> aus: Wenn die End-Zeit des aktuellen Items vergeht
> (clientseitig aus den absoluten Zeitstempeln im Payload
> berechnet), feuert das JS sofort eine Anfrage, ohne auf
> das nächste Intervall zu warten. So wechselt eine
> `cache=300` Einbettung trotzdem innerhalb von ~1 s zum
> nächsten Track — die Veraltung betrifft nur die erste
> Anzeige nach einer langen Pause.

> **Wie es unter der Haube funktioniert.** Beide
> Widget-Endpunkte setzen
> `Cache-Control: public, max-age=<cache>`. Apache
> liefert das iframe-HTML; das JS im iframe fragt
> `/embed/now-playing-data` (gleiche Cache-TTL) für
> Refresh-Payloads ab. Der JSON-Endpoint zieht aus
> `Application_Model_Schedule::GetPlayOrderRange()` —
> derselben Quelle, die `/api/live-info` verwendet —
> aber getrimmt auf ~1-2 kB Payload, sodass der
> Round-Trip günstig bleibt.

---

## Cover-Artwork (`?art=`)

> Neu am 18.09.2026.

Zwei Widgets können das Cover des laufenden Titels zeigen:

| Widget | Standard | So ändern Sie es |
|---|---|---|
| Stream Player | per Checkbox **Cover anzeigen** unter Settings → Widgets → Player (ab Werk an) | je Einbettung: `?art=on` / `?art=off` |
| Now Playing — Track | **aus** | je Einbettung: `?art=on` |

Die Player-Checkbox ist eine gespeicherte Einstellung und gilt damit
auch für Einbettungen ohne `art`-Parameter — einschließlich der
Leiste auf der Stations-Homepage.  Ein ausdrückliches `?art=` in der
Einbettungs-URL hat immer Vorrang.

Now Playing bleibt bewusst standardmäßig *aus*: Dieses Widget ist
mit `height="50"` dokumentiert, Cover sind daher opt-in, damit sich
keine bestehende Einbettung von selbst ändert.  Mit `?art=on` wächst
die Box auf rund 48 px — geben Sie dem iframe dann `height="56"`
oder mehr, oder ergänzen Sie die Script-Zeile (siehe *Automatische
Höhe*), dann folgt die Höhe von selbst.

Die Track History zeigt keine Cover.

Was Sie erwarten können:

* **Zuerst das eigene Cover des Titels, dann das Sendungsbild.**  Ein
  Titel mit Artwork zeigt sein Cover.  Bei allem anderen — Webstream,
  Line-In, Titel ohne Artwork — zeigt das Widget seit 2026-09-30 das
  **Bild der laufenden Sendung** (Calendar → Sendung → *Show image*);
  ein Live-Relais wie die BBC-Stunde trägt so das Bild, das Sie dieser
  Sendung gegeben haben.  Ohne Sendungsbild erscheint das
  **Standard-Cover** (Settings → Widgets → Player, seit 2026-10-01;
  beim Hochladen auf 256 px verkleinert), und ohne dieses fällt das
  Bild einfach weg und der Text rückt nach.  Das Sendungsbild wird so
  ausgeliefert, wie es hochgeladen wurde (keine Verkleinerung) —
  halten Sie es klein, höchstens einige hundert KB.
* **Der Stream Player folgt dem Stream Label.**  Bei *Artist - Title*
  oder *Show - Artist - Title* (Settings → Streams) arbeitet der
  Player wie oben.  Bei *Station name - Show name* erfährt der Hörer
  den Titel nicht; der Player nennt daher (seit 2026-10-01) die
  Sendung in der Überschrift mit dem Stationsnamen darunter, zeigt
  das Sendungsbild oder das Standard-Cover — nie ein Titel-Cover —
  und seine *Next*-Zeile nennt die nächste Sendung.  Das Widget Now
  Playing — Track behält die Reihenfolge „Titel zuerst"; es ist per
  Definition ein Titel-Widget.
* **Cover brauchen die öffentliche API.**  Sie kommen vom selben
  Endpunkt wie beim Song-Request-Widget, freigeschaltet über
  Settings → Preferences → *Public API*.  Ist der Schalter aus,
  funktionieren die Widgets weiter, nur ohne Bilder.

Erscheinen selten Cover, liegt es fast immer an der Bibliothek und
nicht am Widget: Nur Dateien, deren Artwork mitimportiert wurde,
haben eines.

---

## 11. Themes

Drei Modi, gesteuert über den `theme`-URL-Parameter:

| `theme=` | Effekt |
|---|---|
| `auto` (Standard) | Folgt der einbettenden Seite: Mit der `widgets.js`-Zeile auf der Seite (Abschnitt *Automatische Höhe*) liest das Widget die Farbe der Seite hinter sich - helle Schrift auf dunkler Seite, dunkle auf heller - und folgt sofort, wenn die Seite zwischen hell und dunkel umschaltet. Ohne das Skript, oder wenn hinter dem Widget nur ein Bild liegt, entscheidet die Einstellung des Browsers (`prefers-color-scheme`). |
| `dark` | Erzwingt helle Schrift (verwenden Sie dies, wenn Ihre einbettende Seite dunkel ist, aber das OS des Besuchers auf hell eingestellt ist). |
| `light` | Erzwingt dunkle Schrift. |

Seit 2026-12-18 folgt `auto` der Seite, nicht dem Browser des
Besuchers: Vorher zeigte eine dunkle Website jedem Besucher,
dessen Browser auf hell steht, dunkle Schrift.  Eine Seite,
deren Farbe das Skript nicht lesen kann (ein Hintergrundbild),
sagt es mit `data-rt-scheme="dark"` oder `"light"` am iframe
selbst; ändert sie das Attribut, schaltet das Widget mit um.

Der Hintergrund des Widgets ist **immer transparent**,
sodass es in das integriert, wie die einbettende Seite
aussieht. Der Font-Stack verwendet standardmäßig die
System-Schrift der einbettenden Seite.

Wenn Sie eigenes CSS benötigen, ist der einfachste Weg,
das iframe in einen eigenen gestylten Container zu wickeln
und sich auf den transparenten Hintergrund zu verlassen:

```html
<div class="my-station-now-playing-card">
    <iframe src=".../embed/now-playing-show?theme=dark" ...></iframe>
</div>
```

---

## 12. Authentifizierung

Keine. Die Now-Playing-Widgets sind absichtlich
öffentlich: Der ganze Zweck ist, dass jeder Besucher auf
Ihrer öffentlichen Stationswebsite sehen kann, was auf
Sendung ist. Es gibt keinen API-Schlüssel, kein
Session-Cookie, keine Pro-Besucher-Auth.

Das ist sicher, weil die Widgets nur die Daten exponieren,
die ein Hörer ohnehin im Player sehen würde (Sendungs- /
Track-Name + Zeiten). Sie exponieren **nicht**:

- Hörerzahlen
- Stream-Quellen-Zustand (Show DJ / Master DJ / Auto DJ)
- Operator-Namen
- Aufnahme-Zustand
- Interne IDs

Wenn Sie ein reicheres authentifiziertes Widget benötigen
(z.B. zeigt, welcher DJ gerade auf Sendung ist), öffnen
Sie stattdessen das passwortgeschützte
[Dashboard](./DASHBOARD.md).

---

## 13. Cross-Origin-Einbettung

Zwei Einstellungen entscheiden, ob ein Browser ein Widget
in einer anderen Webseite anzeigt.  Beide müssen es
erlauben, sonst zeigt der Browser statt des Widgets einen
Platzhalter (Firefox: „darf diese eingebettete Seite nicht
öffnen").

1. **Seite von RASTATIME (öffentlicher HTTPS-Host).** Die
   Studio-Oberfläche wird mit `X-Frame-Options: SAMEORIGIN`
   ausgeliefert, damit keine fremde Seite sie einbetten
   kann.  Für die Widgets unter `/embed/` tritt an seine
   Stelle `Content-Security-Policy: frame-ancestors 'self' <Seiten>`,
   sobald die erlaubten Webseiten in
   `config\apache-site.conf` eingetragen sind (seit
   2026-11-10):
   ```
   Define RT_EMBED_ANCESTORS "https://radio.example.org https://www.radio.example.org"
   ```
   Durch Leerzeichen getrennt, jeweils mit `https://`;
   danach Apache neu starten (`RASTATIME-APACHE`; die
   Hörer-Streams unter `/stream/` verbinden sich neu, also
   einen ruhigen Moment wählen).  Ohne die Zeile kann nur
   der RASTATIME-Host selbst die Widgets anzeigen.  Die
   LAN-Adresse über http sendet keinen der beiden Header.
2. **Seite Ihrer Webseite.** Sendet Ihre Webseite selbst
   einen `Content-Security-Policy`-Header, muss er Frames
   vom RASTATIME-Host erlauben, z. B.
   `frame-src 'self' https://rastatime.example.org;`.
   Eine Richtlinie nur mit `default-src 'self'` sperrt
   jedes eingebettete Widget.  Das wird am Webserver oder
   im CMS Ihrer Webseite eingestellt, nicht in RASTATIME.

Prüfen: Webseite öffnen, dann die Browser-Konsole (F12).
„Refused to display … X-Frame-Options" oder
„frame-ancestors" weist auf Seite 1, „violates …
frame-src / default-src" auf Seite 2.

Wenn Sie zuvor versucht haben, über JavaScript-Snippet
einzubetten und auf CORS-Fehler gestoßen sind, umgeht der
Wechsel zum iframe-Ansatz (dieses Kapitel) das Problem
vollständig.  Die Script-Zeile der *Automatischen Höhe* ist
kein solches Snippet: Sie bemisst nur die iframes und holt
keine Daten, braucht also kein CORS - die Richtlinie Ihrer
Website muss sie aber als Script erlauben (`script-src`).

---

## 14. Fehlerbehebung

### "Widget zeigt 'No show on air', aber eine Sendung läuft"

- Verifizieren Sie, dass die Sendung tatsächlich läuft —
  prüfen Sie das interne [Dashboard](./DASHBOARD.md) oder
  den Hauptstream der Station.
- Der serverseitige Cache könnte noch veraltete Daten
  haben. Warten Sie bis zu `cache` Sekunden (Standard 60)
  oder laden Sie die übergeordnete Seite des iframes hart
  neu.

### "Widget zeigt überhaupt nichts (leeres iframe)"

- Verifizieren Sie, dass die iframe-URL aus dem
  Browser-Kontext der einbettenden Seite erreichbar ist.
  Öffnen Sie die URL direkt in einem neuen Tab — sie
  sollte das Widget eigenständig rendern.
- Prüfen Sie die Browser-Konsole (Rechtsklick iframe →
  Element untersuchen → Konsole) auf JS-Fehler.
- Stellen Sie sicher, dass RASTATIMEs Apache die
  iframe-URL auf dem öffentlichen Hostnamen ausliefert,
  der unter Einstellungen → Allgemeine Einstellungen
  konfiguriert ist.

### "Das Widget behält seine feste Höhe / wird abgeschnitten"

- Steht die Zeile `<script src=".../embed/widgets.js">` auf der
  veröffentlichten Seite?  Manche Editoren entfernen `<script>`
  beim Speichern - prüfen Sie den Seitenquelltext.
- Browser-Konsole (F12): Ein blockiertes Script („Refused to
  load the script", ein Consent-Tool) bedeutet Seite 2 aus
  Abschnitt 13 - geben Sie den RASTATIME-Host für Scripts frei.
- Das iframe darf kein `data-rt-autoheight="off"` tragen, und
  sein `src` muss auf denselben RASTATIME-Host zeigen wie das
  Script.

### "Dunkle Schrift auf dunkler Seite (oder helle auf heller)"

Das Widget läuft mit `theme=auto` und sieht die Seite nicht:
Ergänzen Sie die Zeile `<script src=".../embed/widgets.js" async=""></script>`
(Abschnitt *Automatische Höhe*) oder setzen Sie `?theme=dark` /
`?theme=light`.  Liegt hinter dem Widget nur ein Bild, setzen
Sie `data-rt-scheme="dark"` (oder `"light"`) an das iframe.

### "Widget-Hintergrund ist weiß, aber ich möchte dunkel"

Fügen Sie `?theme=dark` zur iframe-URL hinzu. Wenn es der
OS-Präferenz des Besuchers folgen soll, verwenden Sie
`?theme=auto` (Standard).

### "Countdown zeigt -00:00 und bleibt dort"

Die End-Zeit des aktuellen Items ist vergangen, aber das
Widget hat die neuen Daten noch nicht aufgenommen. Das
erholt sich innerhalb von ~1 s dank des Early-Poll-
Mechanismus. Wenn es länger anhält, ist möglicherweise
die Playout-Engine gestoppt — prüfen Sie
`Get-Service RASTATIME-PLAYOUT`.

### "On-Air-Today Widget ist leer, obwohl Sendungen geplant sind"

- Prüfen Sie, ob *heute* in der Stations-Zeitzone noch
  kommende Sendungen hat: spät nachts wird das Widget
  legitim leer, bis die nächste Stations-Mitternacht
  vorüberzieht.  Um vorauszuschauen, pinnen Sie einen
  bestimmten Tag via `?day=YYYY-MM-DD`.
- Verifizieren Sie, dass die Sendungen tatsächlich im
  Kalender geplant sind — abgesagte Episoden
  (`modified_instance = TRUE`) werden by-design
  herausgefiltert.
- Wenn die iframe-URL `?timezone=...` enthält, überschreibt
  das die Stations-Zeitzone für die "heute"-Berechnung.
  Ein `?timezone=Asia/Tokyo`-Embed zeigt Tokios Heute,
  was an der Station bereits morgen sein kann.

### "Next / Latest Shows Widget zeigt den Empty-Placeholder"

- Verifizieren Sie, dass die iframe-URL `?show_id=N`
  (bevorzugt) oder `?show=Name` enthält.  Die
  Einstellungs-Seite (§5) generiert den Snippet mit der
  ID schon eingebaut — kopieren Sie ihn von dort, statt
  die URL handschriftlich zu basteln.
- Bestätigen Sie, dass die Sendung tatsächlich künftige
  Episoden im Kalender hat (für Next Shows) oder
  mindestens einmal gesendet wurde (für Latest Shows).
  Eine brandneue Sendung ohne ausgestrahlte Episoden zeigt
  im Latest-Widget den Empty-Placeholder bis die erste
  Episode beendet ist.
- `modified_instance = TRUE`-Zeilen werden by-design
  herausgefiltert (passend zum internen Dashboard).  Eine
  Sendung, deren einzige kommende Episode verschoben
  oder abgesagt wurde, zeigt Empty, bis eine neue
  Episode generiert wird.

### "Der Nachhör-Link tut beim Klicken nichts"

Die Adresse erscheint, wenn die Maus über dem Link steht, aber ein
Klick öffnet die Seite nicht: Das iframe auf Ihrer Website trägt ein
`sandbox`-Attribut (manche Website-Editoren setzen `sandbox=""` von
selbst).  Ein Rahmen mit Sandbox darf die Seite um ihn herum nicht
wechseln, und der Browser verwirft den Klick ohne Meldung.  Entfernen
Sie das Attribut in der Code-Ansicht des Editors, oder erlauben Sie,
was das Widget braucht:

```html
sandbox="allow-scripts allow-same-origin allow-top-navigation-by-user-activation"
```

Ohne `allow-scripts` aktualisiert sich das Widget außerdem nicht, passt
seine Höhe nicht an und folgt nicht den Farben der Seite.  Prüfen Sie
nach dem Speichern den Seitenquelltext - setzt der Editor `sandbox=""`
wieder ein, fügen Sie das iframe am Editor vorbei ein (zum Beispiel
über ein eigenes HTML-Modul).

### "Der Website-Editor meldet einen Fehler bei der Script-Zeile"

Einbettungscode, der vor dem 18. Dezember 2026 kopiert wurde, endet mit
`async></script>`, einem Attribut ohne Wert.  Das ist gültiges HTML,
aber manche Website-Editoren (zum Beispiel Joomla) lehnen es beim
Speichern des Beitrags ab.  Schreiben Sie stattdessen `async=""` - die
Einstellungsseiten geben den Code seitdem so aus:

```html
<script src="https://ihre-station.example/embed/widgets.js" async=""></script>
```

---

## Wohin als Nächstes

* [Dashboard](./DASHBOARD.md) — die interne Version
  derselben Daten, mit vollen Operator-Kontrollen.
* [Streams](./STREAMS.md) — die zugrunde liegenden
  Audio-Streams, die die Widgets beschreiben.
* [BACKLOG.md](../../../BACKLOG.md) — kommende
  Widget-Wellen (Next Shows / Latest Shows, Weekly
  Program Erweiterungen, Track History).
