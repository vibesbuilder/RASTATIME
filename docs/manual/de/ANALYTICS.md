# Analytics

> **Wo Sie sich im Handbuch befinden.** Dies ist ein Kapitel aus
> **Ausgabe und Infrastruktur**, ein Begleiter zu
> [Streams](./STREAMS.md). Streams behandelt das *Konfigurieren*
> Ihrer Ausgänge und deren Live-Überwachung; dieses Kapitel
> behandelt den **Rückspiegel** — was tatsächlich gesendet wurde
> und wie viele Menschen dabei zugehört haben.

Das Menü **Analytics** in der oberen Navigation bündelt neun
Seiten:

| Seite | Frage, die sie beantwortet |
|---|---|
| **Playout History** | Was hat die Station tatsächlich gesendet, Minute für Minute? |
| **History Templates** | Welche Spalten soll das Sendeprotokoll aufzeichnen und exportieren? |
| **Listener Stats** | Wie viele Hörer waren je Stream verbunden, im Zeitverlauf? |
| **Sendungen Hörerstatistiken** | Wie hat jede *Sendung* bei den Hörerzahlen abgeschnitten? |
| **Music by Country** (Musik nach Land) | Woher kommt die gesendete Musik (Musikquote)? Je ein Jahr, CSV. Siehe § 7 (seit 2026-11-08). |
| **Programme Minutes** (Sendeminuten) | Wie viele Minuten Eigenproduktion liefen in einem Jahr auf Sendung? Je ein Jahr, CSV. Siehe § 5 (seit 2026-11-03; bis 2026-11-04 Teil des „Jahresberichts"). |
| **People Involved** (Teilnehmende) | Wie viele Menschen haben die Eigenproduktionen des Senders in einem Jahr gemacht? Siehe § 6 und [Archivierung](./ARCHIVING.md) § 6 (seit 2026-11-03, eigener Menüeintrag seit 2026-11-04). |
| **Archive Status** (Archiv-Status) | Ist jede Episode auf cba.media angekommen? Laufende und wartende Uploads, was das automatische Archivieren vor sich hat, Probleme, Verlauf, CSV. Siehe [Archivierung](./ARCHIVING.md) § 7 (seit 2026-11-04). |
| **Listen Again** (Nachhören) | Wie oft wurden die Episoden im Nachhör-Player RASTAREWIND abgespielt? Erscheint, sobald sein Schalter an ist. Siehe § 8 (seit 2026-12-10). |

Die ersten beiden existieren für die **Rechenschaftspflicht** —
Tantiemen-Meldungen, Sendeprotokolle für Behörden, Anrufe der Art
„Welcher Track lief um 14:32?". Die letzten beiden existieren für
**Programmentscheidungen** — welche Sendeplätze und Sendungen
tatsächlich Publikum ziehen.

---

## 1. Playout History

**Analytics → Playout History** zeigt alles, was die
Playout-Engine tatsächlich auf Sendung gebracht hat — unabhängig
davon, wie es in den Plan kam (Kalender-Sendung, Auto DJ,
manueller Override, Live-DJ).

Oben grenzt eine **Datum/Uhrzeit-Bereichsauswahl** mit **Filter
History** jede Ansicht auf ein Zeitfenster ein — Standard ist der
aktuelle Tag.

Darunter drei Tabs (DJs sehen nur den dritten, mit den Sendungen,
deren Host sie sind; dort legen sie Einträge an, bearbeiten und
löschen sie - Program Manager und Admins bearbeiten jeden Eintrag):

* **Protokoll** — das rohe Sendeprotokoll, eine Zeile pro
  gespieltem Element, mit Start-/Endzeit und den
  Metadaten-Spalten, die Ihr aktives Template definiert (siehe
  §2). Diese Ansicht exportieren Sie für
  Verwertungsgesellschaften.
* **Dateiüberblick** — dasselbe Zeitfenster aggregiert **pro
  Track**: wie oft jede Datei im Zeitraum lief. Nach jeder Spalte
  sortierbar.
* **Sendungsüberblick** — dasselbe Zeitfenster gruppiert **pro
  Episode**. Eine Sendung aufklappen zeigt, was darin
  lief.

> **Operator-Tipp.** Das Log Sheet protokolliert, was die *Engine*
> gespielt hat. Ein Live-DJ, der über den Stream sendet,
> hinterlässt hier keine Zeilen — nur Datei- und
> Webstream-Wiedergabe wird protokolliert.

> **Wie es unter der Haube funktioniert.** Der Playout-Dienst
> schreibt beim Start jedes gesendeten Elements eine Zeile in
> `cc_playout_history` (plus `cc_playout_history_metadata`). Die
> drei Tabs sind DataTables-Ansichten über
> `/playouthistory/{playout-history-feed,file-history-feed,show-history-feed}`,
> alle serverseitig nach dem gewählten Bereich gefiltert.

> **Ein gelöschter Titel behält sein Protokoll (seit 2026-10-08).** Jede
> Datei-Zeile trägt Titel, Interpret, Länge, Komponist und Copyright zum
> Zeitpunkt des Sendens. Wird der Titel aus der Bibliothek gelöscht,
> wird nur der Dateiverweis geleert, die Zeile bleibt und wird aus
> diesen Werten angezeigt - so wie Webstream- und Line-In-Zeilen. Der
> Reiter *File Summary* zählt Titel, die es noch gibt. Vorher löschte
> LibreTime die Protokollzeilen mit dem Titel.

---

## 2. History Templates

**Analytics → History Templates** steuert, **welche
Metadaten-Spalten** Log Sheet und File Summary aufzeichnen und
anzeigen. Es gibt zwei Template-Arten — **Log Sheet Template** und
**File Summary Template** — und von jeder ist genau eine das
aktive Standard-Template.

Felder nach Name und Typ (String / Integer / Datum …) hinzufügen,
ordnen, dann **Als Standardvorlage setzen**. Neue History-Zeilen
zeichnen die Felder des Templates auf, das *zum Sendezeitpunkt*
aktiv ist; ein Template-Wechsel schreibt alte Zeilen nicht um.

> **Operator-Tipp.** Richten Sie Ihr Template **einmal ein, bevor**
> Sie Ihren ersten Tantiemen-Report brauchen, und lassen Sie es
> dann in Ruhe. Die mitgelieferten Felder (Künstler, Titel,
> Sendedatum/-zeit) erfüllen die meisten Meldepflichten.

---

## 3. Listener Stats

**Analytics → Listener Stats** zeichnet die Zahl der **gleichzeitig
verbundenen Hörer pro Stream-Mount** über den gewählten Zeitraum,
eine farbige Linie pro Mount (z.B. `rastatime`,
`rastatime-aac`). Verwenden Sie dieselbe Datum/Uhrzeit-Auswahl wie
in der Playout History; die Checkboxen der Legende blenden
einzelne Mounts ein und aus.

Die Zahlen stammen von Ihrem Streaming-Server und zählen daher
*direkte* Stream-Hörer. Hörer hinter einem Relay, CDN oder
Aggregator erscheinen als **eine** Verbindung.

> **Wie es unter der Haube funktioniert.** Der Playout-Dienst
> fragt alle **120 Sekunden** die `/admin/stats.xml` jedes
> konfigurierten Icecast-Servers mit den Admin-Zugangsdaten aus
> der jeweiligen Stream-Konfiguration ab und speichert einen
> Datenpunkt pro Mount in `cc_listener_count`. Abgefragt werden
> nur Streams, deren **Admin-Passwort** in **Settings → Streams**
> gesetzt ist; Streams ohne Passwort werden mit einer Warnung in
> `logs/playout.log` übersprungen.
> *(Unter Windows wiederhergestellt in RASTATIME 2026-08-30 — auf
> früheren Builds blieb dieses Diagramm leer, weil kein Collector
> lief.)*

**Status der Stream-Datenerfassung** (der Kasten rechts, seit
26.10.2026): eine Zeile je aktivem Stream mit seinem Mount.  **OK**
heißt, die letzte Abfrage hat geklappt.  Sonst nennt die Zeile Ursache
und Zeitpunkt: Icecast lehnt Admin-Benutzer/Passwort ab (prüfen Sie sie
unter **Settings → Streams**), ist nicht erreichbar, antwortet nicht
rechtzeitig, liefert eine unlesbare Statistikseite oder antwortet mit
einem anderen Fehler.  Mit der ersten erfolgreichen Abfrage nach dem
Problem springt die Zeile von selbst auf OK zurück - vor dem 26.10.2026
blieb ein Fehler dauerhaft stehen und lautete immer „admin
user/password prüfen“.  Ein Stream ohne Admin Password meldet, dass für
ihn keine Statistik erfasst wird.

**Leeres Diagramm?** In absteigender Wahrscheinlichkeit:

1. Der Dienst **RASTATIME-PLAYOUT** läuft nicht (er beherbergt
   den Collector).
2. Das **Admin-Passwort** des Streams in **Settings → Streams**
   ist leer oder falsch — prüfen Sie `logs/playout.log` auf eine
   Skip-Warnung oder HTTP 401.
3. Sie betrachten einen Zeitraum vor Beginn der Statistik-Erfassung
   — Daten sammeln sich erst ab dem ersten Lauf des Collectors an.

### Externe Mountpoints und Relays (seit 2026-12-02)

Viele Sender geben ihren Stream an einen Anbieter, der ihn an die Hörer
weiterverteilt.  Der Server des Anbieters holt den Stream einmal ab
(eine Verbindung hier), und die Hörer verbinden sich *dort* - in dieser
Grafik tauchten sie deshalb nicht auf.  Das Feld **External Mount
Points** (Externe Mountpoints) unter der Grafik (nur Administratoren)
fügt solche Mountpoints hinzu:

- Eine Zeile je Mountpoint: **Type** (AzuraCast, Icecast oder
  Shoutcast), die **Listen address** (Hör-Adresse), wie die Hörer sie
  benutzen, und **Active**.  Eine AzuraCast-Adresse sieht so aus:
  `https://radio.example.org/listen/station/mount`; RASTATIME liest die
  öffentliche Now-Playing-API der Station, eine Abfrage für alle ihre
  Mountpoints.  Icecast wird aus `status-json.xsl` gelesen, Shoutcast
  aus `statistics?json=1`.  Ein Passwort wird weder gebraucht noch
  gespeichert.
- Alle zwei Minuten, zusammen mit den eigenen Streams, wird jeder aktive
  Mountpoint eine eigene Linie in der Grafik, benannt nach Server und
  Mount (z. B. `radio.example.org/live`).  Bei mehr als einem Mount
  zeigt die Grafik zusätzlich eine Linie **Total** (Summe), die Summe
  aller Mountpoints.
- **Not counted on the local mount points (user agent contains)** (bei
  den eigenen Mountpoints nicht mitgezählt): Die Relay-Verbindungen des
  Anbieters an den eigenen Mountpoints würden sonst doppelt zählen - hier
  und als Hörer beim Anbieter.  Verbindungen, deren User-Agent einen
  dieser Texte enthält, werden weggelassen (einer pro Zeile, Groß- und
  Kleinschreibung spielt keine Rolle; vorgeschlagen: `Liquidsoap`).
  Überwachungsgeräte, die eine Verbindung offen halten, lassen sich
  genauso weglassen.  `logs/playout-stdout.log` nennt bei jeder Änderung,
  was weggelassen wird (`listener stats: /mount - 2 connection(s) not
  counted (...)`).
- Das Statusfeld bekommt je aktivem externem Mountpoint eine Zeile:
  **OK**, oder seit wann der Server nicht erreichbar ist, nicht
  rechtzeitig antwortet, keine lesbare Statistik liefert oder den
  Mountpoint nicht mehr führt.
- Show Listener Stats zählt die externen Mountpoints ebenfalls mit.
  Zahlen von vor dem 2026-12-02 enthalten die Relays und nicht die Hörer
  des Anbieters; vergleichen Sie deshalb erst ab diesem Tag.

**Save** (Speichern) wirkt ab der nächsten Abfrage, innerhalb von zwei
Minuten.

---

## 4. Show Listener Stats

**Analytics → Show Listener Stats** faltet dieselben Hörerdaten
**pro Episode**: Für jede Sendung im gewählten Zeitraum
erhalten Sie die **durchschnittliche** und die **maximale** Zahl
gleichzeitiger Hörer während ihrer Sendezeit.

Das ist die Seite für Programmentscheidungen — vergleichen Sie die
Zahlen einer Sendung über Wochen hinweg oder zwei Sendungen im
selben Sendeplatz.

> **Sendungszahlen brauchen Sendungsdaten.** Eine Sendung, die vor
> Beginn der Hörer-Erfassung lief (oder während Playout gestoppt
> war), zeigt Nullen — die Aggregation kann nur Datenpunkte
> falten, die für das Zeitfenster der Sendung in
> `cc_listener_count` existieren.

## 5. Sendeminuten (seit 2026-11-03)

Die Zahlen für die jährliche Meldung an die Behörden stehen auf zwei
Seiten, jede mit einer Jahresauswahl (Senderzeit; das laufende Jahr bis
heute): **Analytics → Programme Minutes** (Sendeminuten, dieser
Abschnitt) und **Analytics → People Involved** (Teilnehmende, § 6).  Bis
2026-11-04 waren beide eine Seite, der „Jahresbericht" (Yearly Report).

Kreuzen Sie **Own production** (Eigenproduktion) in einer Sendung an
(Edit Show → What; das Hilfe-Symbol daneben erklärt es kurz; einmalig
oder wiederholend, Vorlagen und Import/Export tragen es als
`own_production`).  Die Seite zählt die
Episoden markierter Sendungen, die im Jahr gesendet wurden - beendet,
nicht gelöscht, keine alte Rebroadcast-Episode - mit ihrer **geplanten**
Dauer, je Sendung und Monat auf Minuten gerundet.  Sendungen, deren
**Show-Typ** *Zählt als Wiederholung* hat (Settings →
[Show-Typen](./SETTINGS.md), seit 2026-11-16; vorher die als
[Wiederholung einer anderen Sendung](./CALENDAR.md) angelegten),
stehen in einer eigenen Spalte (Erstausstrahlungen gegenüber
Wiederholungen), weil die meisten Behörden sie getrennt abfragen.
Sendungen ohne Häkchen erscheinen ausgegraut mit ihren Minuten unter
„andere Sendungen (nicht gezählt)", damit sichtbar bleibt, was fehlt.
Eine Monatstabelle und **Download CSV (minutes)** (je Sendung mit Genre
und Kategorie, Summen, je Monat) runden den Abschnitt ab.

**Nach Show-Typ, Genre und Kategorie** (seit 2026-11-10; Show-Typ seit
2026-11-16, voreingestellt; *Group by* bietet zusätzlich **Show type**): unter den Monaten
dieselben Minuten, gruppiert nach **Genre**, **Kategorie** oder **Genre
und Kategorie** der Sendungen (Auswahl unter *Gruppieren nach*), mit den
Spalten Episoden der Eigenproduktionen, Minuten der Eigenproduktionen
als Erstausstrahlung und als Wiederholung, Minuten anderer Sendungen und
Summe.  Die Werte werden ohne Rücksicht auf Groß- / Kleinschreibung und
umgebende Leerzeichen gruppiert und in ihrer häufigsten Schreibweise
gezeigt; Sendungen ohne Wert bilden die Zeile *Kein Genre* / *Keine
Kategorie*.  **CSV herunterladen** exportiert die gewählte Gruppierung.
Die Minuten werden je Gruppe gerundet, eine Summe kann daher um ein bis
zwei Minuten von den Summen je Sendung abweichen.  Die Kategorie wird in
der Sendung gesetzt (Edit Show → What, Freitext mit Vorschlägen;
Datenbank-Migration 0082).

**Nach Namen der Moderierenden** (seit 2026-11-24): *Gruppieren nach* →
**Moderierende** (*Host name*) zeigt dieselben Minuten je Person, die unter
Edit Show → What → *Host names* eingetragen ist (siehe Kapitel Kalender).
Eine Sendung mit mehreren Moderierenden zählt bei jeder Person voll - die
Zeile einer Person beantwortet „wie viele Minuten hat diese Person
moderiert“ -, darum ergeben die Zeilen zusammen mehr als die Summe; die
Zeile *Summe* zählt jede Sendung einmal.  Eine Sendung zählt nur mit ihren
eigenen Namen: Eine Wiederholungssendung ohne eigene Namen steht in der
Zeile *Ohne Namen*, wie jede andere Sendung ohne Namen.

Program Managers und Admins öffnen diese Seite.

## 6. Teilnehmende (seit 2026-11-03)

**Analytics → People Involved** (Teilnehmende) zählt die Menschen, die
die **Eigenproduktionen** des Senders in einem Jahr gemacht haben.  Seit
2026-11-07 gilt: **People involved** (Teilnehmende) = die **Hosts
involved** (Moderierende; Edit Show → What, unter **Own production**;
das Feld erscheint, sobald das Kästchen angekreuzt ist), gezählt
**einmal pro Jahr**, + die **Guests involved** (Gäste) jeder gesendeten
Episode (Extras → People Involved bzw. Teilnehmende im Kalender), gezählt
**je Episode**.  Nur Sendungen mit **Own production** zählen - eine
Sendung ohne Häkchen behält ihre Zahl, bleibt aber außen vor, bis sie
wieder angekreuzt ist; Sendungen, deren Show-Typ als Wiederholung zählt
(seit 2026-11-16; vorher *Repeat of*), stehen in der Liste, zählen aber
nichts.  **Only shows without a
value** (Nur Sendungen ohne Wert) und **Download CSV** (CSV
herunterladen) helfen bei der Jahresmeldung.  Seit 2026-11-24 können die Sendungen die **Host names** (Namen der Moderierenden; Edit Show → What) tragen: Eine Person mit Namen zählt einmal, egal wie viele Sendungen sie moderiert; **Host Names** auf der Seite listet sie, benennt um und führt zusammen.  Die Einzelheiten stehen in
[Archivierung](./ARCHIVING.md) § 6.

Program Managers und Admins öffnen diese Seite.

## 7. Musik nach Land (seit 2026-11-08)

**Analytics → Music by Country** (Musik nach Land) zeigt, woher die
Musik kommt, die in einem Jahr auf Sendung ging - die Musikquote des
Senders.  Je ein Jahr (Senderzeit; das laufende Jahr bis heute).

Gezählt werden die Ausstrahlungen in der Playout History (§ 1) von
Tracks, deren Track-Typ den Code `music` hat (Settings → Track Types);
Tracks eines anderen Typs oder ohne Typ zählen nicht.  Jede
Ausstrahlung zählt mit dem Land ihres Tracks, wie es heute eingetragen
ist (Edit Track → **Land**, beim Import aus dem Tag `Country` gelesen -
siehe [Bibliothek](./LIBRARY.md)); ein korrigiertes Land korrigiert also
auch die vergangenen Ausstrahlungen.  Ein Track ohne Land zählt als
**Kein Land**; eine Kombination wie `Germany/Switzerland` ist eine
eigene Zeile.

Die Seite zeigt die Minuten Musik, die Ausstrahlungen, die Zahl der
Länder und den Anteil der Minuten mit Land; eine Tabelle je Land
(Ausstrahlungen und Minuten mit ihren Anteilen, nach Minuten sortiert,
*Kein Land* zuletzt); eine Tabelle je Monat (Ausstrahlungen, Minuten,
Minuten mit Land und deren Anteil); und die **25 meistgespielten
Musiktitel ohne Land** - tragen Sie deren Land ein, wird der Bericht
vollständiger.  **CSV herunterladen** enthält zusätzlich die Minuten je
Land und Monat.

Nicht gezählt, weil sie nicht in der Playout History stehen: Musik, die
DJs live spielen, Line-Ins und Webstreams sowie Ausstrahlungen von
inzwischen gelöschten Tracks.  Die Historie beginnt mit der ersten
protokollierten Ausstrahlung der Installation; beginnt sie später im
Jahr, sagt die Seite das.

Program Managers und Admins öffnen diese Seite.

## 8. Nachhören (seit 2026-12-10)

**Analytics → Listen Again** (Nachhören) zeigt, wie oft die Episoden im
Nachhör-Player RASTAREWIND abgespielt wurden (siehe [24/7-Aufnahme,
Abschnitt 6.6](./RECORD_PER_HOUR.md#66-nachhör-export-an-rastarewind-seit-2026-12-06)).  RASTAREWIND zählt die Wiedergaben aus dem
Protokoll seines Webservers und legt die Summen in einer Datei auf
seinem Server ab; der Nachhör-Export holt diese Datei einmal pro Stunde
in der Sitzung ab, die er ohnehin öffnet.  Der Menüeintrag erscheint,
sobald unter Settings → Local Machine → Catch-up Export **Statistics** →
*Fetch the listening figures* angehakt ist (die Datenbank-Migration 0094
ist nötig).

Wählen Sie den **Zeitraum** - die letzten 7, 30, 90 oder 365 Tage oder
alle Tage, jeweils bis zum jüngsten Tag mit Zahlen.  Die Seite zeigt:

- die Wiedergaben, die ausgelieferten Stunden, den Anteil der
  Wiedergaben auf Handys und Tablets, die Hörenden je Tag im
  Durchschnitt und am stärksten Tag;
- ein Diagramm der Wiedergaben (Balken) und ausgelieferten Stunden
  (Linie) je Tag;
- die Sendungen nach Wiedergaben, mit den gehörten Episoden; eine
  inzwischen gelöschte Sendung erscheint als „Sendung #id (gelöscht)“;
- die 20 meistgehörten Episoden mit dem Beginn der Ausstrahlung und der
  Zahl der Tage mit Wiedergaben;
- wie viele Tage nach der Ausstrahlung gehört wurde (am selben Tag,
  1-6 Tage später, 7 Tage oder mehr);
- die Wiedergaben nach Tagesstunde - über die Tage der zuletzt
  abgeholten Datei (30 Tage), unabhängig vom gewählten Zeitraum;
- eine Tabelle je Tag: Wiedergaben, Stunden, Wiedergaben auf Handys und
  Tablets, Hörende, Besuchende.

Was die Zahlen bedeuten:

- Eine **Wiedergabe** ist, was ein Gerät von einer Episode ohne längere
  Pause abruft, sobald es einige Sekunden Ton ergibt; die genauen Regeln
  legt RASTAREWIND fest.  Springen innerhalb einer Episode ist keine neue
  Wiedergabe.
- **Ausgelieferte Stunden** sind an die Hörenden gesendeter Ton - eine
  Obergrenze dessen, was gehört wurde, weil Browser vorausladen.
- **Hörende** sind die Geräte mit mindestens einer Wiedergabe an einem
  Tag, **Besuchende** die Geräte, deren Player an diesem Tag das
  Programm abgerufen hat.  Ein Gerät ist eine Adresse mit einem Browser:
  Zwei Menschen hinter einer Adresse mit demselben Browser zählen
  einmal, ein Mensch mit Handy und Computer zweimal.  Wer an fünf Tagen
  hört, steckt in fünf Tageszahlen - darum werden Hörende nie über Tage
  zusammengezählt; die Seite zeigt stattdessen den Durchschnitt je Tag
  und den stärksten Tag.
- Tage sind Kalendertage des Senders.  Eine Wiedergabe wird gezählt,
  wenn sie zu Ende ist; die Zahlen von heute und gestern können also
  noch wachsen.
- Die Datei umfasst die letzten 30 Tage; RASTATIME behält die älteren
  Tage, so wächst die Geschichte ab dem ersten Abholen über 30 Tage
  hinaus.  Vor dem ersten gezählten Tag gibt es keine Zahlen - das ist
  nicht dasselbe wie null.
- Die Seite zeigt, wann RASTAREWIND die Zahlen erstellt hat und wann sie
  abgeholt wurden.  Scheitert ein Abholen - keine Datei auf dem Server
  (RASTAREWIND schreibt sie nur, solange es zählt), eine Datei, die
  RASTATIME nicht versteht -, sagt sie das in Orange und behält die
  vorhandenen Zahlen.
- Die Datei enthält nur Summen und die Nummern von Sendungen und
  Episoden: keine Adressen, keine Geräte, keine Namen.

Hosts, Program Managers und Admins öffnen diese Seite, wie Listener
Stats.
