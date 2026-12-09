# Bibliothek

> **Wo Sie sich im Handbuch befinden.** Dies ist eines der
> **Inhalt und Bibliothek**-Kapitel. Für detaillierte
> Informationen pro Eingabetyp siehe auch
> [Webstreams](./WEBSTREAMS.md) und [Line-In](./LINE_IN.md),
> die als eigene Bibliotheks-Items verfolgt werden.

Die **Bibliothek** ist das Inventar jedes Audiomaterials,
das RASTATIME auf Sendung bringen kann. Sie hat fünf
Item-Typen:

| Typ | Was es ist | Wo die Zeilen leben |
|---|---|---|
| **Track** | Eine einzelne Audiodatei (MP3, M4A, OGG, Opus, ...; WAV und FLAC werden beim Import standardmäßig in MP3 umgewandelt). | `cc_files` |
| **Smart Block** | Eine *Abfrage* — "wähle N Tracks, wo Genre = Pop und BPM > 100", ausgewertet zur Build-Zeit. | `cc_block` + `cc_blockcontents` (Kriterien) |
| **Playlist** | Eine geordnete Liste von Items: Tracks, Smart Blocks, Webstreams oder Line-Ins. | `cc_playlist` + `cc_playlistcontents` |
| **Webstream** | Eine URL, die auf eine andere Icecast- / Shoutcast- / einfache HTTP-Audioquelle zeigt. | `cc_webstream` |
| **Line-In** | Ein benannter Live-Audio-Eingang auf der Operator-Maschine. | `rastatime_linein` |

Aus der Bibliothek ziehen Sie beim Füllen einer Sendung.

---

## 1. Die Bibliotheksseite

Bibliothek → öffnet die Tabellenansicht mit einer Zeile pro
Item.

```
  ┌─────────────────────────────────────────────────────────────────┐
  │  Bibliothek                                         ▼  Hochladen │
  ├─────────────────────────────────────────────────────────────────┤
  │  Filter:  [Typ ▾]  [Ersteller ▾]  [Genre ▾]  [Länge ▾]          │
  │  Suche:   [_______________________________]                     │
  ├──┬──────────┬────────────────┬──────────┬──────────┬─────────┬──┤
  │  │ Typ      │ Titel          │ Ersteller│ Länge    │ Besitzer│  │
  ├──┼──────────┼────────────────┼──────────┼──────────┼─────────┼──┤
  │ ◯│ Track    │ Song A         │ Artist 1 │ 03:42    │ admin   │  │
  │ ◯│ Track    │ Song B         │ Artist 2 │ 04:15    │ admin   │  │
  │ ◯│ Smart B. │ Hot pop        │ —        │ ~30:00   │ admin   │  │
  │ ◯│ Playlist │ Morgensendung  │ —        │ 60:00    │ host1   │  │
  │ ◯│ Webstream│ BBC Radio 1    │ —        │ 60:00    │ admin   │  │
  │ ◯│ Line-In  │ Studio-Mixer   │ —        │ ∞        │ admin   │  │
  └──┴──────────┴────────────────┴──────────┴──────────┴─────────┴──┘
```

### Filter-Chips

Die Chips über der Tabelle schränken die sichtbaren Zeilen
ein. Sie kombinieren sich mit **UND**: Setzt man *Typ =
Track* und *Genre = Pop*, werden nur Pop-Tracks gezeigt.
Löschen Sie jeden Chip mit seinem **×**.

| Chip | Wofür gefiltert wird |
|---|---|
| **Typ** | Track / Smart Block / Playlist / Webstream / Line-In. Das fünf-farbige Chip-Set in der Spaltenüberschrift spiegelt dies wider. |
| **Ersteller** | Der Metadaten-Ersteller (Künstler) des Tracks, nicht der Upload-Besitzer. |
| **Genre** | Metadaten-Genre-Tag. |
| **Länge** | Grobe Buckets (< 30 s, 30 s – 2 min, 2 – 10 min, > 10 min, ∞). |
| **Besitzer** | Der RASTATIME-Benutzer, der das Item importiert hat. DJs sind auf ihre eigenen Items beschränkt; Admins sehen alles. |

> **Operator-Tipp.** Die Chips färben auch die Zeilen-Badges
> ein. Nach ein paar Wochen mit demselben Set lesen Sie die
> *Typ*-Spalte nicht mehr und lesen nur die Farben: blau =
> Track, grün = Line-In, gelb = Block, orange = Stream,
> lila = Playlist.

> **Restzeit und Crossfades (seit 2026-10-06).** Musik-Zeilen überlappen
> sich um ihren Crossfade (Hauswert 3 s bzw. der Wert des Track-Typs;
> Jingles 0), darum ist die Restzeit einer Sendung die *ausgelegte* Zeit:
> vom Ende der letzten Zeile bis zum Sendungsende – die Zahl in der
> Fußzeile des Show Builders. Ein Smart Block mit „Verbleibende Zeit in
> der Sendung" wird gegen diese Zeit gewählt, zwischen seinen echten
> Nachbarn, sodass die letzte Zeile bis auf etwa eine Sekunde am
> Sendungsende endet (der Löser des Blocks ist zufällig; der Pool
> entscheidet, was möglich ist). Ein Block mit *Dauer in Zeit* wird
> genauso gewählt (Operator-Entscheidung 2026-10-06): 12 Minuten sind 12
> Minuten **Sendezeit**, nicht Titelsumme – eine StationID nach drei
> solchen Blöcken sitzt bei 12:00, 24:xx und 36:xx der Stunde. Ein Jingle
> zwischen zwei Musiktiteln kostet seine eigene Länge plus die 3 s
> Überlappung, die er unterbricht.

### Freitext-Suche

Die **Suche**-Box läuft über **Titel, Ersteller, Album,
Genre, Dateiname** bei Tracks; **Name** bei Blocks /
Playlists / Webstreams / Line-Ins. Sie verwendet einen
Substring-Match — eingeben von `bowie` matched "David
Bowie", "BOWIE" und "bowie-heroes.mp3".

**Anzeige für aktive Filter (seit 2026-10-09).** Solange Suchtext
oder ein Feld der erweiterten Suche gesetzt ist, erhält die Suchbox
einen Rahmen in der Akzentfarbe und zeigt rechts, wie viele Einträge
der gewählten Art passen („13 von 11.108 Titeln", „0 von 32 Smart
Blöcken"; seit 2026-10-18 nennt die Zahl die Art - Titel, Playlisten,
Smart Blöcke, Webstreams, Podcasts, Line-Eingänge). Das **×** neben
dieser Zahl leert den Suchtext und alle Felder der erweiterten Suche
in einem Zug.

**Podcasts (seit 2026-10-21).** Die Podcast-Liste hat dasselbe
Suchfeld: Es durchsucht **Titel** und **Creator** des Podcasts ohne
Rücksicht auf Groß-/Kleinschreibung und zeigt „X of N podcasts" und das
**×** genauso.  Der Pfeil der erweiterten Suche ist dort ausgeblendet -
er gehört zu den anderen Arten.

> **Wie es unter der Haube funktioniert.** Die Suche läuft
> serverseitig über `LibraryController::contentsFeedAction`.
> Das DataTable-Widget sendet den Suchbegriff + den
> aktuellen Chip-Zustand als URL-Parameter; der Controller
> baut eine PostgreSQL-`ILIKE`-Abfrage gegen die relevanten
> Spalten zusammen. Auch die Paginierung ist serverseitig,
> sodass eine Bibliothek mit 100.000 Tracks nicht 100.000
> Zeilen in den Browser lädt.

### Spalten sortieren

Klicken Sie auf eine Spaltenüberschrift zum aufsteigenden
Sortieren; klicken Sie erneut für absteigend. Die
Standard-Sortierung ist **Titel, aufsteigend**.

### Tabellen-Layout

Ziehen Sie eine Spalte an ihrer Überschrift, um sie zu
verschieben; die Schaltfläche **Spalten** (Listen-Symbol) über
der Tabelle blendet Spalten ein und aus, die Auswahl
**… anzeigen** darunter legt die Zeilen pro Seite fest.
RASTATIME merkt sich dieses Layout — Spaltenreihenfolge,
sichtbare Spalten, Zeilen pro Seite und Sortierung — **pro
Benutzer auf dem Server**; es folgt Ihnen also in jeden Browser
und auf jeden Rechner. Seit 2026-10-24 werden die **sichtbaren
Spalten je Medientyp** gemerkt: Tracks, Playlists, Smart Blocks,
Webstreams und Line-Ins haben jeweils ihren eigenen Satz, und die
Schaltfläche **Spalten** bearbeitet immer den Satz des gerade
geöffneten Reiters. Ein noch nie angepasster Reiter beginnt mit
einer sinnvollen Vorgabe (Tracks: Cover, Titel, Interpret, Typ,
Genre, Länge, Hochgeladen; Playlists und Smart Blocks: Titel,
Beschreibung, Länge, Ersteller, Zuletzt geändert; Webstreams:
Titel, Beschreibung, Website, Länge, Ersteller, Zuletzt geändert;
Line-Ins: Titel, Beschreibung, Länge, Zuletzt geändert). Die
Track-Tabelle des Dashboards und die
im Kalender-Dialog **Sendungsinhalte verwalten** haben je ein
eigenes Layout (der Dialog hat keine Spalte *Actions*); die
Tabelle *Scheduled Shows* daneben teilt ein Layout zwischen
beiden Orten. Suchen und die aktuelle Seite werden nicht
gemerkt — die Tabelle öffnet immer auf Seite 1. Beim Scrollen
durch die Zeilen bleiben Suchzeile, Spaltenüberschriften und
Seitenleiste sichtbar.

**Deaktivierte Tracks sind ausgegraut** (seit 2026-12-09): Ein Track
mit *Track deaktiviert* erscheint in den Track-Tabellen blass - auf
der Library-Seite, im Dashboard und im Kalender-Dialog
**Sendungsinhalte verwalten**; eine ausgewählte Zeile behält ihre
Auswahlfarbe.  Blenden Sie die Spalte **Deaktiviert** ein, um den
Grund zu sehen: *Ja (von Hand)*, *Ja (abgelaufen)* oder *Ja (noch
nicht aktiv)*.  Ein deaktivierter Track wird von Smart Blocks nicht
ausgewählt (siehe *Track deaktiviert* unter
[Track-Metadaten bearbeiten](#track-metadaten-bearbeiten)).

---

## 2. Tracks

### Tracks importieren

Drei Wege:

#### 2.1 Browser-Upload (einmalig)

Bibliothek → **Hochladen** → Dateien auf den Upload-Bereich
ziehen oder anklicken zum Auswählen.

| Feld | Hinweise |
|---|---|
| **Datei** | Eine von: MP3, M4A, MP4, AAC, OGG, OGA, Opus, FLAC, WAV, MP2, MP1, AU - seit 2026-10-14 dieselbe Liste, die der lokale Import-Ordner und der FTP-Import annehmen. Verlustfreie Dateien werden beim Import standardmäßig in MP3 umgewandelt (siehe *Dateiformate beim Import* unten). |
| **Besitzer** | Standardmäßig Sie. Admins können überschreiben. |

Der Upload startet den Analyzer (Metadaten +
Abspielbarkeits-Prüfung) und fügt die Zeile zur Bibliothek
hinzu. Große Dateien können einige Sekunden dauern, bis sie
erscheinen, weil die Abspielbarkeits-Dekodierung die gesamte
Datei von Anfang bis Ende prüft.

> **Wo die Datei landet (seit 2026-10-24).**  Der Analyzer legt jeden
> Track unter `imported/<Interpret>/<Album>/` in der Bibliothek ab
> (Interpret und Album wie getaggt; ohne Album-Tag nur
> `imported/<Interpret>/`).  Eine Datei **ohne Interpreten-Tag**
> kommt nach `imported/tagless/` - vor dem 2026-10-24 lagen solche
> Dateien direkt in `imported/`.  Der Ordner ist nur der Ablageort;
> die Bibliothek zeigt den Track in jedem Fall nach seinen Tags.
> Taggen Sie die Datei also vorher, wenn sie unter ihrem Interpreten
> abgelegt werden soll.
>
> **Cover.**  Ein eingebettetes Cover wird als fünf JPG-Größen
> (32 bis 512 px) unter `imported/artwork/` gespeichert; mehr wird
> seit dem 2026-10-24 dafür nicht geschrieben.  Die kleinen
> Cover-Vorschauen in Bibliothek und Editor entstehen aus diesen JPGs,
> wenn die Seite sie anfordert.  Seit dem 2026-12-08 lädt die
> Bibliothekstabelle jede Vorschau über einen signierten Link
> (`cover.php?...`), den der Server ohne Datenbankverbindung
> beantwortet; eine lange Tabellenseite (bis zu 2000 Zeilen) nimmt
> DJ-Anmeldungen und dem Playout damit keine Datenbank-Kapazität mehr
> weg.  Ein solcher Link zeigt dieses eine Cover jedem, der ihn hat,
> ohne Anmeldung; er ändert sich, wenn sich das Cover ändert.

#### 2.2 Lokaler Import-Ordner (Batch)

Konfigurieren Sie einmalig Einstellungen → **Lokale Maschine**
→ **Lokaler Import-Ordner**. Dann legen Sie Dateien in
dieses Verzeichnis auf dem Server; sie erscheinen beim
nächsten Analyzer-Poll (standardmäßig alle 60 s) in der
Bibliothek. Unterordner werden rekursiv durchsucht. Siehe
[Lokale Maschine](./LOCAL_MACHINE.md).

> **Operator-Tipp.** Verwenden Sie den lokalen Import-Ordner
> für jeden Batch über einem Dutzend Dateien. Der
> Browser-Uploader hält die Anfrage offen, bis der Analyzer
> fertig ist; ein 200-Datei-Batch kann die Anfrage viele
> Minuten offen halten, und der Operator gibt auf.

#### 2.3 Podcast-Abonnement (wiederkehrend)

Einstellungen → **Podcasts** → **Abonnieren**. Fügen Sie
eine RSS-Feed-URL ein, optional einen Standard-Track-Typ,
eine Auto-Ablauf-Richtlinie (Episoden älter als N Tage
löschen). Neue Episoden werden vom Worker-Job-Runner
heruntergeladen und genau wie manuelle Uploads als Tracks
importiert.

> **Wie es unter der Haube funktioniert.** Podcast-Fetching
> basierte früher auf Celery; auf RASTATIME (Windows) läuft
> die Episode synchron in der API (ausgelöst aus der
> Web-Oberfläche oder der Feed-Prüfung), die Datei und ihren
> Bibliothekseintrag direkt schreibt.
>
> **Episoden-Dateien (seit 17.09.2026)** landen in einem Ordner
> pro Podcast innerhalb der Bibliothek: `imported/<Podcast-Name>/`.
> Wird ein Podcast umbenannt, beginnt für künftige Episoden ein
> neuer Ordner; vorhandene Dateien bleiben, wo sie sind.

### Dateiformate beim Import (seit 2026-10-14)

Ganz gleich, auf welchem Weg ein Track ankommt - Upload, lokaler
Import-Ordner, FTP-Import oder Massenimport -, der Analyzer prüft das
Audio in der Datei (nicht ihre Endung), bevor er sie ablegt:

- **MP3, MP2, MP1, AAC in M4A / MP4, OGG Vorbis und Opus** werden
  unverändert importiert und nie neu kodiert.
- **Rohes AAC (`.aac`)** wird immer ohne Neukodierung in eine `.m4a`
  umverpackt: Eine rohe AAC-Datei hat keinen Index, ihre Länge lässt
  sich nur schätzen, und sie kann keine Tags tragen.
- **Verlustfreies Audio** - WAV, FLAC, AU, Apple Lossless in M4A -
  wird in **MP3 mit 320 kbit/s** umgewandelt, solange Einstellungen →
  **Lokale Maschine** → **Importformat** eingeschaltet ist (der
  Standard).  Das verlustfreie Original wird nicht aufbewahrt; Tags,
  Expiry- und Enable-Datum, das Land und ein eingebettetes Cover werden
  übernommen.
  Schlägt eine Umwandlung fehl, wird das Original unverändert
  importiert.  Einzelheiten: [Lokale Maschine](./LOCAL_MACHINE.md),
  Abschnitt 5.
- **Tags werden aus jedem Format gelesen.**  Neben ID3 in MP3-Dateien
  liest der Analyzer die Tags in WAV-Dateien (ID3-Block und RIFF
  INFO), die Kommentare von FLAC-, OGG- und Opus-Dateien und die Felder
  von M4A-Dateien, einschließlich Beschreibung / Kommentar, der Daten und des
  Landes (nächster Abschnitt).  Vor dem 2026-10-14 wurden die Tags
  in WAV-Dateien nicht gelesen, und eine rohe `.aac` mit ID3-Tag
  scheiterte beim Import.

Podcast-Episoden gehören nicht dazu: Sie werden direkt in die
Bibliothek heruntergeladen (Abschnitt 2.3) und behalten ihr Format.
Seit 2026-10-24 wird jede heruntergeladene Episode dennoch direkt
nach dem Download auf **Lautheit gemessen** (EBU R128), damit das
Playout ihre echte Titelverstärkung anwendet statt einer Näherung.
Episoden von vor diesem Datum holen Sie mit **Settings → Streams →
Measure loudness** nach; der Knopf misst nur Dateien ohne Werte.

Seit 2026-11-26 erkennt der Download auch die **Cue-Punkte** der
Episode - mit derselben Stille-Erkennung wie bei einem Upload (leiser
als −60 dB für mindestens 0,3 s am Anfang oder am Ende) -, sofern beim
Standard-Track-Type des Podcasts **Analyze cue points** eingeschaltet
ist (Settings → Track Types).  Vorher behielt eine Episode ihre volle
Länge: Endete sie mit einer Minute Stille, lief diese Minute als
Sendeloch.  Jetzt hat die Sendung diese Zeit frei, und Auto DJ kann
sie füllen.  Mehr als 30 s Stille am Ende werden als Warnung im
API-Log vermerkt - eine solche Episode ist oft schon an der Quelle
fehlerhaft; prüfen Sie sie im Titel-Editor.  Episoden, die vor dem
2026-11-26 heruntergeladen wurden, sind an diesem Tag einmal
nachgemessen worden.  Seit 2026-11-28 kürzt der Download auch einen langen
Ausklang oder eine lange Einblendung, die auf Sendung leiser als −50 dB
ist, wie **Cue Points** (Abschnitt 6).

### Daten und Land aus den Tags (seit 2026-11-08)

Drei Felder des Track-Editors werden beim Import aus den Tags der Datei
gefüllt - ID3-`TXXX`-Frames in MP3-Dateien, und dieselben Namen als
Kommentare von FLAC-, OGG- und Opus-Dateien, als Freiform-Felder in
M4A-Dateien oder im ID3-Block einer WAV-Datei:

| Tag-Name | Feld | Format |
|---|---|---|
| `Expiry` oder `Expiry Date` | **Ablaufdatum** | `2026-11-08` oder `20261108` |
| `Enable Date` oder `Enabled From` | **Aktiv ab** | `2026-11-08` oder `20261108` |
| `Country` | **Land** | freier Text wie im Tag, z. B. `Austria` |

Groß- und Kleinschreibung, Leerzeichen, Unter- und Bindestriche im
Tag-Namen spielen keine Rolle (`EXPIRY_DATE` ist `Expiry Date`).  Ein
Datum in einem anderen Format wird übergangen; das Analyzer-Log nennt
die Datei.  Ein erreichtes Ablaufdatum oder ein noch in der Zukunft
liegendes Aktivierungsdatum deaktiviert den Track sofort.  Das Land
wird nur gefüllt, wenn der Track noch keines hat.

**Bekannte Einschränkung: Daten in M4A-Dateien.**  In einer M4A-Datei
stehen die beiden Daten, das Land und der Medientyp in
*Freeform*-Feldern (`----:com.apple.iTunes:Expiry`, `Enable Date`,
`COUNTRY`, `MEDIATYPE`).  RASTATIME schreibt sie dort hinein, wenn es
eine rohe AAC-Datei umpackt, und liest sie beim Import zurück; andere
Tag-Editoren und Player zeigen diese Felder aber nicht immer an oder
behalten sie beim Speichern nicht.  Das betrifft nur eine M4A-Datei,
die Sie außerhalb von RASTATIME bearbeiten und erneut importieren:
Prüfen Sie nach einem solchen Import ihre Daten im Track-Editor.  Die
Daten eines Tracks in der Bibliothek liegen in der Datenbank und sind
davon nie betroffen - RASTATIME schreibt keine Dateien um.

**Tags neu einlesen** übernimmt das Land ebenfalls aus der Datei (seit
2026-11-24 behält eine Datei ohne den Tag das in RASTATIME gesetzte Land), aber nie die beiden Daten: Ein in
RASTATIME gesetztes Datum bleibt.  Vor dem 2026-11-08 importierte
Tracks erhalten ihr Land einmalig aus ihren Tags mit
`manage.py backfill_country --yes` auf dem Studiorechner; der Befehl
füllt nur leere Länder und zählt ohne `--yes` nur.

### Track-Typ aus dem Media-Type-Tag (seit 2026-11-09)

Eine Datei kann ihren Track-Typ selbst mitbringen: Nennt ihr Tag
**Media Type** einen Track-Typ, den RASTATIME kennt, erhält der Track
beim Import genau diesen Typ.

- **Wo der Tag steht:** im ID3-Standardframe `TMED` (Media Type) in
  MP3-Dateien; `MEDIATYPE` - oder `MEDIA`, wie MusicBrainz Picard ihn
  schreibt - in FLAC-, OGG- und Opus-Kommentaren und
  M4A-Freiform-Feldern; `TMED` im ID3-Block einer WAV-Datei.  Das
  Genre (`TCON`) bleibt das Genre.
- **Was drinstehen muss:** der Code oder der Name eines Track-Typs,
  Groß- und Kleinschreibung egal - `Jingles`, `JINGLES` und `jngl`
  meinen alle *Jingles*.  Es zählen nur die Typen, die der
  Upload-Dialog anbietet (Einstellungen → Track-Typen, *Visibility*
  aktiviert).
- **Wogegen er gewinnt:** gegen den im Upload-Dialog gewählten Typ und
  gegen den Track Type Upload Default (den auch der Import-Ordner
  verwendet).
- **Cue-Punkte folgen ihm:** Ob der Import Cue-Punkte erkennt, ist
  eine Einstellung des Track-Typs (*Analyze cue points*); mit dem Tag
  entscheidet der Typ aus dem Tag.
- **Alles andere wird verworfen:** Ein leerer Tag, ein falsch
  geschriebener Typ (`Jingle`) oder ein Wert wie `CD` oder
  `Digital Media`, den MusicBrainz in denselben Frame schreibt, ändert
  nichts; der Track erhält den Typ, den er ohne den Tag bekäme, und
  das Analyzer-Log nennt die Datei.

**Tags neu einlesen** setzt den Typ ebenfalls, wenn der Tag einen
bekannten Typ nennt; ein unbekannter oder fehlender Tag lässt den Typ,
wie er ist.  Eine verlustfreie Datei, die in MP3 umgewandelt wird,
behält den Tag.  Am 2026-11-09 trug kein Track der Bibliothek diesen
Tag; bestehende Tracks sind also unverändert.

### Energie und Helligkeit (seit 2026-11-14)

RASTATIME misst für jeden Musiktitel selbst zwei Werte und zeigt sie
auf einer Skala von 1 bis 10:

| Wert | 1 | 10 | Was gemessen wird |
|---|---|---|---|
| **Energie** | ruhig | sehr energiegeladen | wie viel in der Musik passiert: Anschläge und Wechsel, ein dichter oder rauer Klang, der Lautheitsumfang des ganzen Tracks (groß = ruhig) und wie laut er gemastert ist |
| **Helligkeit** | dunkel (warm, wenig Höhen) | hell (viele Höhen) | wo das Gewicht des Klangs zwischen Bässen und Höhen liegt |

- **Im Vergleich zur eigenen Bibliothek:** Die Skala ist die Streuung
  der eigenen Bibliothek - 5 ist ein typischer Track dieses Senders,
  1 und 10 sind jeweils das Zehntel an den Enden.  Die Werte sind eine
  Schätzung aus 30 Sekunden in der Mitte des Tracks (zwischen den
  Cue-Punkten), vorher auf Sendepegel gebracht, damit die Lautheit
  nicht allein entscheidet: Wie laut ein Track gemastert ist, ist nur
  einer von fünf Faktoren.
- **Welche Tracks (seit 2026-11-15):** nur Tracks eines Track-Typs mit
  *Audio-Merkmale analysieren* (Einstellungen → Track-Typen) - nach dem
  Datenbank-Update 0087 ist das allein *Music*.  Jingles, Sendungen,
  Aufnahmen, Nachrichten und Tracks ohne Track-Typ werden nicht
  gemessen; ein Track, der einen solchen Typ bekommt, wird einige
  Minuten später gemessen.
- **Wann:** Die Windows-Aufgabe *RASTATIME-AudioFeatures* misst alle
  zehn Minuten, was neu ist; ein Track erhält seine Werte also einige
  Minuten nach dem Hochladen (etwa 0,1 s Rechenzeit je Track, mit
  niedriger Priorität).  Import und Playout warten nicht darauf.
  Tracks ohne Lautheitswert (Track-Typen ohne Lautheitsmessung, etwa
  Nachrichten) erhalten keine.
- **Ihr Wert gewinnt:** Edit Track → **Energie** / **Helligkeit**
  nimmt eine ganze Zahl von 1 bis 10, leer löscht den Wert.  Ein von
  Ihnen eingetragener Wert wird nie durch eine Messung ersetzt; das
  Hilfe-Symbol neben dem Feld zeigt den gemessenen Wert.
- **Bibliothek:** Die Spalten *Energie* und *Helligkeit* sind
  standardmäßig ausgeblendet (Spaltenauswahl); sie lassen sich
  sortieren und in der Spaltensuche mit einem Bereich filtern (z. B.
  `7` bis `10`).  Nach *Energie* zu sortieren ist der schnellste Weg,
  die ruhigsten und die energiegeladensten Tracks anzuhören.
- **Smart Blocks:** Kriterien *Energie* und *Helligkeit*
  ([Smart Blocks](#3-smart-blocks)).
- **Nur in der Datenbank:** Die Dateien selbst werden nicht verändert.

Für Administratoren: Die Aufgabe einmal nach dem Datenbank-Update 0085
registrieren, in einer PowerShell mit Administratorrechten:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File C:\RASTATIME\infra\scripts\register-audio-features.ps1
```

Der erste Durchlauf über eine ganze Bibliothek läuft von Hand mit
`manage.py analyze_audio_features --limit 0 --max-seconds 0` (etwa 35
Minuten für 25.000 Tracks); `--dry-run` zeigt nur, was gemessen würde.
Die Aufgabe schreibt nur dann in `logs\audio-features.log`, wenn sie
etwas gemessen hat oder ein Track nicht messbar war.

Wird bei einem Track-Typ der Haken *Audio-Merkmale analysieren*
entfernt - oder ein Track in einen solchen Typ verschoben -, wird nichts
mehr neu gemessen, die früher gemessenen Werte bleiben aber, damit Smart
Blocks ihre Auswahl behalten, bis Sie anders entscheiden.
`manage.py analyze_audio_features --clear-unselected` entfernt sie
(Energie, Helligkeit, gemessenes BPM und Tonart; von Hand eingetragene
Werte und BPM-Tags der Dateien bleiben; `--dry-run` zählt nur).

### Tempo und Tonart (seit 2026-11-15)

Dieselbe Aufgabe misst auch das **Tempo** und die **Tonart** derselben
Tracks (Track-Typen mit *Audio-Merkmale analysieren*), an denselben 30
Sekunden wie Energie und Helligkeit:

| Wert | Wo er erscheint | Was er bedeutet |
|---|---|---|
| **BPM** | das vorhandene BPM-Feld und die BPM-Spalte | Schläge pro Minute, gerundet |
| **Tonart** | Edit Track → **Tonart**, Bibliotheksspalte *Tonart* | die Tonart als Camelot-Code und Akkordname, z. B. **8A · Am** (a-Moll) |

- **Tempo so, wie der Schlag gezählt wird:** Die Messung zählt den
  stärksten Puls.  So machen es die meisten DJ-Programme, es ist aber
  nicht immer die Art, wie ein Stil notiert wird: Reggae etwa landet
  meist beim doppelten Tempo (um 120 bis 160 statt 60 bis 80).  Die
  Werte bleiben über die ganze Bibliothek einheitlich, ein Smart Block
  wie *BPM liegt im Bereich 120 bis 130* findet also, was ähnlich klingt.
- **Die Tonart lesen:** Die Zahl (1 bis 12) ist die Stelle im
  Quintenzirkel, **A** ist Moll, **B** ist Dur; 8A · Am ist a-Moll,
  8B · C ist C-Dur.  Tonarten mit **derselben Zahl** oder **einer Zahl
  darüber oder darunter** (8A neben 7A, 9A und 8B) klingen gut
  zusammen.  Nach der Spalte *Tonart* zu sortieren geht deshalb einmal
  um den Zirkel.  Die Tonart ist eine Schätzung; sie kann die
  Dur-Parallele statt der Moll-Tonart nennen (oder umgekehrt), die
  ohnehin verwandt klingen.
- **Ihr Wert gewinnt:** Ein BPM-Wert oder eine Tonart, die Sie in Edit
  Track eintragen - und ein BPM-Wert, der beim Import aus dem Tag der
  Datei kam -, wird nie durch die Messung ersetzt; die Hilfe-Symbole
  neben den Feldern zeigen die gemessenen Werte.  Leer löscht den Wert.
- **Bibliothek:** Die Spalte *Tonart* ist standardmäßig ausgeblendet
  (Spaltenauswahl).  Ihre Spaltensuche nimmt einen Code oder einen
  Akkordnamen (`8A`, `Am`) und findet genau diese Tonart.
- **Smart Blocks:** Kriterium *Tonart* mit *ist* / *ist nicht* und einer
  Liste der 24 Tonarten ([Smart Blocks](#3-smart-blocks)); *BPM* gab es
  schon vorher.
- **Wann:** Nach Energie und Helligkeit, in der Zeit, die der Aufgabe
  bleibt (etwa 0,3 s je Track); ein neuer Upload erhält seine Werte
  einige Minuten nach dem Import.  Nur in der Datenbank, die Dateien
  werden nicht verändert.

Für Administratoren: Tempo und Tonart brauchen eine eigene
Python-Umgebung (etwa 420 MB, die Produktivumgebung bleibt unberührt).
Einmal installieren - und erneut, wenn sich
`backend\features\requirements.txt` ändert -, ohne einen Dienst
anzuhalten:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File C:\RASTATIME\infra\scripts\install-features-venv.ps1
```

Nach dem Datenbank-Update 0086 nimmt die Aufgabe sie von selbst auf;
ohne die Umgebung werden Tempo und Tonart einfach übersprungen.  Eine
ganze Bibliothek dauert etwa zwei Stunden (`manage.py
analyze_audio_features --tempo-key-only --limit 0 --max-seconds 0`
erledigt sie in einem Durchgang; `--no-tempo-key` misst nur Energie und
Helligkeit).

### Track-Metadaten bearbeiten

Klicken Sie auf eine Track-Zeile → **Metadaten bearbeiten**
im Aktionsmenü der Zeile.  Wird das Speichern abgelehnt (etwa ein Datum im falschen Format), bleibt der Editor offen und nennt den Grund über den Feldern (seit 2026-11-08).

| Feld | Wo es endet |
|---|---|
| **Titel** | `cc_files.track_title` |
| **Ersteller (Künstler)** | `cc_files.artist_name` |
| **Album** | `cc_files.album_title` |
| **Genre** | `cc_files.genre` |
| **Jahr** | `cc_files.year` |
| **Land** (seit 2026-11-08) | `cc_files.country` - freier Text, beim Import aus dem Tag `Country`; das Feld schlägt die schon verwendeten Länder vor. Grundlage von Analytics → [Music by Country](./ANALYTICS.md); Smart Blocks können danach filtern (Kriterium *Land*). Library-Spalte *Land* (standardmäßig ausgeblendet, durchsuchbar). |
| **BPM** | `cc_files.bpm` - seit 2026-11-15 einige Minuten nach dem Hochladen gemessen, sofern die Datei kein BPM-Tag mitbrachte; ein von Ihnen eingetragener Wert ersetzt die Messung dauerhaft. Siehe [Tempo und Tonart](#tempo-und-tonart-seit-2026-11-15). |
| **Tonart** (seit 2026-11-15) | `cc_files.musical_key` - eine der 24 Tonarten wählen (*8A · Am* = a-Moll), einige Minuten nach dem Hochladen gemessen; eine von Ihnen gewählte Tonart ersetzt die Messung dauerhaft, leer löscht sie. |
| **Energie** / **Helligkeit** (seit 2026-11-14) | `cc_files.energy` / `brightness` - 1 (ruhig / dunkel) bis 10 (sehr energiegeladen / hell), einige Minuten nach dem Hochladen gemessen; ein eingetragener Wert ersetzt die Messung dauerhaft, leer löscht ihn. Siehe [Energie und Helligkeit](#energie-und-helligkeit-seit-2026-11-14). |
| **Track-Typ** | `cc_files.track_type` — von Smart-Block-Filtern verwendet |
| **Cue In / Out** | `cc_files.cuein` / `cueout` — Anfang / Ende ohne Neu-Kodierung trimmen. Seit dem 30.09.2026 bleiben die Werte innerhalb der Datei: ein Cue Out hinter der Dateilänge wird auf die Länge gekappt, ein Cue In unter null wird null. Eine Änderung wird in die Zeilen der kommenden Sendungen kopiert, die den Track enthalten (bereits gestartete Zeilen bleiben unberührt), und diese Sendungen werden neu ausgelegt - kein Neu-Befüllen nötig. |
| **Fade In / Out** | `cc_files.fadein` / `fadeout` |
| **Replay Gain** | `cc_files.replay_gain` — von der Playout-Engine zur Pegel-Normalisierung verwendet |
| **Play Count** | Bibliotheksspalte (standardmäßig ausgeblendet, Spaltenwähler), nur lesend: wie oft der Titel gesendet wurde - ein Zähler pro Zeile des Sendeprotokolls, dieselbe Zahl wie Sendeprotokoll → File Summary. Sortierbar; die erweiterte Suche nimmt einen Bereich. Seit 2026-10-07. |
| **ID** | Bibliotheksspalte (standardmäßig sichtbar, Spaltenwähler), nur lesend: die Datenbank-ID der Datei, dieselbe Nummer, die REST-API und Playout-Logs verwenden. Nur Dateien tragen sie - Playlisten, Smart Blocks und Webstreams haben eigene Nummernkreise und zeigen eine leere Zelle. Sortierbar; die erweiterte Suche nimmt einen Bereich. Seit 2026-10-16. |
| **Teaser** / **Teaser für Sendungen**, **Teaser-Typ** | Die Sendung(en), die ein Jingle ankündigt, und wie (Showteaser, Tagesteaser „heute", Tagesteaser „morgen"); zwei Felder des Track-Editors und der Mehrfach-Bearbeitung, in der Bibliotheksspalte *Teaser* (standardmäßig ausgeblendet, durchsuchbar) als `Sendungsname · today`. Smart Blocks wählen die passenden Jingles mit dem Kriterium *Teaser: passt zum Sendeplan* - siehe [Teaser-Automatik](./TEASERS.md). Seit 2026-10-16. |
| **Crossover** | Wie dieser Titel auf seine Nachbarn trifft (seit 2026-09-29 ein Dreiwege-Feld; die beiden Ausnahmen schließen einander aus). **As the track type** (Wie der Track-Typ, Vorgabe): Der Titel überlappt und überblendet so, wie sein Track-Typ es vorgibt - Settings → Track Types → *Crossfade Duration* - oder, ohne Wert dort, mit der Default Track Crossfade Duration; seit 2026-09-30 erbt er auch die Typ-Vorgabe *No Fade during Crossover*. **No Fade during Crossover** (Kein Fade beim Crossover, `cc_files.no_fade_crossfade`): Die Überlappung bleibt, aber dieser Titel behält seinen vollen Pegel, während der andere blendet; an einer überzogenen Sendungsgrenze wird ein markierter abgehender Titel geschnitten statt ausgeblendet. **Exclude from Crossover** (Vom Crossover ausnehmen, `cc_files.exclude_crossfade`): Dieser Titel überlappt nie mit einem Nachbarn - er startet am Ende des vorherigen Titels, und der nächste startet an seinem Ende. Ein Wechsel zu oder von *Exclude* legt die Zeilen der kommenden Sendungen, die den Titel enthalten, neu aus. |
| **Stream-Metadaten** (seit 2026-10-14) | Ob Interpret und Titel dieses Titels in die Player der Hörer (ICY) und in den Live Text gelangen. **Wie der Track-Typ** (Standard): die Voreinstellung aus Settings → Track Types → *Forward Metadata to the Stream*. **An den Stream weitergeben** / **Nicht weitergeben**: die eigene Wahl des Titels. Solange ein Titel ohne Weitergabe läuft, zeigt der Stream in jedem Stream-Label-Format „Sendername - Sendungsname", wie eine Live-Quelle ohne Metadaten. Gedacht für Jingles, Station-IDs und Promos; das Sendeprotokoll bleibt unberührt. |
| **Aktiv ab** (seit 2026-11-08) | `cc_files.enabled_from`, Format JJJJ-MM-TT, leer = kein Aktivierungsdatum. Der Track bleibt bis 00:00 Uhr dieses Tages deaktiviert; dann aktiviert ihn der stündliche Lauf, außer er wurde von Hand deaktiviert. Muss vor dem Ablaufdatum liegen. Beim Import aus dem Tag `Enable Date`. Library-Spalte *Aktiv ab* (standardmäßig ausgeblendet). |
| **Ablaufdatum** | `cc_files.expires_at`, Format JJJJ-MM-TT, leer = kein Ablauf. Das Datum gilt ab 00:00 Uhr dieses Tages: Ist es erreicht, hakt der stündliche Ablauf-Lauf **Track deaktiviert** an. Ein späteres oder geleertes Datum aktiviert den Track wieder, außer er wurde von Hand deaktiviert. Beim Import aus dem Tag `Expiry` / `Expiry Date`. |
| **Track deaktiviert** (seit 2026-11-08) | `cc_files.disabled`. Haken Sie es von Hand an, oder es wird automatisch angehakt, solange das Aktivierungsdatum in der Zukunft liegt und sobald das Ablaufdatum erreicht ist. Ein deaktivierter Track wird von Smart Blocks nicht mehr ausgewählt; Sendungen, in denen er schon steht, spielen ihn weiter, und Sie können ihn weiterhin von Hand einplanen. Im Editor folgen die Felder einander schon vor dem Speichern: Ein Ablaufdatum bis einschließlich heute oder ein Aktivierungsdatum nach heute hakt das Kästchen an; ändern oder leeren Sie die Daten, verschwindet der Haken wieder, außer Sie haben ihn von Hand gesetzt; nehmen Sie den Haken weg, werden ein erreichtes Ablaufdatum und ein noch in der Zukunft liegendes Aktivierungsdatum geleert. Ohne Haken lehnt das Speichern mit einer Meldung ab, solange ein Datum den Track noch deaktiviert. Ein Haken von Hand wird eigens gespeichert (`cc_files.disabled_by_hand`), daher bleibt ein von Ihnen deaktivierter Track deaktiviert, wenn sich seine Daten ändern. Library-Spalte *Deaktiviert* (standardmäßig ausgeblendet, Spaltenauswahl). |

> **Operator-Tipp.** Setzen Sie **Cue In** auf
> Radio-Promos / Stings, die ein paar Sekunden Stille am
> Anfang haben. Der Cue-Punkt ist ein zerstörungsfreier
> Trim — die Datei auf der Festplatte bleibt unverändert,
> aber die Wiedergabe beginnt am Cue.

### Einen Track löschen

Zeile → **Löschen**. Der Track wird aus der Bibliothek
entfernt *und* aus jeder Playlist, in der er Teil war. Wenn
der Track gerade in einer kommenden Sendung eingeplant ist,
erhalten Sie eine Warnung und können abbrechen oder
fortfahren (die Schedule-Zeilen werden ebenfalls entfernt).

Während der Server löscht, zeigt die Tabelle ihre Lade-Überlagerung
und der Knopf **Löschen** lautet „%s Element(e) werden gelöscht…";
beides verschwindet, sobald die Anfrage beendet ist.  Viele Tracks
auf einmal zu löschen geht schnell (seit 2026-11-06 dauert die
Prüfung, ob eine Wiederholung den Track noch braucht, Millisekunden
statt etwa zwei Sekunden je Datei).  Schlägt die Anfrage fehl oder
läuft sie in eine Zeitüberschreitung, bittet eine Meldung darum, die
Seite neu zu laden, um zu sehen, welche Elemente entfernt wurden.

> **Wie es unter der Haube funktioniert.** Löschen entfernt
> die `cc_files`-Zeile und alle `cc_playlistcontents` /
> `cc_schedule`-Zeilen, die darauf verweisen (CASCADE). Die
> Datei auf der Festplatte wird nach
> `C:\rastatime\media\.trash\` verschoben statt entfernt,
> sodass ein Operator, der versehentlich löscht, für 7 Tage
> wiederherstellen kann. Siehe
> [`docs/operator/BACKUP.md`](../../operator/BACKUP.md) für
> den Trash-Cleanup-Cron.

---

## 3. Smart Blocks

Ein **Smart Block** ist eine Abfrage. Wenn der Block in
einer Sendung eingeplant ist, wird die Abfrage zur Build-Zeit
ausgewertet und in eine konkrete Menge von Tracks expandiert.
Smart Blocks sind, wie Sie Sendungen bauen, die sagen "spiele
30 Minuten Upbeat-Pop-Tracks von nach 2010", ohne jeden Track
manuell auszuwählen.

### Einen Smart Block erstellen

Bibliothek → **+ Neu** → **Smart Block**.

| Feld | Bedeutung |
|---|---|
| **Name** | Sichtbar in der Bibliothek und im Kalender. |
| **Typ** | **Statisch** — wählt einmalig zum Erstellungszeitpunkt; die Menge ändert sich nie. **Dynamisch** — wählt jedes Mal neu, wenn der Block eingeplant wird. |
| **Kriterien** | Zeilen hinzufügen: *Künstler enthält "Bowie"*, *BPM ist im Bereich 100 bis 130*, *Genre ist Pop* usw. Zeilen werden UND-verknüpft; das **+** neben einer Zeile fügt eine Alternative für dasselbe Feld hinzu (ODER), z.B. *Genre ist Pop* **+** *Genre ist Rock*. Seit 2026-11-08 auch *Land* (z. B. *Land ist Austria*; *ist* und *ist nicht* vergleichen genau, *ist nicht* und *enthält nicht* schließen Tracks ohne Land ein). Seit 2026-11-14 auch *Energie* und *Helligkeit* (1 bis 10, z. B. *Energie ist größer als 6*; noch nicht gemessene Tracks passen nie, *ist nicht* schließt sie ein). Seit 2026-11-15 auch *Tonart* (eine der 24 Tonarten aus der Liste wählen, z. B. *Tonart ist 8A · Am*; *ist nicht* schließt Tracks ohne Tonart ein); das gemessene Tempo füllt *BPM*. Details unter [Import / Export → blocks.json](./IMPORT_EXPORT.md#blocksjson). |
| **Begrenzen auf** | Eines von: **Anzahl Tracks** (z.B. 10), **Dauer in Zeit** (z.B. 30:00), **Verbleibende Zeit in der Sendung** (lässt den Smart Block exakt bis zum Ende der Sendung füllen). |
| **Sortieren** | Zufällig / neueste zuerst / nach Künstler / nach Spielzahl / etc. |

> **Operator-Tipp.** Das **"Verbleibende Zeit in der
> Sendung"**-Limit ist das nützlichste für autoloading
> Playlists. Kombiniert mit einer Intro- + Outro-Playlist
> können Sie eine einstündige Sendung bauen, indem Sie ein
> 30-s-Intro + einen `*`-Smart-Block + ein 60-s-Outro
> stempeln, und der Auto-Build wird die richtige Anzahl von
> Tracks dazwischen sandwichen.

### Warum ein Smart Block weniger Tracks zurückgeben kann als gefragt

Smart Blocks durchsuchen für jede Rolle die **gesamte
Bibliothek** - auch der Smart Block eines DJ greift auf Tracks
anderer Benutzer zu.  Um einen Block auf Ihre eigenen Tracks
zu beschränken, fügen Sie das Kriterium **Owner** hinzu.

Wenn Sie "Begrenzen auf 10 Tracks" setzen, aber nur 4 Tracks
in der Bibliothek die Kriterien erfüllen, erhalten Sie 4.
Der Block scheitert nicht.

**Deaktivierte Tracks** werden nie ausgewählt.  Seit 2026-11-08
beurteilt ein Smart Block das zur Sendezeit der Zeile, nicht zum
Zeitpunkt der Befüllung: Das Autoloading befüllt eine Sendung etwa eine
Stunde vorher, daher wird ein Track, dessen **Aktiv ab** der Tag einer
00:07-Sendung ist, für sie ausgewählt, und ein Track, dessen
**Ablaufdatum** dieser Tag ist, nicht.  Ein von Hand deaktivierter
Track wird nie ausgewählt.

> **Wie es unter der Haube funktioniert.** Kriterien sind
> in `cc_blockcriteria` gespeichert. Zur Build-Zeit baut
> `BlockExpander.expand()` ein PostgreSQL-`SELECT … WHERE …
> LIMIT …` über `cc_files` zusammen. Time-remaining-Limits
> werden über die `getSecondsRemaining()`-Methode der
> Episode in eine Dauer-Obergrenze umgerechnet (seit
> 2026-10-06 die ausgelegte freie Zeit: `time_filled` = Start bis Ende
> der letzten Zeile; die Auswahl trifft `Scheduler::pickRemainingBlock()`).
> Siehe ARCHITECTURE §23.19 für die Outro-Reserve-Interaktion
> mit Time-remaining-Smart-Blocks.

### Pool-Restriktions-Toggles (Erweiterte Optionen)

Die Schublade **Erweiterte Optionen** unten im Smart-Block-
Dialog beherbergt drei Pool-Restriktions-Toggles, die die
Kandidatenmenge *vor* dem Sort + Limit einschränken:

| Toggle | Worauf der Pool eingeschränkt wird |
|---|---|
| **Allow only tracks not played yet** (Nur noch nicht gespielte Tracks) | Tracks, bei denen `cc_files.lptime` `NULL` ist (das Playout hat sie nie protokolliert). Nützlich für Discovery- / Neue-Inhalte-Rotations-Blöcke. |
| **Exclude tracks played lately** (Kürzlich gespielte Tracks ausschließen) | Tracks, bei denen `lptime` `NULL` ist *oder* älter als das konfigurierte Rückblick-Fenster, seit 2026-10-23 in **Minuten** (1..525600 min, Default 1440 = 24 h; ein in Stunden gespeichertes Fenster wird als Minuten angezeigt). Verwenden Sie dies, wenn Sie kürzliche Wiederholungen vermeiden möchten, ohne jede frühere Wiedergabe zu verbieten. Das Begleitfeld "Exclude tracks played in the last minutes" erscheint, wenn der Toggle an ist.  Seit 2026-10-16 wird das Fenster vom Slot aus gemessen, für den der Block expandiert wird, und **geplante Zeilen zählen mit**: Ein Titel, der im Fenster geplant ist - vor oder nach dem Slot, einschließlich der Zeilen, die ein früherer Block desselben Fülldurchgangs in dieselbe Sendung gelegt hat - wird ausgeschlossen, obwohl er noch nicht gelaufen ist.  Seit 2026-10-23 gilt das auch **innerhalb einer Playlist**: Eine Playlist wird Block für Block aufgelöst, bevor etwas eingefügt wird, und ein Titel (beim Artist-Filter: ein Artist), den ein früherer Block oder fester Eintrag derselben Playlist bereits gesammelt hat, bleibt für die späteren Blöcke außen vor - zwei "Dayteaser"-Blöcke in einer Playlist wählen nicht mehr denselben Teaser. |
| **Exclude artists played lately** (Kürzlich gespielte Artists ausschließen) | Tracks, deren `artist_name` NULL / leer ist *oder* deren Artist nicht über irgendeinen anderen Track im konfigurierten Rückblick-Fenster gespielt wurde, seit 2026-10-23 in **Minuten** (1..525600 min, Default 1440). Verwenden Sie dies, wenn Sie vermeiden möchten, dass zwei Tracks desselben Artists clustern — unabhängig davon, welcher konkrete Track gespielt wurde. Das Begleitfeld "Exclude artists played in the last minutes" erscheint, wenn der Toggle an ist. |
| **Allow only tracks with expiry date** (Nur Tracks mit Ablaufdatum) | Tracks, bei denen `cc_files.expires_at IS NOT NULL` ist. Nützlich für Blöcke, die nur aus kurzlebigen / vergänglichen Inhalten ziehen sollen (datierte News-Segmente, Trailer). |

Alle vier kombinieren sich UND-weise und mit jedem Kriterium
in der Haupt-Kriterien-Section.

> **Operator-Tipp.** Der Toggle "Exclude tracks played lately"
> ist die richtige Antwort auf "spiele 30 min Pop, aber nichts
> aus den letzten 4 Stunden." Kombinieren Sie ihn mit
> `Sortieren: Zufällig` für einen Frisch-Rotations-Auto-Build,
> der nie innerhalb des konfigurierten Fensters repetitiv
> klingt. Nie gespielte Tracks sind im Filter *eingeschlossen*
> — ein Track, der nie auf Sendung war, kann offensichtlich
> nicht "kürzlich" auf Sendung gewesen sein.
>
> Der Begleit-Toggle **"Exclude artists played lately"** ist
> die Antwort auf "lass auf einen Beatles-Track nicht für
> mindestens 6 Stunden einen weiteren Beatles-Track folgen,
> auch wenn ich 50 Beatles-Tracks im Pool habe". Die beiden
> Filter komponieren sich: beide aktivieren ergibt "kein
> kürzlicher Track UND kein kürzlicher Artist" gleichzeitig.

> **Wie es unter der Haube funktioniert.** `Exclude played
> lately` fügt eine einzige `WHERE cc_files.lptime IS NULL OR
> cc_files.lptime < NOW() - INTERVAL 'N minutes'`-Klausel zur
> Propel-Abfrage hinzu. Der Stundenwert wird in
> `cc_block_criteria` persistiert (criteria =
> `exclude_played_lately_minutes`) neben dem Master-Flag
> (criteria = `exclude_played_lately`).  `Exclude artists
> played lately` fügt eine `WHERE cc_files.artist_name IS
> NULL OR cc_files.artist_name = '' OR NOT EXISTS (SELECT 1
> FROM cc_playout_history JOIN cc_files ON ... WHERE
> artist_name matches AND starts > NOW() - INTERVAL 'N
> hours')`-Klausel hinzu — `NOT EXISTS` short-circuited beim
> ersten Treffer, daher bleiben die Kosten auch bei großer
> History-Tabelle begrenzt.  Persistiert als zweites
> Kriterien-Paar (`exclude_artists_played_lately` +
> `..._minutes`).  Keine Schemaänderung für beide Filter —
> abwärtskompatibel mit Smart Blocks, die vor dem jeweiligen
> Feature erstellt wurden (fehlende Zeilen = deaktiviert).
> Siehe ARCHITECTURE §23.21.
>
> **Innerhalb-des-Blocks-Spread (2026-05-25).** Der oben
> beschriebene SQL-Filter hält den Kandidaten-Pool frei von
> Artists / Tracks die in den letzten N h *außerhalb* des
> Blocks liefen.  Aber der Block selbst kann trotzdem zwei
> Beatles-Tracks hintereinander enthalten — der SQL schaut
> nur auf History, nicht auf das was der Block gleich
> abspielt.  Ein zweiter Pass läuft nach dem Track-Listen-
> Aufbau in `Block::applyWithinBlockSpread()`: für jeden
> Slot der ursprünglich gewählten Liste wird der originale
> Track zuerst versucht; wenn dessen Artist (oder File-ID
> je nach aktivem Filter) innerhalb des elapsed-time-
> Fensters der bereits platzierten Tracks liegt, holt die
> Engine stattdessen einen nicht-konflikt-Ersatztrack aus
> dem breiteren SQL-gefilterten Pool (bis 500 Tracks).
> Block-Länge bleibt gleich; nur die Track-Wahl ändert
> sich.  Falls kein nicht-konfliktierender Ersatz mehr im
> Pool ist, wird der Original-Track trotzdem platziert
> und ein `Logging::warn`-Eintrag in `legacy.log`
> geschrieben, damit der Operator sieht wenn der Pool zu
> klein war für den konfigurierten Spread.

### „Allow last track to exceed time limit“ (Erweiterte Optionen)

Bei einem Zeitlimit (Minuten, Stunden, Restzeit) nimmt der Block so
lange Titel auf, bis das Limit erreicht ist, und mit diesem Häkchen
darf der letzte darüber hinausgehen.  Für die **Autoloading-
Befüllung** (seit 26.10.2026) heißt das Häkchen außerdem: Der letzte
Titel des Blocks darf über das **Sendungsende** hinausragen -
komplett, wenn die nächste Sendung „Allow delayed start“ hat, sonst
am Ende gekappt, wenn mindestens die Hälfte läuft.  Bei einem
Folgen-Block („limit: 1 item“) braucht es das Häkchen nur vor einer
Sendung, die pünktlich beginnen muss; siehe [Autoloading
Playlists](./AUTOLOADING_PLAYLISTS.md) §4.

### Einen Smart Block bearbeiten

Klicken Sie den Block → **Bearbeiten**. Das Ändern von
Kriterien ändert *nicht* rückwirkend Sendungen, die bereits
gebaut wurden — nur zukünftige Auswertungen.

---

## 4. Playlists

Eine **Playlist** ist eine geordnete Liste von Items, wobei
jedes Item ein Track, ein Smart Block, ein Webstream oder
ein Line-In ist. Playlists sind die Bausteine des
Sendungsinhalts.

### Eine Playlist erstellen

Bibliothek → **+ Neu** → **Playlist**.

Der Playlist-Editor öffnet sich mit der Playlist links und
der Bibliothek rechts. Ziehen Sie Bibliotheks-Items auf die
Playlist; ordnen Sie per Drag-and-Drop um. Setzen Sie
Crossfades und Cue-Punkte pro Item, falls nötig.
Statt zu ziehen können Sie Items auch auswählen und in der
Bibliotheks-Werkzeugleiste **Add to current playlist** klicken oder im
Kontextmenü einer Zeile **Add to Playlist** wählen (Titel, Smart
Blocks, Webstreams, Line-Eingänge; seit 2026-10-21).  Beides bezieht
sich auf den aktiven Editor-Tab; ist **Scheduled Shows** aktiv, fügt der
Knopf stattdessen zur Sendung hinzu.

| Item-Typ-Verhalten |  |
|---|---|
| **Track** | Wird abgespielt wie konfiguriert (Cue In / Out, Fade In / Out). |
| **Smart Block** | Expandiert zur Build-Zeit, nicht zur Playlist-Bearbeitungszeit. |
| **Webstream** | Wird für die konfigurierte Dauer der Playlist-Zeile abgespielt (standardmäßig 60 min, kann überschrieben werden). Siehe [Webstreams](./WEBSTREAMS.md). |
| **Line-In** | Wird für die konfigurierte Dauer der Playlist-Zeile abgespielt. Siehe [Line-In](./LINE_IN.md). |

### Standardlänge

Jede Playlist hat eine **Standardlänge**, die als nominale
Dauer der Playlist in der Bibliothek angezeigt wird. Für
eine reine Track-Playlist ist dies die Summe der
Track-Dauern. Für eine Playlist, die Smart Blocks /
Webstreams / Line-Ins enthält, ist die Standardlänge das,
was *abspielen würde*, wenn jedes variable Item für seine
konfigurierte Dauer laufen würde.

### Eine Playlist löschen, die Sendungen noch verwenden (seit 28.10.2026)

Beim Löschen einer Playlist aus der Bibliothek prüft RASTATIME zuerst,
welche Sendungen sie als **Autoloading-**, **Intro-** oder
**Outro-Playlist** verwenden und ob sie der Senderstandard für Intro /
Outro aus Settings → General ist.  Die Löschfrage zählt diese Sendungen
auf.  Bestätigen Sie, verlieren die Sendungen die Playlist **und** ihr
Häkchen *Add Autoloading Playlist* wird abgeschaltet, damit der
Kalender den echten Zustand zeigt statt einer scheinbar befüllten
Sendung, die still läuft.  Wählen Sie danach im Sendungsdialog eine
andere Playlist.  Vor dem 28.10.2026 blieb das Häkchen gesetzt und die
Sendung leer; das Dashboard warnt jetzt außerdem bis 48 Stunden im
Voraus vor solchen Sendungen (siehe
[Autoloading-Playlists](./AUTOLOADING_PLAYLISTS.md), Abschnitt 7).

### Eine Playlist in einer Sendung verwenden

Zwei Pfade:

1. **Einmalig**: Ziehen Sie die Playlist auf eine leere
   Sendung im Show-Builder. Die Items der Playlist werden am
   Drag-Punkt in den Sendeplan *abgeflacht*. Die
   ursprüngliche Playlist ist nicht mit der Sendung
   verknüpft — das Bearbeiten der Playlist später beeinflusst
   den Sendeplan nicht.

2. **Autoloading**: Hängen Sie die Playlist an die
   Sendungsdefinition im Abschnitt **Autoloading Playlist**
   des Sendungs-Bearbeitungsformulars an. Jede zukünftige
   Episode der Sendung wird die Items der Playlist
   automatisch in ihren Sendeplan gebaut bekommen. Das
   Bearbeiten der Playlist *beeinflusst* zukünftige Builds.
   Siehe [Autoloading Playlists](./AUTOLOADING_PLAYLISTS.md).

> **Operator-Tipp.** Eine einzelne Playlist kann
> Doppelfunktion erfüllen: Ziehen Sie sie auf eine
> Ad-hoc-Sendung und hängen Sie sie auch als autoloading
> Playlist für eine wiederkehrende Sendung an. Die beiden
> Verwendungen sind unabhängig.

---

## 5. Webstreams und Line-Ins als Bibliotheks-Items

Sowohl [Webstreams](./WEBSTREAMS.md) als auch
[Line-Ins](./LINE_IN.md) erscheinen in der Bibliothek und
verhalten sich wie Tracks, wenn sie eingeplant werden: auf
eine Sendung oder in eine Playlist auf genau die gleiche
Weise ziehen.

Ihre Feature-spezifischen Kapitel behandeln die Spezifika
(URL-Format, Authentifizierung, Geräte-Probing usw.). Der
Bibliotheks-Einstiegspunkt ist derselbe wie für jedes andere
Item.


### Duplizieren (seit 2026-12-03)

Das Kontextmenü bietet **Duplicate** (Duplizieren) für Playlists, Smart
Blocks, Webstreams und (seit 2026-12-03) Line Inputs.  Die Kopie heißt
*Copy of …*, gehört Ihnen und übernimmt alle Einstellungen des
Originals: ein Webstream Adresse, Beschreibung, Standardlänge,
Eingangspegel und Puffer; ein Line Input Gerät, Kanäle, Eingangspegel,
Standardlänge und Beschreibung.  Seit 2026-12-03 braucht der Eintrag
die Rechte von **Edit...**: Administratoren und Programm-Manager für
jeden Eintrag, andere für die Playlists, Smart Blocks und Webstreams,
die sie angelegt haben; Line Inputs duplizieren nur Administratoren und
Programm-Manager.  Seit 2026-12-06 übernimmt die Kopie eines Smart
Blocks auch seine Titel mit Cue-Punkten und Fades - die festen Titel
eines statischen Blocks und die erzeugte Vorschau eines dynamischen
(die das Playout ohnehin neu zieht).

---

## 6. Massenaktionen

Markieren Sie das Kontrollkästchen am Anfang jeder Zeile und
verwenden Sie dann die Symbolleiste, die am unteren Rand der
Tabelle erscheint:

| Aktion | Effekt |
|---|---|
| **Zu Playlist hinzufügen** | Die ausgewählten Zeilen an eine bestehende Playlist Ihrer Wahl anhängen. |
| **Löschen** | Die ausgewählten Zeilen löschen. Gleiche Confirm-on-Scheduled-Use-Semantik wie beim Einzelzeilen-Löschen. |
| **Bearbeiten** | Ein Track ausgewählt: sein Editor-Tab wie bisher. **Zwei oder mehr Tracks ausgewählt (seit 2026-10-08): ein Dialog für alle** - Interpret, Album, Genre, Jahr, Track-Typ, Sprache, Mood, Label, Komponist, Dirigent, Copyright, Land (seit 2026-11-08), Aktiv ab und Ablaufdatum (`none` löscht sie), Track deaktiviert (*Ja* / *Nein*; seit 2026-11-08, *Nein* leert auch erreichte Ablaufdaten und noch in der Zukunft liegende Aktivierungsdaten), Beschreibung. Leere Felder bleiben unverändert, ein ausgefülltes Feld wird in jeden ausgewählten Track geschrieben; Titel, Track-Nummer, BPM, Cue-Punkte und Cover bleiben je Track. Nur Datenbank, wie der Einzel-Editor (Tags in den Dateien werden beim Import gelesen und nie zurückgeschrieben). Tracks ohne Bearbeitungsrecht werden übersprungen und im Ergebnis gezählt. |
| **Besitz übertragen** | Besitz neu zuweisen (nur Admins). Verwendet, wenn ein DJ ausscheidet und seine Dateien an das Stations-Konto übergehen sollen. |
| **Cue Points** | Erkennt die Cue-Punkte der ausgewählten Tracks aus dem Audio (dieselbe Stille-Erkennung, die der Analyzer beim Import ausführt: leiser als −60 dB für mindestens 0,3 s am Anfang oder Ende) und speichert sie. Kommende Sendungen, die die Tracks enthalten, übernehmen die neuen Werte und werden neu ausgelegt. Tracks über 15 Minuten werden übersprungen - die Aktion ist für Jingles und andere kurze Elemente gedacht. Seit dem 30.09.2026. **Seit dem 28.11.2026 berücksichtigt die Erkennung auch den Pegel, den ein Track auf Sendung hat** (einschließlich seiner Lautheitsanpassung): Ein Ausklang, der länger als 4 s leiser als −50 dB bleibt - ab diesem Pegel zählt der Dead-Air-Alarm Stille -, endet jetzt 1 s nach seiner letzten lauteren Stelle, und eine langsame Einblendung beginnt 0,5 s vor ihrer ersten. Kürzere leise Stellen bleiben, die Überblendung deckt sie ab; ein leises Ende von mehr als 30 s oder ein leiser Anfang von mehr als 15 s bleibt unangetastet, weil er gewollt sein kann - kürzen Sie ihn bei Bedarf im Titel-Editor. Dieselbe Regel gilt beim Import (für Track-Typen mit *Analyze cue points*) und für heruntergeladene Podcast-Episoden. |
| **Tags neu einlesen** *(seit 2026-10-21)* | Liest die Tags der ausgewählten Tracks neu aus den Dateien - für Dateien, die Sie nach dem Import in Windows bearbeitet haben.  RASTATIME liest eine Datei nie von sich aus erneut: Die Datenbank ist die Wahrheit für Bibliothek und Playout.  Der Knopf ersetzt Titel, Interpret, Album, Genre, Jahr, Tracknummer, Komponist, Copyright, Label, ISRC, BPM, Mood, Sprache, Kommentar und (seit 2026-11-08) Land durch den Inhalt der Datei (ein in der Datei fehlender Tag leert die Spalte; ein fehlender BPM-Tag ergibt seit 2026-11-15 das gemessene Tempo; ein fehlender COUNTRY-Tag lässt das Land seit 2026-11-24 stehen), setzt den Track-Typ, den ein **Media-Type**-Tag nennt (seit 2026-11-09; ein unbekannter oder fehlender Tag lässt den Typ), und zieht Prüfsumme und Größe nach; alles andere, was nur in RASTATIME gesetzt wird (Teaser, Cue-Punkte, Lautheit, Ablauf- und Aktivierungsdatum, Anfragen), bleibt.  Admins und Programm-Manager für jede Datei, andere für ihre eigenen.  Die Datei wird nur gelesen, ein laufender Titel ist also sicher - bearbeiten Sie eine Datei in Windows aber nur, solange sie nicht geplant ist, das Playout spielt direkt aus der Bibliothek. |

---

## 7. Häufig gestellte Fragen

### "Ich habe einen Track hochgeladen, und er ist nie aufgetaucht."

Prüfen Sie den Upload-Status-Badge:

- **Gelb (Warnung)**: Die Datei wurde importiert, aber die
  Abspielbarkeits-Prüfung erzeugte Warnungen (typischerweise
  ein schlecht codiertes MP3 mit Trailing-Frame-Problemen).
  Die Datei *wird* abspielen; Sie können die Warnung
  ignorieren.
- **Rot (Fehlgeschlagen)**: Die Datei ist nicht abspielbar
  oder der Metadaten-Parser ist abgestürzt. Die Zeile wird
  aus der Bibliotheksliste unterdrückt (Filter-Chip
  **Fehlgeschlagene Importe** auf der Upload-Status-Seite
  zeigt sie).
- **Kein Badge aber auch keine Zeile**: Der Analyzer-Dienst
  läuft nicht. Prüfen Sie `Get-Service RASTATIME-ANALYZER`.

> **Gescheiterte Uploads (seit 28.10.2026).**  Der Filter auf der
> Upload-Seite heißt **Failed (N)**, sobald etwas gescheitert ist, und die
> Zeile sagt *warum* (der Grund des Analyzers, z. B. „ffprobe could not
> read the file").  **Download** liefert das Original, wie es hochgeladen
> wurde, zum Prüfen oder Reparieren; **Clear** entfernt die Zeile samt dem
> Original, das der Analyzer bei Fehlschlägen in `organize/` aufbewahrt.
> Das Dashboard warnt, wenn gescheiterte Uploads älter als eine Stunde
> warten oder Dateien älter als ein Tag in `organize/` liegen.  Eine Art
> Beschädigung wird automatisch repariert: eine WAV-Datei mit einem
> ID3-Tag-Block vor ihrem RIFF-Kopf wird freigeschnitten und importiert.

> **Beschädigte oder abgeschnittene Dateien werden abgewiesen (seit
> 21.11.2026).**  Der Analyzer dekodiert jede Datei vollständig, bevor er
> sie ablegt.  Endet der Ton mehr als 2 Sekunden und mehr als 1 % vor der
> Länge, die die Datei angibt (zum Beispiel ein abgebrochener Download),
> scheitert der Import mit dem Grund *„The file could not be played: it
> decodes only 87.9 of its 293.4 s (damaged or cut short)"*.  Eine solche
> Datei würde sonst auf Sendung gehen, zu früh enden und bis zum
> planmäßigen Start des nächsten Elements Stille hinterlassen.  Ersetzen
> Sie sie durch eine vollständige Kopie.  Kleine Fehler ganz am Ende einer
> Datei (der Warnungsfall oben) werden weiterhin angenommen.  Dateien, die
> schon in der Bibliothek sind, werden nicht erneut geprüft.

> **Dateien prüfen, die schon in der Bibliothek sind (seit 21.11.2026).**
> Die Prüfung beim Import sieht keine Dateien, die vorher importiert
> wurden.  Auf dem Studiorechner dekodiert `rastatime-api scan_damaged_files` (PowerShell
> in `C:\RASTATIME`) jede Datei der Bibliothek einmal nach derselben Regel
> und schreibt einen Bericht, `logs\damaged-files-<Datum>.csv` (Id,
> Interpret, Titel, Pfad, gespeicherte Länge, Cue-Out, dekodierbare
> Länge).  Er ändert nichts - entscheiden Sie für jede Datei im Bericht
> selbst: *Disabled* anhaken, Datei ersetzen oder Titel löschen.  Ein
> voller Lauf dauert für 25.000 Dateien etwa eine Stunde und belegt einen
> Prozessorkern mit niedriger Priorität; `--resume` setzt einen
> unterbrochenen Lauf fort.

> **Auch die Sende-Engine prüft jede Datei (seit 24.11.2026).**  Liquidsoap,
> das die Dateien auf Sendung spielt, hat einen eigenen eingebauten
> Decoder.  In seltenen Fällen lehnt er eine Datei ab, die alle anderen
> Prüfungen annehmen, und das ganze Element bleibt stumm.  Darum fragt der
> Analyzer Liquidsoap selbst, ob es jede neue Datei abspielen kann.  Kann es
> das nicht, wird die Datei verlustfrei neu verpackt (gleicher Ton, gleiche
> Tags, neuer Container) und erneut geprüft; in die Bibliothek kommt die neu
> verpackte Kopie.  Lehnt Liquidsoap sie immer noch ab, wird die Datei ein
> weiteres Mal ohne ihr eingebettetes Cover-Bild verpackt (bei einer Datei der
> Bibliothek war das Bild die Ursache); das Cover in der Bibliothek bleibt
> erhalten, weil es beim Upload separat abgelegt wird.  Erst wenn auch das
> nicht hilft, schlägt der Import mit dem Grund *"The file could not be
> played: the playout engine (Liquidsoap) cannot decode it, not even after a
> lossless remux (also tried without the embedded picture)"* fehl.  Die
> Prüfung kostet etwa eine halbe Sekunde je Datei.

> **Die Bibliothek mit der Sende-Engine prüfen (seit 24.11.2026).**  Auf dem
> Studiorechner fragt `rastatime-api scan_liquidsoap_decode` (PowerShell in
> `C:\RASTATIME`) Liquidsoap nach jeder Datei der Bibliothek und schreibt die
> Dateien, die es nicht abspielen kann, nach
> `logs\liquidsoap-decode-<Datum>.csv`.  Das dauert für 25.000 Dateien
> einige Minuten und ändert nichts.  Mit `--repair` (optional
> `--ids 123 456`) verpackt er diese Dateien verlustfrei neu: Das Original
> bleibt in `_replaced\remux-<Datum>\` im Speicherordner, die neu verpackte
> Datei tritt an seine Stelle.  Dateien, die in den nächsten 6 Stunden
> laufen, werden übersprungen.

### "Ich habe eine WAV-Datei hochgeladen, und die Bibliothek zeigt eine MP3."

Das ist gewollt: Verlustfreie Dateien werden beim Import in MP3 mit
320 kbit/s umgewandelt (Abschnitt 2, *Dateiformate beim Import*).  Um
eine Datei verlustfrei zu behalten, schalten Sie Einstellungen →
**Lokale Maschine** → **Importformat** vor dem Hochladen aus.

### "Warum gibt mein Smart Block jedes Mal dieselben Tracks zurück?"

Sie haben wahrscheinlich **Statisch** statt **Dynamisch**
gewählt. Bearbeiten Sie den Block und ändern Sie den Typ;
der nächste Build wird neu abfragen.

### "Kann ich eine Ordnerstruktur importieren und Unterordnernamen erhalten?"

Der lokale Import-Ordner behält Unterordnernamen als
**Album**-Feld der importierten Tracks bei, wenn kein
ID3-Album-Tag gesetzt ist. Das ist das häufigste
Operator-Muster für ein Long-Tail-Musikarchiv.  In der
Bibliothek liegt die Datei danach unter
`imported/<Interpret>/<Album>/`; eine Datei ohne Interpreten-Tag
kommt nach `imported/tagless/` (seit 2026-10-24).

### "Was ist die maximale Dateigröße?"

Der Browser-Uploader ist durch Apaches `LimitRequestBody`
begrenzt — standardmäßig 100 MB. Der lokale Import-Ordner
hat kein praktisches Limit (Dateien werden von der Platte
gelesen, nicht POSTet).

---

## Wohin als Nächstes

* [Kalender](./CALENDAR.md) — wie Sie Bibliotheks-Items auf
  Sendung bringen.
* [Sendungs-Vorlagen](./SHOW_TEMPLATES.md) — Sendungs-
  Einstellungen wiederverwenden.
* [Autoloading Playlists](./AUTOLOADING_PLAYLISTS.md) —
  Sendungen aus einer Playlist sich selbst füllen lassen.
* [Webstreams](./WEBSTREAMS.md) und [Line-In](./LINE_IN.md)
  für die typenspezifischen Details der beiden neueren
  Item-Typen.
