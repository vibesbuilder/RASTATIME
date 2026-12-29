# Changelog

All notable changes to RASTATIME are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- **Startmarke in den Fehler-Logs der Dienste (2026-12-29)** - API, WORKER, PLAYOUT und ANALYZER schreiben beim
  Start eine Zeile mit Datum, Uhrzeit, Prozessnummer und Version in ihr Fehler-Log (`logs/*-stderr.log`):
  `=== RASTATIME-API started 2026-12-29 19:11:12 +0100 (pid ..., version ...) ===`.  Die übrigen Zeilen dieser
  Dateien tragen kein Datum (Tracebacks, Meldungen von Bibliotheken), und NSSM schneidet erst bei 10 MB ab -
  beim API-Fehler-Log nach Jahren.  Befund 2026-12-29: alte Datenbank-Fehler am Dateiende lasen sich wie ein
  misslungener Neustart.  Alles oberhalb der letzten Marke stammt aus einem früheren Lauf.  Kein Eingriff in
  die Rotation, nichts wird gelöscht; wirkt je Dienst ab seinem nächsten Neustart.  Go des Operators 2026-12-29
  (Weg A; das monatliche Abschneiden steht als Idee im BACKLOG).  Betriebsdoku RESTART_ORDER Abschnitt 9 und
  CRASH_RECOVERY (§23.184, 4460025f).

## [1.22.0] - 2026-12-29

### Added

- **Nachhör-Export: Show-Typ je Sendung (2026-12-23)** - der Datenauszug an RASTAREWIND nennt zu jeder
  Sendung ihren Show-Typ (Code und Bezeichnung), auch zu Sendungen, die nur voraus geplant sind.  Damit kann
  eine Station im Player zum Beispiel Wiederholungen aus der Liste der Sendungen heraushalten; was dort
  fehlt, legt sie in RASTAREWIND fest.  Kein Schalter, keine Migration; wirkt ab dem ersten Auszug nach dem
  Neustart von RASTATIME-WORKER.  Schnittstellen-Vertrag Revision i (Vorschlag der RASTAREWIND-Seite,
  Abschnitt 16).  Wunsch des Operators 2026-12-23.  Handbuch ×4 (§23.182, a446c87f).  Live seit
  2026-12-23.

### Changed

- **Sendung bearbeiten: Änderungen gelten ab der bearbeiteten Episode (2026-12-29)** - „Edit Show“, aus einer
  Episode einer wiederkehrenden Sendung geöffnet, trägt das Datum dieser Episode ein (mit Hinweiszeile unter
  dem Startdatum).  Was unter When / Repeats geändert wird, gilt ab diesem Datum: künftige Episoden davor
  werden weder gelöscht noch verschoben noch auf Überlappung geprüft; Episoden ab dem Datum werden bei
  gleichem Rhythmus an Ort und Stelle angepasst (IDs, Inhalte und eigene Werte bleiben), nur bei anderer
  Wiederholungsart, anderem Wochentag oder einem Datum außerhalb des Rhythmus ab dem Datum neu aufgebaut
  (gelöschte Episoden bleiben gelöscht).  Ohne Änderung unter When / Repeats ändert das Speichern an der
  Serie nichts, gleich aus welcher Episode der Dialog kam.  Bisher (geerbt) hieß ein späteres Startdatum
  „die Serie beginnt später“ und löschte die künftigen Episoden davor - Befund 2026-12-29: eine Episode ging
  so verloren, 26 wurden neu angelegt.  Nicht erfasst: Ziehen im Kalender, Ein-/Ausschalten der
  Wiederholung.  Keine Migration; Apache-Neustart nur für die Übersetzung der Hinweiszeile.  Go des
  Operators 2026-12-29 (Option A).  Handbuch ×4 (§23.183, 0a077772).  Abgenommen 2026-12-29 (A2.54); die
  Hinweiszeile auf Wunsch des Operators in allen vier Sprachen ohne „Künftige“ / „Upcoming“ / „à venir“ /
  „futuros“.
- **CI: der Python-Workflow läuft auch bei Änderungen an Übersetzungen und Doku (2026-12-29)** -
  `frontend/legacy/locale/**` und `docs/**` stehen jetzt in der Pfadliste von
  `.github/workflows/python.yml`.  Der Übersetzungstest und die Doku-Prüfungen unter `tests/unit` lesen
  diese Dateien, liefen bei einem Push ohne Python-Änderung aber nicht mit (aufgefallen am Push vom
  2026-12-29).  Keine Änderung am Produkt.  Wunsch des Operators 2026-12-29.
- **CI: auch die Tests unter `tests/unit` laufen auf GitHub (2026-12-22)** - neuer Job in
  `.github/workflows/python.yml` (Windows, Python 3.11 und 3.13) für den Hintergrund-Dienst RASTATIME-WORKER
  (Nachhör-Export, cba.media-Upload), Audio, Playout, Dienste und Doku-Prüfungen.  Bisher liefen sie nur auf
  dem Studio-PC.  Keine Änderung am Produkt.  Go des Operators 2026-12-22 (Variante B, 31bfb7f8).

## [1.21.0] - 2026-12-22

### Added

- **Nachhör-Export: Vorschau auf die geplanten Episoden (2026-12-22)** - Settings → Local Machine → Catch-up
  Export bekommt das Feld *Days ahead* („Tage voraus“, 0-60, 0 = aus).  Damit nennt der Datenauszug an
  RASTAREWIND auch die Episoden vom laufenden Moment bis zum Ende dieser Tage (Sendung, Beginn, Ende,
  Episodentext; kein Audio, keine Personen), damit der Player sagen kann, wann eine Lieblingssendung das
  nächste Mal läuft.  RASTATIME füllt den Kalender dafür selbst so weit im Voraus auf (Termine wiederholter
  Sendungen); reicht er noch nicht so weit, nennt der Auszug das frühere Ende.  Die Statuszeile zeigt Anzahl
  und Ende der Vorschau.  Eine Planänderung kommt mit dem nächsten Auszug an, spätestens nach einer Stunde.
  Schnittstellen-Vertrag Revision h (Vorschlag der RASTAREWIND-Seite, Abschnitt 15), keine Migration.  Go des
  Operators 2026-12-22.  Texte in de/fr/es, Handbuch ×4 (§23.181, fa4da5bc).  Live seit 2026-12-22 (28 Tage voraus).

## [1.20.0] - 2026-12-20

### Added

- **Show-Typen: Kategorie-Wahl erforderlich je Typ (2026-12-20)** - Settings → Show Types bekommt die
  Checkbox *Category required* (deutsch „Kategorie-Wahl erforderlich“) und eine Spalte Ja / Nein.  Solange
  *Category* unter Settings → General → Add/Edit Show ein Pflichtfeld ist, lassen sich Sendungen eines Typs
  ohne Haken ohne Kategorie speichern (New Show, Edit Show, Show-Import); das Sternchen folgt dem gewählten
  Typ.  Anfangs bei jedem Typ angehakt, also keine Änderung, bis ein Typ abgehakt wird.  Migration 0097.
  Wunsch des Operators: Sendungen, die keiner Kategorie angehören.  Texte de/fr/es, Handbuch ×4 (§23.180, baaa6417).  Migration 0097 und Apache-Neustart 2026-12-20; **A2.51 abgenommen 2026-12-20** (vier Typen abgehakt).

- **Widgets Next/Latest Shows: eigene Überschrift und Anzahl der Episoden (2026-12-18)** - Settings →
  Widgets → Next/Latest Shows → *Heading text (Next Shows)* / *(Latest Shows)*: ein eigener Text für die
  Kopfzeile im Widget (Schrift, Größe und Farbe des Widgets) statt des Sendungsnamens, höchstens 60 Zeichen;
  `{show}` setzt den Sendungsnamen ein, leer = Sendungsname wie bisher; je Einbettung `?heading=`.  Der
  Schalter heißt jetzt *Show a heading*.  *Number of episodes (Next Shows)* / *(Latest Shows)*: 1-20, leer =
  4 bzw. 3 wie bisher; `?limit=` übersteuert weiter.  Beides wirkt sofort auf alle Einbettungen, ein offenes
  Widget übernimmt es mit der nächsten Aktualisierung.  Wunsch und Go des Operators 2026-12-18 (Variante 3
  mit Platzhalter).  Texte in de/fr/es, Handbuch ×4 (§23.177, 2edc9eb5).

### Fixed

- **Kalender: kein rotes Rufzeichen mehr bei vergangenen Episoden, deren Inhalt gelöscht wurde
  (2026-12-20)** - Wird ein Titel aus der Library gelöscht, verschwindet er aus dem geplanten Inhalt aller
  Episoden, auch der vergangenen; der Sendeverlauf behält den Eintrag.  Eine vergangene Episode zeigte dann
  „Show is empty“ (rot) bzw. „teilweise gefüllt“ (gelb).  Beendete Episoden werden jetzt nach dem
  Sendeverlauf beurteilt: Wurde etwas gesendet, erscheint keine der beiden Warnungen; wurde gar nichts
  gesendet, bleibt das rote Rufzeichen.  Meldung und Go (Variante B) des Operators.  Handbuch ×4 (§23.179, 292d4999).  **A2.50 abgenommen 2026-12-20** (Operator: kein Symbol mehr am 4.12.).

- **Aufnahme in der Library löschen löscht nicht mehr die Episode (2026-12-20)** - Die Verknüpfung einer
  Episode mit ihrer Aufnahme in der Library (Copy Show Recordings into Library) stammte aus LibreTime mit
  ON DELETE CASCADE: Wer die Aufnahme löschte, löschte die gesendete Episode samt geplantem Inhalt mit; im
  Sendeverlauf blieben die Zeilen ohne Episode stehen.  Seit November sieben Folgen so verloren (Meldung des
  Operators: drei vergangene Folgen nach dem Bearbeiten einer Show verschwunden - das Bearbeiten war es nicht).
  Migration 0096 setzt die Regel auf SET NULL: Die Episode bleibt, nur ohne Aufnahme.  Die verlorenen Folgen
  werden auf Wunsch des Operators nicht wiederhergestellt.  Handbuch ×4 (§23.178, 25c033f1).  Migration 0096 am 2026-12-20 ausgeführt; **A2.49 abgenommen 2026-12-20** (Operator; die Episode der gelöschten Aufnahme blieb mit Inhalt und Sendeverlauf).

## [1.19.0] - 2026-12-18

### Added

- **Widget Latest Shows: nur in RASTAREWIND abspielbare Episoden (2026-12-18)** - Settings → Widgets →
  Next/Latest Shows → *Only episodes playable in RASTAREWIND (Latest Shows)* (Standard aus) oder
  `?rewind=only`: Latest Shows zeigt nur die vergangenen Episoden, die RASTAREWIND vollständig hat, jede mit
  Nachhör-Link; das `limit` zählt nur diese.  Eigener Leertext (leer = „Nothing to listen again right now“ in
  der Stationssprache).  Ohne Nachhör-Seite oder ohne aktuelle Meldung des Exports (aus, Störung,
  Nachliefern nach Vergrößern des Fensters, Meldung älter als 2 h) die normale Liste - so wird das Widget nie
  wegen des Exports leer.  Grund: Operator-Wunsch, die Sendungsseite soll nur Nachhörbares anbieten.  Texte in
  de/fr/es, Handbuch ×4 (§23.176, ad341bd7).

- **Widget Latest Shows: Nachhör-Links zu RASTAREWIND (2026-12-18)** - Settings → Widgets → Next/Latest
  Shows → *Catch-up page (RASTAREWIND)*: die Adresse der Website-Seite mit dem RASTAREWIND-Player.  Latest
  Shows verlinkt dann jede vergangene Episode, die RASTAREWIND vollständig hat (vom Fensterbeginn bis zur
  zuletzt gelieferten Stunde), mit „▶ Nachhören“ auf `<Seite>#e=<Episode>`; der Player startet die Episode,
  geöffnet im selben Fenster.  Linktext einstellbar (leer = „Listen again“ in der Stationssprache),
  `?rewind=0` schaltet die Links je Einbettung ab.  Grund: Operator-Wunsch, Hörer sollen vom Sendungsplatz
  direkt ins Nachhören kommen.  Die Adresse steht nur in der Datenbank; ohne Eintrag ändert sich nichts.
  Texte in de/fr/es, Handbuch ×4 (§23.175, e917e005).

- **Widget Next Shows: Wiederholungstermine (2026-12-18)** - Settings → Widgets → Next/Latest Shows →
  *Show repeat dates (Next Shows)* (Standard aus) oder `?repeats=1`: Next Shows zeigt auch die Termine der
  Sendungen, die diese wiederholen („Repeat of show“), nach Beginn einsortiert und mit einer kleinen
  Bezeichnung (einstellbar, leer = „Repeat“ in der Stationssprache).  Grund: Operator-Wunsch, Hörer sehen auf
  der Sendungsseite auch die Wiederholungen.  Nur Next Shows; das `limit` zählt die Wiederholungen mit.
  Texte in de/fr/es, Handbuch ×4 (§23.174, e917e005).

- **Kalender: Schriftgröße der Show-Slots einstellbar (2026-12-17)** - Settings → General → Styling →
  *Calendar Show Slot Font Size*: Uhrzeit und Name in den Show-Slots (Tag, Woche, Monat) in 85 % (Standard,
  wie bisher), 100 %, 115 % oder 130 % der Kalenderschrift, für die ganze Station.  Grund: Operator-Wunsch,
  die Slots waren auf dem Studio-Bildschirm klein.  Gesetzt über eine eigene CSS-Variable, damit die
  Uhrzeit im Verhältnis zum Namen bleibt; ohne Migration, Texte in de/fr/es, Handbuch ×4 (§23.172, 1b45d5d2).

- **24/7-Aufnahme: Teilungsintervall wählbar (2026-12-17)** - Settings → Local Machine → 24/7 Recording →
  *Split every*: eine neue Datei alle 60 (Standard, wie bisher), 30, 15 oder 10 Minuten, nach der Uhr
  (14:00, 14:15, ...), benannt nach ihrem Beginn `<YYYY-MM-DD HH-MM>` (bei 60 Minuten unverändert
  `HH-00`).  Grund: Kopierordner und Nachhör-Export an RASTAREWIND übernehmen eine Datei erst nach ihrem
  Ende - bei 15 Minuten wartet eine Sendung im Schnitt 2,6 statt 25,8 Minuten (höchstens 14 statt 59).
  Eine Änderung gilt ab der ersten vollen Stunde mindestens zehn Minuten nach dem Speichern, kürzt nie eine
  Datei und braucht keinen Neustart (das Playout reicht sie per `var.set` an Liquidsoap); die Zeile unter dem
  Feld nennt den Zeitpunkt.  Cue-Dateien, Kopie, „Delete the original“ und der Export arbeiten je Stück;
  die Meta-Datei nennt `segment_start` / `segment_minutes`.  Schnittstelle RASTAREWIND Revision g als
  Vorschlag - eine Länge unter 60 Minuten erst nach deren Bestätigung einstellen.  Liquidsoap-Probe an einer
  Wegwerf-Instanz (beschleunigt), Tests in Shared, Playout, Kopie und Export (§23.170, 287ed27c).

- **Show Recordings: Dateiname aus Blöcken (2026-12-17)** - Unter Settings → Local Machine → Show Recording
  legt das neue Feld *File name* fest, wie die Aufnahmedateien heißen: eine Vorlage aus Blöcken -
  Sendungsname, Genre, Category, Show Type sowie Jahr, Monat, Tag, Wochentag, Stunde (0-23 oder 12-Stunden mit
  AM/PM), Minute und Sekunde in mehreren Schreibweisen - mit freiem Text dazwischen.  Knöpfe fügen einzelne
  Blöcke oder ganze Schreibweisen (z. B. `DD. MMMM YYYY`, `MM-DD-YYYY`, `hh12-mm AM`) an der Cursorposition
  ein; eine Vorschau zeigt das Ergebnis für ein Beispiel und für die nächste aufgenommene Episode.  *Month and
  weekday names* wählt die Sprache der Monats- und Wochentagsnamen (Englisch, Deutsch, Französisch, Spanisch;
  anfangs die Standardsprache der Station).  Vorgabe ist der bisherige Name
  `{YYYY}-{MM}-{DD} {hh}-{mm}-{ss} - {show}`.  Ein leerer Sendungswert fällt samt dem Text davor weg; ein
  schon vorhandener Name bekommt „ (2)“, statt überschrieben zu werden (auch bei zwei Episoden direkt
  hintereinander); bei jedem Fehler schreibt das PLAYOUT den bisherigen Namen.  Die API setzt den Namen beim
  Aufnahmestart zusammen (`/api/v2/recording-folder?instance_id=&starts=`, Vorschau über die neue Route
  `/api/v2/recording-name-preview`).  „Delete the original after the copy“ findet die Library-Kopie jetzt
  über die Prüfsumme des Originals (MD5, im Protokoll der Kopieraufgabe gemerkt) und nur bei älteren Dateien
  über die Uhrzeit im Namen - damit braucht es keine Migration (die Evaluierung hatte eine vorgesehen).
  `$(` in Sendungsnamen wird zu `_(`: Liquidsoap las es im Dateinamen als Metadaten-Platzhalter (Probe
  2026-12-17).  Tagesordner und 24/7-Aufnahmen bleiben unverändert.  Wunsch und Entscheidungen des Operators
  2026-12-17 (Einzelblöcke mit Kurzwahl-Knöpfen, eigene Sprachwahl, 12-Stunden-Format).  Wirksam nach einem
  Neustart von RASTATIME-API, RASTATIME-APACHE und (im ruhigen Sendefenster) RASTATIME-PLAYOUT (§23.169, 05454682).

- **Add/Edit Show: Pflichtfelder, kein „Untitled Show“, „Own production“ / „Record“ je Show-Typ
  (2026-12-16)** - Unter Settings → General gibt es den neuen Abschnitt *Add/Edit Show*: Dort legt die
  Station fest, welche Felder einer Sendung neben dem Namen ausgefüllt sein müssen - URL, Genre, Show Type,
  Category, Description (anfangs keines).  Sie gelten unter New Show / Edit Show und beim Sendungs-Import
  (die Vorschau nennt das Feld), nicht beim Bearbeiten einer einzelnen Episode (sonst ließe sich eine
  Episode nicht speichern, solange der Sendung ein Wert fehlt); Show Type erst, wenn es einen Typ gibt.
  Pflichtfelder tragen ein Sternchen.  Der Name darf nicht mehr der Platzhalter „Untitled Show“ (oder seine
  Übersetzung) bleiben.  Settings → Show Types hat je Typ zwei neue Häkchen, „Ticks "Own production"“ und
  „Ticks "Record this show"“ (Migration 0095): Wer den Typ im Sendungsformular von Hand wählt, bekommt
  das Feld angehakt; Record nimmt dabei wie ein Klick „Link“ weg.  Abgehakt wird nie, Öffnen von Edit Show
  und Vorlagen ändern nichts.  „Apply own production“ in der Zeile eines Typs hakt Own production nach einer
  Rückfrage bei allen seinen Sendungen an (ändert auch die Zahlen vergangener Jahre in Analytics); für
  Record gibt es das bewusst nicht, es würde die Aufnahme aller kommenden Episoden einschalten.  Wunsch
  und Entscheidungen des Operators 2026-12-16 (Einstellung unter General, Platzhalter ablehnen, Pflicht
  beim Import, Anwenden-Knopf für Own production).  Die Pflichtfelder wirken sofort; die Häkchen je Typ
  nach Migration 0095, die Übersetzungen nach einem Neustart von Apache (§23.166, 17f58b73).

### Changed

- **Favicon: RASTA / TIME auf Gelb (2026-12-17)** - Das mitgelieferte Favicon (`public/favicon.ico`, bisher
  das Mikrofon-Symbol aus der Vorlage) ist jetzt eine gelbe Kachel (#ffd900) mit „RASTA“ und „TIME“ in zwei
  Zeilen, dunkle Schrift, in 16, 32 und 48 Pixeln.  Wunsch des Operators 2026-12-17.  Ein unter Settings →
  General hochgeladenes Stations-Favicon geht weiterhin vor; auf dieser Station wurde das hochgeladene
  (42 × 30 Pixel, nicht quadratisch) entfernt, damit das neue erscheint.  Wirkt sofort; Browser halten
  Favicons lange im Cache (9580f212).

- **Anmeldung: Sprachfeld „Account language“, Sprach-Cookie ein Jahr (2026-12-16)** - Das Sprachfeld der
  Anmeldeseite steht jetzt auf dem neuen ersten Eintrag *Account language*: Die Anmeldung behält die Sprache
  des Kontos, nur eine dort gewählte Sprache ändert sie.  Bisher war es mit dem Sprach-Cookie des Browsers
  (ohne Cookie mit der Stationssprache) vorbelegt, und jede Anmeldung schrieb den Wert ins Konto - meldete
  sich dasselbe Konto in einem zweiten Browser an, wechselte die schon offene Sitzung mitten in der Arbeit
  die Sprache (Befund 2026-12-16).  Das Sprach-Cookie hält jetzt ein Jahr statt bis zum Schließen des
  Browsers; nach der Anmeldung setzt der Server es auf die Sprache des Kontos, My Profile ebenso.  Ein Cookie
  mit unbekanntem Wert zählt nicht mehr (dann die Stationssprache).  Operator-Go 2026-12-16 (Variante A + C);
  die Übersetzung des neuen Eintrags nach einem Neustart von Apache (§23.167, 7d3eacea).

### Fixed

- **Widgets: Einbettungscode mit `async=""` (2026-12-18)** - Der kopierte Code endete mit
  `<script ... async></script>`; Joomla lehnte den Beitrag damit beim Speichern mit einer Fehlermeldung ab,
  mit `async=""` ging es (Operator-Fund).  Beides ist gültiges HTML5 und lädt das Skript gleich; alle
  Widget-Einstellungsseiten geben jetzt `async=""` aus, Handbuch ×4 mit neuem Eintrag in der
  Fehlersuche (9faae156).

- **Widgets: `theme=auto` folgt der einbettenden Seite (2026-12-18)** - Das Wochenprogramm war auf der
  Website in Brave kaum lesbar (dunkle Schrift auf dunkler Seite), in Chrome und Firefox richtig.  Grund:
  `auto` folgte der Hell/Dunkel-Einstellung des Browsers, die Website hat aber ihre eigene (Standard
  dunkel, mit Umschalter).  Jetzt misst `widgets.js` die Hintergrundfarbe hinter jedem Widget und das
  Widget stellt sich auf hell oder dunkel, auch sofort beim Umschalten der Website; ohne Skript oder ohne
  erkennbare Farbe wie bisher.  `data-rt-scheme` am iframe übersteuert.  Handbuch ×4 (§23.173, a1cfb508).

- **24/7-Aufnahme: kein verspätetes Stück mehr nach einem Neustart kurz vor einer Grenze (2026-12-17)** -
  Nach dem Öffnen einer Datei wartete der Recorder 120 s (Liquidsoap-Standard), bevor er wechseln durfte;
  startete Liquidsoap kurz vor einer Grenze neu, begann das nächste Stück bis zu zwei Minuten zu spät, und
  sein Anfang (oft der Sendungsbeginn) lag am Ende der vorigen Datei.  Jetzt 5 s.  Mit 15-Minuten-Stücken
  hätte es seit Oktober 8 von 80 Neustarts getroffen, mit 5 s einen um höchstens 5 s.  Dazu zählt das
  Weitergeben der Stücklänge an Liquidsoap nur noch bestätigte Antworten (`Variable … set.`) und versucht es
  sonst beim nächsten Abgleich erneut.  Wirkt nach dem nächsten PLAYOUT-Neustart (§23.171, dd1ea6bb).

- **Show Recordings: „csrf“ unter den Dateiname-Knöpfen (2026-12-17)** - Die erste Vorschau beim Laden der
  Seite ging los, bevor das Sicherheitsfeld weiter unten auf der Seite existierte; die Anfrage kam ohne
  Token an, und die Seite zeigte den rohen Fehlercode „csrf“.  Die erste Vorschau wartet jetzt, bis die
  Seite vollständig ist; ein echter Token-Fehler zeigt „Sitzung abgelaufen - Seite neu laden.“ (Befund
  Operator 2026-12-17, wirkt sofort, §23.169, da8c5124).
- **„Forgot your password?“ endete mit HTTP 500 (2026-12-16)** - Die Mail ging über PHP `mail()` an
  `localhost:25`, wo kein Mailserver läuft; die Warnung wurde zur Ausnahme.  Jetzt geht sie über den
  SMTP-Server unter Settings → Alerts (Server und Absender, unabhängig vom Haken *Send alerts by e-mail*):
  Die Anmeldeseite baut den Text, die API (`POST /api/v2/auth/password-reset-mail`, nur mit Api-Key) schickt
  ihn mit dem Python-Versand der Alarme an die im Konto hinterlegte Adresse.  Jeder Ausgang ist eine Meldung
  auf der Seite (keine Adresse im Konto, kein Mailserver eingerichtet, Versand gescheitert).  Die Mail ist mit
  dem Stationsnamen unterschrieben, nennt die Gültigkeit (zwei Tage) und verweist nicht mehr auf den
  Issue-Tracker; der Link nimmt nur Schema, Host und Port aus `public_url` (vorher mit doppeltem
  Schrägstrich).  Operator-Go 2026-12-16 (Variante A).  Wirkt nach einem Neustart von RASTATIME-API (neue
  Route) und RASTATIME-APACHE (Übersetzungen); bis dahin meldet die Seite „konnte nicht gesendet werden“
  statt HTTP 500 (§23.168, 7d3eacea).

### Security

- **Passwort-Zurücksetzen: Token nicht mehr im Log, eine Mail je Konto alle 10 Minuten (2026-12-16)** -
  `Application_Model_Auth::generateToken` schrieb den Klartext-Token ins Log (Stufe debug); mit ihm hätte
  jeder Log-Leser ein neues Passwort setzen können.  Jetzt stehen dort nur Aktion und Benutzer-ID.  Die
  öffentliche Seite verschickt höchstens eine Mail je Konto in 10 Minuten (eine zweite Anfrage zeigt dieselbe
  Bestätigung ohne Versand); scheitert der Versand, wird der eben erzeugte Token wieder gelöscht (§23.168, 7d3eacea).

## [1.18.0] - 2026-12-15

### Added

- **Nachhör-Export: `delivered_until` im Datenauszug (RASTAREWIND-Vertrag Revision f, 2026-12-11)** - Eine
  Stunde, in der nichts begann oder endete (etwa mitten in einer langen Abendsendung), hat keine Cue-Datei;
  RASTAREWIND nahm sie bisher erst als vollständig, wenn die nächste Stunde ankam - rund eine Stunde später
  online (im Ledger 8 von 189 Stunden).  Der Auszug nennt jetzt den Zeitpunkt, vor dem jede Aufnahme
  vollständig auf dem Server liegt: Beginn der frühesten noch nicht ganz gelieferten Stunde (laufend,
  zurückgehalten oder noch nicht gesendet), sonst Ende der jüngsten gelieferten Stunde; nie später als
  `generated`, bei der doppelten Herbststunde vorsichtig der frühere Zeitpunkt.  Der Auszug geht wie bisher
  im selben Lauf nach den Stunden, so sind solche Stunden wenige Minuten nach Stundenende online.  Wunsch
  der Gegenseite, deren Empfänger das Feld schon liest; die Alternative (Cue-Datei für jede Stunde) bleibt
  zurückgestellt.  Keine Migration, keine Einstellung; wirksam nach einem Neustart von RASTATIME-WORKER
  (§23.161, d99c7a80).

- **Analytics → Listen Again: Hörzahlen des Nachhör-Players RASTAREWIND (Vertrag Revision e, 2026-12-10)** -
  Neue Seite unter Analytics mit eigenem Schalter unter Settings → Local Machine → Catch-up Export →
  „Statistics“ („Fetch the listening figures“, anfangs aus; der Menüeintrag erscheint nur mit Schalter).
  Der Export holt `outbox/stats.json` von RASTAREWIND am Ende der Sitzung des Datenauszugs (`-get` mit
  Minus, höchstens alle 15 Minuten, praktisch stündlich - keine eigene Verbindung), prüft Format, Version
  und Tage und ersetzt die Tage der Datei in den neuen Tabellen `cc_rewind_stats_day` /
  `cc_rewind_stats_episode` (Migration 0094); ältere Tage bleiben, so wächst die Geschichte über die
  30 Tage der Datei hinaus.  Die Seite zeigt je Zeitraum (7/30/90/365 Tage, alle) Wiedergaben,
  ausgelieferte Stunden, Anteil Handy/Tablet, Hörende je Tag als Durchschnitt und stärksten Tag (nie als
  Summe über Tage), ein Diagramm je Tag, die Sendungen nach Wiedergaben, die 20 meistgehörten Episoden, den
  Abstand zur Ausstrahlung, die Wiedergaben nach Tagesstunde und eine Tagestabelle, dazu das Alter der
  Zahlen und den Hinweis „ausgeliefert, nicht gehört“.  Eine fehlende oder ungültige Datei und ein
  Datenbankfehler halten nie eine Stunde oder den Auszug auf (Statuszeile in Orange).  Rollen wie Listener
  Stats.  Wirksam nach Migration 0094, einem Neustart von RASTATIME-WORKER und Apache (Übersetzungen)
  (§23.160, 71e277fb).

- **Nachhör-Export: Bilder von Sendungen und Tracks (RASTAREWIND-Vertrag Revision d, 2026-12-10)** - Unter
  Settings → Local Machine → Catch-up Export gibt es zwei Kästchen, beide anfangs aus: „Send show pictures
  and the station logo“ und „Send track covers“.  Eingeschaltet lädt der Export die Bilder, die der
  Datenauszug nennt, direkt vor dem Auszug in den Ordner `images/` auf dem Server - jedes nach der SHA-256
  seines Inhalts benannt, nur JPEG/PNG/WebP bis 2 MB, das Cover in der 512-Pixel-Version; im Auszug stehen
  `station.image`, `shows[].image` und `history[].image`.  Ein Bild geht einmal hinaus (die Namen auf dem
  Server stehen in `config\rewind\images_delivered.json`), erneut nur, wenn es sich geändert hat, nach einer
  Pause zurückkommt oder bei einem neuen Ziel.  Ein Bildproblem hält nie eine Stunde oder den Auszug auf;
  die Statuszeile meldet es in Orange.  Keine Migration, keine neue Abhängigkeit; wirksam nach einem
  Neustart von RASTATIME-WORKER.  Einschalten erst, wenn RASTAREWIND meldet, dass sein Empfang Bilder
  annimmt; über die Cover entscheidet die Station (Rechte).  Gemessen bei 7 Tagen: 32 Sendungsbilder +
  Logo 6,6 MB, 902 Cover 142 MB bei der ersten Lieferung (§23.159, caf76ad0).

### Fixed

- **Französische Oberfläche: „Show“ als Verb gelesen (2026-12-15)** - Derselbe Fehler wie im Spanischen:
  fünf alte Einträge des französischen Katalogs übersetzten „Show“ (die Sendung) als „afficher“/„montrer“
  (anzeigen).  Menüpunkt „Show Listener Stats“: „Afficher les statistiques des auditeurs“ → „Statistiques
  d'auditeurs par émission“; Feld „Show Logo:“ der Sendung: „Montrer le logo :“ → „Logo de l'émission :“;
  Live-Einstellungen „Show Source Host/Port/Mount:“: „Afficher l'hôte / le port / le point de montage de la
  source :“ → „Hôte source / Port source / Point de montage de l'émission :“.  Die übrigen „Afficher“ sind
  echte Verben und bleiben.  Französisches Handbuch angepasst.  Wirksam nach einem Neustart von
  RASTATIME-APACHE (ffb88174).
- **Spanische Oberfläche: „Mostrar“ und „Streamer“ (2026-12-15)** - Drei alte Einträge des spanischen
  Katalogs lasen „Show“ als Verb („anzeigen“) oder übersetzten falsch: „Show“ (die Sendung im Kalender)
  hieß „Mostrar“, jetzt „Programa“; der Menüpunkt „Show Listener Stats“ (Hörerstatistik je Sendung) hieß
  „Mostrar las estadísticas de los oyentes“, jetzt „Estadísticas de oyentes por programa“; der Menüpunkt
  „Streams“ hieß „Streamer“, jetzt „Streams“.  Die übrigen „Mostrar“ sind echte Verben und bleiben.
  Spanisches Handbuch angepasst.  Wirksam nach einem Neustart von RASTATIME-APACHE (28c20f52).
- **Französische und spanische Oberfläche vollständig (2026-12-15)** - Dieselbe Lücke wie im Deutschen:
  rund 640 Texte je Sprache waren englisch.  Texte, für die es eine alte Upstream-Übersetzung genau dieses
  Wortlauts gab (Französisch 191, Spanisch 172), sind geprüft und korrigiert übernommen, der Rest ist
  maschinell gestützt übersetzt (Französisch mit „vous“, Spanisch mit „usted“, Begriffe wie im Katalog).
  Dazu Korrekturen bestehender Einträge, die mit den neuen Texten kollidierten: „Types de flux“ →
  „Types de piste“, „Unirse“/„Desaparecer“ → „Fundido de entrada/salida“, „Señal de entrada/salida“ →
  „Punto de entrada/salida“.  Im spanischen Katalog fehlte eine Leerzeile zwischen zwei Einträgen; das
  Prüfwerkzeug liest so etwas jetzt richtig.  Handbuch: Kapitel I18N in allen vier Sprachen berichtigt
  (alle Sprachen vollständig, richtiger Compiler `po2mo.py`, neue Sprachdateien erst nach einem Neustart
  von RASTATIME-APACHE), französisches und spanisches Handbuch nennen die Beschriftungen wie die
  Oberfläche.  Keine Migration; wirksam nach einem Neustart von RASTATIME-APACHE (§23.165, 5669e791).
- **Deutsche Oberfläche vollständig (2026-12-15)** - Unter deutscher Oberflächensprache waren rund 640
  Texte englisch oder falsch übersetzt, unter anderem Smart-Block-Optionen und -Vorschau, die Seiten unter
  Widgets, Auto-DJ, Backup, Sendungsvorlagen, Playout-Verlauf, Podcasts, Benutzer und Track-Typen; dazu
  99 Texte aus JavaScript in jeder Sprache.  Ursache seit dem Upstream-Import: Das Extrahieren übersah
  alle Vorlagen (`.phtml`), und dem JavaScript-Wörterbuch fehlten Einträge.  Der deutsche Katalog hat jetzt
  jeden Text (Sie-Form, Begriffe nach Rückmeldung aus dem Betrieb, etwa „Sendungen Hörerstatistiken“,
  „Darstellung“, „Sendung bearbeiten“, „Musikwünsche“); Sätze um ein Eingabefeld sind ein Text, damit die
  deutsche Wortstellung passt.  Neues Prüfwerkzeug `frontend/legacy/scripts/i18n_check.py` und Test, die
  jede Lücke melden; das deutsche Handbuch nennt die Beschriftungen jetzt wie die Oberfläche.  Französisch
  und Spanisch folgten am selben Tag (§23.165).  Keine Migration; die neuen Übersetzungen erscheinen nach einem
  Neustart von RASTATIME-APACHE (§23.164, 21680e9e).
- **Nachhör-Export: Zeit des Datenauszugs in der Statuszeile (2026-12-13)** - Die Zeile unter „Enable“
  zeigte als „Data extract sent“ den Start des Laufs, etwa „Last hour delivered: … 10-00 (11:04) … Data
  extract sent 11:01“ - als wäre der Auszug vor der Stunde hinausgegangen.  Die Reihenfolge stimmte (laut
  Log Stunde 11:04:15, Auszug danach), nur die gespeicherte Zeit nicht.  Jetzt steht dort, wann der Auszug
  auf dem Server ist; der stündliche Auszug zählt ab da.  Bei der Prüfung von A2.27 für RASTAREWIND
  gemessen: eine Stunde ist 3,8 bis 5,7 Minuten nach ihrem Ende auf dem Server (Median 4,2, 105 Stunden) -
  der Lauf beginnt etwa zwei Minuten nach Stundenende, die Übertragung von rund 86 MB bei 192 kbps dauert
  etwa zwei weitere.  Handbuch (×4) und A2.27 sagen jetzt „etwa fünf Minuten“ statt „etwa zwei“.  Keine
  Migration; wirksam nach einem Neustart von RASTATIME-WORKER (§23.162, 0bf9f82f).
- **Track-Editor: Speichern unter deutscher Oberfläche (2026-12-14)** - Mit deutscher (auch französischer
  oder spanischer) Oberflächensprache scheiterte jedes Speichern im Track-Editor mit „Die Metadaten konnten
  nicht gespeichert werden.“ (HTTP 500), ebenso der Library-Knopf „Cue Points“.  PHP schrieb die Cue-Punkte
  mit Dezimalkomma (`00:00:00,000000`), und PostgreSQL lehnte den Wert ab.  Seit 2026-09-30 so; aufgefallen
  beim Ändern der Cue-Punkte eines Titels.  Die Cue-Punkte werden jetzt immer mit Punkt geschrieben, und die
  Zahlenformatierung auf dem Server bleibt in jeder Oberflächensprache beim Punkt - damit hat auch der
  Füllbalken der Speicherplatz-Anzeige wieder eine Breite.  Sofort wirksam, keine Migration, kein Neustart
  (§23.163, 9f99ee84).

## [1.17.1] - 2026-12-10

### Fixed

- **Kalender: unverändertes Speichern zählte als neues Startdatum (B2, 2026-12-10)** - Liegt die erste Folge
  einer Sendung zurück, füllt „Edit Show“ die nächste Folge als Startdatum ein; das Speichern verglich aber
  mit dem gespeicherten ersten Datum.  Bei 2-/3-/4-wöchigen und monatlichen Sendungen wurden deshalb bei
  jedem Speichern alle künftigen Folgen gelöscht und neu angelegt (eingeplante Inhalte weg), bei
  wöchentlichen die Zeilen vor der nächsten Folge (einmalige Folgen der Sendung, gelöschte Folgen).
  Außerdem nahm der Dialog Datum UND Uhrzeit irgendeiner nächsten Folge - auch einer einmaligen oder
  verschobenen -, deren Uhrzeit beim Speichern zur Serienzeit wurde (eine Sendung ließ sich deshalb
  unverändert gar nicht speichern).  Jetzt füllt der Dialog die nächste Folge der Serie zur Serienzeit ein,
  und das Speichern vergleicht auch mit diesem Wert: Unverändert heißt kein neues Startdatum, die Folgen
  werden an Ort und Stelle aktualisiert.  Ein bewusst verschobenes Startdatum wirkt wie bisher (§23.158, 1f6051bc).
  **A2.33 abgenommen 2026-12-10** (Operator).

- **Kalender: monatliche Sendungen nach Wochentag legten bei jedem Speichern alle Folgen neu an (Befund
  2026-12-10)** - Beim Bearbeiten speichert der Legacy-Code monatliche Wiederholungen ohne Wochentag
  (`cc_show_days.day = NULL`, aus LibreTime); beim nächsten Speichern verglich `delegateInstanceCleanup()`
  den Wochentag aus dem Formular mit NULL, sah „Tag entfernt“ und löschte alle künftigen Folgen, die dann
  neu angelegt wurden - gelöschte Folgen kamen zurück (auch über anderen Sendungen), eingeplante Inhalte
  gingen verloren; der Fix vom selben Tag (§23.156) deckte diesen Weg nicht ab.  Seit 2026-12-10 vergleicht
  der Code den Wochentag bei monatlichen Wiederholungen nicht mehr (wie schon bei „monatlich nach Datum“;
  die Tage-Kästchen sind dort ausgeblendet): Speichern ohne neues Startdatum aktualisiert die Folgen an Ort
  und Stelle.  Als Netz merkt sich auch dieser Weg die gelöschten Folgen, und die Formularprüfung meldet
  ihn (Sendungstag ohne Wochentag).  Betroffen waren 108 laufende Sendungen; 163 von 223 Speichervorgängen
  seit 2026-10-24 hatten Folgen neu angelegt.  Kein gelöschter Termin aus den Backups 11.11.-09.12. ist
  live, der Kalender hat keine Überlappung.  B2 (am selben Tag erledigt, §23.158): Liegt die erste Folge
  zurück, füllt der Dialog die nächste Folge als Startdatum ein, und Speichern zählte bei
  2-/3-/4-wöchig/monatlich als neues Startdatum.  **A2.32 abgenommen 2026-12-10** (Operator)
  (§23.157, b3d8d6ca).

- **Kalender: gelöschte Episode kam beim Bearbeiten über einer anderen Sendung zurück (Befund 2026-12-10)** -
  Eine 14-tägige Sendung, deren Episode am 24.12. für eine Sondersendung gelöscht war, bekam ein neues
  Startdatum.  Die Prüfung übersprang den 24.12. („eigene Episode gelöscht, also keine Überlappung“),
  das Speichern löschte aber bei geändertem Startdatum einer 2-/3-/4-wöchigen oder monatlichen Sendung
  alle künftigen Episoden und legte sie neu an - die gelöschte Episode kam zurück und überlappte die
  Sondersendung.  Geerbt aus LibreTime (CC-2351 gegen die Abkürzung in `checkOverlappingShows`).  Jetzt:
  eine Änderung, die alle Episoden neu anlegt (neues Startdatum bei 2-/3-/4-wöchig/monatlich, andere
  Wiederholungsart, Wiederholung ein/aus), prüft jeden Termin und wird mit „Cannot schedule overlapping
  shows“ abgelehnt (Wunsch des Operators); einzeln gelöschte Episoden werden nach dem Speichern am selben
  Tag wieder gelöscht und kommen auch in einem freien Sendeplatz nicht zurück; die Meldung nennt in einer
  zweiten Zeile Datum, Zeiten und die Sendung im Weg.  Die Episode am 24.12. ist wieder gelöscht, im
  künftigen Kalender gibt es keine Überlappung, sonst kam keine gelöschte Episode zurück (Abgleich mit
  dem Backup vom 09.12. 03:30).  Wirkt sofort (PHP), die Übersetzung der zweiten Zeile nach dem nächsten
  Apache-Neustart (§23.156, 8e395870).  **A2.31 abgenommen 2026-12-10** (Operator).  Nachtrag zum Auslöser:
  Der Dialog füllt bei einer Sendung, deren erste Folge vorbei ist, die nächste Folge als Startdatum ein -
  das Speichern zählte deshalb auch ohne Änderung als „neues Startdatum“.  Am selben Tag behoben: monatliche
  Sendungen nach Wochentag bauten bei jedem Speichern alle Folgen neu auf, auf einem Weg, den dieser Fix
  nicht abdeckte (§23.157), und unverändertes Speichern zählte als neues Startdatum (§23.158).

## [1.17.0] - 2026-12-09

### Added

- **Deaktivierte Tracks in der Library ausgegraut (2026-12-09)** - Tracks mit *Track disabled* erscheinen
  in den Track-Tabellen (Library-Seite / Dashboard, Kalender-Dialog Schedule Tracks) blass, die Checkbox
  bleibt voll sichtbar und eine ausgewählte Zeile behält ihre Farbe.  Die Spalte *Disabled* nennt den
  Grund: *Yes (expired)*, *Yes (not yet enabled)* oder *Yes (by hand)*.  Bisher sah man den Zustand nur
  mit der ausgeblendeten Spalte.  Wirkt sofort (JS/CSS) (§23.155, e3d9dbb3).  Abnahme A2.30 am
  2026-12-09 bestanden.

### Security

- **Passwortregeln für Benutzerkonten (2026-12-09)** - Bisher galt nur „nicht leer“.  Jedes neu gesetzte
  Passwort (Settings → Users, My Profile, Zurücksetzen-Link, `users.csv`) braucht jetzt mindestens 12
  Zeichen (Settings → General → *Minimum Password Length*, 8-64), höchstens 72 Byte, ist keines der
  19.640 häufigsten Passwörter (Liste aus Django, BSD) und auch keines mit nur angehängten Ziffern oder
  Zeichen, enthält weder Login noch Vor-/Nachname noch E-Mail-Namen und hat mindestens 5 verschiedene
  Zeichen, keine Folge, keine Wiederholung.  Keine Zeichenart-Regeln, Leerzeichen erlaubt
  (Passphrasen).  Die 72-Byte-Grenze behebt nebenbei, dass PHP längere bcrypt-Passwörter still
  abschnitt, während die API sie ablehnte.  Bestehende Passwörter bleiben gültig (auch für DJ-Software);
  `createsuperuser` verlangt ebenfalls 12 Zeichen.  Neue Übersetzungen nach dem Apache-Neustart
  (§23.155, e3d9dbb3).  Das Feld in Settings → General zeigt die Erklärung als Tooltip-Symbol wie seine
  Nachbarn (fd60543f).  Abnahme A2.30 am 2026-12-09 bestanden.

### Changed

- **Vertrag RASTAREWIND: 192 kbps statt 128 kbps (2026-12-09)** - Die 24/7-Aufnahme läuft seit
  2026-12-06 22:35 gewollt mit MP3 192 kbps; der Vertrag `docs/integration/RASTAREWIND_EXPORT.md` nannte
  noch 128 kbps und 58 MB pro Stunde.  Entwurfsrevision c: aktuelle Einstellung 192 kbps, Mengen dafür
  (86 MB pro Stunde, 2,1 GB pro Tag, Fenster 7 Tage ≈ 17 GB, 30 Tage ≈ 64 GB, 60 Tage ≈ 127 GB), Größe des
  Datenauszugs mit vollem 7-Tage-Fenster gemessen (≈ 1 MB, wächst mit dem Fenster), und die Stunde einer
  Format-/Bitratenänderung hat zwei Teile.  Nur Doku, der Export selbst ist unverändert (18bbc1e5).

### Fixed

- **Catch-up Export: „Create key pair“ scheiterte im Webserver (2026-12-08)** - Der Knopf unter Settings →
  Local Machine → Catch-up Export meldete „ssh-keygen could not create the key pair (OpenSSH client
  installed?)“, obwohl der OpenSSH-Client da ist.  Ursache: Apache (mod_fcgid) startet php-cgi mit nur
  sieben Umgebungsvariablen, ohne `PROGRAMDATA`; Windows-OpenSSH liest dort seine Konfiguration und
  beendet sich ohne diese Variable stumm mit Code 255.  Die Proben zu P2 liefen mit voller Umgebung und
  sahen das nicht.  Jetzt bekommen ssh-keygen und icacls eine eigene Umgebung aus den Windows-Variablen
  des Prozesses (nie Werte der Anfrage), `PROGRAMDATA` und `SystemRoot` notfalls ergänzt.  Dazu meldet
  das Legacy-Log beim ersten Schlüsselpaar keinen ERR mehr für das Löschen eines alten Schlüssels, den es
  noch nicht gibt.  RASTATIME-WORKER (sftp, ssh-keyscan) läuft mit der vollen Dienst-Umgebung und war
  nicht betroffen.  Wirkt sofort (PHP) (d276794f).

## [1.16.1] - 2026-12-08

### Fixed

- **Datenbank voll durch Library-Cover (Befund 2026-12-07, Go des Operators für die Pakete 1-3 am
  2026-12-08)** - `legacy.log` zeigte 4.152 Zeilen „die verbleibenden Verbindungen sind für Rollen mit
  dem SUPERUSER-Attribut reserviert“ (15.11., 22.11., 02.12.).  Ursache: eine Library-Seite mit bis zu
  2000 Zeilen lud jedes Cover einzeln über `/library/artwork` (bis 136 pro Sekunde), jede Anfrage startete
  die ganze Legacy-Anwendung und hielt zwei Datenbankverbindungen (Session + Propel); dazu ließ PLAYOUT
  19-31 Verbindungen kurzlebiger Threads offen.  In diesen Fenstern wären auch DJ-Logins und API-Aufrufe
  gescheitert.  (1) Die Library-Tabelle holt Cover jetzt über einen signierten Link `cover.php?...`, den
  der Server ohne Anwendung, Session und Datenbank beantwortet (HMAC aus `general.secret_key`, Pfad nur
  unterhalb des Speicherorts, nie eine 4xx-Antwort wegen des Firewall-Wächters, sonst das No-Cover-Bild);
  ein solcher Link zeigt dieses eine Cover auch ohne Anmeldung.  (2) Apache startet höchstens 25 php-cgi
  (`FcgidMaxProcessesPerClass 25`, 50 Verbindungen), der Rest bleibt PLAYOUT, API, Worker und Analyzer.
  (3) Jeder PLAYOUT-Thread schließt am Ende seine eigene Datenbankverbindung (`db_threads.py`; Probe gegen
  PostgreSQL: 5 von 5 Verbindungen blieben offen, jetzt 0).  Braucht einen Apache-Neustart (httpd.conf)
  und einen PLAYOUT-Neustart in einem ruhigen Fenster.  Nicht gemacht: `max_connections` 200 (Defer),
  `idle_session_timeout` (No-Go), eine gemeinsame Verbindung für Zend_Db und Propel (Defer),
  `application_name` je Dienst (Idee) - siehe BACKLOG.  ARCHITECTURE 0.186 (§23.154), INSTALL_APACHE,
  Manual LIBRARY x4, TEST_PLAN A2.29 (568d2b3c).  Nachtrag beim Rollout: der Feed lädt `CoverUrl.php` per
  `require_once`, weil die installierte Composer-Classmap neue Klassen erst nach `composer dump-autoload`
  kennt (10b7c377).  Live seit 2026-12-08 (Apache 12:17, PLAYOUT 12:18): 5-8 statt 14-33 Verbindungen,
  über die Sendungsgrenze 13:15 konstant.

### Security

- **Legacy-PHP-Pakete aktualisiert (2026-12-08, Go des Operators)** - Dependabot meldete
  `symfony/config` (XXE in `XmlUtils::parse()`), `composer audit` zusätzlich `symfony/yaml` (lange
  Parse-Zeiten), `symfony/filesystem` (Pfad verlässt den Basisordner) und `phpseclib` (Rechenlast beim
  Einlesen verschlüsselter Schlüssel).  Keine der vier Stellen war für Angreifer erreichbar (XmlUtils nur
  in den Tests, YAML nur die eigene `rastatime.conf`, Path und Schlüssel-Parser ungenutzt).  Jetzt
  symfony/config 5.4.56, symfony/yaml 5.4.57, symfony/filesystem 6.4.50, phpseclib 3.0.59;
  `composer audit` sauber (1b1ffcaf).  Ausgerollt ohne Ausfall: `vendor/` neu und vollständig als
  Dist-Pakete in einem ignorierten Ordner unter dem Checkout aufgebaut, dort mit App-Start und
  Library-Feed geprüft, dann per Umbenennen getauscht (4 ms Lücke).  Die alten Git-Checkouts in
  `vendor/` sind damit weg; COMPONENTS.md beschreibt den neuen Ablauf.

## [1.16.0] - 2026-12-07

### Added

- **Nachhör-Export an RASTAREWIND (2026-12-06, Go des Operators für P2)** - der Nachhör-Player
  RASTAREWIND (eigenes Projekt auf einem eigenen Server) bekommt jetzt jede fertige Stunde der 24/7-Aufnahme
  per SFTP: Audiodatei, je Audiodatei eine Meta-Datei (Größe, SHA-256, Beginn, Ende), die Cue-Datei ohne
  Stream-Adressen und Line-In-Namen, dazu einen Datenauszug `rastatime-export.json` (Sender, Sendungen,
  Episoden, Sendeverlauf des Fensters, nur öffentliche Felder).  Jede Datei kommt als `.part` und wird
  umbenannt; auf dem Server wird nie gelöscht.  Neue Sektion Settings → Local Machine → „Catch-up Export
  (RASTAREWIND)“: SFTP-Server, Port, Benutzer, Eingangsordner, Host-Key-Fingerabdruck (gepinnt), Zeitfenster
  „heute + N Tage“ (1-60, Standard 7 - auf Wunsch des Operators einstellbar, z. B. 30), Upload-Grenze,
  Schlüsselpaar per Knopf (der öffentliche Schlüssel wird angezeigt, der private nie) und eine Statuszeile;
  Hinweis, wenn „Delete after (days)“ kürzer als das Fenster ist.  Läuft jede Minute in einem eigenen Thread
  von RASTATIME-WORKER; ein Ledger (Tabelle `cc_rewind_upload`) sorgt dafür, dass jede Stunde einmal
  ankommt.  Mit „Delete the original after the copy“ bleibt eine 24/7-Stunde stehen, bis RASTAREWIND sie
  hat.  Vertrag `docs/integration/RASTAREWIND_EXPORT.md` angepasst (Fenster einstellbar, Stunden ohne
  Cue-Datei).  Braucht die Migration 0092, einen Neustart von RASTATIME-WORKER (lädt auch den Zeitzonen-Fix
  §23.152) und von Apache (Übersetzungen).  ARCHITECTURE 0.184 (§23.151), Manual RECORD_PER_HOUR x4 und
  LOCAL_MACHINE x4, TEST_PLAN A2.27 (912ea48e).

- **24/7-Stunden kopieren, Original nach geprüfter Kopie löschen (2026-12-06, Go des Operators für P1)** -
  „Copy finished recordings to“ gab es nur für Sendungsaufnahmen.  Jetzt hat die 24/7-Aufnahme ein eigenes
  Feld „Copy finished hours to“: jede fertige Stunde (Audio samt Cue-Datei, erst nach dem Stundenende) wird
  einmal in ihren Tagesordner im Zielordner kopiert, durch dieselbe Windows-Aufgabe RASTATIME-RecordingCopy.
  Jede Kopie (auch die der Sendungsaufnahmen) wird jetzt zurückgelesen und per SHA-256 mit dem Original
  verglichen, bevor sie ihren Namen bekommt.  Neu für beide: „Delete the original after the copy“
  (Standard aus) entfernt das Original aus dem Aufnahmeordner, wenn die Kopie geprüft ist, die Datei sich
  seither nicht geändert hat, das Ende mindestens zehn Minuten her ist und - bei Sendungsaufnahmen mit
  „Copy Show Recordings into Library“ - die Kopie in der Bibliothek existiert.  Vorher kopierte Dateien
  haben keine Prüfsumme und werden nie gelöscht; am Ziel wird nie etwas gelöscht.  Aufnahmen sind nicht im
  Backup: mit Löschen bleibt nur die Kopie.  Kein Neustart nötig (PHP sofort, die Aufgabe startet das
  Kommando alle zwei Minuten neu).  ARCHITECTURE 0.182 (§23.150), Manual LOCAL_MACHINE x4, RECORD_PER_SHOW
  x4 und RECORD_PER_HOUR x4, TEST_PLAN A2.26 (40a7ac3c).

- **Abschnitte (Kapitel) beim Archivieren auf cba.media, Hosts archivieren selbst (2026-12-06, Go des
  Operators für Option B)** - cba.media nimmt beim Upload Abschnitte entgegen (Musik / Wort mit Zeit,
  Lizenz, Titel, Urheber), zeigt sie als Kapitel und kann die geschützte Musik aus Download und
  Podcast-Feed schneiden; RASTATIME schickte bisher keine.  Jetzt hat Online archivieren den Block
  „Sections": ein Player der Aufnahme, je Abschnitt Beginn / Ende (mit „Position übernehmen“), Art,
  Lizenz, Titel, Urheber, Beschreibung; „Fill from the broadcast log“ füllt die Liste aus dem
  Sendeverlauf (jeder Musiktitel mit Titel und Urheber, Lücken ab 20 s als Wort unter der Lizenz der
  Sendung; Live, Line-In, Webstreams und Sendungsdateien bekommen bewusst keinen Abschnitt).  Gespeicherte
  Abschnitte gehen mit dem Upload der Aufnahme mit, sonst die des Sendeverlaufs, wenn die Sendung „Sections
  from the broadcast log“ eingeschaltet hat (auch beim automatischen Archivieren); Kästchen „Remove
  copyrighted music from download and podcast feed“.  Hosts der Sendung archivieren jetzt selbst (die
  Aufnahme oder eine eigene Datei der Bibliothek) und dürfen Abschnitte bearbeiten.  Braucht die Migration
  0091 sowie einen Neustart von RASTATIME-API und RASTATIME-WORKER.  ARCHITECTURE 0.181 (§23.149), Manual
  ARCHIVING x4 und USERS_AND_ROLES x4, TEST_PLAN A2.25 (76a76845).

### Changed

- **Abschnitte und Sendeverlauf bleiben synchron (2026-12-06, Go des Operators für P3 B)** - Bisher
  kopierte „Fill from the broadcast log“ die Musiktitel einmal in eine eigene Abschnittsliste; danach liefen
  Kopie und Sendeverlauf auseinander.  Jetzt SIND die Musik-Abschnitte im Dialog „Archive Online“ die
  Einträge des Sendeverlaufs: Zeiten, Titel und Interpret kommen aus dem Sendeverlauf, Änderungen im Dialog
  werden dorthin zurückgeschrieben, und Änderungen im Sendeverlauf erscheinen im Dialog.  Zeiten lassen sich
  bei Einträgen der eigenen Episode ändern, Titel und Interpret nur bei von Hand erfassten Einträgen (Texte
  einer Library-Datei werden in der Library geändert).  ✕ macht aus einem Musiktitel „kein Kapitel“ - der
  Eintrag bleibt im Sendeverlauf, „Make it a chapter again“ nimmt das zurück.  Ein neuer Abschnitt vom
  Typ Musik wird beim Speichern ein neuer Eintrag im Sendeverlauf.  Wortabschnitte, Lizenz und
  Beschreibung bleiben beim Abschnitt.  „Record Start“ ist in allen Zeiten berücksichtigt.  Hat jemand
  den Sendeverlauf inzwischen geändert, verweigert Save und bittet, den Dialog neu zu öffnen.  Rechte
  unverändert; nach dem Upload
  erreicht keine Änderung mehr cba.media.  Bei einer Teilaufnahme bleibt es bei freien Abschnitten.
  Einträge, die der Playout-History-Editor neu anlegt, gelten als von Hand erfasst.  Braucht die
  Migration 0093, gleich danach einen Neustart von RASTATIME-API, dann RASTATIME-WORKER und Apache
  (Übersetzungen).  ARCHITECTURE 0.185 (§23.153), Manual ARCHIVING x4, TEST_PLAN A2.28 (23c2cc98).
  Live seit 2026-12-07 10:05 (Migration 0093 + Neustarts), Abnahme A2.28 am 2026-12-07 bestanden.

- **Vertipptes DJ-Passwort: Wiederholung zählt einmal, Firewall-Sperre 1 h statt 24 h (2026-12-06, Go des
  Operators für (c) + (d))** - Am 2026-11-21 schickte der Encoder eines DJs ein falsches Passwort und wählte
  sofort neu (fünf Ablehnungen in rund 2 s, zweimal); PLAYOUT-Bremse und Firewall-Wächter sperrten die
  Adresse, der Wächter für 24 Stunden samt Website.  Jetzt zählt PLAYOUT dasselbe falsche Passwort
  desselben Logins von derselben Adresse innerhalb von 10 min nur einmal (Vergleich über einen HMAC mit
  Zufallsschlüssel je Prozess, nur im Speicher; weder Passwort noch Fingerabdruck im Log); Wiederholungen
  loggen `rejected (bad password, repeated - not counted)` und zählen damit auch im Wächter nicht.
  Verschiedene Passwörter zählen wie bisher.  Der Wächter sperrt wegen DJ-Passwörtern nur noch 1 Stunde
  (`-BadPasswordBlockHours`), Scanner und 4xx bleiben 24 Stunden.  ARCHITECTURE 0.179 (§23.147), Manual
  USERS_AND_ROLES x4, TEST_PLAN A2.23 (ccd6f4a7).

### Fixed

- **Archivierung auf cba.media: Sendezeit in der Zeitzone der Station statt in UTC (2026-12-06)** - Der
  Worker suchte die Zeitzone der Station in einer cc_pref-Zeile `timezone`, die es nicht gibt (die
  Zeitzone steht in rastatime.conf unter `general.timezone`, dort liest sie auch das Legacy-Frontend), und
  nahm darum immer UTC.  Seit der Archivierung (2026-11-03) trug jeder Beitrag Sendedatum und -zeit in
  UTC: im Winter eine Stunde zu früh, im Sommer zwei; bei Sendungen kurz nach Mitternacht wären auch
  Sendetag, Standard-Produktionsdatum und Ersatztitel „<Sendung> <Tag>“ der Vortag gewesen, ebenso Datum
  und Uhrzeit der Link-Mail.  Jetzt liest der Worker `general.timezone`; ein unbekannter Name fällt wie
  bisher auf UTC zurück, jetzt mit Warnung im Log.  Betroffen waren nur die vier Test-Beiträge der
  Abnahme vom 2026-11-03 (je eine Stunde zu früh, kein Tageswechsel); die CBA-API kann bestehende Beiträge
  nicht ändern, die Test-Beiträge bleiben wie sie sind (Operator 2026-12-06).  Wirksam nach einem
  Neustart von RASTATIME-WORKER.  ARCHITECTURE 0.183 (§23.152) (94dc735d).

- **Duplicate eines Smart Blocks übernimmt seine Titel (2026-12-06, Go des Operators)** - Die Kopie eines
  statischen Smart Blocks war leer: Duplicate übernahm Typ, Beschreibung und Kriterien, aber nicht die
  festen Titel.  Jetzt werden die Zeilen unverändert mitkopiert (Datei, Reihenfolge, Cue-Punkte,
  Cliplänge, Fades, Überblendung), bei dynamischen Blöcken die erzeugte Vorschau; die Länge kommt vom
  Original, die ganze Kopie läuft in einer Transaktion.  Auf der Referenzmaschine gibt es derzeit keinen
  statischen Block.  ARCHITECTURE 0.180 (§23.148), Manual LIBRARY x4, TEST_PLAN A2.24 (ef9ddd1c).

## [1.15.0] - 2026-12-03

### Added

- **Dead-Air-Alarm nennt Sendung und DJ (2026-12-03, Go des Operators)** - Der Alarm sagte nur „No audio
  on the broadcast bus for N s.“; wer ihn bekam, musste erst im Kalender nachsehen, wen er anrufen soll.
  Jetzt hängen Alarm und Entwarnung an, was zu Beginn der Stille lief: die Sendung im Kalender mit Zeit
  („Show on air: Name (10:00-11:00).“ bzw. „No show in the calendar.“) und ein verbundener DJ mit dem
  zuletzt angenommenen Login („Show DJ '…' connected.“, Master ebenso).  Aus dem Kalender, nicht aus dem
  Sendeplan: auch eine Episode ohne Inhalt wird genannt.  Schlägt eine Angabe fehl, geht der Alarm ohne
  sie hinaus.  ARCHITECTURE 0.178 (§23.145), Manual SETTINGS x4, TEST_PLAN A2.21 (cebb680f).
- **Webstreams und Line Inputs duplizieren (2026-12-03, Go des Operators)** - Library-Kontextmenü
  „Duplicate Webstream“ / „Duplicate Line Input“: Kopie „Copy of …“ mit allen Einstellungen (Webstream:
  Adresse, Beschreibung, Länge, MIME, Eingangspegel, Puffer; Line Input über die API: Gerät, Kanäle,
  Eingangspegel, Länge, Beschreibung).  Rechte wie „Edit...“.  §23.146, Manual LIBRARY / LINE_IN /
  WEBSTREAMS x4, TEST_PLAN A2.22 (6bdcec37).

### Security

- **Duplizieren von Playlists und Smart Blocks abgesichert (2026-12-03)** - Die beiden Aktionen nahmen
  jede Anfrage jedes angemeldeten Benutzers an (auch per GET, auch von Gästen, die sonst keine Playlists
  anlegen dürfen).  Jetzt nur noch POST und mit den Rechten von „Edit...“ (Admin / PM oder wer das
  Original angelegt hat); ein fehlendes Original gibt 404 statt eines Fehlers, das Kontextmenü zeigt die
  Ablehnung an.  Dazu die deutsche Übersetzung von „Duplicate Playlist“ und die spanische von
  „Duplicate Smartblock“ korrigiert (Partizip statt Aktion).  §23.146 (6bdcec37).

## [1.14.0] - 2026-12-02

### Added

- **Externe Mountpoints in der Hörerstatistik, Relays werden nicht mitgezählt (2026-12-02, Go des
  Operators)** - Die Hörerstatistik kannte nur die eigenen Icecast-Mounts.  Wird der Stream von
  einem Anbieter weiterverteilt, hängen die Hörer dort; am eigenen Mount sah man nur die
  Relay-Verbindungen des Anbieters und Überwachungsgeräte (Messung 2026-12-02: 6 Verbindungen, kein
  einziger Hörer; der Anbieter hatte 9).  Neu unter Analytics → Listener Stats das Feld **External
  Mount Points** (Super Admin / Admin): externe Mountpoints (AzuraCast über die öffentliche
  Now-Playing-API, Icecast über `status-json.xsl`, Shoutcast über `statistics?json=1`, ohne
  Passwort) werden alle zwei Minuten mitgezählt, jeder als eigene Linie, dazu eine Linie **Total**.
  Verbindungen, deren User-Agent einen der eingetragenen Texte enthält (Relays, Überwachungsgeräte),
  zählen am eigenen Mount nicht mehr; das Playout-Log nennt sie.  Statuszeile je externem Mount.
  Keine Migration; Zahlen vor dem 2026-12-02 sind nicht direkt vergleichbar.  ARCHITECTURE 0.177
  (§23.144), Manual ANALYTICS x4, TEST_PLAN A2.20 (bbeda130).

- **Kategorie, Eigenproduktion und Moderierende auch nach dem Ende einer Sendung bearbeiten
  (2026-12-02, Go des Operators)** - Edit Show gibt es im Kalender nur bei Episoden, die noch nicht
  zu Ende sind; eine Einzelsendung oder eine beendete Reihe ließ sich für die Berichte nicht mehr
  korrigieren.  Neu unter Extras: **Category** (Kategorie der Sendung, Vorschläge wie in Edit Show;
  nur Admin / PM).  **People Involved** zeigt über den Gästen der Episode die Werte der Sendung: Own
  production, Host names (dieselben Namens-Chips wie in Edit Show) und Hosts involved.  Diese ändern
  nur Admin / PM, Hosts sehen sie schreibgeschützt; die Gäste bleiben bei Admin / PM / Hosts.  Die
  Werte gehören zur Sendung: eine Änderung gilt für alle Episoden und die Berichte aller Jahre.
  Alle Werte werden vor dem Schreiben geprüft.  Keine Migration.  ARCHITECTURE 0.176 (§23.143),
  Manual CALENDAR x4, TEST_PLAN A2.19 (f359be19).

## [1.13.0] - 2026-12-01

### Added

- **Warnung bei einem immer wieder abgelehnten DJ-Login (2026-12-01, Go des Operators für Variante A)** -
  Jede abgelehnte Harbor-Anmeldung kostet Liquidsoap Speicher, den es nicht zurückgibt (52 KB je Versuch,
  in der Produktion gemessen).  Ein Encoder, der vor oder nach seiner Sendung weiter neu verbindet, blieb
  bisher unbemerkt (2026-11-28: 68 min, +1,4 GB; 2026-11-24: 26 min).  Neue Preflight-Warnung
  `dj_login_rejections`: derselbe Login von derselben Adresse mindestens 15 min lang mit mindestens 100
  Versuchen abgelehnt (keine Pause über 5 min).  Banner und Alarm (E-Mail, Telegram) nennen Quelle und Login,
  nie die Adresse.  Schwellen aus den Logs seit Oktober: kurze Läufe 1-6 min, die beiden schädlichen 26 und
  68 min.  ARCHITECTURE 0.175 (§23.142), Manual STREAMS x4, TEST_PLAN A2.18 (81b0856f).

### Changed

- **Der Sendeplan läuft unter einem DJ standardmäßig weiter (2026-11-30, Go des Operators nach der
  Probezeit)** - Seit 2026-11-19 lief die Funktion hinter dem Probeschalter `RASTATIME_SCHEDULE_UNDER_DJ=1`.
  Die Auswertung am 2026-11-29 fand 11 DJ-Sitzungen (5 Sendungsenden mit verbundenem DJ, 6 Rückgaben
  mitten in der Sendung), jede Rückgabe `in step`, größte Abweichung 0,9 s, keine Klage beim Hören.
  Jetzt ist sie ohne Einstellung an; `RASTATIME_SCHEDULE_UNDER_DJ=0` bleibt als Notschalter für das
  alte Verhalten (Warnung im Playout-Log).  Das gerenderte Sendeskript ist unverändert, der
  PLAYOUT-Neustart startet Liquidsoap nicht neu.  Manual STREAMS ×4, ARCHITECTURE 0.173 (§23.122) (e2f45a34).

### Fixed

- **Geplanter Liquidsoap-Neustart: Start nach langsamem Beenden, kein Neustart unter einem verbundenen DJ
  (2026-11-30, Go des Operators für A + B)** - Am 2026-11-28 um 22:00 war der Sender rund 47 s still.
  Die alte Instanz hing beim Beenden in der Stereo-Tool-Bibliothek, `nssm restart` gab nach 2,85 s mit
  SERVICE_STOP_PENDING auf und startete den Dienst nicht; das Playout wartete dann 30 s auf eine frische
  Instanz plus 5 s Pause.  A: Scheitert `nssm restart` und stoppt der Dienst noch oder ist gestoppt,
  wartet das Playout bis SERVICE_STOPPED (höchstens 20 s) und startet ihn selbst per `nssm start` -
  am 28.11. etwa 8 s statt 47 s; alle anderen Fälle laufen wie bisher.  B: Ein geplanter Neustart
  (Titelgrenze, ruhiger Moment, geänderte Einstellungen, harte Speichergrenze) wartet, solange ein
  Master- oder Show-DJ verbunden ist - seit der Sendeplan unter dem DJ weiterläuft, starten Dateien auch
  unter einem DJ, und am 28.11. war der DJ an der Sendungsgrenze noch verbunden.  Probe: Beenden wie
  nssm dauert 0,3 s ohne / bis 1,6 s mit Stereo Tool, der verbundene DJ ist nicht die Ursache.
  Skript unverändert, wirksam nach einem PLAYOUT-Neustart.  Manual LOCAL_MACHINE ×4, TEST_PLAN A2.17,
  ARCHITECTURE 0.174 (§23.141) (535d751a).

## [1.12.0] - 2026-11-28

### Changed

- **Cue-Punkte auf Sendepegel: lange Aus- und Einblendungen lösen keinen Dead-Air-Alarm mehr aus
  (2026-11-28, Go des Operators: C-a mit −50 dB, Cue-In eingeschlossen, alle Track Types mit Cue-Analyse)** -
  Die Stille-Erkennung (−60 dB Spitze) ließ lange Fade-outs im Titel, die der Melder (−50 dB RMS, 8 s) schon
  als Stille zählt: sieben kurze Alarme zwischen 18. und 28.11., jeweils von Hand nachgezogen.  Jetzt misst
  derselbe ffmpeg-Durchlauf auch den RMS-Pegel je 100 ms; mit dem Pegel, den der Playout dem Titel gibt
  (fester Pegel des Track Types, R128 oder ReplayGain), endet ein Ausklang, der länger als 4 s unter −50 dB
  liegt, 1 s nach seiner letzten lauteren Stelle, und eine langsame Einblendung beginnt 0,5 s vor ihrer
  ersten.  Mehr als 30 s am Ende bzw. 15 s am Anfang bleiben stehen und werden gemeldet.  Gilt für den
  Library-Knopf „Cue Points“, den Bestandslauf `cue_redetect_all.php` (behält von Hand gesetzte Cue-Punkte,
  Kennzeichen `manual`), neue Importe im Analyzer und heruntergeladene Podcast-Episoden.  PHP- und
  Python-Fassung prüfen dieselben Testfälle.  Manual LIBRARY + SETTINGS ×4, ARCHITECTURE 0.172 (§23.140),
  TEST_PLAN A2.16 (3a8f0bc5).  Für neue Importe braucht es einen Neustart von ANALYZER und API.

- **Re-read Tags lässt das Country stehen, wenn die Datei kein COUNTRY-Tag hat (2026-11-24,
  Operator-Entscheidung Variante B)** - bisher leerte ein fehlendes Tag das Feld; das hätte die
  in RASTATIME gesetzten und die recherchierten Länder bei jedem Re-read gelöscht.  Ein
  vorhandenes COUNTRY-Tag gilt weiterhin.  Manual LIBRARY ×4, ARCHITECTURE 0.167 (b5816d18).

### Fixed

- **Settings → Auto DJ und General speichern nur noch vollständig geladene Seiten (2026-11-28,
  Go des Operators: A + B)** - Ein Klick auf Save, solange die Seite noch lud oder nachdem ihr
  Laden abgebrochen war, schickte nur die bis dahin eingelesenen Felder, und die Auto-DJ-Seite
  schrieb für jedes fehlende Feld den Standardwert.  So war die Puffer-Playlist seit 2026-11-16
  leer (Dead Air 2026-11-27 15:59 und 17:00).  Jetzt ist `form_complete` das letzte Feld beider
  Formulare; fehlt es, wird nichts gespeichert, ein roter Hinweis erscheint (DE/FR/ES) und
  legacy.log notiert den Fall.  Auto DJ behält bei vollständigem Formular ein trotzdem fehlendes
  Feld (Tab von vor einer Erweiterung) und schreibt bei jedem Speichern eine Zeile mit den
  geänderten Werten ins legacy.log.  Bei General hätte ein halbes Formular die Live-Text-, FTP-
  und Radioplayer-Felder geleert.  B: die Logo-Vorschau der Auto-DJ-Seite kommt über die neue
  Action `preference/auto-dj-logo` statt als ~530-KB-Data-URI mitten im Formular.  Manual
  AUTO_DJ + SETTINGS ×4, ARCHITECTURE 0.171 (§23.139), TEST_PLAN A2.15 (17664d94).
  Die Übersetzung des Hinweises erscheint nach einem Apache-Neustart.  Nachtrag am selben Tag: der
  Browser holte das Logo bei jedem Aufruf neu (Session-Header `Pragma: no-cache` und `Expires: 1981`);
  die Action entfernt sie jetzt, sendet `Last-Modified` und antwortet bei unverändertem Logo mit 304.
- **Liquidsoap stirbt nicht mehr an einem PortAudio-Underflow am Main Output (2026-11-27, Go des
  Operators: A + C)** - Seit September beendete sich Liquidsoap sechsmal mit `Portaudio error in
  write_stream: Output underflowed` (viermal in elf Tagen), jedes Mal 10-15 s ohne Streams,
  Aufnahme und Tascam.  Ursache: der Main Output wird über den MME-Eintrag mit PortAudios
  Standardpuffer von 0,18 s geöffnet; hängen Liquidsoaps eigene Threads länger (gemessen 0,20-0,54
  s), läuft der Puffer leer, und Liquidsoap 2.4 macht aus der PortAudio-Meldung einen tödlichen
  Fehler.  Jetzt rendert der Playout `latency=1.0` an `output.portaudio` (Maschinen-Einstellung
  `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_LATENCY`, `default` = alter Wert).  Probe mit erzwungenen
  GC-Hängern: alter Puffer stirbt bei 0,19 s, 1,0 s übersteht Hänger bis 1,06 s; Öffnen-Probe am
  Tascam mit Stille bestanden.  Der Tascam spielt etwa 0,8 s später (laut Operator egal).  C:
  Issue-Text für Liquidsoap (Underflow loggen statt abbrechen) liegt beim Operator.  Manual
  LOCAL_MACHINE ×4, ARCHITECTURE 0.170 (§23.138), TEST_PLAN A2.14.  Wirksam nach einem
  PLAYOUT-Neustart; live seit 2026-11-27 11:21.  `405197f4`.

- **Dead Air am Ende einer Podcast-Folge - heruntergeladene Folgen bekommen jetzt Cue-Punkte
  (2026-11-26, Go des Operators: A + B)** - Am 2026-11-26 um 11:25 lief 66 s lang Stille: Die
  Wiederholung einer Podcast-Folge endete mit 65 s digitaler Stille, und Cue-Out stand auf der
  vollen Länge.  Der Download (`download_episode`) schrieb die Library-Zeile selbst mit Cue 0 /
  Länge und schickte dem Analyzer nur die Lautheitsmessung - die Cue-Punkt-Erkennung lief für
  heruntergeladene Folgen nie.  **A:** Der Download misst die Cue-Punkte jetzt selbst, bevor die
  Zeile entsteht (`podcasts/cue_points.py`: Filter und Regel des Analyzers, nur wenn der
  Standard-Track-Type des Podcasts „Analyze cue points" hat; ffmpeg-Rückfall `C:/ffmpeg/bin`;
  jeder Fehler lässt Cue 0 / Länge wie bisher; Stille > 30 s am Ende als Warnung im Log).
  **B:** Die vorhandenen Folgen einmal mit dem vorhandenen Werkzeug `cue_redetect_all.php`
  nachgemessen: 197 gemessen, 42 geändert, 39 geschrieben; die drei Folgen mit mehr als 30 s
  Stille am Ende am 2026-11-27 auf Wunsch des Operators ebenfalls mit den gemessenen Werten
  gesetzt.  Manual LIBRARY ×4, ARCHITECTURE 0.169
  (§23.137), TEST_PLAN A2.13.  `40406b7e`.

- **Dead Air nach einem Titel kürzer als die Überblendung (2026-11-26, Go des Operators: A + B)** -
  Am 2026-11-25 um 23:25 lief 39 s lang nichts: Ein Titel mit 3,06 s stand vor einem langen Titel,
  dessen Zeile wegen der 3-s-Überblendung 0,064 s nach ihm begann.  Beide Start-Timer feuerten in
  derselben Sekunde in der falschen Reihenfolge; der kurze Titel stoppte die Engine und warf den
  langen aus der Warteschlange, bis der nächste Abruf des Sendeplans ihn nachholte.  Jetzt kommen
  Titelstarts und Vorab-Einreihungen der Reihe nach dran (Sperre mit 2 s Zeitlimit), Zeilen
  derselben Sekunde starten in Sendeplan-Reihenfolge, ein überholter Start wird übersprungen, und
  eine Einreihung wartet auf die frühere Zeile.  Als Netz holt der Playout eine Datei-Zeile, die
  laut Uhr laufen müsste, sofort nach, wenn ein Titel endet und nichts folgt (vorher bis zu 2 min).
  Probe an einer temporären Liquidsoap-Instanz: alter Code Stille, neuer Code in beiden
  Reihenfolgen ohne Lücke.  Wirksam nach einem PLAYOUT-Neustart (Liquidsoap läuft weiter).
  ARCHITECTURE 0.168 (§23.136), TEST_PLAN A2.12.  `6079879f`.

## [1.11.0] - 2026-11-24

### Added

- **CBA-Link per E-Mail an die Produzenten (2026-11-24, Operator)** - Ist ein Upload zu
  cba.media fertig, schickt der Hintergrunddienst den Link zum neuen Beitrag
  (`https://cba.media/?p=…`) an jeden aktiven Produzenten der Sendung mit E-Mail-Adresse, eine
  E-Mail je Produzent; auch nach „Archive again“, nicht beim Verknüpfen von Hand.  Settings →
  Archiving → „Link by e-mail“: Schalter (anfangs aus), Betreff, Text mit Platzhaltern, Zusatz
  für private Beiträge; Versand über SMTP-Server und Absender von Settings → Alerts.  Archive
  Status zeigt in der Notiz, an wen der Link ging oder warum nicht.  Migration 0090,
  ARCHITECTURE §23.134, Manual ARCHIVING ×4 (e9904db1).
- **Farben je Show-Typ (2026-11-24, Operator)** - Settings → Show Types: Hintergrund- und
  Textfarbe je Typ; die Wahl des Typs unter New/Edit Show füllt die Farben der Sendung
  (weiter änderbar), „Apply colours“ färbt nach Rückfrage alle Sendungen eines Typs um.
  Nebenbei: Vorlagen setzen Kategorie und Show-Typ jetzt wieder ein (wurden gespeichert, aber
  nie zurückgeschrieben).  Migration 0090, ARCHITECTURE §23.135, Manual SETTINGS/CALENDAR ×4 (e9904db1).
- **Programme Minutes nach Namen der Moderierenden (2026-11-24, Operator)** - Analytics →
  Programme Minutes → *Group by* hat zusätzlich **Host name**: die Minuten je Person aus Edit
  Show → What → „Host names“.  Eine Sendung mit mehreren Moderierenden zählt bei jeder Person voll
  (Operator-Entscheidung), die Summenzeile zählt jede Sendung einmal; Hinweis auf Seite und in
  der CSV.  Eine Sendung zählt nur mit ihren eigenen Namen, eine Wiederholungssendung ohne Namen
  steht unter „No host names“.  Manual ANALYTICS ×4, ARCHITECTURE 0.165 (f2df01be).
- **Namen der Moderierenden je Sendung (2026-11-24, Go des Operators: Option B, Templates und
  Export ja, Gäste ins Backlog)** - „Hosts involved“ war eine Zahl je Sendung, darum zählte eine
  Person, die zwei Eigenproduktionen moderiert, unter Analytics → People Involved doppelt.  Edit
  Show → What hat jetzt unter „Own production“ das Feld **Host names**: Namen als Chips, Vorschläge
  aus einem gemeinsamen Personen-Verzeichnis (Migration 0089, `cc_person` + `cc_show_person`).  Mit
  Namen ist „Hosts involved“ deren Anzahl (nur lesbar), ohne Namen gilt die Zahl wie bisher.  People
  Involved zählt jede Person mit Namen einmal im Jahr, egal in wie vielen Sendungen; Spalte „Host
  names“, Kachel „Shows without host names“, Liste „Hosts in several shows“, CSV mit Namen.  Neue
  Seite **People Involved → Host Names** zum Umbenennen, Zusammenführen und Löschen.  Templates
  speichern Namen und Zahl (die Zahl fehlte bisher), Import/Export (Shows) hat die Spalten
  `hosts_involved` und `host_names`.  Manual CALENDAR, ARCHIVING, ANALYTICS, IMPORT_EXPORT ×4,
  ARCHITECTURE 0.164 (§23.133).  Wirksam nach Migration 0089 und Apache-Neustart (Übersetzungen).  `2dac917b`.

## [1.10.0] - 2026-11-24

### Added

- **Import fragt Liquidsoap, ob es eine Datei dekodieren kann (2026-11-24, Go des Operators:
  Variante a, Neuverpacken statt Ablehnen)** - Am 23.11. blieb die Sendung von 19:07 bis 20:00
  stumm: Liquidsoap lehnte die geladene MP3 beim Einreihen ab („Channel_layout.Unsupported“,
  „cannot decode“), die Importprüfung hatte sie durchgelassen, weil das eigenständige ffmpeg sie
  ohne Meldung dekodiert - Liquidsoap bringt ein eigenes, eingebautes FFmpeg mit, das genau diese
  Datei für einen MPEG-Programmstrom hielt.  Jetzt fragt der Analyzer nach der bisherigen Prüfung
  einen kurzlebigen Liquidsoap-Prozess (nicht die Sende-Instanz), ob die Datei als PCM-Stereo
  dekodierbar ist (gleiche Prüfung wie auf Sendung, ~0,5 s je Import).  Wenn nicht, wird sie
  verlustfrei neu verpackt (`ffmpeg -map 0 -c copy`, Ton und Tags unverändert) und erneut geprüft;
  die neu verpackte Kopie kommt in die Bibliothek (`source_md5` behält die Prüfsumme des Uploads für
  die Dublettenprüfung).  Hilft auch das nicht, schlägt der Import mit Grund fehl (Failed Uploads).
  Fehlt Liquidsoap oder antwortet es nicht, geht die Datei ungeprüft durch (Log).  Der Pfad kommt aus
  dem Dienst RASTATIME-LIQUIDSOAP, ein Liquidsoap-Update prüft also sofort mit dem neuen Decoder.
  Bestand: `rastatime-api scan_liquidsoap_decode` (Bericht `logs\liquidsoap-decode-DATUM.csv`,
  `--repair` verpackt betroffene Dateien neu, Original nach `_replaced\remux-DATUM\`, nicht für
  Dateien, die in den nächsten 6 h laufen).  Preflight-Variante als 🟡 im BACKLOG.  Manual LIBRARY
  ×4, ARCHITECTURE 0.163 (§23.132).  Wirksam nach einem ANALYZER-Neustart.  `c88c6718`.
  Nachtrag nach dem ersten Bestands-Scan (25.311 Dateien, 2 nicht dekodierbar): Bei einer MP3 lag
  es am eingebetteten Cover-Bild, das volle Neuverpacken half nicht.  Darum folgt als zweite Stufe
  ein Neuverpacken nur mit dem Ton (Tags bleiben, das Bild verlässt die Datei; das Cover in der
  Bibliothek bleibt, es wird beim Upload separat abgelegt).  `--repair` ersetzt eine
  Bibliotheksdatei nur bei einem klaren „dekodierbar“.  Ergebnis: beide Dateien (25592, 8668) am 2026-11-24 per `--repair` neu verpackt und geprüft, Originale in `_replaced/remux-2026-11-24/`.  `33998965`.

## [1.9.0] - 2026-11-23

### Added

- **Kommentar und Datum je erlaubter Adresse (2026-11-23, Go des Operators: Variante A)** - Die
  Liste unter System Status → Allowed addresses enthielt nur nackte Adressen; nach ein paar Monaten
  weiß niemand mehr, wem eine Adresse gehört, und ein veralteter Eintrag schaltet die Bremsen für
  den nächsten Inhaber dieser Adresse ab.  Jetzt hat jeder Eintrag eine Spalte „Comment" und das
  Datum der Aufnahme („Added").  Kommentar beim Hinzufügen im Feld neben „Add" eintragen oder
  später per Klick ändern (Enter/Save speichert, Escape/Cancel verwirft, leer entfernt ihn);
  „Allow" aus der Sperrliste überschreibt nie einen vorhandenen Kommentar, „Remove" löscht ihn
  mit.  Gespeichert in einem eigenen Einstellungsschlüssel - die Adressliste, `config/allowlist.txt`
  und alle Leser (Web-Login, DJ-Einwahl, Firewall-Wächter) bleiben unverändert.  Einträge von vor
  dem 23.11. haben kein Datum.  Manual USERS_AND_ROLES + SETTINGS ×4, TEST_PLAN A5.6, ARCHITECTURE
  0.162 (§23.131).  Übersetzungen nach einem Apache-Neustart.  `8444305f`.

### Changed

- **Manual: bekannte Einschränkung „Daten in M4A-Dateien“ (2026-11-23, Operator)** - In M4A-Dateien
  stehen Expiry, Enable Date, Country und Media Type in Freeform-Feldern, die andere Tag-Editoren und
  Player nicht immer zeigen oder beim Speichern behalten.  Das betrifft nur M4A-Dateien, die außerhalb
  von RASTATIME bearbeitet und neu importiert werden; die Daten in der Datenbank sind nie betroffen.
  Manual LIBRARY ×4.

### Removed

- **Icecast-Rückfall 2.4.4 entfernt, 2.5.0 liegt jetzt unter `C:\Tools\Icecast` (2026-11-23, Go B
  des Operators)** - Die 30-Tage-Bewährung von Icecast 2.5.0 war sauber (seit 2026-11-02 ohne
  Neustart, keine Fehler im Icecast-Log, keine Verbindungsfehler von Liquidsoap).  Der alte
  2.4.4-Ordner und die beiden alten Konfigurationssicherungen liegen im Papierkorb; 2.5.0 wurde
  von `C:\Tools\Icecast-2.5.0` auf den Standardpfad der Installationsanleitung umbenannt (Dienst,
  `icecast.xml`, Deinstallationseintrag).  Umschaltung 4,2 s, Stream 4 s unterbrochen, Liquidsoap
  verband sich selbst neu.  Betriebsdoku (COMPONENTS, RESTART_ORDER, SERVICE_TOPOLOGY,
  CRASH_RECOVERY, MIGRATION) beschrieb noch 2.4.4 und ist nachgezogen.  `afb545f5`.

## [1.8.0] - 2026-11-22

### Added

- **Automatischer Pegel für Live-DJ-Eingänge (2026-11-21/22, Go des Operators: Schalter an,
  -23 LUFS fest)** - Master Source und Show Source hatten keine Pegelstufe; ein Schul-DJ kam am
  2026-11-17 mit -9 LUFS und Spitzen über 0 dBFS auf den Stream, das Programm mit -16 bis -17,5.
  Jetzt bringt eine langsame automatische Regelung (Liquidsoap `normalize` im LUFS-Modus vor dem
  Umschalter) die DJ-Eingänge auf die -23 LUFS der Bibliothek: laute Passagen in etwa zwei
  Sekunden herunter, leise über etwa zehn hinauf, Stille und stummes Mikrofon werden nicht
  angehoben, Korrektur -24 bis +12 dB.  Schalter unter Settings → Streams → DJ Hand-over „Level
  live DJ inputs" (Standard an), live abschaltbar per `var.set dj_level.enabled = false`.
  Parameter aus drei Offline-Proben; Skript mit Liquidsoap 2.4.6 geprüft.  Wirksam nach einem
  PLAYOUT-Neustart (Liquidsoap startet einmal mit, ~12 s).  Manual STREAMS ×4, ARCHITECTURE
  0.160 (§23.129).  `8baabb85`.

- **Bestands-Scan auf beschädigte und abgeschnittene Dateien (2026-11-21, Go des Operators: nur
  Bericht)** - `rastatime-api scan_damaged_files` dekodiert jede Datei der Bibliothek einmal (wie
  die Import-Prüfung seit heute) und vergleicht die dekodierbare Länge mit dem Ende, das das
  Playout nutzt (Cue-Out, sonst Länge).  Abgeschnittene, nicht dekodierbare, fehlende und zu
  langsame Dateien landen in einem CSV-Bericht (`logs/damaged-files-DATUM.csv`); geändert wird
  nichts, die Entscheidung je Datei bleibt beim Operator.  Etwa 50 min für 25.336 Dateien auf
  einem Kern mit niedriger Priorität, `--resume` nach einer Unterbrechung.  Manual LIBRARY ×4,
  ARCHITECTURE 0.158 (§23.127).  `086f972e`.

- **Kalender-Ansicht als PDF (2026-11-21, Go des Operators: pdfmake im Browser, zwei Stufen,
  Zeit + Sendung, A4 quer, kein Monatsraster)** - Neue Export-Schaltfläche (Symbol Blatt mit Pfeil;
  noch am selben Tag statt der Beschriftung „PDF", Wunsch des Operators) im Kalender links
  von Day / Week / Month mit zwei Layouts: **List** (jede Ansicht; eine Seite pro Tag, Zeit von
  - bis und Sendung mit der Farbe der Sendung) und **Calendar** (Tag und Woche; Zeitraster wie
  im Kalender und im Multi-View-Widget - die Woche mit sieben Tagen auf einer Seite, der Tag in
  vier Spalten zu sechs Stunden, damit auch die vielen kurzen Sendungen unter 10 Minuten eine
  Textzeile bekommen).  Das PDF entsteht im Browser aus den Sendungen, die der Kalender für den
  Zeitraum geladen hat; pdfmake (schon für den PDF-Export der Playout History im Projekt) wird
  erst beim ersten Export geladen.  Live geprüft: Wochen- und Tagesraster, Tagesliste,
  Monatsliste (30 Seiten), Menü im Monat nur mit List, keine Konsolenfehler.  Noch am selben Tag
  (Wunsch des Operators) ein Dialog vor dem Export: beide Layouts mit Querformat / Hochformat
  (das Tagesraster hoch in drei Spalten zu acht Stunden), die Liste zusätzlich mit Tag, Woche
  (um ein Datum, Wochenbeginn aus Settings → General) oder beliebigem Zeitraum (höchstens 92
  Tage); die Liste holt die Sendungen dafür aus dem Kalender-Feed, auch außerhalb der Ansicht.
  Die neuen Texte sind nach dem nächsten Apache-Neustart übersetzt.  Manual CALENDAR ×4, ARCHITECTURE 0.155
  (§23.124).  `c0ce35e8`, Symbol `bf77f8b7`, Dialog `3e245db7`.

- **Import weist beschädigte und abgeschnittene Dateien ab (2026-11-21, Go des Operators:
  ablehnen)** - Zwei Dead-Air-Alarme kamen von Bibliotheksdateien, die lange vor ihrem
  angegebenen Ende aufhören (2026-11-18 eine M4A, 41 s Stille; 2026-11-21 eine abgeschnittene
  MP3, 198 s Stille).  Die Abspielprobe des Analyzers dekodierte zwar jede Datei ganz, wertete
  aber nur den Exit-Code aus - Dekoder-Meldungen sind eine Warnung, eine an einer Frame-Grenze
  abgeschnittene Datei meldet gar nichts.  Jetzt liefert derselbe Dekodier-Lauf die dekodierte
  Länge (`-progress`); fehlen mehr als 2 s und mehr als 1 % der angegebenen Länge, scheitert
  der Import mit dem Grund „The file could not be played: it decodes only 87.9 of its 293.4 s
  (damaged or cut short)" in der Failed-Liste der Upload-Seite, das Original bleibt in
  `organize/`.  Der Timeout der Probe wächst mit der Länge (vorher fest 120 s, danach
  ungeprüft durchgelassen), dekodiert wird nur der Ton.  Stichprobe vor dem Bau: 400
  Bibliotheksdateien, keine mehr als 0,5 s kürzer als angegeben.  Der Bestand wird nicht
  nachgeprüft (eigener BACKLOG-Punkt).  Wirksam nach einem Neustart von RASTATIME-ANALYZER;
  Manual LIBRARY ×4, ARCHITECTURE 0.154 (§23.123).  `94c6b503`.

- **Sendeplan läuft unter dem DJ weiter - Stufe 1, Probeschalter (2026-11-19, Go des
  Operators)** - Bisher stand die Sendeplan-Kette, solange ein DJ auf Sendung war: der Bus
  zieht einen nicht gewählten Arm nicht, der Titel vom Einstieg blieb pausiert in der
  Warteschlange, und PLAYOUT musste beim Ende des DJs mit Versatz neu einsteigen (Befunde
  2026-11-18 10:00 und 11:57).  Mit `RASTATIME_SCHEDULE_UNDER_DJ=1` (Umgebung des Dienstes
  RASTATIME-PLAYOUT, Standard aus) rendert PLAYOUT einen zweiten, stummen Abnehmer ins
  Sendeskript, der die Kette genau so lange zieht, wie ein DJ-Arm den Bus hält (dieselben
  Bedingungen wie die Arme, inklusive früher Login und Sendungsende), und hält Datei-Zeilen
  unter einem DJ nicht mehr zurück: Start, Vorab-Einreihen, sekundengenaues Warten und Stop
  laufen wie ohne DJ, nur unhörbar.  Beim Ende des DJs (er trennt, die Verbindung stockt,
  die Sendung endet, Master Source geht) liegt das Programm sofort an der richtigen Stelle
  an; der Bus wiederholt die Titelangabe des laufenden Stücks.  Resume und die
  Sendungsende-Übergabe vom 2026-11-18 bleiben als Rückfall: bei jeder Rückgabe fragt
  PLAYOUT die Restzeit der Warteschlange ab und vergleicht sie mit der Zeile (Toleranz
  1,5 s); passt sie nicht, greifen die bisherigen Wege.  Webstream- und Line-In-Zeilen
  starten unter einem DJ weiterhin erst beim Ende des DJs (Stufe 2/3 zurückgestellt); eine
  Datei-Zeile vor ihnen wird in der unhörbaren Kette beendet, eine Datei-Zeile nach ihnen
  schließt deren Quelle wie jeder andere Dateistart.  Ohne Schalter ist das Sendeskript
  byte-gleich (gegen das laufende Skript geprüft) und das Verhalten unverändert.
  Nachbildungen: `under_dj_probe.py` (Kern) und `under_dj_real_probe.py` (echter
  Harbor-Eingang, echte Queue-/Crossfade-Kette, gerenderter Bus-Block: Show-DJ über das
  Sendungsende, früher Login, Master-DJ - Restzeit läuft in Echtzeit, Rückgabe innerhalb
  von 0,1 s an der laufenden Stelle); das gerenderte Skript mit Schalter von Liquidsoap
  2.4.6 geprüft (`--check`).  42 neue Tests, Suite 1027 bestanden.  Manual STREAMS ×4,
  ARCHITECTURE 0.153 (§23.122).  Eingeschaltet 2026-11-19 11:58 (PLAYOUT-Neustart,
  Liquidsoap einmal neu gestartet).  Abnahme 2026-11-19 14:15, Teil Sendungsende
  bestanden: ein Test-DJ blieb über das Ende der Testsendung verbunden, die Kette lief
  unter ihm weiter (Folgetitel vorab eingereiht, laufender Titel endete unhörbar an seinem
  Zeilenende), die Prüfung meldete `in step`, nichts wurde ersetzt, das erste Element der
  Folgesendung liegt im 24/7-Mitschnitt bei T+0,1..0,2 s ohne Pegelloch.  Teil Rückgabe
  mitten in der Sendung bestanden 2026-11-19 14:38: Titelwechsel unter dem DJ in der
  unhörbaren Kette, beim Ende des DJs `in step` (125,4 s gegen 125,2 s), nichts
  nachgeschoben, der unter dem DJ gestartete Titel liegt im Mitschnitt an seiner laufenden
  Stelle (100,7 s gegen 100,8 s), kein Pegelloch.  Stufe 1 damit abgenommen; die Probezeit
  mit Schalter läuft weiter.  `e99ac420`.

### Changed

- **Eigenes Symbol für „Duplicate Playlist" / „Duplicate Smartblock" (2026-11-21, Wunsch des
  Operators)** - Der Befehl im Kontextmenü der Bibliothek zeigte den Stift von „Edit...".
  Jetzt zeigt er zwei überlappende Blätter mit einem Plus (neues SVG im Stil der übrigen
  RASTATIME-Menüsymbole).  Das vorhandene Kopier-Symbol kam nicht in Frage, weil es schon
  „Add to Playlist" kennzeichnet.  `a2bc9f6f`.

### Fixed

- **Automatische Füller befüllen bei verknüpften Sendungen nur die eine Episode; ein Task-Zyklus
  zur Zeit (2026-11-21, Go des Operators für B2 + C)** - Ein Einfügen in eine verknüpfte
  Sendung landet in jeder künftigen Episode (für Änderungen des Operators gewollt).  Der
  Auto-DJ-Fill-Pass nahm denselben Weg und schrieb am 2026-11-06 Musik in alle 429 künftigen
  Episoden einer verknüpften Sendung; Autoloading und „Wiederholung von Sendung" hätten dasselbe
  getan.  Jetzt füllen diese drei nur die Episode, an der sie arbeiten
  (`Scheduler::setLinkedExpansion`).  Der Task-Manager hält für die Dauer eines Zyklus eine
  PostgreSQL-Advisory-Sperre, ein zweiter Zyklus daneben wird übersprungen (vorher nur 30 s
  Abstand zwischen den Starts).  Derzeit hat keine verknüpfte Sendung aktive künftige Episoden -
  vorbeugend.  Proben 8/8 und 5/5.  Manual AUTO_DJ ×4, ARCHITECTURE 0.159 (§23.128).  `148105c1`.

- **bulk_import: `--allowed-extensions` ersetzt die Standardliste (2026-11-21, Go des Operators)** -
  Die Option hängte die Angaben an die Standardliste an (`action="append"` mit der Liste als
  Vorgabe), eine Einschränkung wie „nur MP3" war unmöglich, und argparse schrieb dabei in die
  gemeinsame Modul-Liste selbst.  Jetzt ersetzt sie die Liste (wiederholbar oder mit Komma:
  `--allowed-extensions mp3,flac`); ohne Option gilt die Standardliste, die jetzt auch .mp4,
  .mp2, .mp1 und .au enthält wie Upload und Import-Ordner.  Manual LOCAL_MACHINE ×4.  `dbef0ab7`.

- **Analyzer bereit für ffmpeg 9.1; Länge roher AAC-Dateien gemessen statt geschätzt (2026-11-22,
  Backlog „ffmpeg 9.1", Go B)** - Der GitHub-Runner bekam ffmpeg 9.1.0, zwei Analyzer-Tests
  schlugen fehl (Sofortmaßnahme: CI auf 9.0.2 festgeschrieben, `34c224db`).  Zwei Ursachen:
  (1) ffprobe 9.1 hängt die Sprache an den Kommentar-Schlüssel (`comment-eng` statt
  `comment`), der Kommentar aus dem ID3-Chunk einer WAV-Datei wäre beim Import verloren gegangen.
  Jetzt werden beide Schreibweisen gelesen; Kommentare mit Beschreibung (z. B. „iTunNORM") bleiben
  wie bisher draußen.  (2) Rohes ADTS hat keine Längenangabe; ffprobe und mutagen schätzen die
  Länge aus der Bitrate der ersten Frames.  Der AAC-Encoder von 9.1 beginnt mit kleineren Frames
  (3-s-Ton als 3,5 s), und ein stiller Anfang wirft die Schätzung in jeder Version weit daneben
  (3 s Stille + 3 s Rauschen als 90 s).  Jetzt kommen Länge und Bitrate aus der Summe der Pakete
  (ein ffprobe-Lauf ohne Dekodieren, etwa 0,5 s für eine Stunde), auch in `probe_duration`.  Der
  Import packt rohes ADTS ohnehin in M4A um; die Messung zählt dort, wo die ADTS-Datei selbst
  bleibt (Umpacken gescheitert), sonst hätte die Prüfung auf abgeschnittene Dateien sie
  abgelehnt.  Analyzer-Tests unter 9.0.1 und 9.1 je 454 bestanden; CI testet jetzt 9.0.2 (py3.11)
  und 9.1.0 (py3.13).  Wirksam nach einem Neustart von RASTATIME-ANALYZER.  ARCHITECTURE 0.161
  (§23.130).  `899e2d0b`.

- **Webstream oder Line-In, deren Zeile unter einem DJ endet, geben ihre Quelle frei (2026-11-21,
  Go des Operators)** - Bisher blieben Quelle und Gate offen, bis der nächste Start sie schloss;
  ging der DJ danach in eine Lücke, wäre der beendete Webstream bzw. Line-In wieder auf Sendung
  gekommen (sein Arm liegt über dem Sendeplan).  Jetzt läuft auch unter einem DJ die normale
  Freigabe (Gate zu, Quelle nach dem Nachlauf stoppen) - unhörbar, der DJ liegt darüber.  In den
  Logs seit 2026-11-10 kam der Fall nicht vor.  Wirksam nach einem PLAYOUT-Neustart (ohne
  Liquidsoap-Neustart).  Manual STREAMS ×4, ARCHITECTURE 0.157 (§23.126).  `3b1088b9`.

- **Firewall-Wächter sperrt nach „Unblock" und nach erfolgreichem DJ-Login nicht mehr erneut
  (2026-11-21, Befund Mittag, Go des Operators für a + b)** - Ein DJ wurde viermal nach 1-3
  Minuten getrennt: nach jedem Entsperren fand der nächste Wächterlauf (alle 5 min, Rückblick
  60 min) dieselben alten Fehlpasswörter wieder und legte die 24-h-Firewall-Regel neu an, die
  laufende Verbindung riss 5 s später ab.  Jetzt schreibt jedes Unblock (System Status und
  `rt-blocks.ps1 -Unblock`) den Zeitpunkt nach `config/unblocked.txt`, und der Wächter zählt
  die Zeilen dieser Adresse bis dahin nicht mehr (alle drei Gründe); falsche DJ-Passwörter
  zählen nur noch nach dem letzten erfolgreichen DJ-Login derselben Adresse.  Das Wächter-Log
  schreibt dann „spared".  Nachgespielt mit den echten Protokollen: altes Verhalten sperrt wie
  am Mittag, neues nur noch die erste Sperre; Gegenproben (neue Fehlversuche, Scanner nach
  Unblock) sperren weiter; PHP-Probe 12/12.  Manual USERS_AND_ROLES ×4, ARCHITECTURE 0.156
  (§23.125).  `4e078ebe`.

- **Datums-Popup: die Monats-Überschrift war schmaler als der Monatskalender (2026-11-21,
  Meldung des Operators, New/Edit Show)** - Die allgemeinen Tabellenregeln (`thead tr th`
  16 px, `tr td` 12 px) greifen auch im jQuery-UI-Datepicker, darum war die Monatstabelle
  (~208 px) breiter als das Popup mit seinen festen 17em (187 px) und ragte rechts über die
  Überschrift hinaus.  Das Popup passt sich jetzt der Tabelle an (`width: auto`, mindestens
  17em); Überschrift und Kalender sind gleich breit (207,9 px, gemessen im Sendungsdialog
  und unter Now Playing).  Gilt für alle Datums-Popups.  `34d7d4af`.

- **Show-Source-Ende: der pausierte Titel kam zurück (2026-11-18, erste Abnahme 10:00 nicht
  bestanden)** - Das Abschalten und Trennen des DJs war sekundengenau (Wechsel 09:59:59,5,
  Trennen 10:00:01,5, erneutes Login abgewiesen), aber statt Stundenjingle, Teaser und
  Intro der Folgesendung lief 66 s lang der Musiktitel der Sendung davor.  Ursache: Der
  Bus zieht den Sendeplan-Arm nicht, solange ein DJ auf Sendung ist - der Titel, der beim
  Einstieg des DJs lief, blieb an seiner Stelle in der Warteschlange stehen (dazu 3 s
  Vorlauf in der Crossfade-Stufe) und lief weiter, sobald der Show-Arm schloss; die
  Elemente der Folgesendung wurden ohne Skip dahinter eingereiht.  Der frühere Weg (DJ
  trennt, Resume mit Skip) hat das verdeckt.  Jetzt ersetzt PLAYOUT eine halbe Sekunde vor
  dem Sendungsende die pausierte Warteschlange (`replace_paused`: Wartende verwerfen,
  Schnittform `show_skip/both`, Push, Skip): durch die erste Datei der Folgesendung, die
  dann in genau dem Frame startet, in dem Liquidsoap den Show-Arm schließt, und von ihrem
  eigenen Start-Timer wie ein vorab eingereihter Titel übernommen wird; ohne Datei am
  Sendungsende (Webstream, Line-In, weiterer DJ, Lücke) durch 10 s Stille, die der nächste
  Dateistart auf dieselbe Weise ersetzt.  Vom alten Titel bleiben höchstens 50 ms unter
  dem ausblendenden DJ.  Das Resume nach einem DJ, der selbst trennt, schneidet den
  pausierten Rest jetzt ebenfalls, statt ihn in der zuletzt gesetzten Form mit dem
  fortgesetzten Titel zu mischen.  Nachbildung mit der echten Queue-/Crossfade-Kette
  (`queue_probe.py`, `engine_probe.py`): Fehler reproduziert; Skip allein lässt 3 s des
  alten Titels auf Sendung; mit dem Fix startet die Folgedatei im selben 50-ms-Fenster wie
  das Schließen des Arms - mit Datei, mit Live-Quelle direkt danach, nach abgelaufenem
  Platzhalter und beim Resume.  Playout-Suite 985 bestanden (18 neu).  Manual STREAMS x4,
  ARCHITECTURE 0.152 (§23.121 Nachtrag).  Wirksam nach PLAYOUT-Neustart (das Sendeskript
  bleibt gleich, Liquidsoap läuft durch).  `97c658a2`.  Zweite Abnahme 2026-11-18 12:00
  gemessen bestanden: DJ mitten im Titel eingestiegen und verbunden geblieben, Ersetzen
  11:59:59,8, der Stundenjingle liegt ab 12:00:00,1 im 24/7-Mitschnitt (Hüllkurve deckt
  sich mit der Datei), Trennen 12:00:01,5, die Folgeelemente auf ihren Zeilen.
  Höreindruck des Operators: gut - abgenommen.

- **Die Show Source endet mit der Sendung (2026-11-18, Operator-Go)** - Am 2026-11-17 blieb
  ein Show-DJ 6,2 s über das Sendungsende auf Sendung (5 s Puffer + 5 s Timeout), der
  Stundenjingle der Folgesendung stieg bei Sekunde 6 von 10 ein.  Jetzt nennt die
  Anmeldeprüfung das Ende der Sendung (`X-Rastatime-On-Air-Until`; läuft in eine direkt
  folgende Sendung hinein, die dasselbe Login akzeptiert), Liquidsoap schließt den
  Show-Arm sekundengenau zu diesem Zeitpunkt (`show_dj_until`), PLAYOUT wechselt 0,5 s
  vorher ohne Resume auf den Sendeplan und trennt den Client 1,5 s nach dem Ende.  Die
  Folgesendung beginnt pünktlich mit ihrem ersten Element, der DJ blendet darunter aus.
  Ein im Kalender verschobenes Ende wandert mit (`follow_show_end`).  Die Master Source
  bleibt unberührt.  Nebenbei behoben: die Harbor-Gates werden beim Trennen nicht mehr
  zurückgesetzt - sonst ging der gepufferte Rest noch einmal auf Sendung, bei einem
  wartenden Früh-Login sogar zum ersten Mal.  Probelauf an einer Liquidsoap-Nachbildung:
  Schließen 0,02-0,08 s nach dem Ende.  Manual STREAMS x4, ARCHITECTURE 0.151 (§23.121).
  Wirksam nach PLAYOUT-Neustart (das Sendeskript ändert sich, Liquidsoap startet mit neu);
  Abnahme mit einer Testsendung offen.  `cc155cfb`.

## [1.7.1] - 2026-11-17

### Fixed

- **Früh verbundener Sendungs-DJ ließ die ON-AIR-Lampe flackern (2026-11-17, Operator-Go
  2026-11-17)** - beim ersten Test des frühen Logins (5 Minuten vor der Sendung) stand „wartet bis“
  richtig im Kopf, aber die ON-AIR-Lampe ging während der Wartezeit aus und bei jedem Titelwechsel
  kurz wieder an.  Ursache: die Quellen-Priorität des Legacy (`Schedule::_getSource()`) zählte die
  Show-Quelle schon, sobald der DJ *verbunden* war, und ersetzte den laufenden Titel durch den
  Platzhalter „‹Sendung› - Live stream“ (auch im Kopf-Titel, im Now-Playing-Widget und in
  live-info).  Jetzt zählt sie erst, wenn der DJ *auf Sendung* ist (verbunden und nicht mehr
  wartend), dieselbe Regel wie beim Show-Schalter.  Ton, Stream-Titel und Live Text waren nicht
  betroffen.  Legacy-Probe 21/21, ARCHITECTURE 0.150 (§23.119 Nachtrag), Manual STREAMS x4.
  `79449952`, live 2026-11-17 08:55 (Legacy-PHP, ohne Neustart; Tag `live-2026-11-17`).

## [1.7.0] - 2026-11-16

### Added

- **Show-Typ je Sendung, Liste unter Settings → Show Types (2026-11-16, Operator-Go 2026-11-16)** -
  neues Dropdown **Show Type** in Sendung bearbeiten → What (neben Genre); die Typen pflegt man unter
  dem eigenen Menüpunkt *Show Types* direkt unter Track Types (Code, Bezeichnung, Haken *Counts as
  repeat*, Reihenfolge, Anzahl Sendungen; zuerst als Bereich auf der Track-Types-Seite, auf Wunsch des
  Operators noch am selben Tag getrennt).  Migration 0088 (`cc_show_types`,
  `cc_show.show_type_id`) bringt Music, Live, Recording, Repeat (zählt als Wiederholung), News und
  Partner show mit.  Import/Export-Spalte `show_type`, Sendungsvorlagen übernehmen den Typ.
  `manage.py transfer_genre_to_show_type` überträgt bisher im Genre-Feld geführte Typen (Probelauf,
  Sicherung, `--clear-genre`).  Neue PHP-Klasse: bei Updates `composer dump-autoload`.  Legacy-Probe
  28/28, API 276.  Manual SETTINGS / CALENDAR / ANALYTICS / IMPORT_EXPORT x4, ARCHITECTURE 0.148
  (§23.120).  `a4b92aa3`.  Migration 0088 live 2026-11-16 (Operator), Typen umbenannt (Musik, Live,
  Aufzeichnung, Wiederholung, News, Partnershow), 358 Sendungen aus dem Genre-Feld übertragen und das
  Genre geleert (Sicherung `C:/Temp/optd/show_genre_backup_2026-11-16.json`); Programme Minutes 2026
  danach unverändert 7.407 / 1.766 Minuten.

- **Sendungs-DJ darf sich 5 Minuten vor Sendungsbeginn verbinden (2026-11-16, Operator-Go
  2026-11-16 nach dem DJ-Test aus einer Schule)** - ein Host der NÄCHSTEN Sendung (Stations-Login
  oder eigenes Live-Login der Sendung) wird bis zu 5 min vorher angenommen (fest), bleibt vom Sender,
  bis die Sendung beginnt, und ist dann auf die Sekunde auf Sendung, ohne die Pufferlücke am Anfang;
  die laufende Sendung läuft unverändert.  Im Kopfbereich steht solange *wartet bis 10:07* statt
  *Show Source*.  Das Tor setzt Liquidsoap erst beim tatsächlichen Verbinden (die Harbor-Anmeldung
  läuft vor der Belegt-Prüfung des Mounts - ein abgewiesener Früher darf den laufenden DJ nie
  vom Sender nehmen) und öffnet es zur Uhrzeit selbst; PLAYOUT bleibt bis dahin im Sendeplan-Zustand.
  Legacy gewährt die frühe Anmeldung nur einem PLAYOUT, das `early=1` sendet.  Legacy-Probe 17/17,
  Replik-Probe (früh, belegter Mount, Trennen beim Warten) bestanden.  Manual STREAMS + DASHBOARD
  x4, ARCHITECTURE 0.147 (§23.119).  `5059835f`.  Legacy-Teil sofort live, aber erst mit dem neuen
  PLAYOUT wirksam (`early=1`); PLAYOUT-Neustart startet Liquidsoap mit (~10-15 s), Apache-Neustart
  für die Übersetzungen.

### Changed

- **People Involved und CBA-Archiv erkennen Wiederholungen über den Show-Typ (2026-11-16,
  Operator-Wunsch)** - wie Programme Minutes: eine Sendung, deren Show-Typ *Counts as repeat* hat,
  zählt in People Involved keine Personen und wird nicht automatisch zu CBA hochgeladen (Legacy und
  Archiv-Worker); „Repeat of another show“ kopiert nur noch Inhalte.  Vor Migration 0088 gilt beim
  Archiv weiter die alte Regel, damit ein Update nie Wiederholungen veröffentlicht.  Heute ohne
  Auswirkung (abweichende Sendungen: alte Testsendungen ohne Auto-Archiv).  Probe 6/6, Worker-Test;
  der Worker liest die Regel nach seinem nächsten Neustart.  Manual ARCHIVING / ANALYTICS / CALENDAR
  x4, ARCHITECTURE 0.149 (§23.120 Nachtrag).

- **Programme Minutes zählt Wiederholungen über den Show-Typ (2026-11-16, Operator-Wunsch)** - eine
  Sendung zählt als Wiederholung, wenn ihr Show-Typ *Counts as repeat* hat, nicht mehr über „Repeat
  of another show“ (das kopiert nur noch Inhalte; People Involved und Archivierung bleiben dabei).
  Neue Gruppierung *Show type* (voreingestellt), Spalte Show type in Liste und CSV.  Vor Migration
  0088 zählt nichts als Wiederholung (Hinweis auf der Seite).  2026 sind alte und neue Zählung
  gleich (7.407 / 1.766 Minuten).

### Fixed

- **„Back on air soon“ blitzte bei jeder Übergabe an einen Live-Eingang auf (2026-11-16, Befund
  2026-11-16, Operator-Go 2026-11-16)** - der Off-Air-Text ging sofort hinaus, sobald die
  Warteschlange auch nur Millisekunden in die Stille fiel: stündlich zwischen „Intro BBC News“ und
  dem BBC-Webstream (~140 ms) und bei jedem Line-In-Start, im Stream-Titel und im Live Text, sichtbar
  auch in öffentlichen Titellisten.  Jetzt erst nach **5 s** echter Stille (fest) und nur, wenn kein
  Live-Eingang übernommen hat; ein Titel dazwischen bricht die Prüfung ab.  Manual STREAMS x4,
  ARCHITECTURE 0.146 (§23.118).  `c0a899d1`.  Live seit 2026-11-16 11:52 (PLAYOUT-Neustart startet Liquidsoap bei geändertem
  Skript sofort mit, ~12 s Unterbrechung).
- **Line-In begann 1-2 s zu spät (2026-11-16, Befund 2026-11-16, Operator-Go 2026-11-16)** - das
  Vorwärmen 15 s vor dem Slot verband den Liquidsoap-Eingang nicht: der seit 2026-10-21 frische
  Eingang je Slot startet erst, wenn ihn etwas liest, und bei geschlossenem Tor las ihn nichts; er
  verband sich erst nach dem Öffnen (alle sieben Starts 13.-16.11.).  Ein stiller Ausgang liest den
  vorbereiteten Eingang jetzt ab `linein_http.start`, ohne Puffer und ohne zusätzliche Latenz;
  Replik-Probe: verbunden 8 s vor dem Tor, Umschalten in derselben Sekunde.  Manual LINE_IN x4,
  ARCHITECTURE 0.146 (§23.118).  `c0a899d1`.  Live seit 2026-11-16 11:52.

## [1.6.0] - 2026-11-15

### Added

- **Audio-Merkmale je Track Type (2026-11-15, Operator-Wunsch 2026-11-15)** - Tempo, Key,
  Brightness und Energy werden nur noch für Tracks eines Track Types mit dem neuen Haken
  *Analyze audio features* gemessen (Settings → Track Types, wie *Analyze loudness*); Migration
  0087 setzt ihn nur bei *Music*, ein neuer Typ beginnt ohne.  Vor der Migration gilt der Typ mit
  dem Code `music`, Tracks ohne Typ werden nie gemessen.  `analyze_audio_features
  --clear-unselected` entfernt die Messwerte der übrigen Typen (Handwerte und BPM-Tags bleiben);
  bewusst nicht in der Aufgabe, damit ein versehentlich entfernter Haken keine Smart Blocks auf
  Sendung leert.  Einmalig ausgeführt: 674 Tracks (Jingles, Shows, Recordings, News, ohne Typ),
  keine Handwerte, Sicherung `C:/Temp/optd/clear_unselected_backup_2026-11-15.json`.  Hilfetexte
  in Edit Track nennen die Einstellung; DE/FR/ES.  Manual LIBRARY + SETTINGS x4, ARCHITECTURE
  0.145 (§23.117).  `7bf1f8b2`.  Migration 0087 live 2026-11-15 13:45 (Operator), Probe 9/9; der
  Operator hat zusätzlich Jingles angehakt.

- **Tempo und Tonart je Track, Stufe 2 der Audio-Merkmale (2026-11-15, Operator-Go 2026-11-14)** -
  dieselbe Aufgabe RASTATIME-AudioFeatures misst nach Energie/Helligkeit auch **Tempo** und
  **Tonart**, an denselben 30 s.  librosa läuft in einer eigenen Python-Umgebung
  (`.venv-features`, `infra/scripts/install-features-venv.ps1`, gepinnte
  `backend/features/requirements.txt`, ~415 MB), die Produktivumgebung bleibt ohne
  numpy/numba; der Worker `backend/features/tempo_key.py` spricht JSON-Zeilen, ~0,3 s je
  Track, Bestand ~2 h.  Tempo = Beat-Tracker plus Geraden durch die Beat-Zeiten (der Tracker
  allein rastet auf ~5 %), Oktave wie gemessen (Reggae meist im Doppeltempo,
  Operator-Entscheidung); Tonart = bestes Krumhansl-Profil, als Camelot-Code.  Das Tempo füllt
  `cc_files.bpm`, die Tonart die neue Spalte `cc_files.musical_key` (Migration 0086); ein von
  Hand gesetzter Wert und ein BPM-Tag der Datei bleiben, BPM 0 gilt als leer.  Library-Spalte
  *Key* („8A · Am“, ausgeblendet; die Spaltensuche findet `8A` oder `Am` genau), Edit Track mit
  Tonart-Auswahl und Messwerten im Hilfe-Symbol, Smart-Block-Kriterium *Key* (ist / ist nicht,
  Auswahl der 24 Tonarten).  Re-read Tags setzt bei fehlendem BPM-Tag das gemessene Tempo statt
  eines leeren Felds.  Ohne die Umgebung oder vor Migration 0086 wird Tempo/Tonart
  übersprungen.  Stichprobe 2026-11-14: 237 Tracks, 28/37 BPM-Tags innerhalb 3 % inkl. Oktave.
  Manual LIBRARY x4, ARCHITECTURE 0.144 (§23.116), Komponenten-Liste.  Wirksam nach Migration
  0086; Re-read-Fix nach API-Neustart, Übersetzungen nach Apache-Neustart.  `c6a32566`,
  `8009fd39`.  Migration 0086 live 2026-11-15 ~13:19 (Operator), Probe danach 25/25, Browser
  (Edit Track, Key-Spalte, Kriterium) sauber; dabei die Tonart-Erkennung verschärft (nur Code
  oder Code mit eigenem Akkordnamen, `14e50497`).

- **Energie und Helligkeit je Track, Stufe 1 (2026-11-14, Operator-Go)** - RASTATIME misst
  für jeden Track zwei Werte auf einer Skala 1-10, im Vergleich zur eigenen Bibliothek:
  **Energy** (ruhig .. sehr energiegeladen) und **Brightness** (dunkel .. hell, die lesbare
  Seite von „Timbre“).  Nur ffmpeg, keine neue Abhängigkeit: 30 s aus der Mitte des
  Cue-Bereichs, vorher auf Sendepegel gebracht (rohe Energie maß sonst vor allem die
  Mastering-Lautheit), dann Spektral-Fluss, Anschläge, Flachheit, Spektral-Schwerpunkt;
  Skala aus einer Kalibrier-Stichprobe von 823 Musiktracks (Electronic/RnB Median 8-9,
  Rock/Pop 5, die ruhigste Wochen-Playlist 1).  Neue Spalten `cc_files.energy` /
  `brightness` / `audio_features` (Migration 0085); `manage.py analyze_audio_features`,
  alle 10 min über die Windows-Aufgabe RASTATIME-AudioFeatures
  (`infra/scripts/register-audio-features.ps1`, SYSTEM, niedrige Priorität, ~0,1 s je
  Track), Import und Playout unberührt.  Library-Spalten Energy / Brightness (ausgeblendet,
  sortier- und bereichssuchbar), Felder in Edit Track (1-10, leer löscht, Hilfe-Symbol nennt
  den Messwert), Smart-Block-Kriterien *Energy* / *Brightness*.  Ein von Hand gesetzter
  Wert wird nie ersetzt, auch nicht durch Neu-Messung oder neue Skala (`--rescale`).  Nur
  Datenbank, Dateien unverändert.  Tempo + Key folgen als Stufe 2.  Manual LIBRARY x4,
  ARCHITECTURE 0.143 (§23.115).  Wirksam nach Migration 0085 + Registrierung der Aufgabe;
  die Übersetzungen nach Apache-Neustart.  `745fd6d7`.

- **Fertige Aufnahmen in einen zweiten Ordner kopieren (2026-11-14, Operator-Go)** - Die
  Sendungsmachenden holen ihre Mitschnitte aus einem Ordner eines Netzlaufwerks; neue
  Sendungsaufnahmen landen jetzt von selbst dort.  Neu unter Settings → Local Machine →
  Show Recording: „Copy finished recordings to" (Netzwerkpfad, leer = aus) mit Statuszeile.
  Die Windows-Aufgabe RASTATIME-RecordingCopy (alle 2 min, unter einem Konto mit
  Schreibrecht; Registrierung `infra/scripts/register-recording-copy.ps1 -User <Konto>`,
  das Kennwort verwahrt Windows) kopiert jede fertige Aufnahme genau einmal, alle in einen
  Ordner, Dateiname unverändert, zuerst als `.part`; nur Aufnahmen ab dem Setzen des
  Ordners; laufende Aufnahmen bleiben unberührt; am Ziel wird nie gelöscht oder
  überschrieben.  Kein Robocopy-Spiegel: er hätte die vorhandenen Dateien dort gelöscht.
  Logik `storage/recording_copy.py` + `manage.py recording_copy`, Protokoll
  `logs/recording-copy.log`.  Manual RECORD_PER_SHOW 4 (neu geschrieben: der dort
  beschriebene Kalender-Dialog existierte nicht mehr) und LOCAL_MACHINE x4,
  ARCHITECTURE 0.142 (§23.114).  Wirksam ohne Dienst-Neustart, sobald die Aufgabe
  registriert und der Ordner gesetzt ist; die Übersetzungen nach Apache-Neustart.  `9340c30f`.

- **My Podcast: „Published until“ (2026-11-14, Operator-Go B)** - im Publish-Dialog lässt sich der letzte
  Tag angeben, an dem ein Track im Sender-Podcast bleibt (inklusive, leer = ohne Ende); bei veröffentlichten
  Tracks änderbar („Save date“).  Kurz nach Mitternacht (spätestens ~7 min) zieht der neue
  `StationPodcastExpiryTask` die Episode zurück wie „Unpublish“ - Feed, Download und Liste zugleich, eine
  Logzeile je Episode.  Spalte `podcast_episodes.published_until` (Migration 0084; Code läuft auch davor,
  ein Datum wird dann abgelehnt).  Neues Manual-Kapitel MY_PODCAST ×4, ARCHITECTURE 0.141 (§23.113).  (`132fe1d0`)
- **Tooltips für Intro / Outro Autoloading Playlist (2026-11-14, Operator-Wunsch)** - Settings → General →
  Automation: beide Felder haben ein Info-Symbol (wann die Playlist läuft, Outro mit „time remaining in
  show" als Füller, nicht in Wunsch-/Verkehrsfunk-Sendungen, eigene Wahl je Sendung, None = keine);
  Übersetzung de/fr/es.  Manual SETTINGS ×4 präzisiert.  Kein Neustart.  (`a6a3fab8`)
- **Song-Request-Widget: eigene Hörertexte (2026-11-14, Operator-Go B)** - Settings → Widgets →
  Song Request hat einen Abschnitt *Listener texts*: alle zwölf Texte des Widgets (Suchfeld, Laden,
  leerer Pool, keine Treffer, die beiden Hinweise, Knopf, die vier Antworten, „nicht verfügbar")
  lassen sich ersetzen.  Leeres Feld = Standardtext in der Sendersprache (grau im Feld zu sehen);
  ein eigener Text gilt unabhängig von der Sendersprache.  Zahlen als `{total}` / `{shown}`.  Eine
  Einstellung (JSON), keine Migration, kein Neustart.  Manual WIDGETS + SONG_REQUESTS ×4,
  ARCHITECTURE 0.140 (§23.112). (`ded7da27`)

- **Widgets → Song Request + Suchfeld im Song-Request-Widget (2026-11-13, Operator-Go A + C)**
  - Das Hörer-Widget `/embed/song-request` (seit 2026-06-07) hatte keine Seite unter
  Widgets, nur die Adresse im Manual.  Neu: Settings → Widgets → Song Request mit Status
  (Pool, wünschbare Titel, offene Wünsche und letzter Wunsch, Wunsch-Sendungen, Cover),
  Live-Vorschau und fertigem Einbettungscode.  Das Widget bekommt ein Suchfeld: ab 2 Zeichen
  über den ganzen Pool (bis 50 Treffer), ohne Suche die Liste wie bisher mit Hinweis „die
  ersten 500 von 5.124" - bisher endete die Liste beim Buchstaben A, rund 90 % des Pools waren
  für Hörer unerreichbar.  API: Trefferzahl 25 → 50, Antwort mit `limit` (wirksam nach
  API-Neustart).  Manual WIDGETS + SONG_REQUESTS ×4, ARCHITECTURE 0.139 (§23.111).  (`ad5b4872`)

- **Lautheits-Analyse je Track Type abschaltbar, fester Pegel (2026-11-13, Operator-Go)** -
  Gesprochene Spots über einem immer gleichen Soundbett pegelte die Messung je Datei nach
  der Sprache ein, das Bett war von Spot zu Spot verschieden laut.  Neu im Track-Type-Editor:
  „Analyze loudness" (Standard an) und „Fixed Gain (dB)" (-30 bis 30).  Ohne Haken misst der
  Import weder ReplayGain noch EBU R128, PLAYOUT spielt Titel des Typs mit dem festen Pegel
  statt der gemessenen Anpassung (auch früher gemessene; Modus „off" bleibt unverändert),
  und „Measure missing files" samt Zähler lassen sie aus.  Migration 0083
  (`cc_track_types.analyze_loudness`, `fixed_gain_db`); alle Leser gehen über
  `to_jsonb(cc_track_types)`, darum dürfen Code, Migration und Neustarts in beliebiger
  Reihenfolge kommen.  API-Feld `track_type_fixed_gain_db` an der Datei.  Manual SETTINGS x4,
  ARCHITECTURE 0.138 (§23.110).  Wirksam nach Migration (Operator) und Neustart ANALYZER,
  API, PLAYOUT; die Übersetzungen nach Apache-Neustart.  `fa3754f2`.

- **Record Start: Versatz für Record per Show (2026-11-13, Operator-Go)** - Neu unter
  Settings → Local Machine → Show Recording: „Record Start (s)", -60 bis 60 mit einer
  Nachkommastelle.  Die Aufnahme einer Sendung beginnt UND endet um diesen Wert später
  (positiv) oder früher (negativ) als die Sendung - gedacht für den Verzug des Line Input.
  Die Länge bleibt gleich, zwei aufgezeichnete Sendungen hintereinander übergeben weiterhin
  im selben Moment, der Dateiname behält die Sendungszeit.  API-Feld `record_start_offset`
  an `GET /api/v2/recording-folder`; PLAYOUT liest es mit jedem Sendeplan-Abruf und
  verschiebt beide Aufnahme-Ereignisse.  Dazu im Scheduler: das Ende einer offenen Aufnahme
  übersteht eine Sendeplan-Aktualisierung nach dem Sendungsende, und Start / Ende zweier
  Aufnahmen im selben Moment laufen nacheinander (wer zuerst läuft, ist egal).  Manual
  LOCAL_MACHINE x4, ARCHITECTURE 0.137 (§23.109).  Wirksam nach Neustart API, dann PLAYOUT;
  die Übersetzungen nach Apache-Neustart.  `df0ccf2e`.

- **Tagesteaser „soon" und „now" (2026-11-13, Operator-Go)** - Zwei weitere Teaser-Typen
  neben show / today / tomorrow.  „now" passt, wenn der Jingle das Letzte vor der
  angekündigten Sendung ist (endet höchstens 15 s vor ihrem Beginn; die feste Outro-Playlist
  zählt als Sendungsende).  „soon" passt, wenn die Sendung in weniger als 15 min beginnt oder
  genau eine andere Sendung dazwischen liegt und sie innerhalb von 60 min beginnt.  Ein
  „today"-Teaser passt in beiden Fällen nicht mehr.  Beide Grenzen unter Settings → General →
  Automation (0 = Regel aus).  Keine Migration (`teaser_type` VARCHAR(16)); die Regel sitzt in
  `Block::teaserFitsSql()`, der Füllkontext kennt jetzt Anker (Start / Ende) und den Versatz
  eines Blocks innerhalb einer Playlist-Expansion.  Solange eine Sendung keine „soon"- /
  „now"-Jingles hat, wird sie an diesen Stellen nicht angekündigt.  Manual TEASERS + SETTINGS
  x4, ARCHITECTURE 0.136 (§23.108).  Wirksam sofort für neu befüllte Episoden; die neuen
  Übersetzungen nach Apache-Neustart.  `d02d5ff1`.

- **Auto-DJ-Puffer-Track für kleine Restlücken (2026-11-13, Operator-Go Stufe 1 + 2,
  Variante a)** - Am 2026-11-11 endete eine Episode 30,8 s zu früh in Stille: die
  Auto-DJ-Playlist hatte keinen passenden kurzen Titel, und der Fill-Pass überbucht nie.
  Neu unter Settings → Auto DJ → Buffer Track: eine Playlist mit langen, jederzeit
  ausblendbaren Titeln, Maximum Gap (6-600 s, Standard 60) und am Sendungsende Cut oder Fade
  Out (0,5-3 s).  Bleibt nach der Auto-DJ-Playlist ein Rest von mehr als 5 s und höchstens
  Maximum Gap, hängt der Fill-Pass einen Puffer-Titel an, der länger als Rest + 5 s ist (der am
  längsten nicht gespielte zuerst) - das einzige Element, das über das Sendungsende laufen
  darf.  Erkannt an der Datei (keine eigene Spalte): time_filled, Show-Shift (verschiebt keine
  Folgesendung mit „Allow delayed start") und der Show Builder (Hinweis statt
  Überbuchungsfarbe, Fußzeile 00:00) zählen ihn bis zum Sendungsende; Wiederholungen kopieren
  ihn nicht; verknüpfte Sendungen bekommen keinen.  Fade: API-Feld `buffer_fade_out`,
  PLAYOUT schickt die Länge an der Sendungsgrenze, die Show-Formen der Vorlage lesen sie aus
  `rt_dur` (Bench: 3 s / 1,5 s / Hauswert 1 s exakt).  Preflight-Warnung
  `auto_dj_buffer_unusable` + Endpunkt `GET /api/v2/auto-dj/buffer`.  Manual AUTO_DJ x4,
  ARCHITECTURE 0.135 (§23.107).  Wirksam: Stufe 1 sofort, sobald eine Buffer Playlist gesetzt
  ist; Fade und Cue-Fix nach Neustart API, dann PLAYOUT (geplanter Liquidsoap-Neustart).
  `8ca9630e`.

- **Widgets size themselves (2026-11-12, operator Go A, stages 1 + 2)** - every
  `/embed/` widget reports its content height to the page around it, and the new
  `/embed/widgets.js` on the station website sets the iframe height: it follows
  the content (another day, Load more, a longer list, a narrow phone screen)
  instead of a fixed `height`.  One script line per page, older embed codes on
  that page included; without it nothing changes (the `height` stays the
  fallback).  Weekly shows the whole day, Track History every loaded row,
  Multi-View 80 % of the visitor's window, the player bar keeps 56 px; dialogs
  open in the visible part of a tall widget.  The embed codes on the seven
  Widgets pages carry the line and `width="100%"` with a `max-width`; the
  previews size themselves too.  Manual WIDGETS (new section "Automatic
  height", fixed snippets) and SONG_REQUESTS x4, ARCHITECTURE 0.134 (23.106).
  `c86b26fb`.

### Changed

- **Settings-Menü neu geordnet (2026-11-15, Operator)** - *My Profile* steht ganz oben, *Streams* und
  *Local Machine* folgen direkt auf *Users*, *Auto DJ* auf *Track Types*; Reihenfolge jetzt My Profile,
  General, Users, Streams, Local Machine, Track Types, Auto DJ, Show Templates, Archiving, Alerts,
  Import / Export, Backup, Status.  Tabelle „The Settings menu“ im Manual SETTINGS x4 angepasst.
- **Energie-/Helligkeits-Skala aus dem ganzen Bestand (2026-11-15)** - nach dem Bestandslauf
  (24.873 Tracks gemessen, Lauf 2026-11-14 20:13 bis 2026-11-15 00:16) sind die Stufengrenzen
  die Dezile aller 24.209 gemessenen Musiktracks statt der 823er-Stichprobe (Skala 2,
  `SCALE_VERSION`); `--rescale` ohne ffmpeg in 7 s, jede Stufe hat jetzt 2.420 ± 15
  Musiktracks (vorher 7-12 %).  Von Hand gesetzte Werte bleiben.

### Fixed

- **Manual Traffic Alerts: Zehn-Minuten-Frist richtig erklärt (2026-11-15)** - die inkrementelle
  Befüllung legt einen Traffic-Slot bis zu 5 min vor seiner Sendezeit fest; eine danach importierte
  Meldung läuft erst am folgenden Slot.  Schlimmster Fall = Slot-Abstand + 5 min, für 10 min also
  Slots etwa 5 min auseinander (bisher hieß es „nicht weiter als die Frist“, die Faustregel nannte
  5-7 min).  Neu: Beispiel, Smart Block mit *Length is less than* `00:04:00` (hh:mm:ss) für die
  Positionen zwischen zwei Slots; §4-§8 in EN/DE/FR/ES.  Nur Doku, Traffic Alerts sind in Produktion aus.
- **My Podcast „Save" endete mit Fehler 500 (2026-11-14)** - seit der AngularJS-Ablösung (2026-06-01)
  schickt die Seite die Privatsphäre-Einstellung als Formular, der Server las nur JSON: die Podcast-Angaben
  wurden gespeichert, Privatsphäre und Feed-Adresse nicht (gesehen 14:45:49).  Jetzt beides; ohne Wert
  bleibt die bisherige Einstellung.  Dazu: UPGRADE.md - `migrate --check` gibt bei Erfolg nichts aus.  (`9224dcd3`)
- **My Podcast zeigte keine Episoden (2026-11-14)** - die Episodenliste übernahm die Spalten der
  importierten Podcasts („Imported? / Author / Link") und lud nie Daten; jetzt eigene Spalten, Laden beim
  Öffnen und nach „Unpublish".  Dazu: Publish-Aktionen nur noch publish / unpublish / update (der
  Aktionsname wurde vorher ungeprüft als Methodenname aufgerufen); „Unpublish" auf eine schon entfernte
  Episode scheitert nicht mehr.  (`132fe1d0`)
- **Song-Request-Widget: Antwort unsichtbar, Knopf abgeschnitten, Texte nur englisch
  (2026-11-13)** - Die Antwort auf einen Wunsch („Danke!", „schon gewünscht", Limit) stand
  unter der Tabelle; mit der selbst anpassenden Höhe (2026-11-12) ist die Liste die Seite und
  die Zeile lag nach 500 Titeln außer Sicht.  Sie erscheint jetzt direkt unter dem angeklickten
  Titel.  Ein langer Titel machte die Tabelle breiter als den Rahmen und schnitt den
  Request-Knopf ab; jetzt Auslassungspunkte.  Die Hörertexte hatten keine Übersetzung; de /
  fr / es ergänzt (Widgets folgen der Standardsprache).  (`ad5b4872`)

- **Edit Track: „Save“ schloss den Tab nicht mehr (2026-11-13)** - Seit 2026-11-08 schließt
  der Tab erst nach erfolgreichem Speichern; davor stand aber ein Neuzeichnen der Library über
  eine globale Variable `oTable`, die keine Seite definiert (die Library hält ihre Tabelle
  privat).  Der Fehler brach den Rückruf ab: gespeichert war, der Tab blieb offen.  Vorher lief
  das Schließen direkt nach dem Absenden, der Fehler fiel nicht auf - neu gezeichnet wurde die
  Library aber auch nie.  Jetzt: Tab schließen, dann die Library über `redrawLib()` neu
  zeichnen (abgesichert).  Browser-Test mit abgefangenem Speichern: Tab zu, ein Feed-Abruf,
  keine Fehler.  (`112ccafb`)

- **Überbuchte Zeile endete um ihren Cue-In zu früh (2026-11-13)** - Die API kappt den
  Cue-Out einer Zeile, die über das Sendungsende läuft, gab aber „Sendungsende − Start"
  statt „Cue-In + Sendungsende − Start" zurück (der Cue-Out ist eine Position in der Datei).
  Jede überbuchte Zeile endete deshalb um ihren Cue-In vor der Grenze (2026-11-07 17:15:
  0,03 s).  `Schedule.get_cue_out` rechnet den Cue-In mit; wirksam nach API-Neustart.
  `8ca9630e`.

- **Track History: `?min_sec=` reaches the list (2026-11-12)** - the widget JS
  forwarded `min_seconds`, the controller reads the documented `min_sec`, so a
  threshold in the embed URL never applied.  Both names work now.  `c86b26fb`.
- **Public `show-history-feed` answered empty (2026-11-12)** - without `user_id`
  it looked up the logged-in user, which throws without a session; the
  exception was swallowed.  The API path now lists the shows without a host
  filter.  Its debug logging of the whole show list on every call is gone.
  `c86b26fb`.
- **Widget frame rule was case-sensitive (2026-11-12)** - `/Embed/song-request`
  (as the manual wrote it) kept `X-Frame-Options: SAMEORIGIN` and could not be
  embedded on the station website.  `infra/apache/rastatime-https.conf` matches
  case-insensitively; active after the next Apache restart.  The manual uses
  `/embed/` now.  `c86b26fb`.
- **Manual: WIDGETS and API corrected (2026-11-12)** - the Weekly snippet said
  400 x 560 (the Widgets page: 670 x 670); API section 2 said the widgets read
  `live-info` and stop working without the public-API switch - they read their
  own `/embed/` data, only the covers need the switch.  `c86b26fb`.

- **Entfernter Line-In ließ Liquidsoap einen toten Mount abfragen (2026-11-12)** — Wurde ein
  laufender Line-In im Kalender entfernt oder gekürzt, stoppte PLAYOUT nur die Aufnahme, nicht den
  Eingang `linein_http` in Liquidsoap.  Der fragte danach rund zweimal pro Sekunde den
  verschwundenen Mount `/linein-capture` ab (404) und Liquidsoap wuchs um etwa 140 MB/h bis zum
  nächsten regulären Line-In-Ende (2026-11-11 08:20 bis 20:30; Speicheralarm 2026-11-12 03:15,
  Grenz-Neustart 04:03).  Jetzt gibt der Abbaupfad die Quelle frei wie das reguläre Slot-Ende:
  Liquidsoap-Eingang zuerst (solange der Mount noch Ton hat - ein Eingang, der schon einen toten
  Mount abfragt, verliert das Stop und bleibt bis zum Neustart ein Zombie), dann die Aufnahme,
  Gate zurück.  Dieselbe Lücke hatte ein entfernter Webstream (Eingang und offenes Gate blieben);
  auch er wird jetzt gestoppt.  Wirksam nach dem nächsten PLAYOUT-Neustart (81c27e40).

### Security

- **Legacy read endpoints honour the public-API switch; `show-tracks` without
  stream URLs (2026-11-12)** - `shows`, `show-schedules`, `show-tracks`,
  `item-history-feed` and `show-history-feed` answered even with Settings ->
  General -> Public RASTATIME API off (the manual said they need the key then);
  they now behave like `live-info`.  `show-tracks` showed a web stream row's
  source URL (in the title and as `file_id`) and the studio login of the
  person who created the stream (checked live for the 08:00 BBC episode); now
  the stream's name only, `file_id` for files only.  No change while the switch
  is on (it is, for the widgets).  `c86b26fb`.

## [1.5.0] - 2026-11-11

### Security

- **CodeQL-Befunde behoben (2026-11-11)** — Erster CodeQL-Lauf nach dem Öffentlich-Stellen des
  Repos: 83 Hinweise, eingestuft.  Behoben: (1) Der Podcast-Episodendialog setzte die
  Beschreibung aus dem fremden Feed als HTML in die Seite; zwischen einem präparierten Feed und
  Skript im Browser stand nur die lückenhafte Attribut-Sperrliste von SimplePie.  Jetzt wird sie
  in trägen DOMParser-Dokumenten gelesen und als Text gezeigt (Zeilenumbrüche und Absätze
  bleiben).  (2) Die Beschriftung eines Editor-Tabs (Tracktitel aus den Datei-Tags,
  Playlist-Name) wurde als HTML zusammengesetzt; jetzt als Text.  (3) Cue-Editor: Cue-Werte per
  `.text()` statt `.html()`.  (4) Die Debug-Zeile der Line-In-Aufnahme schrieb die
  FFmpeg-Kommandozeile samt Icecast-Quellpasswort; beide Logstellen maskieren es jetzt über eine
  Hilfsmethode (ein leeres Passwort maskiert nichts mehr zeichenweise).  (5) Die toten Kopien
  `dataTables.columnFilter_orig.js` und `serverbrowser_orig.js` (nirgends geladen) entfernt.
  Die übrigen Hinweise sind begründet geschlossen (Admin-only-Pfade, Fehlertexte ohne
  Stacktrace, alte Bibliotheken ohne Fremdeingaben; Bibliotheks-Ersatz als Idee im BACKLOG).
  Wirksam: Oberfläche sofort, die Logzeile nach dem nächsten PLAYOUT-Neustart (83134eb0).
- **MD5-Rückfall im Passwort-Check entfernt (2026-11-11)** — Seit 2026-10-27 bcrypt; alte
  MD5-Werte wurden noch angenommen und beim nächsten Login ersetzt.  Am 2026-11-11 waren alle
  Konten umgestellt (vier nie benutzte gelöscht, Admin einmal angemeldet), darum nimmt weder die
  Legacy-Seite (`Application_Model_Password::verify`) noch die API (`verify_password`,
  `has_usable_password`) einen MD5-Wert mehr an.  Folge: Ein zurückgespieltes Backup von vor dem
  2026-10-27 braucht neue Passwörter; `manage.py password_hashes` nennt die Konten.  Schließt
  CodeQL py/weak-sensitive-data-hashing.  Wirksam: Legacy sofort, API nach dem nächsten
  API-Neustart (ccceb3ff).
- **Tote Alt-Bibliotheken und Ordner-Browser entfernt (2026-11-11)** — `serverbrowser.js` samt
  `musicdirs.js`, Formular `WatchedDirPreferences`, Platzhalter `directory-config` und der
  zweite, nie geladene Timepicker (`jquery-ui-timepicker-addon`) waren nirgends eingebunden; die
  Server-Aktion `/preference/server-browse` war aber für jeden Admin erreichbar und listete die
  Unterordner eines beliebigen Pfads auf dem Server - weg.  `dataTables.columnFilter.js` wurde
  auf fünf Seiten geladen, lief aber nie (die Library filtert seit 2026-06 mit eigenem Code);
  Plugin und toter Aufrufzweig entfernt.  Keine sichtbare Änderung (861fc0b2).

### Changed

- **BlockUI 2.39 ersetzt (2026-11-11)** — Die Bibliothek von 2011 (brauchte die `$.browser`-
  Krücke) wurde nur für „Bereich beim Laden abdunkeln“ genutzt (Library, Showbuilder, Playlist-
  und Smart-Block-Editor, Podcast-Episodentabelle, Show-Formular).  Neu
  `js/airtime/common/block.js` (~90 Zeilen) mit denselben Aufrufen `.block()` / `.unblock()`
  und denselben CSS-Klassen, auf jeder Seite geladen - so wirft auch die eigene Podcast-Seite
  keinen Fehler mehr (dort fehlte BlockUI).  Aussehen unverändert (e13609a9).
- **Flot 0.8.3 → 4.2.6 (2026-11-11)** — Diagramm unter Analytics → Listener Stats.  Ein
  Bündel (Zeitachse, Hover, Legende) statt Kern + drei Plugins; das unbenutzte Crosshair- und das
  pollende Resize-Plugin fallen weg (Neuzeichnen per `ResizeObserver`).  Die Legende mit den
  Mount-Checkboxen ist eigener DOM-Code: Mount-Namen werden als Text gesetzt (vorher ungeschützt
  im HTML), Farben bleiben beim Aus-/Einblenden stabil; der Tooltip wird nur noch einmal
  gebunden.  Die Zeitachse zeigt wie bisher Studiozeit (der Server verschiebt die Werte bereits
  je Messpunkt in die Benutzer-Zeitzone).  Aussehen unverändert (dce0dfda).
- **Uhrzeitfelder: Browser-Feld statt jQuery-UI-Timepicker (2026-11-11)** — Der Timepicker
  0.2.9 (seit ~2014 ungepflegt, brauchte die `$.browser`-Krücke) ist ersetzt durch das
  eingebaute `<input type="time">` (Tastatur, Mausrad, Auswahl des Browsers) auf allen sechs
  Seiten: Showbuilder, Kalender (Show-Inhalt), Show anlegen / bearbeiten inkl.
  Wiederholungszeiten, Playout History, Listener Stats und Show Listener Stats.  Neu
  `js/airtime/common/time-input.js` (`$(input).rtTimeInput()`), auf jeder Seite geladen; der
  Wert bleibt `HH:MM` (24 h), Formulare, Prüfungen und Server unverändert, Werte ohne führende
  Null werden aufgefüllt.  Die Anzeige folgt der Sprache von Windows / Browser (bei englischem
  System ggf. 12 h mit AM/PM, gespeichert wird trotzdem 24 h); das Stunden-/Minuten-Raster zum
  Anklicken entfällt.  Listener Stats richtet die Datums-/Zeitfelder nur noch einmal ein (vorher
  bei jedem Datenabruf).  Timepicker-Dateien, sein Uhr-Hintergrundbild und die
  Dunkel-Regeln für sein Popup entfernt (df1099bd).
- **Uhrzeitfelder: Größe wie vorher (2026-11-11)** — Nach dem Umstieg auf das Browser-Feld
  brachte dieses eigene Schrift (14,4 px), Innenabstände und 31 px Höhe mit; im Show-Formular
  waren nur noch die Stunden zu sehen, in Playout History und Listener Stats waren die Felder
  größer (Operator).  Jetzt dieselbe Schrift, derselbe Abstand und 26 px Höhe wie die
  Datumsfelder daneben, kompakte Uhr-Schaltfläche, und die früheren Breiten (Show-Formular 54 px,
  Showbuilder / Playout History / Wiederholungszeiten 60 px, Listener Stats wie die Datumsfelder) (71d207a3).
- **Release-Action auf v3.0.4 (2026-11-11)** — `softprops/action-gh-release` 3.0.3 → 3.0.4
  (Dependabot-Vorschlag, SHA gegen das Upstream-Tag geprüft), lokal übernommen statt per
  Web-Merge (d4513f8a).

## [1.4.0] - 2026-11-11

### Added

- **Kategorie je Sendung + Programme Minutes nach Genre / Kategorie (2026-11-10)** — Neues
  Freitextfeld **Category** unter Edit Show → What (Vorschläge aus den verwendeten Werten, ebenso
  beim Genre); `cc_show.category`, Migration 0082 (das Feld erscheint erst, wenn die Spalte da
  ist).  Analytics → Programme Minutes: Abschnitt „By genre and category“ (Gruppieren nach Genre,
  Kategorie oder beidem; Eigenproduktion Erstsendung / Wiederholung, andere Sendungen, gesamt;
  Groß-/Kleinschreibung egal) mit CSV; Sendungstabelle und Minuten-CSV mit Genre und Kategorie;
  Vorlagen und Import/Export (`category`).  ARCHITECTURE §23.105, Manual ×4 (e9ac6325, 415be59c).
- **Verzögerung für Live Text Info und Radioplayer Feed (2026-11-10)** — Der Ton erreicht die
  Hörer einige Sekunden nach der Titel-Info (Stereo Tool, Icecast-Puffer, Relay, Player); der
  Titel im Stream (ICY) ist synchron, Live-Text-Datei und Feed waren zu früh.  Neu je Bereich
  **Delay (s)** (0..60, Standard 0 = wie bisher).  Live Text: der Playout-Schreiber hält jede
  Zeile zurück und schreibt sie zu ihrem eigenen Zeitpunkt in der Reihenfolge (ein Jingle vor
  dem nächsten Titel bleibt sichtbar); ein nachhinkender Worker schreibt nur die neueste
  fällige Zeile; wartende Zeilen gehen bei einem PLAYOUT-Neustart verloren.  Radioplayer: der
  Feed antwortet mit dem Stand von „jetzt minus X“ (`GetPlayOrderRange` nimmt dafür einen
  optionalen Bezugszeitpunkt).  Wirksam: Feed sofort, Live Text nach dem nächsten
  PLAYOUT-Neustart.  ARCHITECTURE §23.104, Manual SETTINGS ×4 (3ee35bf0).
- **Radioplayer-Feed für ORF Sound (2026-11-10, Go Weg A)** — ORF Sound braucht für
  Privatsender ohne Radioplayer-Anbindung einen JSON-Endpunkt im Format der
  Radioplayer-v4-„events“-Abfrage.  Neu: `GET /embed/radioplayer-events` mit `previous` (die
  letzten gespielten Datei-Titel aus dem Playout-Verlauf, ohne Jingles), `now` (laufender
  Titel mit Cover, bei Webstream / Line-In / Live-DJ / Jingle die laufende Sendung als `PI`,
  sonst `SI`), `next` (nächster Titel, sonst nächste Sendung), `total`, `pollNext`.  Eigener
  Bereich unter Einstellungen → Allgemein → Radioplayer Feed (seit 2026-11-10 ohne
  Partnernamen in den Einstellungstexten): Schalter (aus =
  404), optionaler Zugangsschlüssel (`?key=`, sonst 403), rpId, serviceDescription, Anzahl,
  Kurztitel-Schwelle, pollNext.  Unabhängig von Live Text Info und vom Schalter für die
  öffentliche API; Cover / Sendungsbilder nur, solange die öffentliche API sie ausliefert.
  5 s Cache.  Neue Klasse `Application_Form_RadioplayerPreferences` (`composer
  dump-autoload`).  ARCHITECTURE §23.103, Manual SETTINGS ×4 (10c66559).
- **Widgets Next/Latest Shows: Schriftart (2026-11-10)** — Neu unter Widgets → Next/Latest
  Shows: **Font** mit Systemschrift (Standard), Archivo, Arial, Verdana, Georgia, Times New
  Roman und Monospace; `?font=<key>` weicht je iframe ab.  Archivo (Schrift der
  Stations-Webseite, SIL OFL 1.1) liegt lokal unter `public/fonts/archivo`
  (@fontsource-variable/archivo 5.2.8, latin + latin-ext, variable Stärke, ~66 KB) - das
  Widget fragt kein Schrift-CDN an.  Nur feste Schrift-Stapel, kein Freitext.  Manual
  WIDGETS ×4, COMPONENTS (e8569025).
- **Widgets Next/Latest Shows: Fettschrift (2026-11-10)** — Neu unter Widgets → Next/Latest
  Shows: **Bold text** (Standard aus).  Zeilen fett, die Überschrift eine Stufe kräftiger
  (800), damit sie sich weiter abhebt.  Gilt sofort für alle Einbettungen, `?bold=0|1`
  weicht je iframe ab.  Manual WIDGETS ×4 (11cd9a72).
- **Widgets Next/Latest Shows: Hintergrundfarbe (2026-11-10)** — Neu unter Widgets →
  Next/Latest Shows: **Background color** (#rrggbb mit Farbwähler; leer bzw. Knopf
  **Transparent** = durchsichtig wie bisher).  Gilt sofort für alle Einbettungen,
  `?bgcolor=rrggbb` weicht je iframe ab.  Die Farbe sitzt am `<html>`-Element und füllt
  damit das ganze iframe.  Manual WIDGETS ×4 (0ca6c34e).
- **Widgets Next/Latest Shows: Textfarbe (2026-11-10)** — Neu unter Widgets → Next/Latest
  Shows: **Text color** (#rrggbb mit Farbwähler; leer bzw. Knopf **Theme colors** = die
  Farben des Themes).  Gilt sofort für alle Einbettungen, `?color=rrggbb` weicht je iframe
  ab.  Die Farbe ersetzt `--np-fg`, der Leer-Text nutzt sie zu 70 %.  Die Einstellungsseite
  nennt jetzt auch `title`, `size` und `color` unter den URL-Parametern.  Manual WIDGETS ×4 (ba40be54).
- **Widgets Next/Latest Shows: Überschrift abschaltbar, Schriftgröße (2026-11-10)** — Neu
  unter Widgets → Next/Latest Shows: **Show the show name as heading** (Standard an) und
  **Font size (px)** (Standard 14, 10..32).  Sie gelten sofort für alle bestehenden
  Einbettungen; eine einzelne Einbettung weicht mit `?title=0|1` bzw. `?size=N` ab (z. B.
  ohne Überschrift auf der Seite der Sendung).  Die Schriftgröße sitzt am Widget-Körper,
  Überschrift und Zeilen skalieren mit.  Manual WIDGETS ×4 (eead28b4).
- **Stereo-Tool-Preset „16 LUFS clean" (2026-11-09, Operator-Go C1)** — Die Sendestationen
  bekamen seit der R128-Umstellung (2026-09-29) ein um 7–10 dB leiseres Signal. Neues Preset
  `config/stereotool/rastatime-16-clean.sts`: das transparente Preset mit +7 dB vor demselben
  True-Peak-Limiter - das auf -23 LUFS eingepegelte Programm verlässt das Studio mit -16 LUFS,
  Spitzen -1 dBTP, ohne AGC/Kompressor (kein Pumpen, die Dynamik bleibt), `[HD] R128 mode=0`.
  Offline gemessen (311 s echtes Programm mit den Titel-Gains): -16,0 LUFS / -1,0 dBTP,
  Gain-Streuung 0,0 dB; verworfen: Stereo-Tool-R128-Modus (-18,3 LUFS, bis 5,7 dB Regeln) und
  Werks-AGC (1,7–3,4 dB Regeln in Musik). Aktiv, sobald der Pfad in Settings → Streams steht
  (geplanter Liquidsoap-Neustart). Der Stream ist dann nicht mehr R128-konform; die
  R128-Zuführung bekommt einen eigenen Mount.
- **Track Type aus dem Tag „Media Type" (ID3 TMED) beim Import und bei Re-read Tags
  (2026-11-09, Operator-Go Option A)** — Nennt das Tag einen sichtbaren Track Type per Code
  oder Name (ohne Groß-/Kleinschreibung: `Jingles`, `jngl`), landet der Track genau in diesem
  Typ - vor der Auswahl im Upload-Dialog und dem Track Type Upload Default (auch Import-Ordner).
  Unbekannte oder leere Werte (auch `CD` / `Digital Media` aus MusicBrainz) werden verworfen
  und nur im Analyzer-Log genannt. Weil der Typ schon VOR der Analyse über die Cue-Punkt-Messung
  entscheidet, schickt RASTATIME die sichtbaren Typen in der Import-Nachricht mit; der Analyzer
  gleicht ab (`rastatime_shared.track_types`), misst Cue-Punkte nach dem Tag-Typ und meldet
  `track_type_code`, der Rückruf prüft ihn noch einmal (sichtbar). Gelesen wird `TMED` in MP3
  und WAV, `MEDIATYPE` bzw. `MEDIA` in FLAC/OGG/Opus/M4A; die MP3-Umwandlung trägt das Tag mit.
  Re-read Tags übernimmt einen bekannten Typ, ein unbekannter oder fehlender lässt ihn stehen;
  der Bestätigungstext nennt jetzt auch Land und Track Type (DE/FR/ES). Genre (TCON) bleibt
  Genre. Scan 2026-11-09: keiner der 24.979 Tracks trägt das Tag. Keine Migration; wirksam
  nach ANALYZER- und API-Neustart (Reihenfolge egal). Probe
  `C:/Temp/optd/tracktype_tag_probe.php` (19/19, Rollback). Commits `3bbe55b6`, `72708fa4`,
  `1bf18e1c`, `cacaef14`.
- **Enabled From: Track erst ab einem Datum aktiv (2026-11-08, Operator-Go Option A + Zusatz)**
  — Neues Feld **Enabled From** in Edit Track (vor dem Ablaufdatum) und in der
  Mehrfachbearbeitung (`none` leert): bis 00:00 Uhr dieses Tages ist der Track deaktiviert.
  Der Haken „von Hand" wird jetzt eigens gespeichert (`cc_files.disabled_by_hand`,
  Migration 0080); `disabled` ist abgeleitet = von Hand ODER Ablauf erreicht ODER Enable-Datum
  in der Zukunft, der stündliche Lauf rechnet in beide Richtungen nach (gibt Tracks am
  Enable-Tag frei). Dialog: das Kästchen zeigt Hand-Haken oder Daten, Haken weg leert ein
  erreichtes Ablauf- und ein künftiges Enable-Datum; abgelehnt werden „ohne Haken mit
  künftigem Enable-Datum" und „Enable-Datum nicht vor dem Ablaufdatum"; Mehrfach *No* leert
  auch künftige Enable-Daten. **Zusatz:** Smart Blocks beurteilen die Verfügbarkeit zur
  Sendezeit der Zeile statt nach dem gespeicherten Flag - eine 00:07-Sendung am Enable-Tag
  bekommt den Track, am Ablauftag nicht mehr (Autoloading befüllt eine Stunde vorher).
  Library-Spalte *Enabled From* (ausgeblendet). Rückfüllung 0080: 1 Track „von Hand",
  Nachrechnen-Trockenlauf 0 Änderungen. Probe `C:/Temp/optd/enabled_from_probe.php` (40/40,
  Rollback). Commits `a4b2fe58`, `bb123875`.
- **Tags beim Import: Expiry Date, Enable Date, Country (2026-11-08, Operator-Go)** — Der
  Analyzer liest `Expiry` und `Expiry Date` (bisher nur `Expiry`), neu `Enable Date` /
  `Enabled From` und `Country`; Groß-/Kleinschreibung, Leer-, Binde- und Unterstriche im
  Namen egal; Datum als `2026-11-08` oder `20261108`, anderes wird mit einer Warnung
  übergangen. ID3-TXXX, Vorbis-Kommentare, M4A-Freiform, WAV-ID3-Block; die Umwandlung
  verlustfrei→MP3 / ADTS→M4A trägt alle drei weiter. Das Land wird nur gefüllt, wenn der
  Track keines hat. Wirksam nach ANALYZER-Neustart. Commit `6c2f66c8`.
- **Country und Analytics → Music by Country (2026-11-08, Operator-Go, Kombinationen als
  eigene Zeile)** — `cc_files.country` (Migration 0081), Feld in Edit Track und
  Mehrfachbearbeitung mit Vorschlägen, Library-Spalte (ausgeblendet, durchsuchbar),
  Smart-Block-Kriterium *Country*. 5.512 vorhandene Tracks bekamen ihr Land einmalig aus dem
  COUNTRY-Tag (`manage.py backfill_country`, nur leere Werte; ein Wert „OUNTRY" ist ein
  Tippfehler in einer Datei). Bericht **Music by Country**: Ausstrahlungen und Minuten der
  Musik (Track-Typ-Code `music`, Abspielverlauf) je Land mit Anteilen, „No country" zuletzt,
  Monatstabelle, die 25 meistgespielten Musiktitel ohne Land, CSV mit Land×Monat. Stand
  2026: 51,3 % der Musikminuten mit Land, Austria 35,4 %. **Re-read Tags** übernimmt jetzt
  das Land aus der Datei, die beiden Daten nie (Operator). Wirksam: Bericht und Editor
  sofort, Re-read Tags nach API-Neustart. Proben `country_probe.php` (22/22),
  `country_block_probe.php`, `music_country_probe.php`. Commits `a4b2fe58`, `d56d97a0`,
  `9fa11ab8`, Texte `c824734e`.

- **Track disabled von Hand: Checkbox in Edit Track und Feld in der Mehrfachbearbeitung
  (2026-11-08, Operator-Wunsch)** — `cc_files.disabled` setzte bisher nur der stündliche
  Ablauf-Lauf. Neu: Checkbox **Track disabled** in Edit Track (von Hand anhakbar, automatisch
  angehakt, sobald das Ablaufdatum erreicht ist) und *Leave unchanged / Yes - disable / No -
  enable* in der Mehrfachbearbeitung. Regeln: ein erreichtes Ablaufdatum deaktiviert immer;
  ein späteres oder geleertes Datum aktiviert nur, was das Ablaufdatum deaktiviert hatte, ein
  von Hand deaktivierter Track bleibt deaktiviert. Im Dialog folgen beide Felder einander vor
  dem Speichern (erreichtes Datum hakt an, späteres/leeres nimmt einen Ablauf-Haken weg, Haken
  weg leert ein erreichtes Datum); ohne Haken mit erreichtem Datum lehnt das Speichern ab.
  Mehrfach *No* leert erreichte Ablaufdaten und meldet die Anzahl. Bedeutung unverändert:
  Smart Blocks wählen deaktivierte Tracks nicht mehr, geplante Zeilen spielen weiter. Keine
  Migration. Befund dazu: ein späteres Ablaufdatum aktivierte schon vorher wieder; das Datum
  gilt ab 00:00 Uhr, ein Datum von heute lässt den Track also deaktiviert. Neue Texte
  DE/FR/ES, Handbuch LIBRARY ×4, Architektur §23.98. Probe
  `C:/Temp/optd/track_disabled_probe.php` (27/27, Transaktion mit Rollback). Commit `5542c828`.

### Changed

- **Analytics-Menü umgereiht (2026-11-10)** — Reihenfolge jetzt Playout History, History
  Templates, Listener Stats, Show Listener Stats, Music by Country, Programme Minutes, People
  Involved, Archive Status (Wunsch des Operators); die Übersichtstabelle im Manual-Kapitel
  Analytics folgt in allen vier Sprachen, die Abschnittsnummern bleiben. (f90833e1)

- **Kalender: Extras → People Involved (2026-11-10)** — „Guests involved“ (Gäste einer Episode,
  mit Hinweis auf die Hosts der Sendung) hat ein eigenes Fenster unter Extras → People Involved
  und ist aus Archive Online verschwunden; Speichern in Archive Online lässt die Gäste
  unverändert, der neue Dialog schreibt nur `cc_episode.participants`.  Rechte wie Archive
  Online.  Hinweistexte (Edit Show, Edit Episode, People-Involved-Bericht) zeigen auf die neue
  Stelle.  Manual CALENDAR / ARCHIVING / ANALYTICS ×4 (a6d3c39d, 442ccadd).
- **„Episode“ statt „Instance“ (2026-11-10)** — Ein einzelnes Vorkommen einer Sendung heißt in
  Oberfläche und Handbuch jetzt überall Episode.  Kontextmenü: **Edit** [Edit Episode, Edit
  Show] (Episode zuerst), **Delete** [Delete Episode, Delete Episode and All Following]; dazu
  Episode Description, Choose Episode, Meldungen, Kalender-Leeren- und Lösch-Countdown-Text,
  Aufnahme-Tooltip; Übersetzungen DE/FR/ES.  Software-Instanzen und Code-Bezeichner
  (`instance_id`, `cc_show_instances`) bleiben.  Manual ×4 (0c7f98fd, 5f349b8d).
- **Kalender: Untermenü „Extras“ (2026-11-10)** — Teasers und Archive Online stehen im
  Kontextmenü einer Sendung jetzt unter **Extras**, direkt unter Clear Show (weniger Hauptpunkte; ein Eintrag für People
  Involved ist dort geplant).  Rechte unverändert (Teasers Admin/PM, Archive Online auch Hosts);
  ohne erlaubten Unterpunkt kein Extras-Eintrag.  Manual CALENDAR / ARCHIVING / TEASERS ×4 (ca5239f8).
- **Einstellungen Live Text Info / Radioplayer Feed: Tooltips (2026-11-10)** — Einleitungstexte
  als Hilfe-Icon nach der Schalter-Beschriftung, Feldbeschreibungen als Tooltips; die
  FTP-Felder von Live Text erscheinen erst, wenn der FTP-Push eingeschaltet ist.  Manual
  SETTINGS ×4 (5e375a31).

### Fixed

- **Widgets Next/Latest Shows: Datumsformat wählbar, Zeilen ohne Script (2026-11-10)** —
  Befund 2026-11-10: auf einer Show-Seite der Webseite zeigte das Widget nur den Titel; der
  Editor der Webseite hatte das iframe mit `sandbox=""` eingebettet (keine Scripts), und
  Datum/Uhrzeit setzte nur das Script im Browser (Sprache und Zeitzone damit auch vom
  Browser abhängig, in einer Vorschau englisch).  Jetzt schreibt der Server Datum und
  Uhrzeit in der Stationssprache und Stationszeitzone (`?timezone=`) in Seite und JSON-Feed
  (`date_label` / `time_label`); das Script zeigt sie nur noch an.  Neu unter Widgets →
  Next/Latest Shows: **Date format** mit vier Varianten (deutsch `Di., 15. Dez.` Standard,
  `Di, 15. Dez`, `Di, 15.12.`, `15.12.`), gebaut aus ICU-Skeletten
  (`Application_Model_WidgetDateFormat`, neue Klasse - `composer dump-autoload`).  Manual
  WIDGETS ×4 (aa7e9087).
- **Widget Track History: Scrollbalken und Knopftext (2026-11-10)** — Befund 2026-11-10: mit
  größerer Pagesize wuchs das Widget über die iframe-Höhe hinaus (`min-height: 100vh`, der
  Einbettungscode setzt `scrolling="no"`), untere Zeilen und der „Load more"-Knopf waren
  abgeschnitten.  Jetzt hat das Widget genau die iframe-Höhe, die Liste scrollt mit eigenem
  Balken, Kopfzeile und Knopf bleiben sichtbar.  Neu unter Widgets → Track History: **Load
  more button text** (leer = übersetzter Standard); „Load more" ist jetzt übersetzt
  (DE/FR/ES, wirksam nach dem nächsten Apache-Neustart).  Manual WIDGETS ×4 (58940f8e).
- **Widgets auf der Stations-Webseite (2026-11-10)** — Befund 2026-11-10: Firefox und Brave
  zeigten auf der Webseite statt der eingebetteten Widgets einen Platzhalter.  Der
  öffentliche HTTPS-Host sendete seit dem Go-live (2026-10-04) für alles
  `X-Frame-Options: SAMEORIGIN`, auch für `/embed/`.  Jetzt ersetzt er ihn für `/embed/`
  durch `Content-Security-Policy: frame-ancestors 'self' <Seiten>`, sobald
  `RT_EMBED_ANCESTORS` in `config/apache-site.conf` gesetzt ist; die Studio-Oberfläche
  bleibt `SAMEORIGIN`.  Erkannt wird `/embed/` an der ursprünglichen Anfragezeile
  (`THE_REQUEST`), weil ein `<Location>` nach der Umleitung auf `index.php` nicht mehr
  greift.  Manual WIDGETS §13 in vier Sprachen (zweite Bedingung: die CSP der Webseite
  muss `frame-src` für den RASTATIME-Host erlauben), GO_LIVE_HTTPS (1d30f12b).
- **Live Text Info nach einem Liquidsoap-Neustart (2026-11-10)** — Befund 2026-11-10: die
  Live-Text-Datei blieb seit 2026-11-09 14:07 auf demselben Stand.  Ein frisches Liquidsoap
  startet mit `livetext_enabled = false`; PLAYOUT schickt nach einem erkannten Neustart die
  Stream-Label-Werte erneut, merkte sich beim Live-Text-Schalter aber den alten Stand und
  schickte ihn nicht wieder - Live Text blieb bis zum nächsten PLAYOUT-Neustart aus (der
  geplante Liquidsoap-Neustart 2026-11-09 14:21 hat es ausgelöst).  Jetzt wird auch der
  Live-Text-Stand beim Neustart vergessen und beim nächsten Refresh neu gesetzt (1d0c4c61).  Test
  (899 grün).
- **Stream-Titel, Live Text und Off-Air-Text an Übergängen (2026-11-09, Go Stufe 1+2
  2026-11-09)** — Befund 2026-11-07/08: der erste Titel nach einer Sendungsgrenze hatte oft
  keinen Stream-Titel, und während der BBC-Slots stand „Back on air soon".  Statistik
  2026-11-03..09 (jede Queue-Übergabe gegen Icecast /admin/metadata): Überblendungen mit
  neuem Titel zuerst 0 von 1346 verloren, Jingle-Abfolgen ohne Überblendung 447 von 813,
  Show-Formen 56 von 141, erster Titel nach Webstream/Line-in 72 von 93.  Alle drei Ausgänge
  zeigten dieselbe Metadaten-Historie, der Verlust lag in der gemeinsamen Kette.
  **Stufe 1:** Die Bus-Übergänge (`bus_transition`, `bus_dj`, `bus_instant`) mischen den
  neuen Arm zuerst - `add` reicht nur die Metadaten seiner ersten Quelle weiter.  Damit
  kommt der erste Titel nach Webstream/Line-in an, und die Off-Air-Marke des auslaufenden
  Datei-Arms überschreibt den Sendungsnamen eines startenden Webstreams nicht mehr.  Klang
  unverändert.  In einer Replik (zweite Liquidsoap-Instanz 2.4.6 aus den Live-Blöcken)
  nachgestellt: vorher 0 von 3, nachher 3 von 3.  **Stufe 2:** Metadaten-Wächter in der
  Übergangsfunktion - eine Sekunde nach dem hörbaren Start des neuen Titels prüft er, ob
  dessen Paket den Bus erreicht hat, speist es sonst nach und schreibt
  `[rt_meta] <Titel> (rid N): no packet on the bus ... (crossfade output: yes/no) -
  re-inserted` ins Liquidsoap-Log; ein neuerer Titel wird nie überschrieben (rid steigt).
  Der Verlust bei Abfolgen ließ sich in der Replik nicht nachstellen, die Logzeile zeigt live,
  wo das Paket verschwindet.  Replik: ohne Verlust kein Nachspeisen, mit künstlich
  verschluckten Metadaten jeder Titel nachgespeist.  Tests 898 grün, `liquidsoap --check`
  bestanden.  Wirksam nach PLAYOUT-Neustart (geplanter Liquidsoap-Neustart an der nächsten
  Titelgrenze).  ARCHITECTURE §23.102, BACKLOG.  Commit `e45801be`.
- **Library: Spaltenauswahl und Standard-Sortierung zeigten auf falsche Spalten
  (2026-11-08)** — Die festen Indizes aus LibreTime 4.5 (35 = Actions, 29 = Sortierung) waren
  mit jeder neuen Spalte verrutscht: die Spaltenauswahl ließ *Website* aus, *Actions* ließ
  sich ausblenden. Jetzt nach Spaltennamen. Der Spaltentitel *Expiry Date* hatte keinen
  JS-Text und blieb unübersetzt. Commit `bb123875`.

- **Edit Track schloss sich auch, wenn das Speichern abgelehnt wurde (2026-11-08)** — Der
  Tab ging sofort nach dem Absenden zu, ein ungültiges Feld (etwa ein Datum im falschen
  Format) ging ohne Hinweis verloren. Jetzt schließt er erst nach erfolgreichem Speichern;
  eine Ablehnung nennt die Gründe über den Feldern. Die Mehrfachbearbeitung nennt die Gründe
  ebenfalls statt nur „could not be saved". Commit `5542c828`.

- **Import Folder: Dateien mit einem Änderungsdatum in der Zukunft blieben liegen
  (2026-11-07)** — Sechs Dateien, die eine Quelle mit ihrem Sendedatum gestempelt hatte
  (Tage in der Zukunft), behielten dieses Datum beim Kopieren in den Import-Ordner. Die
  60-s-Ruheprüfung rechnete mit einer negativen Wartezeit, die Statuszeile meldete „still
  being copied", und importiert worden wären sie erst an diesen Daten. Jetzt misst die
  Prüfung bei einem Zukunftsdatum ab dem Zeitpunkt, an dem die Datei im Ordner angelegt
  wurde (`LocalImportScanTask::quietReference`, Windows: Erstellzeit). Eine laufende Kopie
  bleibt geschützt, weil sie beim Schreiben ein frisches Änderungsdatum trägt (mit robocopy
  gemessen). Ohne lesbare Erstellzeit wartet die Datei weiter und steht in der Statuszeile
  als „with a modification date in the future". Handbuch LOCAL_MACHINE ×4, Architektur
  §23.12. Proben `C:/Temp/optd/import_future_date_probe.php` (12/12) und
  `import_future_scan_probe.php` (scanOnce im Temp-Ordner). Commit `63733460`.

## [1.3.0] - 2026-11-07

### Changed

- **People Involved zählt Personen statt Episoden: Hosts einmal, Gäste je Episode
  (2026-11-07, Operator-Vorgabe)** — Für die Jahresbilanz geht es um eindeutige Personen.
  Bisher zählte der Show-Wert einmal je Sendung, und ein Episoden-Wert *ersetzte* ihn für
  diese Episode. Neu: das Feld im Show-Formular (Edit Show → What, unter *Own production*)
  heißt **Hosts involved** (vorher *Number of involved people*) und zählt einmal je Sendung
  und Jahr, egal wie viele Episoden liefen. Das Feld in *Archive Online* heißt **Guests
  involved** (vorher *People involved*) und zählt je Episode zusätzlich. **People
  involved = Hosts + Gäste.** „Repeat of"-Sendungen stehen weiter mit Merkmal in der Liste,
  zählen aber nichts (ihre Personen zählen beim Original) und gelten nie als „ohne Wert"
  (vorher 19 Sendungen ohne Wert, davon 15 Wiederholungen; jetzt 4).
  Analytics → People Involved: Summen *Hosts involved (once per show)*, *Guests involved
  (per episode)*, *People involved*; Spalten Hosts / Guests / People statt *Episodes with own
  value* / *Participations*; CSV gleich aufgebaut. Archive Online: Platzhalter 0, Hinweis
  „Hosts of the show: N". Keine Migration (cc_show_archiving.participants = Hosts,
  cc_episode.participants = Gäste); bisher hatte keine Episode einen eigenen Wert, die Zahlen
  bleiben also gleich (2026: 46 Hosts, 0 Gäste, 46 People involved). Neue Texte DE/FR/ES,
  Handbuch ARCHIVING §6 / ANALYTICS §6 / CALENDAR ×4, Architektur §23.97. Proben
  `participants_report_probe.php`, `participants_guest_probe.php` (Gäste in zurückgerollter
  Transaktion: 1 Host + 3 + 2 Gäste = 6, Wiederholung 0), Live-Prüfung Seite, CSV,
  Show-Formular und Episoden-Dialog (200). Übersetzungen nach Apache-Neustart. Commit
  `38355907`.

- **Apache: warmer php-cgi-Pool (2026-11-06, Go 2026-11-06)** — Beim Library-Feed fiel
  auf, dass mod_fcgid Schübe paralleler Anfragen in 1-s-Stufen bedient: eine Anfrage ohne
  freien php-cgi schläft eine Sekunde, ein neuer Prozess braucht ~1 s zum Start, und
  `FcgidIdleTimeout 60` räumte den Pool nach einer ruhigen Minute auf drei zurück (5
  parallele Abrufe: zwei in 0,1 s, drei in 1,2 s; 66 Cover kalt in Wellen bis 5,3 s).
  httpd.conf: `FcgidMinProcessesPerClass 8`, `FcgidIdleTimeout 300` (Sicherung
  httpd.conf.bak-2026-11-06, `httpd -t` OK, Dienst 20:12 neu gestartet, Login 200 in
  0,1 s; nach 100 s Leerlauf standen 6 statt 3 Worker, je ~42 MB).  INSTALL_APACHE.md
  gleichgezogen.  Hinweis: ein Schub, der größer ist als der warme Pool, wartet
  weiterhin eine Sekunde - der Pool wächst nur bei Bedarf und bleibt dann bis zu fünf
  Minuten stehen.  Commit `d5092f55`.

- **Library-Feed schneller und schlanker (2026-11-06, Go 2026-11-06)** — Der
  Dashboard-Tab „Tracks" lud mit 100 Zeilen in 1,26 s und zog 330 KB je Draw, davon
  72 % Cover als Data-URIs; ohne Hash in der URL kamen zwei identische Feeds.  Drei
  Hebel: (1) `UNION ALL` statt `UNION` (die Dedupe-Sortierung über 25.000 Zeilen × 39
  Spalten konnte nie etwas zusammenlegen, jede Zeile trägt id + ftype) und die
  Teaser-Spalte als gruppierter `LEFT JOIN` statt skalarer Unterabfrage je Dateizeile
  — Standardseite 178 + 176 ms → 46 + 39 ms, Join auf allen 24.962 Dateien identisch
  mit der Unterabfrage (51 Teaser, 0 Abweichungen).  (2) Cover als cachebare URL
  (`library/artwork?id=&size=&v=`, neue Action, `v` aus Pfad + mtime, ein Jahr
  `immutable`, 304 bei If-Modified-Since, No-Cover-Bild statt leerer Antwort,
  PHP-Session-Header `Pragma`/`Expires` entfernt) statt 3,6-KB-Data-URI je Zeile:
  Feed 339 → 92 KB, beim zweiten Draw kommen alle 66 Cover in 19 ms aus dem Cache.
  (3) Beim Öffnen ohne Hash `history.replaceState('#tracks')` statt `location.hash`
  (kein hashchange → kein zweiter Draw) und die Spaltenprofile reisen mit dem
  Tabellen-Layout in einer Antwort (`rtColumnProfiles`) statt in einer zweiten
  synchronen Anfrage, die hinter dem laufenden Feed bis ~1,1 s auf einen freien
  php-cgi-Prozess wartete.  Gemessen auf der Maschine: Seitenaufruf 1,26 s → 0,70 s,
  ein Feed, 92 KB.  Nebenbefund: mod_fcgid bedient einen Schub paralleler Anfragen
  in 1-s-Stufen, sobald die warmen Worker ausgehen (BACKLOG).  ARCHITECTURE §23.93.
  Commit `a59aa072`.

- **Sendungsgrenze ohne „Allow delayed start": Vorgänger endet an der Grenze (2026-11-06,
  Go 2026-11-06)** — Bisher wurde ein Vorgänger an der Sendungsgrenze nur geschnitten,
  wenn er mehr als Crossfade-Puffer 3 s + 1,5 s Toleranz Rest hatte; darunter spielte die
  Show-Form seinen Schwanz zu Ende und die Folgeshow begann bis zu ~4,5 s zu spät.  Jetzt
  gilt die Operator-Regel: Vor einer Show OHNE „Allow delayed start" wird der Vorgänger
  an der Grenze beendet.  Das Playout misst beim Queue-Ahead den Überlauf (Engine-Rest,
  Zeilen als Rückfall) und meldet ihn als `rt_cut`; die Show-Form spielt den Schwanz bis
  0,3 s vor der Grenze, blendet 0,3 s aus und startet den Folgetitel genau zur Grenze;
  Überläufe > Puffer schneiden mit 0,3-s-Fade (show_skip), Toleranz 0,3 s.  Vor einer
  Show MIT dem Flag bleibt das bisherige Verhalten.  Neu dafür: API `Show.allow_delayed_start`
  im Payload, `FileEvent.allow_delayed_start`, Mode-String `<shape>/<nofade>/<overlap>/<cut>`.
  Tests 889 grün, Template per `liquidsoap --check` geprüft.  Wirksam nach Neustart
  **API zuerst** (sonst gelten alle Grenzen als strikt), dann PLAYOUT (rendert
  rastatime.liq, geplanter Liquidsoap-Neustart an der nächsten Titelgrenze).  Manual
  DELAYED_START §7 ×4, ARCHITECTURE §23.92.  Commit `9369725e`.  Live seit 2026-11-06 13:51;
  Grenzen 14:00 und 14:07 ohne Überlauf, Mode-String mit Schnittwert 0.0 im Liquidsoap-Log.
- **Sendungsgrenze: eine Sendung beginnt nie vor ihrer Startzeit (2026-11-07, Go Option B
  2026-11-07)** — Befund an der Grenze 00:00: die Zeilen der Vorgängersendung endeten 3 s vor
  der Grenze (Autoloading-Rest), das Queue-Ahead ließ `cross` am Audio-Ende des Vorgängers
  übergeben, die neue Sendung lief 3 s zu früh.  Operator-Regel: nie früher, lieber Stille.
  Das Playout misst beim Queue-Ahead jetzt auch die Lücke zwischen dem Audio-Ende des
  Vorgängers und dem Zeilenstart des Nachfolgers (Engine-Rest, Zeilen als Rückfall) und
  meldet sie als fünfte Mode-Komponente (`show/-/-/0.00/3.00` -> `var.set rt_hold`); die
  Show-Form wird zu Fade-out, Stille in Länge der Lücke, neuer Titel genau auf der Zeile.
  Gilt an jeder Sendungsgrenze Datei -> Datei, mit und ohne „Allow delayed start"; Toleranz
  0,3 s wie beim Schnitt; innerhalb einer Sendung bleibt es lückenlos.  Liegt der Vorgänger
  beim Queue-Ahead schon in seinem Schwanzfenster (Lücke > ~4 s), wird der Nachfolger nicht
  gequeued und startet den normalen Weg auf seiner Zeile (Stille in der Lücke, ohne
  Show-Fade-out).  Die Kettenverzug-Buchführung rechnet die gehaltene Stille heraus (vorher
  stand bei verschluckter Lücke der Klemmwert -1,00 im Log).  Tests 901 grün, Template per
  `liquidsoap --check` am Live-Skript geprüft.  Wirksam nach PLAYOUT-Neustart (rendert
  rastatime.liq, geplanter Liquidsoap-Neustart im nächsten ruhigen Moment; nicht von Hand
  starten).  Manual DELAYED_START §7 ×4, ARCHITECTURE §23.94, BACKLOG.  Commit `674463f5`.

### Fixed

- **Sendungsgrenze: Schnitt und Haltezeit nach den Zeilen statt nach dem Engine-Rest (2026-11-07,
  Befund 08:07/08:15)** — Erste Live-Grenzen mit der Haltezeit: um 08:07 errechnete das
  Queue-Ahead 3,07 s Stille, die Zeilen sagten 0,95 s - die Sendung begann rund 2 s zu spät; um
  08:15 lief die Kette dadurch ~2-3 s hinter den Zeilen, und der strikte Schnitt griff trotzdem
  nicht (Schnittwert 0,0).  Ursache: `<queue>.remaining` misst an der Request-Queue, die der
  `cross`-Operator um seinen Puffer (~3 s) vor dem Sendeton liest - innerhalb von Sendungen steht
  seit je „engine 0,2-0,8 s, rows said 2,6-3,2 s" im Log.  Haltezeit zu lang, Überlauf um
  denselben Betrag unterschätzt (darum war der Schnittpfad seit 2026-11-06 nie ausgelöst
  worden).  Jetzt rechnen `_boundary_cut` und `_boundary_hold` mit dem Zeilenmodell
  `_file_audio_end` (Zeilenstart + Clip + Kettenverzug), der Engine-Rest fließt dort nicht mehr
  ein; der Schwanzfenster-Guard ebenso.  Tests 895 grün.  Wirksam nach PLAYOUT-Neustart
  (Template unverändert, kein Liquidsoap-Neustart).  ARCHITECTURE §23.96, BACKLOG.  Commit `f8da7d35`.
  Live seit 2026-11-07 10:26; Abnahme bestanden: 12:00 Haltezeit 0,6 s nach Zeilen -> Kette 0,00 s,
  12:07 -0,04 s, 12:15 Lücke 0,05 s -> keine Haltezeit, Übergabe pünktlich (vor dem Fix um 10:00
  und 10:07 noch 3,0 s Haltezeit und Kette 2,8-3,0 s spät).
- **Mehrfach-Löschen in der Library: 2 s je Datei und kein Busy-Hinweis (2026-11-06,
  Go 2026-11-06)** — 66 Dateien brauchten heute 214 s, ein 52er-Block 101 s in einem
  POST (FcgidIOTimeout 120 s).  Ursache: die Lösch-Sperre „noch von einer unbefüllten
  Wiederholung gebraucht" (`RepeatFillService::neededByPendingRepeat`) filterte über
  einen LEFT JOIN mit OR und ließ den Planer alle 18.113 Instanzen samt korrelierter
  „letzte Instanz"-Unterabfrage durchgehen: 1,8-2,0 s je Datei.  Der Filter läuft jetzt
  als EXISTS über die indizierten cc_schedule-Spalten (Datei und Stream): 1970 ms ->
  33 ms im Mittel, Ergebnisse auf 75 Ids identisch.  Dazu ein sichtbarer Busy-Zustand
  im Library-Löschen: Processing-Overlay der Tabelle, Knopftext „Deleting N item(s)…",
  Fortschritts-Cursor, Meldung bei Fehler/Zeitüberschreitung (vorher blieb der Knopf
  nur stumm deaktiviert).  Manual LIBRARY ×4, Strings de/fr/es.  Commit 7c28fe02.
- **Auto-DJ-Fill-Pass: parallele Scheduler-Transaktionen sperrten sich gegenseitig (2026-11-07,
  Go (c)+(b) 2026-11-07)** — Befund 2026-11-06 16:07-16:13 (Deutung am 2026-11-07 korrigiert,
  kein Operator-Eingriff): das Autoloading der 17:07-Sendung lieferte nichts (ihre
  Autoloading-Playlist ist leer, 480 s frei), der Fill-Pass („Automatically fill any show")
  hängte die Auto-DJ-Playlist an - und weil die Sendung *verknüpft* ist, schrieb der Scheduler
  die Zeilen in alle 429 künftigen Instanzen bis Januar 2028 (1.092 „adjusting"-Zeilen, 5,5 min
  Transaktion).  Der Task-Manager-Lock läuft nach 30 s ab, also starteten weitere Zyklen
  parallele Fill-Pässe derselben Sendung; die setzen `cc_files.is_scheduled` auf überlappenden
  Dateien in verschiedener Reihenfolge -> viermal `40P01 Deadlock detected` / `40001
  Serialization failure`, bis der letzte Durchlauf 16:13:11 gewann.  Dieselbe Kollision trifft
  genauso einen Drop des Operators, der zeitgleich an der Sendung arbeitet.  Jetzt (c): jede Scheduler-Transaktion (einfügen, verschieben, entfernen,
  Autoloading-Build) sperrt als Erstes die Zeilen der betroffenen Sendungsinstanzen (verknüpfte
  Sendung: alle künftigen Instanzen) in Id-Reihenfolge; ein zweiter Bearbeiter wartet.  Der
  Fill-Pass wartet nicht (`FOR UPDATE NOWAIT`), lässt eine Sendung in Bearbeitung in Ruhe
  (`Scheduler::ERR_INSTANCE_BUSY`, Info-Zeile statt Warnung) und kommt in der nächsten Minute
  wieder.  Und (b): vor jedem Setzen von `is_scheduled` werden die Dateizeilen in
  Id-Reihenfolge gesperrt (`Scheduler::lockFilesInOrder`, auch in
  `StoredFile::updatePastFilesIsScheduled`), damit zwei Bearbeiter verschiedener Sendungen
  mit derselben Datei sich nicht verklemmen.  Probe mit zweiter Verbindung
  (C:/Temp/optd/fill_lock_probe.php): Skip-Modus 55003 nach 10 ms, Normalmodus wartet,
  nach Freigabe sofort durch, `addPlaylistToShow(skipIfBusy)` ohne offene Transaktion.
  Live ohne Neustart (OPcache aus).  Manual AUTO_DJ §4 ×4, ARCHITECTURE §23.95, BACKLOG.  Commit `9231a211`.

- **Firewall-Wächter sperrte den Operator aus: CSRF-Abweisung eines veralteten Tabs
  (2026-11-06, Go 2026-11-06)** — Ein Kalender-Tab, dessen Sitzung sich geändert hatte
  (Neu-Login in einem anderen Tab), fragte minütlich den event-feed ab, bekam 52 × 403
  „CSRF token mismatch" und der Wächter sperrte die WAN-Adresse des Operators um 10:47
  für 24 h (VNC und Web-UI von außen weg, LAN und Playout unberührt).  Jetzt: ein
  vorhandenes, aber falsches Token (veralteter Tab) antwortet **401** mit Header
  `X-RASTATIME-Refused: csrf-stale`, das der Wächter wie „nicht angemeldet" ignoriert
  und das der globale ajaxError-Handler (common.js) in „alle Polls stoppen" umsetzt; ein
  fehlendes Token bleibt 403 (`csrf-missing`), stoppt die Polls aber ebenfalls.  Live mit
  falschem, fehlendem und richtigem Token geprüft (401 / 403 / 200).  Entsperren:
  System Status → Blocked addresses oder `rt-blocks.ps1 -Unblock <ip>`; feste Adressen
  unter Allowed addresses.  Commit `6f84d866`.

- **Smart Block: Minuten-Feld bei mehreren offenen Dialogen (2026-11-06)** — Die Kästchen
  „Exclude tracks played lately" / „Exclude artists played lately" blendeten die
  Minuten-Zeile nur im ERSTEN geöffneten Smart Block ein; bei weiteren offenen Dialogen
  trafen die id-Selektoren den falschen.  Jetzt auf den aktiven Tab begrenzt
  (`smart_blockbuilder.js`, `activeTab.find`).  Live mit zwei Dialogen geprüft.  Commit `553c942a`.

- **Startseite: Textfarbe je Browser (2026-11-06)** — Wochenprogramm und Player auf der
  Radio-Startseite liefen im Widget-Thema „auto" und folgten dem Farbschema des
  Browsers; im Hell-Modus stand dunkler Text auf dem dunklen Foto.  Beide iframes sind
  jetzt auf `theme=dark` festgelegt (`index/index.phtml`).  In beiden Schemata geprüft.  Commit `a1deb9ee`.

## [1.2.0] - 2026-11-05

### Added

- **Webstream-Puffer je Stream (2026-11-05, Go 2026-11-05)** — Webstream-Dialog:
  **Buffer (s)** und **Buffer max (s)** mit Hilfe-Symbol-Tooltips (leer = Standard
  5 s / 10 s), Import/Export `webstreams.csv` mit den Spalten `bridge_seconds` /
  `bridge_max_seconds`.  Das Playout setzt `var.set webstream.bridge` /
  `webstream.bridge_max` vor jedem `webstream.start`; der frische `buffer()` des
  Slots wird damit gebaut.  Hintergrund (Messung 07:00-Slot 2026-11-05): die Brücke
  füllt sich im 10-s-Vorlauf bis `max`, Verzug am Tor = Server-Burst 3,6 s + max
  (13,8 s heute); `max_buffer` von input.http ist kein Hebel (Generator verwirft
  nichts).  Migration 0079 (zwei NULL-Spalten an cc_webstream; Legacy toleriert
  das Fehlen).  Manual WEBSTREAMS §6a ×4, ARCHITECTURE §23.88.  Wirksam: Legacy
  sofort, API/PLAYOUT nach Neustart (PLAYOUT rendert rastatime.liq neu →
  LIQUIDSOAP-Neustart).  Commit `8d8d90c9`.
  Abnahme 2026-11-05 11:00 (Testshow, BBC News mit Buffer 3 / max 5, Playout-Log
  „bridge=3.0s/5.0s (per stream)"): Verzug 8,6 s statt 13,8 s wie vorhergesagt,
  Bulletin 4 s nach dem Einstieg statt 8,5 s, Ausstieg 0,4 s nach der Pause.
  Migration 0079 live 10:2x, Dienste neu gestartet.

- **Manual-Kapitel API (2026-11-05)** — `docs/manual/API.md` in EN/DE/FR/ES: wer was lesen
  darf, der Schalter „Public RASTATIME API" und die Widgets, die öffentlichen
  Lese-Endpunkte der Legacy-API mit Parametern, die offenen v2-Endpunkte samt
  now-playing-Form, Swagger nach Login, Api-Key-Nutzung und die Regel „Schlüssel nie
  weitergeben", curl-Beispiele, FAQ.  TOC in allen vier USER_MANUAL.md.

### Changed

- **README überarbeitet (2026-11-05)** — Block „What is different from LibreTime“ entfernt (Operator-
  Wunsch); stattdessen Funktionen von heute (Planung, Befüllung, Playout, Quellen/Ausgänge,
  Library, Archivierung/Auswertung, Betrieb), Voraussetzungen wie im Betrieb (PostgreSQL 17,
  PHP 8.3+, Liquidsoap 2.4.6, Icecast 2.5.0, FFmpeg), Getting started als Kurzfassung mit
  Verweis auf INSTALL.md, Upgrade-Hinweis (Dienste vor `pip install` stoppen — der laufende
  Analyzer sperrt seine EXE, 2026-11-04), die acht Dienste, Doku-Übersicht, aktuelles
  Repo-Layout und `scripts\run_tests.ps1`.  Commit `eadec826`.

### Fixed

- **API: `/api/v2/now-playing` liest den Sendeplan (2026-11-05, Go 2026-11-05)** — Der
  Endpunkt las ein prozessinternes Singleton, das im Betrieb (Playout und API als
  getrennte Dienste) nie gefüllt wird, und meldete immer „nichts läuft".  Jetzt aus
  der Datenbank wie die Widgets: laufende Schedule-Zeile (Datei, Webstream oder
  Line-In) mit Credit-Feldern, laufende Sendung, nächster Titel, Quelle (scheduled /
  live_dj / master_dj vom Playout-Zustand), immer HTTP 200, bei Fehlern die
  Leerlauf-Form.  Tests `tests/unit/api/test_now_playing_view.py`.  Wirksam nach
  API-Neustart.  ARCHITECTURE §23.91.  Commit `0979ba9b`.

- **Playout: Neustart-Erkennung und Uhr-Sanity nach dem 11:00-Vorfall (2026-11-05, Go
  2026-11-05)** — Drei Schutzmechanismen gegen eine doppelt gespielte Datei nach einem
  ungeplanten Liquidsoap-Neustart: (1) jeder Telnet-Reconnect lässt den
  Neustart-Detektor binnen einer Sekunde laufen (statt beim 2-Minuten-Poll, 10:30:
  84 s zu spät); (2) der Detektor fragt die frische Instanz, was sie spielt
  (`scheduled.remaining` + `request.metadata`), und übernimmt die laufende Anfrage,
  wenn es das geglaubte Element ist, statt eine Catch-up-Kopie dahinter zu pushen
  (Queue wird geleert); (3) PLAY schneidet auf die Zeile, wenn der Engine-Rest weder
  zum Vorgänger noch zum Nachfolger passt (Nachfolger-Clip + 20 s Spiel;
  11:00:00: 265 s vor einem 9,9-s-Jingle).  Tests `test_restart_adopt.py` (9),
  Suite 885 grün.  Kein Liquidsoap-Neustart nötig, PLAYOUT-Neustart genügt.
  ARCHITECTURE §23.89.  Commit `439252a9`.  Abnahme 2026-11-05 12:35 (manueller
  Liquidsoap-Neustart mitten in einer 60-min-Datei): Erkennung 12:35:14, Catch-up bei
  +1207 s um 12:35:16, Ton nach ~5 s zurück.  Zweite Probe 13:14:55 (Neustart 3 s nach
  dem Queue-Ahead, an der Sendegrenze): Erkennung per Telnet-Reconnect 1,3 s nach dem
  PLAY, Catch-up +4,9 s, Ton 13:15:05, nur eine Anfrage in der Queue.

### Security

- **Öffentliche Lese-API: Metadaten-Whitelist und Schema-Sperre (2026-11-05, Go
  2026-11-05)** — `/api/live-info`, `/api/live-info-v2` (mit „Public RASTATIME API")
  lieferten die komplette cc_files-Zeile des laufenden Titels (filepath, owner_id,
  md5, comments, lyrics, import_status, …); jetzt nur noch Credit-Felder
  (`WidgetHelper::PUBLIC_TRACK_FIELDS`).  `/api/shows` ohne Autoloading-/Intro-/
  Outro-IDs (`PUBLIC_SHOW_FIELDS`).  OpenAPI-Schema und Swagger-UI unter
  `/api/v2/schema` nur noch mit Login (IsAuthenticated; Api-Key gilt für die
  Endpunkte, nicht für die Doku).  Widgets unverändert (eigene now-playing-data).
  Wirksam: Legacy sofort (live geprüft), Schema nach API-Neustart.  ARCHITECTURE
  §23.90.  Commit `1d4be827`.


## [1.1.0] - 2026-11-04

### Added

- **Archivierung: Archiv-Status-Seite (2026-11-04, Go 2026-11-04)** — Analytics →
  **Archive Status** (Programm-Manager und Admins): laufende und wartende Uploads mit
  Fortschritt (aktualisiert sich selbst), was das automatische Archivieren in den
  nächsten 7 Tagen vor sich hat (fällig um, wartet worauf, was der Sendung noch fehlt,
  ausgeschlossen), Probleme der letzten 30 Tage (gescheitert, unklar, aufgegeben — von
  Hand und automatisch) und der Verlauf aller Uploads mit Filter (Jahr, Monat, Status,
  gestartet von, Sendung) und CSV.  Aktionen: **Cancel** nur für wartende Uploads
  (läuft er schon, bleibt er unberührt), **Archive again** (nach „unklar“ mit
  Rückfrage), **Link post…**.  Der Warnhinweis verlinkt auf die Seite.  Keine
  Migration, kein Neustart.  Manual ARCHIVING §7 + ANALYTICS ×4, ARCHITECTURE §23.86.
  Wirksam: Legacy sofort, Texte DE/FR/ES nach Apache-Neustart.  Commit `399360e8`.

- **Edit Instance: Autoloading je Episode (2026-11-03, Go 2026-11-03, Regel „nur vor der Befüllung“)** —
  Der Abschnitt Autoloading Playlist ist im Instanz-Formular bearbeitbar:
  Häkchen „Use the show's autoloading settings“ (vorangekreuzt), abgewählt
  gelten Playlist, Wiederholung, Intro und Outro nur für diese Episode (auch
  „kein Autoloading“). Befüllte Episoden zeigen einen Hinweis und bleiben
  gesperrt. Migration 0078 (`cc_show_instances.autoplaylist_override`,
  `autoplaylist_id`, `autoplaylist_repeat`, `intro_playlist_id`,
  `outro_playlist_id`), Leser tolerant über `to_jsonb`, die
  Befüllungs-Abfrage löst Instanz → Sendung auf. Manual CALENDAR §3 +
  AUTOLOADING_PLAYLISTS ×4, ARCHITECTURE §23.85. Migration 0078 live
  2026-11-04 08:36 (Operator-Backup). Abnahme 2026-11-04 (Route Rock 11:30
  mit eigener Playlist, nach dem Fix `c08967ca`). Commit `c6a40677`.

- **Alarme per E-Mail (SMTP) und Telegram, Stufe 1 (2026-11-03, Go 2026-11-03)** —
  Settings → Alerts (Admins): Hauptschalter, Dead-Air-Schwelle, Erinnerung,
  Dienste, Preflight, SMTP (STARTTLS/SSL/keine, Anmeldung, Passwort nur
  schreibbar), Telegram (Bot-Token nur schreibbar, Chat-IDs), Testknöpfe.
  Dead Air: `blank.detect` auf dem Sendebus in rastatime.liq meldet
  `/audio-event` ans Playout (Stille unter -50 dB länger als N s, Entwarnung
  nach 2 s Ton); Dienste minütlich (API, Apache, Icecast per HTTP, Analyzer
  und Worker per `sc query`, zwei Fehlversuche), Preflight-Warnungen je Typ;
  der API-Dienst überwacht das Playout (`/source-state` oder `sc query`).
  Gemeinsamer Kern `rastatime_shared.alerts` (Zustandsautomat, Erinnerung,
  20/h je Kanal, Unterdrückung 180 s bei geplanten Neustarts), Playout-Monitor,
  API-Wächter. Manual SETTINGS §6 ×4, ARCHITECTURE §23.84, 28 Tests.
  Wirksam nach PLAYOUT- und API-Neustart (Apache für die Übersetzungen).
  Abnahme 2026-11-04: Dead Air erzeugt, E-Mail angekommen; Telegram-Test
  nach dem TLS-Fix `67a09305` erfolgreich.
  Commit `a5bdc4da`.

- **Jahresbericht: Sendeminuten der Eigenproduktionen + Teilnehmende auf einer Seite (2026-11-03, Go 2026-11-03)** —
  Häkchen „Own production“ in Edit Show → What (Vorlagen und Import/Export
  tragen `own_production`), Migration 0077 (`cc_show.own_production`, Leser
  tolerant über `to_jsonb`). Analytics → „Yearly Report“ (ersetzt den
  Menüpunkt Participants, die Seite bleibt erreichbar): Minuten der
  markierten Sendungen je Jahr, Erstausstrahlungen und Wiederholungen
  („Repeat of show“) getrennt, Monatstabelle, nicht markierte Sendungen
  ausgegraut als Kontrolle, CSV; darunter die Teilnehmenden-Übersicht der
  Archivierung mit Links. Geplante Dauer der gesendeten Instanzen
  (Senderzeit, beendet, nicht gelöscht, keine alte Rebroadcast-Instanz).
  Manual ANALYTICS / CALENDAR / IMPORT_EXPORT ×4, ARCHITECTURE §23.83.
  Migration 0077 live 2026-11-04 08:36 (Operator-Backup). Abnahme 2026-11-04:
  Häkchen gesetzt, Jahresbericht zeigt die Minuten korrekt. Commit `05f74cc3`.

- **Archivierung: Hinweis „Sendung ohne Beschreibung“ (2026-11-03, Operator-Wunsch nach der
  Abnahme)** — Ist im Abschnitt **Archiving** der Sendung **Archive automatically** angehakt
  und hat die Sendung keine Beschreibung, steht darunter ein Hinweis: Jede Episode braucht
  dann eine eigene (Episode... im Kalender), sonst wartet die Automatik darauf.  Bei der
  Abnahme wartete die erste automatische Episode genau deshalb.  Nur ein Hinweis, keine
  Sperre; er folgt dem Kästchen und dem Beschreibungsfeld ohne Neuladen.  Commit `52689ff6`.
- **Archivierung Stufe 3: automatisch archivieren (2026-11-03, Operator-Go)** — Im
  Abschnitt **Archiving** der Sendung neu **Archive automatically** (ab Werk aus): Der
  Worker stellt jede neue Episode nach einer Wartezeit (Settings → CBA Accounts, Standard
  30 Minuten nach dem Ende) mit der Aufzeichnung in die Upload-Warteschlange, mit der
  Sichtbarkeit der Sendung.  Nie automatisch: Episoden vor dem Einschalten (nichts wird
  nachgeholt), Wiederholungen, „Nicht automatisch archivieren“, schon archivierte oder von
  Hand gestartete Episoden, Aufzeichnungen unter der halben Sendungslänge.  Fehlt etwas,
  wartet die Episode bis zu 24 Stunden und wird dann mit Grund übersprungen.  Der Dialog
  **Episode...** zeigt, was die Automatik vorhat; gescheiterte, unklare oder übersprungene
  automatische Uploads erscheinen sieben Tage lang als Warnhinweis.  Ein Ersatzprogramm
  statt einer Live-Sendung wird nicht erkannt (Operator: Automatik nur für verlässliche
  Sendungen).  Migration 0076.  Commit `a82b14aa`.
- **Archivierung Stufe 2: Episoden von Hand auf cba.media archivieren (2026-11-03,
  Operator-Go)** — Nach der Antwort der CBA wird jede Sendung unter einem eigenen
  CBA-Benutzer archiviert (HTTP Basic mit Benutzername und WordPress-Anwendungspasswort).
  Neu: **Settings → CBA Accounts** (nur Admins: Konten, Passwort nur setzbar,
  „Test connection“, Upload-Grenze Standard 4 Mbit/s, weil die Leitung auch die
  Hörer-Streams trägt); im Abschnitt **Archiving** der Sendung CBA-Konto, Sichtbarkeit,
  Thema als Liste (täglich von cba.media geholt) und die Lizenz-Matrix als Tooltip;
  im Dialog **Episode...** Produktionsdatum, „Nicht automatisch archivieren“ und der Block
  **Online archive** mit Vorab-Prüfung, **Archive online...** (Aufzeichnung oder eine
  Library-Datei MP3/OGG/Opus), Fortschritt, Link zum Beitrag und „Link existing post“
  (Admins und Programm-Manager).  **RASTATIME-WORKER** ist kein Platzhalter mehr: er lädt
  die Aufträge gebremst hoch, wiederholt nur, wenn sicher nichts angekommen ist (bis
  24 h), und wiederholt einen unklaren Upload nie von selbst, damit keine Episode doppelt
  erscheint.  Migration 0075, Handbuch-Kapitel „Archiving“ in vier Sprachen, Architektur
  §23.80.  Commit `75d03d1d`.

- **Veröffentlichung Stufe 1: Redaktionsteam, Episodendaten, Teilnehmende (2026-11-03,
  Operator-Go Stufe 1 der CBA-Anbindung)** — Vorbereitung dafür, jede Episode ohne
  Hochladen von Hand auf cba.media zu veröffentlichen, und für die jährliche Zählung der
  Mitwirkenden; hochgeladen wird noch nichts (Stufe 2).  Neu: **Settings → Editorial
  Team** (Profile mit Name, optional E-Mail und Login, aktiv/inaktiv), Abschnitt
  **Publishing** im Sendungsformular (Redaktionsteam, Teilnehmende, CBA-Podcast-ID,
  Lizenz, CBA-Themen-ID, Sprachen, Schlagworte, Standard-Teaser, AKM-Musik),
  Kalender-Kontextmenü **Episode...** auch für gelaufene Instanzen (Titel, Teaser,
  Beschreibung, Teilnehmende, optionales Episodenbild JPG/PNG bis 10 MB mit Lizenz und
  Bildunterschrift; Admins, Programm-Manager, Hosts der Sendung) und **Analytics →
  Participants** (je Sendung und Jahr, Summen, „nur ohne Wert“, CSV).  Migration 0074
  (vier neue Tabellen, bestehende unverändert), Handbuch-Kapitel „Publishing“ in vier
  Sprachen, Architektur §23.79.  Commit `f23747c5`.

### Changed

- **Kosmetik-Liste des Operators (2026-11-04)** — **Analytics:** der „Yearly Report“
  ist in zwei Menüpunkte geteilt, **People Involved** (DE Teilnehmende) und
  **Programme Minutes** (DE Sendeminuten).  **People Involved zählt nur
  Eigenproduktionen** (18 Sendungen markiert, 2026 bisher 14 gesendet).
  **Sendungsformular:** das Feld „People involved“ heißt **Number of involved
  people** und steht im Abschnitt What unter **Own production** — es erscheint erst,
  wenn das Häkchen gesetzt ist; ohne Häkchen bleibt die Zahl gespeichert, zählt aber
  nicht.  „Own production“ hat Abstand zum Text und ein Tooltip.  Im Abschnitt
  Archiving stehen Producer und Visibility (wie alle Felder) unter ihrem Label statt
  daneben (das Tooltip-Icon wurde überdeckt).  **Edit Instance** zeigt den Abschnitt
  Archiving jetzt nur lesbar mit den Werten der Sendung und einem Hinweis auf
  „Archive Online“.  **Alerts:** statt des Hauptschalters „Send alerts“ je ein
  Häkchen **Send alerts by e-mail** / **Send alerts by Telegram** oben im Block des
  Kanals; seine Felder erscheinen nur, wenn es gesetzt ist; ein eingeschalteter Kanal
  ohne Server/Absender/Empfänger bzw. Token/Chat-ID wird beim Speichern abgelehnt.
  Bisherige Einstellungen gelten weiter (beide Kanäle an).  Manual ANALYTICS §5/§6,
  ARCHIVING §3/§6, CALENDAR, SETTINGS §6, IMPORT_EXPORT ×4, ARCHITECTURE §23.87.
  Wirksam: Legacy sofort, Texte DE/FR/ES nach Apache-Neustart, Kanal-Häkchen im
  Versand nach PLAYOUT- und API-Neustart (bis dahin gilt der alte Hauptschalter =
  „irgendein Kanal an“).  Commit `df4c39e8`.  Nachtrag (Operator, gleicher Tag):
  „Number of involved people“ als schmales Feld in der Zeile des Labels, „CBA podcast
  ID“ so breit wie „Licence“ (gemessen beim Aufklappen, passt in jeder Sprache),
  Alerts-Segmente mit Rahmen und Legendenleiste wie Auto DJ (eine eigene Regel hatte
  die Leiste auf 16 px gedrückt).  Commit `fdde190b`.  Apache, PLAYOUT und API neu
  gestartet, Sichtprobe bestanden (Operator 2026-11-04).  Settings → **Alerts** steht
  seither unter **Local Machine** (vorher unter Archiving); Menütabelle in SETTINGS §1
  ×4 ergänzt.  Commit `281d0498`.
- **Archivierung: „Producers“ statt „Editorial Teams“, keine Team-Zahl mehr (2026-11-04,
  Operator)** — Die meisten Sendungen macht eine einzelne Person, nur manche ein Team.
  Oberfläche und Handbuch heißen jetzt **Producer / Producers** (DE Produzent /
  Produzenten, FR Producteur, ES Productor): Settings → Archiving, Feld im Abschnitt
  Archiving der Sendung, Dialog „Archive Online“, Spalte in Participants und
  Jahresbericht, CSV.  An cba.media geht der Name unverändert als *editor*; Tabelle
  `cc_editor_profile` und Routen bleiben.  Die Summe „Editorial teams“ entfällt in
  Analytics → Participants, im CSV (Commit `be181126`) und im Jahresbericht — gezählt
  werden nur die Menschen („People involved“).  Wirksam: Legacy sofort, Texte nach
  Apache-Neustart.  Commit `e1964fb7`.
- **Archivierung: Feinschliff nach der Abnahme (2026-11-03, Operator)** — Kalender:
  „Episode...“ heißt **Archive Online** (eigenes Wolken-Icon), der Knopf im Dialog
  **Archive online now**, „Link existing post“ hat einen Tooltip.  Sendungsformular: der
  Abschnitt **Archiving** ist wie die anderen anfangs zugeklappt, das Redaktionsteam ist
  ein Dropdown (ein Team je Sendung statt mehrerer angehakter Profile; Tabelle
  unverändert, keine Sendung hatte mehr als eines), „Contains copyrighted music (AKM)“ →
  **Contains copyrighted music**.  Settings: **Editorial Team** und **CBA Accounts** sind
  eine Seite **Archiving** (oben die Redaktionsteams für Programm-Manager und Admins,
  darunter die CBA-Konten mit Upload-Grenze und Wartezeit nur für Admins); „Profil“ heißt
  überall „Team“, auch in Analytics → Participants.  Ohne Beschreibung an Episode und
  Sendung geht der **Name der Sendung** als Text an cba.media (vorher wartete die Episode;
  Hinweis unter „Archive automatically“ entsprechend).  Wirksam: Legacy sofort, Texte
  DE/FR/ES nach Apache-Neustart, Beschreibungsregel im Worker nach WORKER-Neustart.
  Commit `3cc8fb35`.
- **„Publishing“ heißt „Archiving“ (2026-11-03, Operator)** — „Publish“ gehört in RASTATIME
  zu My Podcast; Abschnitt, Menütexte, Handbuch-Kapitel (`ARCHIVING.md`), Routen
  (`archiving/*`) und die Tabelle `cc_show_archiving` folgen dem neuen Namen.  Die
  Lizenzliste folgt der CBA-Spezifikation (ohne CC BY-SA, mit CC Sampling+), Sprachen
  nur noch aus der CBA-Liste.  „Edit Instance“ zeigt die Instanz-Beschreibung nicht mehr;
  sie wird nur noch im Dialog „Episode...“ bearbeitet.

### Fixed

- **Alarme: Telegram scheiterte an einer fehlenden Wurzel im Windows-Zertifikatsspeicher (2026-11-04, Abnahme)** —
  „Send test“ für Telegram meldete `CERTIFICATE_VERIFY_FAILED … self-signed
  certificate in certificate chain`: api.telegram.org hängt an der
  GoDaddy-Wurzel, die Windows erst bei Bedarf über seinen eigenen TLS-Stack
  nachlädt; Python liest den Speicher nur so, wie er ist (31 Zertifikate,
  Google ging, Telegram nicht). `rastatime_shared.alerts.tls_context()`
  lädt zusätzlich das certifi-Bündel (Abhängigkeit von requests, jetzt
  auch in rastatime-shared erklärt) und wird von SMTP (STARTTLS/SSL) und
  Telegram benutzt. Abnahme 2026-11-04 nach PLAYOUT- und API-Neustart:
  Telegram-Test erfolgreich. Commit `67a09305`.

- **Autoloading je Episode: Werte landeten auf der alten Instanzzeile (2026-11-04, Abnahme)** —
  Das Bearbeiten einer Einzelinstanz legt eine neue Instanzzeile an und zieht
  die alte als „modified“ zurück; die Einstellungen des Formulars wurden vor
  diesem Schritt auf die alte Zeile geschrieben und gingen verloren (Route Rock
  10:07, Playlist 639 statt 684). `AutoPlaylistManager::carryInstanceOverride`
  schreibt sie jetzt auf die neue Zeile; eine bereits befüllte Instanz gibt
  ihre Einstellungen unverändert weiter. Probe `instance_carry_probe.php`
  (Transaktion + Rollback). Commit `c08967ca`.

- **Dialog „Archive Online“ zu dunkel (2026-11-03, Operator)** — Beschriftungen, die Spalte
  „From the show“, „Online archive“ und der Status standen in Redmonds #222 auf dem dunklen
  Rahmen (#2f2f2f, Kontrast 1,2:1).  Jetzt Hellgrau #ccc wie im Stapel-Editor, Links in der
  hellen Primärfarbe; gemessen im Nachbau mit den ausgelieferten Stylesheets: kein Text
  mehr unter 4,7:1.  Commit `1e7475f8`.

- **„Edit Instance“ verlor die Episodendaten (2026-11-03)** — „Edit Instance“ legt intern
  eine neue Instanz an und blendet die alte aus; Titel, Bild und Teilnehmende aus
  „Episode...“ blieben an der ausgeblendeten Instanz hängen.  Sie wandern jetzt mit, die
  Beschreibung bleibt erhalten.
- **CBA-Konten: „Test connection“ ohne Meldung, Rolle `station_manager` abgelehnt
  (2026-11-03)** — die Legacy-Sitzung ist schon vor dem Controller schreibgeschützt
  geschlossen, Meldungen in der Sitzung überlebten die Weiterleitung nie (auch
  „Account saved.“ und die Redaktionsteam-Seite).  Die Weiterleitung trägt jetzt einen
  festen Code, das Testergebnis erscheint direkt.  cba.media meldet die Rolle als
  `station_manager`, die API-Beschreibung schreibt `stationmanager`; der Vergleich
  ignoriert jetzt Unterstriche.  Commit `79c66ccd`.
- **Online archivieren: „ZIP file couldn't be opened“ (2026-11-03)** — der Worker schrieb
  das ZIP direkt in den Upload-Inhalt; `zipfile` vermerkt dabei absolute Positionen, das
  ausgeschnittene Archiv zeigte am eigenen Inhalt vorbei.  Pythons Leser verzeiht das
  (darum blieb es in den Tests unbemerkt), PHPs ZipArchive auf cba.media nicht — der erste
  echte Upload scheiterte mit HTTP 400.  Das ZIP entsteht jetzt als eigene Datei und wird
  in den Inhalt kopiert; der Test prüft die Positionen byte-genau.  Commit `19be7886`.

### Security

- **Vorbereitung des öffentlichen Repos: keine Betreiberdaten mehr im Code (2026-11-02,
  Operator)** — Sendername, Domains, öffentliche und LAN-Adressen, Windows-Benutzer,
  Rechnername, Provider, Sendungs- und Podcast-Namen und Logins in Tests, Kommentaren,
  Handbuch und Betriebs-Doku durch neutrale Beispiele ersetzt (`example.org`,
  `192.168.1.x`, „Example Radio“ …); dieselben Regeln laufen anschließend über die
  ganze Historie.  Der öffentliche Hostname des TLS-Hosts steht nicht mehr in
  `infra/apache/rastatime-https.conf`, sondern in der git-ignorierten
  `config/apache-site.conf` (Vorlage `config/apache-site.conf.example`, im Backup-ZIP
  enthalten); `httpd -t` geprüft, wirksam beim nächsten Apache-Neustart ohne
  Verhaltensänderung.  Suiten playout, api und unit grün.
- **GitHub-Workflows gehärtet (2026-11-02, Vorbereitung öffentliches Repo)** — alle
  Actions auf Commit-SHAs gepinnt (Version als Kommentar; `shivammathur/setup-php` und
  `softprops/action-gh-release` sind Fremd-Actions, letztere mit Schreibrecht im
  Release-Job), `permissions: contents: read` ausdrücklich in `php.yml` und
  `python.yml`, neues `.github/dependabot.yml` hält die Pins wöchentlich aktuell.
- **Öffentliche Seiten verraten weder Produkt noch Interna (2026-11-02, Operator-Go
  Paket 1, Variante A)** — Anlass: Solange es eine einzige Installation gibt, führt jede
  im Netz sichtbare RASTATIME-Instanz zum Betreiber und umgekehrt.  Die Login-Seite
  hat keine Fußzeile mehr (Produkt, Lizenz- und Quellcode-Hinweis stehen weiter unter
  Help → About hinter dem Login).  Anonyme Besucher bekommen die JS-Globals
  `PRODUCT_NAME`, `COMPANY_NAME`, `TRACKTYPES` und `TEASER_SHOWS` (Liste aller
  Sendungen mit Sendezeiten) sowie die Wavesurfer-Skripte nicht mehr; angemeldet
  unverändert, die Globals stehen nur noch einmal statt doppelt im Kopf
  (`PageLayoutInitPlugin`).  Entwickler-Kommentare der Startseite und des
  Player-Widgets sind PHP-Kommentare und werden nicht mehr ausgeliefert.  Apache:
  `/stream/` (Icecast-2.5-Statusseite mit Mounts und Titeln), `assets/`, `favicon.ico`
  und alle `.xsl`/`.xslt` hinter dem Proxy gesperrt; `ServerTokens Prod`,
  kein `X-Powered-By`, kein Icecast-Versions-Banner, `X-Robots-Tag: noindex, nofollow`
  auf dem TLS-Host.  Apache-Teil wirksam nach dem Apache-Neustart.
- **Abhängigkeiten nach GitHub-Sicherheitswarnungen (2026-11-02, Operator-Go)** — von
  elf Dependabot-Warnungen traf uns nur Django REST Framework: der anonyme
  Liedwunsch-Endpunkt `POST /api/v2/song-requests` ließ sich über einen präparierten
  Zeichensatz im `Content-Type` zu ~100 MB Speicher je Mini-Request aufblähen und umging
  `DATA_UPLOAD_MAX_MEMORY_SIZE`.  DRF 3.16.1 → 3.18.3 (`>=3.18.2,<3.19`; verlangt Django
  ≥ 5.2, vorhanden 5.2.18; das 2,5-MB-Limit trifft keinen internen Aufrufer), dazu
  requests 2.32.5 → 2.34.2 (`>=2.33.0,<2.35` in API, Playout, API-Client, Analyzer) und
  symfony/yaml 5.4.53 → 5.4.54 (beide nicht ausnutzbar: kein `extract_zipped_paths()`,
  YAML nur aus der eigenen Konfiguration; trotzdem billig).  lxml (XXE nur über
  `iterparse()`/`ETCompatXMLParser()`, wir nutzen `fromstring` mit
  `resolve_entities=False`) bleibt auf 5.4 — Warnung auf GitHub als „vulnerable code not
  used“ geschlossen, Update im BACKLOG.  Suiten api 195, playout 865, unit 739, shared 36,
  analyzer 358 grün; `composer audit` sauber.  Wirksam nach Neustart von API, PLAYOUT,
  ANALYZER und WORKER.
- **GitHub Actions auf Node 24 (2026-11-02, Operator-Go)** — die CI warnte „Node.js 20 is
  deprecated“; sechs gepinnte Actions auf aktuelle Hauptversionen (SHAs gegen die
  offiziellen Tags geprüft): checkout 4.4.0 → 7.0.1, setup-python 5.6.0 → 7.1.0, cache
  4.3.0 → 6.1.0, upload-artifact 4.6.2 → 7.0.2, download-artifact 4.3.0 → 8.0.2,
  action-gh-release 2.6.2 → 3.0.3 (Dependabot-PRs #1–#3 lokal übernommen, die drei
  übrigen hielt Dependabots Limit zurück).  Keine der Brüche trifft uns (kein
  `pull_request_target`, kein Download per Artefakt-ID, keine `pip-install`-Option).
  Härtungen: `persist-credentials: false` bei allen Checkouts (kein Job pusht), ein
  Release ohne Wheels oder Frontend-ZIP scheitert jetzt statt leer zu erscheinen
  (`fail_on_unmatched_files: true` + Liste der Dateien), und der manuelle Start des
  Release-Workflows hat einen Probelauf `dry_run` (baut, sammelt, listet, veröffentlicht
  nichts).  Das Frontend-ZIP heißt beim manuellen Start nach dem Tag statt nach dem Zweig.

## [1.0.0] - 2026-11-02

Erstes Release (GitHub Phase 6).  Kurzfassung in Englisch: `docs/releases/v1.0.0.md`
(Release-Notes auf GitHub).  Der Abschnitt darunter ist die vollständige Historie seit dem
Fork im April 2026.

### Security

- **Passwörter als bcrypt statt ungesalzenem MD5 (2026-10-27, Operator-Go
  zum Backlog-Punkt vom 25.10.)** — `cc_subjs.pass` trug `md5(passwort)`
  (Web-Login per `MD5(?)` in SQL, DJ-Harbor-Prüfung, Django-Hasher, alle
  Setz-Pfade); ein Datenbank- oder Backup-Leck hätte alle Konten
  preisgegeben.  Jetzt bcrypt mit Kosten 12 auf beiden Seiten: PHP
  `Application_Model_Password` (hash / verify / needsRehash) und der neue
  Login-Adapter `LibreTime_Auth_Adaptor_Password` statt
  `Zend_Auth_Adapter_DbTable`, `User::setPassword` / `verifyPassword`
  (DJ-Login), Passwort-Reset; Django `core.User` mit dem Paket `bcrypt`
  (python „$2b$" und PHP „$2y$" prüfen einander).  Alte MD5-Werte werden
  einmal akzeptiert und beim nächsten erfolgreichen Login ersetzt (Web,
  DJ, API); `manage.py password_hashes` zählt den Stand.  Probe: 14 Fälle
  PHP (Adapter, DJ-Pfad, Rehash, leerer Wert), 185 API-Tests grün,
  HTTPS-Login mit MD5-Wegwerfkonto → 302 und `$2y$12$`-Hash.  API-Neustart
  nötig.  Manual USERS_AND_ROLES „How passwords are stored" EN/DE/FR/ES,
  COMPONENTS (bcrypt), Architektur §23.73 (0.98).  Commit 3d1aa622.
- **Rollen-Audit Paket 3, Phase 2: CSRF-Prüfung der Legacy-Oberfläche
  scharf (2026-10-27, Operator-Go 2026-10-25)** — `Acl_plugin::
  LEGACY_CSRF_ENFORCE = true`: ein Legacy-Schreibzugriff einer
  angemeldeten Sitzung ohne gültiges Token bekommt 403 (`ERROR: CSRF token
  mismatch.`) und eine Zeile `CSRF refused: …` im `legacy.log`.  Vorher
  das Monitor-Log 25.-27.10. ausgewertet; einziger Rest waren die
  Widget-Einstellungen (Eintrag darunter), danach eine Probe-Speicherung
  „Weekly Schedule" durch den Operator (08:41) ohne Monitor-Zeile.  Live
  geprüft 08:42: jQuery-POST 200, `fetch`-POST ohne Header 403 mit genau
  einer `CSRF refused`-Zeile.  Rückfall-Tag `live-2026-10-27b`.  Handbuch
  USERS_AND_ROLES ×4, Architektur §23.72 (0.97), Audit-Dokument §3.
  Commit ca815ff.
- **Rollen-Audit Paket 3: Widget-Einstellungen schicken das CSRF-Token
  (2026-10-27)** — Auswertung des Monitor-Logs vor Phase 2: vier Zeilen
  am 25.10. (22:26-22:56) von `embeddablewidgets/track-history` und
  `embeddablewidgets/next-latest-shows`.  Die sieben
  Widget-Einstellungsseiten (Player, Weekly Schedule, Current Show/Track,
  Next/Latest Shows, On Air Today, Multi-View Schedule, Track History)
  posten als reines Zend-Formular ohne jQuery; die statische Durchsicht vom
  25.10. hatte sie übersehen.  Jedes dieser Formulare trägt jetzt das
  versteckte Feld `csrf` mit dem Sitzungs-Token.  Erneute Durchsicht aller
  Formular-Posts, `fetch`- und XHR-Aufrufe: kein weiterer Sender ohne Token
  (Song-Request-Widget geht an `/api/v2`, öffentliche Controller sind
  ausgenommen, Bibliothek/Stream/Auto DJ/Benutzer schicken es bereits).
  Geprüft mit der Render-Probe `widget_csrf_probe.php` (7/7) und live auf
  allen sieben Seiten (HTTP 200, Feld = `CSRF_TOKEN`).  Phase 2 folgt.  Commit a1ac692.
- **Rollen-Audit Paket 4: Icecast-Eingänge `/main` und `/show` entfernt
  (2026-10-25, Operator-Go)** — die beiden versteckten DJ-Mounts mit
  URL-Auth stammten aus der Zeit vor dem Liquidsoap-Harbor (DJs senden
  seit 2026-09-10 an 8001) und hatten seit Wochen keinen Zugriff; ihr
  Auth-Skript trug das alte DB-Passwort fest eingebaut, früher auch
  Ersatz-Logins.  Entfernt aus `config/icecast.xml` (Sicherung
  `icecast.xml.pre-pkg4-backup`, vorher von einer Wegwerf-Icecast-2.5.0
  auf Port 18000 angenommen) und `icecast.xml.example`; gelöscht
  `public/icecast-source-auth.php`, `public/icecast-auth.php` und
  `api/icecast-listener-allow` samt fest eingebautem `admin/admin`-Bypass.
  Icecast-Access-Log seit 29.09.: alle Clients 127.0.0.1 (Apache, Playout)
  bis auf zwei LAN-Testabrufe - Port 8000 braucht von außen niemand.
  Icecast-Neustart durch den Operator 2026-10-25 19:00:48: alle sechs
  Liquidsoap-Quellen nach 3 s wieder angemeldet, die drei Streams über
  `/stream/` liefern, `/main` antwortet 404.  Die eingehenden
  Firewall-Regeln „RASTATIME Icecast“ (8000, beliebige Gegenstelle) und
  „icecast“ (2x Programmregel) hat der Operator deaktiviert (nicht
  gelöscht; `Enable-NetFirewallRule` stellt sie wieder her).
- **Rollen-Audit Paket 3, Phase 1: CSRF für die Legacy-Oberfläche
  (2026-10-25, Operator-Go)** — R12: Schreibzugriffe außerhalb von REST
  (Kalender, Show-Builder, Bibliothek, Playlists, Sendeprotokoll, Benutzer,
  Einstellungen …) wurden nie gegen das Sitzungs-Token geprüft.  Das
  Sitzungs-Cookie ist jetzt `SameSite=Lax; HttpOnly` (gilt für neue
  Cookies, also ab der nächsten Anmeldung).  Jede Seite kennt das Token
  (`CSRF_TOKEN`), jeder jQuery-Schreibaufruf schickt es als
  `X-CSRF-Token` mit (`airtime_bootstrap.js`), und `Acl_plugin` prüft es
  zentral für jeden Legacy-Schreibzugriff einer angemeldeten Sitzung (auch
  REST nimmt den Header an).  **Phase 1 blockiert nichts**: ein
  Schreibzugriff ohne gültiges Token wird nur als `CSRF monitor: …` (WARN,
  mit Controller/Aktion und Origin) ins `legacy.log` geschrieben, damit
  Sender ohne jQuery (reine Formular-Posts, `fetch`) sichtbar werden;
  Phase 2 schaltet `Acl_plugin::LEGACY_CSRF_ENFORCE` scharf (403).  Live
  geprüft: neues Cookie mit `HttpOnly; SameSite=Lax`, jQuery-POST ohne
  Monitor-Zeile, `fetch`-POST ohne Header genau eine Zeile.  Architektur
  §23.72 (0.91).  Auswertung nach dem UI-Test des Operators (Gast, DJ,
  Admin, 18:05-18:13): 185 Schreibzugriffe, keine Monitor-Zeile.  Statische
  Durchsicht der Formular-Posts ohne jQuery: einzig die Auto-DJ-Einstellungen
  (`multipart`-Formular) schickten kein Token - jetzt als Feld `csrf`.
- **Rollen-Audit Paket 2: Rollen-Lücken R1-R11, R13 geschlossen
  (2026-10-25, Operator-Go, `16daab1`)** — nach der mit dem Operator festgelegten
  Soll-Matrix (`docs/operator/ROLE_AUDIT_2026-10.md` §4).  Neue Helfer
  `Application_Model_User::isAdminOrPM()` / `requireAdminOrPM()` (403,
  im Error-Controller als „Access refused“ geloggt).
  **R1/R2** Sendungsinhalt leeren (`schedule/clear-show`) und
  Show-Vorlagen speichern/umbenennen/löschen nur noch PM+ (vorher jeder
  Gast).  **R3** Stations-Standardsprache und „Einrichtung erledigt“ nur
  noch PM+ (jeder behält die eigene Sprache/Zeitzone), Widget-Einstellungen
  (POST) nur noch PM+.  **R5** Playlist-/Smart-Block-Editor: ändern nur
  Besitzer und PM+ (vorher reichten Objekt-ID und Änderungsstempel, um
  fremde Playlists zu ändern; das Formular war nur ausgeblendet).
  **R6** Metadaten-Editor: POST nur Besitzer und PM+ (der Nur-Lesen-Modus
  war kosmetisch, Artwork wurde sogar vor jeder Prüfung gesetzt), das
  Besitzer-Feld nur Admins; REST `media` PUT mit Sitzung: nur Besitzer und
  PM+, `full_path`/`artwork` bleiben beim API-Key (Analyzer), `owner_id`
  bei Admins.  **R7** Show-Logos (REST `show-image` schreibend) nur PM+.
  **R8** Podcasts und Episoden verwalten nur PM+ (DJs lesen die Liste
  weiter, ohne Hinzufügen/Bearbeiten/Löschen-Knöpfe), Veröffentlichen in
  den Stations-Podcast nur PM+; „My Podcast“ steht jetzt auch
  Programm-Managern im Menü.  **R9** Sendeprotokoll: PM+ bearbeiten alle
  Einträge, DJs legen Einträge in den Sendungen an, deren Host sie sind,
  und ändern/löschen nur diese (Nachtrag Operator); die Datei-Übersicht
  über alle Sendungen bleibt PM+.  **R10** Line-In-Quellen verwalten
  (Editor und Löschen über die Bibliothek) PM+ statt Admin bzw. jeder DJ.
  **DJs und Gäste nur mit Tracks** (Nachtrag Operator): Webstreams und
  Line-Ins erscheinen für sie weder in der Bibliothek (Reiter, „Neu“-Menü,
  Feed) noch lassen sie sich in Playlists oder Sendungen einfügen
  (`playlist/add-items`, `showbuilder/schedule-add`: 403); der
  Webstream-Editor ist PM+.  Bestand: alle 24 Webstreams gehören Admins,
  keine DJ-Sendung und keine DJ-Playlist enthält Webstreams/Line-Ins.
  **R11** Ein zum Gast herabgestufter Sendungs-Host plant nicht mehr ein.
  **R13** Super-Admin zählt beim Webstream-Löschen als Admin.  R4
  (`update-future-is-scheduled`) bleibt bewusst offen: korrigiert sich
  selbst.  R12 (CSRF) = Paket 3.  Probe `C:/Temp/optd/role_audit_p2_probe.php`
  (ACL-Matrix G/H/P/A/S, Helfer, R5-Besitz, R11, preDispatch-Wächter je
  Rolle: 203/203) und `role_audit_p2b_probe.php` (Webstream-ACL,
  Bibliotheks-Feed je Rolle, Sendeprotokoll Host/Fremd-DJ/PM/Gast: alle
  ok), live als Admin unverändert 200.
- **Rollen-Audit Paket 1: sieben Sofort-Befunde geschlossen (2026-10-25,
  Operator-Go)** — siehe `docs/operator/ROLE_AUDIT_2026-10.md`.
  **S1** „Eigenes Profil“ (`user/edit-user`) speichert nur noch das
  angemeldete Konto; die mitgeschickte `cu_user_id` ließ jedes Konto, auch
  einen Gast, Passwort und E-Mail jedes anderen (auch Admin) setzen.
  **S2** `ApiController::checkAuth()` akzeptiert eine Browser-Sitzung nur
  noch für die Aktionen, die die Oberfläche selbst aufruft
  (`SESSION_ACTIONS`, `status` nur Admin); alles andere braucht den
  API-Key - vorher konnte jede Sitzung z. B. die Icecast-Passwörter
  (`get-stream-setting`) lesen; Ablehnungen als WARN im `legacy.log`.
  **S3/S4** Die Django-Views ohne eigenes Rechtesystem (Line-In,
  Soundkarte, Geräteliste, Preflight-Warnungen, Stream-Status) antworten
  nur noch internen Aufrufern (`@internal_only`: Api-Key oder direkt von
  127.0.0.1 ohne `X-Forwarded-For`) - vorher waren Line-Ins und die
  Soundkarten-Einstellung **ohne Anmeldung aus dem Internet** anleg-,
  änder- und löschbar.  Soundkarten-Sektion und Line-In-Editor laufen
  dafür über PHP-Proxys (`preference/audio-devices`,
  `preference/soundcard-settings` mit CSRF, `linein/audio-devices`).
  **S5** `public/icecast-source-auth.php` / `icecast-auth.php` nur noch
  lokal (sonst 403), die eingebauten Ersatz-Logins `source/master-secret`
  und `source/show-secret` entfernt (Mounts und Firewall: Paket 4; das
  Skript scheitert seit der DB-Passwort-Rotation am 24.10. ohnehin am fest
  eingebauten alten Passwort).  **S6** Das Custom-Live-Passwort einer
  Sendung kommt nur noch für Admins/Programm-Manager ins Show-Formular.
  **S7** `CcFiles::deletePhysicalFile` löscht Artwork nur noch bei einem
  echten Artwork-Pfad (vorher globbte ein leeres Artwork - 6.332 Titel -
  über `D:/stor\*` und hätte jede Datei im Bibliotheks-Hauptordner
  gelöscht) und nie mehr den Ordner bei leerem Dateipfad.  Proben: S7 mit
  Wegwerf-Dateien und Wächter-Datei, S6 je Rolle, S2/S4 live im Browser
  (gesperrt 401/403, Oberfläche 200), Icecast-Skripte von außen 403, API
  172 Tests (17 neu).  Django-Teil wirksam nach dem API-Neustart.
  Nachtrag: Der erste API-Neustart zeigte, dass die Sperre nicht griff -
  Waitress 3 entfernt `X-Forwarded-For` von nicht vertrauten Gegenstellen,
  jede Anfrage über Apache sah aus wie ein lokaler Aufruf.  Jetzt vertraut
  Waitress dem lokalen Apache für genau diesen Header
  (`waitress_serve.PROXY_OPTIONS`, letzter Eintrag zählt, `REMOTE_ADDR` =
  echter Client); Song-Requests und ihre Drosselung zählen nach
  `REMOTE_ADDR` (`NUM_PROXIES = 0`) statt nach dem fälschbaren ersten
  Header-Eintrag - vorher teilten sich alle Hörer eine Adresse.  Test mit
  der echten Waitress-Middleware; API 178 Tests.
- **DJ-Passwortprüfung nur noch lokal erreichbar (2026-10-25,
  Operator-Go)** — `api/check-live-stream-auth` (ohne API-Key, weil früher
  Icecast es aufrief) war über `https://radio.example.org` aus dem
  Internet aufrufbar: DJ-, Show- und Master-Passwörter ließen sich an der
  Brute-Force-Bremse von PLAYOUT vorbei durchprobieren (die Firewall-Wache
  zählt 401 nicht), und der Grund-Header verriet, ob ein Login die laufende
  Sendung moderiert.  Jetzt nehmen diese Aktion, `update-source-status`
  und `icecast-listener-allow` nur Loopback-Aufrufer an, sonst 403 und eine
  WARN-Zeile mit der Adresse im `legacy.log`.  Für DJs, Weboberfläche und
  Hörer ändert sich nichts: der DJ-Login läuft Harbor → PLAYOUT → PHP auf
  127.0.0.1 (alle Aufrufe der letzten 16 Tage, auch echte DJ-Logins von
  außen, kamen von dort); die URL-Auth der aktiven `config/icecast.xml` (nur
  `/main`, `/show`) ruft `public/icecast-source-auth.php`, nicht diese
  Aktionen (Korrektur 25.10.: zuerst die ungenutzte Installer-Kopie
  gelesen).  Probe: lokal
  401 wie bisher, über die LAN-Adresse 403, `live-info` 200.
  `general.internal_url` muss lokal bleiben (GO_LIVE_HTTPS).
- **DJ-Login: typstrenger, timing-sicherer Vergleich (2026-10-25,
  Operator: „hash_equals-Fix sofort")** — `check-live-stream-auth`
  (Harbor-Login über PLAYOUT) verglich Login, Passwort-MD5, Master- und
  Show-Zugangsdaten mit `==`: zwei MD5-Werte der Form „0e<Ziffern>“ galten
  als gleich („Magic Hash" - ein falsches Passwort konnte passen), ebenso
  „1e3" und „1000", und `null` war gleich „" (ein ungesetzter Master-/
  Show-Zugang hätte eine leere Anfrage angenommen; PLAYOUT lehnt leere
  Logins zwar vorher ab, der Endpunkt ist aber direkt erreichbar).  Jetzt
  `ApiController::credentialEquals()` = `hash_equals` auf Strings, ein
  leerer Sollwert passt nie.  Probe: alle acht Fälle wie erwartet (die drei
  `==`-Treffer abgelehnt); falsche Zugangsdaten live weiter 401.  Offen
  (BACKLOG): Endpunkt ohne API-Key öffentlich erreichbar, Passwörter als
  ungesalzenes MD5.
- **Passwort-Rotation 2026-10-24 (Operator, Runbook
  `docs/operator/PASSWORD_ROTATION.md`)** — Datenbank-Rolle `rastatime`,
  `general.api_key`, `stream.internal_listener.password` (ungenutzt),
  Harbor-Rückfall `main_password` / `show_password`, Icecast source /
  relay / admin (`config/icecast.xml` + Settings → Streams).  Alle Dienste
  neu gestartet, Mounts seit 12:23:04 verbunden, Sendeplan-Abruf mit neuem
  Schlüssel, Analyzer am Broker.  Keine Werte im Repo.  Zwischenfälle:
  Web-UI 11:47–11:53 ohne Datenbank (Datei vor der Rolle geändert), Stream
  12:16–12:23 unten (Tippfehler in Settings → Streams, danach Icecast nach
  erneuter Dateiänderung nicht neu gestartet) - Runbook entsprechend
  ergänzt.

### Added

- **Install-Probe: 14 Produktbefunde behoben** (2026-11-02, Operator-Go je Befund; Liste in
  `docs/operator/INSTALL_PROBE.md` §5 und BACKLOG „Phase 5 Produktbefunde“).  Neu dabei:
  - **Settings → Local Machine → Main Output „Off - stream only“**: rendert keinen `output.portaudio`
    (Marker `# rastatime-main-output: none`); für kopflose oder virtuelle Maschinen, auf denen ein
    Unterlauf des Monitor-Ausgangs die ganze Engine beendete (Befund 3; `output.portaudio` hat in 2.4.6
    kein `on_error`, `settings.clock.allow_streaming_errors` gibt es nicht mehr).
  - **Settings → Streams zeigt die Liquidsoap-Meldung**: jeder `output.icecast` ist an `rt_stream_N`
    gebunden und meldet `on_connect` / `on_error` an PLAYOUT `/stream-event`; PLAYOUT reicht den Text an
    `api/update-liquidsoap-status` weiter (einmal je Änderung, `stream_status.py`), die Seite zeigt ihn
    statt „Icecast is running. Start RASTATIME-PLAYOUT …“, solange der Mount fehlt; Speichern löscht die
    gespeicherten Meldungen (Befund 6).
  - **Pflichtfelder für aktivierte Streams**: Mount, Port 1-65535 und Quell-Passwort (gepostet oder
    gespeichert); bei Verstoß wird nichts gespeichert, die Meldungen bleiben stehen (die Seite lud bisher
    bei jedem Fehler neu, `valid` war der String `'false'`).
  - **`status.ps1`**: RASTATIME-STANDBY als achter Dienst, Prozess- und Kind-Prozess-Uptime je Dienst mit
    `[WARN] restarted n s ago` (Crash-Schleifen sichtbar), Alter der Log-Schwänze, UTF-8, Port 8001 nur wenn
    etwas lauscht, WORKER als optional (Befund 8).
  - **`bootstrap.ps1`** prüft `httpd -t` und die acht PHP-Erweiterungen aus INSTALL_APACHE §3 (Befund 10;
    auf der Studio-Maschine fehlt `extension=zip`, siehe Known Issues).
  - Rendered `rastatime.liq` ohne DJ-Harbor registriert `rastatime.source_events` mit Antwort `none`,
    PLAYOUT loggt einmal INFO statt der Warnung „older render“ (Befund 11).
  - Die sechs neuen UI-Strings (Stream-Validierung, „Liquidsoap reports:“, Main Output „Off“) sind in
    DE/FR/ES übersetzt (`.po` + `.mo` per po2mo, 2026-11-02; Apache-Neustart lädt die Kataloge).
- **GitHub Phase 5 vorbereitet: Install-Probe auf frischer Windows-VM** (2026-11-01).  Neues Protokoll
  `docs/operator/INSTALL_PROBE.md` (Regeln, Download-Liste mit den Versionen der Studio-Maschine, Zeile je
  INSTALL-Abschnitt mit Ergebnis/Minuten/Abweichung, Abnahme aus TEST_PLAN, Fazit für v1.0.0).  Vorab gegen die
  Live-Maschine geprüft und nachgezogen: die vier NSSM-Installer setzen jetzt `PYTHONUTF8=1` (lag live nur von
  Hand an), INSTALL 9d nennt die Variable und die drei Werte des geplanten Neustarts, der Erst-Login
  `admin`/`admin` mit Passwortwechsel steht in der Checkliste, der seit 2026-10-25 tote Schlüssel
  `stream.internal_listener` ist aus der Geheimnis-Tabelle und dem HTTPS-Runbook raus, das Konfig-Beispiel hat
  einen kommentierten `playout:`-Block.
- **GitHub Phase 5 durchgeführt: Install-Probe auf frischer Windows-11-VM** (2026-11-01 23:16 bis 2026-11-02
  02:56, Branch `probe/vm-2026-11`, in master übernommen).  Der Operator installierte die §2-Voraussetzungen auf
  einer VirtualBox-VM (NAT), eine coding assistant-Sitzung in der VM ging INSTALL §4 Schritt 1 bis §6 nach dem Buchstaben
  durch; Gesamtdauer etwa 5 h 10 min (INSTALL §1 schätzt 2–4 h).  Ergebnis: die Maschine sendet, Reboot ohne
  Hand, A1.1/A1.3/A1.5, Upload-Rundlauf und Sendung auf dem Mount bestanden.  **15 Doku-Korrekturen** in INSTALL,
  INSTALL_APACHE, COMPONENTS: Apache kennt keine Zeilenend-Kommentare (`FcgidMaxRequestLen`), `Define SRVROOT`
  statt `ServerRoot`, `ExecCGI` + `DirectoryIndex index.php` (sonst 403 bzw. Verzeichnisliste), `php.ini` aus
  `php.ini-production` mit `extension_dir` und acht Erweiterungen, Execution-Policy vor `Activate.ps1`,
  `where.exe`, `python -m pip`, 52 statt 99 Composer-Pakete, kryptografischer Geheimnis-Generator (≥ 50 Zeichen),
  RabbitMQ `sbin` auf den PATH + Erlang-Cookie + Loopback-Bind auf 127.0.0.1 und ::1, PostgreSQL
  `listen_addresses = 'localhost'`, `-ApiHost 127.0.0.1`, Schritt 8 legt `media` an, Schritt 9g erzeugt
  `icecast.xml` aus dem Beispiel, neuer Schritt 9i RASTATIME-STANDBY (acht Dienste), Hinweis „Erster
  Stream-Ausgang“ (Mount, `source`-Passwort, Stream-Label), Mount-Prüfung nach der Neustart-Folge.  **14
  Produktbefunde** (BACKLOG, Abschnitt GitHub): drei hoch (Settings → Streams speichert auf frischer Datenbank nicht,
  stille Station nach Liquidsoap-Neustart, Portaudio-Unterlauf tötet die Engine), sieben mittel, vier niedrig.
  Fazit für v1.0.0: noch nicht, erst (1)–(3).
- **`bootstrap.ps1` prüft die ganze Voraussetzungsliste** (2026-11-01, Operator-Go): der Checker aus INSTALL
  Schritt 2 kannte Python, PostgreSQL, RabbitMQ und VLC; VLC ist raus, dafür sind Liquidsoap, NSSM, Apache, PHP,
  Icecast, FFmpeg und FFprobe an den Produktionspfaden aus §3 (oder auf dem PATH) Pflicht mit Versionsausgabe,
  Composer und Git optional.  Auf der Studio-Maschine alle Prüfungen grün, Exit 0.
- **GitHub Phase 2b: Install-Doku auf den Live-Stand, SECURITY.md, Issue-Vorlagen** (2026-11-01, Operator-Go).
  INSTALL.md nennt Liquidsoap 2.4.6 und Icecast 2.5.0 (DJ-Prüfung läuft über den Harbor, nicht über
  Icecast-URL-Auth), bekommt Composer 2 als Voraussetzung, Schritt 4b `composer install --no-dev`,
  Fehlerbild 5.8 (vendor fehlt) und den Composer-Schritt im Update-Ablauf; README mit Schritt 3b und
  Security-Abschnitt; `config/icecast.xml.example` mit `<charset>UTF-8</charset>` je Mount (Windows-Build
  sendet sonst leere ICY-Titel).  Platzhalter-URLs (`RASTATIME/rastatime`, `your-org`) in README, INSTALL,
  CRASH_RECOVERY, CHANGELOG-Vergleichslink und `constants.php` auf `vibesbuilder/RASTATIME`.  Neu:
  `SECURITY.md` (Meldeweg über GitHub Security Advisories, Härtungs-Runbooks), `.github/ISSUE_TEMPLATE`
  (Bug, Feature, config ohne Leer-Issues).
- **Kalender: „Rückgängig" zehn Sekunden nach dem Löschen (2026-10-28,
  Operator-Go Variante A)** — die drei Löscheinträge des Kalendermenüs
  (Delete, Delete Instance, Delete Instance and All Following) schickten
  den Löschaufruf sofort und ohne Rückfrage.  Jetzt blendet
  `undo-delete.js` die betroffenen Sendungen aus (Klasse
  `rt-pending-delete`, bei „following"/„show" alle Instanzen der Sendung
  ab der angeklickten), zeigt unten einen Toast mit Countdown und Link
  „Undo" und sendet denselben Aufruf erst nach zehn Sekunden; Rückgängig
  verwirft ihn, nichts wurde verändert.  Verlassen der Seite schickt
  offene Löschungen als Beacon mit CSRF-Token im Body (Muster der
  Layout-Speicherung).  Schlägt der späte Aufruf fehl, erscheinen die
  Sendungen wieder (fail-safe).  Server unverändert; „Cancel Show" für die
  laufende Sendung bleibt sofort.  Harness im eingebauten Browser mit den
  ausgelieferten Skripten: Ausblenden/Undo/Countdown/Beacon-Body geprüft.
  Texte EN + DE/FR/ES (`po2mo.py --all`, Apache-Neustart für die .mo).
  Manual CALENDAR ×4, Architektur §23.76 (0.102).  Commit e5a3ac98.
  Nachtrag (Operator-Abnahme): Toast vom unteren Bildrand an den oberen
  Rand des Kalenders verlegt, direkt unter der Werkzeugleiste und über der
  Kalendermitte zentriert (gemessen: Oberkante 160 px, Leiste endet bei
  153 px, Mitte 1036 zu 1035 px).
  Link „Undo“ in der Primärfarbe statt der Sekundärfarbe.
- **Upload: gescheiterte Importe sichtbar, erklärt, aufräumbar und ein Fall
  reparierbar (2026-10-28, Operator-Go (a)–(d) zum Befund der liegen
  gebliebenen Datei in `organize/`)** — (a) der Analyzer meldet den echten
  Grund (ffprobe-/ffmpeg-Fehlertext, „nicht abspielbar", Ausnahme) in
  `cc_files.comments`; upstream schrieb den Einheitssatz in das Feld
  „comment", das es nicht gibt.  Die Upload-Tabelle zeigt den Grund unter
  „Import failed.".  (b) „Clear" löscht neben der Zeile das Original, das
  der Analyzer bei Fehlschlägen in `organize/<id>-<name>` aufbewahrt; neue
  Aktion „Download" liefert es vorher zum Prüfen (Besitzer, PM, Admin).
  (c) Filter „Failed (N)" / „Pending (N)" auf der Upload-Seite; neuer
  Endpunkt `GET /api/v2/storage/imports/failed` (Fehlschläge + Reste in
  `organize/` mit Zeilenstatus); Preflight-Warnart `imports_failed`
  (Fehlschläge älter als 1 h, Reste älter als 1 Tag ohne laufenden Import)
  mit Banner-Link zur Upload-Seite.  (d) `repair_container` vor
  `analyze_metadata`: ein ID3-Block vor einem RIFF/WAVE-Kopf wird
  abgeschnitten, MP3-Payload ohne Neukodierung ausgelesen, PCM als WAV
  weitergegeben; `source_md5` = Original, das Original bleibt bis zum
  Einsortieren.  Tests: Analyzer 9 neu + 1 angepasst, API 3, Playout 5,
  JS-Syntax.  Neustarts ANALYZER, API, PLAYOUT, Apache nötig.  Manual
  LIBRARY FAQ EN/DE/FR/ES, Architektur §23.75 (0.101).  Commit 74e51657.
  Nachtrag E2E 2026-10-28: der Grund einer von ffprobe abgelehnten Datei
  lautete „KeyError: length_seconds" (zwei Schritte später); `analyze_duration`
  wirft jetzt `UnreadableFileError` mit dem ffprobe-Text, der verbatim in
  die Zeile geht.  E2E: kaputte Datei → Fehlschlag mit Grund, Download 200,
  „Clear" löscht Zeile + Original in organize/; RIFF-mit-ID3-Datei (40 KB
  Block) → repariert als audio/mp3 einsortiert, `source_md5` gesetzt.
- **Autoloading: Löschen einer verwendeten Playlist warnt, räumt auf und
  wird im Dashboard gemeldet (2026-10-28, Operator-Go zu Backlog-Punkt 2,
  Variante (c))** — beim Löschen einer Playlist setzte der Fremdschlüssel
  `cc_show.autoplaylist_id` auf NULL, das Häkchen „Add Autoloading
  Playlist" blieb, die Sendung lief still (34 Sendungen nach dem
  Bibliotheks-Aufräumen vom 23.10.).  (a) Der Löschdialog der Bibliothek
  fragt `library/playlist-usage` ab (`Playlist::usageByShows`) und nennt
  die Sendungen mit Rolle Autoloading / Intro / Outro sowie den
  Senderstandard; schlägt die Abfrage fehl, kommt die alte Frage.  Nach
  Bestätigung schaltet `Playlist::detachFromShows` das Häkchen der
  betroffenen Sendungen ab und setzt den Senderstandard zurück, mit
  Warnzeile im Log.  (b) Neue Preflight-Warnart `autoplaylist_missing`:
  der Playout-Scan holt die Folgen der nächsten 48 h über den neuen Filter
  von `/api/v2/show-instances` (`starts_after` / `starts_before` /
  `modified`) und meldet Sendungen mit Häkchen ohne Playlist als Fehler im
  Dashboard-Banner.  Acht neue Oberflächentexte DE/FR/ES.  Proben: PHP
  5/5, Playout-Tests 5, API-Filtertest 2, JS-Syntax.  PLAYOUT-Neustart
  nötig.  Manual LIBRARY „Deleting a playlist that shows still use" +
  AUTOLOADING §7 EN/DE/FR/ES, Architektur §23.74 (0.99).  Commit 53872155.
- **Sekundärfarbe der Oberfläche als Einstellung (2026-10-26, Operator,
  Backlog-Punkt „Sekundärfarbe")** — die blauen Elemente hatten feste
  Farben: Fortschrittsbalken der Sendung in der Kopfzeile (`#02cef9` +
  PNG-Streifen), Markierung des aktiven Eintrags im Dashboard-Menü und in
  den Untermenüs von Settings/Analytics/Help/Widgets (`#1adeff`), aktueller
  Titel in Scheduled Shows (`#1adeff`) und die Knöpfe `.btn-new` (Upload,
  New Show, New Log Entry, New Log Sheet / File Summary Template, Add,
  New; `#246b86`, Hover `#185b6e`).  Settings → General → **Secondary
  Color** (Hex-Feld, Farbwähler, „Reset to default", Hilfe-Icon) wie die
  Primärfarbe; `Application_Model_AccentColor::secondaryPalette()` leitet
  `--rt-secondary`, `--rt-secondary-fg` (Schwarz, Weiß nur auf dunkler
  Farbe) und für die Knöpfe mit weißer Schrift `--rt-secondary-button`
  (nur so weit abgedunkelt, bis Kontrast 4,5:1 erreicht ist) samt Hover
  ab und druckt sie im selben Style-Block (`cc_pref.ui_secondary_color`,
  leer = `#1adeff`; keine Migration).  Standard sieht fast aus wie vorher;
  einzige sichtbare Verschiebung: Knöpfe `#0e7a8c` statt `#246b86`, der
  Fortschrittsbalken `#1adeff` statt `#02cef9`.  Live geprüft in Brave:
  Feld unter „Primary Color" im Abschnitt Styling, alle vier Stellen mit
  den Standardwerten, eine im Tab eingesetzte Lila-Palette färbte alle
  um (Speichern nicht ausgelöst).  DE/FR/ES-Texte (wirksam nach
  Apache-Neustart).  Handbuch SETTINGS ×4, Architektur §23.43 Nachtrag
  (0.94).  Commit 7c7e655.

- **Import / Export: Benutzer (users.csv) (2026-10-25, Operator-Go)** —
  Neuer Typ `users.csv` (`login, type, first_name, last_name, email,
  cell_phone, skype, jabber, password`), im Bündel als erster importiert,
  weil `shows.csv` die DJs per Login nennt; eine Sendung, deren DJ dasselbe
  Bündel anlegt, bekommt in der Vorschau einen Hinweis statt „DJ not found“.
  **Passwörter verlassen die Station nie:** der Export lässt die Spalte
  leer; beim Import setzt sie nur das Passwort neuer Benutzer, ohne sie
  gibt es ein Zufallspasswort (im Users-Dialog vergeben).  *replace*
  aktualisiert Namen, E-Mail, Telefon, Skype, Jabber und Typ, nie das
  Passwort, und verweigert Super-Admin, den Typwechsel des eigenen Kontos
  und das Herabstufen des letzten Admins.  Typen `admin`,
  `program_manager`, `dj`, `guest` (leer = guest).  Probe über den echten
  Service in einer zurückgerollten Transaktion (Export ohne Passwörter,
  Anlage mit/ohne Passwort, doppelter Login, falsche E-Mail, Super-Admin,
  skip/replace mit unverändertem Hash, eigenes Konto, letzter Admin);
  live: Typ-Liste und Export 200.  Dazu: WebP-Logos aus einem ZIP-Bündel
  werden jetzt auch übernommen.  Übersetzungen DE/FR/ES, Handbuch
  IMPORT_EXPORT ×4 (neuer Abschnitt), SETTINGS/Inhaltsverzeichnis ×4 (das
  englische Inhaltsverzeichnis hatte das Kapitel noch gar nicht),
  Architektur 0.90 (§23.56-Nachtrag).
- **Logos als WebP (2026-10-25, Operator-Go)** — Show-Logo, Stationslogo,
  Auto-DJ-Logo und die Logos im Show-Import nehmen jetzt auch WebP an
  (bisher JPG/PNG/GIF; Formular-Validatoren, REST-Upload, `common.js`,
  `ImportExportShows`).  Beim Verkleinern auf 600 px schreibt `ImageSize`
  WebP (Qualität 90) und erhält den Alphakanal von PNG/WebP (vorher wurde
  Transparenz beim Verkleinern schwarz); ein unbekannter Bildtyp gibt
  "Bad file extension" statt einer ErrorException.  Probe mit einem
  transparenten 1200×800-WebP bestanden.  Handbuch AUTO_DJ, SETTINGS,
  IMPORT_EXPORT.
- **Bibliothek: Ordner `imported/tagless/` für Uploads ohne Interpreten-Tag
  (2026-10-24, Operator-Go zur Frage vom selben Tag)** — der Analyzer baute
  `imported/<Interpret>/<Album>/`; ohne Interpreten-Tag blieb nur
  `imported/`, 63 Dateien lagen dort neben den Interpreten-Ordnern.
  `organise_file` legt solche Dateien jetzt unter `imported/tagless/` ab
  (der Albumordner entsteht nur unter einem Interpreten; 6 Testfälle ohne
  Audio-Fixtures).  Umzugslauf `manage.py move_tagless` (Trockenlauf
  voreingestellt, `--yes` verschiebt und zieht `cc_files.filepath` in
  einer Transaktion nach, UUID-Suffix bei Namenskollision, Dateien mit
  Sendeplan-Zeile zwischen −2 h und +3 h werden übersprungen).
  Analyzer-Neustart nötig.  Abgenommen 2026-10-25 (zwei Test-Uploads,
  Umzug 63/63).  Manual LIBRARY „Importing tracks" + FAQ
  EN/DE/FR/ES, Architektur §23.71 (0.89).  Commit 47bfde8.
- **Podcasts: heruntergeladene Episoden werden auf Lautheit gemessen
  (2026-10-24, Operator-Go zum Backlog-Punkt „Podcast-Downloads umgehen den
  Analyzer")** — Codec-Probe über alle 134 Episoden-Dateien: nur MP3 (132)
  und OGG Vorbis (2), eine Formatnormalisierung braucht dieser Weg nicht;
  die Lücke war die fehlende EBU-R128-Messung (109 von 134 ohne Werte →
  Playout-Rückfallverstärkung pauschal −5 dB).  Neu
  `podcasts/loudness_queue.py`: nach dem Anlegen der Bibliothekszeile
  schickt die API dieselbe `loudness_only`-Nachricht an den Analyzer wie der
  Knopf Settings → Streams → „Measure loudness"; Antwort trägt
  `loudness_queued`.  Vier Tests (Hook, Broker-Ausfall ohne Folgen für den
  Download, Nachrichtenform, Fehlerpfad), Broker in allen Podcast-Tests
  gestubbt.  Live geprüft: Datei 701 nach 10 s gemessen (−18,3 LUFS).
  Bestehende Episoden holt der Knopf nach (nur Dateien ohne Werte).  API-
  Neustart nötig.  Architektur §23.41 Addendum (0.88).  Commit 382e926.
- **Bibliothek: sichtbare Spalten je Medientyp (2026-10-24, Operator-Go)** —
  Tracks, Playlists, Smart Blocks, Webstreams und Line-Ins merken sich je
  einen eigenen Satz sichtbarer Spalten, pro Benutzer und je Tabelle
  (Dashboard / Schedule Tracks); der Spalten-Knopf bearbeitet den Satz des
  offenen Reiters, ein nie angepasster Reiter startet mit einer Vorgabe je
  Typ.  `library.js` (`applyColumnProfile` in `setCurrentTable`,
  `column-visibility.dt` → Profil speichern), `UsersettingsController`
  `get/set-library-columns`, `Preference` Schlüssel
  `library_columns_by_type` / `library_builder_columns_by_type`.  Live in
  Chrome geprüft (alle fünf Reiter zeigen ihre Vorgabe).  Manual LIBRARY
  „Table layout" EN/DE/FR/ES, Architektur §23.42 Addendum (0.87).  Commit cc60fc7.

### Changed
- **GitHub Phase 4: Repo, erster Push, CI auf Windows** (2026-11-01, Operator).  Privates Repo
  `vibesbuilder/RASTATIME`, Push von `master` ohne `live-*`-Tags.  CI-Nachzieher: Workflows auf `master`,
  Geschwisterpakete vor dem Testpaket, ffmpeg + Fixture-Generator (`tests/fixtures/generate.sh` aus der Historie
  zurückgeholt), Prozesstabellen-Tests plattformunabhängig; Test-Matrix auf `windows-latest` mit Python 3.11/3.13
  (Produktplattform), Analyzer-Job bis zur Suite-Anpassung nicht blockierend (BACKLOG 🟡).  Erster ruff-Lauf
  des Repos (`fc269947`: 632 Auto-Fixes, 161 Dateien formatiert, begründete Ausnahmen in `.ruff.toml`), `tzdata`
  als Windows-Abhängigkeit von `rastatime_shared` (`a319f9ff`, zoneinfo ohne IANA-Datenbank auf dem Runner).
  Lauf #8 grün: ruff, shared, api-client, playout auf Windows 3.11/3.13, php; Analyzer meldet 47 bekannte Fehler
  ohne zu blockieren.
- **GitHub Phase 3: Historie bereinigt** (2026-11-01, Operator-Go).  `git filter-repo` im Spiegel-Klon:
  Audiodateien unter `scheduler/` (133 MP3, 1 WAV, 1 FLAC, 1.006 MB) und die vier Versionen von
  `config/icecast.xml` aus allen Commits entfernt, Autor/Committer per Mailmap auf den Betreiber vereinheitlicht,
  Trailer-Zeilen und Werkzeugnamen aus 1.135 Commit-Texten und 529 alten Dateiversionen ersetzt.  HEAD-Baum
  unverändert (gleicher Tree-Hash), 1.191 statt 1.193 Commits (ein leer gewordenes Feature/Revert-Paar vom
  2026-05-21), 37 Tags umgeschrieben, Pack 52 MB statt 1,07 GiB.  Live-Checkout umgehängt (Arbeitsbaum
  unberührt, Dienste weiter 200).  **Alle vor diesem Datum in CHANGELOG/BACKLOG/Doku zitierten Commit-Hashes
  sind alte Hashes**: Zuordnung in `docs/dev/history/commit-map-2026-11-01.txt`.  Rückfall-Tag
  `pre-rewrite-2026-11-01` bis zum `gc` (ausgeführt 2026-11-01, Operator-Ja; `.git` 23 MB statt 1,1 GB).
- **Marke Stufe B: Brücke protokolliert jede Nutzung, Live-Umschaltung, Phase 2 vorgezogen** (2026-10-29,
  nachmittags).  Die vier Python-Dienste laufen seit 14:16 unter den neuen Namen
  (`-m rastatime_*`, `rastatime-analyzer.exe`, `RASTATIME_CONFIG_FILEPATH`), `libretime.conf` ist gelöscht.
  Damit die Logs beweisen, ob die Brücke noch jemand braucht: der Finder meldet je Prozess und altem
  Paketnamen einmal `legacy name used (stage B bridge)` mit Aufrufer-Datei und -Zeile, der Konfig-Loader
  meldet vorhandene `LIBRETIME_*`-Variablen (nur Namen), `constants.php` schreibt `stage B bridge`-Zeilen
  ins PHP-Fehlerlog.  Neue Namen bleiben still (vier neue Tests, shared 45).  Phase 2 (Brücken entfernen)
  ab 2026-11-01/02 statt 2026-11-03.  Commit `cfa99323`.

- **Marke Stufe B: `libretime_*` → `rastatime_*` in Bezeichnern (2026-10-29,
  Operator-Go, Vorbedingung der GitHub-Veröffentlichung)** — die fünf
  Python-Pakete heißen `rastatime_api`, `rastatime_playout`,
  `rastatime_analyzer`, `rastatime_shared`, `rastatime_api_client`
  (Distributionen `rastatime-*`, Kommandos `rastatime-api`,
  `rastatime-playout-notify`, `rastatime-analyzer`), der Präfix der
  Umgebungsvariablen ist `RASTATIME_` (`RASTATIME_CONFIG_FILEPATH`), die
  Konfigdatei `config/rastatime.conf` (+ `.example`), die gettext-Domäne
  `rastatime` (`rastatime.po/.mo`), die PHP-Klassen `Rastatime_Auth_Adaptor_*`,
  `Rastatime_Model_FreeIpa`, `RastatimeFileNotFoundException`, der
  Session-Namespace `rastatime` (meldet alle Browser-Sitzungen einmal ab),
  das Wavesurfer-Skript `rastatime.js`; Skripte, nssm-Installer, CI,
  Tests und Doku folgen.  **Brücke bis 2026-11-01/02** (Operator: fünf Tage, am 2026-10-29 vorgezogen):
  Stub-Pakete unter den alten Namen + Meta-Path-Finder
  (`rastatime_shared.compat.legacy_names`) liefern dieselben Modulobjekte,
  `-m libretime_*` und `DJANGO_SETTINGS_MODULE=libretime_api…` starten
  weiter, Konfig-Loader/CLI/PHP lesen `LIBRETIME_*` nach `RASTATIME_*`,
  `libretime.conf` gilt neben fehlender `rastatime.conf`, die alten
  Konsolen-Kommandos bleiben als zweite Entry-Points.  Außerhalb des Repos:
  pip-Neuinstallation der fünf Pakete, nssm-Parameter der vier
  Python-Dienste, Konfigdatei umbenennen (Umschalt-Skript, Operator).
  Nicht umbenannt: Upstream-Kopien (`docs/upstream`, `infra/upstream`),
  Upstream-URL-Konstanten, Composer-Paket `libretime/propel1`, Historie
  (CHANGELOG, `docs/dev/history`), Produktname LibreTime in Herkunfts-Prosa.
  Architektur §23.77 (0.103).  Commits `d07b4890` (CONTRIBUTING) + `20364f4f` (Stufe B).  Nebenbei: `tests/unit/api/test_migration_baseline.py`
  auf Migration 0073 nachgezogen (drei Tests rot seit 2026-10-25).
- **Veröffentlichung Phase 0, Nachträge (2026-10-29)** — `AGENTS.md` in
  `CONTRIBUTING.md` aufgenommen (Projektziele, Nicht-Ziele, Quellen-Rangfolge,
  Plattform- und Architekturregeln, Sprachregeln, Arbeitsweise; Spielregeln
  auf den heutigen Stand: Liquidsoap als Engine, vier UI-Sprachen,
  `scripts/run_tests.ps1`) und aus dem Repo entfernt; Werkzeugnamen aus
  den historischen Planungsdateien und dem Architektur-Draft entfernt;
  Betreiber-E-Mail im HTTPS-Runbook durch die GitHub-noreply-Adresse ersetzt.
- **Repository-Aufräumen für die Veröffentlichung, Phase 0 (2026-10-28,
  Operator-Go GitHub-Thema)** — die vier Planungsdateien vom Projektstart
  (BLOCKERS_T0.1, IMPLEMENTATION_PLAN, POST_IMPLEMENTATION, CLEANUP_INVENTORY)
  und die seit Mai nicht mehr gepflegte `readme.txt` (0.25.1) liegen jetzt
  unter `docs/dev/history/`; Verweise in FORK_NOTES, RATIONALE, UPGRADE und
  AGENTS zeigen dorthin bzw. auf das CHANGELOG, das die `readme.txt`-Pflicht
  ersetzt.  Operator-Runbooks und BACKLOG nennen keine zweite Rolle mehr
  (Verifikationsschritte sind als lesend beschrieben, Regelverweise zeigen
  auf die Projektregeln).  Lokale Werkzeug- und Zustandspfade werden nicht
  mehr in der `.gitignore` aufgezählt, sondern lokal in `.git/info/exclude`
  bzw. über das Muster `_*/` ignoriert.  Vier verwaiste Worktree-Branches
  (alle vollständig in master) entfernt; Commit-Identität auf das
  GitHub-Konto des Betreibers gesetzt.
- **Liquidsoap: weiche Speichergrenze des geplanten Neustarts auf 2560 MB
  (2026-10-28, Operator-Go)** — Auswertung der Playout-Logs 16.–28.10.:
  mit Stereo Tool startet die Hauptinstanz bei ≈ 1000 MB, ein voller
  Musiktag (350–410 Titel) legt 16–19 MB/h zu, ruhige Tage 8–10 MB/h; die
  Vorgabe 1536 MB war nach ≈ 30 h erreicht, der Speicher-Auslöser startete
  die Engine faktisch jede zweite Nacht (21.10., 27.10.) und das 7-Tage-
  Intervall kam nie zum Zug.  `RASTATIME_LIQUIDSOAP_RESTART_AT_MB=2560`
  am PLAYOUT-Dienst gesetzt (nssm, harte Grenze 3072 unverändert, 16 GB RAM,
  Working Set nur 483 MB), wirksam nach PLAYOUT-Neustart → etwa jede vierte
  Nacht.  Manual LOCAL_MACHINE EN/DE/FR/ES: Hinweis zur Basis mit Stereo
  Tool.  Upgrade auf Liquidsoap 2.5.0-rc1 (erster win64-Build auf OCaml
  5.5.0) erneut evaluiert: Defer (RC, Mehrkern-Rückrufe, Fade-Bruch, Leck
  ungemessen) — Details BACKLOG.  Commit 2bacf05f.  Nachtrag: Banner-
  Schwelle `RASTATIME_LIQUIDSOAP_MEMORY_WARN_MB=2816` gesetzt (Vorgabe 2048
  läge unter der weichen Grenze), wirksam nach dem nächsten PLAYOUT-
  Neustart; Manual ×4 ergänzt.  Commit 91441fed.
- **Kalender: „Add this show" / „Update show" sehen aus wie „New Show"
  (2026-10-28, Operator-Meldung)** — die beiden Absende-Knöpfe des
  Sendungsdialogs waren graue jQuery-UI-Knöpfe mit dem hellblauen Plus des
  Themes (`ui-icon-plusthick`).  Jetzt `btn-new` (Sekundärfarbe, weißes
  Plus-Glyph wie der Kalenderknopf); eine Regel in `add-show.css`
  übersteuert den grauen `.ui-widget-content .ui-button`-Hintergrund und
  den dunkelgrauen Hover aus `styles.css`.  Gemessen in Chrome: beide
  Knöpfe #5a4080, 26 px hoch, Rand wie „New Show".  Commit 65e8d766.
- **Settings: ein Save pro Seite (2026-10-27, Operator)** — bisher hatte
  General / Streams Save oben + unten, Auto DJ nur oben, My Profile nur
  unten; Local Machine oben ein Save, das nur die Soundkarte speicherte,
  plus fünf Abschnitts-Saves („Save“, „Save Folder“, „Save FTP import“,
  das Massenimport-Kästchen speicherte beim Anklicken); Backup zwei
  („Save settings“, „Save automatic backups“).  Jetzt: jede Seite mit
  Einstellungen hat ein **Save oben rechts und dasselbe unten**.  Auf
  Local Machine und Backup speichert es nacheinander (in
  Seitenreihenfolge) nur die Abschnitte, deren Felder sich seit dem
  Laden / letzten Speichern geändert haben - unveränderte werden nicht
  erneut gesendet (Soundkarte und 24/7-Aufnahme lösen im Playout eine
  Neukonfiguration aus); ein fehlgeschlagener Abschnitt bleibt offen und
  wird beim nächsten Save wiederholt.  Neues `js/airtime/preferences/
  pagesave.js` (`RtPageSave.register / markSaved`), Abschnittsmeldungen
  bleiben, Zusammenfassung neben dem Knopf.  Aktionsknöpfe (Apply now,
  Scan Now, Fetch now, Check, Move library, Back up now, Cancel) bleiben.
  Auto DJ hat wieder ein Save unten (2026-05-25 entfernt), My Profile
  eins oben.  Drei neue Texte DE/FR/ES (`.mo` neu gebaut, wirksam nach
  dem nächsten Apache-Neustart).  Live geprüft mit abgefangenen POSTs:
  keine Änderung → „No changes to save.“ ohne Anfrage; vier geänderte
  Abschnitte → genau deren vier Endpunkte in Seitenreihenfolge mit
  CSRF-Token; Fehler in einem → nur dieser beim zweiten Klick.  Handbuch
  LOCAL_MACHINE + BACKUP ×4.  Commit 98a8329.
- **„Repeat of show“ bietet nur noch wiederholbare Quellen an
  (2026-10-27, Operator)** — bisher jede Sendung mit bevorstehender
  Instanz oder einer der letzten 60 Tage, auch vergangene
  Live-Sendungen, von denen man nicht wusste, ob sie aufgenommen waren.
  Jetzt: jede Sendung, die noch kommt oder gerade läuft, und eine
  vergangene (60 Tage) nur, wenn ihre letzte beendete Instanz - die,
  die die Befüllung kopieren würde - vollständig wiederholbar ist: nur
  Tracks, oder die Aufnahme ist importiert (Bedingungen wie
  `recordingOf`).  Live 409 → 321 Einträge; weggefallen sind 88
  vergangene Live-Sendungen ohne Aufnahme, die aufgenommenen
  „Listen Up“-Proben bleiben.  Nebenbei behoben: eine gespeicherte
  Quelle, die nicht (mehr) in der Liste stand (z. B. älter als 60
  Tage), erschien als „None“ und ging beim nächsten Speichern still
  verloren - sie wird jetzt immer mit angeboten.  Handbuch CALENDAR ×4.
  Probe `C:/Temp/optd/repeat_options_probe.php` (nur lesen).  Commit a28960e.
- **Settings-Feinschliff: fünf Punkte (2026-10-27, Operator)** —
  (1) **Users / Track Types:** das Plus von „New User“ / „New Track Type“
  und die Lösch-Kreuze der Listen in der Sekundärfarbe (weißes
  Sprite als Maske, folgt Settings → General); vorher Redmond-Blau, die
  alten grauen Regeln griffen nicht mehr (Panel ist `.ui-widget`, nicht
  `.ui-widget-content`).  Nachtrag (Operator, gleicher Tag): die
  Lösch-Kreuze stattdessen in der Primärfarbe, beim Überfahren in der
  Sekundärfarbe.  Zweiter Nachtrag: „New User“ / „New Track Type“ sind
  jetzt derselbe Knopf wie „New Show“ im Kalender (`btn btn-small
  btn-new`, weißes Plus auf der Sekundärfarbe, 12 px; jQuery UIs
  `.ui-widget button` setzte 11 px), statt jQuery-UI-Knopf mit
  eingefärbtem Plus.
  (2) **Show Templates:** Rename und Delete (beim Umbenennen Save /
  Cancel / Delete) untereinander, bündig und gleich breit
  (`.rt-button-stack`, 73 px).
  (3) **Auto DJ:** alle Eingabe- und Auswahlfelder 210 px breit wie die
  Logo-Vorschau (vorher 388 / 300 / 276 / 156 px).
  (4) **Streams → Loudness measurement:** der Zählstand und beide Knöpfe
  je in einer eigenen Zeile, die Knöpfe gleich breit.
  (5) **General → Styling:** die leeren Zeilen über „Station Favicon“ und
  „Primary Color“ entfernt (leere Bezeichnungszeilen der Remove-Knöpfe,
  wie beim Logo ausgeblendet; die Remove-Zeile klappt zusammen, solange
  kein Bild gesetzt ist) - je 34 px weniger.
  Alle Punkte live gemessen (nur lesend).  Commit 81ed301.
- **Feinschliff-Nachtrag: Mehrfach-Bearbeiten und Show-Dialog
  (2026-10-27, Operator)** —
  (1) **Bibliothek „Edit“ mit mehreren Titeln:** jedes Feld steht in der
  Zeile seiner Bezeichnung (CSS-Grid: Bezeichnungsspalte so breit wie die
  längste Bezeichnung der Sprache, FR / ES 158 px, daneben die 300-px-
  Felder; Hinweise bleiben unter ihrem Feld; Bezeichnungen auf die
  26-px-Felder zentriert, ±0,5 px).  Der Dialog wird dadurch 708 statt
  903 px hoch.
  (2) **Show-Dialog:** die 6 px unter „Repeat of show“ gelten jetzt auch
  für Select Playlist, Select Intro Playlist und Select Outro Playlist
  (Autoloading Playlist) sowie Background Colour und Text Colour (Style);
  vorher 0 px.  Live gemessen (nur lesend; Dialoge ohne Speichern
  geschlossen).  Commit c2541f8.
- **Oberflächen-Feinschliff: sieben Punkte (2026-10-27, Operator)** —
  (1) **Bibliothek „Edit“ mit mehreren Titeln:** der Dialog trägt den
  dunklen Rahmen der Kalender-Dialoge (#2f2f2f, Titelleiste #4a4a4a,
  Beschriftungen #ccc, Hinweise #999) statt Redmond-Weiß.
  (2) **Bibliothek „Show“:** 200 Zeilen pro Seite als neue Stufe.
  (3) **Bibliothek:** die Spalten Preview und Cover ohne Überschrift und
  schmaler (34 / 42 px statt ~60 / ~50 px); im Columns-Menü heißt Cover
  weiter „Cover“ (`columnText`).
  (4) **Line-In-Editor:** Device und Channels stehen neben ihrer
  Bezeichnung und sind 200 px breit wie die übrigen Felder (vorher
  `width:100%` eines inhaltsbreiten `dd`; der lange Kanal-Hinweis schob
  Channels unter die Bezeichnung); der Hinweis bricht auf 200 px um.
  (5) **Smart Block, Advanced Options:** die Bezeichnungsspalte ist so
  breit wie die längste Bezeichnung der aktuellen Sprache (gemessen beim
  Aufklappen, mindestens die bisherigen 40 %), also kein Umbruch mehr bei
  „Allow last track to exceed time limit:“ in schmalen Editoren (480 px:
  249 px, alle neun Bezeichnungen einzeilig).
  (6) **Kalender:** das Raster-Intervall-Auswahlfeld füllt die ganze
  Ecke oben links (über die Zelle gelegt, ohne Rand und 4-px-Abstand);
  Standard-Intervall 10 statt 30 Minuten für alle ohne eigene Wahl
  (gespeichert hatten nur opuser 10 und testuser 15).  Handbuch CALENDAR
  ×4: das Einrasten beim Ziehen folgt diesem Intervall (die Angabe
  „15 Minuten, unter Allgemeine Einstellungen“ war falsch).
  (7) **Show-Dialog, Abschnitt Repeat:** 6 px zwischen „Repeat of show“
  und dem Auswahlfeld (vorher 0).
  Alle Punkte live gemessen (nur lesend; Dialoge geöffnet und ohne
  Speichern geschlossen).  Commit 8859ae6.
- **Reiter in Playout History und Kopfzeile der Status-Tabelle im dunklen
  Design (2026-10-26, Operator)** — beide kamen noch im hellen
  jQuery-UI-Theme „Redmond“: Reiter Log Sheet / File Summary / Show
  Summary hellblau mit blauer Schrift, der aktive weiß mit oranger Schrift;
  die Spaltenköpfe Service / Description / Status unter Settings → Status
  hellblau mit blauer Schrift.  Jetzt Reiter `#4a4a4a` / Schrift `#ccc`,
  Hover und Tastaturfokus `#505050` / weiß, der aktive Reiter geht in den
  `#3a3a3a`-Rahmen über und trägt oben eine Linie in der Primärfarbe; die
  Status-Kopfzeile wie die übrigen Tabellenköpfe `#575757` / `#ccc`.
  Gefunden bei der Suche nach übrigen Blautönen (22 Seiten in Brave
  gescannt; sonst nur die Datenfarben im Listener-Stats-Diagramm, die
  bleiben).  Live geprüft (aktiv, inaktiv, Hover, Reiterwechsel).
  Handbuch SETTINGS ×4: Primärfarbe nennt den aktiven Reiter.  Commit cb18def.

- **Widgets in der Stationssprache (2026-10-25, Operator)** — Datum,
  Monats- und Wochentagsnamen samt Abkürzungen folgten bisher der
  Browsersprache der Besucher (ein deutscher Browser zeigte „25. Okt.“
  auch bei englischer Station).  Jetzt gilt überall die Stationssprache
  (Settings → General → Default Language): `EmbedController` setzt sie
  als `<html lang>` (BCP 47, z. B. `de-DE`) in allen zehn Widget-Seiten,
  *Weekly Schedule*, *Next/Latest Shows* und *Multi-View Schedule*
  (Datumsbereich, Uhrzeiten im Show-Dialog) formatieren damit;
  FullCalendar hatte die Sprache schon.  Der Tag in „On Air <Datum>“
  (*On Air Today* mit `?day`) kommt über `IntlDateFormatter` in der
  Reihenfolge der Sprache (en_US „Sat, Oct 31, 2026“, de_DE „Sa., 31.
  Okt. 2026“; vorher immer englisch).  Fehlende Übersetzungen de/fr/es
  ergänzt: „2 Days“, „Previous/Next week“, „On Air Today“, „On Air %s“,
  „Open show page“, „Latest/Next Shows“, „Multi-View Schedule“ (`.mo`
  neu gebaut, wirksam nach Apache-Neustart).  Nicht betroffen: Datums-
  und Zeitauswahl von *Track History* (native Browser-Felder).  Live
  geprüft: alle Routen 200 mit `lang="en-US"`; deutscher Browser zeigt
  jetzt „Oct 19 – Oct 25 2026“ / „Mon 19“; simuliert de-DE „19. Okt. –
  25. Okt. 2026“ / „Mo 19“ und Multi-View „Mo. 19.10.“, es-ES „sáb, 31
  oct“.  Handbuch WIDGETS und SETTINGS ×4.  Commit 523e7ce.
- **Widgets: Wochenbeginn aus den Einstellungen, „Today“ links, Titel
  für „On Air Today“ (2026-10-25, Operator)** — *Weekly Schedule* zeigt
  die Woche ab dem Tag aus Einstellungen → Allgemein → Week Starts On
  (vorher ab heute, die Einstellung wurde nicht beachtet; heute ist
  weiter vorausgewählt, ◀/▶ blättern wochenweise).  *Multi-View
  Schedule*: Wochenansicht ebenfalls ab diesem Tag (vorher fest Montag),
  der Knopf „Today“ steht ganz links.  *On Air Today*: Überschrift etwas
  kleiner (~21 -> ~18,5 px) und als **Title** auf Settings → Widgets →
  On Air Today einstellbar (leer = „On Air Today“ in der
  Stationssprache; ein über `?day` gepinnter Tag behält „On Air
  <Datum>“).  Live geprüft (Woche Mo 19. – So 25., nächste ab Mo 26.;
  Multi-View-Spalten Mo–So).  Handbuch WIDGETS und SETTINGS ×4.
- **Widgets: kleinere Schrift für Uhrzeit und Showname (2026-10-25,
  Operator)** — *Weekly Schedule*: Zeilen 19,2 px -> ~13,8 px (`0.72em`,
  Abstand und Uhrzeitspalte skalieren mit); bei 350 px Breite passt das
  Modul ohne waagrechtes Scrollen, je Tag enden nur noch 1-5 sehr lange
  Namen mit „…“ (vorher am Sonntag 12 von 26); der Datumsbereich oben
  19,2 px -> ~16,3 px (`0.85em`, auch „29. Dez. 2026 – 4. Jan. 2027“
  bleibt einzeilig).  *On Air Today*: Zeilen
  17,6 px -> ~15,8 px (`0.9em`), die Überschrift bleibt.  Live gemessen
  bei 350 px; das Stylesheet trägt eine Prüfsumme, eingebettete Seiten
  laden es beim nächsten Aufruf neu.  Handbuch WIDGETS ×4: Hinweis für
  Smartphones.
- **Rolle „Super Admin“ stillgelegt, Löschschutz für `admin` (2026-10-25,
  Operator-Go Option B)** — Migration `0073_retire_super_admin` macht
  S-Konten zu Admins (hier keine vorhanden) und markiert eine Station, die
  schon Titel oder Sendungen hat, als eingerichtet.  Der Einrichtungsdialog
  Sprache/Zeitzone gilt jetzt Admins (war nur für S und erschien deshalb
  nie); eine Neuinstallation zeigt ihn beim ersten Admin-Login.
  LDAP/FreeIPA- und Header-Anmeldungen aus der Super-Admin-Gruppe werden
  Admins.  Entfernt: Sonderbehandlung im Benutzer-Dialog samt Hinweis von
  heute Abend, Namens-Sonderfall in Mein Profil, ungenutzter Decorator
  `SuperAdmin_Only`.  Neu: Das Installationskonto `admin` kann nicht
  gelöscht werden - Benutzerseite (kein Löschen-Symbol, Server lehnt ab)
  und API v2 (`DELETE /api/v2/users/<id>` -> 403; wirksam nach dem
  API-Neustart).  Die Rolle `S` bleibt in ACL und Konstanten als
  harmloser Alias von Admin.  Handbuch ×4: vier Rollen, Rollentabelle in
  „Erste Schritte“ korrigiert, Inhaltsverzeichnisse.  API 180 Tests
  (2 neu).  Architektur §23.72 (0.93).
- **Rollen-Folgepunkte und Kapitel „Einstellungen“ geprüft (2026-10-25,
  Operator-Go)** — (1) Der Benutzer-Dialog zeigt für einen Super Admin
  jetzt „The Super Admin changes their own details under My Profile.“
  (DE/FR/ES übersetzt; das Element fehlte, der Dialog blieb leer).
  (2) Program Manager öffnen Einstellungen → Show Templates (ACL-Privileg
  + Menü); die Widgets-Seiten sind nur noch für Program Manager und
  Admins (ACL `embeddablewidgets` von Gast auf PM, Menü für Gäste/DJs
  ausgeblendet; die öffentlichen Einbettungen laufen weiter über `embed`).
  (3) Kapitel `SETTINGS` ×4 gegen die Oberfläche geprüft und neu
  gegliedert: echtes Menü (11 Seiten mit Rolle), Seite Allgemein mit
  ihren tatsächlichen Abschnitten und Feldern (u. a. Logo bis 1 MB,
  Stations-Zeitzone nur Anzeige aus `libretime.conf`), Seite Status mit
  Komponenten, Speicherplatz, Neustart-Knöpfen und Adresslisten.
  Entfernt, weil es sie nicht gibt: Tools-Menü (DB-Konsole, Log-Viewer,
  Cache-Reset), E-Mail/SMTP, Dashboard-Vorausschau und -Intervall,
  Standard-Aufnahme, Localisation-Seite.  Rollen-Kapitel ×4: Der Super
  Admin ist eine Airtime-Altrolle - die Installation legt `admin` als
  Admin an (`data.sql`), auf dieser Station gibt es keinen Super Admin.
- **Handbuch: Benutzer und Rollen neu, Rollen-Aussagen der Kapitel
  korrigiert (2026-10-25, Rollen-Audit Paket 5)** — `USERS_AND_ROLES` in
  EN/DE/FR/ES neu geschrieben nach dem auditierten Stand: Rollen,
  Berechtigungsmatrix (Gast/DJ/Program Manager/Admin), Benutzer verwalten,
  Mein Profil, Logins für Live-Einwahlen, API-Zugriff, Sitzung/Cookie/
  Anfrage-Token, Login-Schutz (übernommen), typische Verteilung und FAQ.
  Das alte Kapitel beschrieb Funktionen, die es nicht gibt (Benutzer
  deaktivieren, Passwort-Reset-Dialog, persönliche API-Schlüssel,
  Letzter-Login-Spalte, DB-Konsole, „nur Super Admin ernennt Admins“,
  DJs bearbeiten eigene Sendungen und sehen nur eigene Tracks, 8-h-Sitzung).
  In allen vier Sprachen zudem korrigiert: `SETTINGS` (Program Manager
  sehen Auto DJ und Mein Profil; Benutzer-Zeile; Super-Admin-FAQ),
  `LINE_IN` (Line-Ins verwalten PM+, DJs sehen keine), `CALENDAR`
  (Meldung „not allowed to schedule show“ = nicht Host; DJs verschieben
  keine Sendungen), `LIBRARY` (Smart Blocks durchsuchen für jede Rolle
  die ganze Bibliothek), `SHOW_TEMPLATES` (Vorlagen nur PM+),
  `ANALYTICS` (DJs bearbeiten das Protokoll ihrer Sendungen).
- **Rollen und Oberfläche nach dem UI-Test des Operators (2026-10-25)** —
  **Gäste**: die Bibliothek zeigt statt einer leeren Tabelle „You don't have
  permission to view the library.“ (der vorhandene 403-Hinweis fand im
  DataTables-1.13-Layout keinen Platzhalter mehr; gemeinsamer Helfer
  `AIRTIME.widgets.Table.showAccessDenied`, gilt auch für den
  Podcast-Reiter); „Neu“-Menü und „Upload“ sind für Gäste ausgeblendet
  (Upload endete auf der Fehlerseite).  **Programm-Manager** bedienen den
  Auto DJ: ACL `preference` nur für `auto-dj` und den Logo-Upload,
  Menüpunkt Settings → Auto DJ; die übrigen Einstellungsseiten bleiben
  Admin.  DJs und Gäste sehen den AUTO-DJ-Status im Kopfbereich ohne Link
  (vorher Fehlerseite).  **Fehlerseiten**: neue Grafik als Inline-SVG
  (`partialviews/error-graphic.phtml`) statt `images/maintenance.png` -
  Signal und Warnzeichen folgen der eingestellten Primärfarbe (das PNG
  trug noch das alte Orange).  **Kalender**: das Intervall-Dropdown oben
  links in Tages-/Wochenansicht (1m … 60m) zeigte den gewählten Eintrag nur
  abgeschnitten - die 39 px breite Zeitachse ließ neben dem nativen Pfeil
  ~14 px Text; jetzt schlanker gezeichneter Pfeil und 48 px Zeitachse
  (Mindestbreite am Label, nicht am Rahmen - dort kollabiert FC6s
  Breitenabgleich).  (Eine zwischenzeitliche Hervorhebung der
  Day/Week/Month-Knöpfe war ein Missverständnis und ist zurückgenommen.)
- **MP3-Stream wieder mit 44,1 kHz statt 48 kHz (2026-10-25, Operator-Go
  zum Backlog-Punkt „Resampler im Signalweg")** — der Wert stand in
  Settings → Streams → Stream 1 → Sample Rate; der Mix läuft mit 44,1 kHz,
  FFmpeg rechnete den MP3-Ausgang daher vor dem Encoder um.  Umstellung im
  Dialog, kein Code: Fingerabdruck 12:07:21 erkannt, geplanter Neustart an
  der Titelgrenze 12:15:00 (5,0 s, Aufhol-Einstieg), Mount `/rastatime`
  seit 12:15:17 mit 44.100 Hz; AAC war 44,1, Opus bleibt 48 (Pflicht).
  Manual STREAMS „Sample Rate" EN/DE/FR/ES: Dialog bietet 44,1 / 48 kHz
  (nicht 22,05 / 32), 44,1 = Mix-Rate, Standby nach Änderung neu starten.
  Commit 794a74f.
- **Covers: nur noch JPGs, Data-URIs bei Bedarf (2026-10-24, Operator-Go)**
  — `FileDataHelper::saveArtworkData` schrieb je Cover zehn Dateien: das
  Original als Data-URI-Textdatei, fünf JPG-Größen und vier Data-URI-Kopien
  davon (183.359 Dateien / 8,5 GB unter `imported/artwork/`).  Jetzt
  schreiben `saveArtworkData`, `resetArtwork` und `setArtwork` nur die fünf
  JPGs (`resizeGroupFromBlob`: GD aus dem Bild im Speicher, PNG/GIF/WebP
  werden zu JPG), `getArtworkData` baut die Data-URI aus `<base>-<size>.jpg`
  und fällt auf die alte Textdatei zurück; `/api/track?return=artwork-data`
  / `-32` liefern das JPG.  Aufräumlauf `manage.py artwork_prune_datauri`
  löscht die Textdateien nur neben einem vorhandenen `-512.jpg`
  (Trockenlauf: 91.677 Dateien / 4,35 GB; ausgeführt 2026-10-25: 91.677
  gelöscht, 0 Fehler, Ordner 8,5 → 4,34 GB).  Live geprüft: Bibliothekszeilen
  (32 px), Editor (256 px), Now Playing, fünf API-Varianten je 200
  image/jpeg.  Manual LIBRARY EN/DE/FR/ES, Architektur §23.71 (0.89).  Commit 47bfde8.
- **Kosmetik Show-Formular, Import / Export, Backup (2026-10-24,
  Operator-Meldung)** — (1) New/Edit Show → Repeats: unter den Monats-
  („Select Months") und den Tageskästchen lagen 0 px bis „Repeat By" bzw.
  „Date End"; das `dd` umschloss seine gefloateten Kästchen nicht
  (`dashboard.css` blendet jedes `.clearfix:after` mit `!important` aus),
  die vorgesehenen 15 px liefen ins Leere.  Jetzt `display: flow-root`
  für beide (`add-show.css`), gemessen 15 px.  (2) Settings → **Import /
  Export** (Menü, Überschrift, DE/FR „Import / Export", ES „Importar /
  Exportar", Handbuch in allen vier Sprachen); die Export-Kästchen stehen
  untereinander.  (3) Settings → Backup: der Abschnitt „Restoring" steht
  ganz oben (Handbuch-Hinweis ×4).
- **Icecast 2.4.4 → 2.5.0 (2026-10-24 14:02, Operator)** — 2.4.4 fällt Ende 2026
  aus der Pflege.  Installer (win64, SHA-512 gegen xiph.org geprüft) nach
  `C:\Tools\Icecast-2.5.0`, Testinstanz auf Port 8010 mit Kopie der
  Live-Konfiguration (`C:/Temp/optd/icecast25/ice25_test.py`: Status,
  status-json, stats.xml, Quellen, Hörer, Fallback-Kette, Metadaten,
  killsource; drei Produktions-Encoder aus Liquidsoap).  Befund: der
  Windows-Build sendet ohne `<charset>UTF-8</charset>` je Mount leere
  ICY-Titel („No charset found for ISO8859-1"), mit der Zeile Titel inkl.
  Umlaut; `<mime-types>` muss absolut stehen.  Umschalten per NSSM
  Application/AppDirectory, Standby vorher stoppen (hängt am Dienst).  Live
  geprüft: sechs Mounts, Liquidsoap 14:02:06 verbunden, Statistik ohne 401,
  öffentlicher Stream „Server: Icecast 2.5.0", ICY-Titel ab dem nächsten
  Titelstart 14:06.  Rückfall: 2.4.4-Ordner + `icecast.xml.2.4.4-backup`.
  `COMPONENTS.md`, `RESTART_ORDER.md` §5.4, BACKLOG.
- **Line-In: frischer `input.http` je Slot (`685dc17`, §23.68) live abgenommen
  (2026-10-23)** — seit dem PLAYOUT-Neustart vom 22.10. 11:16 liefen zwei
  Line-In-Slots: 22.10. 19:07–22:00 (`linein_http_in_1`) und 23.10. 08:15–09:45
  (`linein_http_in_2`, der kritische zweite Slot nach einem Stopp).  Beide
  dekodierten den Capture-Mount binnen 1 s und schalteten auf Sendung; die
  24/7-Aufnahme zeigt 08:15–09:45 durchgehend −21 bis −25 LUFS (Input Gain
  −10 dB), kein `silence_fallback`.  Backlog-Punkt 5 der Live-Tabelle.
- **Betrieb: Stereo-Tool-Kette am Stream gemessen (2026-10-23)** — ffmpeg
  `ebur128` am MP3-Mount nach dem Neustart mit gültiger Lizenz und Repo-Preset:
  5 min Datei-Sendung −22,8 LUFS (LRA 10,6, TP −11,5 dBTP), 3 min −24,1 LUFS;
  die Titel-Normalisierung kommt unverändert am Stream an; BBC-Webstream
  19:01–19:06 −22,9 LUFS (LRA 4,9, TP −7,5 dBTP).  Der −1-dBTP-Limiter greift
  bei diesem Material nicht (Offline-Nachweis vom 21.10.).  Backlog-Punkt 4
  der Live-Tabelle.
- **Betrieb: Windows-Updates Oktober 2026 + BIOS M5OKT41A installiert (2026-10-23,
  Operator)** — Build 26200.9711 (KB5127648/KB5127690/KB5127647), BIOS 1.65 per
  Lenovo Commercial Vantage, Neustart 18:01 geprüft (Tascam per Name, Line-In,
  Stereo Tool, Icecast, Aufhol-Start, Preflight sauber).  BIOS-Update stellte
  SecureBoot auf Enabled, HardDiskPre-delay auf Disabled, OptionKeysDisplay auf
  Disabled, PhysicalPresenceforClear auf Enabled; AfterPowerLoss = Last State
  blieb.  Offen: TPM-Firmware 15.25.  26H2 bleibt Defer.  `COMPONENTS.md`,
  BACKLOG.  Backups liegen seit 2026-10-19 auf E:, Medienspiegel aus (Operator).
- **Smart Blocks: „played lately"-Fenster in Minuten, keine Wiederholung
  innerhalb einer Playlist (2026-10-23, Operator-Go)** — (1) „Exclude
  tracks/artists played in the last N" wird in **Minuten** eingetragen
  (1..525600, Vorgabe 1440 = 24 h); Kriterien-Zeilen
  `exclude_played_lately_minutes` / `exclude_artists_lately_minutes`,
  alte `*_hours`-Zeilen werden bis zum nächsten Speichern als Stunden × 60
  gelesen (`Block::excludeWindowMinutes`), keine Migration.  Formular,
  Ansicht, JS und Import/Export (schreibt `*_minutes`, liest `*_hours`
  weiter) folgen; Manual LIBRARY + IMPORT_EXPORT in EN/DE/FR/ES.  (2) Eine
  Playlist wird Block für Block im Speicher aufgelöst und erst danach
  eingefügt, darum sah der „geplante Zeilen zählen"-Teil des Filters die
  Wahl eines früheren Blocks derselben Playlist nicht: zwei
  „Dayteaser"-Blöcke in „BBC News 17h" wählten denselben Teaser.  Der
  Füllkontext führt jetzt die bisher gesammelten Datei-IDs
  (`Block::setPickedInFill`, von `AutoPlaylistManager::expandPlaylist` und
  `Scheduler::retrieveMediaFiles` vor jedem dynamischen Block gesetzt); bei
  aktivem Titel-Filter sind sie ausgeschlossen, bei aktivem Artist-Filter
  ihre Artists.  Rollback-Probe `C:/Temp/optd/fill_exclude_probe.php 121
  29787` (Stundenzeile 1 → 60 min, zweite Wahl wiederholt die erste nicht,
  Speichern schreibt Minuten-Zeilen); Block-Editor live geprüft (Block 121
  zeigt 60).  Hinweis: spät am Tag kann der „fits today"-Pool nur einen
  Teaser enthalten, dann bleibt der zweite Block leer statt zu
  wiederholen.  Architektur §23.21 Addendum (0.86).  Commit 576b1fa.
- **Kalender → View: „Length" je Zeile ist die Zeilenlänge (2026-10-23,
  Operator-Go)** — die Spalte zeigte die Rohlänge des Mediums (volle
  Dateilänge, Webstream-/Line-In-Länge), neben cue- und
  crossfade-bewussten Startzeiten.  Jetzt Cue-Out minus Cue-In der
  Sendeplanzeile wie im Show Builder (`ShowInstance::getShowListContent`,
  alle drei UNION-Zweige; Live-Zeilen tragen Cue-In 0 / Cue-Out =
  Clip-Länge).  Das Feld `length` des Sendeplan-Feeds der Widgets
  (`ApiController`, gleiche Abfrage) folgt.  Live geprüft an BBC News
  15:00: „Intro BBC News" 5.9 statt 6.0.  Manual CALENDAR (View-Zeile)
  in EN/DE/FR/ES.  Commit 27e9afe.
- **Kalender: eigenes Icon für den Kontextmenü-Eintrag „Teasers" (2026-10-23,
  Operator)** — der Eintrag teilte sich das Auge von „View".  Neues
  16-px-Megafon als SVG (`css/images/icon_teaser_cm.svg`, #333 wie die
  übrigen Menü-Icons), Regel `.context-menu-item.icon-teaser` in
  `jquery.contextMenu.css`, beide Menüzweige in `CalendarService` auf
  `'icon' => 'teaser'`.  Im Kalender live geprüft (Chrome, Menü einer
  vergangenen Sendung).

### Fixed

- **Settings → Streams speicherte auf frischer Datenbank nicht** (2026-11-02, Install-Probe Befund 1):
  ohne `stream_label_format` war kein „Stream Label“-Radio vorgewählt (`0 == ''` ist unter PHP 8 falsch),
  der Browser schickte kein `streamFormat`, `setStreamPreferences` warf HTTP 500.  Jetzt Default `'0'` im
  Modell, Vergleich als Integer in der Ansicht, `?? '0'` im Controller.
- **Stille Station nach ungeplantem Liquidsoap-Neustart** (2026-11-02, Befund 2): die Neustart-Erkennung
  (Prozesstabelle / uptime) setzte Gates und Sentinel zurück, vergaß aber den laufenden Titel nicht - die
  frische Instanz blieb auf `silence_fallback`.  Jetzt werden `_playing_key` / `_current_event` /
  Vorwärmung geleert und der Refresh-Durchlauf armiert den Titel als Catch-up am Offset, wie beim
  PLAYOUT-Start.  Zusätzlich loggt `_on_file_start` eine unerwartete Ausnahme des Timer-Threads statt sie
  stumm nach stderr zu verlieren.  **Ursache aus dem VM-Log** (Operator, 2026-11-02): kein Hänger - der
  geplante Neustart am PLAYOUT-Start lief parallel zum Start-Catch-up, der Push landete in der sterbenden
  Instanz; `_after_liquidsoap_restart` leerte die Scheduler-Buchführung, nicht aber den Zustandsspiegel der
  Engine (`_current_uri` / PLAYING).  Der Catch-up zwei Minuten später rief `stop()` + `play(<dieselbe
  Datei>)`, und `play()` nahm die Idempotenz-Abkürzung „re-issue, keeping current track“ ohne Push.  Jetzt
  `forget_playback_state()` der Engine auf beiden Neustart-Pfaden und ein Refresh eine Sekunde nach dem
  geplanten Neustart statt erst beim nächsten 120-s-Poll.  **Studio-Probe 12:10** (Operator: `nssm restart
  RASTATIME-LIQUIDSOAP` während eines Webstreams): Erkennung und Catch-up funktionierten, aber erst beim
  nächsten Poll 68 s später; seitdem löst das erste „Stream N: Liquidsoap connected“ einen Refresh nach 2 s
  aus (`request_refresh_soon`, zusammengefasst über die drei Ausgänge), die Lücke sinkt auf wenige Sekunden.
- **ICY-Titel blieb nach Webstream → Datei auf dem Off-Air-Text** (2026-11-02 12:15, Studio-Befund, Operator-Go):
  beim Slot-Wechsel schließt PLAYOUT das Webstream-Gate wenige Millisekunden vor dem Push; die
  Bus-Arm-Transition `bus_arm_scheduled` sah die Queue leer und setzte die Off-Air-Markierung sofort auf die
  Transitionsquelle, dieses Paket überholte die Titel-Metadaten der Datei (Hörer-ICY „RASTATIME back on air
  soon“ für den ganzen Titel).  Die Markierung wird jetzt 0,5 s später erneut geprüft und nur dann, wenn die
  Queue dann noch leer ist, auf den Stille-Arm gesetzt (`thread.run(delay=0.5)` + `offair_mark()`).  Wirksam
  nach dem nächsten Liquidsoap-Neustart (geplanter Neustart rendert neu).
- **Streams-Statusbox zeigt nur den Fehlertext** (2026-11-02, VM-Abnahme Punkt 4): die Rückmeldung an PLAYOUT
  trug mit `"#{err}"` den ganzen Fehler-Record samt OCaml-Quellpositionen; jetzt `error.message(err)`, also
  „401, Authentication Required (HTTP/1.1)“.
- **INSTALL §7 (Update) kennt RASTATIME-STANDBY** und lässt PLAYOUT rendern statt der manuellen CLI (zwei
  Doku-Fixes der VM-Sitzung beim Zurücksetzen der VM, ohne Attributions-Trailer übernommen; CONTRIBUTING nennt
  die Trailer-Regel jetzt ausdrücklich).
- **Streams-Seite nach verweigertem Speichern** (2026-11-02, Studio-Abnahme): die neu gerenderte Seite zeigte
  alle Stream-Felder leer, als wären die Mounts gelöscht - `isValid()` kann die flachen `sN_data[feld]`-Schlüssel
  nicht auf die Sub-Formulare abbilden (`elementsBelongTo`); die Datenbank war unberührt.  Die Elemente werden
  jetzt aus den gesendeten Werten wieder befüllt (Passwörter ausgenommen).
- **Web-Anwendung legt `storage.path` an** statt mit „does not exists!“ jede Seite zu verweigern
  (Befund 7); `install-icecast.ps1` verweigert eine fehlende `icecast.xml` oder eine mit `CHANGEME`
  (Befund 5, Icecast hing sonst stumm bei „Running“) und nennt sich nicht mehr `[OPTIONAL]`;
  `install-api.ps1` bindet standardmäßig auf 127.0.0.1 (Befund 4); PLAYOUT prüft vor `nssm restart`, ob
  RASTATIME-LIQUIDSOAP registriert ist (Befund 9, drei ERROR-Zeilen je Neuinstallation); die Installer
  pollen bis 30 s auf Running statt nach 4 s zu warnen, INSTALL 9d/9h nutzen `Start-Service` (Befund 14);
  `stereo()` statt des veralteten `audio_to_stereo`, keine doppelte `flush_and_skip`-Registrierung
  (Befund 12); Worker nennt sich Platzhalter-Dienst (Befund 13).
- **Analyzer: Cue-Punkte wurden seit Mai nie berechnet** (2026-11-01, Befund beim Anpassen der Analyzer-Testsuite,
  Commit `686ad377`).  Neuere ffmpeg-Builds melden den Filter als `[Parsed_silencedetect_N @ ...]`, der
  LibreTime-Parser erwartete `[silencedetect @ ...]`; `compute_silences()` lieferte darum eine leere Liste,
  ohne Fehler, und jeder Import bekam Cue-In 0 und Cue-Out gleich Länge.  Bestand auf der Studio-Maschine:
  24.857 von 24.999 Dateien (Mai 168/309, Oktober 24.665/24.666).  Beide Schreibweisen werden jetzt erkannt
  (Regressionstest).  Wirksam für neue Importe seit dem ANALYZER-Neustart 14:39.  **Bestand nachgemessen
  2026-11-01 15:58** (Operator-Go nach Evaluierung): `frontend/legacy/scripts/cue_redetect_all.php` (`98062966`)
  misst mit dem Modell des Library-Knopfs - Trockenlauf in vier Teilen (40 min, 24.857 gemessen, 19.997 Änderungen,
  22 Ausreißer markiert: Cue-In > 10 s oder stiller Rest > 30 s), dann `--apply --skip-flagged`: 19.975 Dateien in
  einer Transaktion, 155 künftige Sendeplan-Zeilen übernommen, 65 Instanzen neu ausgelegt, 10 s.  Alte Werte in
  den CSV-Berichten (`logs/cue_redetect-*.csv`, Kopie `C:/Temp/optd/cue_reports/`), `--restore` schreibt sie zurück.
  Die 22 markierten Titel (Hidden Tracks, lange stille Intros) bleiben zur Einzelentscheidung (BACKLOG).
- **Cue-Punkt-Messung scheiterte an Pfaden mit `!` oder `%`** (2026-11-01, Befund im Trockenlauf, 383 Dateien,
  Commit `98062966`).  PHPs `escapeshellarg()` ersetzt beide Zeichen unter Windows durch Leerzeichen; der
  Library-Knopf „Cue Points“ war ebenso betroffen.  `Application_Model_CuePoints::detect()` startet ffmpeg jetzt
  ohne Shell über `proc_open` mit Argumentliste und liest nur stderr (stdout ins Nichts, kein Pipe-Deadlock).
- **Analyzer-Testsuite an die RASTATIME-Pipeline angepasst** (2026-11-01, Operator-Go): tagless-Ordner seit
  2026-10-24, Mono-m4a-Fixtures sind mit dem aktuellen Encoder mono, Rechte-Test ohne Linux-Pfad `/sys`.
  358 bestanden; `run_tests.ps1` kennt jetzt `analyzer` und `shared` (Teil von `all`), der CI-Job blockiert wieder.
- **Line-In: verworfener input.http blieb als Zombie verbunden, Wächter schleifte alle 2 s mit start+stop**
  (2026-11-01, Befund beim Icecast-Rückblick, Operator-Go).  Seit dem 2026-10-29 fragte jeder abgelaufene
  Line-In-Eingang den Mount `/linein-capture` im 2-s-Takt neu an (69.000 Log-Zeilen am 30.10.); nach dem
  PLAYOUT-Neustart heute 10:26 fehlte der Feeder-Mount, 18.000 Icecast-404 in 1,5 h und 87 MB/h statt 21 MB/h
  Liquidsoap-Speicher.  Ursache (Replikat-Proben mit 2.4.6 gegen einen Mock-Mount): ein vom Arm getrennter,
  schlafender `input.http` verarbeitet seinen Stop nie; `linein_http_stop()` trennte aber sofort.  Jetzt bleibt
  der Eingang bis `stopped` armiert (Prüfung alle 0,5 s, max. 5 s; Gate hält ihn stumm), ein währenddessen
  eintreffender Start wird vorgemerkt und danach armiert; der Line-In-Reaper entfällt.  §23.68 Nachtrag, Tests
  angepasst, Vorlage per `liquidsoap --check` geprüft.  LIVE seit 2026-11-01 12:57:24: PLAYOUT-Neustart renderte
  neu, Liquidsoap folgte planmäßig an der Titelgrenze (Standby überbrückte 4 s); Abnahme am nächsten Line-In-Slot
  offen.  Webstream-Reaper hat dasselbe Muster, bisher ohne Schleife
  (BACKLOG).  Commit `77fa3a09`.
- **Backup- und Janitor-Aufgabe liefen seit der Zeitumstellung um 02:30 / 02:50** (2026-11-01, Befund beim
  Phase-2-Log-Check).  `New-ScheduledTaskTrigger` speichert die Startzeit mit UTC-Offset, der Task Scheduler
  hält dann den UTC-Zeitpunkt fest; seit dem 2026-10-26 feuerten `RASTATIME-Backup` und `RASTATIME-LogJanitor`
  eine Stunde zu früh.  Beide Trigger auf lokale Wanduhrzeit ohne Offset gesetzt (03:30 / 03:50, nächster Lauf
  2026-11-02), Registrierungsanleitung im Manual (EN/DE/FR/ES) und im Kopf von `scripts/log-janitor.ps1` um
  die drei Zeilen zum Festnageln ergänzt.
- **Upload über die UI scheiterte ab 128 MiB mit Apache 500** (2026-10-29, Befund des
  Operators).  mod_fcgid begrenzte den Request-Body mit `FcgidMaxRequestLen 134217728`,
  während PHP (`post_max_size`/`upload_max_filesize`) und damit die Upload-Seite 512 MB
  versprachen; eine Datei knapp über 128 MiB bekam dreimal den 500er, bevor PHP lief.
  Grenze in `httpd.conf` und `docs/operator/INSTALL_APACHE.md` auf 536870912 (512 MiB)
  gesetzt, wirksam nach Apache-Neustart.  Stufe B war nicht beteiligt.
- **Kalender: bearbeitete Instanz einer wiederkehrenden Sendung bot im
  Kontextmenü „Delete Instance and All Following" an (2026-10-28, Befund des
  Operators)** — der Lösch-Zweig in `CalendarService::makeContextMenu` prüfte
  zuerst „wiederkehrend", der Zweig für die bearbeitete Instanz dahinter war
  unerreichbar (bearbeitet setzt wiederkehrend voraus).  Jetzt zuerst die
  bearbeitete Instanz: nur „Delete Instance", passend zu „Edit Instance" im
  Bearbeiten-Zweig.  Unbearbeitete Instanzen behalten beide Einträge.  Commit adf052e9.
- **24/7-Aufnahme: Cue-Sidecar der doppelten Stunde (2026-10-28,
  Operator-Go zum Befund der Zeitumstellungsnacht 25.10.)** — die
  Wanduhr zeigt beim Zurückstellen 02:xx zweimal; der Rekorder schrieb den
  zweiten Durchgang nach `02-00.2.mp3`, das Sidecar aber beide Durchgänge
  in eine Datei (39 Marken, `t` ab derselben Wanduhr-Stunde, `parts`
  beide mit Offset 0).  Jetzt trägt jedes Sidecar `hour_start_utc` und
  `utc_offset`; gehört das Sidecar der Wanduhr-Stunde zu einer anderen
  UTC-Stunde, gehen die Marken nach `<Stunde>-00.2.cues.json`
  (`sidecar_part`, `recording` = die eigene Audiodatei), und `parts` je
  Sidecar nennt nur die in der eigenen Stunde entstandenen Dateien.  Alte
  Sidecars ohne UTC-Felder werden fortgeführt, ein Neustart in einer
  normalen Stunde fügt wie bisher einen Teil im selben Sidecar an.  Sieben
  neue Tests, Playout-Suite grün.  PLAYOUT-Neustart nötig; erster
  Live-Fall 2027-10-31.  Manual RECORD_PER_HOUR §4.1 EN/DE/FR/ES,
  Architektur §23.34 Addendum (0.100).  Commit 5bbeaaad.
- **Backup: „Backup Now" mit Medienspiegel meldete „The RASTATIME API is
  not reachable." (2026-10-28, Operator-Meldung)** — der Start des Jobs
  vermaß Bibliothek (116.886 Dateien) und Spiegel auf der USB-Platte
  (exFAT) synchron im Request; auf dem Laufwerk E: dauert ein solcher
  Durchlauf Minuten, die Oberfläche wartet 20 s und deutete den Timeout
  als „nicht erreichbar".  Jetzt misst der Job-Thread (`_size_media`,
  Phase „sizing", Platzprüfung dort mit klarer Fehlermeldung, die
  DB-ZIP bleibt), `start()` antwortet sofort; jeder lange Schritt der
  Medienphase (Messen, robocopy, Prüfen) läuft unter einem
  Herzschlag-Thread, damit der Status nicht nach 45 s „interrupted"
  meldet; der Fortschritt wird in einem eigenen Thread gezählt.  Legacy
  unterscheidet Timeout (504, „did not answer within 20 seconds") von
  Nichterreichbarkeit (502).  Nebenbefund: ein `Authorization: Api-Key`
  ohne Wert war ein 500 (IndexError), jetzt eine Ablehnung.  Tests: Start
  mit Medien antwortet < 0,5 s trotz 0,6-s-Walk, Platzmangel → Job
  „failed" mit Meldung, drei kaputte Header; Backup-Modul 22, API-Suite
  grün.  API-Neustart nötig.  Commit 3caedc1f.  Abgenommen 2026-10-28: erster
  Lauf mit Medienspiegel 09:35–12:13, 116.887 Dateien / 208,9 GB verifiziert.
- **Kalender: Instanz-Änderung konnte in die Folgesendung hineinlaufen
  (2026-10-27, Operator-Befund „Indie Lane" 00:08–05:08 über „BBC
  Newsday" 05:00)** — die Überlappungsprüfung (`AddShowWhen::
  checkReliantFields`) rechnet mit Start- und Endzeit des Formulars, die
  Speicherung nahm das versteckte Feld `add_show_duration`, das der
  Browser erst nach der Antwort von `Schedule/calculate-duration`
  nachzieht.  Speichern vor dieser Antwort (Start 00:00 → 00:08, Ende
  05:00, Feld noch „05h 00m") legte die Instanz bis 05:08 an, obwohl die
  Prüfung für 05:00 bestanden hatte.  Jetzt leitet `ShowService::
  durationFromStartEnd` die Dauer beim Speichern aus den geprüften Start-/
  Endfeldern ab (Wanduhr-Differenz wie `calculateDuration`, Warnung im
  Log bei Abweichung); Aufrufer ohne Endfelder (Show Templates) behalten
  ihre Dauer.  Probe mit sechs Fällen (Operator-Fall → 04h 52m, DST-Nacht
  → 05h 00m, über Mitternacht, Template, negativ).  Commit 08ddb8ed.
- **Playout History → Show Summary: jede Sendung zeigt ihre Titel; graues
  Design (2026-10-27, Operator)** — das Akkordeon hing den Aufbau der
  Tabelle an das Ereignis `change` (`ui.newContent`), das jQuery UI seit
  1.9 `activate` (`ui.newPanel`) nennt; unter 1.13 bekam nur die beim
  Öffnen aktive erste Sendung ihre Tabelle, jede weitere klappte leer auf.
  Jetzt `activate` / `animate` / `heightStyle: "content"` (jede Sendung
  so hoch wie ihre Tabelle).  Farben: Köpfe #4a4a4a / #ccc, offene Sendung
  #575757 mit Akzent-Kante links, Inhalt #3a3a3a, Pfeile aus dem weißen
  Sprite statt Redmond-Blau/-Orange.  Live geprüft am 26.10.: BBC News
  2, Event Calendar 1, Rock Hour 7 14 Titel (vorher leer).  Commit
  74a9c30.
- **Bibliothek: Spalten-Layout überlebt den nächsten Seitenaufruf
  (2026-10-27, Operator-Go)** — beim Aufbau der Tabelle schickte der
  Browser bis zu ~30 Layouts gleichzeitig an den Server (ein Speichern
  je Spalte, die das Spalten-Profil des Medientyps ein- oder ausblendet);
  ColReorder stellt die gespeicherte Spaltenreihenfolge aber erst beim
  ersten Zeichnen wieder her, also trugen alle bis auf das letzte die
  Standard-Reihenfolge, und welches der Server zuletzt verarbeitete,
  gewann - eine umsortierte Spalte war beim nächsten Aufruf wieder weg.
  Auch jeder Wechsel des Medientyps schickte 8-10 POSTs in derselben
  Sekunde.  `rtDatatableServerState()` (`common.js`, gilt für alle
  serverseitig gespeicherten Tabellen-Layouts) speichert jetzt erst nach
  dem Aufbau, fasst schnelle Änderungen (0,3 s) zu einem POST mit dem
  letzten Stand zusammen, schickt nie zwei gleichzeitig und sendet einen
  noch ausstehenden Stand beim Verlassen der Seite per Beacon (Token im
  Body).  Live nachgestellt mit abgefangenen Schreibzugriffen: vorher 29
  Speicherungen beim Aufbau (28 mit Standard-Reihenfolge), jetzt keine;
  Umsortieren danach genau eine mit der neuen Reihenfolge; Seitenaufruf
  ohne Änderung ohne POST.  Aus-/Einblenden speicherte schon korrekt.  Commit
  37cf495.
- **Kalender: Sendung über Mitternacht zeigt in beiden Teilen die ganze
  Sendezeit (2026-10-27, Operator-Go)** — FullCalendar 6 beschriftet in
  Tages- und Wochenansicht jedes Tagesstück mit dessen eigenen Zeiten
  (23:08 - 0:00 und 0:00 - 0:08); jetzt steht in beiden „23:08 - 0:08"
  wie im Multi-View-Widget (`eventContent` in `schedule-fc6.js`, als HTML,
  damit Füllbalken und Status-Symbole beim Blättern erhalten bleiben; die
  Monatsansicht bleibt Standard).  Live geprüft: „Society Hour" 26./27.10.
  beide Teile „23:08 - 0:08" mit Füllbalken, 200/200 Balken und 196
  Symbole auch nach dem Blättern, Titel mit `&` korrekt.  Handbuch
  CALENDAR ×4.  Commit f3b7427.
- **Autoloading: überlange Folgen werden nicht mehr weggelassen
  (2026-10-26, Operator-Go „einfachere Variante“)** — die exakte Befüllung
  (01.10.) ließ das erste nicht passende Element weg; bei Folgen-Sendungen
  blieb die Sendung leer und Auto DJ füllte sie.  Seit 23.10. sieben echte
  Sendungen, drei davon um 0,2–1 s zu lang (Nature Radio 60:00,19,
  Talk Is Gold 1:53:00,2, Poetry Corner 45:00,99), dazu Society Hour +12,9 s, Host Show +1:27, Museum +4:12, Rock Hour 7 +7:27.
  „Allow delayed start“ griff nie, weil die Befüllung nie überbucht.  Jetzt
  wird das erste nicht passende Element doch als letzte Zeile eingeplant
  (Überbuchung), wenn es ein einzelnes Element ist (Playlist, statischer
  Block, Block mit Limit nach Anzahl) und die direkt folgende Sendung
  „Allow delayed start“ hat (der Show-Shift-Task verlängert A und
  verschiebt B) oder es höchstens 5 s zu lang ist; oder wenn sein Smart
  Block „Allow last track to exceed time limit“ hat und B verschiebbar ist
  oder mindestens die Hälfte vor dem Ende läuft.  Vor einem Anker kappt
  das Playout am Ende wie bei jeder Überbuchung; vor einem festen Outro nur
  bei verschiebbarem B; Musikblöcke mit Zeitlimit ohne Häkchen bleiben
  exakt.  Probe `C:/Temp/optd/overrun_probe.php`: Entscheidungsmatrix 14/14,
  temporäre Paare Februar 2027 (Gemeinsam vor verschiebbarer Sendung
  +12,9 s eingeplant, vor Anker weggelassen; Nature Radio vor Anker
  +0,2 s; Rock Hour 7 vor verschiebbarer Sendung +447 s, ohne Folgesendung
  weggelassen), Wiederholung der Proben 1208/242/873 unverändert, keine
  Testinstanz übrig.  Handbuch AUTOLOADING_PLAYLISTS, DELAYED_START und
  LIBRARY ×4, Architektur §17-Nachtrag (0.96).  Commit 1d82346.

- **Autoloading: Auto DJ kam der Befüllung zuvor, Füll-Outros verdrängten
  den Inhalt (2026-10-26, Operator-Go)** — „Vinyl Hour“ (16:00) sollte
  über den Smart-Block „Vinyl Hour“ (Album, neuester, 1 Titel)
  „Vinyl Hour 247“ (59:53) bekommen und lief mit Auto-DJ-Musik.  (1)
  Autoloading und der Auto-DJ-Fill-Pass schauen beide 1 h voraus, der
  Fill-Pass läuft im selben Durchlauf aber später: um 15:00:00 fiel die
  1-h-Grenze zwischen die beiden Abfragen, Auto DJ füllte die leere
  Sendung, das Autoloading fand sie um 15:01:30 voll vor (0 Zeilen).
  `AutoDjService::runFillPass` lässt jetzt Sendungen mit noch nicht
  gebautem Autoloading aus (damit auch Song-Request- und
  Traffic-Alert-Sendungen, die nie als gebaut markiert werden) und
  Wiederholungen ohne Kopie, solange die Kopie noch kommen kann (bis 5 min
  vor Beginn, Warten auf die Aufnahme).  (2) Das Outro der Sendung,
  „Tagesplaylist World Outro“, ist ein „time remaining“-Füller; die
  exakte Befüllung (01.10.) setzt das Outro zuerst, es belegte die ganze
  Stunde - auch ohne (1) wäre 247 nicht hineingekommen.  23 Sendungen
  haben solche Outros, seit 23.10. verdrängten sie viermal den ganzen
  Inhalt (z. B. 25.10. 18:07 „Talk Is Gold“).  Ein Outro mit
  „time remaining“-Block kommt jetzt nach dem Inhalt, in seiner
  Reihenfolge, gegen die Restzeit (Inhalt → Outro-Jingle → Musik bis zum
  Ende, wie in LibreTime); feste Outros (StationID, Dayteaser) bleiben das
  exakte Ende.  Proben an temporären Instanzen (`ap_fill_test.php
  --live`, Februar 2027, wieder gelöscht): Vinyl Hour → 247 + 6,4 s
  frei, Auto-DJ-Block füllt sie nicht (overflow 0); Testsendung 242
  StationID-Outro unverändert; „Arguments Corner“
  (keine Folge in der Bibliothek) → Intro, Outro-Jingle, Pop-Füller.
  Fill-Pass-Abfrage lesend über 48 h geprüft
  (`C:/Temp/optd/autodj_fillpass_probe.php`).  Handbuch
  AUTOLOADING_PLAYLISTS und AUTO_DJ ×4, Architektur §23.20/§17 Nachtrag
  (0.95).  Commit ca52811.

- **Listener Stats: Erfassungsstatus bleibt nicht mehr hängen, nennt die
  echte Ursache (2026-10-26, Operator-Go)** — „Stream Data Collection
  Status“ zeigte für alle drei Streams „Please make sure admin
  user/password is correct“, obwohl die Erfassung seit dem 24.10. 12:24
  lief (715 Messpunkte je Stream in 24 h).  Ursache: 21 Abfragen mit 401
  am 24.10. 12:20–12:22 während des Passwortwechsels, und der Sammler
  (`history/stats.py`, LibreTime-4-Umbau) meldete nur Fehler, nie „OK“ —
  ein Fehler blieb für immer stehen; die Seite machte zudem aus jedem
  Fehler den Passwort-Hinweis.  Jetzt meldet der Sammler jede
  Zustandsänderung einmal (Erholung als „OK“, Fehler als
  `art|UTC-Zeit|Detail` mit auth / unreachable / timeout / invalid /
  http; keine Schreibzugriffe dazwischen, ein fehlgeschlagener Bericht
  wird beim nächsten Durchlauf wiederholt) und unter der echten
  Stream-Nummer (`stream_id` aus `stream_output_N`, vorher die Position
  in der Liste der aktiven Streams).  Die Seite zeigt nur aktive Streams
  in Reihenfolge mit Mount, die Ursache mit Zeitpunkt in der Zeitzone
  des Benutzers, einen Stream ohne Admin-Passwort als „wird nicht
  erfasst“, alles escaped.  Tests: Playout-Suite 828 grün (9 neue),
  Text-Probe `C:/Temp/optd/listenerstat_status_probe.php` (EN/DE).
  Wirksam für den Sammler nach PLAYOUT-Neustart, die neuen
  Übersetzungen nach Apache-Neustart.  Handbuch ANALYTICS ×4.  Commit 5e9853a.

- **API v2: anonymer Aufruf von `/api/v2/users` ergab 500 (2026-10-25, `e83fc00`)** —
  `IsAdminOrOwnUser` rief `is_superuser()` auch beim anonymen Benutzer auf,
  bei dem es ein Wert statt einer Methode ist (`TypeError`).  Jetzt
  Ablehnung (401/403); keine Daten waren betroffen.  Test ergänzt, API 181
  Tests; wirksam beim nächsten API-Neustart.  Gefunden bei der Kontrolle
  nach dem API-Neustart für den Löschschutz von `admin` (Neustart 21:54,
  Datenbankzugriff in Ordnung).
- **Analyzer: Lautheitsmessung bei MP3s mit defekten Frames (2026-10-24)** —
  bei Dateien mit „Header missing"-Fehlern initialisiert ffmpeg den
  Filtergraph je Aussetzer neu, `ebur128` druckt dann je Abschnitt eine
  Zusammenfassung; der Analyzer las die **letzte** (ein nahezu stummer
  Stummel mit Müll-Peak, z. B. −70 LUFS / +26 dBTP) und meldete „nicht
  messbar" (vier Caribou-Titel blieben ohne Werte, Nachholen per Knopf
  schlug in < 1 s fehl).  `-reinit_filter 0` ist kein Ausweg (ffmpeg bricht
  dann ab); bei mehr als einer Zusammenfassung misst `compute_loudness` jetzt
  ein zweites Mal aus einem auf Abtastrate und Kanalzahl der Datei
  normalisierten 32-bit-Stream (Decoder → Pipe → ebur128): ein Graph, eine
  Zusammenfassung über die ganze Datei.  Drei Tests; Caribou-Datei jetzt
  −13,7 LUFS statt leer, normale Datei unverändert (−22,0).  Nebenbefund:
  sechs Bibliotheksdateien liefern echten Decoder-Müll (True Peak +10 bis
  +84 dBTP, eine mit +10 LUFS), das ist beschädigtes Material, siehe
  BACKLOG.  ANALYZER-Neustart nötig.  Commit a34856f.
- **Kalender: zwei Meldungen vom 2026-10-24 (Operator)** — (1) Bearbeiten einer
  monatlichen Sendung „am Wochentag" mit abgewählten Monaten (Show 911
  „Electronic Evening", 19:07–00:00, ohne Jan/Apr/Jul/Okt) scheiterte mit
  „Cannot schedule overlapping shows": die Prüfschleife in
  `AddShowWhen::checkReliantFields` nahm die von
  `getNextMonthlyWeeklyRepeatDate` gelieferte **Ortszeit** als UTC und verglich
  ein um den UTC-Versatz verschobenes Fenster mit `cc_show_instances`, das ab
  der zweiten Monatsfolge in die Folgesendung ab Mitternacht ragte →
  `setTimezone(UTC)` vor dem Vergleich (per DB-Simulation reproduziert: ohne
  Fix Treffer ab 2026-12-05, mit Fix erst die echte Doppelbuchung mit Show 907
  ab 2027-02-06, siehe BACKLOG).  (2) Rotes „leer"-Symbol statt des
  Autoloading-Symbols bei sieben Sendungen, die genau um Montag 00:00 Ortszeit
  enden oder beginnen: `ShowInstance::getShowHasAutoplaylist` nahm nur
  Instanzen **strikt innerhalb** des Kalenderfensters; jetzt alle, die es
  überlappen (wie `getIsFull`).  Live im Event-Feed geprüft: alle sieben
  Instanzen tragen `show_has_auto_playlist`.  Commit 3abbb5d.
- **RabbitMQ seit dem Neustart vom 23.10. 18:01 in der Boot-Schleife
  (`no_epmd_port`), behoben 2026-10-24 11:30 (Operator)** — 740 Startversuche,
  kein Listener auf 5672, Analyzer ohne Verbindung; Uploads und
  Podcast-Downloads wären hängen geblieben (seit 16:35 am 23.10. gab es
  keine).  Ursache: Knoten `rabbit@RASTATIME`, Rechner inzwischen STUDIO,
  der alte Name löste sich nach dem ersten Neustart seit dem 05.10. nicht
  mehr auf.  Fix: hosts-Einträge `127.0.0.1 RASTATIME` / `::1 RASTATIME`,
  `Restart-Service RabbitMQ`; Listener 11:30:56, Analyzer verbunden
  11:30:57, Probe-Upload 11:33 analysiert.  `RESTART_ORDER.md` §5.5,
  `COMPONENTS.md` (RabbitMQ-Zeile).  Nicht das Windows-Update.
- **Playlist-Editor: „You are viewing an older version of …" bei mehreren
  offenen Playlists (2026-10-23, Operator)** — der Server hielt die
  „aktuelle Playlist" in der Session; jeder Tab-Wechsel setzte sie per
  asynchronem `change-playlist`-POST.  Eine schnelle Bearbeitung nach dem
  Wechsel traf die Playlist des vorigen Tabs, scheiterte an deren
  Änderungsstempel mit dem **fremden** Namen und zeichnete deren Inhalt in
  den falschen Tab (danach nur noch Neuladen).  Jetzt nennt jede Aktion
  ihre Playlist (`obj_id` in allen Builder-POSTs, `spl.js`), und
  `PlaylistController::getPlaylist` nimmt die genannte vor der Session
  (Session bleibt Rückfall).  Live reproduziert und geprüft: Session auf
  Playlist 626, Aktion für Playlist 60 mit deren Stempel → vorher „older
  version of BBC News 19h", jetzt OK.  Nach dem Deploy Seite neu laden
  (JS).  Commit 96031b0.
- **Cue-/Webstream-Längen-Nachführung ließ `time_filled` stehen (2026-10-23)**
  — `CuePoints::relayoutInstances` legt die Zeilen der künftigen Sendungen
  neu aus (`calculateCrossfades`), aktualisierte aber
  `cc_show_instances.time_filled` nicht; Füllbalken, „ist voll", Auto-DJ-
  Schwelle und die View-Summe zeigten die alte ausgelegte Länge (BBC News
  19:00: 420.84 s bei Zeilenende 419.84 s, nachdem der Webstream auf 304 s
  gesetzt wurde).  Jetzt `updateDbTimeFilled` je neu ausgelegter Instanz.
  Rollback-Probe `C:/Temp/optd/relayout_timefilled_probe.php` (vorher
  420.84 → nachher 419.84).  Bereits veraltete Werte werden beim nächsten
  Nachführen (z. B. erneutes Speichern des Webstreams) frisch.  Commit 1b9ffa4.
- **Podcast-Editor: „wird geladen"-Symbol während des Episoden-Downloads
  (2026-10-23, Operator)** — nach Doppelklick bzw. „Import" erschien in der
  Spalte „Imported?" nie der Lade-Spinner.  Ursache: der Episoden-POST
  (`rest/podcast/<id>/episodes`) kehrt erst zurück, wenn die API die Datei
  heruntergeladen und übergeben hat (synchron seit T-PODCAST-1, bis zu
  fünf Minuten); der anschließende Tabellen-Reload kam damit immer zu
  spät.  `importSelectedEpisodes` markiert die Zeile jetzt vor dem POST
  als „pending" (`ingested = -1`, `fnUpdate`), der Doppelklick-Schutz und
  der Import-Knopf behandeln sie währenddessen als „nicht erneut
  importieren"; der 5-s-Import-Listener und der Reload nach dem POST
  übernehmen danach.  Syntax im Browser-Harness geprüft, Live-Abnahme
  durch den Operator offen.  Commit d1f9f18.
- **Vier Oberflächen-Meldungen vom 2026-10-23 (Operator)** — (1) Suchzeile:
  der Zähler „X of N tracks" saß nach Nutzung der erweiterten Suche links
  über dem Suchtext; die Position wird aus dem Eingabefeld gemessen,
  während das Layout noch in Bewegung war → zweite Messung im nächsten
  Frame und nach dem Auf-/Zuklappen der erweiterten Suche
  (`library.js placeFilterIndicator`).  (2) Podcasts: beim Anlegen bot
  „Track Type" nur „None"; die Create-Antwort trug keine
  `track_type_options` → `PodcastController::postAction` lädt den Podcast
  wie der GET (`getPodcastById`).  (3) New Show: nach Schließen ohne
  Speichern und erneutem Öffnen standen alle Abschnitte offen, weil das
  asynchron nachgeladene Formular ungeklappt ankam →
  `collapseAddShowSections()` auch nach dem Neuzeichnen.  (4) New Show:
  „Now" → „In the future" ließ Startdatum/-zeit gesperrt, `removeProp
  ("disabled")` hebt unter jQuery 3.7 nicht auf (im Harness bestätigt) →
  `prop("disabled", false)`, Linked-Kästchen folgt, wenn „Now" es gesperrt
  hatte.  Commit efc5b2d.
- **Podcasts-Suche mit Abstand, Autoloading-Hinweis nur im Tooltip
  (2026-10-22, Operator-Meldung)** — (1) Dashboard → Podcasts: zwischen
  Suchzeile und Knopfleiste lagen 0 px; die allgemeine 5-px-Regel der
  Tabellen-Suche verlor gegen `#library_content .dataTables_filter
  { margin: 0 }`.  Jetzt 5 px wie bei Tracks (`dashboard.css`), die
  Anzeige „X of N podcasts" bleibt mittig.  (2) Kalender → New/Edit Show
  → Autoloading Playlist: der Hinweis „Autoloading playlists' contents are
  added … More information" stand im Tooltip und zusätzlich als Absatz
  unter dem Kästchen (`add-show-autoplaylist.phtml`); der Absatz ist
  entfernt.  Live im Browser gemessen bzw. geprüft.
- **Show-Formular: kein Objekt-Dump mehr im `legacy.log` (2026-10-22,
  Operator)** — `AddShowWhat::enableInstanceDesc()` schrieb bei jedem
  Öffnen von „Edit This Instance" das ganze Formularfeld als
  `Zend_Form_Element_Textarea Object` (~100 Zeilen) ins Log; der
  Debug-Aufruf aus dem Upstream-Code ist entfernt.  Live geprüft:
  `populate-repeating-show-instance-form` 200, Instanz-Beschreibung
  weiter bearbeitbar, kein Dump.
- **Testsuiten wieder grün über `scripts\run_tests.ps1` (2026-10-22)** —
  Vier vorbestehende Testprobleme, alle ohne Live-Wirkung, bei der
  Verifikation von `977f2df` gefunden.  (1) `tests/unit/playout/
  test_linein_gap.py` ankerte noch auf dem alten `linein_http_raw =
  input.http(...)`; seit `685dc17` (§23.68) öffnet `linein_http_start()` je
  Slot ein frisches `input.http` — der Test folgt diesem Block, die
  gerenderten Werte (max_buffer 1,0 / poll_delay 0,5 / mp3) sind unverändert
  (`14720d1`).  (2) `message_handler_test.py` brach die Sammlung der
  Playout-Suite ab (kein `kombu` in der venv); das Modul ist der
  Upstream-RabbitMQ-Pfad von `main.py`, den RASTATIME-PLAYOUT (`python -m
  libretime_playout`, HTTP-Listener) nicht erreicht — `pytest.importorskip`,
  Entfernen der toten Module als BACKLOG-Frage an den Operator (`6ab3b8a`).
  (3) `run_tests.ps1` lud mit `-p no:logging` das Logging-Plugin und damit
  `caplog` aus (27 Fehler in der Playout-Suite); jetzt `-o log_cli=false`
  gegen das `log_cli = true` der pyproject-Dateien, dazu gewinnt ein
  vorgesetztes `LIBRETIME_CONFIG_FILEPATH` (Worktrees) und `backend\playout`
  steht im Unit-PYTHONPATH, damit das geprüfte Checkout und nicht die
  editable-Installation getestet wird (`0d9b430`).  (4) API-Suite:
  `FakeConverter.is_wma` fehlte seit `5179636`, zwei Tests erwarteten noch
  den Stationsnamen „LibreTime" statt „RASTATIME" (`ad12764`) (`0738d7d`).
  Soll seit 2026-10-22: api 151, playout 819 / 3 übersprungen, unit 739 / 38
  übersprungen; TEST_PLAN und BACKLOG aktualisiert.

### Changed

- **Kalender-Änderungen ohne 2 s Wartezeit, Schedule-Abruf ~3× schneller
  (2026-10-22, Operator-Go 1 + 2 + 3, §23.70)** — Jede Kalender- oder
  Show-Änderung meldet sich bei Playout (`/reload-schedule`).  Playout lud
  den Sendeplan neu, bevor es antwortete; seit dem 19.10. (mehr Zeilen im
  24-h-Fenster) dauerte das 2,7-5 s, Spitzen 19 s, PHP gab nach 2 s auf
  (21.10.: 140 von 145 Aufrufen, je WARN + ERR im `legacy.log`) und jede
  Änderung wartete 2 s.  Ursache: `get_schedule` fragte für jede Zeile
  Instanz und Sendung neu an (30 Zeilen aus 5 Instanzen = 91 Anfragen à
  ~40 ms).  Jetzt: (1) `/reload-schedule` antwortet sofort, Refresh und
  Preflight-Rescan laufen im Hintergrund und fassen Aufrufe während eines
  laufenden Refresh zu genau einem weiteren zusammen; (2) je Abruf eine
  Anfrage pro Instanz und Sendung - live 35 statt 91 Anfragen, ~1,3 s statt
  ~3,6 s, wirkt auch auf den 120-s-Takt; (3) `RabbitMq.php` löscht die
  unterdrückte Warnung nach dem WARN (`error_clear_last()`), damit sie nicht
  zusätzlich als ERR im Shutdown-Log landet.  (3) ist sofort live, (1) und
  (2) nach dem nächsten PLAYOUT-Neustart.  Tests: Paket-Suite 819 bestanden
  (+7).  Live seit dem PLAYOUT-Neustart 11:16 (Operator): Antwort in 1,5 ms,
  Abruf 1,9-3,0 s statt 5,1 s davor (Fenster inzwischen 36 Zeilen), Probe
  „Climate Corner" verkürzt und verschoben ohne WARN/ERR.

- **PHP 8.3.36 → 8.5.12 (2026-10-22, Operator-Go 21.10.)** — 8.3 bekommt
  nur noch bis Ende 2027 Sicherheitskorrekturen, 8.5 bis Ende 2029 (8.4 als
  Zwischenschritt übersprungen).  Windows-Build NTS x64 (VS17, SHA256
  geprüft) neben dem alten entpackt, `php.ini` bereinigt
  (`session.sid_length`/`sid_bits_per_character` ab 8.4 veraltet,
  `disable_classes` in 8.5 entfernt) und OPcache, in 8.5 immer geladen,
  bewusst mit `opcache.enable=0` aus gelassen (Legacy-Edits bleiben sofort
  live).  Vorproben mit 8.5: CLI/CGI ohne Warnung, Lint aller 677
  Legacy-Dateien, Bootstrap + DB, Show- und Smart-Block-Formular, gettext,
  HTTPS.  Ordnertausch in einer Apache-Pause von zwei Minuten (3 verwaiste
  php-cgi beendet), `C:\Tools\PHP-8.3.36` bleibt als Rückfall.  Live: alle
  24 Navigationsseiten 200, Kalender-Feed, Show-Formular, Bibliothek,
  Kontextmenüs, „Schedule Tracks", Podcasts, Upload, Streams ohne
  Konsolenfehler; `legacy.log` und Apache-Logs ohne Fehler.  `E_STRICT`
  (ab 8.4 veraltet, von PHP 8 nie ausgelöst) aus `airtime-boot.php` und
  `AirtimeLog.php` entfernt.  INSTALL_APACHE §3.2, INSTALL, COMPONENTS,
  MIGRATION, CRASH_RECOVERY, SERVICE_TOPOLOGY auf 8.5.
- **HTTPS: OCSP-Stapling aus (2026-10-22, Operator 21.10.)** — Let's
  Encrypt schreibt seit der Erneuerung am 18.10. keine OCSP-Adresse mehr
  ins Zertifikat; Apache meldete bei jedem Start AH02218/AH02604 und
  stapelte nichts.  `SSLUseStapling off`, `SSLStaplingCache` entfernt
  (`infra/apache/rastatime-https.conf`); HTTPS unverändert, Meldungen seit
  dem Start 08:52 weg.

- **RASTATIME-STANDBY auf Liquidsoap 2.4.6 (2026-10-21, Operator)** — nach elf
  Tagen Hauptdienst auf 2.4.6 ohne Auffälligkeiten (sieben planmäßige
  Neustarts, kein Lockout) der Standby per `nssm set … Application/
  AppDirectory` auf `C:\Tools\liquidsoap-v2.4.6` umgestellt und neu
  gestartet (17:39:43); `standby.liq` besteht `--check` mit 2.4.6.  2.4.4
  bleibt als Rückfall unter `C:\Tools\liquidsoap`.  COMPONENTS.md.
- **Dashboard → Podcasts: Suchzeile (2026-10-21, Operator-Meldung)** — Die
  Podcast-Liste hatte kein Suchfeld: LibreTime blendete es per CSS aus
  (`#podcast_table_filter { display: none }`), weil `rest/podcast` den
  Suchbegriff, den das Tabellen-Widget schon mitschickt, ignorierte.  Jetzt
  filtert `rest/podcast` Titel und Creator (ILIKE, `%`/`_` wörtlich);
  `X-TOTAL-COUNT` ist die gefilterte Zahl, neu `X-TOTAL-UNFILTERED` die
  gesamte — ohne `search` unverändert.  Das Widget (`widgets/table.js`, nur
  die Podcast-Tabelle nutzt es) hörte auf das DataTables-1.9-Ereignis
  „filter", das 1.13 nie auslöst — der Zähler hätte nie erschienen; jetzt
  `draw.dt`, und das Suchfeld sieht aus wie das der Tracks: Akzent-Rand,
  „X of N podcasts" und **×** rechts im Feld.  Der Pfeil der erweiterten
  Track-Suche ist bei Podcasts ausgeblendet (er lag über dem Podcast-Feld
  und hätte die Track-Suche geöffnet).  Live: „radio" → 16 von 73, Groß-/
  Kleinschreibung egal, × leert, Wechsel Tracks ↔ Podcasts korrekt.  Manual
  LIBRARY ×4.  Commit `ba5d2e5`.

- **Kalender: Wiederholungs-Symbol für „Repeat of show" (2026-10-21,
  Operator)** — Eine Wiederholung zeigte vor dem Befüllen das rote
  Rufzeichen „leer" bzw. „teilweise gefüllt".  Sie bekommt jetzt wie eine
  Autoloading-Sendung ein eigenes Symbol (zwei Pfeile,
  `images/icon-repeat.svg`, schwarz wie die Uhr) statt der Füllstands-Warnung,
  mit beiden Symbolen bei zusätzlicher Autoloading-Playlist; der Tooltip
  nennt das Original (Tag/Woche per rtTooltip, Monat als title).  Feed:
  `show_repeat_of` = Name der Quellsendung
  (`RepeatFillService::repeatSourceNames`, eine Abfrage).  Live: 12
  Wiederholungen der Woche mit Symbol und ohne Warnung, die übrigen leeren
  Sendungen unverändert.  Texte DE/FR/ES, Manual CALENDAR ×4.  Commit `c509953`.

- **Show-Formular: Hilfe-Icon von „Repeat of show" neben der Beschriftung
  (2026-10-21, Operator)** — Das Icon steht rechts neben dem Text statt hinter
  dem Auswahlfeld (dort rutschte es bei knapper Breite unter das Feld); das
  Feld nutzt die volle Breite.  Live gemessen: Icon und Beschriftung auf
  einer Mittellinie, kein seitlicher Überstand im Panel, auch mit dem
  längsten Sendungsnamen ausgewählt.  Commit `4eb3a45`.

- **Show-Formular: eigene Sektion „Repeat", Abstände; Streams-Abstand
  (2026-10-21, Operator-Meldung)** — (1) *Repeat of show* steht in einer
  eigenen Sektion **Repeat** direkt über *Autoloading Playlist* (DE
  „Wiederholung", FR „Rediffusion", ES „Repetición"), standardmäßig
  zugeklappt wie die Nachbarn.  Das Element bleibt im Subform
  `AddShowAutoPlaylist` (nur die Vorlage rendert es woanders), Speichern
  und Validierung sind unverändert; Fehler in Repeat oder Autoloading
  klappen ihre Sektion jetzt auf (`showErrorSections`), und das Hilfe-Icon
  bekommt endlich seinen Tooltip (`data-rt-tip` wurde auf der Kalenderseite
  nie eingerichtet).  (2) *Allow delayed start?* klebte an der Checkbox
  (Beschriftung breiter als die 103-px-Mindestspalte) — 0,75 em Abstand wie
  bei *Record*.  (3) Breite Auswahlfelder (Repeat of show 466 px,
  Intro/Outro 746 px) ließen das 310-px-Panel seitlich scrollen: Fieldsets
  mit `min-width: 0`, Auswahlfelder höchstens so breit wie das Panel.
  (4) Settings → Streams: *Live Broadcasting* saß bündig unter dem
  zugeklappten *Audio Processing* (0 px, aufgeklappt 10 px) — jetzt 20 px
  wie zwischen den anderen Abschnitten.  Manual AUTOLOADING_PLAYLISTS +
  CALENDAR ×4.  Gerendert per Probe mit den echten Formularen und live
  gemessen.  Commit `bf8291f`.

- **Line-In: Vorwärmen 15 s vor dem Slot (2026-10-21, Operator-Go)** —
  die frische Capture-Quelle (§23.68) verband sich in beiden gemessenen
  Slots 11–12 s nach `linein_http.start`, mit 10 s Vorlauf kam der Arm
  etwa eine Sekunde nach dem Gate.  `PREPARE_LEAD_SECONDS` 10 → 15
  (Webstreams behalten 10 s).  Wirksam nach PLAYOUT-Neustart.  Commit bb86f84.
- **Kalender in der Benutzersprache, Apostroph im Dialogtitel (2026-10-20,
  Operator-Go)** — Der Kalender formatierte Datum und Wochentage in der
  Browsersprache („19. – 25. Oktober 2026" bei englischer Einstellung):
  `fc6Locale` liest `window.LOCALE`, das keine Seite setzte.
  `PageLayoutInitPlugin::_initGlobals` gibt jetzt die Benutzersprache als
  `LOCALE` aus → „October 19 – 25, 2026", „Mon 10/19".  Die Titel von
  *Contents of Show* und *Teasers* zeigten `Mike&#039;s`: `showTitle` war
  `htmlspecialchars`-kodiert, jQuery UI 1.13 setzt den Titel aber als Text —
  jetzt Klartext (weiter sicher, weil als Text gesetzt).  Commit `f30285c`.

- **UI-Feinschliff: Settings-Menü, Kalender-Kopf, Kalender-Dialoge,
  Upload-Hinweis (2026-10-20, Operator-Meldung)** — (1) Settings →
  *Import/Export* steht direkt über *Backup* (`navigation.php`).  (2) Kalender:
  die Datums-Überschrift saß 5 px über den Knöpfen (globale
  `h2 { padding-bottom: 10px }`), „+ New Show" 3 px darunter (inline
  `.btn-group` an der Grundlinie) — Titel ohne Innenabstand, Toolbar-Abschnitte
  als Flex-Zeile; in Tag/Woche/Monat alle Elemente auf einer Mittellinie
  gemessen.  (3) *Schedule Tracks*, *Contents of Show* und *Teasers* heben
  sich wie in LibreTime vom Hintergrund ab: Schleier `#9d9d9d`/50 % statt
  redmond `#aaa`/30 % (hob die dunkle Seite nur auf Dialog-Grau), 3-px-Rahmen
  `#353535` mit Innenschatten, eckige Titelleiste `#4a4a4a`, Trennlinie über
  den Knöpfen — Werte an der LibreTime-Instanz der Station gemessen; der
  Schleier bekommt seine Klasse beim Öffnen (`markScheduleDialogOverlay`),
  die übrigen Dialoge bleiben unverändert.  (4) Der Upload-Hinweis „next
  show is empty" kam nach einem Upload auf Deutsch, obwohl der Benutzer
  Englisch eingestellt hat: der `api`-Controller ist vom Locale-Setup des
  Seiten-Plugins ausgenommen, der per AJAX nachgeladene Hinweis übersetzte
  in der Sprache, die der PHP-Prozess zuletzt bedient hatte;
  `getUsabilityHintAction` setzt jetzt die Benutzersprache (Sitzung ist nach
  `checkAuth` offen).  Commit `b1a114b`.

- **Show-Recording: Dateiname mit Sekunden (2026-10-19)** — `<YYYY-MM-DD HH-MM-SS> - <Sendung>.<ext>`
  statt Minutenauflösung (Operator-Wunsch: verschobene Sendungen starten
  abseits der vollen Minute, die Wiederholung aus der Aufzeichnung schneidet
  nach Zeit). `recording_path.build_output_path`, Tooltip, Manual
  RECORD_PER_SHOW / RECORD_PER_HOUR ×4. Wirksam nach PLAYOUT-Neustart. Commit `aa4cac3`.

### Removed

- **Marke Stufe B, Phase 2: Brücke entfernt** (2026-11-01, Operator-Go nach dem Log-Check).  Drei Nächte
  nach der Umschaltung meldete die instrumentierte Brücke keine einzige Nutzung (`stage B bridge` in
  keinem Log).  Entfernt: Stub-Pakete `backend/shared/libretime_*`, `rastatime_shared.compat` (Finder,
  Loader, Probe), `LEGACY_ENV_PREFIX` samt `report_legacy_env()` und zweitem Umgebungs-Durchlauf im
  Konfig-Loader, zweite Click-Variable, `LIBRETIME_*`-Rückfälle in manage.py / prod.py / backup.py /
  playout `__main__` / dj_auth.py / constants.php / conf.php, `libretime-*`-Konsolenkommandos und
  `find_packages`-Ausschluss in drei setup.py, `.gitignore`-Zeile `config/libretime.conf`, Brücken-Tests
  (shared 45 → 36).  Harter Schnitt: alte Importnamen scheitern, alte Variablen werden nicht gelesen
  (`docs/operator/UPGRADE.md`).  Suiten grün (api 195, playout 845, unit 739, shared 36).  Wirksam für die
  Dienste seit dem Neustart durch den Operator 2026-11-01 10:26 (abgenommen: Catch-up, Mounts, Analyzer an
  RabbitMQ, `PYTHONUTF8=1` nun auch für PLAYOUT/ANALYZER/WORKER).  Commit `73be94d8`.
- **Totes Upstream-Playout entfernt: `main.py`, `message_handler.py`
  (2026-10-22, Operator-Go 22.10.)** — Der pypo-Einstieg `main.py` (Console-
  Script `libretime-playout`) und sein RabbitMQ-Consumer `message_handler.py`
  (kombu) wurden in RASTATIME nicht mehr erreicht: der Dienst startet
  `python -m libretime_playout` (`__main__.py`), Sendeplan- und Quellen-
  Ereignisse kommen über den HTTP-Listener (:8770).  `kombu` war weder
  installiert noch in `setup.py`, die Module hätten beim Import sofort
  versagt.  Beide Module, der Console-Script-Eintrag und
  `message_handler_test.py` entfernt; `PypoFetch`/`PypoPush`
  (Scheduler) und `StatsCollectorThread` (`__main__.py`) bleiben.
  `libretime-playout-notify` bleibt.  BASELINE_MODULES / LINUX_INVENTORY
  als „Removed" markiert.  Kein Dienst betroffen, kein Neustart; das
  verwaiste `.venv\Scripts\libretime-playout.exe` verschwindet beim
  nächsten `pip install -e backend/playout`.  Playout-Suite 819 bestanden /
  2 übersprungen.
- **„Copy into Repeats" je Track-Typ wieder entfernt (2026-10-18)** — Operator:
  nicht nötig, eine Wiederholung nimmt die Jingles des Originals mit.
  Häkchen in Settings → Track Types, `Tracktype::setRepeatCopy`, die
  Ausschluss-Logik in `RepeatFillService::copyInstance`, Django-Feld und
  Spalte `cc_track_types.repeat_copy` (Migration 0072, DROP COLUMN) sind
  weg; Tooltip des Feldes „Repeat of show" und Manual (CALENDAR,
  SETTINGS ×4) angepasst. Migration 0072 live 18:58. Commit `a67f8cf`.

### Added

- **Apache-Neustart in ~18 s statt ~36 s, Neustart-Skript (2026-10-22,
  Operator-Go A + D)** — Jeder Apache-Stopp dauerte ~31 s: NSSMs Ctrl+C
  fährt httpd hier nicht geordnet herunter (danach verstummt das Access-Log,
  der Prozess lebt aber weiter), NSSM wartete die eingestellten 30 000 ms
  und beendete ihn dann hart.  Ein `nssm start` in dieser Zeit scheiterte
  mit „Es wird bereits eine Instanz des Dienstes ausgeführt", Apache blieb
  danach aus (09:27).  (A) `AppStopMethodConsole` auf 5000 ms, den Wert des
  Installationsskripts (Herkunft der 30 000 unbekannt).  (D) neu
  `infra/scripts/rt-apache-restart.ps1`: `httpd -t` vorab (kaputte
  Konfiguration stoppt nichts), Stopp mit Warten auf Stopped, verwaiste
  php-cgi melden und beenden, Start mit Warten auf Running, Login 200 über
  127.0.0.1; `-StopOnly`/`-StartOnly` für PHP-Updates; Log
  `logs/apache-restart.log`.  Abnahme (zwei Läufe 10:18/10:19): Stopp
  12,8 s / 10,5 s, Neustart 19,5 s / 17,3 s, Login 200, keine Waisen;
  dabei die Reaper-Aufgabe an echten Stopps abgenommen.  INSTALL_APACHE
  §5.2/§6, COMPONENTS.  Geordneter Stopp: BACKLOG 🟡.
- **Aufgabe RASTATIME-PhpCgiReaper: verwaiste php-cgi.exe abräumen
  (2026-10-22, Operator-Go)** — Nach jedem Apache-Stopp blieben die
  php-cgi-Worker zurück (Elternprozess weg; 21.10. zehn seit dem 08.10.):
  Speicher, alte `php.ini`, Dateisperren auf `C:\Tools\PHP`, die den
  Ordnertausch der PHP-Updates blockierten.  NSSM 2.24 erreicht sie mit
  seinem Prozessbaum-Kill nicht mehr und kennt keine Hooks.  Neu:
  `infra/scripts/rt-php-cgi-reaper.ps1` beendet php-cgi.exe aus
  `C:\Tools\PHP` ohne lebenden httpd-Elternprozess (Worker eines laufenden
  Apache bleiben unberührt, wartet vorher, bis der Dienst nicht mehr
  *Pending ist), ausgelöst als SYSTEM-Aufgabe von den NSSM-Ereignissen 1040
  (START/STOP) und 1008 (gestartet) von RASTATIME-APACHE; Registrierung
  `infra/scripts/register-php-cgi-reaper.ps1`, Log
  `logs/php-cgi-reaper.log`, INSTALL_APACHE §5.1.  Getestet mit einer
  künstlichen Waise und drei markierten Test-Ereignissen („TRIGGERTEST",
  09:32-09:33 im Anwendungsprotokoll), die die zwei Waisen des Stopps von
  09:26 abräumten.  Lehre: mit `<ValueQueries>` im Ereignis-Auslöser
  startet die Aufgabe nie.  Abnahme am nächsten echten Apache-Neustart.
- **Bibliothek: Knopf „Re-read Tags" (2026-10-21, Go 2026-10-21)** — liest die
  Tag-Spalten markierter Dateien neu aus den Dateien auf der Platte, für
  nachträglich in Windows bearbeitete Dateien.  Neuer API-Endpunkt
  `POST api/v2/files/reread-tags` (Api-Key; nutzt `analyze_metadata` des
  Analyzers, dieselbe Zuordnung wie der Import; Whitelist der Tag-Felder,
  RASTATIME-eigene Spalten bleiben, md5/Größe/Bitrate folgen der Datei,
  fehlender Tag leert die Spalte, je Datei Bericht alt → neu); Legacy
  `LibraryController::rereadTagsAction` prüft Besitz und proxyt mit dem
  API-Key, Knopf neben „Cue Points" in Bibliothek und Show Builder mit
  Bestätigung.  Drei API-Tests, Strings DE/FR/ES, Manual LIBRARY ×4,
  Architektur §23.69.  Wirksam nach API-Neustart (Legacy sofort).  Aus der
  Evaluierung 2026-10-21 (Mood/Energy/Key/Timbre und Mood-Detector bleiben
  im BACKLOG).  Commit 08a4b9f.
- **Import von WMA-Dateien (2026-10-21, Go 2026-10-21)** — Windows Media
  Audio (v1/v2/Pro/Lossless) wird vom Analyzer immer nach MP3 320 kbit/s
  gewandelt (`convert_format`: `is_wma`, unabhängig vom Lossless-Kästchen,
  Tags und Cover wie bei FLAC, `source_md5`); `.wma` wieder in der
  Erlaubt-Liste des Legacy (Upload, Import-Ordner, FTP) und im
  Massenimport.  Anlass: 36 WMA-Dateien im Import-Ordner (20 Lossless,
  16 v2 128 kbit/s), die der Scanner übersprang.  Analyzer-Tests (+2),
  Manual LOCAL_MACHINE §5 ×4, Architektur §23.57.  Wirksam nach
  ANALYZER-Neustart.  Commit dea4ebe.
- **Schedule Tracks: Bibliothek sprang nach „Select all" auf Tracks zurück
  (2026-10-21, Operator-Meldung)** — die Einträge „Select all"/„Select none"
  der Show-Builder-Leiste sind `href="#"`-Links; der Klick leerte den
  URL-Hash, und der `hashchange`-Hörer des Dialogs suchte `a[href$='']`,
  was JEDEN Link traf: alle Reiter bekamen `.selected`, der erste (Tracks)
  gewann die nächste Abfrage.  Jetzt reagiert der Hörer nur auf die
  eigenen Reiter (#tracks, #playlists, …) und die beiden Klick-Handler
  unterdrücken den Hash-Sprung (`schedule.js`, `builder.js`; Harness-Test
  im eingebauten Browser).  Commit 57e8b06.
- **Playlist duplizieren: HTTP 500 bei Playlisten mit Line-In (2026-10-21,
  Operator: „funktioniert manchmal nicht")** — `LibraryController::
  duplicateAction` kannte die Zeilenart 3 (Line-In, §23.18) nicht,
  `buildEntry()` brach mit „Undefined array key 1" ab (Log 20.10. 13:41,
  dreimal).  Line-In-Zeilen werden jetzt mitkopiert.  Probe
  `C:/Temp/optd/dup_probe.php` (Kopie von „Studio Live 105min" identisch,
  wieder gelöscht).  Commit 57e8b06.
- **Bibliotheks-Wandler `convert_lossless` nimmt WMA mit (2026-10-21)** —
  die 36 WMA-Dateien wurden vom Import-Ordner-Scanner um 17:10 übergeben,
  bevor der Analyzer mit dem WMA-Zweig neu gestartet war, und lagen als
  `.wma` in der Bibliothek; `convert_lossless --ids … --yes` wandelte alle
  36 nach MP3 320 (source_md5, Lautheit gemessen, keine Fehler).  Commit 5179636.
- **Wiederholung 4 s kürzer als das Original (2026-10-21, Operator-Befund
  14:17)** — im Original überlappen Titel und Live-Zeile (Line-In,
  Webstream) 1 s (Sendungswechsel-Überblendung), in der Wiederholung ist die
  Aufnahme-Scheibe eine Datei und bekam die 3-s-Titel-Überblendung auf
  beiden Seiten (`crossfadeOverlapBetween` = Minimum beider Typen).  Der
  Track-Typ „Recordings" wird jetzt mit der Sendungswechsel-Überblendung
  angelegt; die bestehende Type-Zeile stellt der Operator unter Settings →
  Track Types auf 1 s.  Manual RECORD_PER_SHOW ×4.  Commit 4b1597c.
- **Wiederholung von Sendung: auch Webstream-Zeilen aus der Aufnahme
  (2026-10-21, Go 2026-10-21)** — `RepeatFillService::planRows` behandelt
  Webstream-Zeilen wie Line-Ins: mit importierter Aufnahme des Originals
  die passende Cue-Scheibe, ohne Aufnahme wie bisher Kopie als Live-Zeile;
  `recordingWait` zählt Webstream-Zeilen als Live-Zeilen.  Stufe 1 spielte
  den Webstream in der Wiederholung erneut live (BBC News um 10 → um 14
  die 14-Uhr-Nachrichten).  Probe `C:/Temp/optd/repeat_ws_probe.php`
  (Transaktion mit Rollback: BBC-News-Instanz 19750 → Scheibe
  01:06–06:10 der Aufnahme 25490, Wartelogik).  Manual CALENDAR ×4,
  Architektur §23.67.  Commit fb36bd8.
- **Stereo-Tool-Preset „R128 transparent" im Repo (2026-10-21, Operator:
  R128-konformer Stream ohne AGC)** — `config/stereotool/
  rastatime-r128-transparent.sts`: keine Verarbeitung, Final Limiter mit
  +1,1 dB Pre-amp, 0-dBFS-Ceiling (oversampled) und −1,1 dB Post-Amp →
  Programm unverändert (0,0 dB), Spitzen bei −1,0 dBTP.  Befund vorab: die
  Bibliothek ohne Preset ist komplett transparent (Rechteck +2,1 dBTP
  unverändert, Line-In −14,7 LUFS unverändert in der Aufnahme); die
  2026-10-02 gemessenen −10 dBTP waren die Musik selbst.  Offline-Harness
  `C:/Temp/optd/stpreset/st_run.liq` + `st_measure.sh` gegen die DLL
  (Sinus −41 LUFS unverändert, Rechteck +2,1 → −1,0 dBTP, 40 s Aufnahme
  −23,1 LUFS / −9,9 dBFS unverändert); Schlüssel aus `stereo_tool.ini` der
  Standalone-Anwendung (`[Common] Pre amplifier=10` war der +17-dB-Fehler
  des ersten Kandidaten, `[HD] R128 mode` ist ein Lautheits-Ceiling, nicht
  gewollt).  README daneben, Manual STREAMS ×4, Architektur §23.47.
  Einspielen: Pfad in Settings → Streams → Output Processing eintragen.
  Commit 8565bfa.
- **Wiederholung von Sendung, Stufe 2: Live-Zeilen aus der Aufnahme
  (2026-10-20, Go 2026-10-20)** — `RepeatFillService::planRows`: jede
  Line-In-Zeile des Originals wird durch die passende Scheibe seiner
  importierten Aufnahme ersetzt (`cc_show_instances.file_id`, Cue-In/Out =
  Zeilen-Offsets zum Sendungsstart, auf die Aufnahmelänge geklemmt); ein
  Original ohne Zeilen wird komplett aus der Aufnahme wiederholt.
  `recordingWait`: die Befüllung wartet auf den Import, aber nicht über
  5 min vor dem Start der Wiederholung hinaus.  Löschsperre
  `neededByPendingRepeat` deckt die Aufnahme des Originals mit ab.
  `Scheduler::retrieveMediaFiles` übernimmt explizite Cue-/Fade-Werte
  eines Datei-Items (bisher immer die Datei-Standardwerte; Stufe 1 hatte
  die „gesendeten Cue-Werte" damit nie wirklich übernommen).  Auslöser:
  Abnahme des Operators, Wiederholung „Listen Up WH" ließ die
  10-min-Line-In-Zeile aus.  Proben `C:/Temp/optd/repeat2_probe.php`
  (Planung) und `repeat2_e2e_probe.php` (Wegwerf-Sendung: Scheibe
  00:02:22–00:12:22 der Aufnahme 22358 zwischen den beiden Titeln,
  Löschsperre, Idempotenz).  Manual CALENDAR ×4, Architektur §23.67.
  Commit 6e18002.
- **Show-Recording: „Copy Show Recordings into Library" (2026-10-19, Go
  2026-10-19 Option A mit Kontrollkästchen)** — Settings → Local Machine →
  Show Recording.  Ist das Kästchen gesetzt, meldet das Playout jede
  geschlossene Aufnahmedatei an `api/recording-finished` (Api-Key,
  Instanz-Id + Pfad; `ShowRecordEvent.instance_id`, Melder wartet auf
  stabile Dateigröße, drei Versuche); Legacy prüft den Pfad gegen den
  Show-Recording-Ordner, taggt eine Kopie per ffmpeg (Titel
  „<Sendung> <JJJJ-MM-TT HH:MM>", Interpret Sendung, Album „Show
  Recordings"), importiert sie als Track-Typ „Recordings" (Code `recs`,
  wird angelegt) und verknüpft sie mit der Instanz
  (`cc_show_instances.file_id`).  Original bleibt im Aufnahmeordner;
  Duplikate über `md5`/`source_md5`.  Hintergrund: Operator-Wunsch
  „Recordings-Ordner als Library-Ordner" — eine zweite Speicherwurzel
  wäre ein Umbau aller Pfad-Leser, der Import löst den Bedarf und ist
  zugleich Vorbedingung 2 von „Wiederholung von Sendung, Stufe 2".
  Neu `Application_Service_ShowRecordingService`,
  `CcFiles::createFromRecording`, Präferenz
  `local_recording_copy_to_library`, v1-Client
  `notify_recording_finished`.  Probe
  `C:/Temp/optd/recording_import_probe.php` (Gating, Ablehnungen, Import,
  Duplikat), fünf Playout-Tests.  Manual RECORD_PER_SHOW §3.6 ×4,
  LOCAL_MACHINE ×4, Architektur §23.66.  Wirksam nach PLAYOUT-Neustart.
  Commit 86e5015.
- **Wiederholungen automatisieren: „Wiederholung von Sendung" (2026-10-18, Go 2026-10-18)** —
  Edit Show → Autoloading Playlist → „Repeat of show": Sendung B wählt
  Sendung A als Quelle; kurz vor dem Start (65 min, eine Runde vor dem
  Autoloading) kopiert `RepeatFillTask` →
  `Application_Service_RepeatFillService::fillDue()` die Zeilen der
  zuletzt beendeten A-Instanz (Dateien/Webstreams mit gesendeten
  Cue-/Fade-Werten, über `ShowInstance::addFilesAfter`) in die leere
  B-Instanz; Live-Eingänge und Track-Typen ohne „Copy into Repeats"
  (neues Häkchen in Settings → Track Types, Standard an) bleiben
  draußen, fehlende Dateien werden gezählt; das Autoloading von B füllt
  danach die Restzeit. Keine beendete A-Instanz → nur Autoloading.
  Formular-Validierung: nicht sich selbst, keine Kreise (Ketten
  erlaubt), nicht mit „Link". Löschsperre: ein Titel/Webstream der
  letzten A-Instanz ist nicht löschbar, solange eine unbefüllte
  B-Instanz wartet (cc_schedule kaskadiert beim Löschen). View Show
  zeigt „Repeat of show A from … at …" (+ ausgelassene Zeilen).
  Vorlagen und Import/Export (Spalte `repeat_of`, Sendungsname)
  tragen das Feld. Migration 0071 (`cc_show.repeat_of_show_id`,
  `cc_track_types.repeat_copy`, `cc_show_instances.filled_from_instance_id`
  + `repeat_skipped`), Propel nicht regeneriert, alle Leser tolerieren
  die fehlenden Spalten bis zur Migration. Manual CALENDAR /
  AUTOLOADING_PLAYLISTS / SETTINGS / IMPORT_EXPORT ×4, ARCHITECTURE
  §23.65, BACKLOG Stufe 2 (aufgezeichnete Live-Sendungen) als Defer.
  Migration 0071 live 2026-10-18 17:27 (Schema 71, Operator-Backup); Probe `C:/Temp/optd/repeat_e2e_probe.php` bestanden (Testsendung B aus „bbc“-Instanz 2005: 5 Zeilen identisch inkl. Cue/Fade, Löschsperre greift und löst sich nach der Kopie, idempotent, View-Show-Text). Abnahme 2026-10-18 18:36 durch den Operator:
  „testwhc“ (19:40) 65 min vor dem Start mit den 5 Zeilen von „testshowc“
  (17:40) befüllt. Commit `aeb99a9`.

- **Show-Recording: Format und Bitrate wählbar (2026-10-18)** —
  Settings → Local Machine → „Show Recording" bietet wie die
  24/7-Aufzeichnung MP3 / AAC / OGG Vorbis / Opus und 96–320 kbps
  (Standard MP3 320 kbps, der feste Wert vom 2026-05-27). Der Encoder
  des `output.file(id="recording")` kommt aus der Vorlage
  (`${SHOW_RECORDING_ENCODER}`), die Einstellung ist Teil des
  Einstellungs-Fingerprints (Übernahme im nächsten ruhigen Moment).
  Die Dateiendung folgt dem Encoder des LETZTEN Renders
  (`recording_extension`-Callback des Schedulers), nicht der
  Einstellung des Augenblicks, damit Name und Inhalt immer
  zusammenpassen. `/api/v2/recording-folder` liefert Format und
  Bitrate zusätzlich mit. Manual RECORD_PER_SHOW / LOCAL_MACHINE /
  SETTINGS ×4, ARCHITECTURE §23.64. Wirksam nach PLAYOUT-Neustart.
  Commit `02ddea1`.

- **Teaser-Automatik Stufe 2: Kalender-Dialog „Teasers" (2026-10-16)** —
  Kontextmenü einer Sendung (Admin/PM, auch vergangene): Liste der
  Jingles, die die Sendung ankündigen, mit Typ (Select, ändert den Typ
  des Jingles für alle seine Sendungen), weiteren Sendungen und
  Lösen-Kreuz; Picker (Titel/Interpret, ≥ 2 Zeichen, 20 Treffer, noch
  nicht verknüpfte Dateien) mit Typwahl und „Link to this show".
  `ScheduleController::teaserDialog/teaserLink/teaserUnlink/teaserSearch`
  (POST + CSRF + Admin/PM), `StoredFile::teasersOfShow/teaserLink/
  teaserUnlink/teaserSearch`, View `schedule/teaser-dialog.phtml`,
  `buildTeaserDialog` in schedule.js, CalendarService-Eintrag.  Strings
  DE/FR/ES, Manual TEASERS ×4 §5, CALENDAR ×4 Kontextmenü.  Commit 4a2e8e0.
  Abnahme-Fix: Dialog lief auf 500 (User::isAdminOrPM existiert nicht ->
  isUserType; JSON-Action-Context fehlte).  Commit dfcd269.
  Skript der Vorlage ins Wurzelelement, Antwort-Prüfung mit sichtbarer
  Diagnose (Commit 3a36ae5).  **Abnahme Stufe 2 durch den Operator
  2026-10-16 19:40.**
- **Teaser-Automatik Stufe 1 (2026-10-16)** — Jingles werden mit den
  Sendungen verknüpft, die sie ankündigen (Verknüpfungstabelle
  `cc_file_teaser`, Migration 0070 nach der Abnahme-Rückmeldung
  „mehrere Sendungen je Jingle"; `cc_files.teaser_type`
  show/today/tomorrow, Migration 0069; Track-Editor Mehrfachauswahl
  „Teaser for shows" / „Teaser type", Mehrfach-Bearbeitung,
  Bibliotheksspalte „Teaser"), und drei Smart-Block-Kriterien wählen sie:
  „Teaser: show", „Teaser: type" und die Automatik „Teaser: fits the
  schedule" — heute-Teaser nur, wenn die Sendung am Tag des Slots noch
  nach dem Slot läuft, morgen-Teaser nur bei Ausstrahlung am Folgetag,
  Showteaser jederzeit außer „für heute vorbei", nie die befüllte
  Sendung selbst.  Neuer Füllkontext `Block::setFillContext`
  (Instanz, Sendung, Slot) aus AutoPlaylistManager (Intro = Start,
  Outro = Ende, Inhalt = Kettenende) und Scheduler (Ende der
  Vorgängerzeile); Export/Import der Blöcke mit Sendungsname;
  Sendungsliste mit nächster Sendezeit.  Trockenprobe in Transaktion
  (DDL + Regeln) bestanden, Probe `C:/Temp/optd/teaser_probe.php`.
  Migration 0069 gelaufen 2026-10-16 13:50, **Migration 0070 steht aus**
  (vorher Backup, außerhalb von Sendungsgrenzen); bis dahin leerer Pool
  mit Log-Hinweis.  Abnahme-Fix: Sendungsliste im Editor brach bei
  verknüpftem Track ab (ORDER BY-Ausdruck auf UNION), Bibliothek leer
  nach 0069 (Join-Mehrdeutigkeit, Commit 74cd18c).  Mehrere Sendungen je Jingle
  Commit ebbfe12.  Mehrfachauswahl war durch die globale Regel
  `select { height: 26px }` auf eine Zeile gedrückt (klappte nicht
  auf): `select[multiple]` bekommt sechs Zeilen, Commit 3997c42.  Operator
  2026-10-16: Typ zuerst - Sendungsliste erst mit gewähltem Typ aktiv,
  Speichern mit Sendungen ohne Typ wird abgewiesen (Einzel- und
  Mehrfach-Bearbeitung), kein stilles 'show' mehr.  Commit 781d200.
  Bereitschaftsprüfung „1 AND 1" war kein PostgreSQL-Operator: seit 0070
  zeigten die Editoren keine Verknüpfungen und die Spalte blieb leer,
  obwohl gespeichert wurde (Commit dde697c).  Sendungsauswahl als
  Kontrollkästchen-Liste wie der Song-Request-Pool, rollbar, ausgegraut
  ohne Typ (Operator-Wunsch).  Commit 9b71598.  Danach exakt das
  Pool-Widget (`.rt-sbdd`: Knopf „Shows (n)" öffnet das dunkle Panel),
  je Dialog gescopt (die Sperre ohne Typ griff im Bulk-Editor nicht, weil
  das Skript den zuletzt geöffneten Einzel-Editor im DOM erwischte).
  Commit 06491c9.  Spalte „Teaser" ohne „(show)": Zusatz „· today" / „· tomorrow"
  nur bei Tagesteasern (Operator).  Commit f856ba7.  **Abnahme Stufe 1
  durch den Operator 2026-10-16 18:15** (Testsendung: Intro „morgen"-Jingle,
  Outro Showteaser, Rotation über das 3-h-Fenster).  Strings
  DE/FR/ES, Manual TEASERS ×4 (neu), LIBRARY ×4, Architektur §23.63.
  Commit 8478269.
- **Local Machine: Kontrollkästchen „Bulk Import: allow importing
  duplicates" (2026-10-16, Beschriftung gekürzt auf Operator-Wunsch)** — unter Import Folder,
  speichert beim Anklicken (`POST preference/bulk-import-save`, cc_pref
  `bulk_import_allow_duplicates`, Standard aus).  Das API-Kommando
  `bulk_import` liest es als Vorgabe, wenn `--allow-duplicates` fehlt
  (`allow_duplicates_from_preference`, Test).  Upload-Seite und
  Import-Ordner unberührt (prüfen nie auf Duplikate).  Strings DE/FR/ES
  (.mo kompiliert, Apache-Neustart), Manual LOCAL_MACHINE ×4 §6.  Commit 16062b6.
- **`scripts
un_tests.ps1` (2026-10-16)** — startet API-, Playout- und
  Root-Unit-Tests mit den Variablen, die diese Maschine braucht
  (`LIBRETIME_CONFIG_FILEPATH`, `PYTHONUTF8=1`, `PYTHONPATH`,
  `--basetemp`); `-Suite`, `-Path`, weitere pytest-Argumente.
  TEST_PLAN.md + COMPONENTS.md; Legacy-PHPUnit bleibt 🟡 im BACKLOG
  (Probe-Skripte statt Suite).  Commit 8a974a7.
- **Bibliothek: Spalte „ID" (2026-10-16)** — die Datenbank-ID einer Datei
  als Bibliotheksspalte vor „File Name", standardmäßig sichtbar,
  sortierbar, in der erweiterten Suche als Bereich; Playlisten, Smart
  Blocks, Webstreams und Line-Ins haben eigene Nummernkreise, ihre
  Zellen bleiben leer (Operator-Wunsch).  `library.js` (Spalte +
  Typ-Maps), LocaleController-String, Kataloge ×3 (.mo kompiliert,
  Apache-Neustart), Manual LIBRARY ×4.  Gespeicherte Spalten-Layouts
  werden wegen der neuen Spaltenzahl einmalig zurückgesetzt.  Commit fb577f8.
- **Stream-Metadaten pro Datei und Track-Typ (2026-10-14)** — Track-Editor
  „Stream Metadata" (Wie der Track-Typ / An den Stream weitergeben / Nicht
  weitergeben, `cc_files.icy_forward` NULL/1/0) und Track-Typ-Häkchen
  „Forward Metadata to the Stream" (`cc_track_types.icy_forward`, Standard
  an); Migration 0068, Raw-SQL in StoredFile/Tracktype, Django-Felder +
  Serializer `track_type_icy_forward`.  Playout: `FileEvent.icy_hidden`
  (`_effective_icy_hidden`, Datei vor Typ), Metadaten-Paket ohne
  Interpret/Titel mit `icy_hide=true`; Liquidsoap `label_for` zeigt dann
  „Sendername - Sendungsname" in jedem Format (wie Live-Quelle ohne
  Metadaten), Live Text folgt, Sendeprotokoll unberührt.  Tests
  `test_icy_hidden.py`, Baseline 92 Knoten / 67 Legacy.  **Migration 0068
  steht aus**, danach PLAYOUT- und LIQUIDSOAP-Neustart.  Manual LIBRARY ×4,
  SETTINGS ×4.  Commit c4daf1e.
- **Kalender: Monatswahl bei monatlicher Wiederholung (2026-10-14)** —
  zwölf Häkchen „Select Months" neben „Repeat By", standardmäßig alle;
  Sommerpause oder Quartalssendung ohne eigene Wiederholungstypen.
  `cc_show_days.month_mask` (Bit m−1 = Monat m, 4095 = alle; Migration
  0067, Propel nicht regeneriert, Raw-SQL in ShowService), Generator
  überspringt abgewählte Monate, Bearbeiten löscht künftige Instanzen neu
  abgewählter Monate (Ortszeit der Sendung), Formular-Vorbelegung beim
  Bearbeiten, Django-Modell `ShowDays.month_mask`, Baseline-Test 91 Knoten /
  66 Legacy.  Helfer gegen die noch fehlende Spalte abgesichert (bis zur
  Migration: alle Monate).  **Migration 0067 steht aus** (Backup + Freigabe
  des Operators).  Manual CALENDAR ×4.  Commit 1791823.
- **Settings → General → Dangerous Options → „Clear Calendar" (2026-10-14,
  Variante A)** — entfernt jede noch nicht begonnene Instanz samt Inhalt
  auf dem Weg von „Delete this instance and all following"
  (`ShowService::clearCalendarFromNow`: markiert, Schedule-Zeilen weg,
  `last_show` gesetzt, Sendung ohne Rest gelöscht); laufende Sendung und
  Vergangenheit bleiben, das Sendeprotokoll behält seine Sendungsnamen.
  POST `preference/clear-calendar` (CSRF, Admin), Rückfrage und Ergebnis
  in vier Sprachen, Probe am Testshow 534 (temporäre Instanz entfernt,
  Vergangenes blieb).  Manual SETTINGS ×4.  Commit 92825e5.
- **Import format normalization: lossless audio becomes MP3 320 kbps, raw
  AAC becomes M4A, tags are read from every format (2026-10-14, operator
  question about the FLAC / WAV files in the library, Go 2026-10-14)** -
  a new analyzer step `convert_format`
  (`libretime_analyzer/pipeline/convert_format.py`) runs right after
  `analyze_metadata` and before `analyze_duration`, so length, cue points,
  ReplayGain and loudness are measured on the file that is filed.  The
  decision follows the codec ffprobe reports, not the extension.
  **Raw ADTS AAC** (ffprobe format `aac`) is always stream-copied into an
  `.m4a`, never re-encoded: ADTS has no index (its length is a bitrate
  estimate, about 1.9 s too long on the files that showed it) and cannot
  carry tags; the tags go in as MP4 atoms, Expiry, ISRC, LABEL and
  LANGUAGE as `com.apple.iTunes` freeform atoms.  **Lossless audio** (PCM
  in WAV / AU, FLAC, ALAC, WavPack, APE, TTA) is transcoded to **MP3 320
  kbps CBR** with ID3v2.3 tags (Expiry as TXXX) when the new setting
  Settings -> Local Machine -> **Import Format** -> "Convert lossless audio
  (WAV, FLAC, ...) to MP3 320 kbps on import" is on - cc_pref
  `convert_lossless_to_mp3`, **default on** while the key is absent, sent
  with every import message as `options.convert_lossless` (the
  loudness-only message never converts; a message without the option
  behaves as before).  A JPEG / PNG cover is kept as the front
  cover, 32 / 44.1 / 48 kHz stay, other rates are resampled to 44.1 kHz,
  more than two channels are mixed down to stereo.  The output is written
  to a temporary `.part-` file, checked (codec; for MP3 the length within
  max(1 s, 1 %)), tagged and renamed (retried briefly while a virus
  scanner holds the fresh file).  The **original is deleted** (operator
  decision: not kept) only once the converted file is filed in the
  library; when a later step fails, the converted file is removed and the
  original stays in `organize/` as before, and an analyzer restart in
  between leaves the original for the redelivered message.  A file
  without a title tag gets the name it is filed under as its title
  (`Interview.mp3`, not the hand-over's `Interview.wav`).  Lossy audio
  (MP3, AAC, Ogg Vorbis, Opus) is never re-encoded; ALAC in an `.m4a`
  counts as lossless.  Any conversion failure imports the original
  unchanged.  The step's ffmpeg / ffprobe runs at BELOW_NORMAL priority
  with a timeout of max(120 s, 1.5 x length).  **Tags from every
  format:** a mutagen error no longer aborts the import, and ffprobe
  fills every field mutagen left empty (the ID3 chunk of a WAV file, RIFF
  INFO, Vorbis DESCRIPTION, MP4 freeform atoms, a raw ADTS file with an
  ID3v2 header; Expiry from any of them; sample rate and bitrate of Opus
  files).  `encoder` (TSSE / Vorbis ENCODER before TENC) is cut to the 64
  characters of `cc_files.encoder` - in the analyzer and, as a second
  guard, in `CcFiles::validateFileArray` (the track editor's length
  limits never covered it, and a longer value made PostgreSQL reject the
  whole import callback).  **Analyzer connection:** the RabbitMQ
  heartbeat is 1800 s (the pipeline runs inside the pika callback, which
  sends no heartbeats - a long import lost the connection at the broker's
  60 s and the message was delivered again), and a redelivered import
  whose file is no longer in `organize/` is acknowledged without a report
  instead of overwriting the first delivery's success with a failure.  **Duplicate check:**
  legacy migration 0066 adds `cc_files.source_md5` (VARCHAR(32), indexed)
  = the md5 of the original a file was converted from; the analyzer
  reports it, `CcFiles::updateFromArray` stores it via raw SQL (a failure
  costs only this column), and `bulk_import` treats a file as imported
  when its md5 matches `md5` or `source_md5` (its default extensions gain
  `.aac` and `.oga`).  **Files already in the library:** new management
  command `convert_lossless` (dry run by default; `--yes`, `--ids`,
  `--root`, `--ffmpeg-dir`) converts imported rows whose file probes as
  lossless (2026-10-14: id 603 FLAC, id 604 WAV), skips a file that is on
  air or scheduled within the next 6 hours (checked before and inside the
  transaction), refuses to run while the media library is being moved,
  updates filepath, name, mime, md5, source_md5, filesize, bit_rate,
  sample_rate, channels and mtime in one transaction (length only when
  it differs by more than 0.1 s, a cue-out beyond it pulled back; id,
  cue-in kept, the R128 loudness re-measured on the MP3 because its
  true peak can sit higher; a title that is just the old file name
  becomes the new one and is not written as a tag) and deletes the
  original after the commit.  Migration 0066 sets `lock_timeout` 5 s, so
  it gives up instead of queueing every `cc_files` read behind a long
  transaction.  Podcast downloads do not pass the analyzer and are not
  converted (BACKLOG).  Tests: analyzer +65 (47 `convert_format_test`, 9
  `analyze_metadata_formats_test`, 4 pipeline, 5 `message_listener_test`),
  API +26 (23 `test_convert_lossless`, 3 `test_bulk_import`), root
  `test_migration_baseline` at legacy 0066; the pre-existing failures are
  unchanged.  Three UI strings in DE/FR/ES (po + mo, active after an
  Apache restart).  **Deploy order:** tag and back up; run migration 0066
  first (from the branch, with the API service environment - the running
  code never reads the new column), check `schema_version` 66 and the
  column; then merge (PHP is live at once), restart RASTATIME-API (the
  API selects `source_md5` as soon as it restarts; RASTATIME-WORKER too
  runs Django on the File model, so 0066 must exist before either
  restarts), restart RASTATIME-ANALYZER when the `airtime-uploads` queue
  is empty and no import is pending, restart Apache.  An analyzer still
  running the old code ignores the new option (pydantic drops unknown
  fields, checked against the live package), so an import in between is
  filed unconverted, not failed.  Manual LOCAL_MACHINE (new section 5 Import
  Format, `_failed`) and LIBRARY (file formats on import) in EN/DE/FR/ES;
  architecture §23.57 (0.70).  Commit: 1e38ae8.  **Live 2026-10-14:**
  migration 0066 applied 11:31:20 (tag live-2026-10-14b), master
  fast-forwarded 11:31:57, services restarted by the operator; probe of
  five files through the import folder 11:53 passed (FLAC with cover +
  Expiry, WAV with ID3 chunk -> MP3 320 with all tags; raw ADTS with an
  ID3 header -> M4A, 20.04 s; .oga imported; 96 kHz/24-bit FLAC -> 44.1
  kHz MP3); `convert_lossless --ids 603 604 --yes` 12:16 (26.8 -> 9.5 MB,
  64.2 -> 14.6 MB, true peak of 604 re-measured 1.2 -> 1.8 dBTP).

- **Settings -> Import/Export: shows, playlists, smart blocks, webstreams and
  podcast subscriptions as CSV/JSON, bundle or single file, with a preview
  step (2026-10-13, operator request of 2026-10-11, Go of 2026-10-13)** - a
  new `ImportexportController` (admin only) with `ImportExportService` and
  one handler per type.  Export writes `shows.csv`, `playlists.csv`,
  `webstreams.csv`, `podcasts.csv`, `blocks.json` (criteria are a tree),
  the show logos under `logos/` and a README; one type gives the single
  file, several a ZIP; a template bundle carries headers and examples.
  Import stages the upload under a token, validates every row without
  writing (names resolved, playlists/DJs/logos checked, shows through the
  New-Show forms incl. the overlap check), shows the table, and creates the
  ticked rows in dependency order webstreams -> blocks -> playlists ->
  podcasts -> shows, re-validating each right before writing; existing
  names are skipped or (not for shows) replaced.  Shows go through
  `ShowService::addUpdateShow` like the dialog; `content` = autoloading
  playlist (stage 1); the custom live password is never read or written (a
  random one is set, the preview says so); logos travel in the bundle.
  No ext-zip on the station: `Application_Common_Zip` is a minimal
  stored/deflate ZIP reader and writer.  CLI probe
  `C:/Temp/optd/importexport_test.php` (template, export, preview, import)
  and `ie_cleanup.php`; a synthetic bundle created a webstream, a block, a
  playlist (file, stream, block, line-in) and a 2027 show with logo, DJ
  and autoloading playlist, and refused the overlapping second show.
  Manual chapter IMPORT_EXPORT in EN/DE/FR/ES.  Commit: 96266b2.

- **Third-party component inventory and update check (2026-10-09, operator
  decision: keep the stack current in a controlled way)** -
  `docs/operator/COMPONENTS.md` lists every component RASTATIME runs on
  (version, source, update path, rollback), sorts them into three classes
  (A exposed: Apache, PHP, win-acme, Windows - security releases within two
  weeks; B audio chain: Liquidsoap, Icecast, ffmpeg, Stereo Tool - on demand
  only, after a bench; C code dependencies: pip, composer, PostgreSQL,
  Python - monthly within the pinned lines) and defines the monthly
  maintenance window.  `scripts/update_check.py` (read-only, stdlib) compares
  the installed versions with endoflife.date, PyPI and GitHub release feeds
  and prints a verdict per component.  First run: Django 4.2 LTS past
  end-of-life since 2026-04-07; patch releases pending for Apache 2.4.69,
  PHP 8.3.35, PostgreSQL 17.11, Python 3.13.16, Liquidsoap 2.4.6, ffmpeg
  9.0.2 and four pip packages.  Commit: 48addb6.

- **Dashboard-Library: Filteranzeige (2026-10-09)** — solange Suchtext oder
  ein Feld der erweiterten Suche gesetzt ist, zeigt die Suchleiste rechts
  „X of N tracks", bekommt einen Rahmen in der Akzentfarbe und ein „×",
  das Suchtext und erweiterte Felder in einem Zug leert.  Hintergrund: der
  Upstream-Text „Filtering out …" suchte eine CSS-Klasse, das Dashboard-
  Markup trägt nur die ID `lib-filter-message`, der Hinweis erschien nie.
  Strings in vier Sprachen (po + mo, wirksam nach Apache-Neustart).
  Harness-geprüft.  Manual LIBRARY ×4.  Commit 29fc098.
- **Preflight-Warnung „Podcast download failed" (2026-10-08, Operator-Go)**
  — ein fehlgeschlagener automatischer oder manueller Folgen-Download stand
  bisher nur im Legacy-Log.  `Application_Model_PodcastDownloadFailures`
  hält Fehlschläge je Folgen-GUID in `cc_pref` (Podcast, Folge, Versuche,
  letzter Versuch, Grund) und veröffentlicht sie über den Replace-Endpunkt
  der API als Warnungen vom Typ `podcast_download_failed` (Banner auf jeder
  Seite + System Status); ein späterer Erfolg oder das Entfernen des
  Podcasts räumt sie weg.  Banner-Text in common.js, drei Strings in vier
  Katalogen, Manual SETTINGS ×4, TEST_PLAN wöchentlich.  Dazu die
  Prüfung des Auto-Downloads: seit dem CA-Fix 16.09. 28 Importe, null
  Fehlschläge, jede neue Feed-Folge geholt (Newsmag/Talkshow-Lücken = bewusstes
  Löschen des Operators am 08.10. 17:35).  Bereinigung: 34 Platzhalter ohne
  Datei aus der toten Feed-Phase vor dem 16.09. (Newsmag 32, Vinyl Hour 2)
  gelöscht.  `20e664f`.
- **Massenbearbeitung der Metadaten (2026-10-08, Operator-Go nach
  Evaluierung)** — Bibliothek → „Edit" mit zwei oder mehr Titeln öffnet einen
  Dialog für alle (`library/bulk-edit-file-md`, Formular
  `BulkEditAudioMD`): Interpret, Album, Genre, Jahr, Track-Typ, Sprache, Mood,
  Label, Komponist, Dirigent, Copyright, Beschreibung; leere Felder bleiben
  unverändert, Rechte je Titel wie im Einzel-Editor (Besitzer oder Admin/PM),
  nur Datenbank.  Anlass: 51 Dateien ohne Track-Typ/Genre fielen aus allen
  Smart Blocks.  Cover-Suche im Netz bewusst nicht eingebaut (Mp3tag vor dem
  Import; 💡 BACKLOG „Tags und Cover aus Datei neu einlesen").  Acht
  UI-Strings in vier Katalogen, Manual LIBRARY ×4.  `0c14f37`.  Nachbesserung nach
  Operator-Test: Ablaufdatum als Feld (`none` löscht), Beschreibung und alle
  Felder 300 px breit; Speichern je Titel über den Pfad des Einzel-Editors.  `12c89a1`.
- **Freigegebene Adressen für die Brute-Force-Bremsen (2026-10-08,
  Operator-Go)** — System Status → Blocked addresses: Knopf **Allow** je
  gesperrter Adresse (entsperrt auf allen Ebenen und trägt sie ein) und die
  Tabelle **Allowed addresses** (Adresse oder CIDR-Netz von Hand, Remove).
  Ein Eintrag wird vom Web-Login weder gezählt noch gebremst
  (`LoginAttempts`), von der DJ-Einwahl nicht gedrosselt
  (`dj_auth.AllowList`, liest den Spiegel `config/allowlist.txt` bei
  jeder Änderung) und vom Firewall-Wächter übersprungen (`skipped … allowed
  address` im Log); `rt-blocks.ps1` zeigt die Liste.  Ablage in `cc_pref`
  (`allowed_addresses`, JSON), Spiegeldatei in `.gitignore`.  Elf UI-Strings
  in vier Katalogen, Manual USERS_AND_ROLES ×4, TEST_PLAN A5.5, Architektur
  §23.53 Addendum.  `dc35a9d`.
- **Startseite: Hintergrundbild per Admin-UI, Fußleiste mit Sendeplan- und
  Podcast-Knopf (2026-10-07, Operator-Go)** — Settings → General →
  „Landing page background" (JPG/PNG/WebP bis 5 MB, Vorschau, Entfernen):
  Datei unter `landing/` im Speicherort (Backup-Spiegel), Name in `cc_pref`,
  ausgeliefert über `GET /index/background` mit ETag/Cache (eine Woche,
  Cache-Buster = Dateizeit), die Seite überschreibt nur `background-image`.
  Fußleiste nach dem Vorbild der alten LibreTime-„Premium"-Leiste
  (Operator-Referenz examplehost.co): seitenfeste Leiste mit dem Player v2
  (Bar-Layout) links und Icon-Knöpfen rechts (Sendeplan, Podcast nur bei
  öffentlichem Stations-Podcast); die Knöpfe schalten die vorhandenen Tabs,
  ohne in das Player-Iframe zu greifen — der Podcast-Tab war seit dem
  Player v2 (18.09.) ohne Knopf unerreichbar.  Farben im Hausstil
  (Leiste #23211f, Primärfarbe für den aktiven Knopf), kein „Über uns"
  (Operator 2026-05-24).  Fünf UI-Strings in vier Katalogen, Manual
  SETTINGS ×4.  `9170ebc`.  2026-10-08: Leiste 60 → 80 px (Handy 70 px), der
  Player füllt seinen Rahmen in voller Höhe und bleibt zentriert.  Handy-Nachbesserung
  (Operator, 360 px): der ausgeblendete Podcast-Tab war mit festen 420 px
  breiter als das Display, Chrome weitete die Layout-Breite auf 480 px und
  die Leisten-Knöpfe lagen rechts außerhalb → Player ab 590 px flexibel,
  `html, body` ohne Querüberlauf; der graue Balken zwischen Foto und Leiste
  war der nackte Seitengrund unter der Abdunkelung (Handys ignorieren
  `background-attachment: fixed`) → das Foto liegt jetzt auf einer festen,
  bildschirmgroßen Ebene (`body::before`), die Einstellung überschreibt dort
  nur das Bild.
- **Bibliotheksspalte „Play Count" (2026-10-07, Operator-Go Variante A)** —
  wie oft ein Titel gesendet wurde: ein Zähler pro Zeile des Sendeprotokolls
  (`cc_playout_history`), dieselbe Zahl wie Sendeprotokoll → File Summary;
  gruppierter Join in der Bibliotheksabfrage (`StoredFile::searchLibraryFiles`,
  kein Index, keine Migration), Spalte standardmäßig ausgeblendet, sortierbar,
  Bereichssuche.  Benennung auf Operator-Wunsch in allen vier Sprachen „Play
  Count".  Webstreams/Line-Ins stehen zwar im Protokoll, aber ohne Verweis auf
  ihr Bibliotheks-Objekt (💡 BACKLOG).  Manual LIBRARY ×4.  `fb1fe3e`.
- **Testplan (Live-Readiness Punkt 14) — `docs/operator/TEST_PLAN.md`
  (2026-10-06, Operator-Go)** — A: Abnahme-Checkliste A1–A6 mit Prüfweg und
  erwartetem Ergebnis (Dienste/Boot, Sendeplan/Playout inkl. Crossfade,
  Autoloading, Verschieben, Webstream, Line-In, Cue-Punkte, Loudness,
  geplanter Neustart; DJ-Einwahl inkl. „zu früh zählt nicht"; Streams/HTTPS/
  Außenwelt; Schutz; Datensicherheit), B: wiederkehrende Checks (täglich bis
  quartalsweise, Zertifikatstermin), C: Probe-Werkzeuge mit Aufruf
  (`C:\Temp\optd`, `infra/scripts`, Tests mit `--basetemp`).  Verweis in
  INSTALL.md.  Damit ist die Live-Readiness (BACKLOG Punkt 17) komplett.  `0526d5d`.
- **Internet-Erreichbarkeit via HTTPS live: `https://radio.example.org`
  (2026-10-05/06, Operator-Go Weg A)** — Stufe 2: Zielnetz (Profil Privat,
  NTP), A-Record, Router-Forwards TCP 80/443/8001 → 192.168.1.64 (80/443 weg
  von der NAS; NAS ohne öffentliche Ports), Apache-Module ssl/socache_shmcb/
  http2, Let's-Encrypt-Zertifikat per win-acme (gültig bis 2027-01-03,
  Erneuerung als Aufgabe, Neustart-Skript `infra/scripts/apache-cert-
  renewed.ps1` nach Fix `ca1b991`), TLS-Host `infra/apache/rastatime-https.
  conf` (TLS 1.3, HTTP/2, HSTS, Redirect nur für den öffentlichen Namen),
  `public_url` auf den https-Namen; Nachbesserungen: LAN-Adresse und
  `allowed_cors_origins` bleiben in `ALLOWED_HOSTS`/CSRF (`0b2453e`),
  Station-Podcast-Feed-URL in der DB vom Installationswert `localhost`
  korrigiert.  Stufe 3 von extern abgenommen (UI, drei Streams, Redirect,
  DJ-Einwahl :8001); sensible Pfade landen im Login-Redirect.  Runbook
  `docs/operator/GO_LIVE_HTTPS.md` vollständig, BACKLOG Punkt 16 erledigt,
  Tag `live-2026-10-06` — `28a1cb7`.
- **Go-Live Stufe 1 (HTTPS, Weg A): interne Adresse, Hörer-Stream über Apache,
  Apache-Konfiguration im Repo (2026-10-04, Operator-Go)** — neuer optionaler
  Schlüssel `general.internal_url` in allen drei Config-Schemata (Shared-
  Pydantic, Legacy-Symfony, Beispieldatei) mit `GeneralConfig.internal_base_url()`
  (Kette `RASTATIME_INTERNAL_URL` > `internal_url` > `http://127.0.0.1` + Pfad
  von `public_url`): Playout (Legacy-v1-Client für das On-Air-Licht, DJ-Login-
  Prüfung), Analyzer (Import-Callback) und Notify rufen die Web-App damit auf
  der Maschine selbst auf — `public_url` ist nur noch die Außenadresse.
  `StreamSetting` veröffentlicht Ausgänge auf dem lokalen Icecast als
  `<public_url>/stream/<mount>` (Player, Widgets, Embed-Codes; entfernte
  Icecasts behalten host:port).  Neu `infra/apache/`: `rastatime-stream-
  proxy.conf` (`/stream/` → Icecast :8000, Status/Admin/Playlists gesperrt),
  `rastatime-acme.conf` (Let's-Encrypt-Challenge-Alias, Rewrite aus),
  `rastatime-https.conf` (443-vHost: TLS 1.2/1.3, HTTP/2, HSTS,
  X-Forwarded-Proto, dieselben Proxies, http→https nur für den öffentlichen
  Namen).  Django `prod.py`: `ALLOWED_HOSTS` aus public/internal/localhost
  (+ `RASTATIME_API_EXTRA_HOSTS`), `CSRF_TRUSTED_ORIGINS`,
  `SECURE_PROXY_SSL_HEADER`, `USE_X_FORWARDED_HOST`.  Tests: `tests/unit/
  test_internal_url.py` (6), Harbor-Tests angepasst, Suite 739 passed;
  Apache-Syntaxprüfung mit den Includes OK; `/embed/player` liefert die
  `/stream/`-URLs.  Handbuch STREAMS ×4 (Hörer-URL), Runbook §1, Architektur
  §23.52 (0.65).  Wirksam nach Apache-Include + Neustart von Apache,
  PLAYOUT und ANALYZER.  `a0fc2f3`.
- **Runbook WINDOWS_24_7: Windows-Härtung für den unbeaufsichtigten
  24/7-Betrieb (2026-10-03, Live-Readiness 17a)** — `docs/operator/
  WINDOWS_24_7.md`: Befund der Maschine (keine Update-Richtlinie, Autologon
  aus, „Windows Hello erforderlich" an, Standby/Ruhezustand bereits nie),
  Befehle für den Operator in erhöhter Shell: Windows Update nur
  benachrichtigen (`AUOptions = 2`), nie neu starten
  (`NoAutoRebootWithLoggedOnUsers = 1`, `AlwaysAutoRebootAtScheduledTime = 0`),
  keine Treiber über Windows Update (`ExcludeWUDriversInQualityUpdate = 1`);
  automatische Anmeldung über Sysinternals Autologon (LSA-Secret statt
  Klartext, vorher `DevicePasswordLessBuildVersion = 0`), optional Sperre
  direkt nach der Anmeldung; Energie (`powercfg /h off`, USB-Selective-
  Suspend und PCIe-Link-Power aus), BIOS „Power on after power loss";
  Verifikation (lesend), Test-Neustart im ruhigen Fenster, Rollback.
  Verweis in INSTALL.md.  Ausführung durch den Operator steht aus.  `879b8f9`.
- **Line-In input gain (2026-10-02, operator Go for option A)** - Like
  webstreams, every Line-In now has an *Input Gain (dB)* field in its
  dialog (−20 to +20 dB, default 0), so a studio feed can be trimmed to the
  station loudness without touching the mixer.  `rastatime_linein.
  input_gain_db` (migration `linein 0005`, DB default kept on PostgreSQL so
  an API on the previous code still creates rows), domain / REST
  validation, legacy dialog + save (clamped like the webstream one).  The
  playout applies it in Liquidsoap: `amplify` around the line-in arm,
  `var.set linein.gain` on every path that puts a line-in on air (slot
  start incl. same-device transitions, DJ resume, fresh Liquidsoap); unity
  for 0 / missing.  A change reaches every slot that starts after the next
  schedule read (120 s).  Option B (FFmpeg `volume` in the MME feeder)
  declined: feeder path only, clips before the MP3 encode, no change
  without a feeder restart.  The two dialog strings are now translated
  (DE/FR/ES) - the webstream dialog profits too.  Manual LINE_IN x4,
  architecture §23.49; tests: 31 new (domain/API, scheduler, engine,
  event), suites `backend/playout/tests` 776 passed, `tests/unit` no new
  failures (38 pre-existing).  Migration applied on the studio DB
  2026-10-02; active after restarting API, PLAYOUT and LIQUIDSOAP (new
  script block), translations after APACHE - `0457473`.

- **Output processing with Stereo Tool, optional and off by default
  (2026-10-02, operator decision C: distribution partners must receive an
  R128-compliant stream; the loudness normalization only evens out the
  files)** - Settings -> Streams -> *Output Processing (Stereo Tool)*: switch,
  library path (DLL), preset (.sts) and licence key (stored, never echoed;
  blank keeps it, CLEAR removes it).  The playout reads the keys through the
  ORM (`_resolve_stereotool`, the key never travels over HTTP), renders `bus =
  stereotool(library_file=..., license_key=..., preset=..., bus)` after the
  loudness limiter and before the ICY rewrite and every output, and includes
  the settings in the restart fingerprint (planned Liquidsoap restart on
  change).  Safety: `liquidsoap --check` does not notice a missing or broken
  library (bench: check rc 0, the start fails), so the block is rendered only
  when the file exists, and `_settle_after_restart` renders again WITHOUT
  Stereo Tool and restarts when the fresh instance does not stay up after a
  start with it (`STEREOTOOL_LOCKOUT` for the rest of the PLAYOUT run); the
  preflight reports `stereotool_unavailable` whenever it is enabled but not on
  the bus (`STEREOTOOL_STATE`).  Translations DE/FR/ES, manual STREAMS x4,
  architecture 23.47; 9 tests.  Live check with the real library and the
  licence next week - `676cd33`.

- **Benutzerhandbuch im Browser; Hilfe-Menü nur noch RASTATIME (2026-10-01,
  Operator-Go A)** — Help → User Manual zeigte libretime.org, „Get Help
  Online" das LibreTime-Forum, Contribute / What's New das LibreTime-
  Projekt; das eigentliche Handbuch (EN/DE/FR/ES unter `docs/manual/`,
  EN-Index `USER_MANUAL.md`) war nur im Repo lesbar.  Neu
  `ManualController`: rendert die Markdown-Handbücher Server-seitig mit
  **Parsedown 1.7.4** (`frontend/legacy/library/Parsedown.php`, eine
  MIT-Datei, eingefroren) im App-Layout — `/manual` (Index in der
  UI-Sprache), `/manual/<lang>`, `/manual/<lang>/<KAPITEL>`,
  `/manual/doc/<Repo-Pfad>` für Operator-Runbooks und die beiden
  Root-Dokumente; relative Links werden umgeschrieben (Anker bleiben),
  Überschriften bekommen GitHub-Ids, Sprachleiste EN · DE · FR · ES je
  Kapitel, unbekannte Kapitel → Sprach-Index, Doc-Pfad per Whitelist
  (`docs/`, kein `..`).  Bewusst **ohne eigene Route**: das Navigationsmenü
  baut alle Links mit der gematchten Route, eine Regex-Route brach das
  ganze Menü („Cannot assemble") — der Controller liest den Pfad per
  `__call()` selbst.  Hilfe-Menü: Getting Started spricht von RASTATIME
  und verlinkt das Handbuch, User Manual in-app, „Get Help Online" weg,
  „Contribute to RASTATIME" → GitHub-Projekt, „What's New?" → GitHub-
  Releases; `USER_MANUAL_URL` = `/manual`.  Kataloge ×4 (neues Label,
  Hilfe-Satz reaktiviert, ES-Platzhalter repariert), CSS
  `.manual-content`, Handbuch GETTING_STARTED ×4 (Hilfe-Zeile),
  Architektur §23.46 (0.59).  Live geprüft (Chrome): Index EN, Kalender DE
  (8 Tabellen, Links in-app), INSTALL-Runbook, Hilfe-Seite, Untermenü;
  Traversal-Versuche 404/Redirect.  .mo kompiliert — Apache-Neustart
  durch den Operator.  `b33c2ed`.
- **Autoloading: exakte Befüllung nach Operator-Spezifikation (2026-10-01,
  Operator-Go, Variante a)** — Intro an den Anfang, Outro **real** ans
  Ende, die Autoloading-Playlist dazwischen gegen die **tatsächlich
  ausgelegte** Restzeit; jede Liste streng in Reihenfolge, Stopp beim
  ersten Titel, der nicht vor das Sendungsende passt — nie überbucht,
  nichts wird nachträglich gekürzt.  Befund gegen den Build vom 20.05.:
  (1) die Restzeit war die Summe der Titellängen; seit dem Paar-Layout vom
  29.09. überlappen die Zeilen um ihren Crossfade, eine „zu 100 %
  gefüllte" Sendung endete um Σ Überlappungen zu früh (15 Musiktitel ≈
  42 s Stille vor dem Outro), dazu die 5-s-Marge; (2) der Aufräumschritt
  nach dem Outro löschte Zeilen per SQL ohne Neu-Layout (Loch vor dem
  Outro).  Neu `AutoPlaylistManager::fillInstance()`: `chainEnd()` legt
  mit der Paar-Regel des Schedulers aus, `expandPlaylist()` expandiert die
  Playlist (Dateien, statische Blöcke, dynamische Blöcke gegen das
  ausgelegte Budget), `insertFitting()` nimmt das längste passende Präfix
  und fügt es über das neue `Scheduler::scheduleFilesAfter()` ein
  (vorbereitete Zeilen, Cue-Punkte der Playlist bleiben); bis zu vier
  Nachfüll-Runden mit den „time remaining"-Blöcken gegen die Restlücke
  (Ziel ≤ 4 s).  „time remaining"-Blöcke füllen nach der SUMME, darum
  bekommt der Block ein um die Überlappung seiner eigenen Auswahl
  erhöhtes Budget (bis zu acht Versuche, echte Nachbarzeilen, beste
  Passung bleibt).  Probe-Einfügung, 5-s-Marge und Tail-Trims entfallen
  (`trimTailToReserve` / `trimTailExcept` entfernt).  Proben an
  temporären Instanzen (`C:/Temp/optd/ap_fill_test.php --live`, Sendungen
  229–237, 8–60 min): 0,0–3,0 s Rest in den meisten Läufen, ~6 s im
  schlechtesten, nie überbucht; der 65-min-Webstream des Test-Outros 49
  bleibt als „passt nicht" weg.  Handbuch AUTOLOADING_PLAYLISTS ×4 (§4
  neu), Architektur §23.19 Addendum (0.56).  Wirkt ab dem nächsten Build
  (PHP, kein Neustart) — `cdc4689`.

- **Player folgt dem Stream Label; Standard-Cover (2026-10-01,
  Operator-Go)** — Das Stream Label (Settings → Streams) legt fest, ob der
  Hörer den Titel oder die Sendung sieht; Bild und Überschrift des
  Stream-Players zeigen jetzt dieselbe Ebene.  Bei „Station name - Show
  name" nennt der Player die Sendung in der Überschrift mit dem
  Stationsnamen darunter, „Next" nennt die nächste Sendung, als Bild
  kommt Sendungsbild → Standard-Cover — nie ein Titel-Cover, weil der
  Titel bewusst nicht genannt wird.  Bei „Artist - Title" / „Show -
  Artist - Title" bleibt es bei Titel-Cover → Sendungsbild →
  Standard-Cover.  Das **Standard-Cover** (Operator-Entscheid statt
  Stationslogo) wird unter Settings → Widgets → Player hochgeladen
  (Entfernen-Checkbox, Vorschau), per GD auf max. 256 px verkleinert und
  als PNG in `cc_pref.widget_default_cover` abgelegt (700-KB-Testbild →
  83 KB), ausgeliefert vom öffentlichen `embed/default-cover` (Hash in der
  URL, ein Tag Cache; ohne Bild 404).  Now Playing – Track nimmt das
  Standard-Cover als letztes Glied, bleibt aber „Titel zuerst".
  Verifiziert: Routen 200/404, Einstellungsseite (multipart, Upload,
  Entfernen), GD-Pfad (JPEG, 700-KB-PNG, Müll abgelehnt), Player in
  fünf simulierten Fällen (Format 0/2, mit/ohne Sendungsbild, mit/ohne
  Standard-Cover); ein echter Upload steht noch aus.  Texte DE/FR/ES
  (Formular), Handbuch WIDGETS ×4, Architektur §23.22 Addendum (0.55).
  Inbetriebnahme: Apache-Neustart für die Übersetzungen, dann das
  Standard-Cover hochladen — `aa91f13`.

- **Sendungsbild als Rückfall-Cover in Player und Now-Playing-Widget
  (2026-09-30, Operator-Frage nach Covern für Webstreams/Line-Ins, Go
  Option A)** — Der Icecast-Stream selbst trägt nur Text-Metadaten; ein
  Bild kann nur dort erscheinen, wo RASTATIME rendert.  Statt eines
  eigenen Bildes je Quelle (Spalten, Upload-Formulare, Endpoint) zeigen
  Stream-Player und Now Playing – Track jetzt das **Bild der laufenden
  Sendung** (`cc_show.image_path`, `/api/show-logo?id=`), wenn der
  laufende Titel keines hat — Webstream, Line-In, Titel ohne Artwork.
  Payload `show.current` trägt `id` + `hasImage`; `paintCover()` nimmt
  zuerst das Titel-Artwork, sonst das Sendungsbild, sonst nichts.  Der
  Show-Logo-Endpoint antwortet bei fehlender Datei mit dem Stationslogo
  (Redirect), nie mit 0 Byte.  Bestand: nur „bbc-news-test" hat heute
  ein echtes Sendungsbild, die 28 Auto-DJ-Sendungen tragen das
  Auto-DJ-Logo — die Live-Sendungen (BBC, Partner Radio) brauchen ein Bild
  (Calendar → Sendung → Show image).  Verifiziert: alle Widget-Routen
  200, `_slimShow` per CLI (id/hasImage), Player und Widget mit
  simuliertem Payload „Webstream in Sendung mit Bild" (Bild 48 px
  geladen), Titel-Artwork behält Vorrang.  Handbuch WIDGETS ×4,
  Architektur §23.22 Addendum (0.54).  Ein Cover je Webstream/Line-In
  bleibt als Ergänzung möglich (jetzt nicht nötig) — `0360463`.

- **„No Fade during Crossover" als Track-Typ-Vorgabe (2026-09-30,
  Operator-Go)** — Die Operator-Frage nach einer Checkbox „Exclude from
  Crossover" am Track-Typ war ein No-Go: dieses Preset gibt es bereits als
  Crossfade Duration = 0 (Scheduler und Playout liefern für beides den
  Seitenwert 0).  Die zweite Ausnahme fehlte auf Typ-Ebene: Settings →
  Track Types → Checkbox „No Fade during Crossover" (Tooltip;
  `cc_track_types.no_fade_crossfade`, Migration 0063 angewendet,
  Schema 63).  Titel mit Crossover „As the track type" erben die Vorgabe:
  sie behalten ihren vollen Pegel, während der Nachbar blendet, die
  Überlappung bleibt wie die Crossfade-Dauer des Typs.  Das Titel-Feld
  gewinnt („No Fade" erzwingt, „Exclude" hat keine Überlappung); aufgelöst
  wird einmal im Playout (`schedule._effective_no_fade`) aus Datei plus dem
  neuen Read-only-Feld `track_type_no_fade` des File-Serializers.  Kein
  Neu-Layout — die Überlappung ändert sich nicht — nur ein Schedule-Push
  (`Tracktype::save()` meldet, welche der beiden Vorgaben sich änderte).
  Track-Editor-Tooltip nennt die Vererbung; Texte DE/FR/ES; Playout-Test
  (Vererbung, Vorrang, Exclude, alte API ohne Feld), 32/32 grün, Django
  check + Serializer geprüft; Formular live verifiziert (Checkbox,
  Hidden-Fallback, Tooltip, Daten-Endpoint).  Handbuch SETTINGS + LIBRARY
  ×4, Architektur §23.44 Addendum (0.53).  Inbetriebnahme: API- und
  PLAYOUT-Neustart (Serializer-Feld, Auflösung), Apache-Neustart für die
  Übersetzungen; danach die Vorgabe am gewünschten Typ setzen — `1fe5a44`.

- **Webstream default length follows into the upcoming shows (2026-09-30,
  follow-up to the cue-point package)** - the operator set the BBC relay from
  302 to 305 s so the hourly show is filled; the rows copy the length at
  insertion, so 238 upcoming instances kept 302/303 s.
  `Application_Model_CuePoints::applyWebstreamLengthToFutureRows()` copies the
  length into the not-started rows (`clip_length`, `cue_out`) and the
  instances are laid out again; `Application_Model_Webstream::save()` calls it
  for an existing webstream.  One-off tool `C:/Temp/optd/ws_length_apply.php
  <stream id> [--apply]` (dry run in a rolled-back transaction, reports rows
  past the show end and the gap to the show end) - applied for the already
  saved value: 238 instances, gap to the show end 3.9 s -> 0.9 s, no row past
  the show end.  Manual WEBSTREAMS x4 - `e833192`.

- **Cue points: re-detect from the library, follow into the upcoming shows,
  capped at the file length (2026-09-30, operator Go after the evaluation)** -
  with jingles laid out without an overlap every silent tail is a pause; all
  24 TOH jingles end 1.05-1.25 s before their cue out, and the track editor
  accepted a cue out past the file length (6.90 s on a 5.97 s file - the 1.9 s
  of silence before the BBC relay in the 2026-09-30 test show).  New
  `Application_Model_CuePoints`: `detect()` runs ffmpeg silencedetect with the
  analyzer's parameters (-60 dB, 0.3 s; FFMPEG_PATH, else C:/ffmpeg/bin),
  `clamp()` keeps cue in / out inside the file, `applyToFutureRows()` copies a
  file's cue points into the rows of the upcoming shows (not started, instance
  not modified) and `relayoutInstances()` lays those instances out again
  (calculateCrossfades reads clip_length) and pushes the schedule.  The track
  editor clamps and propagates on every cue change
  (`StoredFile::setDbColMetadata`), the library toolbar gets **Cue Points**
  (selected tracks, files over 15 min skipped; `library/redetect-cue-points`,
  JSON summary).  Translations DE/FR/ES, manual LIBRARY x4, dry run
  `C:/Temp/optd/cue_dryrun.php` (unit checks, detection on sample files, apply
  + relayout in a rolled-back transaction) - `7d34b09`.

- **Crossfade je Track-Typ und „Exclude from Crossover" (2026-09-29,
  Operator-Go)** — Auslöser: die stündliche Jingle-Folge lief dem Kalender
  5 s voraus und ließ vor dem BBC-Relais Stille (Zeilen Stoß an Stoß, Track-
  Crossfade 3 s).  Die Überlappung wird jetzt je ÜBERGANG bestimmt:
  `cc_track_types.crossfade_duration` (Settings → Track Types → „Crossfade
  Duration (s)", leer = Hauswert; der Typ Jingles beginnt mit 0) und
  `cc_files.exclude_crossfade` (Migration 0062).  Paar-Regel: zwischen zwei
  Titeln der KLEINERE Wert, 0 bei „Exclude"; an einem Wechsel Titel ↔
  Webstream/Line-In der kleinere aus Titel-Wert und Show-Crossfade (das
  Layout nutzte dort bisher den Track-Wert, der Playout blendete mit dem
  Show-Wert); nie mehr als der Crossfade-Puffer.  Titel-Editor: ein
  Dreiwege-Feld „Crossover" (As the track type / No Fade during Crossover /
  Exclude from Crossover) ersetzt die Checkbox — die beiden Ausnahmen
  schließen einander aus.  Kalender: `calculateCrossfades()` legt je
  Zeilenpaar aus, speichert mit Mikrosekunden (die Propel-Setter kürzten auf
  ganze Sekunden), läuft nach jedem Insert/Move/Remove und lässt Zeilen in
  Ruhe, die schon gestartet sind (`removeGaps()` ebenso);
  `relayoutFutureInstances()` legt kommende Sendungen neu aus — automatisch
  bei Änderung eines Track-Typs, eines Titel-Modus (Exclude) oder der
  Hauswerte.  Playout: `_pair_crossfade()` nach derselben Regel, der Modus
  trägt die Überlappung als drittes Feld (`track/-/0.00`), die Engine setzt
  `rt_dur`; Liquidsoap liest die Überlappung je Übergang (0 = Titel spielt
  aus, Nachfolger folgt; −1 = Hauswert).  Bench: bei 0 startet der
  Nachfolger exakt am Ende des Vorgängers ohne Lücke und ohne Pegeleinbruch,
  bei 1 s / 3 s entsprechend früher.  Daten: die 100 „No Fade"-Jingles auf
  „wie Track-Typ" zurückgesetzt (Liste gesichert), 639 kommende Instanzen
  neu ausgelegt (390 von 951 Zeilen, Sekundenbruchteile).  Tests (Paar-Regel,
  Modus, Engine, Render), Trockenlauf-Werkzeuge `xf_layout_dryrun.php` /
  `xf_relayout.php`, Handbuch LIBRARY + SETTINGS ×4, Architektur §23.44.
  Inbetriebnahme: API- und PLAYOUT-Neustart, Apache-Neustart für die
  Übersetzungen — `b28bc98` (Kern), `f36de90` (Kalender, UI).

- **Primärfarbe der Oberfläche als Einstellung (2026-09-29, Operator-Wunsch,
  Operator-Go Option A)** — Settings → General → „Primary Color": Hex-Feld
  mit Farbwähler und „Reset to default", stationsweit (`cc_pref`
  `ui_accent_color`, leer = Standard `#ff5d1a`).  Das bisher fest codierte
  Orange (~90 Stellen: `#ff5d1a`, `#ff6f01`, `#ff611f` und ein Dutzend
  Abstufungen) ist jetzt eine CSS-Variablen-Palette:
  `Application_Model_AccentColor` leitet Akzent, rgb-Tripel, zwei helle und
  zwei dunkle Abstufungen sowie zwei Textfarben für Flächen in der
  Akzentfarbe ab (weiß bzw. schwarz bevorzugt, kippt nur bei zu hellen bzw.
  zu dunklen Farben — das Standard-Orange sieht aus wie bisher) und gibt sie
  in allen sechs Layouts sowie im Player- und Wochenprogramm-Widget als
  `<style id="rt-accent">` aus; `styles.css` hält die Standardpalette als
  Rückfall.  Umgestellt: Links/Hover, Menü-Markierung, Seitennummern,
  Scrollbalken, Speicher- und Fortschrittsbalken, ausgewählte Zeilen,
  Kontextmenü, Checkboxen, Fokus-Rahmen, Upload-Überschrift, Datepicker,
  Radio-Seite, Vorschau-/Stream-Player, Player-Widget, Waveform-Zeitleiste;
  einfarbige Bilder (Abschnittspfeile, orange Icon-Hover) als CSS-Masken.
  Bleiben: Signal-/Kategoriefarben, mehrfarbige Icons (Operator-Entscheid),
  Installer, die eigenen Akzente der Widgets Now Playing/Wochenprogramm und
  Song Request.  Texte DE/FR/ES (`.mo` neu, wirksam nach Apache-Neustart),
  Handbuch SETTINGS ×4, Architektur §23.43.  Live verifiziert mit
  Standard- und simulierter Palette — `4ef9cfd`.

- **Loudness-Normalisierung nach EBU R128, Stufe 1 (2026-09-28,
  Operator-Go)** — Settings → Streams: „Loudness Normalization" als
  Dreiwege-Modus Off / ReplayGain / EBU R128 (ersetzt die Checkbox „Enable
  Replay Gain"; ein Altbestand leitet den Modus aus dem bisherigen Schalter
  ab), dazu „Target Loudness" (frei, Vorgabe −23 LUFS) und „True Peak
  Ceiling" (Vorgabe −1 dBTP), Beschreibungen als Tooltips, Felder je Modus
  ein-/ausgeblendet.  Analyzer: neuer Schritt `analyze_loudness` misst mit
  ffmpegs `ebur128`-Filter integrierte Lautheit, True Peak und Loudness
  Range (`cc_files.loudness_lufs` / `true_peak_dbtp` / `loudness_range_lu`,
  Migration 0061, Raw-SQL im Legacy-REST, Django-Feld für die API); die
  bisherige ReplayGain-1.0-Messung bleibt für den ReplayGain-Modus.
  Bestand: „Measure missing files now" / „Re-measure all" stellen die
  Bibliothek per RabbitMQ (`options.loudness_only`) dem Analyzer ein, der
  die Datei an Ort und Stelle misst und nur die drei Spalten zurückschreibt
  (keine Bewegung, kein Import-Status); Stand „Measured: N of M files".
  Playout: `file_gain_db()` — R128 = Ziel − Lautheit, gekappt, damit der
  True Peak die Grenze nicht überschreitet; ungemessene Titel bis zur
  Messung mit ReplayGain-Wert um (Ziel + 18) verschoben; API
  `/stream/preferences` liefert `loudness_mode` / `loudness_target_lufs` /
  `loudness_true_peak_dbtp`.  Liquidsoap: im R128-Modus `limit()` (Ratio
  20, 5 ms Attack) hinter dem Titel-Gain als Peak-Sicherung, Grenze als
  `interactive.float("loudness_ceiling")`; Modus und Grenze im
  Settings-Fingerprint (geplanter Neustart).  Bench auf dem Windows-Build
  (`xbench/bench_r128.liq`).  Tests (Analyzer-Parser + echte Messung, API,
  Playout-Gain-Matrix, Render), Handbuch STREAMS ×4, Architektur §23.41.
  Inbetriebnahme: ANALYZER-, API- und PLAYOUT-Neustart, dann Modus wählen
  und „Measure missing files now" — `b258e44`.

- **Live Text Info: die „Now playing"-Zeile als Textdatei (2026-09-28,
  Operator-Go)** — Neuer Bereich Settings → General → „Live Text Info"
  (oberhalb TuneIn): Hauptschalter, eigenes Live-Text-Format (dieselben drei
  Varianten wie das Stream Label, unabhängig davon), Web-Veröffentlichung
  unter `/live/now-playing.txt` (statische Datei im Public-Ordner, ohne Login,
  unabhängig vom Public-API-Schalter), optionale lokale Datei, FTP-Push bei
  jeder Änderung (FTP / FTPS per `ftplib`, SFTP per curl mit libssh2; eigene
  Zugangsdaten, Passwort bleibt in cc_pref).  Damit DJ-Titel und
  Webstream-Titel enthalten sind, bildet Liquidsoap die Zeile selbst: das
  ICY-Label ist zu `label_for(fmt, m)` verallgemeinert, `livetext_report`
  hängt per `bus.on_metadata` vor dem ICY-Rewrite und POSTet die Zeile an den
  Playout-Listener `/live-text`; `LiveTextWriter` dedupliziert, schreibt
  atomar (tmp + replace) und lädt auf einem Worker-Thread hoch.  Schalter
  und Format werden bei Änderung per Telnet in die laufende Instanz gesetzt
  (`livetext_enabled` / `livetext_format`), ein Save wirkt ohne Neustart.
  Handbuch SETTINGS ×4, Tests (Konfiguration, Schreiben, Dedup, FTP-Push und
  Fehler, SFTP-Voraussetzung, Render, Listener, Scheduler-Sync).
  Live-Prüfung (Web-Abruf, FTP-Upload) nach dem PLAYOUT-Neustart — `d70f2db`.
  Nachbesserung: der Schreiber muss `start_listener()` übergeben werden — die
  vorab gesetzte Handler-Eigenschaft wurde vom Listener-Start mit dem
  Standardwert überschrieben, `/live-text` antwortete 503 und keine Datei
  entstand (erster Live-Versuch 14:35); Regressionstest — `716f28f`.

- **TuneIn „Now playing" aus dem Playout (2026-09-28, Operator-Go Option 2)** —
  Die Einstellungen unter Settings → TuneIn waren nur halb verdrahtet: der
  Legacy-Notify meldete Datei-Starts, das Keep-alive aus dem alten
  Pypo-Fetcher lief nicht mehr (TuneIn löscht die Anzeige nach fünf Minuten),
  Webstreams und Line-Ins wurden nie gemeldet, und ein nicht erreichbares
  TuneIn warf mitten im Notify eine Exception.  Neues Modul
  `libretime_playout/tunein.py` (`TuneInPusher`): Titel + Interpret bei jedem
  Titelstart, Sendungsname bei Webstream- und Line-In-Start, Keep-alive im
  Schedule-Refresh (alle ~2 min, sendet erneut nach 240 s), Einstellungen vor
  jedem Push frisch aus cc_pref (Save wirkt ohne Neustart), HTTP auf einem
  Daemon-Thread mit 10-s-Timeout, XML-Antwort geprüft, Partner-Key nie im
  Log.  Legacy-Push und `update-metadata-on-tunein` stillgelegt,
  `common/TuneIn.php` entfernt; Hinweistext auf der Settings-Seite
  (EN/DE/FR/ES), Handbuch SETTINGS ×4.  Tests: Push, deaktiviert/unvollständig,
  Ablehnung/Netzfehler ohne Key im Log, Keep-alive-Intervall, Scheduler-Hooks.
  Live-Verifikation gegen TuneIn steht aus, bis die Zugangsdaten vorliegen — `4417320`.

- **Settings → Streams „Switch Transition Fade" wirkt jetzt: DJ-Übergabe mit
  Fade (2026-09-28, Operator-Go Option 2, Startwert 1 s)** — Das
  LibreTime-Feld (`cc_pref default_transition_fade`) hatte in RASTATIME
  keine Wirkung: der Playout legte damit nur ein `switch_off`-Ereignis an,
  das der Scheduler nie behandelt, der RabbitMQ-Pfad `update_transition_fade`
  läuft nicht mehr, und beide DJ-Arme im Bus-Switch waren fest 50 ms.  Jetzt
  eigene Form `bus_dj` für Master- und Show-Arm: der DJ ist sofort auf
  Sendung, das Programm blendet über den Wert darunter aus; die Programm-Arme
  (Webstream, Line-In, Scheduled) nutzen dieselbe Form, wenn die abgehende
  Quelle ein DJ ist (`source.id(old)`), d. h. beim Auflegen blendet der DJ
  über den Wert aus und das Programm kommt sofort voll.  Wert kommt aus
  cc_pref (Fallback `RASTATIME_LIQUIDSOAP_DJ_FADE_SECONDS`), ist Teil des
  Einstellungs-Fingerprints; `transition_length` deckt den längeren der
  beiden Fades.  Getter-Default und DB-Wert auf 1 s gesetzt, Beschreibung am
  Feld (EN/DE/FR/ES), Handbuch STREAMS §3 ×4 — `7a93633`.

- **Show-Grenzen-Crossfade + „Exclude from Crossover" (2026-09-27,
  Operator-Go, Arbeitsreihenfolge Punkt 2, `07e6e1f`)** — Zwei Crossfade-Werte unter
  Settings → General: **Default Track Crossfade Duration** (bisher „Default
  Crossfade Duration", `default_crossfade_duration`) ist jetzt ein echter
  Crossfade zwischen zwei Titeln derselben Sendung (alter Titel blendet aus,
  während der neue einblendet); **Default Show Crossfade Duration** (neu,
  `default_show_crossfade_duration`, Startwert 1 s) gilt an Sendungsgrenzen
  — die alte Sendung blendet über diesen Wert aus, der erste Titel der neuen
  Sendung startet sofort voll — und prägt jeden Eingangswechsel (Titel ↔
  Webstream ↔ Line-In, gleiche Form).  Gleicher Webstream / Line-In in
  beiden Sendungen bleibt nahtlos (unverändert).  Neues Titel-Attribut
  **Exclude from Crossover** (Edit Metadata, `cc_files.exclude_crossfade`,
  Migration 0059): ein markierter Titel wird nie ein- oder ausgeblendet,
  spielt bis zum Ende, der Nachbar folgt ohne Überlappung; der PHP-Scheduler
  legt Nachbarzeilen ohne Crossfade-Versatz an (`calculateCrossfades`,
  `removeGaps2`, verknüpfte Sendungen).  Technik: `cross()` um die
  Request-Queue (Stille-Arm bleibt außen) mit Übergangsfunktion, die die
  Form aus der interaktiven Variable `rt_cross` liest (track / show / cut,
  `_skip`-Varianten bei Overbook, instant); PLAYOUT legt den nächsten
  Datei-Titel `BUFFER + 1,5 s` vor Zeilenstart in die Queue („Queue-Ahead",
  `enqueue` / `adopt_queued`) und skippt nur bei Overbook.  Bench mit vier
  Testtönen (L/R getrennt, Hüllkurve je 100 ms) für alle Formen; gerenderte
  Skripte per `liquidsoap --check`.  Handbuch SETTINGS / LIBRARY / LINE_IN
  / WEBSTREAMS in EN/DE/FR/ES.  Wirksam nach PLAYOUT-Neustart (Render +
  Einstellungs-Fingerprint enthält beide Werte).
  **Live abgenommen 2026-09-27 in der vierten Probe (22:45–23:04, Track
  3 s / Show 1 s, zwei Test-Sendungen mit Overbook und Jingle-Ausnahme):**
  Titelwechsel in der Sendung als 3-s-Crossfade am wahren Titelende
  (`track`, Queue-Ahead 8–11 s vorher, Übergabe ohne Skip), Sendungsgrenze
  mit Ausblenden des alten Titels über die letzte Sekunde und pünktlichem
  Start der neuen Sendung (`show`, Playout erkannte „already on the queued
  track" und skippte nicht), Jingle ohne Überlappung vollständig gespielt
  (`cut` auf beiden Seiten), Ende in Stille ohne Fade.  Proben 1–3 hatten
  jeweils einen Fehler aufgedeckt (siehe Fixed).  Werkzeug
  `C:/Temp/optd/crossfade_rehearsal.py setup|status|cleanup`.

- **Show-Shift: Filler statt Kürzung (2026-09-27, Operator-Go mit
  Design-Entscheiden D1–D4, `b7d2890`)** — Neue Einstellung Settings → General →
  „Show-Shift Filler Playlist" (Picker wie Traffic-Alert, Preference
  `show_shift_filler_playlist_id`, 0 = aus).  Im SHIFT-Fall des
  `ShowShiftService` ersetzt `fillShiftedTail()` das bisherige Abschneiden
  von Bs letztem Titel: (D1) Endet B mit seiner Outro-Playlist
  (sendungseigenes „Select Outro Playlist" oder Stations-Standard), bleibt
  das Outro ans Slot-Ende gepinnt — geprüft als Suffix-Abgleich der
  Playlist-Titel, nie angenommen — und ersetzt wird davor; (D3) alle
  Schluss-Titel, die nicht mehr passen, fliegen raus; (D2) die Lücke wird
  per 0/1-Knapsack mit minimalem Überschuss aus der Filler-Playlist
  gefüllt, der letzte Filler wird gekürzt — nie Stille, nie ein
  Sendungs-Titel gekürzt, auch bei Lücken kürzer als der kürzeste Filler;
  (D4) nur B, As eigene Kürzung am Anker bleibt.  Läuft in der
  Shift-Transaktion (alles oder nichts), pflegt position/time_filled/
  is_scheduled, loggt Zusammenfassung.  Reine Funktionen `pickFillers` +
  `matchOutroSuffix` per PHP-CLI gegengerechnet (exakte Treffer, minimaler
  Überschuss, Kürzeste-Filler-Fall, Shortfall mit Wiederholung, Suffix-
  Fälle).  Settings-Seite live verifiziert (Picker nach Traffic-Alert, 24
  Optionen, keine PHP-Fehler).  Handbuch DELAYED_START §2 + §3
  EN/DE/FR/ES, Labels de/fr/es übersetzt.  **Live-Probe mit Testshows
  (deckt auch den nie ausgelösten Basis-Shift ab) steht aus — Operator-
  Termin.**  Nebenbefund: Kein `msgfmt` auf dem neuen Studio-Rechner
  (C:\Tools\gettext-iconv fehlt) → `frontend/legacy/scripts/po2mo.py` als
  eigenständiger .po→.mo-Compiler (gegen die drei getrackten Kataloge
  gegengerechnet: 989/946/946 Einträge, byte-für-Wert identisch).
  Übersetzungen greifen nach Apache-Neustart (gettext-Cache je Prozess).

- **Cover-Artwork in den Widgets (2026-09-18, Operator-Go W4.1, `fb17949`)** — Drei
  Widgets zeigen jetzt das Cover des Titels: Stream Player (beide
  Layouts), Track-History-Zeilen und Now Playing — Track.  Neuer
  Parameter `?art=on|off`; Default AN bei Player und Track History, AUS
  bei Now Playing — dieses Widget ist mit `height="50"` dokumentiert, ein
  Cover hätte jede bestehende Einbettung verändert (mit `?art=on` wächst
  es auf ~48 px).  Beide Payloads führen jetzt `fileId` + `hasArtwork`;
  ein `<img>` entsteht NUR bei vorhandenem Cover — der Artwork-Endpoint
  beantwortet einen Titel ohne Bild mit 0-Byte-200, was ein `<img>` ewig
  hängen ließe (weder load noch error).  Track-History-Zeilen ohne Cover
  behalten einen leeren Platzhalter (Spalten bleiben bündig), Webstream-
  und Line-In-Zeilen haben systembedingt nie eines.  Bilder kommen vom
  gleichen Endpunkt wie beim Song-Request-Widget (64 px für Zeilen/Bar,
  128 px für die Player-Karte, `loading=lazy`) und hängen damit am
  Public-API-Schalter: ist er aus, bleiben die Widgets funktionsfähig,
  nur ohne Bilder.  Handbuch WIDGETS EN/DE/FR/ES.  **Datenlage-Hinweis
  für den Betrieb:** von 216 Dateien mit Cover sind 202 Jingles und nur
  13 von 64 Musiktiteln haben eines — sichtbar werden Cover also erst,
  wenn die Musikdateien Artwork bekommen.

- **Podcast-Episoden landen in einem Ordner pro Podcast (2026-09-17,
  Operator-Go, `b4d3b0a`)** — Downloads schrieben flach nach `imported/`; jetzt
  `imported/<Podcast-Name>/<Datei>` (Name Windows-sicher gesäubert:
  verbotene Zeichen → Leerzeichen, Länge gedeckelt, Rückfall „Podcast").
  Gilt für neue Downloads; Bestandsdateien bleiben flach (Nachzug auf
  Wunsch).  Umbenannter Podcast = neuer Ordner für künftige Episoden.
  Tests +1 (Sanitizer), bestehende Download-Tests angepasst.  Handbuch
  LIBRARY §2.3 EN/DE/FR/ES (dabei die veraltete Worker-PodcastFetchJob-
  Notiz korrigiert — der Download läuft synchron in der API).  Aktiv nach
  RASTATIME-API-Neustart.

- **Settings → Backup: automatische Sicherungen + Restore-Hinweis
  (2026-09-17, Arbeitsreihenfolge Punkt 10 Stufe 3, Operator-Go — Punkt 10
  damit komplett, `a522ede`)** — Neue Sektion „Automatic backups": Häufigkeit alle
  N Tage, Aufbewahrung N Tage (0 = alles behalten), Einstellungen in
  cc_pref `local_backup_auto`.  Uhrwerk = Windows-Aufgabenplaner: der
  Operator registriert einmalig `scripts/backup-auto.ps1` (täglich, Log
  nach `logs/backup-auto.log`); das neue Management-Kommando
  `backup_auto` prüft die Fälligkeit selbst (jüngstes ZIP + Intervall,
  1 h Kulanz), nutzt denselben BackupJob wie „Back up now" (inkl.
  Medien-Spiegel je nach Schalter) und räumt danach ZIPs älter als die
  Aufbewahrung ab — das neueste überlebt immer, der Spiegel wird nie
  aufgeräumt.  Bewusst kein Scheduler im Code (Worker bleibt Stub).
  Restore-Sektion schlank: Hinweiskasten auf den dokumentierten
  Offline-Weg.  Route `/api/v2/storage/backup/auto`, Proxy
  `preference/backup-auto`.  Tests +6 (Fälligkeit, Aufräumen, Kommando
  fällig/nicht fällig/Fehlschlag, Endpoint); Backup-Tests 20, API-Suite
  grün.  Handbuch BACKUP §5 EN/DE/FR/ES (Neu-Nummerierung), operator
  BACKUP.md §3.3-Hinweis, ARCHITECTURE 0.39 (§23.35-Nachtrag).  Aktiv
  nach RASTATIME-API-Neustart; die Aufgaben-Registrierung macht der
  Operator.

- **Import vom FTP-Server — zweite Import-Quelle neben dem Import-Ordner
  (2026-09-17, Operator-Go, `75d52f8`)** — Neue Sektion Settings → Local Machine →
  „Import from FTP Server": `FtpImportScanTask` holt alle 5 Minuten (oder
  per „Fetch now") Audiodateien per PHP-curl von einem FTP-, FTPS-
  (explizites TLS) oder SFTP-Server in den lokalen Import-Ordner — ab dort
  übernimmt die bestehende Kette (Ruhe-Prüfung, organize, Analyzer),
  bewusst kein zweiter Import-Pfad.  Briefkasten-Semantik: nach
  verifiziertem Download wird das Original gelöscht (Konto braucht
  Löschrecht; scheitert das Löschen, warnt der Status vor Duplikaten).
  Entfernte Ruhe-Regel: geholt wird nur, was über zwei Sichtungen ≥ 60 s
  größenstabil ist (Zustand in `local_ftp_import_pending`), plus
  Größenvergleich nach dem Download — das Replikat mit wachsender Datei
  zeigte, dass die Nach-Download-Probe allein stoßweise Uploads verpasst.
  Nicht-Audio bleibt auf dem Server; Lauf-Budget 60 s je Zyklus;
  Zugangsdaten in cc_pref `local_ftp_import_config` (Passwort write-only
  in der UI, nie geloggt).  Live getestet gegen einen Wegwerf-FTP-Server
  (pyftpdlib: Abholen + Löschen + wachsende Datei bleibt liegen) und per
  SFTP gegen test.rebex.net (Auth + Listing).  Handbuch LOCAL_MACHINE
  §5 EN/DE/FR/ES, ARCHITECTURE 0.38 (§23.36).  PHP live (kein OpCache).

- **Settings → Backup: Medienbibliothek als inkrementeller Spiegel
  (2026-09-17, Arbeitsreihenfolge Punkt 10 Stufe 2, Operator-Go, `72e13c7`)** — Neue
  Option „Include media library" (cc_pref `local_backup_include_media`):
  jeder Lauf spiegelt die Bibliothek zusätzlich per robocopy /MIR nach
  `<Backup-Ordner>/media` — inkrementell (nur Geändertes kopiert,
  Gelöschtes verschwindet auch aus dem Spiegel), danach Datei-für-Datei
  verifiziert (Existenz + Größe, Wiederverwendung von
  `move.verify_copy`); nie gezippt, nie durch den Browser.  Job-Zustand
  mit Phasen (database → media → verifying), Fortschritt per walk_size
  alle 3 s, Platz-Prüfung vor dem Lauf (Bibliothek × 1,1 minus schon
  Gespiegeltes).  „Cancel" stoppt nur den Spiegel (das ZIP ist dann schon
  vollständig), der nächste Lauf setzt fort; ein Fehlschlag lässt den
  Teil-Spiegel liegen (inkrementell), löscht aber weiterhin halbe ZIPs.
  UI: Checkbox, Fortschrittsbalken, Phasen-Text, Cancel-Knopf; neue Route
  `/api/v2/storage/backup/cancel`, Proxy `preference/backup-cancel`.
  Tests `test_storage_backup.py` +4 (echtes robocopy, Purge-Nachweis).
  Live abgenommen 2026-09-17 15:31 (nach dem Proxy-Fix `3a31f5b`):
  2512 Dateien / 6,7 GB in 24 s nach `D:\backups\media` gespiegelt,
  Datei-für-Datei-Vergleich ohne Abweichung.
  Handbuch BACKUP §3 EN/DE/FR/ES, ARCHITECTURE 0.37 (§23.35-Nachtrag).
  Aktiv nach RASTATIME-API-Neustart.

- **Settings → Backup: Datenbank + Konfiguration per Klick sichern
  (2026-09-16, Arbeitsreihenfolge Punkt 10 Stufe 1, Operator-Go, `df53122`)** — Neue
  Settings-Seite nach dem Muster der Media Library Location: Backup-Ordner
  als Einstellung (cc_pref `local_backup_folder`, Validierung wie beim
  Umzugsziel), Backup-Job im API-Prozess (Zustand in `local_backup_state`
  mit PID/Heartbeat).  Ein Lauf schreibt ein in sich vollständiges ZIP
  `rastatime-backup-<Zeit>.zip` mit `db.dump` (pg_dump Custom-Format,
  direkt in das ZIP gestreamt, Zugangsdaten aus den Django-Settings =
  libretime.conf, Passwort nur via PGPASSWORD), allen Konfigurationsdateien
  und einem Manifest; ein Fehlschlag hinterlässt kein halbes ZIP.  UI:
  Ordner prüfen/speichern, „Back up now", Liste vorhandener Backups mit
  Download (ZIP über PHP gestreamt, API-Key bleibt serverseitig,
  Namensmuster gegen Pfad-Tricks).  Restore bleibt bewusst der
  dokumentierte Offline-Weg (docs/operator/BACKUP.md §7).  5 API-Routen
  `/api/v2/storage/backup*`, PHP-Proxies `preference/backup-*`,
  Nav-Eintrag Settings → Backup.  Tests `test_storage_backup.py` (10),
  API-Suite 107.  Handbuch-Kapitel BACKUP EN/DE/FR/ES + TOC,
  ARCHITECTURE 0.36 (§23.35).  Aktiv nach RASTATIME-API-Neustart.
  Live abgenommen 2026-09-17 10:20: erstes Operator-Backup über die UI —
  ZIP 453 KB, Integrität OK, `db.dump` 764 KB mit `pg_restore --list`
  gelesen (394 Einträge, 47 Tabellen mit Daten, cc_files/cc_show/cc_pref/
  podcast vorhanden), 3 Konfigurationsdateien + Manifest (pg_dump 17.7).

- **Gerenderte Einstellungen übernimmt das Playout selbst — kein manueller
  Neustart mehr nach 24/7-Aufnahme, Main Output, Crossfade oder
  Stream-Ausgängen (2026-09-16, Operator-Go, `6be216a`)** — Diese Werte werden beim
  Rendern in `rastatime.liq` gebacken; bisher hieß es nach dem Speichern
  „Restart the playout service to apply" bzw. „Apply now".  Jetzt bildet
  `__main__._render_settings_fingerprint()` einen Hash aus 24/7-Konfiguration,
  Main-Output-Gerät, Crossfade-Dauer und Stream-Ausgängen (nur DB-Lesezugriffe,
  keine Gerätesonde); `PlayoutScheduler._maybe_settings_restart()` vergleicht
  ihn bei jedem Refresh mit dem Stand des letzten Renders (Basis = erster
  Refresh nach dem Start) und nutzt bei Abweichung den Pfad des geplanten
  Neustarts: sofort im ruhigen Moment, sonst an der nächsten Datei→Datei-
  Grenze (Hörer über die Standby-Mounts verbunden); PLAYOUT rendert dabei
  im Prozess neu, nur LIQUIDSOAP startet.  Fehlgeschlagene Versuche werden
  nach 30 min wiederholt; nach einem erfolgreichen Neustart gilt der neue
  Hash als Basis.  „Apply now" bleibt für den Sofort-Fall.  UI-Texte auf der
  Local-Machine-Seite angepasst.  Tests `test_settings_restart.py` (8),
  Backend 626.  Handbuch LOCAL_MACHINE §2 und RECORD_PER_HOUR §5
  EN/DE/FR/ES, ARCHITECTURE 0.35 (§23.34).  Aktiv nach PLAYOUT-Neustart.
  **Live 2026-09-16 10:32:** Bitrate 128 → 192 gespeichert 10:31, Refresh
  10:32:35 → Render → LIQUIDSOAP-Neustart → wieder oben 10:32:38, Skript
  mit 192k.  **Nachtrag:** auch ein beim PLAYOUT-Start geändertes Skript
  (Vorlagen- oder Code-Update) wird jetzt so übernommen
  (`render_restart_pending`, Grund „rastatime.liq changed at the playout
  start"); die Startmeldung verlangt keinen manuellen Neustart mehr.

- **Cue-Sidecars kennen den Aufnahmebeginn der Audiodatei (2026-09-16,
  Operator-Go nach dem Cue-Marker-Test 7a, `642dd0c`)** — Befund: bei einer
  angebrochenen ersten Stunde (Aufnahme startet mitten in der Stunde, täglich
  nach dem 04:00-Neustart) beginnt die Audiodatei nicht am Stundenanfang, die
  Marker zählen aber ab `hour_start`.  `CueWriter` schreibt jetzt beim ersten
  Marker, der die Audiodatei vorfindet, `audio_start` (Erstellzeit, `st_birthtime`
  bzw. `st_ctime`) und `audio_start_offset` (Sekunden nach `hour_start`; volle
  Stunde = 0); ein Player springt zu `t - audio_start_offset`.  Tests
  `test_cue_writer.py` (+4).  Handbuch RECORD_PER_HOUR §4.1 EN/DE/FR/ES.
  Aktiv nach PLAYOUT-Neustart.

- **Speicherort der Medienbibliothek als Einstellung mit Umzugs-Job (2026-09-16,
  Stufe 2 von Arbeitsreihenfolge Punkt 7, Operator-Go, `c0b3c70`)** — Settings → Local
  Machine → „Media Library Location": aktueller Ort mit Herkunft, Dateizahl
  und Größe; neues Ziel eingeben, „Check" (absolut, lokales Laufwerk — keine
  Netzpfade in v1 —, anlegbar/beschreibbar, nicht in der alten Wurzel und
  umgekehrt, freier Platz ≥ Bibliothek + 10 %), „Move library" mit Rückfrage,
  Fortschrittsbalken, „Cancel move".  Wahrheit ist der cc_pref-Schlüssel
  `local_storage_folder` (leer = `storage.path` aus `libretime.conf`, das nur
  noch Startwert ist).  Auflöser: PHP `Application_Common_Storage::root()`
  (alle 19 bisherigen `Config::getStoragePath()`-Aufrufe), API
  `libretime_api.storage.root.get_storage_root()` (Datei-Download/-Löschen,
  Podcast-Download, `storage_flatten`), PLAYOUT holt die Wurzel bei jedem
  Refresh von `GET /api/v2/storage/location`.  Umzugs-Job im API-Prozess
  (`libretime_api.storage.move`, Zustand als JSON in `local_storage_move`):
  robocopy `/E /COPY:DAT /R:2 /W:2` (wiederaufnehmbar), Prüfung jeder
  Quelldatei am Ziel (Größe) und jedes `cc_files`-Pfads, dann Umschalten;
  Fehler/Abbruch lassen das Ziel teilkopiert, ein neuer Start setzt fort; ein
  API-Neustart während der Kopie → „interrupted" (Heartbeat/PID).  Während
  `copying`/`verifying` pausieren Importe: Upload (`MediaService`),
  Import-Ordner-Scan (`LocalImportScanTask`), Show-Bild- und Logo-Upload
  (PHP, `assertNotMoving()`), Podcast-Download (API, 409).  Die alte Kopie
  bleibt liegen — Löschen durch den Operator (Entscheidung 2026-09-16).
  Zugriff: PHP-Actions `preference/storage-location-{status,validate,move,
  cancel}` hinter Login + CSRF, Proxy zur API mit dem API-Key; die neuen
  API-Endpunkte `storage/location`, `storage/move/{validate,start,cancel,
  status}` verlangen den API-Key.  Preflight-Warnung `storage_root_unavailable`
  (Wurzel fehlt/schreibgeschützt) im Dashboard-Banner.  Tests:
  `test_storage_location.py` (21, Umzug mit echtem robocopy),
  `test_storage_root_follow.py` (10); API 97, Backend 614.  Handbuch
  LOCAL_MACHINE §6 EN/DE/FR/ES, INSTALL.md, MIGRATION.md, ARCHITECTURE 0.34
  (§23.33).  Aktiv nach Neustart von RASTATIME-API und RASTATIME-PLAYOUT (PHP
  sofort).

- **Speicherverlauf der Liquidsoap-Hauptinstanz im Playout-Log (2026-09-15,
  Operator-Go „günstige Mitte", `ac20f02`)** — Die Speicherwoche 2026-09-08..15 hatte
  keinen Verlauf: die Instanz lebte selten länger als einen Tag, und die
  Messwerte des Preflight-Scans wurden nur gegen die Warnschwelle geprüft,
  nie festgehalten.  Jetzt schreibt jeder Scan (alle 15 min) eine INFO-Zeile
  `preflight: Liquidsoap memory: PID … MB, … h old, +… MB since the first
  sample … h ago, … MB/h` (erste Messung einer Instanz: `first sample of
  this instance`; Rate erst ab 30 min Spanne).  Neue PID oder jüngeres Alter
  = neue Instanz, neue Basis; die Standby-Instanz wird wie bisher
  ausgefiltert.  Auswertung: `grep "Liquidsoap memory" logs/playout-stdout.log`.
  Tests `test_preflight_memory_log.py` (7).  Handbuch LOCAL_MACHINE
  EN/DE/FR/ES.  Wirksam nach PLAYOUT-Neustart.

- **Stream-Metadaten: Stream Label, Off Air Metadata und Show-Namen erreichen
  die Hörer (2026-09-13, Arbeitsreihenfolge Punkt 8, Operator-Go, `b997a7a`)** — Befund:
  die Werte aus Settings → Streams kamen nie im Liquidsoap-Skript an (PHP
  schickte sie auf RabbitMQ, das in RASTATIME niemand liest); bei Stille
  blieb der letzte Titel stundenlang auf Icecast stehen, „Stream Label" war
  wirkungslos, AAC/OGG meldeten „Unspecified name".  Jetzt: (1)
  `icy_metadata.py` liest `stream_label_format`, `off_air_meta`,
  `station_name` (ORM); der Renderer schreibt sie als Standardwerte in einen
  ICY-Block (`interactive` `icy_format`, `offair_text`, `station_name`,
  `bus_show`); der Scheduler liest sie bei jedem Refresh neu und schiebt
  Änderungen per Telnet (`var.set`, nur bei Änderung); `bus_show` = Show auf
  Sendung, gesetzt bei Refresh und Slot-Start.  (2) `icy_label` baut das
  Label je Metadaten-Paket (0 Artist - Title, 1 Show - Artist - Title, 2
  Station name - Show name; `off_air`-Pakete = Off-Air-Text; Pakete ohne
  unsere Felder bleiben unangetastet), `icy_rewrite` schreibt es per
  `metadata.map` auf dem Bus in `title` (Artist geleert) — so gilt es für
  ICY auf MP3/AAC, in-band bei OGG und für die Aufnahme-Tags;
  `output.icecast` bekommt `icy_song=icy_song_title`.  (3) Die Stille-Quelle
  trägt Off-Air-Metadaten: beim Fallen aus der Queue (Transition der
  `fallback`, `replay_metadata=false`), einmal beim Start und wenn der Bus
  mit leerer Queue auf den Scheduled-Arm fällt; die Live-Arme (Master, Show,
  Webstream, Line-In) fügen beim Umschalten ein `show_name`-Paket ein —
  jeweils auf der Transition-Quelle selbst, der einzigen Stelle, die den Bus
  erreicht (Replikat-Sonde: Inserts auf dem Arm oder der Quelle darunter
  kommen nie an; `icy_song` sieht nur Standardfelder wie title/artist/genre).
  (4) Mounts: leerer Name/Beschreibung → Sendername, Genre und URL werden
  gerendert.  Replikat-E2E `C:/Temp/optd/run_e2e_icy.py` (eigener Test-Mount
  am Produktions-Icecast, Sonden `probe_song.py`/`probe_insert.py`), acht
  Schritte grün: Startstille → Off-Air-Text; Datei → „Attwenger - Muamen";
  Format 1 → „Morgenshow - Attwenger - Zwoa"; Format 2 → „RASTATIME -
  Morgenshow"; Queue leer → Off-Air; Webstream-Arm → „RASTATIME - Webshow";
  Gate zu → Off-Air; geänderter Off-Air-Text nach dem nächsten Titel.  Tests
  `test_icy_metadata.py` (28, inkl. `--check` mit allen Bus-Armen), Backend
  591 / Unit 105.  Handbuch STREAMS EN/DE/FR/ES.  Aktiv nach PLAYOUT- **und**
  LIQUIDSOAP-Neustart (neuer Skript-Block).

### Changed

- **„Exclude tracks played lately" zählt geplante Zeilen (2026-10-16)** —
  das Fenster wird vom Slot der Befüllung aus gemessen (sonst jetzt) und
  schließt neben Gespieltem (lptime, Sendeprotokoll) auch Zeilen aus,
  die in `cc_schedule` innerhalb des Fensters vor oder nach dem Slot
  geplant sind, inklusive der Zeilen, die ein früherer Block desselben
  Fülldurchgangs in dieselbe Sendung gelegt hat; ebenso für „Exclude
  artists played lately".  Operator: Teaser-Rotation bei Autoloading
  überall; gilt für alle Blöcke mit dem Filter.  Index
  `cc_schedule (file_id, starts)` mit Migration 0069.  Live geprüft an
  Block 30 (14 Titel, 0,1 s).  Commit 8478269.
- **Massenimport: `--allow-duplicates` (2026-10-16)** — `bulk_import`
  importiert eine Datei auch dann, wenn ihre md5 (oder `source_md5`)
  schon in der Bibliothek steht (Operator: gleiche Audiodaten, andere
  Tags); Logzeile „found similar md5sum, importing anyway", kein
  Löschen als „vorhanden".  Ohne den Schalter unverändert.  Upload-Seite
  und Import-Ordner haben nie nach md5 geprüft.  Test
  `test_importer_existing_file_allow_duplicates`, Manual LOCAL_MACHINE ×4.
  Commit 1b91eea.
- **Apache Port-80-Logs als Tages-Scheiben (2026-10-14)** — `error_log`
  war auf 892 MB gewachsen (Deprecation-Flut bis 09.10., seither still),
  von Apache gesperrt und damit für den Janitor unerreichbar; dazu enthält
  sie 61-mal das DB-Passwort aus den YAML-Fehlern vom 04.10. → löschen, nicht
  archivieren.  httpd.conf (Operator, erhöht) auf `rotatelogs` nach
  `C:\RASTATIME\logs\http-{error,access}-YYYYMMDD.log`; Janitor und
  Firewall-Wächter lesen die neuen Scheiben; INSTALL_APACHE §5.  Commit 0f3fdb2.
- **Liquidsoap 2.4.4 -> 2.4.6 on the main service (2026-10-10 10:55, operator
  Go after the evaluation of 2026-10-09)** - official win64 build unpacked to
  `C:\Tools\liquidsoap-v2.4.6`; `--check` of `rastatime.liq` and
  `standby.liq` clean, 40 s bench with Stereo Tool (initialised, latency
  0.09 s, 975 MB private, flat).  The service now points at the new folder
  (`nssm set Application/AppDirectory`), the script path stays
  `C:\Tools\liquidsoap\rastatime.liq`; RASTATIME-STANDBY keeps 2.4.4 and held
  the listeners during the restart (fresh instance, all mounts, Stereo Tool
  active, PLAYOUT re-sent the gates).  Relevant fixes: `sequence` keeps the
  first chunk and metadata of a successor, `cross` metadata on repeated
  tracks, `fade.out` after skip, `output.file` retry delay, harbor socket
  cleanup, buffer growth.  The `Unix.select` leak remains (OCaml 4.14).
  Rollback: the same two `nssm set` commands with the old path.  Commit:
  91a43c1.

- **Django 4.2 LTS -> 5.2 LTS, DRF 3.15 -> 3.16, django-filter 24 -> 25,
  django-cors-headers pin <5 (2026-10-10, operator Go after the evaluation of
  2026-10-09)** - 4.2 left extended support on 2026-04-07.  Dry run in a
  scratch venv: `check` clean, no new migrations, API 116/118 (the two
  failures are the branding tests and fail under 4.2 too), playout 795,
  unit 738 - identical to the 4.2 baseline, no Django deprecation warnings.
  Pins in `backend/api/setup.py` and the generated `requirements.txt`;
  installed into the production venv at 00:20 in a quiet window after
  `git tag live-2026-10-10`; API and PLAYOUT restarted by the operator.
  Commit: bd48290.

- **Settings → Local Machine: Import-Status live und in Klartext
  (2026-10-09)** — die Zeile „Last scan / Last status" war ein Abbild vom
  Seitenaufruf und las sich als veralteter Importbericht („imported 0,
  failed 0, skipped 89, settling 0").  Jetzt: Abfrage alle 30 s über
  `preference/local-import-status` („vor N min"), Hinweis „läuft alle
  5 Minuten", und der Scan formuliert seinen Status ohne Nullen: „nothing
  to import" bzw. „268 handed over, 542 waiting for the next run, 32 queued
  at the analyzer (89 non-audio files left alone)".  Manual LOCAL_MACHINE ×4
  (Wortlaut der Statuszeile).  Commit 655a529.
- **Library: Seitenwechsel zeigt den Seitenanfang (2026-10-09)** — der
  Scroll-Container behielt beim Blättern seine Position; jetzt setzt ein
  `page.dt`-Ereignis eine Marke und der folgende `draw.dt` scrollt die
  Liste nach oben (ein Redraw ohne Blättern, etwa nach dem Bearbeiten,
  lässt die Position in Ruhe).  Lore: jQuery reicht namespaced Trigger
  (`page.dt`) nur an Handler mit demselben Namespace, ein Handler auf
  `page` sieht nichts.  Harness-geprüft.  Commit 0b34d6a.
- **Library: Seitenlänge 500 / 1000 / Alle (2026-10-09)** — das Menü unten
  links bietet neben 25/50/100 jetzt 500, 1000 und „All" (−1 = ohne LIMIT,
  Datatables.php kannte den Fall bereits); `library.js`.  Commit 0c7d429.
- **Import-Ordner: Unterordner und Mengenbegrenzung (2026-10-08,
  Operator-Go vor dem Import von 20.000 Musiktiteln)** —
  `LocalImportScanTask::scanOnce` durchläuft jetzt alle Unterordner
  (Pfadreihenfolge, geleerte Unterordner werden entfernt) und übergibt je
  Lauf höchstens 100 Dateien bzw. hält nach 200 s an (PHP-Limit 300 s; ein
  mitten im Verschieben gestorbener Lauf konnte eine halbe Datei in
  `organize/` lassen); die Statuszeile nennt wartende Dateien.  Probe mit
  50 künstlichen 4-min-MP3s: Übergabe 50 Dateien in 2 s, Analyse 50 Dateien in 54 s (≈ 1,1 s je 4-min-MP3, Cue/ReplayGain/Loudness/Spielbarkeit), also ≈ 3.000 Titel/h; Hinweis: Track Type Upload Default stand auf Shows.  Manual LOCAL_MACHINE ×4.  Live-Probe
  Rekursion: 5 Dateien aus verschachtelten Unterordnern in einem Lauf, geleerte
  Ordner entfernt, Textdatei blieb.  `b2b848f`.
- **Settings → Streams: "Audio Processing" segment, help icons, no space
  before colons (2026-10-08, operator)** - Loudness Normalization (with the
  Replay Gain Modifier, now directly under the mode), Loudness measurement
  and Output Processing (Stereo Tool) share one collapsed segment *Audio
  Processing* (DE *Audioverarbeitung*, FR *Traitement audio*, ES *Procesado
  de audio*), like the General segments; it opens by itself when it holds a
  validation error.  The one-line explanations of the Live Broadcasting
  blocks (DJ Hand-over, Master Source, Show Source) are help icons right of
  the block titles.  The page's hand-written labels lost the space before
  the colon ("Mount Point :", "Server (Required) :").  The Stereo Tool
  library / preset / licence fields are 300 px instead of 420 px and give
  way down to 140 px, so the status right of them ("file found", "a key is
  stored") stays on their line - measured in all four languages at 800 to
  1000 px page width in a harness with the served CSS/JS.  Side fix: the
  field help icons are rebuilt after a save that re-renders the form (they
  came back as plain paragraphs).  Segment name in four catalogues (+ .mo),
  manual STREAMS x4.  `f6e1b91`.
- **Settings → General in eingeklappten Segmenten (2026-10-08, Operator-Go)**
  — Stationsname/-beschreibung bleiben oben; darunter *Station*, *Styling*,
  *Playout*, *Automation* als neue Segmente, *Live Text Info* und *TuneIn
  Settings* starten jetzt ebenfalls eingeklappt (wie *Dangerous Options*).
  Ein Segment mit Prüffehler nach dem Speichern öffnet sich von selbst
  (bisher nur TuneIn).  Vier Segmentnamen in vier Katalogen, Manual
  SETTINGS ×4.  `66bf56e`.
- **Smart Block „Dauer in Zeit" = Sendezeit (2026-10-06, Operator-Go)** —
  nach der ausgelegten Restzeit (siehe Fixed) rutschten die StationIDs der
  Standardstunde noch um 9/18/27 s nach vorn, weil ein 12-min-Block die
  Summe seiner Titel zählte (drei 3-s-Überlappungen verloren).  Jetzt
  wählt `Scheduler::pickDynamicBlock()` Minuten-/Stunden-Blöcke wie
  „verbleibende Zeit"-Blöcke gegen die ausgelegte Länge, Budget = ihr Limit
  (`pickRemainingBlock(…, $asDuration)`, `Block::getListOfFilesUnderLimit(
  $show, $timeOverride)`); „Anzahl Titel"-Blöcke unverändert.  Probe der
  Standardstunde: StationIDs bei 12:00,0 / 24:06,9 / 36:18,8 (jeder Block
  720,0 s auf Sendung), Ende −0,02 s.  Manual LIBRARY ×4, Architektur
  §23.54 Addendum, TEST_PLAN A2.11; BACKLOG-💡 damit erledigt.  `85d6b61`.
- **LAN-Adresse der Studio-Maschine 192.168.1.164 → 192.168.1.64 (2026-10-05, Operator:
  DHCP-Bereich des Netzes)** — betrieblich nur `general.public_url` in
  `libretime.conf` und `<hostname>` in `icecast.xml` (kosmetisch); Datenbank,
  Dienstparameter, Liquidsoap- und Apache-Konfiguration enthielten die Adresse
  nicht mehr (interne Aufrufe seit Stufe 1 über 127.0.0.1).  Kommentare,
  Test-Fixtures, Beispieldateien, Runbooks, Werkzeuge unter `C:\Temp\optd`
  nachgezogen; CHANGELOG/BACKLOG/Architektur behalten die historische Adresse.
  API-Neustart nötig (`ALLOWED_HOSTS` aus `public_url`).
- **Line-In-Capture pusht mit den Icecast-Zugangsdaten aus Settings → Streams
  (2026-10-04, Go-Live Stufe 0)** — `FfmpegLineinCapture` wurde ohne
  Zugangsdaten gebaut und nutzte das fest verdrahtete `source`/`admin`; eine
  Rotation des Icecast-Source-Passworts hätte die Line-In-Mounts stumm
  gemacht.  Neu `_local_icecast_source_credentials()` in `__main__`: Benutzer
  und Passwort des ersten aktiven lokalen Icecast-Ausgangs (bevorzugt Port
  8000) werden dem Scheduler als `linein_icecast_credentials` übergeben;
  ohne lokalen Ausgang bleibt der Modul-Standard.  Tests
  (`test_main_harbor_inputs.py`, 7 passed).  Wirkt nach PLAYOUT-Neustart.
  Dazu Runbook `docs/operator/GO_LIVE_HTTPS.md` (Weg A, Stufen 0–3; Stufe 0
  ausgearbeitet: Secrets-Inventar, Rotation DB/RabbitMQ/Icecast/Harbor,
  Localhost-Bindung PostgreSQL/RabbitMQ/API, Firewall-Aufräumen, Prüfung).  `dc50fac`.
- **Marke, Stufe A: „LibreTime" verschwindet aus allem, was Operatoren sehen
  (2026-10-03, Operator-Go nach Evaluierung)** — Befund: 483 Dateien / 4 962
  Treffer „libretime" im Repo, davon ~70 % kosmetisch, ~25 % Bezeichner mit
  Laufzeitbindung (Paketnamen, `LIBRETIME_*`-Variablen, `libretime.conf`,
  gettext-Domäne), ~5 % tabu (Composer-Paket `libretime/propel1`, Upstream-
  Kopien, Lizenz/Attribution, Upstream-URLs).  Stufe A ersetzt nur die
  kosmetische Klasse: `PRODUCT_NAME`, `SAAS_PRODUCT_BRANDING_NAME`,
  `COMPANY_NAME` („RASTATIME Project") und die Site-URLs (GitHub-Projekt)
  — damit Login-Seite, About-Seite („RASTATIME 0.5 (based on LibreTime
  4.5.0)"), „Powered by", Passwort-Mails, JS-`PRODUCT_NAME`; UI-Strings
  „Public RASTATIME API" (+ Beschreibung, Widget-Hinweise), die fünf
  Versions-Tooltips, Wartungsseite, PDF-Kopf der Playout-History,
  getid3-Logmeldung; der einmalige Willkommens-Dialog ohne LibreTime-Video
  und -Forum, mit Link ins Handbuch; Backend `verbose_name` der sechs
  Django-Apps, API-Titel (`_internal.py`, `schema.yml`), `setup.py`-
  Beschreibungen (Autor bleibt), README-Titel, systemd-Descriptions,
  Standard-Stationsname, fünf Kommentare, die dieses Produkt meinen.
  Kataloge ×4 per Skript (außerhalb Header und `#~`), drei neue msgids.
  Unverändert: alle Bezeichner (Stufe B, 🟡 BACKLOG), alle Herkunfts-/
  Upstream-Erwähnungen in Kommentaren, Handbuch, Architektur, CHANGELOG,
  Tests.  Live geprüft: About, Settings → General, Hilfe-Seite ohne
  „LibreTime" (About nennt die Basis einmal, gewollt); Unit-Tests grün.  `ad12764`.
- **Unit-test tree: Django configured once, 38 pre-existing failures
  triaged (2026-10-02, operator Go for harness option 1)** - the root venv
  carries Django and pytest-django but no `DJANGO_SETTINGS_MODULE`; three
  `tests/unit/api` modules set the dev settings ad hoc inside a test, so
  20 results depended on collection order (19 `ImproperlyConfigured`, plus
  the leaked `soundcard/apps.py` device manager tripping the worker's "no
  manager" test).  `tests/unit/conftest.py` now configures Django at
  collection with the dev settings and skips the `django_db` tests
  explicitly (no migrated SQLite, no test database on the live PostgreSQL
  - they run from `backend/api`).  16 tests asserted old contracts and now
  follow the current state: migration baseline (87 nodes, 62 legacy, 9
  leaves), Settings nav "Local Machine" and the line-in editor in the
  Library, Icecast part of the production stack, API on 8765 (8000 is
  Icecast), `check.php` via `Get-Service`, `backend/worker` gone
  (11ce0cc).  Two strict xfails record that de_DE lacks the Local Machine
  strings (backlog).  Two `install-worker.ps1` comments still named port
  8000.  `tests/unit`: 732 passed, 38 skipped, 2 xfailed (was 38 failed);
  `backend/playout/tests` 776 passed - `b1f70c4`.

- **Settings -> Streams: Stereo Tool explanations as help icons, label on one
  line (2026-10-02, operator request)** - The four Stereo Tool descriptions
  are no longer printed below their fields but shown as help-icon tooltips
  (`$.rtDescriptionTooltips`, the look of the rest of the page): next to the
  checkbox, and right of the label for library, preset and licence key
  (their input sits below the label).  *Output Processing (Stereo Tool)* no
  longer wraps in the 195 px label column - that one label row takes its
  natural width, checkbox and icon stay on the same line.  Checked in a
  harness with the served `styles.css` / `tooltip.js` (icon on the label
  line, all four tooltips carry their text).  Manual STREAMS x4 - `9d27745`.
  Follow-up: the three path/licence label rows take their natural width as
  well - in German, label plus icon needed 192-194 of the 195 px and the
  icon wrapped below the library and licence-key labels on the studio
  screen; checked in the harness for EN/DE/FR/ES at 800 and 1000 px.

- **Kalender: Füllstandsbalken der Sendungen bleibt fest Orange (2026-09-29,
  Operator-Entscheid)** — Der Balken in den Show-Slots des Kalenders folgt
  nicht der Primärfarbe, sondern bleibt `#ff5d1a` wie bisher
  (`#schedule_calendar .ui-progressbar .ui-progressbar-value`).  Live
  verifiziert mit der gespeicherten Primärfarbe `#ffd900`: alle 31
  Balken orange.  Handbuch SETTINGS ×4, Architektur §23.43 — `b368a24`.

- **Widgets folgen der Primärfarbe (2026-09-29, Operator-Entscheid)** — Die
  eigenen Akzente der Widgets — Petrol `#459B8F` in Now Playing,
  Wochenprogramm (inkl. „heute"-Kästchen auf der Startseite), Multi-View,
  Track History, On Air Today, Shows-Listen; Blau `#2b7de9` im Song Request
  — sowie der Petrol-Login-Knopf und die Wochen-Tabs der Radio-Seite lesen
  jetzt `--rt-accent` (Rückfall: Standard-Orange); weißer Text auf vollen
  Akzentflächen nutzt die automatische Textfarbe.  Alle Widget-Views geben
  den Farbblock aus.  Sichtbare Änderung beim Standard: Petrol/Blau werden
  Orange.  Live verifiziert (alle Widget-Routen 200 mit Farbblock,
  Standard- und simulierte Palette); Handbuch SETTINGS ×4, Architektur
  §23.43 — `3697948`.

- **Dashboard: Hand-Cursor über den Spaltenüberschriften (2026-09-29,
  Operator-Wunsch)** — Über den Kopfzellen der Library-, Podcasts- und
  Scheduled-Shows-Tabelle zeigte der Browser den Text-Cursor; sie sortieren
  per Klick und lassen sich ziehen (ColReorder), daher jetzt
  `cursor: pointer` (dashboard.css, gilt auch im Schedule-Tracks-Dialog).
  Live verifiziert — `39be557`.

- **Library: Spalte „Type" zeigt den vollen Namen (2026-09-29,
  Operator-Wunsch)** — Dashboard → Tracks und der Schedule-Tracks-Dialog
  zeigen den Namen des Track-Types („Music", „Jingles", „Shows") statt des
  Codes (`music`, `jngl`, `show`); Spalte von 60 auf 80 px verbreitert, damit
  der Name im Dashboard-Button nicht abgeschnitten wird.  Live verifiziert — `e8ebc6c`.

- **Stream Label: Live-Quelle ohne Metadaten zeigt „Station - Sendung"
  (2026-09-28, Operator-Entscheid)** — Ein DJ, der keine Metadaten sendet,
  ein Webstream ohne eigene Titel und ein Line-In zeigten in den Formaten
  „Artist - Title" und „Show - Artist - Title" bisher nur den Sendungsnamen;
  jetzt in allen drei Formaten „Stationsname - Sendungsname" (bei fehlendem
  Sendungsnamen der Stationsname).  Gilt für Stream und Live Text Info
  gleichermaßen.  Handbuch STREAMS ×4.

- **Dashboard → Tracks: Spaltentitel und Dunkel-Kontrast (2026-09-28,
  Operator-Wunsch)** — Die drei Icon-Spalten der Bibliothek tragen jetzt
  Titel („Preview", „Cover", „Actions"; DE „Vorschau", „Cover",
  „Aktionen"; „Cover" neu in der JS-Übersetzungstabelle und in DE/FR/ES) und
  sind breiter (60/50/60 px) und zentriert.  Das dunkle Vorhör-Icon
  (Lautsprecher, Playlist, Block) war auf den #282828-Zeilen kaum zu sehen
  und wird per CSS-Filter hell dargestellt; die Zeilen-Checkboxen werden mit
  `color-scheme: dark` und dem RASTATIME-Akzent gezeichnet, damit sie in
  jedem Browser auf dem dunklen Grund sichtbar sind.  Im Browser geprüft — `2f6d3d8`.

- **Settings → General und → Streams: Erklärungstexte als Tooltips, DJ-Übergabe
  als eigener Block (2026-09-28, Operator-Wunsch)** — Gemeinsamer Helfer
  `$.rtDescriptionTooltips(root, {where, only})` in `common/tooltip.js`
  wandelt Zend-Beschreibungsabsätze in das Standard-Hilfe-Icon mit rtTooltip
  um (Text bleibt serverseitig übersetzt, HTML-escaped; der Track-Editor nutzt
  ihn jetzt auch).  General: die sieben langen Erklärungen (Track-/Show-
  Crossfade, Traffic-Alert Smart Block, Show-Shift Filler Playlist, Podcast
  Metatags, Podcast Smartblock, Public API) sitzen als Icon rechts neben dem
  Feldtitel; die kurzen Hinweise unter Logo/Favicon bleiben Text.  Streams:
  „Switch Transition Fade" steht in einem eigenen Block „DJ Hand-over" mit
  Einleitungssatz, gestaltet wie Master Source / Show Source, das Icon rechts
  neben dem Eingabefeld.  Neue Strings in EN/DE/FR/ES.  Im DOM nachgemessen:
  alle Icons 14×14 auf der Zeile ihres Labels bzw. Feldes, Tooltip-API
  gebunden, keine Absätze mehr außer Logo/Favicon — `a884207`.

- **Track-Editor: Erklärungstexte als Tooltips (2026-09-28, Operator-Wunsch)** —
  Die Beschreibungen unter „Expiry Date" und „No Fade during Crossover"
  (Zend `description`-Absatz) werden beim Öffnen des Editors in das
  Standard-Hilfe-Icon mit rtTooltip umgewandelt (`_initFileMdEvents` in
  `spl.js`, generisch für jedes Feld mit Beschreibung; Text bleibt
  serverseitig übersetzt, wird HTML-escaped).  Gleiche Optik wie unter
  Settings → Streams.  Im Browser geprüft: zwei Icons 14×14 mit Tooltip-API,
  keine Absätze mehr — `720e479`.  Nachschärfung: das Icon sitzt rechts auf
  der Zeile des Feldes (Eingabefeld lässt 26 px Platz statt 100 % Breite,
  Checkbox und Icon vertikal zentriert), wie bei Settings → Streams →
  Stream Type; nachgemessen im DOM — `07c58ac`.

- **„Exclude from Crossover" → „No Fade during Crossover" (2026-09-27, Operator
  nach der Abnahme)** — Der markierte Titel bleibt im Crossover (Überlappung
  wie eingestellt), wird aber selbst nicht ein- oder ausgeblendet: er behält
  seine volle Lautstärke, während der andere Titel blendet (beide markiert =
  reine Überlappung; an einer überzogenen Sendungsgrenze wird ein markierter
  abgehender Titel geschnitten statt ausgeblendet).  Spalte umbenannt
  (`cc_files.no_fade_crossfade`, Migration 0060), Checkbox, API-Feld,
  FileEvent, Handbuch ×4.  Liquidsoap: zweite Variable `rt_nofade`
  (old/new/both/-), der Playout sendet `<form>/<seite>`; „kein Fade" ist ein
  1-ms-`fade.out` mit unerreichbarer Verzögerung — `fade.out` blendet, sobald
  die Verzögerung erreicht ist ODER der Rest auf die Dauer sinkt, und bleibt
  danach stumm (Bench).  Die Sonderregel „keine Überlappung neben einem
  markierten Titel" im PHP-Scheduler entfällt wieder (Zeilen überlappen
  normal).  Bench mit vier Formen bestanden — `336e86e`.  **Live abgenommen
  2026-09-28 00:22–00:38 (fünfte Probe):** Sweetlove → Jingle `track/new`
  (Jingle sofort voll, Sweetlove blendet aus), Jingle → Bam `track/old`
  (Jingle voll bis zum Ende, Bam blendet ein), Bam → Komm Baby `track/new`;
  Sendungsgrenze und normaler Titelwechsel unverändert korrekt, Icecast
  ohne Fehler.

- **Settings → General: Fade-In/Fade-Out-Felder ausgeblendet, Crossfade-Feld
  umbenannt (2026-09-27, `07e6e1f`)** — „Default Fade In (s)" / „Default Fade Out (s)"
  (LibreTime-Erbe, seit der Liquidsoap-Migration ohne Wirkung — die Werte
  landen nur noch in `cc_schedule.fade_in/fade_out`) werden nicht mehr
  angezeigt; die Preference-Schlüssel bleiben.  „Default Crossfade Duration
  (s)" heißt „Default Track Crossfade Duration (s)".  Die 8-Sekunden-Regel
  („Titel unter 8 s ohne Crossfade") war seit Mai 2026 nicht aktiv (Revert,
  weil `liq_cross_duration=0` kurze Titel stumm schaltete); der Rest
  (Konstante, Kommentar) ist entfernt, Ersatz ist das Titel-Attribut.  Die
  Umgebungsvariable `RASTATIME_LIQUIDSOAP_CROSSFADE_FADE_SECONDS` ist
  außer Dienst (Warnung, wenn gesetzt).  Bus-Übergänge haben nur noch eine
  Form (neu sofort voll, alt blendet darunter aus, Dauer = Show-Wert; 0 =
  50-ms-Schnitt).

- **Player-Cover per Checkbox, Track History ohne Cover (2026-09-18,
  Operator-Nachschärfung zu W4.1, `eea2038`)** — Settings → Widgets → Player hat
  jetzt die gespeicherte Checkbox „Show cover artwork" (Preference
  `widget_player_show_art`, ab Werk an).  Sie bestimmt den Standard
  jeder Player-Einbettung ohne `art`-Parameter, also auch die Leiste
  der Stations-Homepage; ein ausdrückliches `?art=on|off` gewinnt.  Die
  Track History zeigt keine Cover mehr (Operator: nicht benötigt) —
  Zelle, Datenfelder, SQL-Spalten und CSS wieder entfernt; der
  Parameter-Fix für `exclude_short`/`min_seconds` bleibt.  Nebenbei
  einen falschen Code-Kommentar im Player korrigiert: Ausgeblendete
  Cover (display:none) lassen den Text nachrücken, das Layout springt
  also bei Titeln ohne Bild — es gibt bewusst keinen Platzhalter.
  Handbuch WIDGETS EN/DE/FR/ES.

- **Stream-Player-Widget v2 — das letzte Upstream-Widget im Wellen-Stil
  neu gebaut (2026-09-18, Punkt 12, Operator-Go Option A, `4178007`)** — Der 2015er
  jQuery-1.10.2/JSONP-Player ist ersetzt: selbstenthaltenes Vanilla-
  iframe wie alle Wellen-Widgets.  Metadaten über den Widget-Endpoint
  /embed/now-playing-data (kein JSONP, kein Public-API-Gate mehr — auch
  die Settings-Seite gated nicht mehr), Stream-Wahl clientseitig per
  Audio.canPlayType (Mobile-Streams zuerst auf kleinen Schirmen) mit
  Fehler-Fallback auf den nächsten Stream, localhost-Icecast-Host wird
  für entfernte Hörer auf den Seiten-Host umgeschrieben, Play/Stop
  trennt beim Stopp die Verbindung (kein stiller Hörer-Slot), neuer
  Lautstärkeregler (localStorage), Layouts card (Standard) + bar
  (Seitenfuß; Legacy-`style=premium` mappt darauf, die Radio-Page-
  Einbettung läuft unverändert), `?theme=auto|dark|light`, kein
  LibreTime-Branding.  Settings → Widgets → Player im Wellen-Stil
  (Vorschau + Embed-Codes, kein Formular).  Raus: playerhtml5.js,
  player.js, jquery-1.10.2 (letztes jQuery im öffentlichen Bereich),
  player.css, premium_player.css, player-form.css, Form_Player.
  Dabei entdeckt + entfernt: die Radio-Page griff per
  `$("#player_iframe").load(...)` in den Player-iframe (in jQuery 3
  entferntes .load(fn) — seit dem Migrate-Aus vom 17.09. fatal für den
  Block) und injizierte Tab-Knöpfe in die alte bottom_bar; Block
  gestrichen (jPlayer-Teil tot, RSS-Tab auf dieser Station aus).
  Falls der Stations-Podcast je öffentlich wird: Podcast-Tab braucht
  dann einen SEITEN-Link statt In-Player-Knopf.  Handbuch WIDGETS
  (Tabellenzeile + eigener Abschnitt) EN/DE/FR/ES.  Live verifiziert:
  card + bar rendern themenkorrekt ohne Konsolen-Fehler, Radio-Page
  sauber; Hör-Abnahme durch den Operator offen (Chrome lädt in nie
  sichtbaren Automations-Hintergrund-Tabs keinerlei Medien — auch die
  native Player-Seite nicht; kein Player-Defekt).

- **Line-In-Dialog: Enabled-Schalter entfernt (2026-09-17, Operator-
  Nachschärfung zur Konsolidierung, `d21cc94`)** — „Wenn es einen Line-Input gibt,
  darf man ihn auch verwenden."  Checkbox samt Beschreibung raus
  (Dialog, spl.js, Modell-Getter); Neuanlagen pinnen enabled=true,
  Updates lassen das Feld unangetastet (DB-Spalte bleibt — API/Playout-
  Vertrag; alle 6 Bestandszeilen stehen auf true).  Im Handbuch starben
  dabei auch die „Disable"-Abschnitte, die eine nie existierende
  Kontextmenü-Aktion beschrieben (Doku-Drift), EN/DE/FR/ES.

- **Line-In komplett im Library-Dialog — die Local-Machine-Sektion ist weg
  (2026-09-17, Operator-Go, `e836c26`)** — Es gab EINE Datenhaltung, aber zwei
  Editoren: schlanker Dialog unter Line Inputs (Name, Gerät) und voller
  Editor unter Settings → Local Machine (zusätzlich Kanalwahl, Aktiv).
  Jetzt ist der Library-Dialog der eine vollständige Editor: Kanal-Picker
  (eine Option je Stereo-Paar des Geräts, dann jeder Mono-Kanal; alte
  freie Mappings bleiben als Custom-Eintrag wählbar) und Aktiv-Schalter
  wandern hinein, jede Speicherung überträgt beide Felder.  Die Sektion
  „Line-In Sources" samt `_sources.phtml` und `linein.js` ist entfernt;
  `/linein` leitet auf das Dashboard.  Historie: eigenständige Seite
  (05/2026) → Sektion in Local Machine (08/2026, weil unauffindbar) →
  konsolidiert (09/2026).  Bewusste Rechte-Folge: Wer Line Inputs
  verwalten darf, wählt jetzt auch Kanäle/Aktiv (vorher Admin-Seite) —
  auf dieser Ein-Personen-Instanz gewollt, siehe Backlog-Item
  „Benutzergruppen-Audit".  Handbuch LINE_IN + LOCAL_MACHINE EN/DE/FR/ES.
  Live verifiziert: Sektion weg, Dialog trägt Kanäle/Aktiv, Redirect
  greift, keine Konsolen-Fehler.  PHP/JS live (kein OpCache).

- **Medienbibliothek ohne owner-id-Ebene, alle Pfade relativ zur
  Speicherwurzel (2026-09-16, Stufe 1 von Arbeitsreihenfolge Punkt 7,
  Operator-Go, `6059dc4`)** — Vorbereitung für den wählbaren Speicherort (Settings →
  Local Machine, Stufe 2): `imported/<owner-id>/…` wird `imported/…`.  Die
  owner-id-Ebene entstand an fünf Stellen, nicht nur im Upload:
  `MediaService.php` (Import-Ziel), `CcFiles.php` (Cover unter
  `artwork/`), `ShowImageController.php` (Show-Bilder, zweimal),
  `PreferenceController.php` (Auto-DJ-Logo) und `podcasts/download.py`
  (Podcast-Episoden; jetzt `imported/…` ohne führenden Schrägstrich wie der
  Analyzer).  Show-Bilder und das Auto-DJ-Logo wurden bisher **absolut**
  gespeichert (`C:/rastatime/media/imported/2/…`) und hätten jeden
  Wurzelwechsel gebrochen; neu speichert PHP sie relativ
  (`Application_Common_Storage::toRelative`) und löst sie beim Lesen auf
  (`toAbsolute`: Show-Logo-Endpunkt, Vorschau im Show-Formular, Vorschau im
  Auto-DJ-Dialog; alte absolute Werte bleiben lesbar).  Einmalige Migration:
  Django-Befehl `storage_flatten` (Trockenlauf; `--apply` verschiebt die
  Einträge von `imported/<id>/` eine Ebene hoch und schreibt
  `cc_files.filepath`/`artwork`, `cc_show.image_path` und
  `cc_pref.auto_dj_logo_path` in einer Transaktion um; Fehler → Zeilen
  zurückgerollt, Einträge zurückgeschoben; nur bekannte owner-ids werden
  entfernt, ein rein numerischer Interpreten-Ordner bleibt).  Trockenlauf in
  Produktion: 80 Einträge, 343 + 216 + 29 + 1 Zeilen, alle 343 Datei-Pfade
  vorher und nachher auflösbar.  Tests `test_storage_flatten.py` (17),
  Podcast-Tests angepasst.  MIGRATION.md §4.4/§4.5 auf den Befehl
  umgestellt, ARCHITECTURE 0.33 (§23.32).  Ausgeführt in Produktion am
  2026-09-16 09:10 (Operator, nach DB-Dump): 80 Einträge, 343 + 216 + 29 + 1
  Zeilen, 343/343 Pfade auflösbar; Show-Logo, Cover und Downloads danach
  live geprüft.

### Fixed

- **Bibliothek: „Add to current smart block" bei dynamischem Block
  ausgegraut (2026-10-21)** — Mit offenem dynamischem Smart Block war der
  Knopf bei Auswahl aktiv, obwohl der Server das Hinzufügen ablehnt
  (`BlockDynamicException`) und das Kontextmenü kein „Add to Smart Block"
  anbietet.  `checkAddButton` sperrt ihn jetzt; beim Umschalten
  statisch/dynamisch rechnet der Editor ihn neu.  Live: „Test Smart Block"
  (dynamisch) offen, Track ausgewählt → grau, „Scheduled Shows" → aktiv;
  Track-Menü ohne „Add to Smart Block".  Positiver Fall mit Operator-Go
  geprüft (die Bibliothek hat keinen statischen Block): Test-Block „RT-Test
  statisch (löschen)" angelegt → Track-Menü „Add to Smart Block", Knopf mit
  Auswahl aktiv, Webstream/Line-In/Block/Playlist ohne „Add"; „My Buddy"
  über das Menü hinzugefügt (in der DB angekommen), Block danach gelöscht
  (Inhalt, Kriterien weg; Track-Merkmal `is_playlist` stimmig).  Commit `9a7e509`.

- **Bibliothek: Hinzufügen zur offenen Playlist über Menü und Knopf
  (2026-10-21, Operator-Go)** — Mit einem Playlist- oder Smart-Block-Tab
  im Dashboard fehlte im Kontextmenü „Add to Playlist / Smart Block" (es
  hing wie „Edit..." an `screen == 'playlist'`), und der Knopf hieß weiter
  „Add to current show" (`checkAddButton` fragte, ob die Sendungstabelle
  existiert statt sichtbar ist; beim Tab-Wechsel wurde er nicht neu
  beschriftet).  Jetzt: ein aktiver Playlist-/Block-Tab zählt als
  Playlist-Ansicht (`library.js`), der Knopf heißt „Add to current playlist
  / smart block" und folgt jedem Tab-Wechsel (`tabs.js switchTo`); Line-Ins
  bekommen „Add to Playlist" ebenfalls; die Ausnahme für dynamische Blöcke
  prüft nur noch den aktiven Tab.  Der Klick fügte schon vorher in die
  Playlist ein, nur die Anzeige fehlte.  Live geprüft (nichts hinzugefügt):
  Menüs von Track/Block/Webstream/Line-In, Knopf mit und ohne Auswahl,
  Wechsel und Schließen des Tabs.  Manual LIBRARY ×4.  Commit `4fd1555`.

- **Bibliothek: „Edit..." im Kontextmenü von Playlists, Smart Blocks und
  Webstreams (2026-10-21, Operator-Meldung)** — Das Menü bot es nur auf
  LibreTimes alter Playlist-Builder-Seite (`screen == 'playlist'`); die
  Dashboard-Zeilen melden `timeline`, also fehlte es dort, obwohl der
  Edit-Knopf der Werkzeugleiste dasselbe öffnet.  `LibraryController::
  contextMenuAction` bietet „Edit..." jetzt auf jeder Ansicht an (Rechte
  wie bisher: Admin/PM oder Ersteller); die alte Ausnahme „nicht die offene
  Playlist" verglich Zahl mit Text und griff nie.  Live: Menü von
  Playlist / Smart Block / Webstream mit „Edit...", Klick öffnet den Editor.  Commit `50b668b`.

- **REST ohne Anmeldung: 401 statt 500 (2026-10-21, Operator-Go)** — Jede
  Adresse unter `/rest/*` antwortete ohne Sitzung und API-Key mit einer
  HTML-500-Seite und zwei ERR-Zeilen samt Stacktrace: das ACL-Plugin wirft
  `Zend_Controller_Exception('Incorrect API key', 401)`, der
  `ErrorController` machte aus jeder solchen Ausnahme einen 500.  Jetzt
  wird Code 401 als 401 beantwortet (Text „ERROR: Incorrect API key.") und
  403 als 403 (`CORSHelper` bei fremder Origin, vorher ebenfalls 500), mit
  einer INFO-Zeile „Access refused (…)" (Pfad ohne Query-String).  Mit
  API-Key (Playout) und mit Sitzung unverändert 200.  BACKLOG-Eintrag
  erledigt.  Commit `31f4f4d`.

- **Line-In stumm: frische `input.http`-Quelle je Slot (2026-10-21,
  Abnahme-Befund des Operators)** — die wiederverwendete Quelle
  `linein_http` verband sich nach einem Stopp beim zweiten Start nicht
  mehr mit dem Mount `/linein-capture`; der Switch fiel für den ganzen
  Slot auf `silence_fallback` (2026-10-20 21:12 und 2026-10-21 08:42, der
  Feeder streamte dabei korrekt 10 min mit 192 kbit/s).  Dieselbe
  Windows-Build-Schwäche wie bei den Webstreams (Plan A, 2026-09-08):
  jetzt `source.dynamic`-Arm `linein_http` mit einem frischen
  `input.http(id="linein_http_in_#{n}")` pro `linein_http.start`,
  Zombie-Reaper im Webstream-Wächter-Takt, Telnet-Vertrag
  `linein_http.start/.stop` unverändert (+ `.status`).  Rendering per
  `liquidsoap --check` geprüft, 100 Konfigurationstests.  Wirksam nach
  PLAYOUT-Neustart (rendert rastatime.liq neu, Liquidsoap folgt im
  nächsten ruhigen Moment).  Die Aufnahmen der Testsendungen vom
  20./21.10. bleiben in der Mitte stumm.  Architektur §23.68.
  Commit 685dc17.
- **Zeitumstellung: „Edit Show" zeigte End Time 04:00 für eine 05:00-Dauer
  (2026-10-20, Operator-Meldung)** — `CcShowDays::getLocalEndDateAndTime`
  addierte die Dauer als verstrichene Zeit auf das erste Sendedatum (über
  die Umstellungsnacht: 00:00 + 5 h = 04:00 MEZ) und das Formular zeigt für
  alle Folgen dieselbe Vorlage.  Jetzt `wallClockEnd` wie bei den
  Instanzen → 05:00.  Die Instanzen selbst waren korrekt.  Dazu Hinweis in
  LOCAL_MACHINE §3 ×4: die Eingabegeräte-Liste liegt nicht mehr auf der
  Seite, das Gerät wird im Line-In-Eintrag gewählt.  Commit f01203f.
- **Zeitumstellung: Sendungsdauer im Formular als Wanduhr-Differenz (2026-10-19,
  Operator-Meldung mit Screenshots)** — `ShowFormService::calculateDuration`
  bildete die Differenz in der Sendungs-Zeitzone, also in echten Stunden:
  eine Sendung 00:00–05:00 in der Nacht auf den 25.10. bekam „06h 00m", das
  wurde als `cc_show_days.duration` gespeichert und jede spätere Instanz
  endete per `wallClockEnd(start, 06:00)` um 06:00 (die erste sogar nach
  7 echten Stunden).  Jetzt Differenz auf einer Uhr ohne Zeitumstellung
  (UTC-Konstruktion): 00:00–05:00 = 05h 00m, 22:00–06:00 = 08h 00m, auch im
  Frühjahr.  Probe `C:/Temp/optd/dur_probe.php`.  Bereits angelegte
  Sendungen über die Umstellungsnacht (z. B. „Electronic Evening"
  Show 1239, Dauer 06:00) müssen neu angelegt werden.  Commit 476a6d0.
- **Kalender: Wochentag-Vorauswahl und Breite nach „Edit Show" (2026-10-19,
  Operator-Meldung)** — (1) Beim Einschalten von „Repeats" war immer der
  heutige Wochentag angehakt statt des Tags der Sendung: das Skript las
  `attr("value")` des Startdatums (das server-gerenderte Attribut bleibt auf
  „heute"), der Klick auf einen Kalendertag oder der Datumswähler ändert nur
  die Eigenschaft → jetzt `.val()` (add-show.js).  (2) Nach dem Schließen des
  Formulars blieb der Kalender schmal: `windowResize()` setzte bei
  FullCalendar 6 nur die Höhe; FC6 misst die Breite sonst nur beim
  Fenster-Resize → zusätzlich `updateSize()` (full-calendar-functions.js).
  Commit e3d9aa7.

- **Import/Export: Sendungs-Import brach nach 120 s ab (2026-10-18)** —
  Vorschau und Import liefen als je ein Request über alle Zeilen; bei 373
  Sendungen (Überschneidungsprüfung je Instanz ≈ 0,5 s pro Zeile) schnitt
  mod_fcgid den Request nach `FcgidIOTimeout` 120 s ab (HTTP 500,
  „read timeout from pipe"), während PHP weiter Sendungen anlegte: 273
  von 373 angelegt, der Rest ohne Rückmeldung.  Jetzt liefert der Upload
  die Zeilen sofort als „wird geprüft", die Seite prüft sie in
  Zehnergruppen (`validateRows`, Status der bereits geprüften Namen in
  `state.json` des Staging-Ordners) und importiert in Zehnergruppen
  (`import(..., finish, onlySelected)`, Staging-Ordner erst mit der letzten
  Gruppe weg); Fortschritt in der Statuszeile, Import-Knopf erst nach der
  Prüfung.  CLI-Probe (`importexport_test.php`) unverändert
  (Einzel-Request).  Manual IMPORT_EXPORT ×4.  Commit 9d9125c.
- **„Repeat of show“: Quellsendung der nächsten zwei Stunden fehlte in der Liste (2026-10-18)** —
  `StoredFile::teaserShows` verglich die UTC-Instanzzeiten mit einem
  nackten NOW() (Sitzungszone Europe/Berlin) und blendete so jede in den
  nächsten zwei Stunden endende Sendung aus, auch in der Teaser-Liste;
  jetzt `NOW() AT TIME ZONE 'UTC'`. Die Quellenliste hat eine eigene
  Abfrage: bevorstehend oder Instanz in den letzten 60 Tagen (eine Quelle
  hat meist schon gesendet), Label mit nächstem bzw. letztem Start, ohne
  die bearbeitete Sendung. Commits `737f347`, `0b8838b`.

- **Dashboard-Suchzeile: zweites „×" entfernt (2026-10-18)** — der
  browsereigene Löschen-Knopf von `<input type="search">` erschien
  links neben dem Zähler als zweites „×"; per CSS ausgeblendet, unser
  „×" rechts bleibt. Commit `00cc542`.

- **Dashboard-Suchzeile: Zähler nennt die gewählte Art und steht rechts (2026-10-18)** —
  „0 of 32 tracks" stand auch bei Smart Blocks, Playlists, Webstreams,
  Line-Eingängen und Podcasts; jetzt „0 of 32 smart blocks" usw.
  (je Medientyp ein übersetzbarer Text, EN/DE/FR/ES). Zähler und „×"
  sitzen wieder rechts im Suchfeld, links neben dem Pfeil der
  erweiterten Suche. Nebenbefund: Zähler und „×" wurden auch in die
  Suchbox der Podcast-Tabelle kopiert (gleicher Container) — die
  Podcast-Tabelle zeigt jetzt ihren eigenen Text „X of N podcasts".
  Übersetzungen greifen nach Apache-Neustart. Commit `fe6eef4`.

- **Bibliothek: Seitenlänge „Alle" sprengte den PHP-Speicher (2026-10-16)**
  — `contents-feed` baute mit 21.700 Titeln Zeilen, Escaped-Kopie und
  JSON (71 MB) auf 592 MB auf, php.ini erlaubt 256 MB: „Allowed memory
  size exhausted", Lade-Icon drehte endlos (Abnahme 14:40, gespeicherte
  Tabellen-Einstellung length −1).  Nur diese Action hebt das Limit auf
  1536 MB, wenn mehr als 500 Zeilen angefordert werden.  Nicht durch die
  Teaser-Änderung verursacht.  Probe `C:/Temp/optd/library_mem_probe.php`.
  Commit 815bfd9.  Der Browser rendert 21.700 Zeilen trotzdem nicht
  (Icon dreht weiter): „Alle" aus dem Längenmenü entfernt, 2000 ist das
  Maximum, gespeicherte −1 wird beim Laden zu 100 (cc_pref des Operators
  zurückgesetzt).  Commit 1ca6205.
- **Sendungen über die Zeitumstellung enden zur Wanduhrzeit (2026-10-16)**
  — `ShowService::createUTCStartEndDateTime` addierte die Dauer als
  verstrichene Stunden (PHP ≥ 8.1): eine Sendung 22:00–06:00 endete in der
  Herbstnacht um 05:00 Ortszeit (eine Stunde Lücke bis zur nächsten
  Sendung) und in der Frühlingsnacht um 07:00 (eine Stunde Überlappung
  mit der nächsten Sendung).  Neu `ShowService::wallClockEnd`: Dauer auf
  einer Uhr ohne Sommerzeitregel addiert und in der Sendungs-Zeitzone
  zurückgelesen → Ende 06:00 Ortszeit in beiden Nächten (9 bzw. 7 reale
  Stunden); Sonderfälle der Umstellungsstunde (nicht existierende
  Endzeit → +1 h, kollabierte Sendung → verstrichene Dauer, doppelte
  Endzeit → erstes Vorkommen).  Betrifft Wiederholungen, Einzelsendungen
  und Rebroadcasts beim Anlegen/Nachfüllen; bestehende Instanzen bleiben
  (keine kreuzt derzeit eine Umstellung).  Probe
  `C:/Temp/optd/dst_wallclock_probe.php` (10 Fälle), Manual CALENDAR ×4
  FAQ, Architektur §23.62.  Commit 91268ab.
- **Zurückgenommen: leere Titel-/Interpret-Schlüssel im versteckten
  Metadaten-Paket (2026-10-15, 83f2f05)** — Probe 23:44:09: der Jingle
  zeigte zwar „RASTATIME - Untitled Show", danach erreichte aber kein
  Paket mehr den Icecast-Ausgang (Musik 23:44:14, Jingle 23:47:59, Musik
  23:48:34; `output.icecast.metadata` blieb beim Jingle-Paket, Stream-Titel
  hing).  Paket wieder ohne Schlüssel (Jingle behält den Vortitel, alle
  weiteren Titel normal).  OFFEN: Ursache auf dem Replikat klären
  (Verdacht: `metadata.map`/`cross` mit leeren Feldern), dann erneut.  Commit 0fa56e0.
- **Stream-Metadaten „nicht weitergeben" ließ den Vortitel stehen
  (2026-10-15)** — das Paket ohne Titel/Interpret konnte vom Bus-Rewrite
  (`metadata.map update=true, insert_missing=false`) nicht umgeschrieben
  werden, weil der Schlüssel `title` fehlte; Probe 15:51:54 zeigte den
  Vortitel.  Das Playout schickt Titel und Interpret jetzt als leere
  Schlüssel mit (`_track_metadata`).  Wirksam nach PLAYOUT-Neustart.  Commit 83f2f05.
- **Überlappungsprüfung kannte die Monatswahl nicht (2026-10-15)** — die
  Prüfung beim Anlegen/Bearbeiten wanderte bei monatlicher Wiederholung
  durch jeden Monat und stieß in abgewählten Monaten auf fremde Sendungen
  („Cannot schedule overlapping shows" für eine Sendung in den
  Lückenmonaten).  `AddShowWhen` überspringt Termine in abgewählten
  Monaten (Ortszeit der Sendung), auch den ersten.  Commit df73e9b.
- **Monatswahl kam nicht an (2026-10-15)** — der Schedule-Controller baut
  die Formulardaten aus der flachen serializeArray-Liste nach und holt nur
  die Wochentage als eigenen Parameter; die Monats-Häkschen kollabierten
  zum letzten Wert, die Maske blieb 4095 (Operator: Testsendung in jedem
  Monat).  JS schickt `months` wie `days`, Controller nimmt sie in
  add-show, edit-show und save-show-template; Vorlagen speichern und
  füllen die Monate; Import/Export: neue Spalte `months`
  (Jan,Feb,… oder 1..12, leer = alle), Export schreibt sie bei
  monatlichen Typen; Häkchen in Vierer-Reihen (add-show.css).  Manual
  IMPORT_EXPORT ×4.  Commit 53a4d74.
- **Smart blocks: `deleteAllFilesFromBlock` no longer commits a caller's
  transaction (2026-10-14, operator request 2026-10-14)** - like its
  playlist twin (20c7755) the method ended with a bare `commit()` without
  `beginTransaction()`; it now opens its own balanced transaction.  Only
  the editor calls it ("Empty", "Generate" of static blocks), outside any
  transaction, so nothing changes there; inside a transaction it no
  longer commits early (static block probe: old method 0 of 5 items after
  the caller's rollback, new one 5 of 5).  Every method of `Block.php`
  and `Playlist.php` now pairs `beginTransaction()` with `commit()`.
  Commit: 159bd7a.

- **Smart block query: a field used in several rows with "+" alternatives
  selected the wrong tracks; Import/Export replaces playlists all or
  nothing (2026-10-14, operator Go 2026-10-14)** -
  `Block::getListofFilesMeetCriteria` fed every rule straight into
  `$qry->addAnd()/addOr()`, which Propel attaches to the field's existing
  criterion, so a later row with alternatives nested to the left:
  ((A or B) and C) or D instead of (A or B) and (C or D) - in the editor
  as well as for imported blocks.  The query now builds one bracketed
  chain per field (one criterion per row, its "+" rows ORed inside, the
  rows ANDed).  Before/after over all 32 blocks on the station: identical
  tracks (count and file-id hash), i.e. no block on air changes; seven
  pattern blocks now match their SQL expectation (four were wrong before,
  e.g. 180 instead of 3 tracks).  Import/Export *replace* of a playlist
  emptied it before refilling it, and `Playlist::deleteAllFilesFromPlaylist`
  ended with a bare `commit()` that would have committed any surrounding
  transaction early: the method now opens its own (balanced) transaction,
  and playlist and smart block rows run through a shared
  `ImportExportType::atomically()` that rolls back to its starting depth
  (also after a PHP Error) and clears the Propel instance pools of the
  rolled-back row.  Manual IMPORT_EXPORT (groups, playlist replace) in
  EN/DE/FR/ES.  Commit: 20c7755.

- **Import folder destroyed `.oga` files - a failed hand-over now moves the
  file to `_failed` instead of deleting it (2026-10-14, operator decision
  2026-10-14)** - the import-folder and FTP scans accepted `.oga`, but
  `CcFiles::createAndImport` refused it ("Bad file extension.") and the
  scan then deleted the refused source: a refusal that was our fault cost
  the operator's file.  Two changes.  (1) **One extension list**,
  `FileDataHelper::getUploadAudioExtensions()` (`ogg, mp3, aac, m4a, mp4,
  flac, wav, mp2, mp1, au, opus, oga`), used by the upload dialog,
  `createAndImport`, the import-folder scan and the FTP scan
  (`LocalImportScanTask::AUDIO_EXTENSIONS` removed).  The upload dialog now
  accepts `.oga`; the scans now also pick up `.mp4`, `.mp2`, `.mp1` and
  `.au`, which uploads already accepted.  (2) **Quarantine instead of
  delete:** a file whose hand-over fails is moved to
  `<import folder>/_failed/<same relative path>` (" (2)", " (3)" ... when
  the name is taken); nothing is deleted, and when even the move fails the
  file stays where it is and is tried again on the next scan.  The scan
  never enters `_failed` (so the empty-subfolder clean-up never touches
  it), the FTP fetch skips a remote `_failed` entry, the status line and
  **Scan Now** say how many files were moved to `_failed`, the Import
  Folder tooltip and the "not writable" message describe the move.  One
  more delete path closed: when the move into `organize/` failed,
  `StoredFile::moveFileToStor` deleted the source - for the import folder
  that is the operator's file (`createAndImport` now passes
  `$fromImportFolder` through, the file stays and is quarantined; an
  upload's temporary copy is still removed).  Also
  fixed: a raw `.aac` with an ID3v2 header failed the import (mutagen
  "can't sync to MPEG frame"); it is now read via ffprobe and repacked to
  `.m4a` (see Added, import format normalization).  Helper check 69/69
  (`check_helpers.php`, scratch) plus 10/10 for the review fixes
  (`check_fixes.php`: a failed move keeps the import-folder file, encoder
  cut on a character boundary), `php -l` on the 10 changed files, layout
  measured EN/DE/FR/ES at 700/900/1200 px.  Commit: 1e38ae8.
- **Import/Export: smart block rules - group semantics, relative and
  absolute dates, no half-written blocks (2026-10-14, operator Go
  2026-10-14: format A, no offset, doc corrections included)** -
  `blocks.json` described the rules inverted ("same group AND, groups
  OR").  The query ORs rules of the same field within one group (the
  editor's "+" rows) and ANDs everything else, so the README, the
  template example (it selected nothing) and the manual now say so,
  including the limit that a field used in several groups should carry
  alternatives only in its first group (Propel nests the rest as
  ((A or B) and C) or D - deferred, BACKLOG).  Relative dates
  (before/after/between on Uploaded/Last Modified/Last Played) were
  imported without their unit: the row failed with "Undefined variable
  $datetimeunit" and left a block without rules (= the whole library);
  with *replace* the existing block's rules were deleted.  They now
  travel as `value` + `unit` (`extra_unit` for between), the stored and
  previously exported "7 day ago" form is still read; absolute dates are
  exported in the user timezone instead of UTC (a round trip shifted them
  by the UTC offset); the preview runs the editor's rule checks (modifier
  fits the criterion, empty value, second value, number + unit, dates,
  durations, numbers, length); each block is written in one transaction.
  No live block used date rules.  Manual IMPORT_EXPORT, LIBRARY (criteria
  row) and AUTOLOADING_PLAYLISTS (FAQ: two selections = two smart blocks)
  in EN/DE/FR/ES; 8 new messages in DE/FR/ES; stale "Section 23.52" in
  the Import/Export sources corrected to 23.56.  Commit: f8373d5.

- **Track starts 1.7 s late: the schedule refresh armed its timers after a
  2 s library walk (2026-10-10)** - the 11:15 test show aired +1.9 s on
  every track.  The new refresh phase log showed the cause: the storage-
  location endpoint counts the library (198,481 files since the bulk
  import) on each call, its 60 s cache was shorter than the 120 s refresh,
  and the start timers were armed against a clock reference taken before
  that call (0.1 s late until 10-08, 0.4 s on the import day, 1.7 s today).
  Playout: the clock reference is taken right before the arming loop, so
  housekeeping can never shift a start again.  API: `library_size()` serves
  the cached value and recounts in the background after 900 s; the payload
  carries `library_size_age_seconds`.  Commit: 2409d37.

- **Filteranzeige im Suchfeld (2026-10-09, Nachtrag zu d1e953d)** — auf
  dem Dashboard spannt das Suchfeld die ganze Zeile, und DataTables 1.13
  rendert es als `input[type=search]`: alle `[type=text]`-Selektoren der
  Anzeige griffen nicht, „×" und Zähler fielen unter die Zeile (Screenshot
  des Operators).  Jetzt sitzen beide links IM Suchfeld hinter der Lupe,
  der Suchtext beginnt dahinter (padding-left); dunkle Schrift gegen die
  Regel `#library_content span`; aktiv nur bei gesetztem Suchtext oder
  erweitertem Feld, nicht bei bloßer Zähldifferenz.  Harness-geprüft.  Commit 1ebf1fb.
- **Filteranzeige: linksbündig und zentriert (2026-10-09, Nachtrag zu
  29fc098)** — „×" und „X of N tracks" saßen rechts im Pfeil-Knopf und
  nicht auf Höhe des Suchfelds; sie folgen jetzt direkt auf das Suchfeld,
  vertikal auf dessen Mitte (`placeFilterIndicator`, misst die Box des
  Inputs, folgt bei Fenstergröße).  Harness: Input, × und Zähler alle auf
  Mitte 20 px.  Commit d1e953d.
- **Recent Uploads: Fuß als Flex-Zeile (2026-10-09)** — Längenmenü links,
  Pager rechtsbündig, beide vertikal zentriert (Operator: Pager rechts,
  „Show 25 entries" saß zu tief).  Commits 38131aa, 44c788a.
- **Recent Uploads: Info-Zeile weg, Pager neben dem Längenmenü (2026-10-09,
  Nachtrag zu 86ba100)** — „Showing 1 to 25 of …" war auf dem dunklen Fuß
  unlesbar und ist auf Operator-Wunsch entfernt (`bInfo: false`); die
  Seitennavigation stand am rechten Rand der breiten Fläche und war nicht
  zu sehen, sie sitzt jetzt links direkt neben „Show N entries" mit
  explizit gesetzten Farben.  Commit c7f5f74.
- **Recent Uploads: Fuß war da, aber unsichtbar (2026-10-09, Nachtrag zu
  75b55e9)** — die Upload-Seite legt die Tabelle absolut aus und hält unten
  einen 37-px-Streifen für den alten `.fg-toolbar`-Fuß frei; der neue
  `dataTables_footer` lag im normalen Fluss oben unter der Tabelle.  Jetzt
  absolut in diesem Streifen; dazu die Info-Zeile („Showing 1 to 25 of …")
  freigeschaltet, die dashboard.css unter 1700 px Breite für die engen
  Dashboard-Panes versteckt.  Harness mit echter Seitenstruktur: Fuß
  454–491 px im Wrapper bis 492, Info-Zeile trifft elementFromPoint.  Commit 86ba100.
- **Upload → Recent Uploads ohne Blättern (2026-10-09)** — DataTables 1.13
  baut den reservierten `F`-Slot des alten sDom nicht, damit fehlten
  Längenmenü, Info-Zeile und Seitennavigation; die Liste zeigte stumm die
  ersten 10 Zeilen.  Footer als `dataTables_footer`-Div (wie Playout
  History), 25 je Seite, Menü 10/25/50/100/500; `plupload.js`,
  `styles.css`.  Harness-geprüft (Info-Zeile, 5 Optionen, Pager).  Commit 75b55e9.
- **„Import failed" ohne Namen unter Recent Uploads (2026-10-09)** — die 21
  Dateien, die die Legacy-Übergabe am Vormittag abwies, hinterließen Zeilen
  ohne Namen und ohne Zeitstempel (`createAndImport` markiert nur FAILED);
  dazu vier hängengebliebene Test-Uploads vom 2026-05-20.  Alle 25 Zeilen
  samt der vier `organize/`-Reste entfernt (die 21 Titel sind längst
  regulär importiert).  Künftig behält eine abgewiesene Zeile Dateinamen
  und Zeit, damit Recent Uploads sagt, was wann scheiterte.  Commit 55502ae.
- **Massenbearbeitung: „Fill at least one field" bei 1.000 Tracks
  (2026-10-09)** — die IDs gingen als `ids[]` (1.000 Eingabevariablen) plus
  die Feldpaare an PHP, dessen `max_input_vars = 1000` den Rest verwarf; der
  Server sah kein Feld.  IDs jetzt als Komma-String, Felder als JSON-String
  (je eine Variable), Controller nimmt beide Formen.  Laufzeit gemessen:
  ~0,5 ms je Track-Update, 1.000 Tracks in wenigen Sekunden (FcgidIOTimeout
  120 s, max_execution_time 300 s).  Commit f0e8bd3.
- **Dashboard: Such-Dropdown unter den Spaltenköpfen (2026-10-09)** — die
  `.panel-header` (z-index 1) bildete den Stacking-Context des
  Advanced-Search-Dropdowns, die klebrigen Spaltenköpfe (z-index 2) malten
  darüber; `.panel-header` jetzt z-index 3 (`dashboard.css`), in der
  Harness nachgemessen (elementFromPoint trifft das Dropdown).  Commit 0c7d429.
- **Import-Ordner, zweite Runde (2026-10-09, nach dem ANALYZER-Neustart)** —
  (5) Windows streicht Punkt/Leerzeichen am Ende eines Ordnernamens beim
  Anlegen stillschweigend („M.I.A." → `M.I.A`, „DJ T." → `DJ T`), der
  Analyzer meldete aber den beabsichtigten Pfad: 25 Zeilen zeigten auf
  nicht existierende Dateien — per Audit auf den echten Pfad gesetzt
  (`safe_component()` verhindert das künftig).  (6) Metadaten, deren
  letztes Zeichen auf das Byte 0xA0 endet („†", „à"), wurden vom
  Legacy-Rückruf mit 400 abgelehnt: `Locale::configureLocalization()` setzt
  unter Windows `LC_ALL` auf „en-US"/„de-AT" (Codepage 1252), damit zählt
  PCRE auch 0xA0 als Leerzeichen und `Zend_Filter_StringTrim` schnitt das
  letzte Byte ab — `setlocale(LC_CTYPE, 'C')` direkt danach; betrifft auch
  den Track-Editor.  Dazu `mb_substr` statt `substr` beim Kürzen auf die
  Spaltenlänge.  (7) `ImportCleanupTask` markiert alles, was länger als
  eine Stunde beim Analyzer wartet, als fehlgeschlagen (Upstream-Regel):
  bei 3.305 Dateien in 15 Minuten traf das 314 Zeilen, die erst beim
  Analysieren wieder auf OK sprangen — der Scan übergibt jetzt nur noch,
  solange weniger als 300 Dateien beim Analyzer anstehen (Status zeigt die
  Warteschlange), Manual LOCAL_MACHINE ×4.  (8) Eigenverschulden beim
  Debuggen: ein defekter `MediaController.php` (Parse-Fehler, ca. 40 s)
  ließ 26 Rückrufe mit 500 scheitern — per Git wiederhergestellt; diese 26,
  die 13 abgelehnten Justice/AIR-Titel und 26 verwaiste Dateien auf der
  Platte bereinigt (Zeilen entfernt, Originale aus D:\Tagesplaylist neu
  in den Importordner kopiert).  Werkzeuge: `path_audit.py`,
  `orphan_cleanup.py`, `analyzer_failed_repair.py` (Scratchpad).  Commit
  01002dd.
- **Import-Ordner: vier Fehler aus der ersten Tranche (Electronic, 3.305
  Dateien, 2026-10-09)** — (1) 2.729 Dateien kamen als „Shows" an:
  `FileDataHelper::saveTrackType()` nahm das `tt_upload`-Cookie des
  Upload-Dialogs, weil der Scan im Browser-Poll des Operators lief;
  Import-Pfade nehmen jetzt immer den Standard (`saveTrackType(false)`),
  die betroffenen Zeilen per UPDATE auf Music gesetzt.  (2) 21 Dateien
  wurden von der Legacy-Übergabe abgewiesen und aus dem Importordner
  gelöscht: 14 Cover-Dateinamen mit Punkt oder Leerzeichen am Ende
  (Windows) und 7 unlesbare eingebettete Bilder, deren
  `@imagecreatefromjpeg`-Warnung der Fehler-Handler trotz `@` zur
  Exception machte (PHP-8-Semantik: `@` setzt `error_reporting()` nicht
  mehr auf 0) — Handler korrigiert (`!(error_reporting() & $errno)`),
  Cover-Name bereinigt, Cover-Fehler nur noch Warnung; die 21 Originale
  wieder in den Importordner kopiert.  (3) 19 Dateien scheiterten im
  Analyzer: `organise_file` baut Artist-/Album-Ordner aus dem Tag-Text,
  und Windows lehnt `? : * " < > |` sowie Punkt/Leerzeichen am Ende ab
  (WinError 123/267, „Why Not?!", „The Getaway: Black Monday") —
  `safe_component()` ersetzt sie durch `_` (Tests), wirksam nach
  ANALYZER-Neustart; die 19 Zeilen (import_status 2) und ihre
  `organize/`-Reste entfernt, Originale werden danach nachgereicht.
  (4) Der zweite Lauf (1.371 Dateien) starb ohne Statuszeile, weil der
  auslösende Browser-Request abgebrochen wurde: Läufe auf 300 Dateien /
  20 s gekürzt (≈ 3.000/h bei 5-min-Takt, das Tempo des Analyzers) plus
  `ignore_user_abort`.  Manual LOCAL_MACHINE ×4.  Commit 804d9c2.
- **PHP-Deprecation-Flut im HTTPS-Fehlerlog (2026-10-09)** — `airtime-boot.php`
  setzte `E_ALL | E_STRICT & ~E_DEPRECATED & ~E_USER_DEPRECATED`; `&` bindet
  stärker als `|`, die Maske war also E_ALL, und jede PHP-8-Deprecation des
  Zend-1-Codes landete über mod_fcgid in `https-error.log` (100 MB in vier
  Tagen, ~25 MB/Tag; der Log-Janitor konnte die von Apache gesperrte Datei nie
  wegräumen).  Jetzt geklammert; 6 Testanfragen schrieben 0 Zeilen.  Dazu:
  HTTPS-Logs in Tages-Scheiben über `rotatelogs` (`https-error-YYYYMMDD.log`,
  `https-access-YYYYMMDD.log`, `infra/apache/rastatime-https.conf`), der
  Janitor archiviert fertige Scheiben nach 7 Tagen, der Firewall-Wächter liest
  die Scheiben von heute und gestern.  Wirksam nach Apache-Neustart; die alte
  100-MB-Datei ist danach entsperrt und wird um 03:50 archiviert.  `b32295b`.
- **Manual: „Default Import Owner" gestrichen (2026-10-09)** — die Einstellung
  gab es nie; Hintergrund-Importe aus dem Import-Ordner gehören dem ersten
  Administratorkonto, Scan-Now-Importe dem klickenden Operator.  SETTINGS ×4,
  LOCAL_MACHINE ×4.
- **Sendeprotokoll überlebt das Löschen eines Titels (2026-10-08,
  Operator-Go)** — LibreTime-Erbe: `cc_playout_history.file_id` war ON DELETE
  CASCADE, ein Datei-Löschen nahm alle Protokollzeilen des Titels mit, und die
  Zeilen trugen nur den Sendungsnamen (Titel/Interpret kamen live aus
  `cc_files`).  Migration 0065 (Schema 65): Fremdschlüssel → ON DELETE SET
  NULL, Titel/Interpret/Länge/Komponist/Copyright in die Metadaten aller
  bestehenden Datei-Zeilen nachgefüllt; `HistoryService::insertPlayedItem`
  schreibt die fünf Felder bei jeder neuen Zeile mit.  Eine Zeile eines
  gelöschten Titels wird dann wie eine Webstream-Zeile aus den Metadaten
  dargestellt.  Webstreams und Line-Ins waren schon sicher (kein
  Fremdschlüssel, Name/Label werden beim Senden kopiert).  Migration läuft
  erst nach Freigabe des Operators (Backup, ruhiges Fenster).  Manual
  ANALYTICS ×4, Architektur §23.55 (0.68).  `3293832`; Migrations-Basistest auf
  0065 nachgezogen (stand seit 0064 auf 0063).  **Eingespielt 2026-10-08 11:33** nach
  Operator-Backup 11:26: Schema 65, 8775 Metadaten nachgefüllt (Titel 2820,
  Interpret 2788, Länge 2820, Komponist 347), Löschprobe in zurückgerollter
  Transaktion: Zeile bleibt mit leerem Dateiverweis.
- **Firewall-Wächter sperrte den Operator aus (2026-10-07)** — ein
  Browser-Tab mit abgelaufener Sitzung fragte weiter jede Minute „Now
  Playing", Preflight-Warnungen und den Kalender-Feed ab, bekam 60 × 401 in
  einer Stunde, und der Wächter zählte jede 4xx-Antwort → 24-h-Regel gegen
  die Heimadresse (alle Ports, auch VNC).  Zwei Korrekturen: (1)
  `rt-firewall-watch.ps1` zählt 401 nicht mehr (die „nicht angemeldet"-
  Antwort der eigenen Endpunkte ist nie ein Scanner); (2) die UI-Abfragen
  (common.js Preflight, dashboard.js Now Playing, Status-Seite „Blocked
  addresses") registrieren ihre Timer in `window.rtPollTimers`, und ein
  globaler `ajaxError`-Hook stoppt sie beim ersten 401.  Manual
  USERS_AND_ROLES ×4 (Fenster 60 min war dort noch mit 10 min angegeben).  `7c3ccfd`.
- **Restzeit im Show Builder: `time_filled` ausgelegt, Smart-Block-Budget
  überlappungs-bewusst (2026-10-06, Operator-Go)** — Beobachtung des
  Operators: ein Smart Block „verbleibende Zeit" (3 Musiktitel) ließ −6 s
  frei, ein 6-s-Jingle in der Mitte machte +3 s, am Ende 0 s.  Die Fußzeile
  rechnete richtig (Zeilen überlappen um den Crossfade, der Jingle bricht
  eine 3-s-Überlappung); falsch war die Ausgangslage: `cc_show_instances.
  time_filled` war `SUM(clip_length)`, damit kannten `getSecondsRemaining()`,
  Kalender-Füllbalken, „voll"-Status, Auto-DJ-Schwelle und das Budget des
  Smart Blocks im Show Builder die Überlappungen nicht — die Standardstunde
  des Operators (3 × 12-min-Block, StationID dazwischen, „verbleibende Zeit"
  zuletzt) ließ in der Probe 27 s frei bei `time_filled` = 3600 s.  Jetzt:
  `time_filled` = Sendungsstart bis Ende der letzten Zeile
  (`CcShowInstances::computeDbTimeFilled`, `ShowShiftService` gleich); der
  Show Builder wählt „verbleibende Zeit"-Blöcke wie die Autoloading-
  Befüllung (`Scheduler::pickRemainingBlock()` aus `AutoPlaylistManager`
  herausgezogen und geteilt; `laidOutLength()` zwischen den echten Nachbarn
  der Einfügestelle, Zähler über Playlist-Inhalte ausgelegt).  Blöcke mit
  „Dauer in Zeit" bleiben Summen (💡 BACKLOG).  Probe `remaining_probe.php`
  (C:\Temp\optd): Playlist 12 min + Block direkt −0,02 s frei; Autoloading
  unverändert (3,0 s auf 10 min).  Manual LIBRARY/CALENDAR ×4, Architektur
  §23.54, TEST_PLAN A2.11.  `eb1c742`.  Operator-Probe der Standardstunde:
  17 Zeilen, Summe 3630 s, ausgelegt 3600,00 s, Fußzeile −0,00 s.  Dabei:
  `getTimeScheduledSecs()` las die Anzeige-Rundung (.997 → „1.00", Sekunde
  verloren) — jetzt aus der Rohspalte (`e77e2f7`).
  Bestand: die 986 künftigen Instanzen einmalig per SQL nachgerechnet
  (230 abweichend, max. 0,7 s; Operator-Go 2026-10-06 abends).
- **API-CORS-Origin um ein Zeichen zu kurz (2026-10-04, Nebenbefund Stufe 1)** —
  `prod.py` schnitt den Pfad von `public_url` per Slice ab; bei Pfad `/`
  wurde aus `http://192.168.1.164` ein `http://192.168.1.16`, der CORS-Origin
  passte nie.  Jetzt `urlparse` (Schema + Netloc).  `a0fc2f3`.
- **Short jingles, part two: the held-back row is queued when the jingle
  starts, and a refresh in the row's start second no longer doubles it
  (2026-10-03, test show 12:15)** - (1) since abbcba2 the row behind a short
  queued jingle waited for its own PLAY; behind a 2.7 s jingle that left
  0.3 s and 0.6 s of dead air followed (12:40:23).  The row is now remembered
  (`_deferred_queue_ahead`) and queued the moment the jingle starts, so cross
  has its partner for the whole jingle.  (2) The 120 s schedule refresh hit
  the start second of a 3.9 s jingle (12:17:55): it tore the predecessor down
  as "truncated to past" (end 0.08 s ago, flushing the queued jingle) and
  caught the jingle up as "started 0 s ago" while its timer PLAY was running
  - the jingle aired twice, the chain ran 3.5 s late.  `_on_file_start` now
  marks the row as starting (`_starting`, try/finally) and the catch-up skips
  it; a row that ended less than 1.5 s ago with its successor queued is left
  to the STOP timer and the queue.  Commit: 4d6f99e.

- **Queue-ahead swapped and doubled consecutive jingles shorter than its lead
  window (2026-10-03)** - the successor is put on the queue BUFFER + 5 s before
  its start; with rows shorter than that (2026-10-02 23:36: StationIDs of
  3.2 s and 4.9 s) the next row's queue-ahead found the earlier row queued,
  took it for stale and flushed it, the row after that did the same, and the
  rows' own timers then pushed the displaced jingles afresh: on air Kreisky,
  tief, 0.2 s of dead air, Kreisky again, and the chain 2.9 s late to the
  show end.  A queued row that is still armed and starts before the new one
  now stays (`_armed_events` identity); the new row starts the normal way
  behind it.  Rows that vanished or moved behind are still replaced.
  Commit: abbcba2.

- **Local Machine page translated in DE / FR / ES (2026-10-03, operator Go
  for the whole page)** - the page carried 94 `_()` strings of which de_DE
  knew 13 (the May soundcard / line-in messages) and fr_FR / es_ES only 5:
  the nav label "Local Machine", the save and restart messages, and every
  section added since May (import folder, FTP import, media library
  location, 24/7 and per-show recording) had shipped without entries, so
  a localized UI showed them in English.  81 / 89 / 89 entries appended
  to `frontend/legacy/locale/{de_DE,fr_FR,es_ES}/LC_MESSAGES/libretime.po`
  with the manuals' terminology (Lokale Maschine / Machine locale /
  Máquina local, Jetzt anwenden, Déplacer la médiathèque, Grabación 24/7
  …), placeholders and paths checked by script, `.mo` rebuilt with
  `frontend/legacy/scripts/po2mo.py --all`, and every string looked up
  through PHP's own gettext against the compiled catalogs (94 / 94 per
  locale).  `tests/unit/test_t20_3_menu_i18n.py` now walks every string
  of the view so a new section cannot ship untranslated again (the two
  strict xfails are gone).  Live after an Apache restart - `afb5590`.

- **Scheduler: the playing item never "precedes" itself (2026-10-02,
  operator Go for option A)** - the 2026-09-28 guard "never catch up a row
  at or before the playing item" (5b34d71) compares start times only and,
  in the line-in arm path, runs BEFORE the same-item rebind: the same
  in-progress slot handed back under a new key (`<ts>_2` -> `<ts>`, same
  start) counted as "preceding", catch-up was skipped (good) but the key
  was never adopted, so the stop timer armed under the new key would have
  died on `_on_stop`'s stale-key check.  `refresh()` rebinds by identity
  first, which is why nothing was heard - the arm path is the second line
  of defence.  `_precedes_playing` now excludes the playing item
  (`_same_scheduled_item`) for file, web stream and line-in alike; the
  line-in tests pin their starts (they passed by the microseconds between
  two `utcnow()` calls).  Found by
  `tests/unit/playout/test_linein_start_ordering.py`; effective after a
  PLAYOUT restart - `caa8062`.

- **API settings: `LOCALE_PATHS` re-exported (2026-10-02)** -
  `_internal.py` defines it (`backend/api/locale`), but `prod.py` and
  `dev.py` never imported it, so `settings.LOCALE_PATHS` was `[]` at
  runtime and the German `django.mo` could never load.  Dormant (the API
  calls no gettext yet); found by `test_german_scaffolding.py` once the
  unit tree configured Django.  Active after an API restart - `c683e7a`.

- **Webstream input gain: documentation follows the Liquidsoap mechanism
  (2026-10-02)** - the manual (WEBSTREAMS §6 "How it works under the hood",
  EN/DE/FR/ES) and the PHP comment in `webstream.phtml` still described the
  gain as an FFmpeg `volume=<dB>dB` filter on the decode chain.  Since the
  Liquidsoap engine (Phase E, 2026-05-29) the .liq wraps the webstream arm
  in `amplify({webstream_gain()}, webstream_raw)` and PLAYOUT sends
  `var.set webstream.gain = 10^(dB/20)` (unity when unset) at every
  webstream start - pre-warm, slot start, DJ hand-back.  The notes now say
  so (in the style of the new Line-In gain note) and point to ARCHITECTURE
  §23.10 instead of the non-existent §10.4; §23.10 gets a dated addendum,
  its history is left as written.  Documentation only, no behaviour change.
  Commit: 7e715c6.

- **Planned restart at a track boundary: the next track enters its audio by
  the time the restart took (2026-10-02, operator decision (a))** - the
  restart runs inside `_on_file_start` (stop, start, back after ~3.8 s) and
  the track was then pushed at its cue-in; every following track of the
  file chain inherited the delay (the 17:20 test show ran +3.9 s behind its
  rows to its end, measured against the 24/7 recording).  Now
  `_catch_up_after_boundary_restart` adds the elapsed time since the row's
  exact start as a catch-up seek (below 0.5 s - timer granularity - the
  push is left alone), so the show keeps its times; a live item or a gap
  re-synchronised the chain before, a pure file chain never did.
  Commit: 56e6dc5.

- **The file chain's lag follows an adopted track across a layout gap
  (2026-10-02, after the 08:00 measurement)** - the quiet-tail fix held (the
  StationID after a -52 dB fade-out started +0.30 s behind its row like every
  other track of the preceding show), but the BBC block then started exactly
  on its rows: the 0.3-s gap between the StationID clipped at :59.7 and the
  show start at :00 is swallowed on air (the next track follows the old tail
  at once), while the scheduler's `_file_chain_lag` still said +0.3 s from the
  last fresh push - the relay's gate opened 0.35 s after the intro.
  `_carry_file_chain_lag()` recomputes the lag at every adoption: the
  predecessor's audio end minus the pair's overlap (none at a show boundary)
  against the new row's exact start; abutting rows keep the lag, a gap
  shortens it.  3 tests - `2816e5e`.

- **Show Builder: Datepicker-Popup unter den Spaltenköpfen, Timepicker noch
  Redmond-blau (2026-10-01, Operator-Meldung)** — (1) jQuery UI gibt
  `#ui-datepicker-div` inline den z-index des nächsten positionierten
  Vorfahren + 1, im Show Builder also 1; die seit 29.09. klebenden
  Spaltenköpfe (`thead th`, z-index 2) malten über die ersten Wochen des
  Kalenders.  Fix: `#ui-datepicker-div { z-index: 1003 !important }` in
  styles.css (über `.ui-front` 1001, der Timepicker hat eigene 1000).  (2)
  Der Timepicker (jquery.ui.timepicker, FG) baut seine Tabelle aus denselben
  Redmond-Klassen wie der Datepicker, bekam aber nicht dessen dunkle
  Nachfärbung vom 17.09. — Stunden-/Minutenzellen und Done-Knopf blieben
  Redmond-blau mit Glas-Verlauf.  Fix: `#ui-timepicker-div`-Block im
  Redmond-Anhang mit der Datepicker-Palette (#3a3a3a Fläche, #565656
  Zellen, Hover #6a6a6a, aktive Zelle in der Primärfarbe, Knöpfe grau);
  wirkt in Show Builder, New/Edit Show, Playout History und beiden
  Listener-Stats-Seiten, da alle dasselbe Plugin und CSS laden.  Live
  gemessen (Chrome): Datepicker z-index 1003, Treffer am unteren Rand liegt
  im Popup; Timepicker-Zellen rgb(86,86,86), Fläche rgb(58,58,58), aktive
  Zelle in der Akzentfarbe — Show Builder und Playout History — `ea1f1b8`.
- **Sendung verschieben rundete die Zeilen auf ganze Sekunden (2026-10-01,
  Befund der Autoloading-Live-Probe)** — nach dem Verschieben der
  Test-Sendung (10:40 → 10:50 → 11:00) lagen alle Zeilen auf ganzen
  Sekunden, der 0,0-s-Rest des Builds wuchs auf 1,0 s (Outro-Zeile
  11:59:40–11:59:59).  Ursache: `SchedulerService::updateScheduleStartTime()`
  — Bearbeiten-Dialog, Ziehen im Kalender und Show-Shift laufen dort durch —
  verschob jede Zeile über die Propel-Setter, die auf `Y-m-d H:i:s` kürzen.
  Fix: ein `UPDATE cc_schedule SET starts = starts + :diff * INTERVAL '1
  second', …` je Verschiebung; die Timestamp-Arithmetik behält die
  Mikrosekunden, die Zeilen bleiben exakt so zueinander, wie Build bzw.
  `calculateCrossfades()` sie ausgelegt haben.  Dazu `Scheduler::moveItem()`:
  die Quell-Sendung eines Titel-Umzugs wurde nur per `removeGaps()` Stoß an
  Stoß gequetscht (Setter, ohne Crossfade-Überlappung); jetzt folgt wie in
  `removeItems()` ein `calculateCrossfades()`.  Probe (temporäre
  10-min-Instanz der Test-Sendung, ±600 s): 5/5 Zeilen mit Bruchteilen, 0
  Abweichungen, Rückweg byte-gleich zum Build.  Wirkt sofort (PHP) —
  `c7b5192`.
- **A quietly ending track lost its last 3 s and the rest of the show ran
  early (2026-10-01, root cause of the cut intro at 12:01)** - the transition
  function treated a tail quieter than -50 dB like an empty one (`old.db_level
  < -50.` -> 50 ms hand-over) and so dropped the WHOLE buffered tail (BUFFER =
  3 s, not just the silence).  Sofa Rockers ends in a long fade: the StationID
  after it started 3.0 s before its row (envelope correlation of the 11:00
  recording: every other track +0.9 to +1.4 s behind its row, the StationID
  -1.6 s), the BBC block inherited the jump and the 4.98-s intro was over 2.4
  s before the relay's gate opened.  With the R128 gain on the queue
  (2026-09-29) a fade-out crosses -50 dB often, which is why this surfaced
  now.  The shortcut is gone; a quiet tail plays out and the rows own the
  timeline (`mode == "instant" or rem < 0.15` remains).  Reproduced and
  verified in the bench (a 30-s tone fading to -100 dB, successor at 28.1 s
  before, 31.1 s after; `xbench/bench_quiet_tail*.liq`).  The 15:00 show
  without a preceding chain was clean, as were the 20-s / 90-s / real-file
  chain benches - the shortcut needs a quiet tail.  Active after a restart of
  RASTATIME-PLAYOUT (re-rendered script, planned Liquidsoap restart) -
  `1bd7a73`.

- **The other direction: a file after a live item, a live item after a live
  item and the stop of a live item act at the row's exact time (2026-10-01,
  operator Go)** - the 2026-10-01 10:00 measurement showed the Showteaser
  after the BBC relay starting 0.6 s before its row and the relay's gate
  closing 0.8 s early: those timers still fired on the whole second.
  `_wait_for_exact_time()` waits for `start_exact` / `end_exact` (at most
  `EXACT_TIME_HOLD_MAX_SECONDS` = 1.5 s, more is not the whole-second effect)
  and gives up when another item took the spotlight meanwhile; it runs for a
  fresh file push after a non-file predecessor (not for a catch-up, not behind
  a playing file where the queue holds the push), for a pre-warmed live item
  after a non-file predecessor (`_hold_live_start`, the renamed
  `_hold_for_file_tail`) and in `_on_stop` for a live item.  Together with the
  2026-09-29 fix every transition now sits on the rows' microseconds.  10
  tests added (31 in `test_live_after_file_hold.py`).  Active after a restart
  of RASTATIME-PLAYOUT - `a949a76`.

- **Track Types: Daten-Endpoint ohne XHR-Header antwortete 500 (2026-09-30,
  Upstream-Erbe)** — `Tracktype/get-tracktype-data` schaltete nur bei
  `X-Requested-With`-Aufrufen auf JSON; jeder andere Aufruf rendete das
  View-Script `get-tracktype-data.phtml`, das das Array ausgab und mit
  „Array to string conversion" starb.  Die Action sendet das JSON jetzt
  selbst (wie die Tabellen-Action daneben), das View-Script ist weg.  Live
  verifiziert: `fetch` und `$.ajax` liefern 200 mit `entries`, das Formular
  füllt sich weiter — `1e526a8`.  Nachzug gleicher Tag (Operator-Go): die
  fünf Geschwister — Schedule `get-current-playlist`, User `get-user-data`
  / `remove-user`, Tracktype `remove-tracktype`, plus das verwaiste
  `schedule/get-show-data.phtml` ohne Action — senden ihr JSON ebenfalls
  selbst, Antwortform unverändert (`entries`; die drei Abbruchpfade beim
  Benutzer-Löschen weiterhin `{}`).  Stolperstein dabei: `layout.phtml`
  bettet die Master-Panel-Daten in JEDE Seite ein, indem es die
  Playlist-Action intern aufruft und deren View-Variablen serialisiert —
  ein `sendJson` dort beendete den Seitenaufbau, alle Seiten kamen als
  `application/json` (per Bisect gefunden, nie committet).  Die Daten
  liegen jetzt in `ScheduleController::currentPlaylistData()`, Action und
  Einbettung nutzen sie.  Live verifiziert: Seiten HTML, eingebettete Daten
  mit denselben vier Schlüsseln, alle Endpoints JSON mit und ohne
  XHR-Header — `80cf2f8`.

- **A relay or line-in after a jingle came in about one second early
  (2026-09-29, found while checking the logs after the crossfade per track
  type went live)** - the rows carry microseconds now (a jingle sequence ends
  at 08:01:06.78), but the playout's timers fire on the whole second
  (`event_isoparse` drops the microseconds) and the file chain runs a moment
  behind the rows (push + request resolution, about 0.2 s): the gate of the
  pre-warmed BBC relay would have opened at 08:01:06.0 and the switch would
  have faded the intro's last second away.  Events carry the exact row times
  (`start_exact`, `end_exact`), the scheduler measures the lag of the file
  chain at the push that starts it, and a pre-warmed webstream or line-in that
  follows a file track opens its gate when the track's audio is over, minus
  the overlap of the pair (at most `FILE_TAIL_HOLD_MAX_SECONDS` = 4 s; more is
  an overbook and the live item starts at once).  The stop of a file track
  waits the same way, so neither the deferred skip nor the bookkeeping reset
  comes before the last moments are out.  The engine cannot be asked: inside
  its last BUFFER seconds a track sits in the cross operator's tail.  21 tests
  (`test_live_after_file_hold.py`).  Active after a restart of
  RASTATIME-PLAYOUT - `8c8d1c5`.

- **Upload-Seite: weißer Streifen, unlesbare Texte (2026-09-29,
  Operator-Meldung)** — Unter beiden Panels (Upload, Recent Uploads) lag ein
  weißer Streifen: `.content-pane` überschreibt die Farbe des
  jQuery-UI-Themes (`.ui-widget-content`, #fcfdfd), aber nicht dessen
  100-px-Verlaufsbild an der Panel-Unterkante.  Die Regel
  `.rt-jq3 .content-pane.ui-widget-content { background-image: none }`
  (styles.css) gilt jetzt für alle Content-Panels statt Seite für Seite.
  „Drop files here or click to browse your computer.", die Filter „All /
  Failed / Pending" und die Links „Delete from Library" erbten die
  Grundfarbe #222 (dunkel auf dunkel) und sind jetzt hellgrau (#ccc, Hover
  weiß; addmedia.css).  Live verifiziert, Dashboard unberührt — `38f41f2`.

- **Library: Type-Ziffer nach Umsortieren, Kopf-/Fußleiste scrollten mit
  (2026-09-29, Operator-Meldung, Nachbesserung zu `c3960c3`)** — (1) Mit
  gespeicherter Spaltenreihenfolge zeigte Dashboard → Tracks in „Type" die
  Ziffer (und leere Preview-/Cover-Zellen): ColReorder schreibt nach jedem
  Umsortieren — Ziehen oder gespeichertes Layout nach dem ersten Zeichnen —
  alle Zellen aus den Rohdaten neu (`rows().invalidate("data")`).  Checkbox,
  Preview-Icon, Cover, Type-Code, Scheduled-Icon und Actions sind jetzt
  Spalten-Renderer (`mRender`), `fnCreatedRow` bindet nur noch die
  Klick-Handler; ein ausgeblendeter Track-Type wirft nicht mehr, er bleibt
  leer.  (2) Das Layout wurde asynchron geladen, DataTables baute die
  Tabelle dadurch erst nach dem Code, der sie in den Scroll-Container
  packt: Überschrift, Suchzeile und Pager lagen im Scroll-Bereich (Tracks,
  Playlists, Smart Blocks, Webstreams, Line Inputs; Podcasts nicht
  betroffen), die Spalten-Auswahl-Buttons fehlten.  Das Laden ist wieder
  synchron (wie Upstream).  Neu: die Spaltenüberschriften der
  Scroll-Tabellen bleiben beim Scrollen stehen (`position: sticky`,
  dashboard.css; vorher scrollten sie mit).  Live verifiziert (Dashboard
  mit gespeichertem, umsortiertem Layout, Spalte ziehen, Tracks/Playlists
  scrollen, Dialog); Handbuch LIBRARY ×4, Architektur §23.42 — `4889619`.

- **Tabellen-Layout pro Benutzer; Type/Cover/Preview nach Spalten-Einblenden
  (2026-09-29, Operator-Meldung)** — Dashboard → Tracks und Kalender →
  Schedule Tracks vergaßen Spaltenreihenfolge, sichtbare Spalten und Zeilen
  pro Seite: DataTables 1.13 kennt die 1.9-Optionen `fnStateSave` /
  `fnStateLoad` nicht, seit der jq3-Umstellung lag der Stand nur im
  localStorage des Browsers und verfiel nach 2 Stunden.  Neu:
  `rtDatatableServerState()` (common.js) lädt das Layout vor dem ersten
  Zeichnen vom Server und speichert es als DataTables-State-JSON pro
  Benutzer (`cc_pref`: `library_datatable`, `library_builder_datatable` für
  den Dialog ohne Actions-Spalte, `timeline_datatable` für Scheduled Shows),
  ohne Ablauf; gepostet wird nur ein geändertes Layout (die Timeline zeichnet
  periodisch neu).  Suchen und aktuelle Seite werden nicht gemerkt.  Die
  erweiterte Suche paart `sSearch_i` jetzt direkt mit `mDataProp_i` — der
  Umweg über die gespeicherte ColReorder-Map (für das 1.9-columnFilter-Plugin)
  hätte mit gespeicherter Reihenfolge Suchbegriff und Spalte vertauscht.
  Außerdem: Spalten, die beim Zeichnen versteckt waren und danach
  eingeblendet wurden, zeigten die Rohdaten — Type als Ziffer, Cover als
  Pfad (`imported/artwork/…`), Preview leer, aber klickbar; `fnCreatedRow`
  dekoriert jetzt alle Zellen der Zeile (`cells`-Argument) statt nur der
  sichtbaren.  Das Preview-Icon der Scheduled-Shows-Tabelle ist wie das der
  Library auf hellgrau invertiert.  Live verifiziert (Laden/Neuladen,
  Dialog-Layout getrennt, Spalte einblenden, erweiterte Suche bei
  umsortierten Spalten); Handbuch LIBRARY ×4, Architektur §23.42 — `c3960c3`.

- **Analyzer: ffmpeg-Ausgabe tolerant lesen (2026-09-29)** — Eine von 373
  Dateien blieb bei der R128-Bestandsmessung ungemessen (und hatte seit dem
  Import auch keinen ReplayGain-Wert): ffmpeg gibt die Tags der Datei aus,
  ein Byte außerhalb der Konsolen-Codepage ließ den Lese-Thread des
  Subprozesses mit einer Ausnahme sterben, das Ergebnis ging verloren.
  `compute_loudness` und `compute_replaygain` übergeben jetzt
  `errors="backslashreplace"` (wie `probe_replaygain` schon immer); Test.
  Wirksam nach ANALYZER-Neustart, danach „Measure missing files now" — `a361002`.

- **Titel-Verstärkung galt seit dem Crossfade-Umbau nur für den ersten Titel
  einer Strecke (2026-09-29)** — Beim Abgleich der 24/7-Aufnahme mit den
  Messwerten fiel ein Titel mit unveränderter Spitze auf.  Bench (drei Töne
  mit −10 / −20 / −4 dB): `amplify(override="replaygain_track_gain")`
  übernimmt den Wert am TRACK-ANFANG; auf dem Bus liefern die
  Crossfade-Übergänge seit 27.09. Metadaten, aber keine Track-Marke — jeder
  Titel einer durchgehenden Strecke spielte mit der Verstärkung des ERSTEN
  (Ton C mit −4 dB lief mit den −10 dB von A).  Betroffen: ReplayGain seit
  2026-09-27 und R128 gleichermaßen.  Die Verstärkung sitzt jetzt auf der
  Queue vor dem Crossfade (`scheduled_g = amplify(id="track_gain", …,
  scheduled_q)`, `cross(…, scheduled_g)`): jede Anforderung beginnt dort
  einen Track, und die beiden Seiten eines Crossfades tragen je ihre eigene
  Verstärkung.  Das Bus-`amplify` entfällt (Webstreams haben ihr eigenes
  Gain am Arm).  Bench danach: A −19,7 / B −29,6 / C −13,7 LUFS in den
  Formen track, show und track_skip.  Render-Regressionstest; wirksam nach
  PLAYOUT-Neustart (Skript ändert sich → geplanter Liquidsoap-Neustart) — `60b3f56`.

- **R128: True-Peak-Kappung nur noch für Anhebungen (2026-09-29)** — Die
  erste Bibliotheksmessung (352 von 373 Dateien: Ø −14,7 LUFS, −35,8 …
  −4,9; True Peak Ø −0,3 dBFS, 172 Dateien über 0 dBFS, ein Ausreißer mit
  +15,2) zeigte: `file_gain_db()` zog auch ABSENKUNGEN weiter herunter, wenn
  True Peak + Gain über der Grenze lag — bei −23 LUFS Ziel 9 Dateien, bei
  einem −16-Ziel wären es 133 gewesen (MP3s messen routinemäßig +1 … +2
  dBTP), die dann unter dem Ziel gespielt hätten.  Jetzt wird nur eine
  Anhebung gekappt (nie unter 0 dB); laute Dateien gehen auf das Ziel, die
  Spitzen nimmt der Bus-Limiter.  Tests erweitert; wirksam nach
  PLAYOUT-Neustart — `83b5749`.

- **PLAYOUT startete nach dem R128-Commit nicht (2026-09-29 07:53)** —
  `write_rastatime_liq()` (der Datei-Wrapper um das Rendern) kannte den
  neuen Parameter `loudness_limiter_ceiling` nicht: „unexpected keyword
  argument", Render-Abbruch, nssm pausierte den Dienst nach drei Versuchen;
  Liquidsoap lief mit dem alten Skript weiter (Sender auf Sendung, aber ohne
  Scheduler).  Parameter im Wrapper ergänzt, Regressionstest für den
  Wrapper — `c41e27c`.

- **Sendepause nach einem geplanten Liquidsoap-Neustart an der Titelgrenze
  (2026-09-28, 20:27:11 bis zum nächsten Titel)** — Der geplante Neustart
  an der Titelgrenze (gerendertes Skript geändert, §23.34) leert die
  Liquidsoap-Queue, der Scheduler hielt den Nachfolger aber weiter als
  „vorgelegt" (`_queued_ahead`, seit 27.09.): sein PLAY „adoptierte" eine
  leere Queue, nichts spielte, die Mounts zeigten den Off-Air-Text bis zur
  nächsten Zeile.  Neu: `_after_liquidsoap_restart()` (geplante Neustarts)
  und die Neustart-Erkennung per Prozesstabelle/Uptime
  (`_forget_queued_ahead()`) verwerfen die Queue-Ahead-Buchführung samt
  Push-Zeitpunkt; `_on_file_start()` tut es direkt nach einem
  durchgeführten Grenz-Neustart und pusht den Titel frisch.  Drei Tests;
  wirksam nach PLAYOUT-Neustart — `29236a9` (Grenz-Neustart), `d098f1a`
  (Neustart-Erkennung).

- **19 s Sendepause an einer Titelgrenze während eines Schedule-Refreshs
  (2026-09-28, 20:05:35–20:05:57)** — Zwei vorbestehende Fehler, die
  zusammen den Nachfolger abschnitten und danach Stille ließen: (1) Der
  Schedule-Abruf dauert ~4 s; fällt eine Titelgrenze in dieses Fenster,
  feuert der PLAY des Nachfolgers während des Abrufs, und das anschließende
  Neu-Armen sah den Vorgänger als „in progress" (seine Zeile überlappt um
  den Crossfade) → Catch-up des Vorgängers, der den Nachfolger per Skip
  abschnitt.  Neu: `_precedes_playing()` — eine Zeile, die in der
  Reihenfolge vor dem laufenden Item liegt, wird nie nachgeholt (Datei,
  Webstream, Line-In); ohne laufendes Item bleibt jede laufende Zeile ein
  Catch-up.  (2) `scheduled.remaining` meldete 214,9 s Rest für einen Titel
  mit 3 s Audio: sobald `cross` den Nachfolger gezogen hat, gehört das
  „remaining" der Queue dem Nachfolger, und die gemeldete RID hinkt kurz
  hinterher → Skip traf den Nachfolger.  Neu: der Scheduler merkt sich
  Push-Zeitpunkt und Audiolänge des laufenden Titels
  (`_current_started_at` / `_current_clip_seconds`); meldet die Engine mehr
  Rest, als der Titel noch haben kann (Länge − verstrichene Zeit + BUFFER +
  2 s), gilt die Übergabe als geschehen (kein Skip).  Ein verspätet
  gestarteter Vorgänger (Probe 2 vom 27.09.) bleibt plausibel, weil der
  Push-Zeitpunkt die tatsächliche Startzeit ist.  Dazu: `drop_metadata` →
  `source.drop.metadata` (in 2.4 als veraltet gemeldet, eine Warnung je
  Übergang).  Vier Tests; wirksam nach PLAYOUT-Neustart — `5b34d71`.

- **Catch-up steigt am Offset ein, Zeilenverschiebung der laufenden Zeile
  ohne Neustart (2026-09-28, Operator-Go)** — Zwei hörbare Neuansätze des
  laufenden Titels aus dem Log vom 28.09.: (a) Nach einem PLAYOUT-Neustart
  spielte der Catch-up den laufenden Titel von vorn („Fade" 141 s
  gelaufen; der Folgetitel maß 140 s Restaudio, wo die Zeilen 2 s sagten,
  und schnitt per `track_skip`).  Der Catch-up übergibt jetzt den Versatz
  (`now - start`) an `_on_file_start(key, event, seek)`, der ihn auf den
  Cue-In addiert — derselbe `liq_cue_in`-Seek, den der Resume-Pfad nach
  DJ-Auflegen schon immer nutzte; Versatz hinter dem Audio-Ende → nichts
  spielen; eine vorgelegte Kopie desselben Titels wird ab 1 s Versatz
  verworfen (sie startete am Anfang).  (b) Eine Show-Builder-Änderung an der
  laufenden Sendung (`schedule-remove`, 18:30:16) terminiert die Folgezeilen
  neu, auch die laufende (Row 6252: Start +9 s, Cue-In 2,18 s, gleiche
  Row-ID); `_same_scheduled_item` verglich Row-ID UND Start → „removed from
  schedule", Stop, Catch-up desselben Titels von vorn, eine Sekunde später
  Skip auf den Nachfolger.  Identität ist jetzt Row-ID + Medium (Datei-,
  Stream- bzw. Line-In-ID; Line-In zusätzlich Gerät + Kanal-Mapping), der
  Start nicht mehr (Row-IDs sind serial, nie wiederverwendet); der Refresh
  rebindet eine neu terminierte laufende Zeile ohne Teardown (das Event auf
  Sendung behält seine Zeiten — die Audio-Wahrheit für die Crossfade-
  Rechnung), eine in die Zukunft verschobene laufende Zeile gilt als weg
  (Stop, Neustart zum neuen Start); ein Stop aus dem Refresh räumt auch
  die Queue-Ahead-Buchführung (engine.stop() flusht die Queue); der
  Queue-Ahead legt einen umgecueten Nachfolger neu vor.  Tests
  `test_catchup_offset.py` (10) + Identitätstest angepasst; Architektur
  §23.40; wirksam nach PLAYOUT-Neustart, Live-Probe (Neustart im Titel,
  Zeile aus laufender Sendung entfernen) offen — `0f62b14`.

- **Stream-Titel und Live Text hingen einen Titel hinterher (2026-09-28)** —
  Seit den Crossfade-Formen vom 27.09. zeigten ICY-Titel und die
  Live-Text-Datei während eines Titels noch den vorherigen; der richtige
  erschien erst beim nächsten Übergang.  Bench (drei Töne, `on_metadata` am
  Bus): `add()` reicht nur die Metadaten der ERSTEN Quelle in der Liste
  durch, und `cross` spielt die Metadaten des endenden Titels auf dessen
  gepuffertem Schwanz noch einmal aus — mit dem Schwanz vorn ging das Paket
  des neuen Titels verloren, das wiederholte alte kam durch.  Jetzt steht in
  jeder `add`-Form (track, track_skip, show_skip, instant) der neue Titel an
  erster Stelle und der Schwanz läuft durch `drop_metadata`; die
  `sequence`-Form (show) war nicht betroffen.  Bench danach: das Paket kommt
  in allen fünf Formen genau zum hörbaren Start des neuen Titels.  Dazu:
  `/live/now-playing.txt` wird per `.htaccess` als `text/plain;
  charset=utf-8` und ohne Cache ausgeliefert (Browser zeigten „KÃ¼nstler"),
  die Laufzeitdatei ist git-ignoriert.  Render-Regressionstest; wirksam nach
  PLAYOUT-Neustart (gerendertes `rastatime.liq`) — `e767c0f`.

- **Podcast-Episodentitel doppelt HTML-kodiert (2026-09-28, Operator-Go)** —
  WordPress-Feeds liefern typografische Anführungszeichen als HTML-Entities
  in CDATA (`&#8222;…&#8220;`), SimplePie escapt beim Sanitizen das `&` noch
  einmal, und RASTATIME übernahm die Ausgabe ungeprüft: `&amp;#8222;` stand
  in `podcast_episodes.episode_title`, im Bibliothekstitel und im ID3-Tag
  (20 Titel, 24 Episoden — „Reading Hour", „Newsmag", „The Talk Show").
  Fix: `PodcastEpisodeService::feedPlainText()` dekodiert Feed-Text bis zur
  Ruhe (max. drei Runden) zu Klartext, die Bibliothek escapt ohnehin bei der
  Ausgabe.  Einmalige Bereinigung der bestehenden Zeilen (Titel, Interpret,
  Album, Episodentitel) mit derselben Dekodierung: 44 Aktualisierungen, keine
  kodierten Reste.  Die ID3-Titel der bereits geladenen Dateien bleiben wie
  sie sind (nur der Bibliothekseintrag zählt für Sendeplan und Stream) — `56fa348`.

- **Track-Editor: „Expiry Date" war seit Mai 2026 unübersetzt (2026-09-28)** —
  Label, Beschreibung und Validierungsmeldung des Ablaufdatums fehlten in den
  DE/FR/ES-Katalogen (aufgefallen bei der Tooltip-Prüfung auf Deutsch);
  nachgetragen — `0f377f1`.

- **Cue-Punkte wurden seit der Liquidsoap-Migration nie angewendet
  (2026-09-27, gefunden in der zweiten Crossfade-Probe)** — Der Playout
  annotierte Requests mit den LibreTime-Schlüsseln `cue_in`/`cue_out`;
  Liquidsoap 2.4 wertet bei der Request-Auflösung nur `liq_cue_in` /
  `liq_cue_out` aus (`cue_cut` ist deprecated, das Template hatte keinen).
  Jeder Titel lief von 0 bis zum Dateiende — Bibliotheks-Cue-Punkte,
  Filler-Kürzungen und das von der API auf das Sendungsende gekappte
  `cue_out` eines überziehenden Titels blieben wirkungslos (der Titel lief
  45 s in die nächste Sendung).  Bench: `liq_cue_in=1,liq_cue_out=4` →
  exakt 3 s hörbar, die alten Namen ignoriert.  Jetzt native Schlüssel.
  Zweite Probe außerdem: Skip-Toleranz 0,3 → 1,5 s, weil Event-Starts auf
  ganze Sekunden gerundet sind (Zeilenstart 17:43:00,56 → PLAY 17:43:00,0,
  „3,56 s Rest" bei 3 s Überlapp wurde als Overbook geskippt) — `45634cc`.

- **Der bisherige Titel-Crossfade war ein Butt-Splice (2026-09-27, `07e6e1f`)** —
  PLAYOUT skippte den laufenden Titel und pushte erst danach; Liquidsoaps
  `cross` fiel für einen Frame auf den Stille-Arm (Produktions-Log:
  `Analysis … / -infdB` gefolgt von `-infdB / …` eine Sekunde später), der
  alte Titel spielte seinen Rest aus, der neue folgte hart.  Jetzt Push vor
  Skip (die synchrone Queue löst den Request sofort auf) bzw. Queue-Ahead,
  ein Skip nur, wenn der Vorgänger noch Audio hat — sonst hätte er den neuen
  Titel getroffen.  Erste Live-Probe 2026-09-27 16:46–17:05 (zwei
  Test-Sendungen, Track 3 s / Show 1 s): Titelwechsel in der Sendung
  sauber (Queue-Ahead, `track`), die Sendungsgrenze aber nicht — die API
  kappt `ends_at` eines überziehenden Titels auf das Sendungsende, der
  STOP-Timer des Vorgängers feuerte im selben Augenblick wie der PLAY des
  Nachfolgers, sein `engine.stop()` spülte den vorgelegten Titel aus der
  Queue, „Rest 0,0 s" statt 45 s → kein Skip, B startete 43 s zu spät.
  Fix (`STOP`-Fall): Rest-Audio aus `start + (cue_out − cue_in)` statt aus
  dem Zeilenende, STOP lässt die Queue in Ruhe, wenn ein Nachfolger
  vorgelegt ist, der Vorgänger wird beim Vorlegen gemerkt; Vorlauf
  BUFFER + 5 s (Datei-Kopie in den Cache dauert ~2 s) — `b09cdba`.  Dazu
  misst der Playout das Rest-Audio des Vorgängers jetzt in Liquidsoap
  (Telnet `scheduled.remaining`, cue-basiert) statt es aus der Zeile zu
  rechnen — ein verspätet gestarteter Titel hat mehr Rest als die Zeile
  sagt; der gerechnete Wert bleibt Rückfall — `7618c4e`.  Dritte Probe
  22:12–22:31: die Sendungsgrenze selbst stimmte (Liquidsoap blendete A's
  Titel am gekappten Cue-Ende über 1 s aus, B startete pünktlich), doch die
  Messung meldete den Rest des bereits gezogenen NEUEN Titels (162,8 s) →
  Skip traf B's ersten Titel, Stille und Folgeskips.  `scheduled.remaining`
  liefert jetzt `<rid> <sekunden>`; gehört die RID dem vorgelegten Titel,
  ist die Übergabe schon passiert und es wird nicht geskippt — `aae5b4c`.

- **Show-Shift: zweite Live-Probe 2026-09-27 12:26–12:56 — Sichtbarkeit
  bestätigt, Punkt 5 der Arbeitsreihenfolge abgeschlossen** — Gleiches
  Szenario wie um 11:20.  Task griff 12:19:33: B trägt
  `delayed_start_from = 12:36:00`, `modified_instance = false`; Filler
  erneut sekundengenau (179+26+5 s), Outro gepinnt.  Sichtbarkeit, die in
  der ersten Probe fehlte: On-Air-Today-Widget listet B 12:41:58–12:56:00,
  Kalender-Feed 200 mit A (12:26–12:41:59) und B, und um 12:43:31 melden
  `now-playing-data` und `/api/live-info` „RT-Probe B" mit „Sweetlove" als
  laufende Sendung/Titel; Playout-Start 12:41:58,055.  Testshows nach
  Sendungsende entfernt.  Werkzeug `C:/Temp/optd/shift_rehearsal.py`
  (setup|status|cleanup) bleibt für künftige Proben.

- **Show-Shift: Kalender-Feed 500 durch Mikrosekunden im verlängerten
  A-Ende (2026-09-27, zweiter Fund der Live-Probe, `a842747`)** — Der Shift schrieb
  `cc_show_instances.ends` von Show A als `MAX(cc_schedule.ends)` samt
  Mikrosekunden (…:58.186074).  `Show::getFullCalendarEvents` parst
  Instanzzeiten mit `createFromFormat('Y-m-d H:i:s')` → `false` →
  „Call to a member function setTimezone() on false" → HTTP 500 für den
  gesamten sichtbaren Kalenderbereich, solange eine solche Instanz darin
  liegt.  Genau das zeigte der Kalender während der ersten Probe (0 Events).
  Fix: Inhaltsende auf ganze Sekunden AUFgerundet (As letzter Titel bleibt
  innerhalb der Instanz; B startet auf derselben ganzen Sekunde).
  Kalender-Feed nach dem Fix live geprüft: 200, A 12:26–12:41:59 und die
  verschobene B 12:41:58–12:56:00 beide sichtbar.

- **Show-Shift: verschobene Sendungen sind wieder sichtbar — Marker
  delayed_start_from statt modified_instance (2026-09-27, Operator-Go,
  Migration 0058, `dc51f15`)** — Der Juni-Shift markierte verschobene Instanzen mit
  `modified_instance = true`, Upstreams „Folge gelöscht"-Flag, das jede
  Was-läuft-Abfrage (Dashboard, Live-Info, Widgets, Kalender, Showbuilder,
  Überlappungsprüfung) herausfiltert.  Neue Spalte
  `cc_show_instances.delayed_start_from` (TIMESTAMP NULL) = der Slot-Start,
  von dem die Folge weggerückt wurde.  SHIFT setzt nur diesen Marker;
  CLEARING behält zusätzlich `modified_instance = true` (ein geleerter,
  nie sendender Slot IST eine gelöschte Folge — und zwei gleichzeitige
  „aktuelle" Sendungen werden vermieden).  Trigger filtern
  `delayed_start_from IS NULL` (Idempotenz) und `modified_instance =
  false`; die Nachfolger-Suche überspringt gelöschte Folgen (vorher
  konnte eine gelöschte Folge als „nächste Show" gelten).
  `ShowService::getInstance()` findet eine verschobene Folge zusätzlich
  über `delayed_start_from`, damit das Bearbeiten der Serie kein Duplikat
  zur Serienzeit anlegt.  Handbuch DELAYED_START EN/DE/FR/ES (dabei die
  falsche Aussage korrigiert, Kalender-Ziehen setze `modified_instance`
  — `CalendarService::moveShow` tut das nicht).  Zweite Live-Probe: siehe
  Folgeeintrag.

- **Show-Shift Live-Probe 2026-09-27 11:20–11:50 — Basis-Shift + Filler auf
  Sendung bestätigt, ein Design-Fehler aufgedeckt** — Zwei Testshows im
  freien Fenster (A 10 min mit 15:58 Inhalt, B 20 min angehakt mit
  Outro-Playlist).  Der Task griff um 11:13:33, sieben Minuten vor A: B auf
  As Inhaltsende 11:35:58 gerückt, zwei Schluss-Titel entfernt, 210-s-Lücke
  mit drei Fillern (179+26+5 s) SEKUNDENGENAU gefüllt, Outro ans Slot-Ende
  gepinnt.  Playout: A lief bis 11:35:58 ungekürzt (nichts um 11:30), B
  startete 11:35:58,064, Filler 11:45:35/11:48:33/11:48:59, Outro 11:49:05
  + 11:49:55, Ende 11:50:00,060 — jeder Zeitstempel auf <200 ms am Plan.
  Filler-Zeilen tragen jetzt `playout_status = 1` (im Slot; vorher 0 =
  „überbucht"-Marker).  **AUFGEDECKT:** der Juni-Shift setzt
  `cc_show_instances.modified_instance = true` als „verschoben"-Marker —
  im Upstream bedeutet dieses Flag „Instanz gelöscht" (ShowInstance::delete).
  Folge, live beobachtet: Die verschobene Show ist für Dashboard-Header,
  Live-Info, Now-Playing-Widgets, Kalender (`Show::getShows`), Showbuilder
  und die Überlappungsprüfung UNSICHTBAR, während das Playout sie spielt.
  Fix = eigener Marker (Migration 0058, `delayed_start_applied`) statt des
  Lösch-Flags; wartet auf Operator-Go.  Testshows wieder entfernt.

- **Track History: `?exclude_short=` / `?min_seconds=` wirken wieder
  (2026-09-18, Nebenfund bei W4.1)** — Das Widget-JS baute seine
  Nachlade-URL aus Datum, Zeit, Seitengröße und Zeitzone und ließ die
  beiden Filter-Parameter weg.  Da die Liste IMMER per JS geholt wird,
  hatten die dokumentierten Overrides faktisch keine Wirkung — es galt
  stumm die Operator-Voreinstellung.  Die Parameter der Seiten-URL
  werden jetzt an jeden Abruf durchgereicht.

- **Kontextmenüs wieder da — Kalender-Slots und Library-Rechtsklick
  (2026-09-18, Operator-Fund, `b9a7e7a`)** — Das vendored contextMenu-Plugin (2012)
  ruft zweimal `.andSelf()`, das jQuery 3 entfernt hat; bis zum
  Migrate-Aus (5b, 17.09.) polierte das Netz den Alias drüber.  Seitdem
  starb JEDES Kontextmenü still im `update()` des Plugins — Kalender
  (Linksklick auf Show-Slots) wie Library (Rechtsklick: Preview/Delete/
  Edit/…).  Fix: `.andSelf()` → `.addBack()` (Alias seit jQuery 1.8).
  Der Fall war der 5b-Verifikation entgangen: Seiten luden fehlerfrei,
  Menüs wurden nicht geklickt — und die Automations-Klicks des
  Browser-Werkzeugs erreichen Hintergrund-Tabs unzuverlässig, weshalb
  das Symptom gestern wie eine Test-Eigenheit aussah.  Begleitender
  Sweep aller vendored Plugins nach weiteren entfernten jQuery-APIs:
  `$.browser`-Nutzer (blockUI, FixedColumns/Header, timepicker) deckt
  der seitenweite jquery-browser-shim ab, das `.live()` in
  preferences.js liegt in einem Kommentarblock, das in
  plupload.queue.min.js in einem nie betretenen rename-Zweig.  Live
  verifiziert: Kalender-Menü öffnet und bleibt offen („View"),
  Library-Menü zeigt Preview/Delete/Edit/Publish/Download.

- **Widgets: parameterloser /embed/player spielt wieder (2026-09-18,
  Punkt-12-Verifikation, `cd5ad1d`)** — Ohne `?stream=` blieb der
  Player-Modus leer und das Template renderte `this.settings.url = ;`
  (SyntaxError, tote Player-Hülle).  `stream` defaultet jetzt auf
  `auto` (derselbe Modus wie der generierte Embed-Code der Settings-
  Seite).  Begleitender Widget-Sweep: alle 15 Embed-Endpoints 200 ohne
  PHP-Fehler, alle Assets auflösbar, die vier JS-schweren Widgets ohne
  Konsolen-Fehler.

- **Logging: 530-MB/Tag-Warnungsflut gestoppt, eine Log-Senke, nächtlicher
  Log-Hausmeister (2026-09-18, Operator-Auftrag LOGGING, `8677c47`)** — Befund der
  Inventur: 2 GB im Log-Ordner, ~99 % Liquidsoap, doppelt geschrieben
  (eigene Datei + NSSM-stdout).  Seit 16.09. flutete der 24/7-Recorder
  beide Senken: `rec247_reopen()` läuft pro Frame und rief zweimal das
  in Liquidsoap 2.4 deprecatete `gettimeofday()` auf — je Aufruf eine
  WARNING-Zeile, 53 × 10-MB-Scheiben allein am 17.09.  Fixes: (1)
  `gettimeofday()` → `time()` im Generator (Test angepasst, 81 grün);
  (2) eine Senke — `settings.log.file.set(false)` im Template, stdout +
  NSSM-Rotation (10 MB) bleibt; der Pfad bleibt gerendert, damit eine
  Debug-Session den Schalter nur zurückdrehen muss; Operator-Hinweise
  (Preflight, Scheduler, Handbuch LOCAL_MACHINE + WEBSTREAMS ×4) zeigen
  auf die neueste stdout-Scheibe; (3) `scripts/log-janitor.ps1` +
  Task RASTATIME-LogJanitor (täglich 03:50, SYSTEM): rotierte Scheiben
  älter 7 Tage und unrotierte Singles über 50 MB wandern in
  `logs/archive/logs-YYYY-MM.zip` (gesperrte Dateien werden still
  übersprungen), Archive älter ~6 Monate gelöscht.  Sofort-Aufräumung:
  103 Dateien / ~1 GB → 6,2-MB-Archiv (Faktor ~160 — die Flut ist
  repetitiv).  Verbleibt: das gesperrte 1-GB-`liquidsoap.log`, das der
  Hausmeister nach dem nächsten PLAYOUT/LIQUIDSOAP-Neustart einsammelt.
  Restliche Schreiber sind Rundungsfehler (Apache access 0,3 MB/Tag,
  legacy 1 MB gesamt, Postgres 3 MB gesamt, Icecast 0).  **Wirksam nach
  PLAYOUT- und LIQUIDSOAP-Neustart** (regeneriert rastatime.liq); bis
  dahin flutet die Warnung weiter.

- **Audio-Vorschau: geplante Line-In-Slots erscheinen als Live-Eingang
  statt als kaputter Eintrag (2026-09-17, vermerkte Feature-Lücke,
  Operator-Go, `c65d0ca`)** — Der Popup-Player baute aus einem Line-In-Slot eine
  Zeile mit leerer Quelle: Klick lud `null` ins Audio-Element, und die
  Auto-Weiter-Kette blieb an der Zeile hängen.  Jetzt trägt die Zeile
  die Markierung „[live input]" (gedimmt, kursiv), die Infozeile erklärt
  „live input, no browser preview", ins Audio-Element wird nichts
  geladen, und Weiter/Zurück sowie das automatische Weiterschalten
  überspringen die Zeile.  Server unverändert (Typ 2 + leere Quelle
  waren schon da).  Live verifiziert an Instanz 1976 („Tascam 1-2").
  Handbuch LINE_IN §4 EN/DE/FR/ES.  Echtes Reinhören in den Eingang
  bräuchte einen eigenen Vorschau-Feeder — als 💡 im BACKLOG.

- **jQuery-UI-1.13-Politur: sichtbarer Dialog-Schließen-Knopf, dunkler
  Datepicker, blaue Ränder weg (2026-09-17, `707538d`)** — Der 1.13-Dialog lässt den
  Schließen-Knopf auf diesem Stack als nacktes `<button>` ohne
  Icon-Markup zurück (heller leerer Kasten) → direkt gestylt: dunkler
  runder Knopf mit weißem ✕, für jeden Dialog.  Der Datepicker war der
  letzte redmond-blaue Rest (die Juni-Umfärbung ließ die Tageszellen
  bewusst aus): dunkles Panel, dunkle Zellen, Auswahl in Brand-Orange,
  Heute in Bernstein.  `.ui-widget-content`-Rand entblaut.  Live
  verifiziert (Probe-Dialog + Add-Show-Datepicker).  Nicht reproduzierbar
  und geparkt: „Scheduled-Tracks-Dialog zu hoch" und „Add/Edit-Show zu
  hell" — beide Notizen stammen von vor dem dunklen Dialog-Theme vom
  31.08.

- **Backup Stufe 2: „Include media library“ kam nie bei der API an
  (2026-09-17, Operator-Befund beim Stufe-2-Test, `3a31f5b`)** — Die Seite schickte
  das Häkchen mit, aber die PHP-Proxy-Action `backup-folder` reichte nur
  den Ordner weiter; `local_backup_include_media` wurde nie gespeichert,
  der Lauf schrieb nur das ZIP (und die Checkbox sprang nach dem
  Speichern zurück).  Proxy reicht `include_media` jetzt durch; neue
  Endpoint-Tests decken den Schalter ab (14 Backup-Tests grün).  PHP
  live (kein OpCache).

- **Handbuch: das Import-Ordner-Kapitel beschrieb einen nie gebauten Ablauf
  (2026-09-17, `46c0ce3`)** — LOCAL_MACHINE §5 (EN/DE/FR/ES) erzählte von Staging-
  und `.failed`-Ordnern mit `.err`-Sidecars, rekursiven Unterordnern mit
  Album-Zuordnung und einem `LocalImportJob` im Worker-Dienst — nichts
  davon existiert.  Abschnitte und Fehlersuche neu geschrieben nach dem
  tatsächlichen Verhalten: `LocalImportScanTask` im PHP-Task-Manager
  (reitet auf Web-Anfragen, alle 300 s), nur Dateien direkt im Ordner,
  Ruhe-Prüfung 60 s, Verschieben nach organize, Löschen bei Fehlschlag,
  Besitz Scan-Now-Operator bzw. erster Admin.

- **Import-Ordner: halb geschriebene Dateien werden nicht mehr importiert
  (2026-09-17, Operator-Go nach der Netz-/FTP-Quellen-Evaluierung,
  `67db437`)** —
  Der 5-Minuten-Scan importierte, was gerade da war; eine Datei mitten
  in einer langsamen Kopie oder einem FTP-Upload wäre abgeschnitten
  verschoben und bei einem Fehlschlag samt Quelle GELÖSCHT worden.
  Ruhe-Prüfung in `LocalImportScanTask::scanOnce`: importiert wird nur,
  wessen mtime älter als 60 s ist (`QUIET_SECONDS`); jüngere Dateien
  zählt die Statuszeile als „settling" und der nächste Durchlauf nimmt
  sie mit.  Gilt auch für „Scan Now".  Handbuch LOCAL_MACHINE §5
  EN/DE/FR/ES, ARCHITECTURE §23.12-Hinweis.  PHP live (kein OpCache).

- **Einstellungs-Neustart: ein erfolgreicher Neustart hielt die nächste
  Änderung 30 Minuten zurück (2026-09-16, `4edc6ec`)** — Live: Ordner der 24/7-Aufnahme
  um 16:53 geändert → sofort übernommen; Bitrate 192 → 128 um 16:59:45
  gespeichert → erst um 17:24:00 übernommen.  Die 30-Minuten-Sperre in
  `_maybe_settings_restart()` (gedacht für fehlgeschlagene Versuche) zählte
  ab jedem Versuch, auch dem erfolgreichen.  Nach einem erfolgreichen
  Neustart wird der Zeitstempel jetzt gelöscht; Test
  `test_a_successful_restart_does_not_hold_the_next_change`.  Bitrate der
  Stundendateien per ffprobe bestätigt: `17-00.mp3` 192 kbit/s bis 17:24:01,
  `17-00.2.mp3` 128 kbit/s danach.  Aktiv nach PLAYOUT-Neustart.

- **Podcast-Episoden seit der Migration leer — PHP ohne CA-Bundle
  (2026-09-16, Doku + Maschinen-Konfiguration, `98dbded`)** — Befund beim Podcast-Test
  des Operators auf der neuen Bibliothekswurzel: Doppelklick auf einen
  Podcast → Lade-Symbol dreht endlos, DataTables meldet „Requested unknown
  parameter 'guid' for row 0".  Ursache: `/rest/podcast/<id>/episodes`
  liefert `[]`, weil SimplePie den RSS-Feed nicht lesen kann — PHP unter
  Windows bringt kein CA-Bundle mit (`cURL error 60: unable to get local
  issuer certificate`); letzter erfolgreicher Episoden-Import war der
  17.06.2026, also vor der Migration.  Mit `curl.cainfo` und
  `openssl.cafile` auf ein Bundle (`C:\\Tools\\PHP\\cacert.pem`, certifi
  oder curl.se) liefert der Feed 20 Episoden (Probe mit dem Apache-PHP).
  Kein Code-Fix; Doku INSTALL_APACHE §3.1, INSTALL §5.7 + Checkliste,
  MIGRATION §5.2.  Aktiv nach php.ini-Änderung + APACHE-Neustart.

- **24/7-Aufnahme: ein Neustart innerhalb der Stunde überschrieb die
  laufende Stundendatei (2026-09-16, `bfa216e`)** — Beim ersten automatischen
  Einstellungs-Neustart um 10:32 öffnete `recording_hourly` die Datei
  `10-00.mp3` neu und kürzte sie auf null; 10:00–10:32 waren weg (Teststunde).
  Erster Versuch `append=true` (`bfa216e`) wirkte nicht: der ffmpeg-Muxer
  kürzt die Datei trotzdem (Replikat `C:/Temp/optd/append_probe.py`, zweiter
  Lauf 10:46 → 10:32–10:46 erneut weg), ein nativer `%mp3`-Encoder fehlt dem
  Build.  Lösung: `rec247_path()` öffnet nie eine vorhandene Stundendatei,
  sondern schreibt in `<Stunde>-00.2.<ext>`, `.3.` … weiter (Replikat: drei
  Läufe → drei Teile, nichts gekürzt); das Cue-Sidecar bekommt `parts`
  (Datei, Erstellzeit, Offset je Teil), `audio_start` ist der erste Teil.
  Tests `test_liquidsoap_config.py`, `test_cue_writer.py` (`3cb5e33`).  Aktiv nach
  PLAYOUT-Neustart (der das geänderte Skript selbst übernimmt, siehe „Added").
  Live bestätigt 2026-09-16 12:37: PLAYOUT-Start 12:37:30 → Skript geändert →
  ruhiger Moment → LIQUIDSOAP wieder oben 12:37:34; `12-00.mp3` (12:00:00,
  54 MB ≈ 37,5 min) blieb unangetastet, `12-00.2.mp3` ab 12:37:32, Rotation
  13:00:00 normal.

### Security

- **PHP 8.3.33 → 8.3.36: PHP2Shell (2026-10-21, Operator-Go)** — Zwei
  kritische Lücken (CVE-2026-109618 OOM-Behandlung, CVE-2026-109619
  Altlasten einer früheren Anfrage im selben Prozess; CVSS 9,2,
  Codeausführung ohne Anmeldung, auch php-cgi betroffen) an einer öffentlich
  erreichbaren Station.  Sofort-Notbehelf `session.upload_progress.enabled
  = Off` (Operator), dann der Windows-Build 8.3.36 NTS x64 (SHA256 gegen die
  offizielle Liste geprüft) neben dem alten entpackt, `php.ini` +
  `cacert.pem` übernommen, CLI/CGI, Module, App-Bootstrap mit DB,
  Show-Formular, gettext und HTTPS getestet, Ordner getauscht
  (`C:\Tools\PHP-8.3.33` bleibt als Rückfall).  Live: alle php-cgi aus
  8.3.36, Seiten/REST/Widgets/Feed wie erwartet, Konsole und Logs ohne
  Fehler.  Vorher keine Einbruchsspuren (Webroot unverändert, keine
  Kindprozesse von php-cgi, keine neuen Aufgaben).  Nebenbefund: 10
  verwaiste php-cgi.exe früherer Apache-Läufe (seit 08.10.) beendet - sie
  hielten die alte ini und Dateisperren.  Upgrade auf 8.5: BACKLOG,
  2026-10-22.

- **Line-In-Feeder-Log ohne Icecast-Quellpasswort (2026-10-21)** — ffmpeg
  schrieb seine Info-Zeile „Output #0 … to 'icecast://source:…@…'" samt
  Passwort nach `logs/ffmpeg-linein-capture.log`; jetzt `-hide_banner
  -loglevel error -stats` (Fortschrittszeile bleibt für den Wächter) und
  die eigene `cmd:`-Kopfzeile maskiert das Passwort.  Wirksam nach
  PLAYOUT-Neustart; das bestehende Log enthält den Wert noch.  Commit 1b99295.
- **Legacy PHP dependencies: phpseclib 3.0.52 -> 3.0.57, symfony/yaml 5.4.45
  -> 5.4.53 (2026-10-10, first Composer audit on the machine)** - five
  advisories in two packages (phpseclib X25519 private-key recovery and
  X.509 SSRF, medium; three symfony/yaml parser DoS, low), both updated
  within the pins, audit clean afterwards.  The vendor tree held git-sourced
  checkouts owned by another Windows user; composer aborted the batch and
  the legacy PHP app answered 500 from 11:52 to 12:32 (Apache error_log:
  PHP fatal on the phpseclib bootstrap on every request, including the
  playout's stats push every two minutes and a bot scan at 12:17) until both
  folders were replaced by dist installs (--prefer-dist); the playout and the
  streams were not affected.  Commit: 280904d.

- **Brute-Force-Paket (c): Gründe, Sperrliste mit Entsperren, Firewall-Wächter
  (2026-10-06, Operator-Go)** — (1) der Legacy-Check `check-live-stream-auth`
  nennt den Ablehnungsgrund im Header `X-Rastatime-Auth-Reason` (`no-show`,
  `not-host`, `bad-password`); der Playout zählt nur `bad-password` für die
  Harbor-Sperre — ein DJ, der sich vor Sendungsbeginn einwählt, wird
  abgewiesen, aber nie gesperrt (Stolperstein aus Paket (a)/(b)).  (2)
  Playout-Endpoints `GET /dj-auth/blocks`, `POST /dj-auth/unblock` auf dem
  Loopback-Listener (`RejectThrottle.snapshot()/unblock()`).  (3) System
  Status → „Gesperrte Adressen": `Application_Model_BlockedAddresses` führt
  Web-Login (Adresse/Benutzer, `LoginAttempts::listWindows()`), Harbor und
  Firewall-Regeln `RASTATIME-Block <ip>` zusammen (`systemstatus/blocked-
  addresses` JSON, `systemstatus/unblock-address` POST+CSRF, Apache läuft als
  LocalSystem → PowerShell darf Regeln lesen/entfernen), JS
  `status/blocked-addresses.js` (30-s-Refresh, Entsperren-Knopf), 17 Strings
  ×4.  (4) `infra/scripts/rt-blocks.ps1` (Liste/Entsperren in der PowerShell)
  und `infra/scripts/rt-firewall-watch.ps1` (Aufgabe alle 5 min: 50 × 4xx in
  10 min, 3 Scanner-Pfade oder 5 falsche DJ-Passwörter → 24-h-Regel, LAN
  nie, Ablauf räumt sich selbst, Log `firewall-watch.log`); Trockenlauf über
  48 h fand 9 Scanner, den Operator-Testzugriff nicht.  Tests 55 passed
  (Playout), CLI-Probe Liste/Entsperren.  Handbuch USERS_AND_ROLES §8 ×4,
  Architektur §23.53 Addendum.  Wirksam: Legacy sofort; Playout-Endpoints
  und Grund-Auswertung nach PLAYOUT-Neustart; Wächter nach Registrierung
  der Aufgabe (Operator).  `7bb67a7`.  Nachtrag (Operator 2026-10-06): die Schwellen stehen als Tooltip
  (`.help_icon` + rtTooltip) am Titel „Blocked addresses" statt als Absatz.
- **Brute-Force-Schutz für den öffentlichen Login und die DJ-Einwahl
  (2026-10-06, Operator-Go, Schwellen 10/15/15 · 20/60/5 · 5/10/15)** —
  Befund nach dem Go-Live: Scanner trafen die Seite binnen Stunden, der
  Legacy-Login zählte Fehlversuche je IP (`cc_login_attempts`) und je
  Benutzer (`cc_subjs.login_attempts`), wertete sie aber nie aus, und das
  IP-INSERT schrieb den Platzhalter `':ip'` als Text (Tabelle seit Monaten
  leer).  Neu: Legacy-Migration 0064 (`cc_login_attempts.last_attempt`,
  `cc_subjs.login_attempt_at`), `Application_Model_LoginAttempts` mit
  festem Fenster je Adresse (`blockedSecondsForIp/ForUser`, Zähler startet
  außerhalb des Fensters neu), `Subjects::increaseLoginAttempts` mit
  Zeitstempel; `LoginController` antwortet gesperrten Adressen/Namen vor
  jeder Passwortprüfung mit **429 + Retry-After** und Hinweis („Too many
  failed login attempts …", ×4 Kataloge), loggt mit Adresse.  Je Benutzer
  nur eine weiche Bremse (20 in 60 min → 5 min), damit Dauerfeuer auf
  einen Admin-Namen ihn nicht aussperrt.  Playout `dj_auth.RejectThrottle`:
  5 Ablehnungen je Adresse in 10 min → 15 min Abweisung ohne Rückfrage an
  die Web-App, Annahme löscht den Zähler (In-Memory).  Schwellen in
  `constants.php` (`RASTATIME_LOGIN_*`) und `RejectThrottle`.  Live geprobt
  (127.0.0.1, 12 Fehlversuche: 10 × 200, dann 429/Retry-After 900, Seite
  rendert, Logzeile), Tests `test_dj_auth_throttle.py` (5) + bestehende
  dj-auth-Tests (15 passed).  Handbuch USERS_AND_ROLES §8 ×4, Architektur
  §23.53 (0.66).  Web-Teil sofort aktiv (PHP), Harbor-Teil nach PLAYOUT-
  Neustart.  Firewall-Wächter (c) folgt als eigenes Paket.  `01cf8a5`.
- **CSRF-Prüfung gehärtet, wirkungslose Token-Rotation entfernt (2026-09-10,
  Arbeitsreihenfolge Punkt 3, Operator-Go „kleine Form", `7f51156`)** — Befund beim
  Lesen: das ACL-Plugin würfelte bei jedem fehlgeschlagenen REST-CSRF-Check
  einen neuen Session-Token, aber `PageLayoutInitPlugin::_initCsrfNamespace()`
  schließt die Session in `routeShutdown` schreibend, bevor der `preDispatch`-
  Hook läuft — die Rotation landete nur im Speicher des abgebrochenen Requests
  und persistierte nie.  Der im BACKLOG beschriebene Effekt („ein Fehlschlag
  vergiftet alle offenen Tabs bis zum Reload") existierte also nicht; live
  bewiesen (Brave, eingeloggte Sitzung, `PUT /rest/media/999999999`): zwei
  falsche Tokens → 401, danach der echte Token → der Request erreicht den
  Controller.  Änderungen: (1) Rotation entfernt; die 401-Warnung nennt jetzt
  Methode, Pfad, `Origin`, `Sec-Fetch-Site` und ob der Token fehlte oder
  falsch war (Sec-Fetch-Header senden Browser nur an HTTPS/localhost, im
  Studio-LAN über HTTP bleibt das Feld leer, der Origin genügt).  (2)
  `SecurityHelper::verifyCSRFToken` vergleicht mit `hash_equals` und lehnt
  fehlende, leere oder nicht-string Tokens auf beiden Seiten ab — das alte
  `==` hätte `null == null` durchgewinkt (Session ohne Token + Request ohne
  Token).  (3) `PluploadController::uploadAction` nutzt dieselbe Prüfung statt
  eines eigenen `==`.  Live nach dem Patch: falsch, fehlend, numerisch → 401,
  echter Token → durch.  Nebenbefund, separat im BACKLOG: `PUT /rest/media/<id>`
  mit nicht existierender ID antwortet 500 statt 404 (PHP-`Error` aus
  `CcFiles::updateFromArray`, vom `catch (Exception)` nicht gefangen).  Kein
  Neustart nötig (PHP ohne OpCache, sofort live).

### Removed

- **jQuery-Migrate-Netz + Legacy-JS-Assets entfernt — der ?jq3-Schalter ist
  Geschichte (2026-09-17, Bewährungs-Signal des Operators nach drei ruhigen
  Monaten auf dem jQuery-3-Standard, `3d02d50`)** — Raus: jquery-migrate 3.5.2,
  jQuery 1.8.3, jQuery UI 1.8.24 (+ totes 1.8.18-Custom), redmond-1.8-Theme
  (images/ bleibt — zwei Stylesheets nutzen die Icon-Sprites), DataTables-
  1.9-Kern, 2012er ColVis/ColReorder samt css/datatables-Baum, 16
  assets.json-Einträge und die gesamte Flag-Logik.  Vorher behoben: das
  Artwork-Drag-and-drop der Library nutzte das in jQuery 3 entfernte
  `$.event.props` (ohne Migrate wäre library.js komplett gebrochen) —
  jetzt `event.originalEvent.dataTransfer`.  Drei Seiten, die den
  1.9-Kern noch direkt luden (Upload, Tracktypes, Users), laden 1.13.
  Der `rt-jq3`-Body-Marker bleibt fest (CSS/Tabellen-Code hängen daran).
  Live verifiziert: Showbuilder, Kalender, Users, Upload, Tracktypes ohne
  Migrate und ohne Konsolen-Fehler.

- **FullCalendar-1.5-Fork entfernt — FC6 ist die einzige Kalender-Engine
  (2026-09-17, Bewährungs-Signal; FC6 Standard seit 2026-06-01, `ce36765`)** — Raus:
  der handgepatchte 2012er Fork (`js/fullcalendar/` samt Zeitzonen-Patches),
  `css/fullcalendar.css`, der `?fc6`-Rückfall, der FC1.5-Zweig in
  `createFullCalendar()` (jetzt lauter Wächter) und die fünf FC1.5-
  Callbacks in full-calendar-functions.js; dayClick/windowResize/
  addQtipsToIcons bleiben (FC6 ruft sie direkt).  Kalender live
  verifiziert (31 Events, FC6-Toolbar, keine Fehler).  Die zurückgestellte
  Screenshot-Aktualisierung des Handbuchs entfällt: das Kalender-Kapitel
  enthält keine Screenshots.

- **Scheduler-Poll-Rückfall des Webstream-Wächters entfernt (2026-09-15,
  Operator-Go nach der ruhigen Woche seit 2026-09-09, `de822e4`)** — Der Wächter läuft seit
  2026-09-07 als Frame-Zähler in Liquidsoap; der Telnet-Poll von 2026-09-06
  blieb als Rückfall (`RASTATIME_WEBSTREAM_WATCHDOG=scheduler`) und als
  Notnagel für eine ältere geladene .liq.  Kriterien geprüft: kein `upstream
  stalled`; ein regulärer Reap (14.09. 08:15 direkt nach dem Slot-Ende, der
  Eingang hatte sich selbst neu verbunden); 15 Webstream-Starts, 14 in ≤ 3 s
  dekodiert, einer in 8 s (11.09. 17:06: erster Verbindungsversuch zur Cloud
  fehlgeschlagen, zweiter 3 s vor Slot-Beginn, pünktlich auf Sendung);
  Nacht-Neustarts am 12./13.09. sauber, sonst wegen Instanzalter korrekt
  ausgelassen.  Entfernt: die Maschinen-Einstellung und
  `_webstream_watchdog_mode` in `__main__`; im Scheduler der Modus-Schalter,
  der Timer-Poll (`_start/_stop/_arm_webstream_watchdog`,
  `_webstream_watchdog_tick`, `_reconnect_stalled_webstream`) und die Probe
  „hat die geladene .liq den internen Wächter"
  (`_liquidsoap_has_internal_watchdog`,
  `LiquidsoapPlayoutEngine.webstream_watchdog_present`); im Renderer der
  Parameter `webstream_watchdog_in_liquidsoap` samt Reaper-only-Stub — der
  Standard-Render bleibt byte-gleich (Vorher/Nachher-Vergleich).  Die
  Telnet-Kommandos `webstream.ready` und `webstream.watchdog` bleiben als
  Diagnose.  Tests: `test_scheduler_webstream_watchdog.py` gelöscht,
  `test_webstream_watchdog_in_liquidsoap.py` auf Regressionsschutz umgebaut.
  Handbuch WEBSTREAMS EN/DE/FR/ES, ARCHITECTURE 0.32 (§23.31).  Wirksam nach
  PLAYOUT-Neustart, LIQUIDSOAP unberührt.

- **Legacy-mpv-Engine gelöscht — Liquidsoap ist die einzige Playout-Engine
  (2026-09-10, Arbeitsreihenfolge Punkt 15, Operator-Go, `2590cf2`)** — Seit dem
  Phase-D-Cutover (2026-05-28) lief PLAYOUT ausschließlich mit
  `streaming_handled_externally=True`; der mpv-Pfad (libmpv-Monitor plus
  drei FfmpegStreamer-Subprozesse für die Icecast-Ausgänge, Icecast-Admin-
  `killsource`, Hot-Reload der Stream-Ausgänge, Listener-Zugangsdaten für
  das /main-/show-Relais) war seit Monaten toter Code mit einem `if` an
  jedem Scheduler-Einstieg (~1.600 Zeilen).  Gelöscht: `engine/mpv_engine.py`,
  `engine/ffmpeg_streamer.py`, `tests/engine/test_ffmpeg_streamer_gain.py`;
  in `playout_scheduler.py` alle `streaming_handled_externally`-Zweige,
  `_start_streamers`/`_stop_streamers`, `_reload_stream_outputs_if_changed`,
  `_kick_icecast_source`, `_build_icecast_input_url`,
  `set_listener_credentials` (Konstruktor ohne `stream_outputs`,
  `read_stream_outputs`, `streaming_handled_externally`); in
  `source_switcher.py` der Icecast-`listmounts`-Poller und der
  `engine_kind`-Parameter von `start_listener`; in `__main__.py` die
  Engine-Auswahl samt Deprecation-Warnung und
  `_read_internal_listener_credentials` (der Schlüssel
  `stream.internal_listener` in libretime.conf bleibt für die PHP-Seite).
  `ffmpeg_linein_capture.py` bleibt — es ist seit Option B (2026-09-03)
  der aktive MME-Feeder-Pfad jedes geplanten Line-Ins.  Verhalten:
  `RASTATIME_PLAYOUT_ENGINE` wird weiter gelesen, akzeptiert aber nur
  `liquidsoap` (fehlend = liquidsoap; alles andere bricht den Start mit
  CRITICAL ab, `_require_liquidsoap_engine`); `RASTATIME_MPV_PATH` und
  `RASTATIME_MPV_LOG_LEVEL` sind wirkungslos.  Der DJ-Kick („Cancel Show",
  `/disconnect-source`, gelöschte Show bei aktiver Show-Quelle) geht jetzt
  per Telnet an den Harbor in Liquidsoap (`master_dj.stop`/`show_dj.stop`;
  `LiquidsoapPlayoutEngine.dj_kick`, `LiquidsoapTelnetClient.harbor_stop`)
  — der bisherige Icecast-`killsource` konnte einen Harbor-DJ gar nicht
  erreichen.  Zwei mpv-förmige Restpfade wurden dabei korrigiert: der
  Neustart-Callback der Line-In-Capture (Watchdog) hätte die Listen-URL
  per `engine.play` in die Request-Queue geschoben und bewaffnet jetzt den
  `input.http`-Begleiter (`linein_start_http` + Gate); der Webstream-Resume
  nach DJ-Off tat dasselbe und ruft jetzt `webstream_start` + Gate +
  Wächter (in der .liq antwortet `webstream.start` bei gleicher URL
  „already started", eine laufende Quelle bleibt unangetastet).  Tests: elf
  Legacy-Tests entfernt, Fixtures ohne Engine-Flag; neu
  `test_main_engine_env.py`, `test_scheduler_dj_kick.py`, `dj_kick`/
  `harbor_stop` in den Engine-Tests, Capture-Restart- und Webstream-
  Resume-Tests (Backend inkl. Engine-Tests 563 bestanden / 2 übersprungen,
  Unit 105).  Doku: Handbuch SETTINGS §6 (nur noch Liquidsoap), LINE_IN,
  WEBSTREAMS, RECORD_PER_HOUR, RECORD_PER_SHOW in EN/DE/FR/ES; README,
  CLEANUP_INVENTORY, Operator-Doku, Systemstatus-Text, .liq-Template-
  Kommentare.  Aktiv nach PLAYOUT-Neustart; rastatime.liq wird dabei nur
  wegen geänderter Kommentare neu gerendert (ein LIQUIDSOAP-Neustart ist
  dafür nicht nötig, der nächste geplante Neustart übernimmt sie).

### Added

- **DJ-Logins: die Oberfläche wird zur Wahrheit (2026-09-10, Operator-Go
  Option 2, `fec9df9`)** — Bisher akzeptierten die Liquidsoap-Harbors nur Benutzer
  `source` mit den statischen Passwörtern aus `stream.harbor` in
  libretime.conf; die Master-Source-Zugangsdaten aus Settings → Streams
  und die per-Show-Logins wurden nicht benutzt, und die Settings-Seite
  zeigte Port 8000 statt des Harbor-Ports 8001 (BUTT-Login schlug fehl).
  Jetzt: (1) Beide Harbors bekommen `auth=rastatime_dj_auth(...)`
  (`_render_dj_auth_function`): jeder Login-Versuch wird per POST an
  PLAYOUTs Listener `/dj-auth` gemeldet; `ok` akzeptiert, `denied` lehnt
  ab, alles andere (PLAYOUT nicht erreichbar — `http.post` wirft dann
  nicht, sondern liefert einen leeren Body — oder `error`) fällt auf die
  statische Prüfung `source` + Harbor-Passwort zurück.  (2) PLAYOUT
  (`dj_auth.DjAuthenticator`) fragt die bestehende Legacy-Prüfung
  `check-live-stream-auth` (POST, `general.public_url` bzw.
  `RASTATIME_DJ_AUTH_WEB_URL`): Master = Settings → Streams → Master
  Source; Show = die gerade laufende Show, registrierter Host oder
  Custom-Login aus „Live Stream Input"; keine laufende Show → abgelehnt.
  200 + `icecast-auth-user: 1` = ok, 401 = denied, sonst error.
  Passwörter erscheinen in keinem Log.  (3) Harbor-Ports und -Mounts
  kommen aus `stream.inputs.main/show` in libretime.conf — genau die
  readonly-Felder von Settings → Streams (`_read_harbor_inputs`; ein
  Icecast-Port wird mit Warnung durch 8001 ersetzt); libretime.conf auf
  8001/main und 8001/show gesetzt, `libretime.conf.example` dokumentiert.
  Replikat: akzeptiert/abgelehnt/Fallback in vier Runden; Legacy-Endpunkt
  live mit falschen Daten geprüft (401 → denied).  Tests
  `test_harbor_dj_auth.py` (inkl. `--check`), `test_dj_auth.py`,
  `test_main_harbor_inputs.py`.  Handbuch STREAMS EN/DE/FR/ES.  Aktiv
  nach PLAYOUT- und LIQUIDSOAP-Neustart.
- **Geplanter LIQUIDSOAP-Neustart für 24/7-Programm: an der Titelgrenze,
  Auslöser Intervall/Speicher, Icecast-Standby-Fallback ohne
  Hörer-Trennung (2026-09-09, Operator-Go a+b, `1362634`)** — Mit durchgehendem
  Programm fand der Nacht-Neustart nie einen ruhigen Moment und entfiel
  (Speicher wächst 150–180 MB/h, nach Tagen unkontrollierter Absturz).
  (1) Auslöser (`NightlyRestartPolicy.reason_due`): Fenster ab 04:00
  (`RASTATIME_LIQUIDSOAP_NIGHTLY_RESTART`), alle N Tage nach Prozessalter
  (`RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS`, Standard 1, 0 = aus), weiche
  Speicher-Schwelle im Fenster (`RASTATIME_LIQUIDSOAP_RESTART_AT_MB`,
  Standard 1536), harte Schwelle jederzeit
  (`RASTATIME_LIQUIDSOAP_RESTART_HARD_MB`, Standard 3072); Prozessalter und
  Speicher je Scheduler-Zyklus per `liquidsoap_process_info`; Fehlversuche
  30 min gedrosselt.  (2) Ausführung: ruhiger Moment → sofort wie bisher;
  sonst führt `_on_file_start` den Neustart zwischen zwei Datei-Titeln aus
  (Webstream/Line-In auf einer Seite → nächste Grenze), Bleibt-oben-
  Prüfung dann asynchron.  (3) Standby-Fallback: PLAYOUT rendert
  `standby.liq` (`render_standby_liq`: gleiche Encoder, Mounts `-standby`,
  Stille oder `RASTATIME_STANDBY_AUDIO`-Loop, kein Telnet), Dienst
  RASTATIME-STANDBY (`config/nssm-install-standby.ps1`), `icecast.xml`
  mit `fallback-mount`/`fallback-override` für /rastatime, -aac, -ogg:
  Icecast schiebt die Hörer während des Neustarts auf den Standby-Mount
  und zurück, niemand wird getrennt.  Tests
  `test_planned_restart_triggers.py` (13), `test_standby_render.py` (4);
  Handbuch „Lokale Maschine" EN/DE/FR/ES; Architektur 0.26.  Aktiv:
  Standby-Dienst installieren, Icecast einmal neu starten (einmalige
  Trennung), PLAYOUT neu starten.  Nachtrag: PLAYOUT prüft bei jedem
  Render `icecast.xml` gegen die Stream-Outputs
  (`icecast_mounts_without_fallback`, `RASTATIME_ICECAST_CONFIG_PATH`) und
  warnt im Log vor öffentlichen Mounts ohne Standby-Fallback — die
  Standby-Seite folgt Umbenennungen von selbst, Icecasts Fallback-Blöcke
  nicht.

- **Liquidsoap-Prozesshygiene auf Windows: automatische Neustarts und
  Watchdogs (2026-09-05, Operator-Go, `1dbeb71`)** — Drei Ergänzungen
  aus der Untersuchung des Speicherlecks und des Geräteindex:
  1. **Boot-Fenster-Neustart:** Ändert PLAYOUTs Render die `rastatime.liq`
     innerhalb von 10 min nach dem Hochfahren, startet PLAYOUT
     RASTATIME-LIQUIDSOAP selbst neu (`nssm restart`, LocalSystem) —
     die Instanz vom Boot lief bisher mit der Datei vom Vortag
     (Boot-Race; am 2026-09-05 11:15 starb Instanz #1 an einem
     veralteten Geräteindex).  `RASTATIME_LIQUIDSOAP_BOOT_RESTART=0`
     schaltet ab.
  2. **Nächtlicher Neustart im ruhigen Fenster:** ab 04:00
     (`RASTATIME_LIQUIDSOAP_NIGHTLY_RESTART`, `HH:MM` oder `off`) startet
     der Scheduler LIQUIDSOAP einmal täglich neu — nur wenn nichts auf
     Sendung, nichts vorgewärmt und kein Titel in den nächsten 5 min;
     vorher Re-Render, danach Telnet-Warten und Gate-Reset.
     Schutznetz gegen das verbleibende `Unix.select`-Leck.
  3. **Preflight-Warnungen** im Dashboard-Banner:
     `liquidsoap_memory_high` (private Bytes über
     `RASTATIME_LIQUIDSOAP_MEMORY_WARN_MB`, Default 2048, Fehler ab dem
     Doppelten) und `main_output_session_missing` (kein Liquidsoap-
     Prozess älter als 90 s hält eine Core-Audio-Session auf dem
     gewählten Main-Output-Endpunkt; pycaw/comtypes im Playout-venv).
     Handbuch „Lokale Maschine" in vier Sprachen, Architektur 0.22 §23.27.

- **Nahtlose Eingangswechsel: Bus-Gates, Übergangsfunktionen,
  Vorwärmen — „Paket 2" (2026-09-04, Operator-Go, Leitlinie
  „Seamless-Mix")** — Nach Paket „Line-In-Latenz" blieben 2 s Stille am
  Slot-Anfang und 2 s verlorener Rest am Slot-Ende.  Beides adressiert:
  1. **Gates im Bus-Switch** (`webstream_live`, `linein_live`,
     `interactive.bool`, Default true): Pypo kann eine Quelle mit
     geschlossenem Gate verbinden und puffern (kein vorzeitiges
     Auf-Sendung-Gehen) und sie per `var.set` am Slot-Start öffnen
     bzw. am Slot-Ende schließen.
  2. **Übergangsfunktionen** (`switch(transitions=…)`): Wechsel
     zwischen Webstream-, Line-In- und Scheduled-Arm laufen über
     `bus_transition` — Crossfade D > 0: `fade.out(old, D)` +
     `fade.in(new, D)`; D = 0: **Ducking**, neue Quelle sofort voll
     (50-ms-Rampe, klickfrei und typgleich), alte blendet über 1 s
     darunter aus.  DJ-Arme bleiben sofort.  Isoliert verifiziert
     (zwei Sinus-Quellen, Gate per Telnet, Spektralanalyse der
     Aufnahme): beide Formen wirken am Umschaltpunkt, nicht erst nach
     `transition_length`.
  3. **Haus-Crossfade aus Settings → General**: `default_crossfade_duration`
     (cc_pref, per ORM beim Render gelesen) ist jetzt primäre Quelle für
     Queue-Crossfade, Bus-Übergänge und Drain; die Env-Var
     `RASTATIME_LIQUIDSOAP_CROSSFADE_SECONDS` ist nur noch Fallback.
     **Achtung:** Das Feld stand auf 0 — vor dem Neustart auf den
     gewünschten Wert setzen (Operator: 1 s).
  4. **Vorwärmen** (`PREPARE_LEAD_SECONDS` = 10): Prepare-Timer starten
     Capture + `linein_http` bzw. `webstream_start` bei geschlossenem
     Gate; am Slot-Start öffnet nur das Gate → Startlücke ~0.  Kein
     Vorwärmen, wenn ein Line-In auf Sendung ist (ein Capture), ein
     Webstream spielt (eine Quelle) oder die Zeile keinen Gerätenamen
     hat.  Verschwindet ein vorgewärmtes Item beim Refresh, wird es
     zurückgebaut.
  5. **Freigabe mit Drain**: Slot-Ende und Nachfolger schließen nur das
     Gate (der Bus blendet aus), Capture + Quelle werden erst nach
     Übergangslänge + 0,5 s gestoppt — Generation-Zähler verhindern,
     dass ein alter Drain eine neuere Quelle killt.  Startup öffnet
     beide Gates.
  Commits `eabf798`, `b92c08a`, `1a150a0`, `6820158`.  Manuals (LINE_IN,
  WEBSTREAMS, SETTINGS) in vier Sprachen; Architektur 0.21 / §23.26.
  **Live-Abnahme 2026-09-04 19:50–20:22** (sechs Shows: Line-In →
  Line-In gleiches Gerät → Jingles + BBC + Showteaser → Cloud-Stream →
  gleicher Cloud-Stream → Line-In; Crossfade 1 s), Ohr + Monitor, alle
  Übergänge vom Operator abgenommen: Line-In vorgewärmt **0,15 s**
  Startlücke (vorher 2 s), gleiches Gerät nahtlos, Line-In → Jingle mit
  hörbarem Nachlauf unter dem Jingle, BBC und Cloud-Stream sofort auf
  Sendung (vorher 5–9 s), Showteaser pünktlich mit BBC-Ausklang
  darunter, Slot-Ende mit Nachlauf.  Zwei Nachbesserungen daraus
  (`59c8e8f`, siehe Fixed): Vorwärmen bei Refresh im 10-s-Fenster, und
  gleicher Stream → gleicher Stream ohne Dip.  Die drei offenen
  Test-Themen wurden am 2026-09-05 untersucht (Ergebnisse im BACKLOG):
  der Cloud-Stream stallt in jedem Modus (Upstream, nicht das
  Vorwärmen); „Latency is too high" ist das Zeichen eines
  funktionierenden WASAPI-Ausgangs gegen `sync="cpu"`; „possible source
  leak" ist die Warnschwelle 50 bei 50–63 Quellen während Übergängen.
  Dabei gefunden: ein echtes Speicherleck von ~5 KB pro `Unix.select`
  (OCaml-4.14-Windows-Build, Duppy-Scheduler, savonet #1122) und die
  Instabilität des PortAudio-Geräteindex (Main Output lag nach dem
  Reboot auf der Realtek-Buchse) — beides mit Optionen im BACKLOG.

### Fixed

- **Main Output: Liquidsoap öffnet den Tascam-Ausgang nur noch einmal pro
  Prozess — keine Abstürze und keine stillen Fehlleitungen mehr nach einem
  Pufferleerlauf (2026-09-14, Operator-Go Variante B, `9b0aa3e`)** — Befund: der 2-s-Puffer
  vor `output.portaudio` lief durch Taktdrift (Tascam ≈ 50 ppm schneller als die
  Haupt-Uhr) alle 10–12 h leer; mit `fallible=true` stoppte der Ausgang dabei
  und öffnete das Gerät nach dem Nachfüllen neu.  PortAudio zählt die Geräte
  nur beim Prozessstart, der Audio-Endpunkt des DELL-Monitors kommt und geht
  mit dem Bildschirm.  War die Liste beim Wiederöffnen kürzer, beendete sich
  Liquidsoap („device ID out of range" → `Invalid_argument("option is None")`,
  Exit 2, NSSM-Neustart; 2026-09-07 21:44, 09-08 20:22, 09-09 16:36, 09-14
  03:51); war sie anders, öffnete der Ausgang ohne Fehler ein falsches Gerät
  (2026-09-10 21:38, Start nach dem Reboot mit kurzer Liste — Main-Output-
  Warnung rund 30 h bis zum Nacht-Neustart).  Jetzt: (1)
  `output.portaudio(fallible=false, …, mksafe(id="portaudio_safe",
  bus_for_portaudio))` — bei Leerlauf spielt Stille, der Ausgang stoppt nie und
  öffnet das Gerät nie neu; fehlt `mksafe`, verweigert Liquidsoap den Start
  („That source is fallible"; `--check` erkennt das nicht, deshalb der
  Render-Test `test_local_output_bridge.py`).  (2) Die Brücke ist
  `buffer.adaptative(id="portaudio_buffer", buffer=2.0, limit=1.001)`: eine
  Tempoanpassung von höchstens 0,1 % gleicht die Drift aus, die 2-s-Lücken am
  Tascam entfallen.  Die Funktion ist in 2.4.4 als experimentell markiert,
  deshalb schaltet die Maschinen-Einstellung
  `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_ADAPTIVE=false` auf den festen `buffer()`
  zurück (weiter mit `mksafe`); PLAYOUT loggt die Wahl bei jedem Rendern.
  Laufzeitprobe `C:/Temp/optd/bridge_probe.py` (Realtek-Gerät, Stille,
  erzwungener Leerlauf): beide Brücken starten, laufen leer, der Ausgang stoppt
  nicht; ohne `mksafe` kein Start.  Handbuch LOCAL_MACHINE EN/DE/FR/ES,
  ARCHITECTURE 0.31 (§23.30).  Aktiv nach PLAYOUT- **und** LIQUIDSOAP-Neustart.

- **Playout History: `HistoryService::getSqlTypes()` bildet DATETIME jetzt auf
  `timestamp` ab (2026-09-10, Arbeitsreihenfolge Punkt 4, `cdc8f0b`)** — der bisherige
  Cast-String `datetime` existiert in PostgreSQL nicht (gegen die Datenbank
  geprüft: `SELECT NULL::datetime` scheitert, `::timestamp` nicht).  Latent,
  weil die einzigen DATETIME-Felder der Vorlagen (`starts`/`ends`) Pflicht-
  felder sind, die die Cast-Schleifen überspringen, und der Vorlagen-Editor
  keine neuen DATETIME-Felder anbietet — ein künftiges Feld hätte den
  History-Feed mit einem SQL-Fehler abgeschossen.  Einzeiler, sofort live.

- **REST `PUT /rest/media/<id>` mit unbekannter ID: 404 statt 500 (2026-09-10,
  Nebenbefund des CSRF-Live-Beweises, `7993bfe`)** — `CcFiles::updateFromArray()` warf für
  eine unbekannte ID zwar `LibreTimeFileNotFoundException`, markierte im
  `catch` aber `$file->setDbImportStatus()` auf `null` — ein PHP-`Error`, den
  das `catch (Exception)` in `MediaController::putAction` nicht fängt, also
  eine HTML-500-Seite.  Jetzt wird nur eine existierende Zeile als
  fehlgeschlagener Import markiert, die Ausnahme trägt die ID im Text, und
  der REST-Aufruf antwortet `404 ERROR: Media not found.` (live geprüft:
  PUT und DELETE auf ID 999999999).  Sofort live, kein Neustart.

- **Cue-Sheet: kein überzähliger „end"-Marker mehr bei überholtem STOP,
  Marker tragen die Item-Identität (2026-09-10, Operator-Go, `2b208a0`)** —
  `_on_stop` schrieb `cue_item_end` vor dem Ownership-Re-Check; gewann
  der Nachfolger das Rennen (bei jedem Datei→Datei-Übergang), landete
  der Marker ~30 ms hinter dessen `start` als „end" seines Typs.  Der
  Marker wird jetzt erst nach dem Re-Check geschrieben (ein überholter
  STOP schreibt nichts; der `start` des Nachfolgers impliziert das
  Ende), und `start`/`end` beider Seiten tragen `item` = Schedule-Row-ID
  (`CueWriter.item_end(kind, **meta)`), damit ein späterer Leser Paare
  bilden kann.  Tests `test_cue_marker_ownership.py`,
  `test_cue_writer.py`.  Aktiv nach PLAYOUT-Neustart.  **Nachbesserung
  (Testfolge 11:00, Übergang BBC → Teaser 11:16:08):** der Marker stand
  zunächst zwischen Re-Check und Reset; `CueWriter.item_end` liest dabei
  die 24/7-Konfiguration (DB-Roundtrip), und in dieses Fenster fiel der
  Bookkeeping-Wechsel des Nachfolgers, den der Reset dann löschte — beim
  nächsten Refresh „Catch-up" des laufenden Teasers (unhörbar dank der
  Same-URI-Idempotenz des Engines, aber 28 s falscher Zustand).  Jetzt:
  Re-Check, Reset, danach der Marker.
- **Webstream-Eingang: frische Quelle pro Slot statt Wiederverwendung
  (2026-09-08, Operator-Go „Plan A", `1eb8713`)** — Phase D am 2026-09-08 (drei
  Cloud-Slots, ein BBC-Slot): zwei Starts dekodierten erst nach 48 s und
  97 s, der BBC-Slot kam nie auf Sendung; danach hing jeder Start an der
  Produktionsinstanz über 90 s in „starting" oder „polling", ein Stop
  in „stopping", und eine BBC-Zombie-Verbindung blieb ohne gestarteten
  Zustand zurück (`ffmpeg_io.ml:121 Assertion failed`: der Verbindungs-
  Task lief erst beim zweiten Weckbyte doppelt).  Ursache: `input.http`
  verbindet über einen Duppy-Async-Task, dessen Weckbyte-Pipe auf dem
  Windows-Build unter normaler Last unzuverlässig ist — Replikate: ohne
  Last 12/12 Starts in 3,7 s; mit Icecast-Ausgängen oder dem 5-s-Telnet-
  Poll von PLAYOUT hingen in vier von fünf Läufen Starts 20–110 s, auch
  mit Warten auf „stopped" vor jedem Start.  Der ERSTE Start einer
  frischen Quelle war in 9/9 Zyklen schnell.  Fix: das Template rendert
  `webstream_raw = source.dynamic(id="webstream", …)`; `webstream.start`
  erzeugt einen neuen `input.http` (`webstream_in_N`, `start=true`) mit
  eigener 5-s-Bridge (`webstream_bridge_N`) und hängt ihn ein,
  `webstream.stop` stoppt und verwirft ihn (`source.fail()` dazwischen,
  der Switch fällt wie bisher durch); der interne Wächter erholt sich
  ebenfalls mit frischer Quelle.  Telnet-Vertrag für PLAYOUT unverändert
  (`webstream.url [<url>]`, `.start` idempotent bei gleicher URL, `.stop`,
  `.status`, `.ready`, `.watchdog`, `var.set webstream.gain`).  Nebeneffekt:
  keine veraltete Bridge mehr, der Rest des vorigen Streams bzw. der
  „Hacker" am Slot-Anfang (BACKLOG „falscher Stream ~5 s") entfällt.
  Kosten: ~1 Thread pro Slot bis zum Nacht-Neustart.  Ende-zu-Ende im
  produktionsnahen Replikat: Slot-Folge Cloud/BBC/Cloud 3,7 / 1,0 / 3,7 s,
  Stall-Server mit zwei Wächter-Erholungen über frische Quellen.  Tests
  angepasst (295 Backend, 105 Unit); Handbuch „Webstreams" EN/DE/FR/ES;
  Architektur 0.25.  Aktiv nach Neustart PLAYOUT → LIQUIDSOAP.
  **Nachtrag 22:40 — Reaper für verworfene Eingänge (`6a0fa8d`):** Live-Stall-Test
  22:20 (DEVA zweimal stromlos, ~30 s / ~55 s): Erholung über frische
  Quellen 6–7 s nach Rückkehr des DEVA (Stille 29 s / 58 s), aber die
  verworfenen `webstream_in_1/_2` pollten weiter, verbanden sich beim
  DEVA selbst wieder und hielten je eine Verbindung — `input.http`
  verliert ein Stop, solange es einen toten Server pollt (der Connect-
  Task überschreibt `Stopping` nach jedem Fehlversuch mit `Starting`).
  Ein zweites `start`+`stop` auf einer „connected" gemeldeten Quelle
  trennt sie sauber (live an beiden Zombies bestätigt).  Das Template
  merkt sich jetzt jede Quelle, deren Stop nicht griff
  (`webstream_zombies`), und der Frame-Zähler räumt sie beim ersten
  „connected" ab (`webstream_reap`, auch im Scheduler-Modus);
  `webstream.watchdog` zeigt `zombies=`/`reaped=`.  Replikat: drei
  Stalls, jede verworfene Quelle binnen 3 s abgeräumt.  Test
  `test_dropped_inputs_are_remembered_and_reaped`.

- **Nächtlicher LIQUIDSOAP-Neustart: Absturzschleife 04:02–08:21
  behoben (2026-09-07, `e66e675`)** — In beiden Nächten seit dem Feature
  (2026-09-06 und 2026-09-07) endete der 04:01-Neustart in einer
  NSSM-Absturzschleife bis zum manuellen Neustart am Morgen: Sendeweg
  und alle Icecast-Mounts über vier Stunden tot, Preflight meldete
  „keine Warnungen".  Ursache: PortAudio zählt seine Geräte nur beim
  Prozessstart; um 04:01 schlief das Studio-Display, sein HD-Audio-
  Endpunkt (`DELL U2419HC`) fehlte in allen vier Host-APIs, alle
  späteren Indizes waren verschoben.  PLAYOUTs veraltete Liste
  lieferte für den MME-Eintrag des Tascam „device ID out of range"
  (MME error 2), der Renderer fiel auf `device_id=18` zurück, und die
  frische Instanz öffnete unter 18 ein anderes Gerät („Invalid number
  of channels") und starb nach 2 s; `nssm restart` meldete Exit 1
  (Dienst „paused" = NSSM-Drossel), PLAYOUT versuchte es dreimal und
  schoss jede frische Instanz erneut ab.  Vier Maßnahmen:
  (1) `refresh_device_list()` — PortAudio wird vor jeder Auflösung
  neu initialisiert (`sounddevice._terminate/_initialize`), Namens-
  Treffer und Probe sehen die aktuelle Liste; (2) „per Name oder gar
  nicht": Boot-Fenster- und Nacht-Neustart werden übersprungen, wenn
  der Render den Main Output nur per Index adressieren kann
  (`RenderOutcome.main_output_mode`), die laufende Instanz spielt
  weiter; (3) `restart_liquidsoap_service(verify=)` — ein Exit ≠ 0
  wird per Telnet-`uptime` verifiziert (frische Instanz < 120 s) statt
  blind wiederholt, danach 10 s Bleibt-oben-Prüfung mit lautem Fehler;
  (4) neue Preflight-Warnung `liquidsoap_unavailable` (kein
  liquidsoap.exe oder auf jedem Scan eine neue junge PID =
  Absturzschleife) im Dashboard-Banner.  Tests
  `test_nightly_restart_hardening.py` (23) und
  `test_portaudio_refresh.py` (4); Handbuch „Lokale Maschine" in vier
  Sprachen; Architektur 0.23 (Addendum 2026-09-07 zu §23.27).  Aktiv
  nach dem nächsten PLAYOUT-Neustart.

- **Sentinel-Aufnahme nach separatem LIQUIDSOAP-Neustart gestoppt
  (2026-09-07, `0d3f097`)** — Die Betriebs-Reihenfolge „PLAYOUT dann
  LIQUIDSOAP" (und ein Crash + NSSM-Neustart) ließ die frische
  Liquidsoap-Instanz die Sentinel-Datei `_uninitialized.mp3` weiter
  aufnehmen, weil PLAYOUT seine einmalige Initialisierung schon gegen
  die vorherige Instanz erledigt hatte (live 2026-09-07 08:21, 7 MB in
  ~3 min).  `refresh()` liest jetzt bei jedem Poll die Liquidsoap-
  Uptime; ein Rückgang (neue Instanz) setzt das Init-Flag zurück und
  sendet `recording.stop` + Gate-Reset erneut.  Ergänzt den
  Startreihenfolge-Fix `578e950`.

- **Webstream-Wächter: Erholung nach stillem Upstream-Stall; Rücknahme
  der „Option 1"-Aufblähung (2026-09-06, Operator-Go, `405b200`)** — Der
  Live-Testlauf am 2026-09-06 legte die echte Ursache der Cloud-
  Aussetzer offen.  Der DEVA-Server ist gesund (eine Einzelverbindung
  liefert makellos, Listener-Limit 10, die elfte bekommt `503`), aber
  `input.http` erkennt einen Stall MITTEN im Stream nicht: nach „Buffer
  emptied" wird bis zum Slot-Ende kein Reconnect versucht, und die
  stehengelassene Zombie-Verbindung belegt einen der zehn DEVA-Plätze,
  bis nach ein paar toten Slots `503` kommt.  **Wächter:** Während ein
  Webstream sendet, pollt der Scheduler alle 2 s
  `source.is_ready(webstream)` (Telnet `webstream.ready`) und erzwingt
  nach zwei toten Abfragen, die auf eine lebende folgen, ein sauberes
  `webstream.stop` + `webstream.start`; frische Verbindung < 200 ms,
  der saubere Stop gibt den DEVA-Platz frei.  End-to-End gegen einen
  dauerhaft verstummenden Server bewiesen (zwei Stalls, zwei Erholungen
  in ~6 s statt tot).  **Zurückgenommen:** die Option-1-Aufblähung
  (Clock-Bridge 10 s/20 s → 5 s/10 s, Webstream-Vorlauf 20 s → 10 s) —
  eine fette Bridge überbrückt diese Stalls nicht und verdoppelte das
  Fenster, in dem am Slot-Anfang der Rest eines anderen Streams spielt;
  `timeout` 3 s / `poll` 0,5 s bleiben.  Die ffmpeg-`reconnect`-Optionen
  werden NICHT verwendet (hängen in einer Reconnect-Schleife).  Manual
  WEBSTREAMS in vier Sprachen, Architektur §23.27 Addendum.  Offen: Live-
  Abnahme 2026-09-07; „falscher Stream am Anfang" nur auf ~5 s
  zurückgestutzt (eigener BACKLOG-Punkt „Bridge leeren").

- **Startreihenfolge-Lücke: `recording.stop` und Gate-Reset warten jetzt
  auf Liquidsoaps Telnet (2026-09-06, `578e950`)** — Kommt PLAYOUT vor
  LIQUIDSOAP hoch (manuelle Reihenfolge mit Abstand, Boot-Fenster-
  Neustart, nächtlicher Neustart), lief der einmalige Startversuch ins
  Leere: die frische Instanz nahm die Sentinel-Datei
  `_uninitialized.mp3` auf (32 MB in 14 min am 2026-09-06 17:30) und
  behielt ihren Boot-Gate-Zustand.  Der Konstruktor versucht es weiter
  einmal; `ensure_liquidsoap_initial_state()` (aus `__main__`) wiederholt
  in einem Daemon-Thread alle 2 s bis 90 s, `recording.stop` dient als
  Bereitschafts-Sonde; der nächtliche Neustart nutzt dieselbe Sonde vor
  dem Gate-Reset.

- **Speicherleck der Windows-Liquidsoap: synchrone Scheduled-Queue
  (2026-09-05, Operator-Go, `462d684`)** — Der savonet-Windows-Build
  (OCaml 4.14) leakt ~5 KB pro `Unix.select` des Duppy-Schedulers
  (win32unix `select.c`, savonet #1122).  Ein `scheduled.push` startete
  den asynchronen Fetch-Task von `request.dynamic`, der sich nach dem
  Leerlaufen der Queue oder einem gescheiterten Request alle
  `retry_delay` (0,1 s) neu einplant — für immer: 0,15–0,8 MB/s, 3,4 GB
  nach zwei Stunden am 2026-09-05.  Das Template rendert jetzt
  `request.queue_sync`, eine wörtliche Kopie der Stdlib-`request.queue`
  mit `request.dynamic(synchronous=true)` und `timeout=5.0`: der Push
  löst inline im Telnet-Handler auf, kein Poller existiert.  Replika
  des Produktions-Renders gegen Icecast + Tascam: Speicher flach
  (94 MB konstant), jeder Push sofort vorbereitet, auch nach einem
  Fehl-Push; `skip`/`flush`/`annotate:` unverändert.  Upstream-Entwurf
  in `docs/upstream/`.
- **Main Output landete nach dem Reboot auf der falschen Buchse:
  Gerät per Namen statt Index (2026-09-05, Operator-Go, `1dbeb71`)** —
  PortAudio-Indizes sind auf der Studio-Maschine nicht stabil (Tascam
  WASAPI: 14 um 11:15, 18 um 12:10, 15 um 12:33); zwischen PLAYOUT-Probe
  und Liquidsoap-Open verschob sich die Liste, die Live-Instanz spielte
  stundenlang auf die Realtek-Onboard-Buchse, und ein Neustart mit dem
  veralteten Index hätte den Prozess am Geräte-Open beendet (NSSM-
  Neustart-Schleife).  Der Resolver prüft nach dem blockierenden Probe
  den Eintrag, den der exakte Name auswählt (Liquidsoap nimmt den
  ersten gleichen Namen; MME zuerst, MME-Namen 31 Zeichen): Ausgang
  auf MME/WASAPI, der öffnet → `device_name=`; sonst wie bisher
  `device_id=` mit Begründung im Log.  DirectSounds blockierender Write
  ist ein stummer Stub, WDM-KS hat keine blockierende API.
  Replika: Audio-Session liegt auf dem Tascam.

- **Regression: fremder Webstream direkt nach einem Webstream verband
  nicht neu — der alte Stream lief weiter (2026-09-05, `2e6367c`)** —
  Beim A/B-Test um 11:44:30 und 11:59:00 (BBC → Cloud-Stream) blieb
  **BBC** für den ganzen Cloud-Slot auf Sendung.  Ursache: Die
  Drain-Freigabe aus Paket 2 hält die einzige `webstream`-Quelle am
  Leben; `set_url` + `start` auf einer laufenden `input.http` verbindet
  nicht neu, und der verzögerte Stop wurde per Generation-Wächter als
  „neuere Quelle hat übernommen" übersprungen.  Vor Paket 2 war es
  Stop + Start.  Jetzt wieder: bei fremder URL harter Stop, dann
  Start (alter Rest fällt weg, neuer Stream puffert ~5 s) — mit einer
  Stream-Quelle die einzig korrekte Übergabe.  Gleiche URL bleibt
  Übergabe ohne Bounce, vorgewärmte Streams bleiben Gate-Start.  Test
  angepasst.  Lehre: Der A/B-Kontrollarm (frische Verbindung) ist
  dadurch nie gelaufen — Vergleich isoliert nachgeholt.

- **Vorwärmen ging am Refresh verloren; gleicher Stream → gleicher
  Stream hatte einen Dip (2026-09-05, `59c8e8f`)** — Aus der Live-Abnahme
  von Paket 2: (1) Ein Schedule-Refresh löscht und armt alle Timer neu.
  Fiel er in die letzten 10 s vor einem Slot (20:16:49 für 20:17:00),
  verwarf die Regel „Vorlauf ≤ 0,5 s → kein Prepare" das Vorwärmen, und
  der Slot startete mit den normalen 2 s Lücke.  Jetzt feuert das
  Prepare in dem Fall sofort (einzige Untergrenze
  `MIN_PREPARE_SECONDS` = 2,5 s), und beide Prepare-Handler sind für ein
  bereits vorgewärmtes Item idempotent — ein Re-Arm bounct nie eine
  laufende Vorwärmung.  (2) Webstream → derselbe Webstream in der
  Folgeshow (20:12) gab die laufende Quelle frei und startete sie neu:
  ~1 s Aus-/Einblend-Dip.  Jetzt eine Buchführungs-Übergabe wie beim
  Line-In auf gleichem Gerät (Quelle bleibt, Generation hochgezählt,
  Gate offen), mit passender Same-Stream-Follow-up-Regel in `_on_stop`,
  damit die Übergabe bei beiden Timer-Reihenfolgen hält.  Abweichender
  Gain startet weiterhin neu.

- **Sendeausfall 19:26–19:35 durch Typfehler im Bus-Switch (2026-09-04,
  `acdde5c`)** — Nach dem Neustart auf Paket 2 startete Liquidsoap
  nicht: Die Übergangsliste `[bus_instant, bus_instant, bus_transition,
  …]` ist für den Typprüfer nicht homogen — `bus_instant` gab `new` roh
  zurück, `bus_transition` ein `add()` aus Fades.  Alle Prüf-Renders und
  der isolierte Prüfstand hatten keine DJ-Arme (Harbor-Passwörter leer),
  also stand `bus_instant` nie in einer geprüften Liste.  Der Dienst
  blieb „Paused", der Stream war ~8,5 min tot.  Behoben durch Hot-Fix
  der Live-`rastatime.liq` (Neustart durch den Operator 19:35:19) und im
  Repo: `bus_instant` ist jetzt dieselbe Form (add zweier 50-ms-Fades),
  die Prüf-Renders enthalten die DJ-Arme für Crossfade und Ducking, ein
  Test pinnt die Form.  Lehre: **Prüf-Render immer in Produktionsform
  (mit DJ-Armen)** — steht jetzt im Render-Check-Skript.

- **Line-In: letzte ~6 s der Show fehlten, ~6 s Stille am Anfang —
  Paket „Line-In-Latenz" (2026-09-04)** — Der Operator zählte die
  Sekunden live ins Mikrofon: die letzten ~6 s einer Line-In-Show
  erreichten den Stream nie.  Das ist keine Startlücke, sondern die
  Durchlauf-Latenz L der Kette (Studiozeit t → Stream t+L; am Slot-Ende
  steckt [E−L, E] noch in der Kette und wird mit der Quelle verworfen).
  Messung, wo L steckt — zuerst falsch, dann richtig:
  - *Falsch:* Icecast-`burst-size` (2,7 s) — der `/linein-capture`-Mount
    hat seit 2026-05-13 bereits `burst-size 0`.  Kein ICECAST-Neustart.
  - *Richtig* (Icecast-`access.log`: Quelle UND Hörer ab +0,0 s
    verbunden, Audio ab +0,7 s, Decoder erst bei +6 s; dann vier
    isolierte Hörer gegen den echten Mount): **FFmpegs
    Format-Autodetection** braucht auf dem Icecast-Stream ~5 s (Hörer
    steigt mitten im Datenstrom ohne Header ein).  Autodetect 6 s,
    `format="mp3"` **1 s**, `format`+Probe-Argumente 2 s, nur
    Probe-Argumente 6 s.
  Fixe: `linein_http` bekommt `format="mp3"` (Container ist Eigenschaft
  unserer eigenen Capture, `-f mp3`); `max_buffer` 2,0 → 1,0 s (der
  Puffer ist permanente Latenz, nicht nur Startlücke); Capture-Start-
  Health-Check 1,5 → 0,75 s (`_STARTUP_HEALTH_CHECK_S`).  Erwartung:
  Abschneiden ~6 → ~2 s, Startlücke ~6 → ~2–3 s.  Manual (4 Sprachen):
  Latenz-Absatz neu, inkl. Moderations-Praxis „~2 s vor Slot-Ende
  aufhören".  Webstreams behalten die Autodetection (beliebige
  Container).

- **Show-Übergänge nach einem Line-In: Line-In blieb auf Sendung,
  Jingles stauten sich, laufender Slot wurde abgeschossen
  (2026-09-04)** — Beobachtet bei der Show-Folge Line-In 10:55 →
  Jingles + BBC-Webstream 11:00 → Line-In 11:07: die Jingles um 11:00
  waren unhörbar, nach dem Webstream kam sofort wieder das Tascam-Signal
  statt des Showteasers, die vier Jingles kamen um 11:07 gebündelt
  sieben Minuten zu spät, und um 11:08:17 wurde der laufende Line-In
  für 9 s abgeschossen.  Vier Ursachen, vier Fixe (Operator-Go, Option A):
  1. **Follow-up-Regel nur noch für echtes Back-to-Back.**  `_on_stop`
     übersprang den Line-In-Teardown, sobald *irgendein* Line-In auf
     demselben Gerät scharf war — auch einer sieben Minuten später.  Der
     Line-In blieb dadurch die ganze Zwischen-Show über im Bus-Switch
     (Line-In > Scheduled; Webstream > Line-In, fällt aber nach seinem
     Ende darauf zurück).  Jetzt greift die Übergabe nur, wenn der
     Nachfolger innerhalb von `LINEIN_FOLLOW_UP_WINDOW_SECONDS` (2 s)
     startet.
  2. **`scheduled.flush`** — neues Telnet-Kommando im `.liq`
     (`scheduled_q.set_queue([])`), das `engine.stop()` vor dem
     verzögerten `skip` absetzt.  `skip` erreicht nur das laufende
     Element; Requests, die gepusht wurden, während Line-In oder
     Webstream den Bus hielten, wurden nie „gespielt", also nie
     übersprungen, und kamen später gebündelt heraus.  Isolierter
     Liquidsoap-Lauf (Telnet 1235, ohne Ausgänge): RID 0 spielt, `queue`
     = „1 2", `flush` → Done, `queue` leer, RID 0 läuft ungestört weiter.
  3. **Option A der Key-Instabilität:** `insert_event` vergibt `_N`-
     Suffixe nach Einfügereihenfolge; fällt ein Event mit gleichem
     Startzeitpunkt (z. B. das Record-End der Vorshow) aus dem
     Abruffenster, rutscht der laufende Slot auf einen anderen Key.
     `refresh()` hielt das für „aus dem Schedule entfernt", killte den
     Capture und startete per Catch-up neu.  Jetzt vergleichen der
     Removed-Check und alle Catch-up-Zweige die **Identität** des
     Schedule-Items (`_same_scheduled_item`: Klasse, Typ, Row-ID,
     Start; bei Line-In zusätzlich Gerät + Kanäle) und binden nur den
     Key um.  Option B (stabile Keys) im Backlog.
  4. **Race-Härtung:** `_on_stop` prüft unmittelbar vor dem Zurücksetzen
     der Buchführung erneut, ob es noch der spielende Event ist (11:00:09:
     der STOP des Jingles überschrieb die Buchführung des schon
     laufenden Nachfolgers).  Und jeder Nachfolger schließt einen
     Line-In- bzw. Webstream-Vorgänger **selbst**
     (`_close_predecessor_source`, alle Aufrufe idempotent), statt sich
     auf die Timer-Reihenfolge mit dessen `_on_stop` zu verlassen.
  Dazu: drei Verträge in `backend/playout/tests/test_scheduler_linein.py`
  beschrieben noch den dshow-Pfad für 1/2 und „http nicht vorab scharf"
  — beides seit 2026-09-03 bewusst anders; auf den aktuellen Vertrag
  nachgezogen (die Paket-Suite war gestern nicht mitgelaufen).  Und die
  harmlose `→`-cp1252-Logging-Warnung aus dem Main-Output-Resolver ist
  weg (`->`).  Commit `ff567ce`.
  **Live-Abnahme 2026-09-04 14:55–15:20** (Line-In → Jingles + BBC +
  Showteaser → Line-In → Webstream), 21 Log-Prüfpunkte, alle grün:
  um 15:00:00 „armed but starts in 420s - not back-to-back" (Fix 1),
  „superseded … during teardown" + „takes over from line-in … closing
  its capture" (Fix 4 — der Nachfolger hat das Rennen tatsächlich
  gewonnen, ohne den Nachfolger-Teardown wäre der 11:00-Ausfall über
  diesen zweiten Weg wiedergekommen), TOH-Jingle sofort „Prepared",
  nach dem Webstream der Showteaser statt Tascam, um 15:07 keine
  gestauten Jingles, beim Refresh um 15:08:50 „rebinding, no teardown"
  statt „removed from schedule" (Option A), um 15:12 schließt der
  Webstream den Line-In selbst, um 15:20 kein Line-In-Comeback.

- **Catch-up-Log-Politur (2026-09-04)** — Die neue Identitäts-Prüfung
  für File- und Webstream-Catch-ups griff auch, wenn der Key bereits der
  spielende war, und loggte bei jedem Refresh ein sinnloses „Catch-up
  skipped (X → X); rebinding" (live 15:12:52 ff.).  Funktional harmlos
  (Rebinding auf denselben Key), jetzt an `key != playing_key` gekoppelt
  wie beim Line-In-Zweig; Test dazu.

### Changed

- **Event-Keys mit Identität statt Einfügereihenfolge — „Option B"
  (2026-09-10, Operator-Go, `23012bc`)** — `player/schedule.py` bildete Event-Keys
  aus dem Zeitstempel und hängte bei Kollisionen `_0`, `_1`, … nach
  Einfügereihenfolge an; fiel ein Ereignis aus dem Abruffenster,
  wanderten die Suffixe der übrigen (derselbe Slot kam als `…_0` und
  einen Refresh später als `…` zurück; 2026-09-04 ein 9-s-Loch, seit
  Option A per Rebinding abgefangen).  Keys lauten jetzt
  `<Zeitstempel>#<Tag>` mit einem Tag aus Typ und Identität
  (`make_event_key` in `player/events.py`): `file-<row>`,
  `ws-buffer-<row>`/`ws-play-<row>`/`ws-buffer-end-<row>`/`ws-stop-<row>`,
  `linein-<row>`, `record-start-<instance>`/`record-end-<instance>`,
  `switch_off-<instance>`/`kick_out-<instance>`.  Sortierung bleibt
  zeitlich (gleicher Präfix bis zum `#`), `insert_event` dedupliziert
  weiter strukturell und behält `_N` nur als theoretischen Rückfall;
  `event_key_to_datetime` ignoriert einen Tag.  Logs zeigen jetzt
  `PLAY 2026-09-10-10-00-00#file-4711`.  Sechs Upstream-Fixtures in
  `tests/player/schedule_test.py` nachgezogen.  Aktiv nach
  PLAYOUT-Neustart (keine Mischform alter/neuer Keys: die Schlüssel
  leben nur im Prozess).
- **DJ-Auflegen wird nach 5 s statt 30 s erkannt: `input.harbor`
  `timeout=5.` (2026-09-09, Operator-Go, `10e682f`)** — Der Windows-Build bemerkt
  einen DJ-Client, der nur den Socket schließt, erst mit dem Netzwerk-
  Timeout des Harbors (Standard 30 s).  Solange PLAYOUT einen DJ für live
  hält, schiebt es keine Titel nach; der Bus fiel nach dem 5-s-Puffer auf
  eine leere Warteschlange zurück — bis zu 25 s Stille nach dem Auflegen.
  Der Renderer setzt jetzt `timeout=` an beiden Harbors
  (`DEFAULT_HARBOR_TIMEOUT_SECONDS` 5, Maschinen-Einstellung
  `RASTATIME_HARBOR_TIMEOUT_SECONDS`, Minimum 1), passend zum 5-s-Puffer:
  Zustand und Audio kippen praktisch gleichzeitig.  Preis: ein Client,
  dessen Verbindung länger als 5 s stockt, wird getrennt und muss neu
  verbinden (BUTT tut das selbst).  Replikat: Trennen nach 5,06 s
  gemeldet (zwei Durchläufe).  Aktiv nach PLAYOUT-Neustart (rendert) und
  LIQUIDSOAP-Neustart.
- **Neustart-Erkennung ohne Telnet, DJ-Verifikation alle 10 min, Prozess-
  Probe kennt die Standby-Instanz (2026-09-09, Operator-Go, `9f8089a`)** — Nach dem
  ereignisgesteuerten Umschalter blieben drei Telnet-Kommandos je 2 min
  (Scheduler `uptime` zur Neustart-Erkennung, Umschalter zweimal Status),
  gemessen 14 MB/h.  (1) Der Scheduler erkennt einen LIQUIDSOAP-Neustart
  jetzt an der Prozesstabelle: neue PID oder jüngeres Prozessalter der
  Hauptinstanz (`_liquidsoap_process_identity`, `_maybe_reinit_by_process`);
  die Tabelle wird einmal je Zyklus gelesen (`_liquidsoap_process_infos`)
  und mit den Neustart-Auslösern geteilt; der Telnet-`uptime`-Vergleich
  bleibt Rückfall, wenn die Tabelle nicht lesbar ist.  (2)
  `RASTATIME_DJ_RECONCILE_SECONDS` Standard 120 → 600 s; Verbinden, Kick
  und Neustart werden weiterhin sofort verarbeitet, nur ein verlorenes
  Ereignis wird spätestens nach 10 statt 2 Minuten korrigiert.  (3) Dabei
  gefundener Fehler behoben: `liquidsoap_process_info` meldet jetzt das
  Skript jeder Instanz (WMI-Kommandozeile) und `main_instances` wählt die
  Hauptinstanz (Basisname von `RASTATIME_LIQUIDSOAP_CONFIG_PATH`,
  Standard `rastatime.liq`) — bisher nahmen Neustart-Auslöser und Preflight
  „den ältesten liquidsoap.exe", seit dem Standby-Dienst (09:18) also die
  Standby-Instanz: Speicher-Auslöser und `liquidsoap_unavailable` wären
  blind gewesen.  Erwartung ~2 MB/h Leerlauf (0,4 statt 3 Kommandos je
  2 min).  Tests `test_scheduler_process_restart_detection.py`,
  `test_liquidsoap_health_main_instance.py`,
  `test_preflight_main_instance.py`.  Aktiv nach PLAYOUT-Neustart,
  LIQUIDSOAP unberührt.
- **Telnet-Server trennt stille PLAYOUT-Clients nicht mehr (2026-09-09,
  Operator-Go, `8d9b067`)** — Erste Messung nach dem ereignisgesteuerten Umschalter
  (10:20–10:50, nichts auf Sendung): 14 MB/h statt ~150 MB/h.  Der Rest
  waren Telnet-Neuverbindungen: `settings.server.timeout` (Standard 30 s)
  trennte die stillen Verbindungen beider PLAYOUT-Clients, die sich
  danach alle 2 min neu aufbauten (30 in 30 min, je ~262 KB ≈ 16 MB/h).
  Das Template setzt jetzt `settings.server.timeout.set(-1.)`; es gibt
  nur Loopback-Clients, und Windows schließt deren Sockets beim
  Prozessende.  Erwartung ~5–8 MB/h; wirkt ab dem nächsten LIQUIDSOAP-
  Neustart (der geplante um 04:00 rendert vorher neu, kein PLAYOUT-
  Neustart nötig).  Test `test_telnet_server_timeout.py`.
- **Quellen-Umschalter ereignisgesteuert: der Harbor meldet DJ-Verbindungen
  selbst, der 5-s-Telnet-Poll entfällt (Option d = Ziel c, 2026-09-09,
  Operator-Go, `758fd6f`)** — PLAYOUTs SourceSwitcher fragte `master_dj.status` und
  `show_dj.status` alle 5 s per Telnet ab; auf dem Windows-Build leckt
  jedes Telnet-Kommando ~87 KB, und dieser Poll war das Leerlauf-Wachstum
  von ~150 MB/h, also der Grund für den täglichen Neustart.  Jetzt rendert
  das Template pro Harbor `on_connect`/`on_disconnect`-Callbacks
  (`_render_harbor_source_events`, `synchronous=true`, damit ein schnelles
  Verbinden/Trennen seine Reihenfolge behält), die aus einer abgesetzten
  `thread.run`-Aufgabe `http.post` auf PLAYOUTs Listener
  `http://127.0.0.1:8770/source-event?source=master|show&status=on|off`
  absetzen (Timeout 2 s, Fehler nur geloggt).  PLAYOUT übernimmt das
  Ereignis sofort und verifiziert 1 s später einmal per Telnet
  (`SourceSwitcher.request_reconcile`, `_reconcile_liquidsoap_once`);
  die periodische Verifikation läuft nur noch alle
  `RASTATIME_DJ_RECONCILE_SECONDS` (Standard 120, Minimum 5) als
  Sicherheitsnetz, und nach einem LIQUIDSOAP-Neustart fordert der
  Scheduler eine Verifikation an (`_request_source_reconcile`), weil der
  alte Prozess seine Verbindungen nicht mehr abmelden kann.  Läuft noch
  eine alte rastatime.liq ohne Callbacks (Probe `rastatime.source_events`),
  pollt PLAYOUT wie bisher alle 5 s, bis LIQUIDSOAP mit dem neuen Render
  startet — die Reihenfolge der Neustarts ist damit egal.  Replikat
  2026-09-09: Verbinden → Ereignis binnen Millisekunden, Kick
  (`show_dj.stop`) → sofort; ein DJ, der einfach auflegt, wird wie bisher
  erst nach dem 30-s-Netzwerk-Timeout des Harbors erkannt (der Windows-
  Build sieht das Verbindungsende im `select` nicht; BACKLOG-Idee).
  Restkosten: zwei Telnet-Kommandos je DJ-Ereignis und je 120 s (~125 MB
  pro Tag statt 1440 Kommandos pro Stunde).  Tests:
  `test_harbor_source_events.py` (inkl. `liquidsoap --check` des
  Voll-Renders), `test_source_switcher_events.py`,
  `test_scheduler_source_reconcile.py`; die bestehenden Reconciler-Tests
  rufen jetzt die echte Rundenfunktion.  Aktiv nach PLAYOUT-Neustart; die
  Callbacks ab dem nächsten LIQUIDSOAP-Neustart (spätestens 04:00).
  Danach `RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS` auf 7–30 setzen, sobald
  eine Woche Speicherverlauf flach ist.
- **Webstream-Wächter läuft jetzt in Liquidsoap selbst, als Frame-Zähler
  ohne Poll (2026-09-07, Operator-Go, `8785bec`)** — Der Wächter vom 2026-09-06
  fragte alle 2 s per Telnet `webstream.ready` ab; auf dem Windows-Build
  leckt jedes Telnet-Kommando ~87 KB (`Unix.select`), also ~157 MB pro
  Webstream-Stunde.  Replikat-Messung 2026-09-07 über 15 min: Telnet-
  Poll +57 MB, `thread.run.recurrent`-Timer +25 MB, Frame-Zähler auf
  `bus.on_frame` +0,1 MB (flach wie die Basis).  Das Template rendert
  daher einen Block hinter der `bus`-Definition: der Zähler im
  Streaming-Thread prüft alle 100 Frames (2 s) `source.is_ready
  (webstream)`, solange der Eingang gestartet ist, und lässt nach zwei
  toten Prüfungen hinter einer guten per einmaligem `thread.run`
  `stop`+`start` des Eingangs laufen (Logik des Scheduler-Wächters,
  unverändertes Zeitverhalten).  Telnet `webstream.watchdog` liefert
  Zähler und Zustand.  Ende-zu-Ende im Replikat gegen einen stallenden
  Server: zwei Stalls, zwei Reconnects nach 3–4 s, Bus nach ~11 s
  wieder auf dem Stream.  PLAYOUT: `RASTATIME_WEBSTREAM_WATCHDOG`
  (`liquidsoap` Standard, `scheduler` = alter Telnet-Poll als
  Rückfall); im Standardmodus prüft der Scheduler einmal je Liquidsoap-
  Instanz, ob die geladene .liq den Block hat, und pollt sonst selbst
  (Übergang PLAYOUT-Neustart vor LIQUIDSOAP-Neustart).  Tests
  `test_webstream_watchdog_in_liquidsoap.py` (17); Handbuch
  „Webstreams" in vier Sprachen; Architektur 0.24.  Aktiv nach dem
  nächsten Neustart PLAYOUT → LIQUIDSOAP (der nächtliche Neustart
  erledigt den zweiten Schritt selbst).

- **Webstream-Erholung nach Server-Aussetzern: Timeout 3 s, Poll 0,5 s,
  10-s-Bridge, Vorwärmen 20 s vor dem Slot („Option 1", 2026-09-05,
  Operator-Go, `860ebee`)** — Der Cloud-Stream (`DEVAStreamServer 1.4`,
  Live-Signal „Event Calendar") stallt gelegentlich wenige
  Sekunden nach einer frischen Verbindung; mit `timeout` 10 s,
  `poll_delay` 2 s und 5-s-Bridge kostete jeder Stall 20–50 s Stille
  (11:36: 52 s).  Jetzt `timeout` 3 s, `poll_delay` 0,5 s, Bridge 10 s
  (`max` 20 s): Erholung ≈ 5–9 s, also unter der Bridge — ein Stall bis
  etwa 10 s erreicht die Sendung nicht mehr.  Webstreams werden dafür
  20 s vor dem Slot vorgewärmt (`WEBSTREAM_PREPARE_LEAD_SECONDS`,
  Line-Ins weiter 10 s); ein nicht vorwärmbarer Webstream braucht ~10
  statt ~5 s.  Messungen: zwei nackte Sonden vom Studio (6 min
  Dauerlesen, 15 min mit frischer Verbindung alle 90 s) waren sauber;
  ein absichtlich langsamer Leser wurde von der DEVA nach 48 s
  ausgehungert und nach 328 s zurückgesetzt; Liquidsoap liest bei
  geschlossenem Gate durchgehend weiter (Server sah 100 s lang keinen
  blockierten Send), das Vorwärmen löst dieses Verhalten also nicht
  aus.  A/B gegen einen lokalen Server, der alle 60 s für 6 s
  schweigt: siehe BACKLOG-Eintrag A/B-Test.  Manual WEBSTREAMS in vier
  Sprachen, Architektur §23.27 Addendum.

- **Monitor-Uhr `sync="auto"`, Quellen-Warnschwelle 200 (2026-09-05,
  `462d684`)** — `output.portaudio` ist selbst-synchron (blockierende
  Writes takten die Uhr am Gerät); `sync="cpu"` kämpfte dagegen und
  meldete „Latency is too high" jede Sekunde (3.560/h), sobald der
  Ausgang wirklich spielte — nach dem Reboot fehlten die Meldungen nur,
  weil die Instanz auf DirectSound (Stub) lag.  `sync="auto"` lässt das
  Gerät takten, die `buffer()`-Brücke fängt die Drift.  Replika mit dem
  Tascam: „Switching to self-sync mode", 0 Warnungen.
  `settings.clock.leak_warning := 200`: die Kette hat ~45 statische
  Quellen plus 10–13 kurzlebige je Übergang; 50–63 war Fehlalarm.

- **`input.http`-Puffer des Line-In-Companions 1,5 → 2,0 s
  (2026-09-03)** — Auf Operator-Wunsch nach dem ~1 s Aussetzer der
  15:15-Show.  Die Ursache war zwar der Catch-up-Bounce (siehe Fixed)
  und kein Under-run, aber die Messung zeigte auch, dass `max_buffer`
  ohnehin nicht der dominierende Anteil der Startlücke ist: die
  zusätzliche Reserve kostet ~0,5 s Startlücke und kauft dafür
  Reserve gegen echte Under-runs — auf einem Sendeweg ein guter
  Tausch.  Weiterhin per
  `RASTATIME_LIQUIDSOAP_LINEIN_HTTP_MAX_BUFFER_SECONDS` einstellbar
  (Boden 0,2 s).  Laufzeitgeprüft mit echtem Liquidsoap-Lauf: 2,0 s /
  `poll_delay` 0,5 s werden akzeptiert (11 Polls in 6 s).

### Fixed

- **Geplante Line-Ins auf Kanal 1/2 sendeten Stille (2026-09-03)** —
  „Option B".  Schlichtes Stereo 1/2 nahm bisher den direkten
  DirectShow-Pfad: ffmpeg öffnete das Gerät als
  `audio=@device_cm_{...}\wave_{<GUID>}`, gebaut aus der auf der
  Line-In-Zeile gespeicherten Windows-Audio-*Endpoint*-GUID.
  DirectShow führt aber eine eigene Geräte-GUID-Liste und kennt diese
  nicht — an der 15:20-Testshow („Tascam 1-2") antwortete ffmpeg
  `Could not find audio only device` und der Slot ging stumm auf
  Sendung.  Dasselbe Gerät öffnet über MME einwandfrei, deshalb läuft
  **jeder** geplante Line-In jetzt über den sounddevice/MME-Feeder, der
  per Anzeigename auflöst.  Der dshow-Pfad bleibt nur noch als
  Fallback für Alt-Zeilen ohne gespeicherten Gerätenamen (die der
  Feeder nicht auflösen kann) — solche Zeilen bitte einmal neu
  speichern.  Die Entscheidung fällt an drei Stellen und wird jetzt
  im Gleichschritt gehalten: `PlayoutScheduler._on_linein_start`,
  `PlayoutScheduler._resume_scheduled_locked` (sonst hätte ein
  Liquidsoap-Neustart mitten in der Show den Slot still zurück auf
  dshow geworfen) und `FfmpegLineinCapture._start_locked` — letztere
  ist die, die tatsächlich über den Audiofluss entscheidet.

- **~1 s Aussetzer mitten in einer laufenden Line-In-Show
  (2026-09-03)** — Ein Schedule-Refresh kann denselben laufenden
  Line-In-Slot unter einem *anderen* Key zurückliefern (live gesehen:
  `…-13-15-00_2` beim Start, blankes `…-13-15-00` 70 s später).  Der
  Catch-up-Wächter verglich nur Keys, spielte den Slot deshalb erneut
  an, und `linein_start_http` riss die http-Quelle mitten in der Show
  ab und wieder auf — hörbar als ~1 s Stille um 15:16:20.  Der Capture
  selbst war idempotent („already capturing"), der Quellen-Bounce war
  also der ganze Schaden.  Catch-up überspringt jetzt einen Line-In,
  der mit gleichem Gerät + gleicher Kanalwahl bereits auf Sendung ist,
  und übernimmt nur den neuen Key, damit der zugehörige `_on_stop`
  weiterhin greift.

- **Line-In-Start-Lücke von ~7 s auf ~6 s verkürzt (2026-09-03)** —
  Bei einer geplanten Line-In-Show auf dem Mehrkanal-Pfad
  (Feeder → `/linein-capture` → `input.http`) lagen zwischen Ende der
  Vorshow und erstem hörbaren Signal ~7 s Stille (14:20-Show gemessen:
  Mount ab +1,8 s, Umschaltung erst +7,0 s).  Hauptursache war
  `input.http`'s `max_buffer` — die Quelle wird erst „ready", wenn so
  viele echte Sekunden gepuffert sind.  **Hebel 1:** `max_buffer`
  4,0 → 1,5 s (per `RASTATIME_LIQUIDSOAP_LINEIN_HTTP_MAX_BUFFER_SECONDS`
  auf 1,0 A/B-testbar, Boden 0,2 s) und `poll_delay` des http-Companions
  2,0 → 0,5 s.  **Hebel 2:** der Scheduler armt `input.http` jetzt
  *parallel* zum blockierenden Feeder-Start (der ~1,5 s
  Health-Check-Schlaf), statt strikt danach — die Pufferfüllung
  überlappt das Feeder-Hochlaufen; scheitert der Feeder, wird die
  vorab-gestartete Quelle wieder gestoppt (der b4cd37b-404-Poll-Schutz
  bleibt).  Verifiziert mit echtem Liquidsoap-Lauf + Tests.
  **Nachgemessen an der 15:15-Live-Show: nur ~7 s → ~6 s.**  Die
  ursprüngliche Schätzung „~2-3 s" war zu optimistisch — `max_buffer`
  war *nicht* der dominierende Anteil.  Den Löwenanteil hält die
  Capture-Kette selbst (Gerät öffnen, ffmpeg-Encoding, genug MP3 im
  Mount, damit ein Decoder einrastet: ~4 s vom ffmpeg-Start bis zu
  dekodierbarem Audio).  Als eigener Backlog-Punkt notiert.

- **Sendeausfall durch Callback-Probe behoben (2026-09-03)** — Die
  Geräte-Probe des Main-Output-Features testete im PortAudio-
  *Callback*-Modus, Liquidsoap benutzt aber die *blockierende* API.
  WDM-KS beherrscht nur ersteres, wurde deshalb als tauglich gemeldet,
  und Liquidsoap stürzte beim Öffnen ab (`Blocking API not supported
  yet` → `Invalid_argument("option is None")`) — inklusive aller
  Icecast-Ausgänge.  `liquidsoap --check` fand das nicht, weil es nur
  typprüft und nie ein Gerät öffnet.  Die Probe läuft jetzt blockierend
  **und schreibt** einen Puffer (DirectSound am Tascam öffnet und
  scheitert erst beim Schreiben); die Verifikation umfasst jetzt einen
  echten Liquidsoap-Lauf, nicht nur `--check`.

- **„Main Output" wirkt jetzt tatsächlich (2026-09-03)** — Die
  Geräteauswahl unter Settings → Local Machine war für die
  Liquidsoap-Engine wirkungslos: Der Wert wurde gespeichert und an
  Playout gepusht, dort aber von einem No-Op
  (`LiquidsoapPlayoutEngine.set_audio_device`) verworfen, und
  `output.portaudio` wurde ohne Geräteargument gerendert — der lokale
  Monitor hing also immer am Windows-Standardgerät.  Das UI versprach
  eine Funktion, die es nicht hatte.  Neu: `engine/portaudio_output.py`
  löst den Endpunkt zu einem PortAudio-Index auf und rendert ihn als
  `device_id=` in die `.liq`.  Die Auflösung **probiert die Host-APIs
  durch** statt eine zu unterstellen, und zwar über PortAudios
  **blockierende** API — genau den Weg, den Liquidsoap selbst nimmt.
  Bei 44,1 kHz gemessen: MME und DirectSound funktionieren fürs
  USB-Headset; WDM-KS kann keine blockierende Ausgabe.  **Tascam:**
  Solange das Windows-Mix-Format des Endpunkts auf 48 kHz stand, lehnte
  ihn jede Host-API ab (WASAPI shared verlangt exakt die Mix-Rate) —
  das sah nach totem Gerät aus.  Nach Umstellung des Endpunkt-Formats
  auf **44,1 kHz** (Windows-Sound → Erweitert) öffnet WASAPI blockierend,
  Liquidsoap treibt den Tascam als Sendeausgang, Line-In-Aufnahme am
  selben Interface und Fremd-Apps laufen parallel (verifiziert
  2026-09-03).  Der Resolver loggt bei „Invalid sample rate" jetzt
  genau diesen Hinweis.  Kein Kandidat öffenbar → OS-Standard-Rückfall
  mit Log-Eintrag je Fehlgrund statt stiller Stille.  Zusätzlich findet die Zuordnung
  die WDM-KS-Variante über einen Hardware-Token (`US-16x08`), weil der
  Treiber sie anders benennt als den Windows-Anzeigenamen.

### Added

- **Anzeige „welcher Ausgang läuft wirklich" (2026-09-03)** — Settings
  → Local Machine zeigt über dem Anwenden-Knopf den **tatsächlich
  aktiven** Ausgang, gelesen aus einem Marker in der gerenderten
  `.liq` (`# rastatime-main-output: <endpoint-id>`), nicht aus dem
  gespeicherten Wert.  Weichen beide ab — Änderung noch nicht
  angewendet, oder Gerät nicht öffenbar —, sagt die Zeile das
  ausdrücklich.  Anlass: Ein gespeichertes „Tascam" bei real laufendem
  Jabra war für den Operator nicht erkennbar.  Verglichen wird die
  Windows-Endpunkt-ID, nicht der Gerätename: PortAudio benennt
  denselben Endpunkt je Host-API anders, ein Namensvergleich erzeugte
  Fehlalarme.

- **„Jetzt anwenden"-Knopf für Main Output (2026-09-03)** — Das
  gewählte Gerät wird beim PLAYOUT-Start in die `.liq` kompiliert und
  von Liquidsoap erst beim eigenen Start gelesen; ein Wechsel braucht
  also beide Dienste neu.  Automatischer Neustart beim Speichern wäre
  falsch (er unterbräche den Stream ohne Vorwarnung), daher ein
  bewusster Knopf mit Bestätigung unter der Geräteauswahl
  (`preference/restart-audio-chain`, PLAYOUT zuerst, dann LIQUIDSOAP).
  Der Endpunkt liegt bewusst in der Legacy-PHP-Schicht hinter Login +
  CSRF und **nicht** an der Django-API: Die bindet `0.0.0.0:8765` ohne
  Authentifizierung, ein Neustart-Endpunkt dort wäre für jeden im Netz
  erreichbar.

- **Line-In-Kanalwahl auf Mehrkanal-Interfaces (2026-08-31,
  `e91ae9b`)** — Ein Line-In wählt jetzt, **welche Kanäle** seines
  Geräts er aufnimmt (Stereo-Paar oder Mono-Kanal): am 16-Input-Tascam
  US-16x08 bedient damit ein Interface mehrere Studios (ein Line-In
  pro Paar).  `channel_mapping` existierte durch alle Schichten, wurde
  aber von keiner Capture angewendet.  PoC-getriebener Modus-Entscheid:
  WASAPI shared ist aufs Stereo-Mix-Format gedeckelt, exclusive lehnt
  der Treiber ab, DirectSound liefert Stille, WDM-KS kann kein
  Blocking-Read — **MME** liefert nachweislich alle 16 echten Kanäle
  (Per-Lane-Bitvergleich).  Neuer `linein_feeder`-Subprozess
  (sounddevice/MME → s16le-Stereo an ffmpeg-stdin, `/linein-capture`
  wie gehabt); in Liquidsoap-Mode konsumiert eine zweite Source
  `input.http(id="linein_http")` den Mount (Phase-F-Muster neben der
  F-2-dshow-Source, per `fallback` in denselben Switch-Arm gefaltet).
  Schlichtes `Stereo 1/2` bleibt byte-identisch auf dem bewährten
  dshow-Pfad.  Same-Device-Transition vergleicht jetzt auch das
  Mapping (zwei Studios an einer Karte müssen bouncen); der
  Linein-Resume re-armt in Liquidsoap-Mode die Sourcen statt eine
  Capture-URL durch die Request-Queue zu schieben (vor-F-2-Altlast).
  UI: Freitext `0,1` → Picker aus der Gerät-Kanalzahl („Stereo 1/2"
  … „Mono 16"; live verifiziert: Tascam 24 Optionen, Jabra exakt
  „Mono 1").  Domain lehnt Mappings > 2 ab.  Neue Dependency
  `sounddevice` (pip-only, bündelt PortAudio).  Tests: playout 295
  passed, audio-unit 196 passed; Feeder live gegen das Tascam
  verifiziert (16 ch @ 48 kHz, Kanäle 5/6 → Stereo).  Doku: Manual
  LINE_IN in EN/DE/FR/ES + ARCHITECTURE 0.19 (`e003f08`).
  **Deploy-Hinweis:** PLAYOUT-Neustart rendert das rastatime.liq mit
  der neuen linein_http-Source — bis dahin ist der Multichannel-Pfad
  inaktiv (Stereo-Betrieb unverändert).
  **Live-Härtung nach den ersten Testläufen (2026-09-01):** Der
  Erstlauf scheiterte an der **Tascam-WDM-Exklusivität** (Render
  belegt → jeder Capture-Open scheitert; gemessen in beide
  Richtungen — auch der Monitor-Ausfall vom 31.08. war die
  Gegenrichtung).  Interim: Windows-Default-Ausgabe auf den Jabra
  (BACKLOG-Eintrag „Monitoring zurück auf Tascam" mit
  WASAPI-Koexistenz-Plan).  Gehärtet: Feeder-Open-Kandidaten-Kette
  (MME all-ch / MME cover-ch / WASAPI) + Rate-Ladder in der Capture
  (`d73e6bc`), `is_running`-Guard vor `linein_start_http` — kein
  404-Polling auf toten Mount mehr (`b4cd37b`), verlorenes
  stdout-Handle aus dem Refactor restauriert (`b2dee35`).  Danach
  end-to-end ON AIR bewiesen: Kaltstart 12:17 (Paar 3/4, 1,5 s bis
  streaming) und Same-Device-Studio-Wechsel 12:30 (3/4 → 9/10,
  sauberer Capture-Bounce, ~14 s Umschalt-Übergang).

- **Listener-Statistik-Collector läuft jetzt wirklich (2026-08-30,
  `00ce768`)** — Root Cause des 🔴-BACKLOG-Items „Listener-Statistik
  zeigt keine Daten": der `StatsCollectorThread` wurde nur im
  verwaisten `main.py` gestartet, der aktive Entry-Point
  `__main__.py` kannte ihn nicht → `cc_listener_count` blieb leer.
  Jetzt startet der Playout-Dienst den Collector (120-s-Poll gegen
  Icecast `/admin/stats.xml`); die Poll-Liste kommt via
  `outputs_from_stream_settings()` aus den live
  `cc_pref stream_output_N`-Settings (inkl. Admin-Creds; Einträge
  ohne Admin-Passwort werden mit Warnung übersprungen) statt aus der
  seit dem Phase-D-Cutover leeren `libretime.conf`-Output-Liste.
  4 neue Tests; E2E live bewiesen (2 Test-Listener → exakt 1/1/0 in
  `cc_listener_count`).  Flankierend: neues Manual-Kapitel
  **Analytics** in EN/DE/FR/ES + TOC-Zeilen (`96cc252`).

- **Traffic Alerts (2026-06-16, T1–T2)** — Kurzfristig eintreffende
  Verkehrsmeldungs-MP3s laufen binnen ~10 Minuten on air, ohne Eingriff in den
  Python-Playout-Pfad:
  - **Settings**: ein **Traffic-Alert-Smart-Block** wird unter
    **Settings → General** als Quelle gewählt (Single-Select, cc_pref
    `traffic_alert_block_id`; „(none — disabled)" schaltet das Feature ab)
    (`96b5f30`).
  - **Inkrementeller Fill statt Insert+Shift** (Operator-Vereinfachung
    2026-06-16): eine Show, die diesen Block in ihrer Autoload-Dramaturgie
    trägt, wird **inkrementell gefüllt wie eine Request-Show** — Reuse der
    Mid-Show-R1-Engine (`_fillRequestShowByPositions`).  Jeder Traffic-Slot
    wird erst kurz vor seiner Spielzeit aufgelöst und zieht dann den ältesten
    noch nicht eingeplanten Alert (`_appendTrafficAlert`: FIFO nach
    `cc_files.utime`, kein Random-Fallback, keine Doppel-Ausstrahlung).  So
    läuft eine **mitten in der Sendung importierte Meldung am nächsten Slot**,
    und kein Folge-Item muss geschoben werden (`e0c7873`).
  - **SLA über Dramaturgie-Dichte** (Operator-Entscheidung B): die 10-Min-Frist
    wird gehalten, indem der Operator Traffic-Slots eng genug platziert und
    Tracks direkt davor kurz hält; ein aktiver **Deadline-Skip** ist mit
    Vorbedingung in den Backlog gestellt (🟡 Defer).
  - Feature lässt sich jederzeit abschalten (Settings → „(none)"): eine
    Traffic-Show fällt dann sauber auf den normalen One-Pass-Fill zurück.
  - i18n der drei Settings-Strings (de/fr/es), korrigierte Feld-Beschreibung
    (`f61e470`).

- **Show-Shift / „Allow delayed start" (2026-06-15, Phasen 1–3b)** — Eine
  opt-in-Checkbox **„Allow delayed start?"** pro Show (When-Section, direkt
  unter „Repeats?") lässt eine Show **später beginnen**, wenn die vorige Show
  ihren Slot überzieht — statt die vorige Show am Slot-Ende abzuschneiden:
  - **Datenmodell**: additive Spalte `cc_show.allow_delayed_start`
    (Legacy-Migration 0056, `BOOLEAN DEFAULT false`); ohne Propel-Accessor,
    Form liest/schreibt per raw SQL — selber Präzedenzfall wie die
    Song-Request-Spalten (`fe630ec`).
  - **Form/UI**: Checkbox in `AddShowWhen` + `add-show-when.phtml`, Speichern
    in `ShowService::setCcShow`, Vorbelegung in `ShowFormService`
    (Edit + Instanz-Edit) (`277f4e5`).
  - **Engine** (`Application_Service_ShowShiftService`): die überbuchende Show
    spielt voll aus (ihr Ende wird auf das Content-Ende erweitert → kein
    Eingriff in den Python-Playout-Pfad); die folgende opted-in-Show behält ihr
    **Ende fix** und verschiebt ihren **Start** auf das Content-Ende (Items
    mit, letzter Track am Slot-Ende geclamped = akzeptierter Cut-off).  Der
    Effekt **kaskadiert** über aufeinanderfolgende opted-in-Shows bis zur
    ersten Show **ohne** Flag (harter Anker); eine komplett überrollte Show
    wird **geleert** (leerer „skipped"-Slot bleibt als Marker).  Vorwärts-only
    (kein automatisches Rückgängigmachen, daher keine Original-Slot-Spalte),
    idempotent über ganzzahlige Sekunden-Deltas + `modified_instance`-Filter
    (`5d24276` Single-Shift + Task, `bdd0f54` Kaskade + Clearing).
  - **Trigger**: `ShowShiftTask` (TaskManager, alle 2 min, 15 min Vorlauf,
    env-overridebar via `RASTATIME_SHOW_SHIFT_INTERVAL_SECONDS` /
    `RASTATIME_SHOW_SHIFT_LEAD_SECONDS`); greift auch bei manuell gefüllten
    Shows; eine wiederkehrende Show ändert nur die betroffene Episode
    (`modified_instance`).  Die Playout-History bleibt automatisch korrekt
    (reale Spielzeiten, kein Eingriff nötig).
  - Verifiziert: PHP-Lint, Rollback-TX-Logiktests (Shift/Kaskade/Clearing/
    Anker/Idempotenz), Produktions-Smoke + isolierter End-to-End-Live-Test
    (dedizierte Test-Shows, echter Commit, mit Teardown).
  - Doku: neues Kapitel **Delayed Show Start** im User-Manual (EN/DE/FR/ES),
    ARCHITECTURE §23.24.

- **Song Requests (2026-06-08, SR-Phasen 1–7)** — Hörer können über ein
  öffentliches Embed-Widget (`/Embed/song-request`) Tracks wünschen, die
  automatisch in einer **Request-Show** laufen.  Vollständig aus vorhandenen
  Bausteinen zusammengesetzt — kein neuer Objekttyp, keine Moderations-Queue:
  - **Datenmodell**: neue Django-Tabelle `rastatime_song_request`
    (Lifecycle pending → queued → played → expired) + Aggregat-Cache auf
    `cc_files` (`requested` / `requested_at` / `request_count` /
    `requestable`).
  - **Smart-Block-Konsum**: neues Kriterium **„Use requests"** zieht nur
    Tracks mit offenem Request, Sortierung „ältester Request zuerst" oder
    „meistgewünscht".
  - **Öffentliches Intake** (Django `/api/v2/song-requests`, Such- +
    Submit-Endpoint, ohne Login): Rate-Limit (5/h), Dedup (30 min),
    Katalog-Beschränkung über den Pool; Roh-IP wird nie gespeichert (nur
    gesalzener Hash).
  - **Hörer-Widget**: scrollbare Tabelle (Cover · Artist/Title ·
    Request-Button), kein Suchfeld, keine Pagination; Cover via 3rd-Party-API.
  - **In-Show-Befüllung (Option C-onepass)**: eine Request-Show ist *implizit*
    markiert (Autoload-Playlist enthält einen „Use requests"-Block — kein
    Per-Show-Flag).  `RequestShowFillTask` (alle 2 min, 8 min Vorlauf) befüllt
    **Position für Position**, sodass mehrere „Use requests"-Slots
    **verschiedene** Requests ziehen; ein abschließender „time remaining"-Block
    füllt den Rest.  Leere Request-Slots fallen auf einen **Zufalls-Track** aus
    dem Block-Katalog zurück (kein Dead Air).
  - **Lifecycle-Tasks**: `RequestPlayedTask` (Schedule-basiert, kein
    Playout-Eingriff) + `RequestExpiryTask` (8 h TTL, env-overridebar;
    setzt zudem eingeplante Requests einer *gelöschten* Show zurück in
    den Pool — Re-Pending statt Verwaisung, 2026-06-09).
  - **Pool-Auswahl** (Settings → General): „Song-Request Pool" als Dropdown im
    Stil des Library-„Columns"-Pickers.
  - Doku: neues Kapitel **Song Requests** im User-Manual (EN/DE/FR/ES),
    ARCHITECTURE §23.23.

### Removed

- **qtip2-Tooltip-Bibliothek vollständig entfernt (JS-Modernisierung Stufe 1,
  2026-06-01, `d63394f`)** — qtip2 (EOL, nightly 2012) war über ~31 Tooltip-
  Aufrufe in 14 Dateien im Einsatz.  Alle auf **rtTooltip** (eigener Wrapper auf
  Floating UI) migriert (s. *Changed* / *Added*), dann die Lib (`js/qtip/` +
  `css/qtip/`, ~3.800 Zeilen) + globaler Load + 4 `assets.json`-Einträge
  entfernt.  Verifiziert: kein funktionaler `.qtip()`-Aufruf mehr.  Damit ist
  **JS-Modernisierung Stufe 1 komplett** — die zwei anvisierten EOL-Libraries
  (AngularJS + qtip2) sind beide weg.

- **AngularJS-Bibliothek vollständig entfernt (JS-Modernisierung Stufe 1,
  2026-06-01, `62fbe18`)** — AngularJS 1.4.5 (EOL 2022) wurde nur noch von zwei
  Stellen genutzt: dem Publish-Dialog und den Podcast-/StationPodcast-Editoren.
  Beide auf vanilla/jQuery migriert (s. *Changed*), danach die Lib (~150 KB) +
  ihre per-page-Loads (`PodcastController`, `ShowbuilderController`) + der
  `assets.json`-Eintrag entfernt.  Verifiziert: kein funktionaler
  `angular.module`/`.bootstrap`/`ng-*`-Code mehr (nur Kommentare).
  Nebeneffekt: Angular probt beim Laden `eval` (eigene CSP-Feature-Detection),
  was die Site-CSP auslöste und einen Konsolen-Verstoß auf diesen Seiten loggte
  — dieses Rauschen ist jetzt weg.

- **jPlayer-Bibliothek vollständig entfernt (JS-Modernisierung Stufe 0,
  2026-06-01, `9fa39e8`)** — nachdem alle drei Nutzer auf natives `<audio>`
  migriert waren (Audio-Preview 1/3, Dashboard-Stream-Player 2/3, Radio-Page
  Podcast-Player + GUI 3/3), wurde die archivierte jPlayer-Lib (2.7.0, 2014)
  samt globalem Load entfernt: der ganze `public/js/jplayer/`-Baum (Core,
  Playlist-/Inspector-Plugins, Popcorn-Bridge, `Jplayer.swf`-Flash-Fallback,
  blue.monday-Skin — 13 Dateien, ~2.600 Zeilen), der globale Script-Load in
  `PageLayoutInitPlugin`, das tote `#jquery_jplayer_1`-Mount-Div im
  Header-Partial und 7 `assets.json`-Einträge.  Die Radio-Page-GUI behält ihre
  eigenen `jplayer.png`/`pbar-ani.gif`-Kopien unter `css/radio-page/` (von
  `station-podcast.css` referenziert) → Optik unverändert.  Verifiziert: kein
  funktionaler `.jPlayer()`/`jPlayerPlaylist`-Aufruf mehr (nur Kommentare),
  Radio-Page + Login laden 200, kein jPlayer-Asset wird mehr ausgeliefert.

- **Toter VLC-Engine-Code entfernt (Cleanup Stufe 1, 2026-05-31)** — die
  nie produktiv gewordene libVLC-Engine-Architektur (RASTATIME lief über
  mpv → Liquidsoap, nie über VLC) wurde vollständig entfernt: ~12.900
  Zeilen über drei thematische Commits, jeweils mit fokussierter
  Regression.
  - **top-level playout-Stack**: `playout/{engine_vlc,scheduler,
    queue_manager,fallback}/` + `rastatime_common/` (0 Live-Importe,
    per Import-Graph verifiziert).
  - **Streaming-Layer**: ganz `streams/ingress/` +
    `streams/egress/{_vlc_manager,_sout,_archive,_connection,_health,
    _metadata}.py`; `streams.egress` behält nur die lebende
    Status-API-Oberfläche (`interface`/`_registry`/`_api_helpers`, vom
    Django-View `/api/v2/streams/outputs` genutzt).
  - **backend**: `engine/vlc_engine.py` + der
    `RASTATIME_PLAYOUT_ENGINE=vlc`-Branch in `__main__.py` (mpv- +
    liquidsoap-Pfade unberührt); VLC-Präsenz-Check + VLC-PATH-env-vars
    aus `infra/nssm/install-playout.ps1`.
  - **veraltete VLC-Ära-Guard-Tests**: `test_tgh1_no_liquidsoap.py`
    gelöscht (Prämisse „Liquidsoap ist toter Code" invers zur Realität);
    `test_tgh5_readme.py` prüft jetzt Liquidsoap statt VLC.
  Lebende RASTATIME-Feature-Pakete (`audio/`, `playout/now_playing`,
  `playout/engine_interface`, egress-Status-API) blieben erhalten.
  Kein User-sichtbares Verhalten geändert.  Details + Methodik:
  `CLEANUP_INVENTORY.md`.

- **Toter Celery-Worker `libretime_worker` entfernt (Cleanup §4-Bonus,
  2026-05-31)** — `backend/worker/` war seit T-GH-2 (Celery-Removal) nur
  noch ein Heartbeat-Stub; die echten Background-Tasks laufen direkt im
  API via HTTP.  Funktional ersetzt durch `backend/rastatime_worker`
  (Windows-native Runner, Phase-8-Vorbereitung).  Dabei behoben:
  `infra/nssm/install-worker.ps1` startete fälschlich `-m libretime_worker`
  (Z232) statt `-m rastatime_worker` — Header/Doku nannten bereits
  rastatime_worker; jetzt konsistent (+ `backend/` im PYTHONPATH).
  Obsoleter Celery-Guard `test_tgh2_no_celery.py` gelöscht.
  **⚠️ Operator-Aktion nötig:** der laufende RASTATIME-WORKER-Service
  nutzt aktuell `-m libretime_worker` (per `nssm get` verifiziert) → nach
  diesem Update `nssm set RASTATIME-WORKER AppParameters "-m
  rastatime_worker"` (oder Service neu installieren), sonst schlägt der
  nächste Worker-Neustart mit ModuleNotFoundError fehl.

### Changed

- **Line-In-Verwaltung jetzt unter Settings → Local Machine
  (2026-08-31, `1f60295`)** — Die eigenständige `/linein`-Seite hatte
  nie einen Settings-Menüeintrag und war praktisch unauffindbar
  (Operator fand nur den Library-Editor, der die Kanalwahl nicht
  kennt).  Der Inhalt lebt jetzt als Sektion **„Line-In Sources"**
  (mit Tooltip) oberhalb von Import Folder auf Local Machine — exakt
  der Ort, von dem das Panel beim Phase-A.4-Cleanup (2026-05-12)
  entfernt worden war; `/linein` leitet dorthin um, die
  Ajax-CRUD-Routen sind unverändert.  Außerdem trugen **Show
  Templates** und **Auto DJ** noch den Redmond-hellen
  `.ui-widget-content`-Wrapper → beide auf das dunkle
  `.prefpanel`-Muster der übrigen Settings-Unterseiten umgestellt.
  Live verifiziert (Redirect, Sektionsreihenfolge, Dialog inkl.
  Kanal-Picker, beide Seiten durchgehend dunkel).  Nachtrag
  (`d12c6ca`, Operator-Entscheid Option B): der schlanke
  Library-Schnell-Editor bleibt ohne Kanal-Feld, verlinkt aber unter
  dem Geräte-Feld auf den vollen Editor (neue Einträge starten mit
  Kanälen 1/2); Option A — Picker auch dort — liegt im BACKLOG.
  Manual in vier Sprachen nachgezogen (LINE_IN §3 ordnete die
  Kanalwahl fälschlich dem Schnell-Dialog zu; LOCAL_MACHINE-Wegweiser
  zeigt jetzt auf die On-Page-Sektion).

### Fixed

- **Line-In: Bearbeiten/Löschen bestehender Einträge schlug fehl
  (2026-09-01, `9f40ad2`)** — Operator-Fund auf der neuen
  Settings-Sektion: Update/Delete meldeten Fehler, Create ging.
  Ursache (so alt wie die nie benutzte Standalone-Seite): linein.js
  rief `/linein/update/<uuid>` bzw. `/delete/<uuid>` auf — Zends
  Default-Route paart überzählige Pfad-Segmente aber als
  Key/Value, die UUID wurde zum Parameter-**Namen**, `getParam('id')`
  blieb leer und der Controller sprach die Django-API mit leerer ID
  an.  Die ID reist jetzt als Query-Parameter (`?id=<uuid>`) an
  allen drei Aufrufstellen (Save, Delete, Enable-Toggle).  Live
  verifiziert: Edit-Roundtrip meldet Erfolg, beide alten
  „Untitled"-Duplikate ließen sich löschen.

- **Asset-Cache-Buster jetzt mtime-basiert (2026-08-31, `0767393`)** —
  `Assets::url()` las den `?<hash>` aus der build-zeitlichen
  `assets.json`: Datei-Edits änderten die URL nie, und da Apache
  keine Cache-Header für statische Assets sendet, klebten Browser
  tagelang an alten CSS/JS (heuristisches Caching; biss allein am
  2026-08-31 dreimal bei den UI-Fixes).  Der Hash kommt jetzt aus
  mtime+Größe der Live-Datei — jede Änderung ergibt sofort eine neue
  URL, Unverändertes bleibt stabil gecacht.  Strg+F5 nach UI-Fixes
  entfällt damit dauerhaft.

- **Weiße Rahmen um Kalender + Playout History → #242424 (2026-08-31,
  `5ff7713`)** — Kalender-Root-Cause war ein Ein-Zeichen-CSS-Bug vom
  2026-06-01: der Header-Kommentar von `schedule-fc6.css` schrieb eine
  Klassenliste als „.fc-agenda-*/.fc-header" — das Stern-Slash-Paar
  beendete den Kommentar vorzeitig, der Resttext wurde ein ungültiger
  Selektor, und die Browser-Fehler-Erholung verschluckte den kompletten
  `#schedule_calendar`-Block mitsamt aller FC6-Variablen (dunkler
  Rahmen, Grid `#3a3a3a`, dunkle Toolbar-Buttons, orange Now-Linie,
  Today-Tint-Kill) — das gedachte Dark-Theme wirkte nie.  Kommentar
  entschärft, Rahmen auf Operator-Spec `#242424`; das Sheet parst
  jetzt 16 statt 15 Regeln und der Kalender rendert erstmals das
  volle Design.  Playout History hatte schlicht keinen Override:
  `#his-tabs` (jQuery-UI-Tabs, `.ui-widget-content`) zeigte Redmonds
  Fast-Weiß als Rahmen — neue `#id`-Regel in `styles.css`
  (Background + Border `#242424`).  Beides live im DOM verifiziert.
  Feintuning nach Operator-Sichtung (`14752a4`, `b23056b`): beide
  Rahmen von `#242424` auf **`#3a3a3a`** aufgehellt und Redmonds
  hellblauer 1px-`.ui-widget-content`-Border am Kalender passend
  eingefärbt (1px bleibt — kein Layout-Shift).  Gleiche Ursache am
  **„+ New Show"-Panel** (`cd987dd`): `#schedule-add-show` bekam
  `#2f2f2f` und kippt die vererbte `#222`-Textfarbe auf Weiß (129
  Labels/DTs/DDs live verifiziert, explizit gefärbte Elemente
  unberührt).

- **Schedule-Tracks-Dialog: Tab-Wechsel tot, Header-Überdeckung,
  weißer Rahmen (2026-08-31, `3b1e23e`)** — Drei Ursachen: (1) Der
  hashchange-Handler des Dialogs rief `oTable.fnDraw()` — `oTable`
  ist aber eine library.js-**modul**-lokale Variable, nie global →
  ReferenceError bei jedem Tab-Klick, die Library blieb still auf
  Tracks stehen.  Jetzt über die öffentliche API
  (`AIRTIME.library.setCurrentTable(LIBRARY)`, das
  main_builder.js-Muster).  (2) Der fixe Dashboard-Header (`#Panel`,
  z-index 1000) überdeckte Titelzeile + obere Tab-Hälfte — und sogar
  das Modal-Overlay; redmond-1.13 gibt `.ui-front` nur z-index 100 →
  auf 1001 angehoben (jQuery-UI 1.13 stackt Dialoge per DOM-Reihenfolge
  auf der gemeinsamen Basis, kein Stacking-Bruch).  (3) Weißer
  Dialog-Rahmen + Buttonpane (Redmond `.ui-widget-content`) → neue
  `classes`-Hook `schedule-tracks-dialog` an beiden
  Kalender-Content-Dialogen (Schedule Tracks + Contents of Show) mit
  `#2f2f2f`-Regel.  Live verifiziert: Playlists-Klick lädt
  Playlist-Zeilen bei sauberer Konsole, Dialog liegt über dem Header.
  Nachtrag (`2715872`): die zwei Dauer-Anzeigen unter der
  Content-Tabelle des View-Dialogs (`#show_time_filled`,
  `#show_length`) erbten die `#222`-Basisfarbe → jetzt Weiß.
  Andere Browser brauchen wegen des versionsbasierten Cache-Busters
  einmal Strg+F5 (Folge-Item im BACKLOG).

- **Smart-Block-Save crashte auf PHP 8 bei unberührter Criteria-Zeile
  (2026-08-30, `5029a7c`)** — Root Cause des BACKLOG-Items „Smart
  Block speichern funktioniert nicht": der „Select criteria"-
  Platzhalter postet Key `'0'`, der Missing-Key-Zugriff lief auf
  PHP 8 in den non-nullable Return-Type von `BlockCriteria::get()`
  → TypeError → HTTP 500, vom Save-`$.post` ohne `.fail()`-Handler
  stumm geschluckt (Spinner hing).  Empirisch per Standalone-Harness
  bewiesen.  Fix: neutraler Platzhalter für unbekannte Keys (die
  gewollte Validierungsmeldung greift wieder), etc-Feld-Reads in
  `Block.php` null-coalesced (Datenverlust-Guard: die Methode DELETEt
  Kriterien vor dem Re-Insert), `.fail()`-Handler am Save-Post.

- **Dropzone-Init-Race: Recent-Uploads-Liste zog nach Upload nicht
  nach (2026-08-30, `8110b47`)** — Dropzone 4 Auto-Discover scannt
  das DOM vor jQuery 3s asynchronem `$(document).ready`, in dem die
  `Dropzone.options.*` (mit dem `success`-Refresh) erst zugewiesen
  werden → Zone initialisierte ohne Optionen.  Fix:
  `Dropzone.autoDiscover = false` + explizites `new Dropzone(...)`
  nach der Options-Zuweisung (Upload-Seite + Dashboard-Zone);
  `dropzone.min.js` wird vor den Options-Files geladen.

- **Playout-History-Feed gehärtet (2026-08-30, `4522e43`)** —
  Diagnose-Nebenfunde: SQL-Injection im File-Summary-Sort
  (client-gesendete Spaltennamen/Richtung liefen roh ins ORDER BY —
  jetzt Identifier-Whitelist + erzwungenes ASC/DESC) und beide
  `fnSetFilteringDelay(350)`-Aufrufe entfernt (kein „f" im sDom →
  das Plugin band `$('input', undefined)` = alle Inputs der Seite
  neu und riss den Datum/Zeit-Range-Pickern die Keyup-Listener ab).
  Der Haupt-Bug „Tabelle bleibt leer" reproduziert nicht mehr —
  in eingeloggter Browser-Session verifiziert (alle 3 Tabs rendern
  mit echten Daten, Export-Buttons da, Konsole sauber); der
  BACKLOG-Eintrag stammte von vor den historytable-Fixes vom
  2026-06-05 (`faf249d`) und war stale → geschlossen.

- **Django-Console-Logging: stdout, einmal, mit Timestamp
  (2026-08-30, `88e1071`)** — Der Console-`StreamHandler` des
  API-`LOGGING`-Dicts defaultete auf stderr und `propagate: True`
  doppelte jede Zeile über playouts Root-Logger — die stderr-Kopie
  erschien in PowerShell als roter `NativeCommandError`-Stack
  (BACKLOG „NativeCommandError-Noise beim Pypo-Start").  Handler auf
  `ext://sys.stdout`, `propagate: False`, Formatter angeglichen.

- **Phase-E-Webstream-Haker behoben — `localhost`→IPv6 fror die
  Playout-Clock ein (2026-08-30, `428805e` + cc_pref-Update)** — Root
  Cause des BACKLOG-Items „Phase-E Polish: Webstream-Buffer + Switch-
  Verhalten": Windows löst `localhost` AAAA-first auf, Icecast 2.4.4
  lauscht IPv4-only → jeder ICY-Metadata-Call der Icecast-Outputs
  (pro Trackstart, mp3+aac) blockierte ~5 s im IPv6-Connect und fror
  die Liquidsoap-Hauptclock ein (~10 s gestapelt). Webstream-Shows:
  Freeze-Catchup leerte den 5-s-Brückenpuffer → Switch-Ping-Pong alle
  ~11 s; Datei-Shows: hörbare Mikro-Stalls an jedem Trackwechsel.
  Empirisch bewiesen im isolierten Testbett (T9 localhost: 25 Tracks =
  25 Catchups 1:1; T10 127.0.0.1: 26 Tracks = 0). Fix: Stream-Settings-
  Hosts auf `127.0.0.1` + Renderer normalisiert `localhost` künftig
  automatisch (`_normalize_loopback_host`, +6 Tests, 81/81).
  **Validierung abgeschlossen (2026-08-31):** vier
  Webstream-Show-Fenster über den Tag — 08:07 → 0 Catchups, 12:07 →
  3 einmalige Start-Einschwinger (0,5–1 s, erste 15 s), 17:07 → 0,
  19:00 (Extra-Test, frisch neu gestarteter Liquidsoap) → 0 inkl.
  sauberem Start- und End-Übergang.  Vorher-Referenz: 12 Catchups +
  Switch-Ping-Pong in einem einzigen Fenster.

- **Podcast-Downloads erben jetzt die Library-ACL (2026-08-27, `a34f914`)** —
  Root-Cause des BACKLOG-Items „ACL sperrt den studio-User aus":
  `download_episode()` lud in den %TEMP% des Dienstkontos und
  `shutil.move` = Same-Volume-**Rename behält die NTFS-ACL** — die
  restriktive SYSTEM-Temp-ACL wanderte in `media\imported\`, jedes
  nicht-elevated Backup übersprang die Episoden still (robocopy
  exit ≥ 8; real passiert beim Migrations-Transfer 2026-06-17 und
  erneut am 2026-08-26).  Fix: Temp-Datei wird direkt im Ziel-Ordner
  geboren (`NamedTemporaryFile(dir=import_dir)`) + `os.replace` im
  selben Ordner → erbt die Library-ACL ab Erstellung.  Regressionstests
  (`podcasts/tests/test_download.py`, Temp-Dir-Spy + Failure-Cleanup);
  E2E auf der Live-Library verifiziert (`studio:(I)(F)` vererbt).
  Flankierend: BACKUP.md warnt jetzt vor nicht-elevated Medien-Copies
  und prüft das robocopy-Log (`3c5d413`).

- **`status.ps1` meldet kein falsches „alles läuft" mehr (2026-08-27,
  `e1bfc11`)** — das Status-Werkzeug (erster Schritt jedes Notfall-
  Runbooks) kannte nur die 4 Ur-Dienste und druckte „All mandatory
  services are Running", selbst wenn ANALYZER/APACHE/LIQUIDSOAP down
  waren (= Uploads hängen / kein Web-UI / Stille auf Sendung).  Jetzt:
  alle 7 Dienste inkl. HTTP-Proben (API `:8765/health`, Apache `:80`,
  Icecast `:8000`), korrigierte Port-Tabelle (Icecast 8000 statt 8001,
  nicht mehr „optional"), Install-Hints pro Dienst.  Die
  „prüfe die anderen drei separat"-Workarounds aus `3c5d413` sind
  wieder aus INSTALL/RESTART_ORDER/CRASH_RECOVERY/README entfernt.
  Live getestet: 7× Running, 3× HTTP 200.  Außerdem `run-api.ps1`
  (Dev-Helfer) Default-Port 8000 → **8766** (Operator-Entscheid:
  kollidiert weder mit Icecast 8000 noch mit dem Produktions-API-Dienst
  8765; parallel zum vollen Stack getestet), WINDOWS_DEV_STATUS.md
  nachgezogen.

- **Datei-Upload (REST-CSRF) repariert — `csrf`-Formularfeld akzeptiert
  (2026-06-05, `1f66224`)** — Uploads auf `/rest/media` (Dashboard-Dropzone)
  scheiterten: der Zend-CSRF-**Form**-Element-Feldname ist `csrf`, der ACL-Plugin
  las aber `csrf_token` → `getParam('csrf_token')` leer → Fallback auf
  `json_decode(body)` (bei multipart leer) → `verifyCSRFToken(null)` → **401** bei
  jedem Upload.  Auf PHP 8 warf der alte `null['csrf_token']`-Body-Fallback
  zusätzlich „Trying to access array offset on null" → **500**.  Fix: der
  ACL-Plugin akzeptiert nun `csrf` **oder** `csrf_token` (`csrf_token` bevorzugt →
  plupload / PUT-JSON / Query-String unverändert) + Null-Guard für
  nicht-JSON-Bodies.  Hintergrund: der Dropzone-`sending`-Hook, der `csrf_token`
  anhängen würde, feuert auf jQuery 3 nicht rechtzeitig (sein
  `$(document).ready`-Setup läuft einen Microtask nach Dropzones Auto-Discover) —
  gelesen wird daher das zuverlässig gesendete statische `csrf`-Formularfeld,
  timing-unabhängig.  Vorbestehender Backend-/PHP-8-Bug, kein jq3-Flip-Blocker
  (läuft auf Legacy identisch).  Operator-verifiziert: Upload läuft auf `?jq3=1`
  **und** `?jq3=0`, Track erscheint in der Library.

- **Live-Stream im Embed-Player für Remote-Hörer erreichbar gemacht
  (2026-06-01, `bd5d9ca`)** — der Embed-Player (Muses `Html5Player`, u.a. der
  Live-Stream-Player auf der Radio-Page) spielte die konfigurierte Stream-
  `public_url` wörtlich ab.  Bei `host = localhost` (hiesige Default-Konfig)
  bekam ein Remote-Hörer `ERR_CONNECTION_REFUSED`, weil `localhost` auf seinen
  eigenen Rechner zeigt.  `reachableStreamUrl()` schreibt jetzt
  `localhost`/`127.0.0.1` auf den Host um, über den die Embed-Seite
  ausgeliefert wird (`window.location`); ein expliziter Host (Domain /
  dedizierter Icecast, z.B. für externe Einbettung) bleibt unangetastet.
  Vorbestehendes Stream-Config-Thema, kein Regression — dasselbe Muster wie
  zuvor im Dashboard-Stream-Player.  Operator-verifiziert remote.

- **Irreführende/gefährliche VLC-Engine-Doku korrigiert (2026-05-31)** —
  `README.md` + `FORK_NOTES.md` beschrieben libVLC noch als „mandatory
  main playout engine" bzw. „in development", obwohl RASTATIME seit
  2026-05-28 (Phase-C5) produktiv auf **Liquidsoap** läuft (mpv =
  Legacy-Fallback, VLC = aufgegebener Plan). Auf die Liquidsoap-Realität
  korrigiert. `POST_IMPLEMENTATION.md` (datierter Fahrplan 2026-05-03)
  mit Banner + Inline-Warnung versehen: insbesondere **T-GH-1**
  („Liquidsoap-Ordner als toten Code löschen") ist invers zur Realität
  und würde die Produktions-Engine zerstören — explizit als UNGÜLTIG
  markiert. Grundlage: neue datei-genaue `CLEANUP_INVENTORY.md` (kartiert
  toten VLC-Code, `libretime`→`rastatime`-Aufwand, `airtime`-Heritage).

- **Error-Page (`error-500.phtml`) Grafik + Links (2026-05-29)** —
  `images/maintenance.png` durch eine RASTATIME-eigene Broadcast-Tower-
  Grafik ersetzt (Orange-Akzent #e76400 + Warn-Badge, 360×340,
  transparent).  "Troubleshooting"-Button zeigt jetzt auf die lokale
  User/Operator-Help (`dashboard/help`) statt die externe
  libretime.org-Troubleshooting-URL; separater "More help"-Button
  entfernt.  Text "Oops! / Something went wrong!" unverändert.

- **`docs/operator/MIGRATION.md` Storage-Pfad-Bug (2026-05-29)** —
  die Doku referenzierte `C:\rastatime\stor` (existiert nicht); der
  echte Storage-Pfad ist `C:\rastatime\media` (libretime.conf
  storage.path).  Hätte beim Media-Backup die gesamte Library
  verfehlt.  Korrigiert + media\ aus dem Repo-Backup ausgeschlossen
  (wird separat gesichert).

### Changed

- **Operator-/Architektur-Doku auf den realen Liquidsoap-Stack
  nachgezogen (2026-08-27, `3c5d413`)** — 15 Docs + 2 Skript-Header:
  API-Port 8765 überall (8000 = Icecast), 7-Dienste-Topologie inkl.
  ANALYZER/APACHE/LIQUIDSOAP, RabbitMQ+Erlang als Pflicht-Prereq,
  INSTALL.md-Neuaufbau (Windows-Prep/SAC, venv-Sequenz inkl.
  psycopg2, Step 9a–9h mit Engine-Env, DB-Rolle `rastatime`),
  MIGRATION.md ohne den nie funktionierenden `nssm dump`-Pfad
  (NSSM 2.24 kennt kein `dump`; Fresh-Install ist der dokumentierte
  Weg) + dediziertem `pg_dump -Fc`-Bundle-Schritt + §4.9
  (`rastatime.liq` rendert der Playout-Startup — der CLI-Render
  strippt die DJ-Harbors, live am 2026-08-27 passiert), DJ-Harbor-
  Wahrheit `/main`+`/show` teilen Port 8001 (2.4.4-Workaround),
  LINE_IN_BROKEN-Debug-Rezept ohne Env-Block-Wipe, INSTALL_APACHE
  (VC-Redist, Module, HTTP_AUTHORIZATION-Rewrite, /api/v2-Proxy),
  `bootstrap.ps1` Required/Optional-Tausch.  Agenten-gestützter
  Audit (94 Findings) + adversarialer Verify-Pass (43 Findings).

- **Song Requests: echte Mid-Show-Befüllung (2026-06-16, Mid-Show R1,
  `a820bdf`)** — Eine Request-Show löst ihre Dramaturgie nicht mehr in einem
  Pass ~8 min vor Start auf, sondern **inkrementell während der Sendung**: pro
  2-Min-Poll nur die nächste(n) Position(en) bis
  `now + RASTATIME_REQUEST_FILL_AHEAD_SECONDS` (Default 300 s) vor dem Play-Head.
  Ein „use requests"-Block weiter hinten in der Dramaturgie wird damit erst
  aufgelöst, wenn er gleich dran ist, und zieht die Wünsche, die **während** der
  laufenden Show eingingen (statt sie in die nächste Show zu verschieben).  Ein
  persistenter Positions-Cursor (`cc_show_instances.autoplaylist_cursor`,
  Legacy-Migration 0057, raw-SQL) merkt sich den Fortschritt über die Polls;
  sobald die Dramaturgie durch ist, füllt der time-remaining-Block den Rest
  **komplett** bis zum Show-Ende (Dead-Air-Fenster auf die kurze Dramaturgie
  begrenzt).  **Kein Playout-Eingriff** — pypos `PypoLiqQueue` ersetzt bei
  jedem `PushSchedule` die Zukunfts-Deque und pusht Items zur Startzeit, nimmt
  einen Mid-Show-Insert also auf.  Regler
  `RASTATIME_REQUEST_FILL_AHEAD_SECONDS` (kleiner = frischere Requests, größer =
  mehr Dead-Air-Sicherheit; > 2-Min-Poll halten).  Live-verifiziert (ein um
  15:01 — nach der Vorab-Befüllung — gewünschter Track lief in derselben Show).
  Doku: SONG_REQUESTS §5/FAQ (EN/DE/FR/ES), ARCHITECTURE §23.23.

- **jQuery 3.7 + DataTables 1.13 als Default aktiviert (JS-Modernisierung
  Stufe 5a, 2026-06-05, `87c1d35`)** — nach bestandener app-weiter Verifikation
  (Stufe 4) wurde der `?jq3`-Default von **jQuery 1.8 + UI 1.8 + DataTables 1.9**
  auf **jQuery 3.7.1 + jquery-migrate 3.5.2 + jQuery UI 1.13.3 + DataTables 1.13**
  umgestellt (`rtUseJquery3()` Default `false → true` — eine Stelle, geteilt von
  App-Layout + Radio-Page; `rtDataTablesCore()` hängt am selben Flag, 1.13 folgt
  also im Gleichschritt, da 1.9 nicht jQuery-3-kompatibel ist).  Ohne Flag/Cookie
  lädt jetzt der moderne Stack.  Rückwege: **`?jq3=0`** = sofortiger
  per-Session-Rollback (Cookie-persistent), Commit-Revert = global.
  **jquery-migrate bleibt als Sicherheitsnetz**, bis die JQMIGRATE-Warnungen
  seitenübergreifend sauber sind (**Stufe 5b** entfernt das Netz + die
  Legacy-1.8/1.9-Assets — separater, späterer Schritt).  Keine
  `assets.json`-Änderung (jq3-Assets längst registriert) → reiner Loader-Default.
  Live-verifiziert: Login lädt ohne Flag jquery-3.7.1 + migrate + UI 1.13.3
  (HTTP 200), `?jq3=0` weiterhin jquery-1.8.3 + UI 1.8.  Voraus ging die Migration
  in Stufe 2–4: 29 `.live()`→`.on()`, jQuery-UI-1.13-Event-Umbau (tabs `activate`,
  accordion-Guard), DataTables-1.13-sDom-Umbau aller Widget-Tabellen +
  columnFilter-Neubau, Flot 0.7→0.8.3, REST-CSRF-Upload-Fix.

- **Schedule-Kalender von FullCalendar 1.5 auf FullCalendar 6 umgestellt
  (JS-Modernisierung Stufe 2, 2026-06-01, `8ce8ec1` + `5abaab5` + `169106d` +
  `688e466` + `81d8c8d` + `be429da`)** — der geforkte, EOL-FullCalendar 1.5.4 (jQuery-Plugin,
  2011) auf der Schedule-Seite wurde durch das bereits für das Embed-Multi-View-
  Widget vendorte **FullCalendar 6.1.10** (vanilla, kein jQuery) ersetzt. Neue
  Datei `schedule-fc6.js` (`buildScheduleFc6()`), schrittweise hinter `?fc6=1`
  gebaut und verifiziert, jetzt **Default** (FC1.5 als Rollback via `?fc6=0` +
  Safety-Net, falls die FC6-Datei nicht lädt; Fork-Entfernung deferred, s.
  BACKLOG). Migriert wurde **funktionsgleich**:
  - *Zeitzone*: Server liefert naive Stationszeit-Strings; FC6 (`timeZone:'local'`
    + natives `now` auf Stationszeit) rendert die Wand-Uhr-Zeit verbatim →
    Stationszeit in jedem Browser, ersetzt den FC1.5-`serverTimezoneOffset`-
    Handpatch des Forks.
  - *Anzeige*: drei Views (timeGridDay/Week + dayGridMonth) auf die
    Legacy-Präferenz gemappt; Status-Icons (empty/partial/overbooked/linked/
    autoplaylist/rebroadcast/now-playing) + jQuery-UI-Fill-Bar + Hover-Tooltips
    aus `eventRender()` portiert; Show-Farben, 60-s-Auto-Refresh, Grid-Dropdown
    (1/5/10/15/30/60m), Höhe via `contentHeight`. Back-to-back-Shows voll-breit
    (`slotEventOverlap:false` + `inset-inline:0`-Override, da FC6 Touch-Boundaries
    als geteilte Spalten wertet). Deutscher Week-Titel via `Intl.formatRange`
    (Ordinal-Punkt, vdom-sicher über `titleFormat`).
  - *Interaktion*: `dateClick`→Add-Show-Formular (alle Recurrence-Rhythmen
    unverändert: weekly+Wochentage, every 2/3/4 weeks, monthly day-of-month,
    monthly day-of-week, 5. Donnerstag), Links-Klick-ContextMenu (Selektor
    `div.fc-event`→`.fc-event`, da FC6-Events `<a>` sind), Drag→`move-show`,
    Resize→`resize-show`, per-Event-Editierbarkeit aus dem Feed. Geteilte Helfer
    (`scheduleCalRefetch`, `windowResize`, `makeAddShowButton`, …) Engine-
    agnostisch gemacht (per `SCHEDULE_USE_FC6` geguarded → FC1.5-Pfad
    verhaltensgleich). Geschäftslogik (Endpoints, Add-Show-Formular) unangetastet.
  - *Design* (`be429da`): dediziertes `css/schedule-fc6.css` stellt den dunklen
    LibreTime-Look wieder her (FC6 ist hell; der alte kam aus jQuery-UI
    `theme:true`) — graue Tagesleiste, dunkle Zellen + Grid-Linien, graue
    Toolbar-Buttons, Brand-Orange Now-Linie, kein gelber Today-Tint, dezente
    Event-Kanten, Fill-Bar-Fix für Kurz-Events, No-Leading-Zero-Uhrzeiten
    („8:00"). Scoped auf `#schedule_calendar` → Rollback/Embed unberührt.
  - Operator-verifiziert auf beiden Pfaden (FC6 + FC1.5-Rollback). Entfernt eine
    jQuery-Abhängigkeit (Stufe-2-Ziel: Vorarbeit für jQuery 1.8→3.7).

- **Alle Tooltips von qtip2 auf rtTooltip (Floating UI) umgestellt
  (JS-Modernisierung Stufe 1, 2026-06-01, `f07c53c` + `4cba934`)** — ein neuer
  schlanker `$.fn.rtTooltip`-Wrapper auf Floating UI (computePosition +
  offset/flip/shift/arrow) ersetzt qtip2.  Der Wrapper akzeptiert sowohl eine
  saubere API als auch die alte qtip2-Optionsform (Kompat-Schicht: placement aus
  `position.at`, interactive aus `hide.fixed`, extraClass aus `style.classes`,
  Titel/Close-Button aus `content.title`, dismissable aus `hide.event:"unfocus"`,
  light-Theme aus `style.name`, show-on-init aus `show.ready`, `overwrite`),
  sodass die meisten Aufrufstellen per `.qtip(`→`.rtTooltip(`-Rename migrierten.
  ~31 Tooltips über 14 Dateien; dunkel-abgerundeter Look (`css/tooltip.css`) wie
  zuvor.  Operator-verifiziert (Streams, Add-Show, Calendar-Icons,
  Users-Dropdown, Smart-Block/Podcast u.a.).

- **Publish-Dialog + Podcast-/StationPodcast-Editoren von AngularJS auf
  vanilla/jQuery (JS-Modernisierung Stufe 1, 2026-06-01, `6b79128` + `ede7c12`)**
  — die drei AngularJS-Controller (Publish, Podcast, StationPodcast) wurden ohne
  Framework neu verdrahtet: `$http`→`$.ajax` (mit `dataType:"json"`, da die
  REST-API JSON ohne `application/json`-Content-Type liefert — sonst lieferte
  jQuery rohe Strings), 2-Wege-`ng-model` → Laden/Lesen der Formulare per
  `[data-field]`, `ng-click`/`ng-show`/`ng-repeat` → Vanilla-Handler/Toggle/
  Rendering, `angular.bootstrap` → schlichte Init-Funktionen.  ~750 Z.
  DataTables-Code (Podcast-Episoden) blieben unberührt (Low-Diff-Strategie:
  „Zuverlässigkeit vor Modernität").  Operator-verifiziert (Publish/Unpublish,
  Podcast anlegen/bearbeiten/speichern, Smartblock, Station-Metadaten + Privacy,
  Episoden-Tabelle).

- **Audio-Player im LibreTime-Look wiederhergestellt (Custom-GUI auf nativem
  `<audio>`, 2026-06-01, `6312961` + `69ab09a`)** — die nach der jPlayer-Ablösung
  rohen Browser-`<audio controls>` von **Audio-Preview** und
  **Dashboard-Stream-Player** haben wieder einen custom jPlayer/LibreTime-Skin:
  dunkle Gradient-Leiste, orange (`#FF6F01`) Seek-/Volume-Balken, per CSS
  gezeichnete Transport-Buttons (kein jQuery-UI-/Bootstrap-/Sprite-Abhängigkeit),
  Zeitanzeige + Mute, an das native Element gebunden.  Preview: Playlist +
  Prev/Next (nur bei Mehr-Track), Popup ~20 % schmaler (384px) ohne Scrollbalken.
  Dashboard: Live-Stream mit play/pause/stop (Stop trennt, Play verbindet neu) +
  „● LIVE"-Marker, kein Seek.  Operator-verifiziert.  Die Radio-Page behielt ihr
  Skin bereits (Teil 3/3).

- **Radio-Page Podcast-Player von jPlayer auf natives `<audio>` umgestellt
  (JS-Modernisierung Stufe 0, jPlayer Teil 3/3, 2026-06-01, `86a4ef0`)** — der
  Station-Podcast-Episoden-Player auf der öffentlichen Radio-Page nutzt jetzt
  ein vanilla natives `<audio>` + einen kleinen `_podcastPlayer`-Manager statt
  `jPlayerPlaylist`.  Das custom jPlayer-Skin (`station-podcast.css`,
  `#jp_container_1`) bleibt auf Operator-Wunsch erhalten und wird nativ
  angesteuert: Play/Pause-Sichtbarkeit per `display`-Toggle (so funktioniert der
  bestehende Block-2-`.jp-play:hidden`-Check weiter), Seekbar klick-zum-Springen,
  Volume-/Mute-/Max-Bar, Laufzeit-Anzeige, `ended`→nächster Track; Pagination +
  Description-Toggle unverändert.  `IndexController` lädt kein per-page jPlayer
  mehr.  Operator-Browser-verifiziert (alle Controls + Pagination).  Der
  Live-Stream-Player (Embed-iframe) ist separat und unberührt.  Damit war
  jPlayer auf dieser Seite abgelöst → Lib global entfernbar (s. *Removed*).

- **Dashboard-Stream-Player von jPlayer auf natives `<audio>` umgestellt
  (JS-Modernisierung Stufe 0, jPlayer Teil 2/3, 2026-05-31, `b2b11b4`)** — der
  Live-Stream-Player im Dashboard-Popup nutzt jetzt ein vanilla natives
  `<audio>`-Element statt jPlayer; die jPlayer-Skin-CSS
  (`jplayer.blue.monday.css`) entfällt.  Operator-verifiziert remote mit allen
  drei aktiven Streams (mp3 / aac / opus).  **Erreichbarkeits-Fix dabei:** der
  Stream-`host` ist als `localhost` konfiguriert (nur auf dem Server selbst
  auflösbar) → ein Remote-Browser bekam `ERR_CONNECTION_REFUSED`.
  `reachableStreamUrl()` schreibt `localhost`/`127.0.0.1` jetzt auf den Host um,
  über den die App aufgerufen wird (`window.location`), für Wiedergabe **und**
  Share-Link; ein expliziter Host (Domain / dedizierter Icecast) bleibt
  unangetastet.  War ein vorbestehendes Stream-Config-Thema, kein Regression
  (jPlayer lud dieselbe URL).  **jPlayer-Lib lädt weiter global** — die
  Radio-Page (`index.phtml`) ist der letzte Nutzer (Teil 3/3), danach kann die
  Lib + der globale Load entfernt werden.

- **Zweite Tooltip-Lib (Tipsy) entfernt, auf qtip2 konsolidiert
  (JS-Modernisierung Stufe 0b, 2026-05-31, `38c4525`)** — Tipsy (2012,
  lokal geforkt, EOL) wurde global auf jeder Seite **neben** qtip2 geladen,
  aber nur an **einer** Stelle genutzt (`user.js`, der User-Rechte-Tooltip am
  `#type`-Dropdown).  Diese eine Stelle wurde auf qtip2 (die überall sonst
  genutzte Tooltip-Lib, 30+ Stellen) migriert; Tipsy danach komplett entfernt
  (globaler CSS+JS-Load aus `PageLayoutInitPlugin`, 4 Dateien gelöscht,
  3 `assets.json`-Einträge raus).  qtip2 bringt einen eingebauten
  `.ui-tooltip-tipsy`-Stil mit → die dunkle Optik bleibt 1:1.
  Operator-Browser-verifiziert (Tooltip erscheint nur bei Hover/Fokus,
  aktualisiert sich bei Typ-Wechsel).  Nebenbei zwei veraltete 0c-Asset-Hashes
  korrigiert (`audioplaytest.js`, `spl.js`).

- **Audio-Preview von jPlayer auf natives `<audio>` umgestellt
  (JS-Modernisierung Stufe 0c, Teil 1/3, 2026-05-31, `9792349`)** — der
  Vorschau-Player (Library-Einzeltrack, Playlist, Block, Show, geplanter
  Webstream) nutzt jetzt ein vanilla natives `<audio>`-Element statt des
  archivierten jPlayer (2014) + dessen Playlist-Plugin + Skin-CSS.  Neuer
  `preview_audio.js` (IIFE, behält die globalen Einstiegspunkte
  `playAllPlaylist`/`playBlock`/`playAllShow`/`stopPreview`, baut die Queue
  per `fetch` aus den bestehenden JSON-Endpoints, eigener Playlist-Manager
  mit next/prev + ended→next).  `AudiopreviewController` lädt in allen vier
  Preview-Actions `preview_audio.js`; JSON-Endpoints unverändert.  Toter
  Flash-Fallback in `audioplaytest.js` entfernt (native `canPlayType` ist
  maßgeblich).  Operator-Browser-verifiziert (Einzeltrack, Playlist, Block/
  Show, geplanter Webstream).  **jPlayer-Lib bleibt vorerst** — Dashboard-
  Stream-Player + Radio-Page nutzen sie noch (Teil 2/3 + 3/3, s. `BACKLOG.md`).
  Player-Styling ist aktuell roh (Browser-Default); LibreTime-Optik wird
  separat wiederhergestellt (Backlog).

- **Scheduled Line-Inputs via Liquidsoap `input.ffmpeg(dshow)`
  (Phase-F-2, 2026-05-30)** — die Audio-Erfassung geplanter
  Line-In-Items läuft jetzt direkt in Liquidsoap über
  `input.ffmpeg(format="dshow")` (in-process libavdevice), statt über
  den separaten `FfmpegLineinCapture`-Subprozess + `input.http`-Hop aus
  Phase F.  Ein Tool weniger im Signalweg: Liquidsoap öffnet das
  Windows-dshow-Device selbst, Pypo baut nur noch den
  dshow-Alternative-Name-Spec aus der Device-GUID und reicht ihn per
  Telnet an `linein.set_url` / `linein.start`.  `FfmpegLineinCapture`
  wird im Liquidsoap-Mode nicht mehr für die Audio-Erfassung verwendet;
  daraus importiert wird nur noch der reine Helper
  `_stable_id_to_dshow_audio` (dshow-Spec aus Device-GUID).

  Zwei im Live-Test (2026-05-29) gefundene Bugs sind hier enthalten:
  - **Device-Wechsel zwischen Shows** — `set_url` auf einer bereits
    laufenden `input.ffmpeg`-Quelle ist ein No-Op; das Device wechselt
    nur, wenn die Quelle vorher gestoppt wird.  Fix: `linein_start`
    nutzt **Mechanismus B** (stop → set_url → start), dasselbe Muster
    wie `recording_start`.
  - **Timer-Race beim Show-Übergang** — feuerten die
    `threading.Timer`-Callbacks zweier aufeinanderfolgender Shows in
    der Reihenfolge "Stop-der-alten nach Start-der-neuen", killte das
    `linein_stop` der alten Show die frisch geöffnete Quelle der neuen
    (Stille, live beobachtet 21:15:00).  Fix: ein generationsbasierter
    Guard (`_linein_generation`) in `_on_stop` — lock-frei und auf den
    Line-In-Teardown beschränkt, sodass Webstream/File-Übergänge (wo
    Webstream im Bus-Switch über Line-In rankt) unberührt bleiben.

- **NSSM-Service `RASTATIME-LIQUIDSOAP` DisplayName (2026-05-29)** —
  war "RASTATIME Liquidsoap" (mit Leerzeichen), passte nicht zum
  Service-Namen den `nssm`-Befehle + Doku nutzen.  Jetzt überall
  konsistent "RASTATIME-LIQUIDSOAP".  (Operator führt `nssm set
  RASTATIME-LIQUIDSOAP DisplayName "RASTATIME-LIQUIDSOAP"` auf der
  Live-Maschine aus; das Install-Script deckt Fresh-Installs ab.)

- **`docs/operator/MIGRATION.md` Storage-Bereinigung (2026-05-29)** —
  §4.4 + §4.5 erweitert um die Storage-Struktur-Bereinigung als Teil
  der Hardware-Migration: neuer Root `D:\stor` (SSD-B, außerhalb des
  Projektordners) + Wegfall der `imported/<owner-id>/`-Ebene.
  Enthält Code-Patch (MediaService.php), DB-Transaktion (cc_music_dirs
  + cc_pref + regexp_replace auf cc_files.filepath) und robocopy-
  Flattening.  Operator-Entscheidung: Daten-Migration im geplanten
  Wartungs-Stopp statt riskant auf der Live-Maschine.  Details in
  BACKLOG "Storage-Struktur-Bereinigung".

### Added

- **24/7-Aufnahme (Record-per-Hour) — durchgehendes Stunden-Archiv
  (2026-06-06, `80c3dbf` + `0127ff0` + `7b9a8bc` + `84c5c34` + `9b3d857`)** —
  ein kontinuierlicher Archiv-Recorder als zweiter Liquidsoap-`output.file`
  auf dem Bus, der rund um die Uhr aufnimmt und **stündlich rotiert** —
  unabhängig von Shows, erfasst also auch die Lücken, die Record-per-Show
  verpasst (AutoDJ-Filler, Stille, Unscheduled, Notfälle).  Für Compliance,
  Catchup und Notfall-Backup.  Konfiguration unter **Settings → Local
  Machine → „24/7 Recording Folder"** (oberhalb des in „Show Recording
  Folder" umbenannten Per-Show-Felds): Enable, Ordner (wird beim Speichern
  angelegt), Format (MP3/AAC/OGG/Opus, Default 192 kbps MP3), Bitrate,
  „Delete after (days)".  Dateien
  `<Ordner>/<YYYY-MM-DD>/<YYYY-MM-DD HH>-00.<ext>` in lokaler Zeit, nahtlose
  Stundenübergänge.  Bausteine:
  - **Recorder** (`80c3dbf`): `_render_hourly_recording_block` im
    `liquidsoap_config`-Renderer (`reopen_when`-Rotation; `seg` auf die
    aktuelle Stunde geseedet → kein Boot-Reopen; Tages-Unterordner via
    `file.mkdir`).  Per **Default aus** → Kommentar-Stub, Live-Stream
    unberührt bis zum Einschalten.
  - **Retention** (`0127ff0`): Pypo-Daemon löscht Tages-Ordner älter als N
    Tage (nur `YYYY-MM-DD`-Ordner im 24/7-Pfad; `0` = ewig behalten).
  - **Settings-UI** (`7b9a8bc` + Auto-Create-Fix `84c5c34`): neue Sektion +
    Umbenennung „Recording Folder" → „Show Recording Folder",
    jQuery-3-saubere Save-Handler auf dem jq3-Default.
  - **Cue-Sidecars** (`9b3d857`): pro Stunde ein `…-00.cues.json` mit
    Track-/Show-/Webstream-/Line-In-Marken (Offset in Sekunden ab
    Stundenbeginn) für den späteren Catchup-Player.
  Neu auf die **Phase-C5-Liquidsoap-Aufnahme-Architektur** aufgesetzt (der
  ursprüngliche 2026-05-22-FFmpeg-Tap-Plan war seit dem FfmpegRecorder-Delete
  obsolet).  Live-verifiziert: 11-h-Lauf, fast alle Dateien exakt 60 min,
  nahtlose Übergänge; 266 Playout-Tests grün (Render/Retention/Cue).  Manual:
  neues Kapitel `RECORD_PER_HOUR.md` + `LOCAL_MACHINE.md`-Update.

- **Floating UI (vendored) + rtTooltip-Helper (2026-06-01, `f07c53c`)** — die
  moderne Positionierungs-Lib Floating UI (UMD core+dom, ~22 KB) unter
  `js/libs/floating-ui/`, plus `js/airtime/common/tooltip.js` (rtTooltip) +
  `css/tooltip.css` — die Grundlage der qtip2-Ablösung (s. *Removed* /
  *Changed*).  Vanilla-First, kein Build-Schritt.

- **„My Podcast" (Station-Podcast) im Hauptmenü (2026-06-01, `b30326e`)** — die
  Station-Podcast-Seite (`/podcast/station`) war funktionsfähig, aber nur per URL
  erreichbar; der Menüeintrag war upstream deaktiviert (libretime#1320, Feature
  dort unfertig).  Nach der Vanilla-JS-Migration funktioniert sie in RASTATIME,
  daher bekommt sie einen Top-Level-Menüeintrag direkt über „Calendar"
  (Bullhorn-Icon, admin-sichtbar via `resource 'preference'`).

- **Scheduled Line-Inputs via Liquidsoap `input.http` (Phase-F,
  2026-05-29)** — geplante Line-In-Items im Schedule fließen jetzt
  durch die Liquidsoap-Engine.  Pattern analog zu Phase E
  (Webstreams), nur einfacher weil die HTTP-URL fix ist
  (`http://localhost:8000/linein-capture`, FfmpegLineinCapture's
  lokaler Icecast-Mount) und LineinEvent kein gain-Feld hat.

  **Konsequenzen für den Operator:**
  - **Line-In-Shows landen jetzt im Liquidsoap-Recording** — vorher
    waren reine Line-In-Shows still im .mp3-Archiv, jetzt komplett
    aufgenommen.
  - **Multi-Device-Support bleibt erhalten** — Pypo's
    FfmpegLineinCapture nutzt weiterhin die Windows-Audio-Endpoint-
    GUID aus dem Schedule-Item; Liquidsoap konsumiert nur den
    lokalen Icecast-Mount und kennt das Device nicht direkt.
  - **Hot-Plug-Recovery (USB-Cable raus/rein)** funktioniert
    weiterhin — FfmpegLineinCapture's Watchdog kümmert sich darum.
  - **Initiale Show-Latency ~5 s** (analog zu Webstream-Buffer).

  **Architektur-Entscheidung 2026-05-29:** Option B (input.http +
  bestehendes FfmpegLineinCapture) statt Option A (input.portaudio
  direkt).  Gründe:
  - `input.portaudio` hat **keine `set_device`-Method zur Laufzeit**
    → Device-Wechsel zwischen Shows würde Liquidsoap-Restart
    erfordern (Stream-Glitch).
  - `input.portaudio` nutzt PortAudio-Integer-Indizes (nicht stable
    across reboots), inkompatibel mit unserem Windows-Audio-Endpoint-
    GUID-System im Frontend.
  - `input.portaudio` hat keinen Auto-Reconnect bei USB-Plug-Out;
    FfmpegLineinCapture's Watchdog macht das transparent.
  - `input.external.rawaudio` mit ffmpeg-Pipe wäre möglich, aber PR
    [savonet/liquidsoap#5139](https://github.com/savonet/liquidsoap/pull/5139)
    (2026-05-06) zeigte einen Crash-Bug bei Subprozess-EOF.  Umgehen
    wir komplett indem wir ffmpeg als Pypo-Subprozess + Liquidsoap-
    HTTP-Konsum nutzen.

  Implementation:
  - Template `rastatime.liq.template`: neuer `${LINEIN_INPUT_BLOCK}`
    Placeholder mit `input.http(id="linein", start=false,
    self_sync=false, ..., "<FfmpegLineinCapture-URL>")` +
    `buffer(buffer=5.0, linein_raw)` Clock-Bridge-Wrapper.  Switch-
    Block um neuen Arm zwischen webstream und scheduled erweitert.
  - `liquidsoap_telnet.py`: 4 neue Convenience-Methoden
    (`linein_set_url`, `linein_start`, `linein_stop`,
    `linein_status`).
  - `liquidsoap_engine.py`: `linein_start(url=None)` / `linein_stop()`
    / `linein_status()` mit fail-soft try/except.  URL ist optional
    weil das Template eine fixe URL hard-codet.
  - `playout_scheduler.py`: `_on_linein_start` branches in der
    SCHEDULED-path auf `streaming_handled_externally` — Liquidsoap-
    Path ruft zusätzlich `engine.linein_start()` (FfmpegLineinCapture
    wird wie zuvor gestartet); `_on_stop` ergänzt um `was_linein` +
    Liquidsoap-Branch.
  - Tests: 22 neue (5 Renderer + 5 Telnet + 6 Engine + 6 Scheduler);
    voller Suite 231 pass + 2 skipped.

  **Bekannte Polish-Items (BACKLOG):** Live-Verifikation steht aus —
  wird mit der neuen Hardware nächste Woche zusammen mit Phase-E-
  Polish-Iteration getestet.  Bei sauberem Verhalten ist Phase F
  die letzte Vorbedingung für den Legacy-mpv-Code-Delete (~2000 LoC
  `mpv_engine.py` + `ffmpeg_streamer.py` + Scheduler-Branches).

- **Scheduled Webstreams via Liquidsoap `input.http` (Phase-E,
  2026-05-29)** — geplante Webstream-Items im Schedule laufen jetzt
  durch die Liquidsoap-Engine statt durch den Legacy-mpv-Adapter.
  Konkret: Pypo's `_on_webstream_start` schickt im Liquidsoap-Modus
  drei Telnet-Commands (`webstream.url <url>` → `var.set
  webstream.gain = <linear>` → `webstream.start`) an Liquidsoap, das
  daraufhin den `input.http`-Source aktiviert.  Beim Show-Ende
  `webstream.stop`.  Switch flippt automatisch sobald
  `source.is_ready(webstream)` true wird.

  **Konsequenzen für den Operator:**
  - **Webstream-Shows landen jetzt im Liquidsoap-Recording** (output.file
    vom internen Bus) — vorher waren reine Webstream-Shows still im
    .mp3 Archiv, jetzt komplett aufgenommen.
  - **Crossfade vom vorherigen Track zum Stream funktioniert nativ**
    über den scheduled→switch Übergang.
  - **Per-Stream Input-Gain** (cc_webstream.input_gain_db) wird in
    Pypo dB→linear umgerechnet und als `amplify`-Faktor an Liquidsoap
    weitergegeben — kein Unterschied im UI-Workflow.
  - **Initiale Show-Latency ~5 s** (Buffer-Build-up von input.http
    + 5 s Clock-Bridge Buffer) — Listener mit Player-Buffer merken
    das nicht (Player buffert eh ~10 s).

  Implementation:
  - Template `rastatime.liq.template`: neuer `${WEBSTREAM_INPUT_BLOCK}`
    Placeholder mit `input.http(id="webstream", start=false,
    self_sync=false, max_buffer=10.0, ...)` + `interactive.float
    ("webstream.gain", 1.0)` + `amplify({gain()}, buffer(buffer=5.0,
    webstream_raw))` wrapper.  Switch-Block um neuen Arm zwischen
    DJ-Sources und scheduled erweitert.
  - **Crossfade-Architektur-Fix als Side-Effect**: crossfade wraps
    jetzt NUR den `scheduled`-Source statt den ganzen `bus`.  Grund:
    Liquidsoap's crossfade-Operator akzeptiert keine self-syncing
    Sources (input.http + input.harbor beide), wirft Error 7 "This
    source may control its own latency".  Semantisch korrekt — DJ
    und Webstream sind kontinuierliche Live-Quellen ohne Track-
    Übergänge.
  - `liquidsoap_telnet.py`: 6 neue Convenience-Methoden
    (`webstream_set_url`, `webstream_set_gain`, `webstream_start`,
    `webstream_stop`, `webstream_status`, `webstream_url`).
  - `liquidsoap_engine.py`: `webstream_start(url, gain_db=None)` /
    `webstream_stop()` mit fail-soft try/except + dB→linear
    Conversion (`10 ** (gain_db/20)`).
  - `playout_scheduler.py`: `_on_webstream_start` + `_on_stop`
    branchen auf `streaming_handled_externally` — Liquidsoap-Path
    nutzt `engine.webstream_start/stop`, Legacy-mpv/VLC-Path
    unverändert.
  - Tests: 33 neue (9 Engine + 9 Scheduler + 6 Renderer + 9 Telnet);
    voller Suite 209 pass + 2 skipped.

  **Bug-Kette während Implementation (5 echte Bugs, alle gefixt):**
  - **#1 Liquidsoap-Cache-Stale**: Cache-File-Hash erfasste Template-
    Änderungen nicht zuverlässig — Liquidsoap lud Pre-Phase-E-Bytecode
    aus dem Cache.  Workaround: vor Restart explizit
    `del C:/Tools/liquidsoap/cache/*.liq-cache`.
  - **#2 request.queue für Streams falsch**: Liquidsoap's
    request.queue versucht HTTP-URLs als endliche Files zu fetchen
    (procol.external Mime-Type-Sniff, 29 s Timeout).  Funktioniert
    nicht für persistente Webstreams.  Dedizierter `input.http` ist
    das richtige Pattern.
  - **#3 crossfade(bus) rejects self-syncing sources**: Mit input.http
    UND input.harbor zusammen im switch crash mit Error 7.  Fix:
    crossfade nur um scheduled (Architektur-Änderung).
  - **#4 `self_sync=false` reicht nicht allein**: crossfade-Check ist
    compile-time auf input.http-Funktionssignatur basiert, nicht
    runtime-parameter.  Fix: zusätzlich `buffer()` Wrapper als
    Clock-Bridge.
  - **#5 Telnet Wire-Forms falsch geraten**: `webstream.set_url` und
    `webstream.gain.set` existieren nicht — die echten Commands sind
    `webstream.url <url>` und `var.set webstream.gain = <value>`.
    Live-`help`-Output war Wahrheits-Quelle.

  **Vorbedingung erfüllt**: Phase-E ist eine der zwei Vorbedingungen
  für den Legacy-mpv-Code-Delete.  Nach Phase-F (Line-Inputs) werden
  ~2000 LoC mpv_engine.py + ffmpeg_streamer.py + Scheduler-Branches
  gelöscht.

  **Bekannte Polish-Items (BACKLOG):**
  - Regelmäßige kleine Haker während Webstream (möglicherweise
    Hardware-bedingt — wartet auf neue Maschine).
  - Mountpoint /rastatime verschwand kurz während kurzer Tracks
    (möglicherweise PortAudio-Cascade).
  - Falscher Track-Schnipsel mittendrin im Webstream
    (Switch-Flip-Verhalten bei kurzem Buffer-Underrun).
  - ICY-Metadata-Forwarding vom Stream zu Hörern (heute nicht
    durchgereicht, nice-to-have für später).

- **Operator-Doc `docs/operator/LIQUIDSOAP_CUTOVER.md` (2026-05-28)**
  — step-by-step recipe for the permanent switch from the legacy
  mpv playback engine to the Liquidsoap production engine.
  Covers the antivirus exclusion (mandatory), NSSM-service setup,
  env-var configuration, restart sequence, smoke-test, end-to-end
  show-record verification, and rollback path.  English only
  (operator docs are administrative, not 4-language).

- **User-Manual `SETTINGS.md` §6 "Playout Engine" (EN/DE/FR/ES,
  2026-05-28)** — short section explaining what the three
  available engines (Liquidsoap, mpv, VLC) do well and where each
  is appropriate, with a pointer to the LIQUIDSOAP_CUTOVER doc
  for the actual switch.  Documents the deprecation of mpv / VLC
  and the conditions for the eventual delete (Phase-E + Phase-F).

### Deprecated

- **mpv and VLC playout engines (`RASTATIME_PLAYOUT_ENGINE=mpv`
  und `=vlc`, 2026-05-28)** — Liquidsoap is the production
  playout engine since Phase-C5.  Setting
  `RASTATIME_PLAYOUT_ENGINE=mpv` (the historical default) or
  `=vlc` now emits a `DeprecationWarning` on Pypo startup and
  the `Local-playback engine: …` log line is tagged
  `[DEPRECATED]`.  Operators should switch to
  `RASTATIME_PLAYOUT_ENGINE=liquidsoap`.

  The mpv (and VLC) engine code paths stay in the repo as
  fallback for two not-yet-ported schedule-item types:
  scheduled webstreams and scheduled line-inputs.  Those will
  move to Liquidsoap `input.http` / `input.wasapi` in the
  separate Phase-E (webstreams) and Phase-F (line-inputs)
  blocks.  After Phase-E + Phase-F land, ~2000 LoC of legacy
  engine code (`mpv_engine.py`, `ffmpeg_streamer.py`, related
  scheduler-branches) get deleted.

  **Recording was ALREADY Liquidsoap-only since C5 Teil 2d
  (2026-05-28)** — see the C5 entry below.  In the legacy
  mpv/VLC engine modes, show-record-start events log a
  warning and silently skip; the show plays normally, only
  the recording is missing.

### Changed

- **Recording-Pipeline auf Liquidsoap output.file migriert
  (Phase-C5 Komplett, 2026-05-27/28)** — die per-Show MP3-
  Aufnahmen kommen jetzt direkt aus dem internen Liquidsoap-
  Bus statt über einen separaten FFmpeg-Tap der Icecast-Mountpoint
  abzapfte.  Vorteile: keine HTTP-Source-Buffering-Lücke (~500 ms
  Tail-Cut entfällt), kein 404-Race im Bring-up, kein Watchdog-
  Respawn nötig (Bus-Tap kann nicht netzwerk-flappen), einheitliche
  Audio-Quelle = bit-identisch mit was Listener hören.

  Implementation (Operator-Decisions 2026-05-27):
    - **MP3@320kbps fest** (Archive-Qualität, statt historisch
      192/256 kbps); im `output.file(%ffmpeg(format="mp3",
      %audio(codec="libmp3lame", b="320k")), …)` Block.
    - **Recording vom internen Bus direkt** — Quelle ist der
      `bus` post-switch / post-crossfade / post-amplify.
    - **Mechanismus B** für Path-Switching: `recording.stop` →
      `var.set recording_path = NEW` → `recording.start` triple-
      command zwingt Liquidsoap die Filename-Function neu zu
      evaluieren.  Reality-test 2026-05-27 verifiziert: 100.3 %
      Recording-Duration (vs. expected) bei back-to-back-Switches
      mit < 1 s telnet-roundtrip.

  Operator-spürbare Änderung: kein Workflow-Unterschied
  (Show-Edit "Record this show"-Checkbox unverändert), aber:
  - **Recording-Mode gilt nur bei `RASTATIME_PLAYOUT_ENGINE=
    liquidsoap`** — im Legacy mpv/VLC-Modus ist Recording seit
    diesem Release nicht mehr verfügbar (FfmpegRecorder gelöscht).
  - **Antivirus-Exclusion Pflicht** — der Recording-Folder
    (`C:\Users\studio\Music\Recording\` oder operator-konfiguriert)
    MUSS in Bitdefender / Defender als Exception eingetragen
    werden.  Live-Test 2026-05-28 04:00–08:00 hat reproduzierbar
    gezeigt: ohne Exclusion verlieren lange Shows (>30 min) durch
    Real-Time-AV-Scan auf der wachsenden .mp3-Datei messbar
    Audio (88 % statt 100 % Duration bei einer 60-min Show).
    Mit Exclusion: 100.3 % Duration verifiziert über 30 min.

- **Liquidsoap PortAudio Bus-Split via `buffer(2.0)` + eigene Clock
  (Phase-C5 Side-Fix, 2026-05-28)** — der C5-Reality-Test deckte
  auf dass die Phase-C4 `clock.assign_new`-Allein-Variante nur die
  Main-Clock umbannte, nicht echt isolierte (alle Outputs liefen
  weiter im selben Worker-Clock).  Folge: jeder PortAudio-Underflow
  (CPU-/Disk-Last-Spike) crashte den ganzen Liquidsoap-Prozess
  mit-Recording und allen 3 Icecast-PUTs.  NSSM-Restart dauerte
  ~5 s.

  Real fix: `bus_for_portaudio = buffer(buffer=2.0, bus)` als
  asynchrone Clock-Bridge, der Buffer selbst per `clock.assign_new
  (id="portaudio_clock", sync="cpu", [bus_for_portaudio])` in einer
  eigenen wall-time-getriebenen Clock.  output.portaudio konsumiert
  bus_for_portaudio.  Burn-In #2 (2026-05-28 02:48–10:05, 7h 17m)
  verifiziert: 0 PortAudio-Crashes, Liquidsoap-uptime ungebrochen.
  Trade-off: lokales Monitor-Speaker läuft 2 s hinter Stream/Recording
  — akzeptabel für Operator-Monitoring.

### Removed

- **FfmpegRecorder + Lifecycle-Code (~693 LoC netto, 2026-05-28)** —
  `backend/playout/libretime_playout/engine/ffmpeg_recorder.py`
  komplett gelöscht (493 LoC) sowie die zugehörige Lifecycle-
  Maschinerie in `playout_scheduler.py`: `_show_record_lifecycle`,
  `_show_record_mid_show_respawn`, `_show_record_initial_start`,
  `_RECORDER_RETRY_*`-Konstanten, `_show_record_stop_events`-Dict,
  `_first_stream_listen_url` (~250 LoC).  Die zwei noch genutzten
  Helper (`build_output_path`, `sanitize_show_name`) wurden in das
  neue Modul `libretime_playout/recording_path.py` (~80 LoC)
  gerettet.  Operator-Decision irreversibel 2026-05-27 ("FfmpegRecorder
  Code komplett loeschen"), verifiziert durch Burn-In #2 vor dem
  Delete.

### Fixed

- **Liquidsoap Phase-C8 Reality-Test — 10 Bugfixes durch live
  Operator-Validierung gegen Liquidsoap 2.4.4 Windows-Build**
  (operator session 2026-05-26 Vormittag, Commits `9c8f891` …
  `f346e37`).  Der erste echte Stack-Run hat eine Reihe von
  Inkompatibilitäten zwischen meinem theoretischen Modell und
  dem konkreten savonet-Windows-Build aufgedeckt.  Alle gefixt;
  scheduled-tracks-Pfad ist jetzt **vollständig produktiv-testbar**
  (Audio im Browser + an der lokalen Soundkarte, Crossfades,
  ReplayGain, ICY-Metadata, Catch-Up-stabil).

  Konkrete Fixes:
    - `9c8f891` — Operator-Doku: Pypo muss aus `C:\rastatime\.venv\Scripts\python.exe`
      gestartet werden, nicht System-Python (sonst `No module named
      libretime_playout`).
    - `56cabf4` — `opus` als 4. Stream-Type im Renderer (das LibreTime
      cc_pref.stream_output_N akzeptiert seit jeher mp3/aac/ogg/opus,
      ich hatte opus übersehen).
    - `22690d9` → `e541558` — Liquidsoap 2.4 hat `output.icecast`'s
      `restart_delay=5.` kwarg entfernt, neue Form heißt `on_error:
      (string) -> float` Callback.  Erst auf `on_error=fun(_) -> 5.`
      umgestellt, dann gemerkt dass die 2.4-Signatur eigentlich ein
      Record-Typ `(restart_in : _, ...) -> _` ist und der einfache
      `fun(_)` nicht passt — komplett weggelassen, Liquidsoap-Default-
      Reconnect übernimmt.
    - `52b3b38` — Encoder-Block braucht `samplerate=…` weil Liquidsoap-
      internal frame samplerate 44100 Hz ist aber libopus nur 8/12/16/
      24/48 kHz akzeptiert.  Renderer liest jetzt `samplerate` aus
      cc_pref.stream_output_N (gleicher Pfad wie FfmpegStreamer) und
      clampt für opus invalide Werte auf 48000.
    - `c2d7155` — Liquidsoap 2.4 exposed `request.queue(id="X")` als
      Server-Commands `X.push` / `X.skip` / `X.queue` / `X.flush_and_skip`,
      NICHT als die legacy `request.queue.push` aus älteren Builds.
      LiquidsoapTelnetClient bekommt einen `queue_id`-Parameter
      (default `"scheduled"` matched die rastatime.liq).  Plus:
      `play()` prüft jetzt ob Liquidsoap-Reply mit `ERROR:` startet
      und flippt state auf ERROR statt silently auf PLAYING zu
      bleiben (das war der bisher schlimmste silent-failure-Modus).
    - `e82a0b4` — Doppelfix für zwei Show-Stopper:
      * Windows-Pfade brauchen `file://C:/…` (2 slashes), nicht
        `file:///C:/…` (3 slashes wie RFC 8089) — Liquidsoap 2.4
        strippt `file://` und behält `/C:/…` über das es als
        "Unknown protocol URI" abweist.
      * `fallback(track_sensitive=true, [scheduled, blank()])` hängt
        sich auf weil `blank()` nie ein Track-End-Event emittiert —
        die fallback wartet ewig auf einen Track-Boundary der nie
        kommt.  Umgestellt auf `track_sensitive=false` damit der
        scheduled-source sofort übernimmt sobald Requests da sind.
    - `1d131a6` — Pypo's PlayoutScheduler bekommt einen
      `streaming_handled_externally: bool` flag.  Bei
      `engine_kind=liquidsoap` werden die FfmpegStreamer-Subprocesses
      gar nicht erst gespawnt — Liquidsoap hält ja schon die Icecast-
      Mounts, parallele FFmpeg-Spawns würden mit 403 "mount taken"
      scheitern.
    - `5c82b47` — Deferred-Stop in LiquidsoapEngine: `stop()` sendet
      nicht mehr sofort `scheduled.skip`, sondern markiert nur die
      Intention + armt einen 500ms-Timer.  `play()` innerhalb des
      Fensters mit gleichem URI cancelt beide Calls (Pypo's catch-up-
      pattern feuert stop+play+stop+play für den gleichen Track 2-3×
      hintereinander wenn die Schedule-API ein Event re-identifiziert).
      Plus: lokales Audio via `output.wasapi` ins `.liq` (zunächst).
    - `f346e37` — `output.wasapi` ist nicht im savonet Liquidsoap-
      2.4.4-Windows-Build (`--list-functions` zeigt nur `output.ao` /
      `output.portaudio` / `output.audio_video` / `output.external`).
      Auf `output.portaudio` umgestellt — PortAudio nutzt auf Windows
      unter der Haube WASAPI/DirectSound.  Liquidsoap-Clock wechselt
      automatisch in `self-sync mode` (PortAudio wird Clock-Master)
      was Drift zwischen Icecast und Soundkarte verhindert.

  **Operator-bestätigt 2026-05-26 13:30 Uhr:** scheduled Tracks der
  Test-Show um 13:30 sind lokal via Soundkarte UND im Webstream
  hörbar.  Crossfades sauber, ReplayGain-Ausgleich wirkt, ICY-Title
  propagiert zu allen 3 Icecast-Mounts.

  Test-Suite: **113 Tests grün in ~3.3 s** (5 neue durch die C8-Fixes:
  3 deferred-stop + 2 local-output).  Production-Path unverändert —
  `RASTATIME_PLAYOUT_ENGINE` defaultet weiter auf `mpv`.

### Added

- **Liquidsoap Phase-C7 + C8 — Pypo Auto-Render bei Start +
  Operator-Integration-Test-Guide** (Operator-Entscheidung
  2026-05-26 "C7+C8 vor C4+C5 vorziehen", Seamless-Bus-Mix
  Phase 2).

  Phase-C7 verdrahtet das Pypo-Bootstrap mit dem C3-Renderer
  hinter dem `RASTATIME_PLAYOUT_ENGINE=liquidsoap` Feature-Flag:

    - `__main__.py` hat jetzt einen `_render_rastatime_liq_at_startup()`
      Helper, der beim Pypo-Start die `cc_pref.stream_output_N`
      Rows liest, die operator-konfigurierten Pfade aus env-vars
      auflöst und die finale `rastatime.liq` atomar nach dem
      Liquidsoap-Tools-Verzeichnis schreibt.
    - Idempotent: wenn sich gegenüber dem letzten Render nichts
      geändert hat, wird die Datei nicht neu geschrieben und Pypo
      loggt nur ein `INFO  up-to-date — no restart needed`.  Wenn
      sich etwas geändert hat, kommt ein `WARN  Rendered … RESTART
      the RASTATIME-LIQUIDSOAP NSSM service` — Operator muss den
      Service manuell restarten (wir bouncen NSSM bewusst nicht
      automatisch, um Credential-Tippfehler nicht stillschweigend
      live zu schalten).
    - Skelett-Warning für die Liquidsoap-Engine entfernt — die
      Engine ist seit C2 voll funktional und braucht keinen
      "raises NotImplementedError" Hinweis mehr.
    - Neue Env-Vars dokumentiert im Modul-Docstring:
      `RASTATIME_LIQUIDSOAP_HOST` / `_PORT` /
      `_CONFIG_PATH` / `_LOG_PATH` / `_CROSSFADE_SECONDS`.

  Phase-C8 ist ein **Operator-Integration-Test-Guide**, weil ein
  echter Liquidsoap-Spin-up nicht im pytest-Setup machbar ist:

    - `docs/operator/LIQUIDSOAP_PHASE_C8.md` — Schritt-für-Schritt-
      Guide: NSSM-Service installieren, Pypo im Liquidsoap-Modus
      starten (rendert .liq), liquidsoap.exe --check Sanity, NSSM
      starten, Test-Track in cc_schedule eintragen, Browser-
      Playback prüfen (Audio, Crossfade, ReplayGain, ICY-Title),
      strukturierter Bericht-Template am Ende.
    - Doku weist explizit darauf hin was C8 NICHT abdeckt
      (DJ-Sources → C4, Recording → C5) und wie der Operator
      während C8 mit gleichzeitig laufendem mpv-DJ-Listener
      umgeht.

  Damit ist der **scheduled-tracks-Pfad** über Liquidsoap
  vollständig in Operator-Hand testbar.  Production-Path
  unverändert (Default bleibt `mpv`).

  Combined engine + config suite weiter bei **101 Tests grün
  in 2.5 s** — keine neuen Unit-Tests in diesem Schritt
  (Bootstrap-Code ist zu eng an Module-Init gekoppelt um
  sinnvoll in pytest zu kapseln; die einzelnen Bausteine —
  Renderer, Engine, Telnet — sind bereits unabhängig getestet).

- **Liquidsoap Phase-C6 (Teil 2) — ICY-Metadata via
  PlayoutEngine-Vertrag + 8 neue Tests** (Seamless-Bus-Mix
  Phase 2).  Erweitert den `PlayoutEngine`-ABC um einen
  optionalen `metadata: Optional[Dict[str, str]]` Parameter
  auf `play()` und reicht Track-Title / Artist / Show-Name
  vom Pypo-Scheduler bis in die `annotate:`-Envelope der
  LiquidsoapEngine durch.  Liquidsoap propagiert die
  metadata automatisch in alle `output.icecast`-Blöcke
  (kein zusätzlicher telnet-`metadata.update` Call nötig).

  Änderungen:
    - `interface.py` — `play()` Signatur erweitert um
      `metadata: Optional[Dict[str, str]] = None`,
      ausführlich dokumentiert.
    - `mpv_engine.py` + `vlc_engine.py` — Parameter
      angenommen + ignoriert (mpv/VLC sind local-only,
      Icecast-Metadata kommt im mpv/VLC-Pfad weiter aus
      FfmpegStreamer `-metadata`).
    - `liquidsoap_engine.py`:
       * `play()` reicht `metadata` an `_build_annotate_uri` weiter
       * `_build_annotate_uri()` erweitert um `metadata` kwarg —
         hängt nach cue/gain Keys weitere `key="value"` Paare an
         (None / "" Werte werden silently übersprungen)
       * Neuer `_escape_annotate_value()` Helper (Backslash + Quote
         Escape, gleiche Semantik wie `LiquidsoapTelnetClient._escape_value`)
       * Log-Line um `meta=` Spalte erweitert
    - `playout_scheduler.py`:
       * `_on_file_start()` baut `track_metadata = {title, artist,
         show_name}` aus dem FileEvent + reicht es an `engine.play()`
       * Resume-Path (`_resume_current_event` nach Pypo-Restart)
         macht das gleiche, mit `isinstance(FileEvent)` Guard so
         dass Webstream/Linein-Resumes nicht den Parameter setzen
         (deren Metadata kommt ja vom Stream selbst).

  8 neue Tests in `tests/engine/test_liquidsoap_engine.py`:
    - `_build_annotate_uri` mit metadata-only (kein cue, kein gain)
    - metadata mit `None` / "" Werten — Skip-Verhalten
    - leerer metadata-Dict → kein annotate-Wrapper
    - Quote-Escape in metadata-Wert
    - Backslash-Escape in metadata-Wert
    - Alle vier (cue_in + cue_out + gain + metadata) gleichzeitig
      — Order-Check: cue, gain, dann metadata
    - End-to-End `play(metadata=...)` → richtiger Payload bei
      `request_queue_push`
    - `play()` ohne metadata bleibt rückwärts-kompatibel

  Test-Suite nun **101 Tests** (43 Engine + 17 Telnet + 36 Config
  + 5 FFmpeg-Streamer-Gain), alle grün in ~2.5 s.

  Damit ist Phase C6 vollständig: scheduled tracks werden mit
  ReplayGain compensiert, kreuzgefadet, und tragen ICY-Metadata
  zu allen drei Icecast-Mounts.  Mpv/VLC-Pfad unverändert —
  der neue `metadata`-Parameter wird dort ignoriert.

- **Liquidsoap Phase-C6 (Teil 1) — Crossfade + ReplayGain
  im `.liq`-Bus + 12 neue Tests** (Operator-Entscheidung
  2026-05-26 "C6 vor C4 vorziehen", Seamless-Bus-Mix Phase 2).
  Erweitert den `rastatime.liq`-Bus um die zwei Liquidsoap-
  Operatoren die die echten "live-radio"-Eigenschaften
  einbringen — sauber zwischen Tracks rüberfaden und
  Lautheits-Sprünge ausgleichen.

  Template-Changes (`config/rastatime.liq.template`):
    - Neuer Platzhalter `${CROSSFADE_DURATION}` (default 2.0 s)
    - `bus = crossfade(duration=..., bus)` zwischen
      consecutive `request.queue` items.  `duration=0.` setzt
      Crossfades effektiv ab.
    - `bus = amplify(override="replaygain_track_gain", 1., bus)`
      multipliziert den Bus mit dem ReplayGain wenn die
      `annotate:replaygain_track_gain="X dB"` Metadata vorhanden
      ist (die C2-Engine setzt das aus `cc_files.replay_gain` +
      `cc_pref.replay_gain_modifier`).

  Renderer-Changes (`liquidsoap_config.py`):
    - Neuer kwarg `crossfade_duration: float = 2.0` für
      `render_rastatime_liq()` + `write_rastatime_liq()`
    - CLI: neues `--crossfade-duration` Flag
    - Neuer Helper `_format_crossfade_duration()` — rendert
      Liquidsoap-konforme Float-Syntax (`2.0`, `1.25`, `0.0`,
      Rundung auf 2 Nachkommastellen)
    - Defaults-Konstante `DEFAULT_CROSSFADE_DURATION = 2.0`
      matched die historische `cc_pref.default_crossfade_seconds`
      Vorgabe.

  12 neue Tests:
    - `_format_crossfade_duration` mit 8 parametrisierten
      Input-Cases (Int, Float, fractional, Rundung)
    - Custom-Duration im gerenderten Template
    - Default-Wert `2.0` im gerenderten Template
    - Crossfade explizit auf 0 → `duration=0.0` (no-op)
    - Crossfade fraktional (1.25 s)
    - Defaults-Render-Test prüft zusätzlich `crossfade(`
      und `amplify(...)` Vorkommen

  Test-Suite nun **93 Tests**, alle grün in ~2.5 s.

  Production-Path unverändert.  ICY-Metadata-Push (Teil 2 von
  C6) — der PlayoutEngine-Vertrag muss um optionalen
  `metadata`-Parameter erweitert werden (alle drei Engines
  + Scheduler-Aufrufstellen) — folgt als separater Commit.

- **Liquidsoap Phase-C3 — Produktions-`.liq` Template +
  Python-Renderer + 25 Unit-Tests** (operator go 2026-05-26,
  Seamless-Bus-Mix Phase 2 Variante A).  Operator decisions:
  Credentials aus `libretime.conf` + cc_pref (Single Source of
  Truth), indefinite-retry-mit-5s-backoff für Icecast-Bring-up,
  `blank()`-Fallback für leere `request.queue`.

  New / changed files:
    - `backend/playout/config/rastatime.liq.template` — komplett
      neu geschriebene produktionsbereite Version (ersetzt das
      kommentierte Phase-B Skelett).  Aktivierter telnet-Server
      auf `127.0.0.1:1234`, Log-File via `settings.log.file.path`,
      `request.queue(id="scheduled")` wrapped in
      `fallback([scheduled_q, blank()])` für persistente Icecast-
      PUTs, `${ICECAST_OUTPUTS}` Platzhalter für gerenderte
      `output.icecast(...)` Blöcke.
    - `backend/playout/libretime_playout/liquidsoap_config.py` —
      neuer `render_rastatime_liq()` + `write_rastatime_liq()`
      + CLI-Entry-Point `python -m libretime_playout.liquidsoap_config
      render --out C:/Tools/liquidsoap/rastatime.liq`.  Liest
      `cc_pref.stream_output_N` JSON-Blobs (gleiche Quelle wie
      die bisherigen FFmpeg-Streamer), rendert pro enabled
      Stream einen `output.icecast(...)` Block mit dem
      richtigen Codec (mp3 → libmp3lame / aac → adts/aac /
      ogg → libvorbis), Bitrate, Host/Port/Mount/User/Pass +
      `restart_delay=5., fallible=true` (für indefinite retry).
      Atomic-Write via `.tmp` + `os.replace`, BOM-frei (Phase-0
      hatte BOM-Trip), Idempotenz-Check zurück
      `True/False = changed/unchanged`.
    - `backend/playout/tests/test_liquidsoap_config.py` —
      25 Tests: String-Escape (Quotes, Backslashes), Codec-
      Mapping (mp3/aac/ogg), Bitrate-Substitution,
      Mount-Leading-Slash-Normalisierung, unbekannter Stream-
      Typ → `ValueError`, leere Stream-Liste → Kommentar-Stub,
      mehrere Streams hintereinander, vollständiger Template-
      Render mit Defaults + Custom-Telnet/Log, BOM-Vermeidung,
      Atomic-Write ohne `.tmp`-Leftover, Idempotenz-Check
      (unchanged → `False`), Regression-Guard "kein
      `${...}` darf nach Render im Output sein".  Alle 25 grün
      in ~0.1 s.

  Kombinierte Test-Suite jetzt **82 Tests** (24 Config-Renderer
  + 35 Engine + 17 Telnet + 5 FFmpeg-Streamer-Gain + 1 Telnet-
  Edge-Case).  Alles grün in ~2.4 s.

  Production-Path unverändert.  C4 wird input.harbor + switch()
  ins Template injektieren, C5 output.file für Recording, C6
  crossfade + amplify wrappen, C7 verdrahtet Pypo so dass der
  Render-Schritt beim Start mit `RASTATIME_PLAYOUT_ENGINE=liquidsoap`
  automatisch läuft (heute manuell via CLI).

- **Liquidsoap Phase-C2 — LiquidsoapEngine play/stop/close
  wire-up gegen Telnet-Client + 35 Unit-Tests** (operator go
  2026-05-26, Seamless-Bus-Mix Phase 2 Variante A).  Replaces
  the Phase-B `NotImplementedError` stubs in
  `backend/playout/libretime_playout/engine/liquidsoap_engine.py`
  with a working implementation that talks to a long-running
  Liquidsoap subprocess over the C1 telnet client.

  * `play(uri, cue_in, cue_out, gain_db)` normalises Windows
    paths (`C:\…` → `file:///C:/…`), wraps the URI in a
    Liquidsoap `annotate:` envelope when cue points or gain
    are present, then sends `request.queue.push <annotate-uri>`
    via telnet.  Numeric reply (the request id) is captured for
    diagnostics.  Telnet errors flip `state = ERROR` and log
    but never propagate out — the Pypo scheduler treats
    play-exceptions as fatal so we deliberately swallow.
  * `stop()` sends `request.queue.skip` and flips state to
    `STOPPED`.  Same swallow-on-error policy.
  * `close()` forwards to `telnet.close()`.  Does NOT terminate
    the Liquidsoap subprocess — that's NSSM's job.
  * `wait_until_stopped()` is a true `return True` — Liquidsoap
    has native gapless transitions, so the 500 ms tail-flush
    hack in the mpv path goes away once the Liquidsoap engine
    is the active backend.
  * `set_audio_device()` stays a warn-only no-op — runtime
    device switching needs `.liq`-script reconfiguration and
    is deferred to Phase D.
  * Telnet client is injectable via constructor for tests
    (`telnet_client=` kwarg), defaults to building a real
    client from `RASTATIME_LIQUIDSOAP_HOST` / `_PORT` env vars.

  New helpers documented + tested:
    - `_normalise_uri` — Windows drive-letter path → `file:///`
      forward-slash form (regex-detected, three-slash variant
      per RFC 8089 which Liquidsoap requires).
    - `_build_annotate_uri` — composes the
      `annotate:cue_in="N",cue_out="N",replaygain_track_gain=
      "X dB":<uri>` envelope; omits the wrapper entirely when
      no annotations are needed.
    - `_extract_request_id` — pulls Liquidsoap's numeric
      request-id reply out of (possibly multi-line) responses.
    - `_redact` — strips password from `http://user:pass@…`
      URIs in log lines (mirrors `MpvPlayoutEngine._redact`).

  New test file
  `backend/playout/tests/engine/test_liquidsoap_engine.py` —
  35 tests with `MagicMock(spec=LiquidsoapTelnetClient)`
  injected (no real socket I/O): URI normalisation for
  Windows back/forward slashes + already-prefixed URIs + HTTP
  passthrough; annotate building for every combination of
  cue_in/cue_out/gain_db including the no-annotation early-out
  and zero-gain epsilon; play→PLAYING state transition;
  numeric/multi-line/non-digit request-id parsing; stop→STOPPED
  + skip telnet call; telnet `ConnectionError` swallowed in
  play/stop/close without propagating; close idempotency;
  `wait_until_stopped` truly immediate (not polling);
  `set_audio_device` warn-only; both micro-helpers
  (`_extract_request_id`, `_redact`) exercised independently.
  All 35 pass in ~0.07 s.

  Combined engine suite now at **57 tests** (35 new + 17 from
  C1 + 5 pre-existing FFmpeg-streamer-gain) — all green in
  ~2.2 s.

  No production-path change.  `RASTATIME_PLAYOUT_ENGINE` still
  defaults to `mpv`; switching to `liquidsoap` will now reach a
  *working* play/stop loop but will fail at telnet-connect
  because there's no `rastatime.liq` running yet (that's Phase
  C3 — produktions-.liq Script).

- **Liquidsoap Phase-C1 — Telnet-Client volle Implementation
  + 17 Unit-Tests** (operator go 2026-05-26, Seamless-Bus-Mix
  Phase 2 Variante A).  Replaces the Phase-B
  `NotImplementedError` skeleton in
  `backend/playout/libretime_playout/engine/liquidsoap_telnet.py`
  with a working thread-safe TCP-telnet client for Liquidsoap's
  server-line protocol.

  * Lazy-connect on first `send_command`; explicit `connect()`
    and `close()` for tests / shutdown.
  * `threading.Lock`-serialised socket I/O so notify-thread,
    recorder-thread and source-switcher-thread can't interleave
    bytes on the wire.
  * `END` sentinel parser accepts both `\nEND\n` (Linux build)
    and `\nEND\r\n` (Windows build of Liquidsoap), plus the
    empty-response special case `END\n` / `END\r\n`.
  * Receive buffer carried across calls so any bytes pipelined
    past the sentinel survive to the next `recv()`.
  * One-shot reconnect-and-retry on `OSError` / `ConnectionError`;
    after second failure the exception propagates so the
    scheduler can decide.
  * Convenience wrappers: `request_queue_push(uri)`,
    `request_queue_skip()`, `metadata_update(dict)` with
    backslash + double-quote escaping, `var_set(name, value)`,
    `help()`.

  New test file
  `backend/playout/tests/engine/test_liquidsoap_telnet.py` —
  17 tests against an in-process fake TCP server
  (`_FakeLiquidsoapServer`) covering basic roundtrip, empty +
  multiline responses, auto-newline append, reconnect on stale
  socket (both retry-then-fail and retry-then-success via
  `FlipFlopServer`), connection-refused → `ConnectionError`,
  all 5 convenience wrappers including metadata-update quote +
  backslash escaping, idempotent `connect` / `close`, CRLF END
  sentinel handling (Windows builds), CRLF empty response.
  All 17 pass in ~2.2 s on Windows Python 3.12.

  No production-path change yet — Engine adapter `play` /
  `stop` / `close` still raise `NotImplementedError`; that
  wires up in Phase C2.

- **Liquidsoap Phase-B skeleton — engine adapter + telnet client
  + .liq template** (operator go 2026-05-25, Seamless-Bus-Mix
  Phase 2 Variante A).  Inert until operator switches
  `RASTATIME_PLAYOUT_ENGINE=liquidsoap`; default stays `mpv`.

  New files:
    - `backend/playout/libretime_playout/engine/liquidsoap_telnet.py`
      — thread-safe TCP-telnet client skeleton for Liquidsoap's
      server-line protocol on `127.0.0.1:1234`.  Class structure,
      connection-lifecycle stubs, command wrappers
      (`request_queue_push`, `metadata_update`, `var_set`,
      `request_queue_skip`, `help`) — all raise
      `NotImplementedError` pending Phase-C wire-up.
    - `backend/playout/libretime_playout/engine/liquidsoap_engine.py`
      — `LiquidsoapPlayoutEngine` implementing the same
      `PlayoutEngine` ABC as the mpv / VLC adapters.  `play`,
      `stop`, `close`, `set_audio_device`, `get_state`,
      `wait_until_stopped` all present.  `wait_until_stopped` is
      a true no-op-returning-True because Liquidsoap has native
      gapless transitions — that's the whole reason for the
      migration.
    - `backend/playout/config/rastatime.liq.template` — heavily-
      commented Liquidsoap-script outline showing the target
      Phase-C architecture: telnet-server enable, request.queue
      for scheduled tracks, input.harbor for Master/Show DJ,
      `switch(...)` for source switching, `crossfade(...)`,
      `amplify(override="replaygain_track_gain", ...)`, 3 ×
      `output.icecast` (mp3/aac/ogg) with persistent PUT.  All
      blocks commented out — this is the design contract for
      Phase C, not a runnable script yet.

  `__main__.py` engine-factory extended: third option `liquidsoap`
  alongside `mpv` and `vlc`.  Engine instantiates cleanly but
  scheduler will hit `NotImplementedError` on first track play,
  with a clear `Logging::critical` pointing at the BACKLOG entry.

  No production-path change.  Operator-facing risk in this
  commit: zero — feature-flag is env-var-gated and default is
  unchanged.

### Fixed

- **Playout: tail-flush wait raised from 200 ms to 500 ms —
  Seamless-Bus-Mix Phase 1 follow-up 2** (operator follow-up
  2026-05-25).  After commit 2b2a787 the operator confirmed
  the wait now greift (visible in playout-stdout.log as a
  202 ms gap between the scheduler `STOP` event and `mpv
  stop`), but tails of longer tracks were still being clipped
  by a few seconds.  Operator decision: bump the wait to
  500 ms on all four stop sites (`_on_file_start`,
  `_on_webstream_start`, `_on_linein_start`, `_on_stop`).
  Math on a 9.9 s-cue_out track: `9.9 − 0.5 (mpv-start
  latency after parallel-stops) + 0.5 (tail wait) ≈ 9.9 s`
  effective playback.

  Operator preference recorded for future iterations: every
  track should play to its configured cue_out regardless of
  duration; a short pause on track transitions is acceptable.

- **Playout: short-track tail cut — Seamless-Bus-Mix Phase 1
  follow-up** (operator follow-up 2026-05-25).  After the
  initial Phase-1 commit landed, the operator still heard
  the tail-cut on the 10.1-s `TOH-Jingle 12 Uhr` (cue_out
  9.9 s) — clipped at ~8.4 s.  Two root causes that the
  first commit didn't cover:

  1. The `_on_stop` handler (the second track-end stop
     path, fired by the track-end Timer in parallel with
     `_on_*_start` for the next event) hard-stopped mpv
     and the FFmpeg streamers without the new
     `wait_until_stopped` guard.  Because Python's
     `threading.Timer` makes no ordering guarantee for two
     timers firing on the same wallclock instant, `_on_stop`
     fired first about half the time and set the engine to
     STOPPED before `_on_file_start`'s wait ever saw a
     non-stopped state.  Added the same bounded 200 ms
     `wait_until_stopped` in `_on_stop` so this path also
     gives the previous file a brief grace period.
  2. `_stop_streamers()` ran the three FfmpegStreamer
     `stop()` calls sequentially — each costing ~500 ms for
     its graceful 'q'-exit handshake — for a total of
     ~1.5 s of latency injected into the next track's
     mpv-start.  That latency was the dominant component
     of the ~8.4 s observed clip on the 9.9 s-cue_out
     jingle (9.9 − 1.5 ≈ 8.4).  Switched to threaded
     parallel stops with a 4-s join timeout per thread;
     the total cost is now bounded by the slowest single
     streamer (~500 ms) instead of the sum.

  Expected effect: short tracks should now play
  consistently up to (or very close to) their configured
  cue_out, since the next-track mpv-start latency drops
  from ~1.5 s to ~0.5 s and both stop paths respect the
  200 ms decode-tail flush.

- **Playout: short-track tail cut at next-track time —
  Seamless-Bus-Mix Phase 1** (operator request 2026-05-25).
  Symptom: short tracks (4–10 s) regularly lost their last
  1–2 s of audio in the Icecast output, most noticeable on
  the transition from a scheduled track to a scheduled
  webstream item.

  Root cause: `playout_scheduler.py::_on_*_start` (file,
  webstream, line-in) hard-stopped mpv and all three
  FfmpegStreamer instances the instant the scheduler-clock
  reached the next track's start time, regardless of whether
  mpv had actually finished decoding (and ffmpeg's `-re`-
  paced read had actually finished encoding) the previous
  file's tail.  On short files the gap between scheduler-
  clock and mpv's `end-file` event was large enough to clip
  audibly.

  Fix: new `PlayoutEngine.wait_until_stopped(timeout)`
  method, overridden in `MpvPlayoutEngine` with a real
  blocking wait on a `threading.Event` that is set by the
  libmpv `end-file` event callback and cleared on
  `loadfile`.  All three `_on_*_start` paths now call
  `wait_until_stopped(timeout=0.2)` immediately before their
  hard-stop, giving the previous file up to 200 ms to flush
  its tail.  Common case (previous track already ended
  naturally) returns immediately, no perceptible delay.

  Phase 2 of the Seamless-Bus-Mix work (persistent
  Icecast-PUT connection so listeners don't get kicked on
  every track change) is parked on `BACKLOG.md` for a
  separate dedicated session — A vs. B architecture
  decision happens at that kickoff.

### Added

- **Smart Block: within-block spread for the exclude-played-
  lately filters** (operator request 2026-05-25).  The two
  exclude filters (`exclude_played_lately` for tracks +
  `exclude_artists_lately` for artists) so far only kept the
  candidate pool clean of items that played in the last N h
  via `cc_playout_history`.  That SQL filter does not look at
  what the smart block itself is about to play, so the block
  could still hold e.g. two Beatles tracks back-to-back inside
  the same generation.

  New second pass `Block::applyWithinBlockSpread()` runs after
  the track-list build in `getListOfFilesUnderLimit`.  For each
  slot of the originally-selected track list:
    1. Try the original track first.
    2. If it conflicts with the elapsed-time spread window of
       the tracks already placed, pull a non-conflicting
       replacement from the broader SQL-filtered pool
       (up to 500 tracks).
    3. If no non-conflicting replacement is left, place the
       original anyway and emit a `Logging::warn` so the
       operator sees in `legacy.log` when the pool was too
       narrow for the configured spread (operator decision
       2026-05-25 — "Track stehen lassen + Warnung loggen").

  Block length stays the same (same slot count, original
  block-limit honoured); only the track choice shifts.
  Replacement order is deterministic (first non-conflicting
  track in the pool order), so re-generating the same block
  on the same inputs yields the same result.

  Artist lookups for the broader pool are done in a single
  `SELECT id, artist_name FROM cc_files WHERE id IN (...)`
  query at the start of the pass, so the spread loop itself
  is in-memory only.  No schema change.

### Changed

- **Weekly Schedule widget scaled up to 670 px width**
  (operator request 2026-05-25).  Container `max-width` raised
  from 400 px to 670 px, all other dimensions scaled
  proportionally (≈ 1.67× factor):
    - Body `font-size` 1em → 1.2em (em-based padding / gap
      values inherit the new scale automatically).
    - Header `padding-bottom` + `margin-bottom` 6px → 10px;
      nav buttons `padding` 2/8 → 4/14, `font-size` 1.1em →
      1.3em.
    - Tab strip `margin-bottom` 6 → 10, tab `padding` 4 → 8,
      active-tab border-bottom 2 → 3 px, day-of-month
      `font-size` 1em → 1.15em.
    - Content area `min-height` 120 → 200 px; day-panel
      `max-height` 470 → 790 px (matches the new iframe
      height); scrollbar 6 → 8 px wide.
    - Row `padding` 6/8 → 10/12, `gap` 0.8em → 1em, current-
      show left-border 3 → 4 px.

  Settings page (Settings → Widgets → Weekly Schedule)
  iframe + embed-snippet defaults raised from `width="400"
  height="560"` to `width="670" height="940"` so the preview
  + the copy-paste embed code match the new dimensions out of
  the box.  Operator-doc width line updated in WIDGETS.md
  EN/DE/FR/ES.

### Changed

- **Dashboard header: `source-info-block` → `status-info-block`,
  new Auto-DJ shortcut button** (operator request 2026-05-24).
  Four edits to the master panel header partial:
    1. `<h3>Source Streams</h3>` → `<h3>Status</h3>`.
    2. CSS class `.source-info-block` renamed to
       `.status-info-block` throughout the template, both
       stylesheets (`styles.css`, `masterpanel.css`, 27 hits
       combined) and the layout partial that injects the
       header.
    3. Tighter `padding-top` on the source-status `<ul>`
       (10 px → 2 px) — operator wanted the Master / Show /
       Auto-DJ rows closer together to make room for the new
       button without stretching the header.
    4. New `<li class="auto-dj-item">` row under Show Source
       with a small dark pill-button "⚙ AUTO DJ" linking to
       `/preference/auto-dj` (same tab, same window).  A 2-px
       red underline below the button is shown via the
       `.auto-dj-active` class on the `<li>` only when
       `Application_Model_Preference::GetAutoDjEnabled()`
       returned true at render time — operator-visible
       Auto-DJ status from any dashboard page at a glance.

  The Auto-DJ status is read at page-render time, not
  AJAX-polled — toggling Auto-DJ from the Preferences page
  surfaces in the header on the next page navigation.  No
  extra HTTP round-trips per page load.

### Fixed

- **Smart Block: Save button silently fails for blocks with the
  exclude-artists filter** (operator report 2026-05-24).
  `cc_blockcriteria.criteria` is `VARCHAR(32)`.  The criteria
  names introduced on 2026-05-23 were 29 and 35 characters long:
  the `..._hours` row hit PDO 22001 ("Wert zu lang für Typ
  character varying(32)"), Propel aborted the whole
  `saveSmartBlockCriteria()` transaction, the JSON response
  never arrived, and the frontend stayed stuck on the loading
  icon — operator could not see the updated track-match count
  and had to re-open the block to edit again.

  Fix in `Application_Model_Block::storeCriteriaIntoDb()`:
  rename the persisted criteria from
  `exclude_artists_played_lately` / `..._hours` to
  `exclude_artists_lately` / `..._hours` (22 / 28 chars, both
  fit in VARCHAR(32)).  Load path accepts both names so any
  rows the operator already managed to insert with the v1 name
  are still honoured.  Save path runs a `DELETE FROM
  cc_blockcriteria WHERE criteria IN (v1-names)` cleanup first
  so the next save returns to a clean two-row state.  Internal
  `$storedCrit` keys (`exclude_artists_played_lately[_hours]`)
  stay unchanged so the rest of the code (form fields, WHERE
  clause) needed no edits.

  No schema migration — chose the rename over a column widen
  because (a) zero downtime, (b) consistent with the existing
  `exclude_played_lately` / `..._hours` names (27 / 21 chars,
  both well within 32), (c) the operator's existing
  `exclude_played_lately` filter was never affected because
  the longest name there is 27 chars.

### Added

- **Smart Block: "Exclude artists played lately" filter**
  (operator request 2026-05-23).  Companion to the existing
  "Exclude tracks played lately" toggle, identical UI shape:
  a master checkbox that reveals an "Exclude tracks played in
  the last hours" input (1..8760 h, default 24).  Filters the
  pool by `cc_files.artist_name` instead of `cc_files.lptime`
  — drops any track whose artist was heard via _any_ other
  track in the last N hours.

  Use case: a smart block with hundreds of Beatles tracks
  should not still play two Beatles tracks back-to-back just
  because the second one has never aired specifically.  The
  two filters compose AND-wise: activating both gives "no
  recent track AND no recent artist".

  NULL / empty `artist_name` is intentionally never matched
  (passes the filter as-is) — a single track with a blank
  artist would otherwise exclude every other blank-artist
  track globally.

  Implementation: two new `cc_block_criteria` rows
  (`exclude_artists_played_lately` master + `..._hours`
  window), same persistence + load pattern as the per-track
  filter so missing rows = disabled (backwards-compatible).
  WHERE clause uses a `NOT EXISTS` subquery against
  `cc_playout_history JOIN cc_files` so cost is bounded even
  with a large history table.

  Files: `application/forms/SmartBlockCriteria.php`,
  `application/models/Block.php` (save/load + WHERE),
  `application/views/scripts/form/smart-block-criteria.phtml`,
  `public/js/airtime/playlist/smart_blockbuilder.js`, docs
  in EN/DE/FR/ES `LIBRARY.md`.

### Changed

- **Track-history Title/Artist mapping for webstream + line-in
  swapped** (operator follow-up 2026-05-23 v18.4).  v18.3 put
  `description` into the Artist column and `name` into the
  Title column; operator preferred the opposite — short `name`
  in the Artist column (like a band name), longer `description`
  in the Title column (like a song title).

    Webstream:  title = cc_webstream.description (fallback: name)
                artist = cc_webstream.name
    Line-In:    title = rastatime_linein.description (fallback: name)
                artist = rastatime_linein.name

  Same fallback rule as before: when `description` is empty
  (NULL or trimmed-empty), `name` is used so Title is never
  blank.  Artist is always the short `name` and therefore
  never blank.

  De-dupe SQL switched from matching on `description` (v18.3)
  to matching on `name` (v18.4) — `name` is the stable
  identifier across this swap and stays the same regardless
  of how the operator edits the description later.

- **Track-history Artist column now carries the `description`
  field for webstream + line-in entries** (operator request
  2026-05-23 v18.3).  Previously the synthetic block entries
  written by `HistoryService::insertPlayedItem()` for scheduled
  webstream and scheduled line-in items duplicated the short
  name into both `track_title` and `artist_name`.  Operator
  feedback: the Artist column should carry the longer-form
  `description` (Webstream: `cc_webstream.description`,
  Line-In: `rastatime_linein.description`) — leaving Title as
  the short label gives a two-line "Title — Artist" view with
  meaningful information on both lines, instead of repeating
  the same string.

  Fallback: when `description` is empty (NULL or trimmed-empty
  string), we keep writing `name` into the Artist column so
  the field is never blank.

  Surfaces in the Track-History widget AND the Analytics
  Playout-History dashboard (both read from
  `cc_playout_history` without further interpretation of
  what's in `track_title` vs `artist_name`).

  De-dupe SQL in both branches updated to look up the new
  Artist value, so a Liquidsoap restart firing the same
  notify still produces only one row per slot.

### Fixed

- **`Object of class DateTime could not be converted to string`
  in `insertPlayedItem` de-dupe SQL** (operator second follow-up
  2026-05-23 v18.2).  Both the v18 webstream branch and the
  v18.1 line-in branch bound `$recordStart` (a `DateTime` object
  from `CcSchedule::getDbStarts(null)`) directly to a PDO
  `:starts` placeholder.  Under PHP 8 `PDO::bindValue()` no
  longer auto-stringifies the object — it throws a fatal Error,
  which the `insertPlayedItem` `try`/`catch` rolls back (`con->
  rollback`) before re-throwing.  The outer `notifyMediaItem-
  StartPlayAction` `catch` logs and continues, but the
  history row is gone.  Net effect: every webstream-as-show-
  content and every line-in-as-show-content notify silently
  produced zero history rows.

  First production trigger was today's 09:55:00 `PLAY (line-in)
  name='Jabra-Mikro' show=test-line-in` event, which threw three
  identical exceptions visible in `logs/legacy.log` at 07:55:00
  / 08:01:06 / 08:07:00 UTC.

  Fix: pre-format `$recordStart` once into `$recordStartStr`
  (`'Y-m-d H:i:s'`) and bind the string to both `:starts`
  placeholders.  The Propel `setDbStarts($recordStart)` calls
  on the new `CcPlayoutHistory` row stay unchanged — Propel
  accepts `DateTime` directly.

  Same hotfix: the v18.1 `Logging::debug` line in
  `insertPlayedItem` printing `(file_id, stream_id, linein_id)`
  is promoted to `Logging::info` so it shows up in production
  logs without flipping the log level.  Future regressions in
  this code path will be diagnosable from a single `grep
  insertPlayedItem` over `legacy.log` without touching the
  PHP-frontend log config.

- **Scheduled Line-In items now appear in cc_playout_history**
  (operator follow-up 2026-05-23 v18.1).  The v18 commit
  earlier the same day covered scheduled file plays
  (`cc_schedule.file_id`) and scheduled webstream items
  (`cc_schedule.stream_id`), but silently missed the third
  shape RastaTime supports: scheduled Line-In items
  (`cc_schedule.linein_id`, RastaTime-only column added by
  legacy migration 0047 in the Line-In Library Phase A).
  Operator example that exposed the gap: a show with a
  "Jabra-Mikro" line-in slot inside — `notifyMediaItem-
  StartPlayAction` fired (Liquidsoap's `_on_linein_start`
  calls `_notify_media_started(row_id)` just like the file
  and webstream paths), but `insertPlayedItem` had no
  `linein_id` branch and dropped the call without writing
  any history row.

  Fix: `HistoryService::insertPlayedItem()` now reads
  `cc_schedule.linein_id` via raw SQL (the Propel-generated
  `CcSchedule` class doesn't know about the column because
  it was added after the ORM sources were generated, and
  we deliberately don't regenerate Propel sources just for
  one column) and, when set, writes a synthetic "block"
  history row analogous to the webstream branch: `file_id
  = NULL`, `instance_id` from the schedule, `track_title
  = artist_name = rastatime_linein.name`, plus `showname`.
  De-duped on `(instance_id, starts, artist_name)` so
  Liquidsoap restarts that re-fire the notify don't
  double-insert.  Surfaces in both the Track History
  widget and the Analytics Playout History dashboard.

  Also added in the same hotfix:
    - Debug-level `Logging::debug` line printing the
      `(file_id, stream_id, linein_id)` triple at the
      start of every `insertPlayedItem` call, so future
      bug reports against this code path can be diagnosed
      from the legacy log without re-instrumenting.
    - Explicit `Logging::warn` when the webstream branch
      hits `getCcWebstream() === null` (previously the
      branch silently exited with no trace), and when a
      schedule row arrives with none of the three FK
      columns set.
    - Track History widget manual (EN/DE/FR/ES) updated
      from "Five kinds of rows" to **Six kinds of rows**
      with the new scheduled-line-in path described.

### Added

- **Live-Show + Webstream content in cc_playout_history**
  (operator request 2026-05-23 v18).  Closes two gaps in
  the v17 Line-Input logging:

  1. **Webstream AS show content** — when an operator
     drops a `cc_webstream` row into a show's schedule
     (operator example: "Event Calendar" running
     for the duration of a show slot), the schedule item
     starting previously generated no history row at all
     (`HistoryService::insertPlayedItem` had a "don't add
     webstreams" early-return).  Now writes a synthetic
     "block" row with `file_id = NULL` + `instance_id` +
     starts/ends from `cc_schedule`, plus three metadata
     rows: `track_title = artist_name = cc_webstream.name`
     + `showname`.  De-duped on
     `(instance_id, starts, artist_name)` so a Liquidsoap
     restart that re-fires the notify call doesn't double-
     insert.  Surfaces in both the Track History widget
     and the internal Analytics Playout History dashboard.
  2. **Live show with no scheduled items** — when an
     operator creates a show slot but schedules nothing
     in it (so `cc_show_instances.time_filled =
     '00:00:00'`), Liquidsoap auto-switches to master_dj
     for the slot duration.  This path bypasses the
     Dashboard-source-switch hook from v17 entirely.  Now
     covered by a new `HistoryService::
     ensureLiveShowLogged()` opportunistic side-effect
     called from `ApiController::liveInfoAction` and
     `liveInfoV2Action` (both hot-path endpoints polled
     by every now-playing widget).  Writes one row per
     live-show instance with `file_id = NULL`,
     `track_title = operator label`, `artist_name =
     "Live Show"` (distinguishes from the manual-switch
     "Master Source" / "Show Source" labels), guarded by
     an idempotent `(instance_id + file_id IS NULL)` lookup
     so polling traffic can't cause duplicates.  Failure
     wrapped in try/catch + `Logging::warn` so a history-
     write error never breaks the live-info response.

  After v18 the Track History widget + Analytics Playout
  History dashboard now show **five row kinds**:
  scheduled file plays, scheduled webstream items (NEW),
  per-track webstream ICY metadata, live-show sessions
  (NEW), and manual Dashboard source switches.

- **AutoDjService: max auto-show duration raised from
  12 h to 24 h** (operator request 2026-05-23 v18).
  Original 12 h cap (operator Q2 from 2026-05-21) was
  too low for long-form live events and overnight blocks
  that legitimately need to fill a full day before the
  next manually-scheduled show kicks in.  Code change
  is one constant + 3 comment-updates in
  `AutoDjService.php`; the rest of the fill / cleanup
  logic is unchanged.

- **Line-Input session logging in cc_playout_history**
  (operator request 2026-05-22 v17).  Master Source +
  Show Source switches (= Line-In + remote-DJ) now write
  history rows whenever the Dashboard source-switch toggles
  ON, with `ends` set when the switch goes OFF.  Surfaces
  in both the Track History widget AND the internal
  Analytics Playout History dashboard (both read from
  `cc_playout_history`).

  Operator-explicit scope: do NOT pull real stream
  metadata from Liquidsoap (Line-In is raw audio with no
  ICY data anyway); just log the source label as the
  display title.  Operator-configurable via the new
  `widget_line_input_label` Preference (default "Line
  Input"), editable under Settings → Widgets → Track
  History → "Line-Input label".

  Implementation:
    - `application/models/Preference.php`: new
      `GetWidgetLineInputLabel` / `SetWidgetLineInputLabel`.
    - `application/services/HistoryService.php`: new
      `insertLineInLog($sourcename, $startDT)` and
      `endLineInLog($sourcename, $endDT)`.  insertLineIn-
      Log binds to the currently-airing show instance
      (best-effort via `Application_Model_Show::
      GetCurrentShow`), writes `file_id = NULL` (same
      shape as a webstream entry), and stores three
      metadata rows: `track_title` (= operator label),
      `artist_name` (= "Master Source" / "Show Source"
      so a future UI can differentiate the two), and
      `showname` (when bound to a show).  Wrapped in
      try/catch + Logging::warn so a history-write
      failure can never break the on-air state.  endLineIn-
      Log closes the most-recent matching open row
      (file_id NULL + ends NULL + artist_name match) —
      idempotent, safe to call multiple times.
    - `application/controllers/DashboardController.php`:
      Source-switch handler picks up new HistoryService
      calls for master_dj / live_dj (scheduled_play
      stays out of this path — it goes through
      `HistoryService::insertPlayedItem` per item start).
    - `application/forms/WidgetTrackHistory.php`: new
      `line_input_label` text input.
    - `application/controllers/EmbeddablewidgetsController.php`:
      populate + persist for the new Preference.
    - `application/views/scripts/embeddablewidgets/
      track-history.phtml`: caption explains what the
      label is for + which source switches it covers.
    - `docs/manual/WIDGETS.md` + `de/` + `fr/` + `es/` —
      source-table description now lists the three row
      kinds (scheduled / webstream / line-in).
    - `BACKLOG.md`: the "Line-In Metadaten" deferred
      item flipped to DONE with the implementation
      scope + a note on the one known limitation
      (direct Liquidsoap-Source-Connect bypasses the
      Dashboard hook).

  Known limitation: the hook fires only on Dashboard-UI
  source-switches.  A DJ connecting directly to the
  Icecast source endpoint won't trigger the history
  write — that would need a Liquidsoap/Pypo bridge
  extension.  Standard operator workflow is via the
  Dashboard though, so in practice this rarely matters.

- **Public Embed Widget: Track History** (operator request
  2026-05-22, BACKLOG widget-wave 3).  Recent-track playout
  log for the last 7 days — visitor picks a day from a
  date-picker (HTML5 native), chooses a page size
  (10/20/50/100), and the widget lists the played tracks in
  reverse-chronological order.  Click any row → modal with
  the track's metadata + show context + click-through link
  to the show URL when configured.

      <iframe src=".../embed/track-history"
              width="100%" height="500" frameborder="0"></iframe>

  URL parameters: `date` (clamped to -6..0 days from
  today), `pagesize` (10/20/50/100, default 10), `theme`,
  `cache`, `bg`, `bgcolor`, `timezone`.

  Pagination: "Load more" button at the footer appends the
  next page in-place.  Hard-capped at 10 pages × 100
  pagesize = 1000 rows total — operators who need a deeper
  history-browser use the internal Playout History
  dashboard.

  Files:
    - `application/controllers/EmbedController.php` —
      `trackHistoryAction` + `trackHistoryDataAction` +
      `_resolveTrackHistoryDay` + `_fetchTrackHistoryRows`.
      SQL: cc_playout_history JOIN cc_files LEFT JOIN
      cc_show_instances → cc_show.  Tracks without a
      file_id (some auto-DJ filler entries) are filtered
      out — they have no usable display data.  hasMore
      detection via a +1 lookup (lighter than SELECT
      COUNT(*)).
    - `application/views/scripts/embed/track-history.phtml`
      — header band (date-picker + Today + pagesize),
      `<ul>` list, footer (Load-more + status), modal
      scaffolding.
    - `application/controllers/EmbeddablewidgetsController.php`
      — new `trackHistoryAction` settings page.
    - `application/forms/WidgetTrackHistory.php` — single
      empty-state label input.
    - `application/views/scripts/embeddablewidgets/track-history.phtml`
      — settings page: label form + preview iframe (dark
      backdrop) + two embed-code snippets (pagesize 10 + 50).
    - `application/configs/navigation.php` — new "Track
      History" submenu entry under Widgets, next to On Air
      Today.
    - `application/models/Preference.php` — new
      `GetWidgetNoTrackHistory` / `SetWidgetNoTrackHistory`
      pair with English fallback.
    - `public/css/embed/now-playing-widget.css` — new
      `.np-track-history` block: header band, list, load-
      more footer, modal styling.  Kantig + accent-colour
      conventions match the Wave-2 widgets.
    - `public/js/airtime/embed/track-history-widget.js` —
      vanilla JS runtime (~260 LoC): date / pagesize
      handlers, Load-more appender, row-click modal,
      hour-without-leading-zero formatter.
    - `docs/manual/WIDGETS.md` + `de/` + `fr/` + `es/` —
      new §8 chapter, family table row added, downstream
      sections renumbered 9-14.

- **Public Embed Widget: Multi-View Schedule** (operator
  request 2026-05-22, BACKLOG widget-wave 2 second half).
  Calendar-style iframe widget powered by FullCalendar 6.1.10
  (locally vendored, no CDN dependency).  Sister widget to
  the simpler Weekly-Schedule tab widget; sits under it in
  the **Settings → Widgets** submenu.

      <iframe src=".../embed/multi-view-schedule"
              width="100%" height="600" frameborder="0"></iframe>

  Three operator-switchable views: **Day**, **2-Day**,
  **Week**.  In-widget header band with ◀ / ▶ navigation,
  centred date-range label, **Today** button (snaps view +
  re-runs auto-scroll), and DAY / 2-DAY / WEEK toggle.

  Show slots are coloured from each show's configured
  `cc_show.background_color`; empty colours fall back to a
  soft accent fill.  Clicking a show opens a modal with the
  show's name, time range, description, and a click-through
  link to the show URL (if configured).  The currently-
  airing show is outlined with an accent ring, and on
  first paint (or after a Today click) the calendar auto-
  scrolls the now-indicator line into the centre of the
  viewport.

  URL parameters: `view=day|2day|week`, `theme`, `cache`
  (default 300 s = 5 min — bigger than the other widgets
  because the calendar payload is larger and refreshes
  less often), `bg`, `bgcolor`, `timezone`.

  Inspired by the operator's existing radio-calendar
  prototype (https://example.org/radio-calendar/), reworked
  to source from RASTATIME's cc_show_instances + cc_show
  instead of the original Outlook calendar bridge.

  Files:
    - `application/controllers/EmbedController.php` —
      two new actions (`multiViewScheduleAction`,
      `multiViewScheduleDataAction`) + one helper
      (`_fetchMultiViewEvents`).  `_resolveCacheTtl` picks
      up an optional `$defaultSeconds` parameter so this
      widget can default to 300 s instead of 60 s.
    - `application/views/scripts/embed/multi-view-schedule.phtml`
      — vanilla shell with FullCalendar mount point + header
      band markup + modal scaffolding.
    - `application/controllers/EmbeddablewidgetsController.php`
      — new `multiViewScheduleAction` settings page.
    - `application/forms/WidgetMultiViewSchedule.php` —
      single empty-state label input.
    - `application/views/scripts/embeddablewidgets/multi-view-schedule.phtml`
      — settings page: label form + dark-backdrop preview
      iframe + ready-made embed-code snippets for all three
      default views.
    - `application/configs/navigation.php` — new submenu
      entry "Multi-View Schedule" right under "Weekly
      Schedule" (operator-requested placement).
    - `application/models/Preference.php` — new
      `GetWidgetNoMultiViewSchedule` /
      `SetWidgetNoMultiViewSchedule` pair with English
      fallback.
    - `public/js/libs/fullcalendar/index.global.min.js`
      (~282 KB) — vendored FullCalendar 6.1.10 bundle (core
      + day-grid + time-grid + list views; CSS injected at
      runtime, no separate stylesheet).
    - `public/js/libs/fullcalendar/locales-all.global.min.js`
      (~26 KB) — all 80+ locales bundled.
    - `public/js/libs/fullcalendar/VERSION.txt` — pinned
      version + upgrade instructions.
    - `public/js/airtime/embed/multi-view-schedule-widget.js`
      — vanilla JS runtime (~350 LoC): FullCalendar init +
      lazy event-fetch + custom header wiring + modal +
      auto-scroll-to-now + current-event marking.
    - `public/css/embed/now-playing-widget.css` — new
      `.np-multi-view-schedule` block (~200 LoC): header
      band, view switcher, FullCalendar theme integration,
      kantig (zero border-radius) overrides, accent-coloured
      now-indicator, modal styling, light/dark theme
      variants.
    - `docs/manual/WIDGETS.md` + `de/` + `fr/` + `es/` —
      new §7 chapter; family table updated; downstream
      sections renumbered 8-13.

- **Public Embed Widget: Weekly Schedule v2**
  (operator request 2026-05-22, BACKLOG widget-wave 2 first
  half).  Modernised replacement for the upstream jQuery 1.8.3
  + Handlebars schedule embed.  Same `/embed/weekly-program`
  endpoint, fully Wave-1-styled internals:
    * Vanilla JS (no jQuery, no Handlebars).
    * Transparent background blends into the embedding page.
    * Wave-1 URL parameters: `theme` (auto/dark/light),
      `cache` (10..3600 s), `overflow` (ellipsis/marquee),
      `link` (plain/underline, default plain), `timezone`.
    * New `?week_offset=-52..52` parameter for ±N week
      navigation.  ◀ / ▶ buttons in the widget header
      update the URL parameter in-place via
      `history.pushState` and reload.
    * New `?bg=URL` parameter — optional cover-positioned
      background image (operator hosts the image themselves,
      typically on the station's own site).
    * Show names linked to a `cc_show.url` render as
      click-through links opening in a new tab.
    * "Powered by LibreTime" footer removed.
    * Operator-configurable empty-state label "No shows
      scheduled on this day" (per-day-tab placeholder when
      a particular day has no scheduled shows).

  Settings page at **Settings → Widgets → Weekly Schedule**
  hosts the empty-state label, a live preview on a dark
  backdrop, and a ready-made embed-code snippet.

  Width is 400 px (wider than the 340 px now-playing /
  on-air-today widgets — the row layout needs more horizontal
  space for the HH:MM-HH:MM cell + the show-name cell without
  truncation).

  Files:
    - `application/controllers/EmbedController.php` —
      modernised `weeklyProgramAction` reuses the existing
      `_resolveCacheTtl` / `_resolveTimezone` / `_emitCacheHeaders`
      helpers, threads new view-vars for the Wave-1 conventions.
    - `application/common/WidgetHelper.php` — new optional
      `$weekOffset` parameter on `getWeekInfoV2`; behaviour
      identical to pre-2026-05-22 when offset is 0.
    - `application/views/scripts/embed/weekly-program.phtml` —
      complete rewrite: vanilla JS shell, JSON `<script>`
      data block, transparent BG, optional `--np-bg-image`
      inline CSS variable.
    - `application/controllers/EmbeddablewidgetsController.php` —
      modernised `scheduleAction` (now a form + preview +
      embed-code page like the other widget settings).
    - `application/forms/WidgetWeeklySchedule.php` — single
      label input + Save submit.
    - `application/views/scripts/embeddablewidgets/schedule.phtml` —
      mirror layout of the other widget settings pages.
    - `application/models/Preference.php` — new
      `GetWidgetNoWeeklyShows` / `SetWidgetNoWeeklyShows`
      with English fallback.
    - `public/css/embed/now-playing-widget.css` — new
      `.np-weekly-schedule` block: header band with
      navigation buttons, day-tab strip, per-day row list.
      Inherits the .np-widget theme variables.
    - `public/js/airtime/embed/weekly-schedule-widget.js` —
      new vanilla JS runtime (~280 LoC): parses the JSON
      payload, builds the tabs + panels, wires ◀ / ▶ to
      history.pushState + reload, pre-selects today's tab
      when week_offset is 0.
    - `docs/manual/WIDGETS.md` + `de/` + `fr/` + `es/` —
      new §6 chapter for the modernised widget; family
      table row updated; renumbered downstream sections
      7-12.

- **Public Embed Widget: On Air Today** (operator request
  2026-05-22, BACKLOG widget-wave 1 third half — added on top
  of the Now-Playing / Next-Latest pairs).  A compact day-grid
  widget that lists today's schedule from the currently-airing
  show through the next several upcoming shows.  Capped at the
  station's midnight so the widget never spills into tomorrow's
  programme:

      <iframe src=".../embed/on-air-today"
              width="300" height="250" frameborder="0"></iframe>

  Each row reads "HH:MM - HH:MM  Show name", with the
  currently-airing row in bold and show names linked to their
  `cc_show.url` opening in a new tab (`target="_blank"
  rel="noopener noreferrer"`).

  Code-side default = 6 total rows (1 current + 5 upcoming),
  changeable via the `ON_AIR_TODAY_DEFAULT_LIMIT` class
  constant on `EmbedController`.  Operators can override per-
  embed with `?limit=N` (clamped 1..20).

  URL parameters: `limit`, `day` (YYYY-MM-DD, optional —
  pin any specific day for historical or upcoming overviews),
  `theme`, `cache`, `overflow`, `timezone`.

  Day boundary follows the station's calendar day (00:00 to
  24:00 in the resolved timezone).  A show that started
  yesterday 23:30 and is still on air at 14:00 today counts
  as the current row; a show starting tomorrow 00:30 is
  never listed even if `limit` would leave room.  Same
  `modified_instance` filtering as the Next/Latest Shows
  widgets so cancelled / moved instances do not leave
  phantom rows.

  Refresh model: identical to the other widgets — JS poll
  cadence matches the HTTP cache TTL, with an early refresh
  fired within ~1 s when the currently-airing row's end
  passes so the bold highlight migrates to the next row
  without waiting out the cache TTL.

  Settings page at **Settings → Widgets → On Air Today**
  hosts: a single empty-state label (default "No shows on
  air today"), a live preview iframe on a dark backdrop,
  and a ready-made `<iframe>` embed code block.  No show
  picker — the widget auto-pulls the live schedule.

  Files:
    - `application/controllers/EmbedController.php`
        Two new actions: `onAirTodayAction`,
        `onAirTodayDataAction`.  Plus private helpers
        `_prepareOnAirTodayView`, `_resolveOnAirTodayLimit`,
        `_resolveOnAirTodayWindow`, `_fetchOnAirTodayShows`.
        New class constant `ON_AIR_TODAY_DEFAULT_LIMIT = 6`.
    - `application/views/scripts/embed/on-air-today.phtml`
        Header band + `<ul>` of `<li>` rows with time-of-day
        cell + name cell (anchor-wrapped when URL non-empty).
    - `application/controllers/EmbeddablewidgetsController.php`
        New `onAirTodayAction` settings page.
    - `application/forms/WidgetOnAirToday.php`
        One text input (empty-state label) + Save submit.
    - `application/views/scripts/embeddablewidgets/on-air-today.phtml`
        Mirror layout of the other widget settings pages.
    - `application/configs/navigation.php`
        New submenu entry "On Air Today" under Widgets.
    - `application/models/Preference.php`
        New `GetWidgetNoOnAirToday` / `SetWidgetNoOnAirToday`
        with English-fallback.  Backed by `cc_pref` key
        `widget_no_on_air_today`.
    - `public/css/embed/now-playing-widget.css`
        Extended with `.np-on-air-today` block: header band,
        list rows with time-left/name-right flex layout,
        bold current-row treatment, inherit-coloured
        underlined links.
    - `public/js/airtime/embed/on-air-today-widget.js`
        New runtime: per-second `paintTimes()` + periodic
        `pollOnce()` + early-poll on current-row end
        crossover for today's view.
    - `docs/manual/WIDGETS.md` + `de/` + `fr/` + `es/`
        New §5 "On-Air-Today widget" plus new
        troubleshooting entry; renumbered downstream
        sections 6–11.

- **Public Embed Widgets: Next Shows + Latest Shows**
  (operator request 2026-05-22, BACKLOG widget-wave 1 second
  half).  Two new drop-in iframe widgets that list multiple
  instances of a single recurring show — sibling widgets to
  the Now-Playing pair but for the "next four episodes" /
  "last three episodes" use case typical on a per-show
  sidebar of a station's public website.

      <iframe src=".../embed/next-shows?show_id=42"
              width="300" height="140" frameborder="0"></iframe>
      <iframe src=".../embed/latest-shows?show_id=42"
              width="300" height="120" frameborder="0"></iframe>

  Both widgets share a single template (`shows-list.phtml`),
  a single JSON endpoint (`/embed/shows-data`), and a single
  300 px-wide CSS layout.  The only structural difference is
  ASC vs DESC ordering of the instances list and the default
  `limit` (4 for next, 3 for latest).

  Show identification:
    - `?show_id=N` — preferred, stable across renames; all
      instances of a recurring show share the same
      `cc_show.id`.
    - `?show=Name` — case-sensitive fallback used when
      `show_id` is absent.  `show_id` wins when both are set.

  URL parameters: `show_id` / `show`, `limit` (1..20),
  `theme` (auto / dark / light), `cache` (10..3600 s,
  default 60), `overflow` (ellipsis / marquee), `timezone`.

  Modified / cancelled instances
  (`cc_show_instances.modified_instance = TRUE`) are filtered
  out, matching the convention `Application_Model_Show::
  getNextShows` already uses on the internal Dashboard, so a
  single postponed episode does not leave a phantom row in
  the public widget.

  Refresh model: identical to the Now-Playing widgets — JS
  poll cadence matches the HTTP cache TTL, and a slipped
  topmost row (Next Shows) triggers an immediate refresh
  within ~1 s so the widget flips on time even under long
  cache TTLs.

  Files:
    - `application/controllers/EmbedController.php`
        Three new actions: `nextShowsAction`,
        `latestShowsAction`, `showsDataAction`.  Plus private
        helpers `_prepareShowsListView`, `_resolveShowsLimit`,
        `_resolveShowId`, `_fetchShowMeta`,
        `_fetchShowInstances`.  Reuses `_resolveCacheTtl`,
        `_resolveTimezone`, `_emitCacheHeaders`,
        `_formatTimestamp` from the Now-Playing block below.
    - `application/views/scripts/embed/shows-list.phtml`
        Shared template for both `next-shows` and
        `latest-shows` actions; renders the title row plus
        the `<ul>` of instances.
    - `application/controllers/EmbeddablewidgetsController.php`
        New `nextLatestShowsAction` settings page with a
        show-picker dropdown (cc_show ordered by name), the
        two empty-state labels, live preview iframes on a
        dark backdrop, and the ready-made embed-code blocks
        with `show_id` baked in.
    - `application/forms/WidgetNextLatestShows.php`
        New form: `preview_show_id` select +
        `widget_no_next_shows` + `widget_no_latest_shows`
        text inputs + Save submit.
    - `application/views/scripts/embeddablewidgets/next-latest-shows.phtml`
        Mirror-layout of the Current Show/Track page —
        800 px max-width, preview iframes only render once
        a show is picked.
    - `application/configs/navigation.php`
        New submenu entry "Next/Latest Shows" under Widgets.
    - `application/models/Preference.php`
        Two new getters/setters with English-fallback pattern:
        `GetWidgetNoNextShows`, `SetWidgetNoNextShows`,
        `GetWidgetNoLatestShows`, `SetWidgetNoLatestShows`.
        Backed by `cc_pref` keys `widget_no_next_shows` and
        `widget_no_latest_shows`.
    - `public/css/embed/now-playing-widget.css`
        Extended with `.np-shows-list .np-list-row` /
        `.np-list-date` / `.np-list-time` / `.np-list-empty`
        rules.  Inherits theme variables + transparency from
        the base `.np-widget` ruleset above.
    - `public/js/airtime/embed/shows-list-widget.js`
        New runtime: per-second `paintRows()` to re-render the
        date / time cells from the absolute timestamps in
        `data-starts` / `data-ends`, periodic `pollOnce()` to
        rebuild the `<ul>`, plus the early-poll mechanism
        keyed on the topmost upcoming instance for the
        Next-Shows widget.
    - `docs/manual/WIDGETS.md` + `de/` + `fr/` + `es/`
        New §4 "Next-Shows / Latest-Shows widgets" plus new
        troubleshooting entry; renumbered downstream sections
        5–10.

- **Public Embed Widgets: Now Playing — Show + Now Playing —
  Track** (operator request 2026-05-22, BACKLOG widget-wave 1
  first half).  Two new drop-in iframe widgets for external
  station homepages.  Two-line text layout, transparent
  background, no auth required:

      <iframe src=".../embed/now-playing-show?theme=dark"
              width="100%" height="50" frameborder="0"></iframe>

  Each widget shows the current item on line 1 (name left,
  end-countdown right) and the next item on line 2 (name left,
  start–end window right).  Track widget renders as
  "Artist - Title"; show widget as the show name.

  URL parameters: `theme` (auto / dark / light), `cache`
  (server-side HTTP TTL in seconds, 10–3600, default 60),
  `timezone` (any standard IANA zone, defaults to station).

  Both widgets share a single JSON feed at
  `/embed/now-playing-data` (cached identically to the iframe
  HTML).  The in-iframe JS recomputes the countdown every
  second client-side from absolute ISO timestamps and
  proactively re-polls when the current item's end-time
  passes — so a `cache=300` embed still flips to the next
  track within ~1 s of it starting, the staleness only ever
  affects the first display after a long idle pause.

  Files:
    - `application/controllers/EmbedController.php`
        Three new actions: `nowPlayingShowAction`,
        `nowPlayingTrackAction`, `nowPlayingDataAction`.
        Plus private helpers `_renderNowPlayingWidget`,
        `_resolveCacheTtl`, `_resolveTimezone`,
        `_emitCacheHeaders`, `_buildNowPlayingPayload`,
        `_slimShow`, `_slimTrack`, `_formatTimestamp`.
        Data source: `Application_Model_Schedule::GetPlayOrderRange()`
        (same as `/api/live-info` but trimmed payload).
    - `application/views/scripts/embed/now-playing-show.phtml`
    - `application/views/scripts/embed/now-playing-track.phtml`
    - `public/css/embed/now-playing-widget.css`
        Two-line flexbox layout, three theme variants,
        prefers-color-scheme media query for the auto theme,
        muted state for stale/empty data.
    - `public/js/airtime/embed/now-playing-widget.js`
        Vanilla JS (no jQuery), ~250 LoC.  Per-second
        countdown tick + cache-TTL polling + early re-poll
        on item end-time crossing + jittered poll cadence
        so massively-embedded widgets don't synchronise.

  Documentation: new `docs/manual/{en,de,fr,es}/WIDGETS.md`
  chapter; master USER_MANUAL TOC updated in all four
  languages.  ARCHITECTURE.md gets a new Section 23.22.

- **Smart Block: new "Exclude tracks played lately" pool-restriction
  toggle** (operator request 2026-05-21).  Sits between the existing
  `Allow only tracks not played yet` and `Allow only tracks with
  expiry date` toggles in the Advanced-options section of the
  New/Edit Smart Block dialog.  When enabled, the smart block's
  candidate pool is narrowed to tracks whose `cc_files.lptime` is
  either `NULL` (never played — included by operator decision
  2026-05-21) or older than the configured hours-back window.
  Companion field "Exclude tracks played in the last hours" accepts
  an integer 1..8760 (1 hour up to 1 year, operator decision
  2026-05-21); validator rejects empty / out-of-range values when
  the master checkbox is on.  Defaults to 24 h on first
  toggle-on.  Compositional with all existing criteria — common
  pairing is `Sort: Random` + `Exclude played lately: 24 h` for
  fresh-rotation auto-build content.

  Persisted in two new `cc_block_criteria` rows
  (`exclude_played_lately`, `exclude_played_lately_hours`) — no
  schema change.  Backwards-compatible: existing smart blocks
  without these rows behave exactly as before.

  Files:
    - `application/forms/SmartBlockCriteria.php` — checkbox +
      number-input form elements with Between(1, 8760) validator.
    - `application/models/Block.php` — save (2 rows), load (2
      elseif clauses), and `getListOfFilesUnderLimit()` WHERE
      clause `cc_files.lptime IS NULL OR cc_files.lptime <
      NOW() - INTERVAL 'X hours'`.  Server-side clamp of the
      hours value to [1, 8760] as defence-in-depth against a
      hand-crafted POST.
    - `application/views/scripts/form/smart-block-criteria.phtml`
      — two separate `<dl>` rows mirroring the podcast
      Auto-Expiry pattern (operator request 2026-05-22): the
      first row holds the master checkbox; the second row
      (own label + own input) is hidden by default and shown
      only when the master is on.  Initial visibility is
      computed server-side from the persisted checkbox value
      so the row does not flash visible before
      smart_blockbuilder.js takes over.
    - `public/js/airtime/playlist/smart_blockbuilder.js` —
      show/hide of the entire second dl-row (selector
      `#sp_exclude_played_lately_hours_wrap`) based on master
      checkbox; auto-fills 24 on first toggle-on so the
      active state is never empty.

  Documentation updated in all four languages under
  `docs/manual/{en,de,fr,es}/LIBRARY.md` (Smart Blocks section)
  and ARCHITECTURE.md Section 23.

### Changed

- **Track History: webstream entries + "Played in the show:"
  modal caption** (operator request 2026-05-22 v16, two
  items in one shot):

  1. **Webstream plays included in the history**.  Previous
     versions used an `INNER JOIN cc_files` which silently
     dropped all rows with `file_id IS NULL` — the shape
     that `HistoryService::insertWebstreamMetadata()`
     writes when Liquidsoap reports a webstream metadata
     update via `/api/notify-webstream-data`.

     Fix: `LEFT JOIN cc_files` plus a fallback lookup
     against `cc_playout_history_metadata` (correlated
     subquery with the `track_title` / `artist_name`
     constants from `MDATA_KEY_TITLE` / `MDATA_KEY_CREATOR`).
     For webstream entries the `artist` field carries the
     webstream's display name (`cc_webstream.name`,
     typically the operator-set label like "BBC News Live")
     and the `title` carries whatever ICY-/Now-Playing-
     metadata the upstream stream server sent at the time.
     New `isWebstream` flag exposed in the JSON payload so
     future UI passes can decorate streaming entries
     differently.

     Line-In plays still don't write any metadata to
     `cc_playout_history` — Liquidsoap treats Line-In as
     raw audio without a metadata stream, so the playout
     engine would need a configuration extension to emit
     anything.  Tracked in BACKLOG.md as a defer item with
     a documented solution path.

  2. **Modal: "Played in the show:" caption** added between
     the time-range line and the show-name line.  Operator
     request — labels the show-context for clarity.  When
     a webstream entry has no instance binding (e.g. the
     stream wasn't part of a scheduled show), the caption
     + show-name pair is hidden via a `np-th-no-show` body
     class so the modal doesn't show an orphan label.

  Files:
    - `application/controllers/EmbedController.php` —
      SQL rewrite in `_fetchTrackHistoryRows`: INNER JOIN
      → LEFT JOIN; COALESCE on cc_files + correlated
      subquery to cc_playout_history_metadata; new
      `is_webstream` flag in the row output.
    - `application/views/scripts/embed/track-history.phtml`
      — new `<p class="np-th-modal-show-intro">Played in
      the show:</p>` between time and show in the modal.
    - `public/css/embed/now-playing-widget.css` —
      `.np-th-modal-show-intro` muted-caps caption style;
      `.np-th-no-show` toggle rule that hides both the
      intro and show lines when no show context exists.
    - `public/js/airtime/embed/track-history-widget.js` —
      replaced inline `style.display` toggle with
      `body.classList.toggle('np-th-no-show')` so a single
      CSS rule covers both elements.
    - `docs/manual/WIDGETS.md` + `de/` + `fr/` + `es/` —
      §8 source-table description updated for the LEFT
      JOIN + webstream fallback; modal section mentions
      the new caption + show-context-hide rule.
    - `BACKLOG.md` — new "Line-In Metadaten in Track
      History" deferred entry with a documented solution
      path (Liquidsoap-skript erweitern + insertLineIn-
      Metadata helper).

- **Track History: 'Today' button renamed to 'Now'**
  (operator request 2026-05-22 v15).  Semantically more
  accurate — the button snaps BOTH date and time to the
  current wall-clock value (v14), so "Now" reads truer
  than "Today" (which suggested only the date would
  change).  Rename applied across the rendered button
  label, the CSS class name (`np-th-today` → `np-th-now`),
  the `data-np` attribute (`today` → `now`), the JS state
  variable (`todayBtn` → `nowBtn`), the inline comments,
  and the manual in all four languages.  No behavioural
  change — pure label rename.  Asset hashes auto-bump.

- **Track History v14 polish — 5 operator-requested items**
  (2026-05-22 v14):

  1. **Exclude-short-tracks filter**: drops jingles / station
     IDs / silence-tail entries from the public log.  Toggle
     on by default with a 60 s threshold.  Two new
     Preferences (`widget_track_history_exclude_short`,
     `widget_track_history_min_seconds`).  Per-embed
     `?exclude_short=0|1` + `?min_sec=N` URL parameters
     override the global setting.  SQL adds
     `EXTRACT(EPOCH FROM (ph.ends - ph.starts)) >= :min_sec`
     when the filter is on.

  2. **Time-of-day picker**: new `<input type="time">`
     between the date input and the Today button.
     Semantics: upper-bound — the widget lists tracks that
     ended BEFORE the picked moment, most recent first.
     Default seeds the picker to "now" on first paint so
     the widget opens on the most-recently-played slice.
     `?time=HH:MM` URL parameter for pre-pinned embeds.

  3. **Today button snaps date + time**: clicking Today
     now sets both the date AND the time to the current
     wall-clock value (operator request: "Datum + Uhrzeit
     auf jetzt").

  4. **End-time in row display**: rows now read
     `HH:MM - HH:MM Artist - Title` (was `HH:MM Artist -
     Title`).  Row-time column widened from `min-width:
     3.5em` to `7.5em` to comfortably hold the range.

  5. **Bold artist - title**: `font-weight: 700` on the
     `.np-th-row-title` so the artist / title reads as the
     primary content of each row.

  Settings page (Settings → Widgets → Track History) gets
  the new Exclude-short-tracks checkbox + threshold input,
  with the threshold field showing / hiding client-side
  based on the checkbox state — Auto-Expiry-style toggle
  pattern lifted from the podcast settings.

  Files:
    - `application/models/Preference.php` — 2 new
      Preference accessor pairs.
    - `application/controllers/EmbedController.php` —
      `_resolveTrackHistoryUpperBound`,
      `_resolveTrackHistoryTime`,
      `_resolveExcludeShortFlag`,
      `_resolveMinSecondsThreshold`; SQL `durationClause`
      added in `_fetchTrackHistoryRows`.
    - `application/views/scripts/embed/track-history.phtml`
      — `<input type="time">` + `data-time-local` attribute.
    - `application/controllers/EmbeddablewidgetsController.php`
      — form populate / persist for the two new Preferences.
    - `application/forms/WidgetTrackHistory.php` — checkbox
      + number input elements.
    - `application/views/scripts/embeddablewidgets/track-history.phtml`
      — inline JS toggle for the show/hide behaviour;
      embed-code parameter list updated with `time`,
      `exclude_short`, `min_sec`.
    - `public/css/embed/now-playing-widget.css` —
      `.np-th-time` style; `.np-th-row-time` `min-width`
      bumped to 7.5em; `.np-th-row-title` `font-weight: 700`.
    - `public/js/airtime/embed/track-history-widget.js` —
      `currentTime` state + time-input change handler +
      Today button now snaps date+time to now + row render
      uses `fmtTimeRange` for the start-end display.
    - `docs/manual/WIDGETS.md` + `de/` + `fr/` + `es/` —
      §8 parameter table extended with `time`,
      `exclude_short`, `min_sec`; layout description
      updated for the bold title + start-end-time format.

- **Multi-View Schedule v11 follow-up** (operator-reported that
  the v10 attempt didn't fully land for items 2 + 3 of the
  polish trio below):

  - **Full-width events**: `slotEventOverlap: false` alone
    wasn't enough — FullCalendar 6 treats touch-boundary
    events (event A ends 12:07, event B starts 12:07) as
    "shared columns" and packs them into half-width slots
    even though they don't actually overlap.  Fix: CSS
    override on `.fc-timegrid-event-harness` pinning
    `inset-inline-start: 0`, `inset-inline-end: 0`,
    `width: 100%` with `!important`.  Inspected the live
    payload — zero real overlaps, all boundaries are TOUCH
    or gap, so the override never hides a genuinely
    overlapping show.

  - **Hour format without leading zero**: `clockFormat()`
    was using the FullCalendar object form
    `{ hour: 'numeric', ... }` which gets silently coerced
    back to 2-digit padding in some locale + meridiem
    combinations.  Switched to the explicit string form
    (`'H:mm'` for 24h, `'h:mm a'` for 12h) which is
    deterministic.  The modal's `fmtTimeRange` ported to
    manual fmt24/fmt12 functions for the same reason.

- **All widgets: time format polish trio** (operator request
  2026-05-22 v10).  Three independent UX items:

  1. **Multi-View Schedule: event padding** — `.fc-event`
     vertical padding dropped from `2px 4px` to `0 4px` so
     sub-15-min shows have room for the time + name on one
     line (the standard layout for short events) without
     the text feeling crushed.

  2. **Multi-View Schedule: `slotEventOverlap: false`** —
     FullCalendar's default packs back-to-back events into
     half-width columns when their boundaries kiss
     (e.g. show A ends 12:07, show B starts 12:07).
     Setting `slotEventOverlap: false` renders each event
     in the full column width unless they genuinely
     overlap in time (which is rare in a radio schedule).
     The operator reported the indented layout was
     confusing — full-width events read cleaner.

  3. **All five widgets: hour format without leading zero**
     — `9:00` instead of `09:00`.  Minute stays 2-digit
     (`9:05`, not `9:5`).  Applied to:
     * `now-playing-widget.js` (`fmtTimeOfDay`)
     * `shows-list-widget.js` (`fmtTimeRange.fmt`)
     * `on-air-today-widget.js` (`fmtTimeRange.fmt`)
     * `weekly-schedule-widget.js` (`fmtTimeOfDay`)
     * `multi-view-schedule-widget.js` (`clockFormat`
       helper drives slotLabelFormat + eventTimeFormat,
       plus `fmtTimeRange` for the modal) — uses
       `hour: 'numeric'` instead of `'2-digit'` in the
       FullCalendar / Intl format objects.

  Files: `public/css/embed/now-playing-widget.css` (event
  padding); `public/js/airtime/embed/multi-view-schedule-
  widget.js` (slotEventOverlap, clockFormat,
  fmtTimeRange); `public/js/airtime/embed/now-playing-
  widget.js`, `shows-list-widget.js`,
  `on-air-today-widget.js`, `weekly-schedule-widget.js`
  (per-widget time-format helpers).  Asset hashes auto-
  bump via Assets::url() mtime versioning so visitors
  pick up the new layout on the next iframe reload.

- **Multi-View Schedule: infinite-loop fix + ?clock parameter**
  (operator bug report + UX request 2026-05-22 v9).

  Bug fix: the browser's "page unresponsive" warning was
  popping up every minute or so on the Multi-View Schedule
  settings preview, and the calendar showed no events / no
  navigation.  Root cause was an event-render infinite
  loop:

      eventsSet → markCurrentEvent → ev.setExtendedProp →
        re-render → eventsSet → ...

  FullCalendar's `setExtendedProp` triggers a re-render of
  the mutated event, which fires the `eventsSet` callback,
  which called `markCurrentEvent` again, which mutated every
  event again — a tight loop that froze the browser thread
  until it crossed the unresponsive-script threshold.

  Fix: drop `markCurrentEvent` entirely.  `eventClassNames`
  (already called by FullCalendar on every event render)
  now evaluates `Date.now()` directly against the event's
  start/end and returns `['np-mv-event-current']` or `[]`.
  No mutation, no loop.

  Trade-off: the "currently airing" highlight no longer
  walks with the wall clock once the page is loaded — if
  the operator leaves the iframe open for a full hour the
  highlight stays on the show that was airing at first
  paint.  Re-evaluated on every view change / navigation /
  Today click, which catches 99 % of real-world use.  A
  proper live-update would need a setInterval that
  periodically dirties the calendar, heavier than the
  value.

  New feature: `?clock=24|12|auto` URL parameter to
  control the time-of-day format on the hour axis, in
  show slots, and in the modal.  Default `24` (operator
  preference — the previous locale-default behaviour gave
  `5 PM` for english locales, confusing for European
  stations).  `12` forces AM/PM.  `auto` keeps the
  legacy locale-default behaviour.  Threaded through
  `slotLabelFormat` + `eventTimeFormat` on the
  FullCalendar config, plus the modal's `fmtTimeRange`
  helper.

  Files: `application/controllers/EmbedController.php`
  (new `?clock` param with strict validation); `application/
  views/scripts/embed/multi-view-schedule.phtml`
  (data-clock attribute); `public/js/airtime/embed/multi-
  view-schedule-widget.js` (loop removal + `clockFormat`
  helper + `isCurrentEvent` predicate + modal time-range
  format); `application/views/scripts/embeddablewidgets/
  multi-view-schedule.phtml` (URL params list extended
  with `clock`); `docs/manual/WIDGETS.md` + `de/` + `fr/` +
  `es/` (new `clock` row in the §7 parameter table).

- **Weekly Schedule v2: iframe height bump 340 → 560 px**
  (operator request 2026-05-22 v8).  Pure sizing change —
  no behaviour difference.  The panel `max-height`
  follows up from 250 to 470 px so the show list takes
  advantage of the extra room instead of leaving
  whitespace below.  Updated the iframe height in all six
  places that reference it: the settings page preview
  iframe, the settings page embed-code snippet, and the
  drop-in iframe examples in `docs/manual/WIDGETS.md` +
  `de/` + `fr/` + `es/`.  Operators with existing embeds
  who want to keep the old height can still override via
  the iframe's `height` attribute — the widget body
  doesn't enforce a minimum.

- **Weekly Schedule v2: auto-scroll to the currently-airing
  show** (operator request 2026-05-22 v7).  When the today-tab
  is active, the widget centres the show that is on air
  right now in the panel viewport, so the visitor lands
  directly on "what's playing now" instead of having to
  scroll past the early-morning programme.

  Implementation:
    * `.np-ws-day` becomes its own scroll container
      (`max-height: 250px; overflow-y: auto;`) so the show
      list can grow without spilling outside the 340 px
      iframe (which has `scrolling="no"`).
    * Subtle scrollbar styling (matches `--np-fg-muted`,
      thin on Firefox, 6 px on WebKit).
    * Client-side: each row gets the `.np-ws-row-current`
      class when `Date.now()` falls in `[starts, ends)` —
      same boundary semantics as the On-Air-Today widget.
    * `.np-ws-row-current` is marked with an accent left-
      border (`--np-accent`) so the visitor spots it after
      the scroll; rows reserve a 3 px transparent border-
      left on every line so the layout stays stable.
    * On `activate()` of any day-panel, `scrollToCurrent`
      runs — finds the current row (if any) and computes
      `panel.scrollTop` to centre it.  Skipped when the
      activated day has no airing show, or when the
      visitor switches to a non-today tab (no
      `.np-ws-row-current` is present there).
    * Uses `requestAnimationFrame` so the panel is laid
      out (display:block via `.np-ws-day-active`) before
      reading `offsetTop` / `clientHeight` — avoids the
      first-paint zero-height race.
    * Manual `panel.scrollTop` instead of
      `scrollIntoView({block:'center'})` — the latter walks
      all scroll ancestors and would scroll the embedding
      iframe too in some browsers.

  Files: `public/css/embed/now-playing-widget.css`
  (`.np-ws-day` scroll container + scrollbar styling +
  `.np-ws-row-current` accent border); `public/js/airtime/
  embed/weekly-schedule-widget.js` (current-row marker in
  render + `scrollToCurrent` helper called from
  `activate`); `docs/manual/WIDGETS.md` + `de/` + `fr/` +
  `es/` (new note block about the auto-scroll behaviour).

- **Weekly Schedule v2: kantig look + accent colour + tight
  navigation cap + bgcolor parameter** (operator request
  2026-05-22 v6, five polish items on the just-shipped v2
  widget):

  1. **"Kantig" styling**: the today indicator switches from
     a rounded pill ring (`border-radius: 999px`) to a solid
     accent-coloured rectangle, matching the legacy schedule
     widget's blocky LibreTime-teal look.  Nav buttons and
     day tabs lose their rounded edges everywhere.

  2. **Accent colour as a CSS variable**: `--np-accent`
     (default `#459B8F`, the LibreTime teal) plus
     `--np-accent-hover` (the same colour at 40 % alpha)
     are exposed on the `.np-weekly-schedule` block so a
     future per-station brand override is a one-line change.

  3. **Navigation tightened from ±52 to -2 / +4 weeks**:
     server clamp + JS clamp + view-vars supplied to the
     template; ◀ / ▶ buttons get the `disabled` attribute
     at the boundaries (CSS dims them to 30 % opacity and
     switches the cursor to `not-allowed`).

  4. **Hover states with the accent colour**: day tabs and
     navigation buttons light up at `--np-accent-hover`
     when hovered; show-name links in the row list switch
     to the full `--np-accent` on hover.  Today's tab keeps
     its solid accent on hover (so the highlight doesn't
     fade away on mouse-over).

  5. **`?bgcolor=#hex` URL parameter** for an optional
     background colour, controlled via the `--np-bg-color`
     CSS variable analogous to the existing `--np-bg-image`
     for `?bg=URL`.  Both can stack (colour shows through
     transparent regions of the image, or acts as a fallback
     while the image loads).  Validated against a strict
     `/^#[0-9a-fA-F]{3,8}$/` regex so the value can't
     smuggle CSS via the inline style attribute.

  Files: `application/controllers/EmbedController.php`
  (clamp + bgcolor validation); `application/views/scripts/
  embed/weekly-program.phtml` (data-week-offset-min/max
  attrs + --np-bg-color CSS variable); `public/js/airtime/
  embed/weekly-schedule-widget.js` (clamp + disabled-state
  on the navigation buttons); `public/css/embed/now-playing-
  widget.css` (kantig look + --np-accent + hover states +
  --np-bg-color rule); `application/views/scripts/
  embeddablewidgets/schedule.phtml` (URL params list updated
  to mention bgcolor + new -2..4 range); `docs/manual/
  WIDGETS.md` + `de/` + `fr/` + `es/` (week_offset range,
  bgcolor row, new note about today-tab + active-tab
  styling).

- **Widget width: Now-Playing + On-Air-Today bumped to 340 px**
  (operator request 2026-05-22 v5).  The Current Show, Current
  Track, and On-Air-Today widgets now have a 340 px-wide body
  instead of the previous uniform 300 px — more breathing room
  for the bold show names and the time-of-day cells.

  Next-Shows / Latest-Shows widgets stay at 300 px (they
  serve a narrower sidebar use-case where the tighter body
  reads cleaner).

  Implementation:
  * New marker class `np-now-playing` added to both
    Now-Playing templates so the CSS can target them
    explicitly (`np-on-air-today` already existed).
  * Width cap moved from the unconditional `.np-widget`
    rule into per-family overrides: base default stays
    300 px (covers shows-list), the two wider families
    bump to 340 via `.np-widget.np-now-playing,
    .np-widget.np-on-air-today { max-width: 340px; }`.
  * Marquee animation end-offset parameterised through a
    `--np-marquee-end` CSS variable: 280 px for the narrow
    300 px widgets (default), 320 px for the wider 340 px
    widgets.  Single `@keyframes np-marquee-scroll` works
    for both via `var(--np-marquee-end, 280px)`.
  * Settings-page preview iframes and embed-code snippets
    updated to `width="340"` on both Current Show/Track
    and On-Air-Today pages.

  Files: `application/controllers/EmbedController.php`
  (unchanged); `application/views/scripts/embed/now-
  playing-{show,track}.phtml` (added `np-now-playing` to
  body class); `application/views/scripts/embeddablewidgets/
  current-show-track.phtml` + `on-air-today.phtml`
  (iframe width 300 → 340); `public/css/embed/now-playing-
  widget.css` (per-family max-width override + marquee
  variable); `docs/manual/WIDGETS.md` + `de/` + `fr/` +
  `es/` (Now-Playing & On-Air-Today iframe snippets + Note
  about widget cap updated; Next/Latest still 300 px noted).

- **On-Air-Today: typography & link-default polish**
  (operator request 2026-05-22 v4).  Three small visual
  changes to make the widget more legible at sidebar embed
  sizes:
    * `?link` parameter default flipped from `underline` to
      `plain`.  The underline competed with the (now bold)
      show names; operators who want the classic hyperlink
      affordance back can opt in with `?link=underline`.
    * Row height roughly doubled — `padding: 12px 0` (was
      `3px 0`) and `line-height: 1.6` (was `1.4`), so each
      row reads as a distinct band instead of a tight stack.
    * Uniform bold: header + every row now uses
      `font-weight: 700` and a `1.1em` (rows) / `1.2em`
      (header) font-size.  Operator explicitly asked for
      "all bold, all bigger".  Current-row weight flourish
      removed (would collide with the new uniform weight);
      the `.np-row-current` selector kept live but empty as
      a clean attachment point if the operator later wants
      the current row distinguished by colour or background.
  Files: `application/controllers/EmbedController.php` (link
  default), `public/css/embed/now-playing-widget.css` (the
  size / weight / padding block), `docs/manual/WIDGETS.md`
  + `de/` + `fr/` + `es/` (updated `?link` default in the §5
  parameter table).

- **Public Embed Widget polish trio** (operator request 2026-05-22 v3,
  three small UX changes on top of the wave-1 widgets).

  1. **On-Air-Today: `?link=plain` URL parameter.**  Optional
     URL param to drop the underline from the show-name links
     when the operator prefers a clean text-only look.  Default
     `underline` keeps the previous behaviour and the standard
     hyperlink affordance.  CSS class `.np-link-plain` on the
     widget body.

  2. **Next/Latest Shows: manual show-name input + dropdown
     grouping by name.**  The Settings → Widgets → Next/Latest
     Shows page now offers two ways to identify the show:
       * The existing dropdown — but **grouped by name** so a
         station with seven shows all called "BBC News" sees
         one dropdown entry "BBC News (7 shows)" instead of
         seven near-identical lines.  Single-instance names
         still resolve to `?show_id=N`; multi-instance groups
         use `?show=Name` (semantic change below).
       * A new **manual show-name text input** for operators
         who want to generate embed snippets for shows not (yet)
         in the database, or who prefer to filter by string.
         Tooltips explain that the dropdown takes precedence
         over the manual field (mirrors the `?show_id` >
         `?show` rule the public widget URL uses).

  3. **Next/Latest Shows: light-theme time-cell colour
     alignment.**  The time-of-day cell in the list rows now
     uses the full `--np-fg` colour instead of the muted
     variant, matching the corresponding cell in the
     On-Air-Today widget.  Previously the cell read as
     mid-grey on the light theme that was harder to scan than
     the date cell next to it.

  **Semantic change** (worth noting for existing embeds):
  `?show=Name` on the next-shows / latest-shows widgets now
  matches **every** cc_show row that shares the name, rather
  than silently taking only the first id.  Operators with
  multiple same-named shows (e.g. one per weekday) get a
  merged timeline; operators whose show names are unique see
  identical behaviour.  Backend pivots from
  `_resolveShowId` (single int) to `_resolveShowIds` (int
  array) and switches the WHERE clause from `show_id = :sid`
  to `show_id = ANY(:sids)`.

  Files:
    - `application/controllers/EmbedController.php` —
      `_resolveShowIds`, multi-id WHERE in `_fetchShowMeta`
      and `_fetchShowInstances`, new `?link` parameter for
      On-Air-Today widget.
    - `application/controllers/EmbeddablewidgetsController.php`
      — group-by-name dropdown via ARRAY_AGG SQL, parse the
      "name:..." marker on submit, expose previewShowName +
      manualShowName to the view.
    - `application/forms/WidgetNextLatestShows.php` — new
      `manual_show_name` Zend_Form_Element_Text with tooltip.
    - `application/views/scripts/embeddablewidgets/next-latest-shows.phtml`
      — show-id OR show-name preview/embed URL generator,
      precedence explanation in the form description.
    - `application/views/scripts/embed/on-air-today.phtml` —
      thread the `linkClass` view-var into the body.
    - `public/css/embed/now-playing-widget.css` —
      `.np-link-plain` rule for On-Air-Today links;
      `.np-shows-list .np-list-time` colour from muted to
      full `--np-fg`.
    - `docs/manual/WIDGETS.md` + `de/` + `fr/` + `es/` —
      `?link` parameter row in §5, `?show=Name` description
      updated to reflect multi-match semantics.

- **Public Embed Widgets: Next/Latest Shows theme contrast fix**
  (operator request 2026-05-22).  Bug report: all three themes
  (auto / dark / light) on the new shows-list widgets looked
  visually identical — the theme switch had no obvious effect.
  Root cause: every list row used `color: var(--np-fg-muted)`,
  which renders as a mid-grey in both dark (`#bbb`) and light
  (`#555`) themes — close enough on most embedding backdrops
  that the operator perceived them as the same shade.

  Fix: realign the shows-list colour palette with the Now-Playing
  widget's "current row" convention from wave 1.
    * `.np-row-title` and `.np-list-row .np-list-date` now use
      the full `var(--np-fg)` colour (near-white in dark, near-
      black in light) instead of the muted variant — so the
      theme switch flips text contrast clearly.
    * `.np-list-time` and `.np-list-empty` keep `var(--np-fg-
      muted)` to preserve the "primary date, secondary time-of-
      day" reading hierarchy that mirrors the start–end cell in
      the Now-Playing widget.
  File: `public/css/embed/now-playing-widget.css`.

- **Settings → Widgets → Current Show/Track: page polish**
  (operator request 2026-05-22).  Pure UX cleanup — no
  behaviour change.
  * Page container capped at `max-width: 800px` to match the
    Weekly Schedule settings page so the Widgets section reads
    consistently.
  * Preview iframes forced to `?theme=dark` so the previews
    sit on a dark backdrop that matches the rest of the admin
    UI (the actual embed code at the bottom of the page does
    NOT force a theme, so the public widget keeps following
    the visitor's `prefers-color-scheme`).
  * Section heading renamed `Empty-state labels` → `Labels`
    (shorter, less jargon).
  * Four input labels shortened from `Label when no show is
    on air:` etc. to the actual configured strings
    (`No show on air:`, `No upcoming show:`, `No track
    playing:`, `No upcoming track:`).  The form now reads as
    a list of the outputs rather than meta-descriptions of
    them.
  * Input widths reduced from full-row to `18em` (about 30 %
    of previous width).  Manual tables in
    `docs/manual/{en,de,fr,es}/WIDGETS.md` updated to match
    the new UI labels.

- **Now-Playing widgets: 300 px width cap + truncate / marquee
  overflow handling + operator-configurable empty-state labels
  + dedicated Widgets → Current Show/Track settings page**
  (operator request 2026-05-22).  Three coupled polish items
  that ship together because they all touch the same widget
  pair.

  Width: the widget body is now `max-width: 300 px` to fit
  common station-website sidebar layouts.  An embedding page
  that sets the iframe to 300 px wide gets a flush widget; a
  wider iframe shows white space around the widget.

  Overflow: long show / track names that exceed the 300 px
  body now have a per-embed strategy picked via
  `?overflow=ellipsis|marquee` URL parameter.  `ellipsis`
  (default) truncates with `…`; `marquee` scrolls the text
  left over 24 s so the operator can still read the whole
  title.  Pure CSS animation — no extra JS.

  Empty-state labels: the four placeholder texts that the
  widgets show when a current / next show / track is missing
  are now operator-configurable via four new cc_pref keys
  (`widget_no_current_show`, `widget_no_upcoming_show`,
  `widget_no_current_track`, `widget_no_upcoming_track`).
  Each Preference getter falls back to the English source
  string when blank so an unconfigured station behaves
  exactly as before.  Labels are shipped both in the
  server-rendered HTML (`data-label-no-current` /
  `data-label-no-upcoming` body attrs) and in the JSON
  refresh payload (`labels` key), so an operator's label edit
  surfaces within one cache TTL without a manual iframe
  reload.

  Settings UI: new submenu entry **Widgets → Current
  Show/Track** alongside Player and Weekly Schedule.  The
  page combines a live side-by-side iframe preview, the
  four label inputs, and the ready-made `<iframe>` embed
  code for both widgets with the absolute station URL
  pre-filled.

  Files:
    - `application/controllers/EmbedController.php`
        New `?overflow=` parameter parsing; `emptyLabels`
        view variable populated from `Preference::GetWidget*`
        getters; `labels` block added to the JSON payload.
    - `application/controllers/EmbeddablewidgetsController.php`
        New `currentShowTrackAction` that handles GET (form
        seeding from cc_pref) and POST (label persistence
        via `Preference::SetWidget*`).
    - `application/forms/WidgetCurrentShowTrack.php`
        New Zend_Form with four text inputs (one per
        label).  Allow-empty + placeholder-as-default
        pattern so a cleared field falls back to the
        English source string at render time.
    - `application/models/Preference.php`
        Eight new static methods (`GetWidgetNo*` +
        `SetWidgetNo*`) using the same blank-fallback
        pattern as `GetAutoDjShowName`.
    - `application/views/scripts/embed/now-playing-show.phtml`
    - `application/views/scripts/embed/now-playing-track.phtml`
        Body class now carries both `themeClass` and
        `overflowClass`; new `data-label-no-current` /
        `data-label-no-upcoming` body attrs hold the
        server-rendered labels for the JS-side fallback.
    - `application/views/scripts/embeddablewidgets/current-show-track.phtml`
        New settings page with three fieldsets: live
        preview, four-input label form, embed-code blocks.
    - `application/configs/navigation.php`
        New "Current Show/Track" entry under the existing
        Widgets parent.
    - `public/css/embed/now-playing-widget.css`
        `max-width: 300px` on `.np-widget`; new
        `.np-overflow-marquee` class with a 24 s CSS
        animation; documented kick-off conditions in the
        block comment.
    - `public/js/airtime/embed/now-playing-widget.js`
        Reads labels from data-attrs on boot, then
        refreshes them from each poll's `labels` payload
        so the JS-side no longer carries hard-coded
        English defaults.

  Documentation: `docs/manual/{en,de,fr,es}/WIDGETS.md`
  extended with two new sections (max-width note in §2 +
  empty-state labels in §4), URL-parameter table extended
  with the `overflow` row.  Subsequent section numbers
  shifted by one in all four languages.

### Fixed

- **Now-Playing widgets: 500 Internal Server Error on the two
  iframe widget URLs** (bug reported + fixed 2026-05-22, same
  day as the feature shipped).  Both `/embed/now-playing-show`
  and `/embed/now-playing-track` returned the Zend error page
  while `/embed/now-playing-data` (the shared JSON endpoint)
  worked fine.  Root cause: the shared `_renderNowPlayingWidget`
  helper called `$this->_helper->viewRenderer->setScript(...)`
  to pick the template — but `setScript()` does not exist on
  Zend-1's `Zend_Controller_Action_Helper_ViewRenderer` (the
  correct API is `setScriptAction()`, or simpler: rely on the
  default convention `actionName → action-name.phtml`).  Fix:
  rename the helper to `_prepareNowPlayingView`, drop the
  setScript call, let Zend's default view resolution turn
  `nowPlayingShowAction` into `now-playing-show.phtml` on its
  own.  Plus a secondary polish in `_slimShow` /
  `_slimTrack`: the upstream Schedule model returns a stub
  `{ name: "", starts: null, ends: null }` for "no next show",
  which the template's `?? 'No upcoming show'` fallback failed
  to catch (empty string is not null).  Normalised both
  helpers to return a single null in the empty case so the
  template stays simple.

- **Smart Block: "Exclude tracks played lately" pool count
  was inflated by broken OR-grouping in the WHERE clause**
  (bug reported + fixed 2026-05-22).  When the operator's
  Search Criteria already contained an OR-chain (typical
  case: "Genre is X or Y or Z"), enabling the new
  `Exclude tracks played lately` filter caused the
  `N tracks match your search criteria` counter to *grow*
  instead of shrink — sometimes returning more tracks than
  the unfiltered query.  Root cause: the WHERE string
  `cc_files.lptime IS NULL OR cc_files.lptime < NOW() -
  INTERVAL '24 hours'` was appended to the assembled query
  with `AND` but without an outer set of parens around the
  OR-pair.  SQL operator precedence (AND binds tighter than
  OR) then re-parsed the whole WHERE as `... OR (last_genre
  AND lptime IS NULL) OR (lptime < INTERVAL...)`, which let
  every track with `lptime` older than the window slip back
  in regardless of genre.  Fix: wrap the OR-expression in
  explicit parens so it remains a single conjunctive group.
  Other filters (`only_unplayed`, `only_with_expiry`) are
  single-atom predicates so they were not affected by the
  same precedence trap.

### Fixed

- **Calendar: per-show fill bar auto-refreshes every 60 s.**
  The fill indicator drawn in `eventRender()` reflects
  `cc_show_instances.time_filled` via the `event.percent`
  property delivered by the `Schedule/event-feed` endpoint.
  Pre-2026-05-20 the calendar only refetched events on direct
  user actions (drag/drop, edit, delete) — so an autoplaylist
  that ran 1 h before show start (AutoPlaylistManager's 60 s
  polling job) filled `time_filled` in the DB but the visual
  fill bar stayed at 0 % until the operator manually reloaded
  the page.  Added a single `setInterval(refetchEvents, 60_000)`
  in `full-calendar-functions.js` so the calendar pulls
  fresh events on the same cadence as the auto-build polling.
  The poll is gated on `$cal.is(":visible")` to avoid wasted
  AJAX when the operator is on a different tab.

- **Settings → Streams: "Streaming Server status" no longer
  stuck on "Getting information from the server…".**  The
  `Preference/get-liquidsoap-status` endpoint queries Icecast's
  `status-json.xsl` to determine each output's connected/
  inactive/waiting state.  Two Windows-specific failures were
  combined into a complete silence on the front-end side:
  (1) the configured stream host defaults to `localhost`, and
      Windows' resolver returns the IPv6 `::1` for that name
      before the IPv4 `127.0.0.1`; Icecast on this fork binds
      to IPv4 only, so every status check sat through the full
      2 s socket timeout before falling back.
  (2) the timeout produced an `E_WARNING` from
      `file_get_contents`, which the global error handler
      promotes into an `ErrorException` — and `@` does NOT
      suppress error-handler-mediated exceptions.  The whole
      action then HTTP 500'd and the JS poll silently
      discarded the response, leaving the page on its
      initial "Getting information…" placeholder forever.
  Fix in `PreferenceController::getLiquidsoapStatusAction()`:
  rewrite `localhost` → `127.0.0.1` when building the
  Icecast status URL (forces IPv4 directly, no resolver
  round-trip), and wrap the `file_get_contents` call in
  `try { … } catch (Throwable)` so any future transient
  hiccup degrades to status `waiting` instead of nuking the
  whole JSON response.  No schema change.

- **Embed Player widget: mobile-flag categorisation no longer
  broken.**  The `/embed/player?stream=auto` endpoint built the
  available-stream list straight from `cc_pref`.  The `mobile`
  flag is stored as the literal string `"false"` (not boolean
  false) because the cc_pref persistence layer serialises
  everything as strings, and `"false"` is truthy in PHP — so
  the `if ($s['mobile']) { mobile-queue } else { desktop-queue }`
  branch silently routed every stream into the mobile queue and
  left the desktop player with nothing to play.  Fix in
  `EmbedController::playerAction()`: normalise the flag to a real
  boolean with explicit string comparison
  (`$m === true || $m === 'true' || $m === '1' || $m === 1`).
  Note: stream URL itself is **not** rewritten — operators are
  expected to configure a publicly-reachable host in
  Settings → Streams (Icecast `host` field) for LAN / external
  embedding.  A first version of this fix auto-rewrote
  `localhost` / `127.0.0.1` in the URL to the request host name,
  but that was reverted on operator request — settings should be
  the single source of truth.

- **Settings → Show Templates: left sidebar sub-navigation no
  longer collapses.**  Every other Settings page assigns
  `parent_page = 'Settings'` to the Zend layout (the layout
  uses that key to keep the General / My Profile / Users /
  Track Types / Show Templates / Streams / Local Machine /
  Status sub-nav visible).  The
  `PreferenceController::showTemplatesAction` shipped without
  that assignment when the Show-Templates page landed in
  Section 23.16, so opening it collapsed the sub-nav and the
  operator had to click the parent Settings entry again to
  navigate away.  One-line fix.

- **Autoloading Playlist: margin capped at 5 s, post-outro
  cleanup pass added** (Section 23.19 v8, 2026-05-20).
  Operator policy clarification:
    * margin ≤ 5 s (any "silence" tail visible to listeners
      must stay small),
    * over-fill must be avoided,
    * if measured-vs-real outro divergence pushes the show
      beyond the slot anyway, trim autoplaylist tail tracks
      (not the outro!) until the overbook is gone.
  Implementation:
    * The safety margin reverts from 10 s (v7) to 5 s.
    * Before the real outro insert,
      `MAX(cc_schedule.id)` for the instance is snapshotted.
    * After the insert, the new helper
      `ShowInstance::trimTailExcept($excludeAboveId, $reserve)`
      runs and trims schedule rows with `id <= snapshot`
      (= autoplaylist tail) until `getSecondsRemaining() >= 0`.
      The outro rows are protected by the id filter.
    * Skipped in the "outro > slot" edge case (operator
      explicitly wants overbook in that branch).
  Result: in the worst case where the smart-block-pick divergence
  exceeds the 5 s margin, the autoplaylist becomes a bit shorter
  than ideal but the show never overbooks.

- **Autoloading Playlist: 5 s safety margin bumped to 10 s
  on the outro reserve** (Section 23.19 v7, 2026-05-20).
  *Reverted in v8 — operator policy capped margin at 5 s and
  introduced a post-outro cleanup pass instead.*
  v6 used 5 s but the Auto+Outro variant (no intro)
  still showed a 4 s overbook in operator testing — the
  trial-measured outro length and the real outro length
  diverged enough (smart-block random pick) that 5 s was not
  always enough.

- **Autoloading Playlist: 5 s safety margin on the outro
  reserve** (Section 23.19 v6, 2026-05-20).  Operator testing
  on the "Time remaining in show" autoplaylist smart-block
  variant flagged a consistent 4 s overbook: the SSP-best-fit
  picker in `Block::getListOfFilesUnderLimit()` maximises the
  subset sum against the strict ≤ target, but the Scheduler's
  later crossfade pass adjusts the actual schedule timestamps
  by a few hundred milliseconds per transition, and those
  shifts do not line up exactly with what the SSP saw.  Result:
  an autoplaylist sized to fit (slot − measured_outro) lands a
  few seconds over the slot boundary, pushing the outro into
  overbook territory.  v6 adds a defensive 5 s cushion on top
  of the measured outro length when computing the reserve.
  Sacrifices at most ~5 s of slot fill but eliminates the
  overbook the operator flagged as unacceptable (under-fill ≤ 5 s
  is OK; over-fill is not).  This does not touch the
  fixed-time-limit Smart Block path — those blocks ignore the
  reserve and run against their own time limit, so a slot with
  a 9 min Fixed-Time-Limit autoplaylist and a 10 min slot will
  always have ~60 s of unscheduled tail.  Operators who want
  the whole slot filled should configure their autoplaylist
  smart block as "Limit to: Time remaining in show".

- **Autoloading Playlist: trial-insert no longer poisons
  `cc_files.is_scheduled`, outro is no longer skipped on the
  edge case** (Section 23.19 v5, 2026-05-20).  Two follow-up
  problems shipped together with the v4 trial-insert
  measurement:
  (1) `Scheduler::insertAfter()` flips
      `cc_files.is_scheduled = TRUE` for every file it adds to
      `cc_schedule`, and the DELETE on roll-back does NOT walk
      that flag back.  After the trial pass the outro's track
      pool was marked "already scheduled".  Subsequent smart-
      block expansions reading the flag would see a poisoned
      pool — empirically the autoplaylist kept picking the same
      tiny subset across all tests because everything else was
      flagged.  v5 snapshots
      `SELECT id FROM cc_files WHERE is_scheduled = TRUE` *after*
      the intro insert (so intro tracks are in the snapshot and
      are not reset), runs the trial, then resets the flag for
      any cc_files row that is TRUE *and* not in the snapshot,
      *before* deleting the trial schedule rows (order matters:
      drop the flag before removing the row that justifies it).
  (2) The v2/v3/v4 edge-case branch *skipped* the outro
      entirely when its length was greater than the show slot —
      so a too-long outro turned into a fully-filled autoplaylist
      and an empty 30 s tail.  Operator policy revised
      2026-05-20: "Es ist besser, die Show ist überfüllt, als
      zu wenig befüllt".  The outro is now always inserted; the
      edge-case branch only zeroes the reserve so the autoplaylist
      fills the entire slot, and the outro overbooks on top.
  Plus a one-off DB heal recomputed `cc_files.is_scheduled` from
  the actual `cc_schedule` rows to clean up the poisoning that
  v4 had already inflicted on the test installation (67 rows
  fixed; should be a no-op on a fresh database).

- **Autoloading Playlist: outro length is now measured by a
  trial-insert + roll-back** (Section 23.19 v4, 2026-05-20).
  Reading `cc_playlist.length` directly (v1–v3) works only for
  static playlists.  Any playlist that contains a smart block
  reports `length = 00:00:00` because Propel does not aggregate
  the smart-block contribution into the parent playlist's length
  column — empirically verified on the operator's 8
  "Tagesplaylist <Genre> Outro" playlists, all of which carry
  one smart block and all of which had `length = 0:00:00`.  With
  length=0 the previous reserve was 0 and the trim was a no-op,
  so the outro continued to overbook the slot.  The new approach
  inserts the outro temporarily *after* the intro, reads the
  before/after delta of `cc_show_instances.time_filled` to get the
  *actual* smart-block-expanded outro duration, then deletes the
  trial rows by `id > max_id_before` and re-aggregates time_filled
  via a new public helper `ShowInstance::refreshScheduleStatus()`.
  The measured length then feeds both the in-Scheduler reserve
  (layer 3) for time-remaining smart blocks in the autoplaylist
  and the post-loop tail trim (layer 4) for static playlists /
  fixed-time-limit smart blocks.  Approximation note: a dynamic
  smart block in the outro may pick a different track set on the
  second (real) insert than on the trial pass; the variance is
  bounded by the smart block's own length limit and any residual
  overflow is caught by `trimOverbooked` later.

- **Autoloading Playlist: outro silently overbooked the show when
  Intro + Auto + Outro were all configured** (Section 23.19).
  The upstream `AutoPlaylistManager::buildAutoPlaylist()` filled the
  entire remaining slot with the autoplaylist (including any
  time-remaining smart blocks expanded against
  `getSecondsRemaining()`) and only then appended the outro — which
  therefore spilled past the show's end time.  The upstream
  comment in the code even acknowledged it: *"it will always
  overbook shows that have repeat until full enabled"*.  With only
  Intro + Auto the bug was invisible because the loop terminated
  at the ">100 %" check before the entire slot was full.  Fix:
  pre-compute the outro length from `cc_playlist.length` *before*
  the auto-loop (via a direct `CcPlaylistQuery::findPK` Propel
  call — `Application_Model_Playlist` has no public `getDbLength()`
  wrapper, calling it raised a fatal `Error: Call to undefined
  method` and left every Intro+Auto+Outro show empty for an hour of
  polling — fixed before ship), then (a) terminate the auto-loop
  as soon as the unscheduled tail is ≤ the outro length, and (b)
  pass the outro length as a new `reservedSecs` reserve to
  `ShowInstance::addPlaylistToShow($pl_id, $checkPerm, $reservedSecs)`
  so that any time-remaining smart block inside the autoplaylist
  is sized against `(slot − outro)` instead of the full slot.  New
  scheduler-side setter `Application_Model_Scheduler::setReservedSeconds($n)`
  subtracts the reserve in `retrieveMediaFiles()` when computing
  the per-call smart-block limit.  Edge case (operator-revised
  2026-05-20): outro length ≥ show slot → **outro is skipped**, the
  autoplaylist still fills the slot (auto > outro priority).  The
  skip is logged at `WARN` level so the operator can find the
  misconfiguration in `legacy.log`.  Throwable-level catch around
  the outro-length read so any future `Error` here cannot empty
  every upcoming show again.

  Smart-block-reserve alone is not enough for two upstream
  expansion paths that ignore the scheduler's `$showLimit`:
  static playlists (every track inserted at full length, no trim)
  and fixed-duration smart blocks (honour their own
  `cc_block.length`, not `$showLimit`).  Both produce a slot that
  is filled (or overbooked) before the outro is inserted.  New
  helper `ShowInstance::trimTailToReserve($reservedSecs)` deletes
  tail items (filter `starts > NOW() AT TIME ZONE 'UTC'` so an
  already-playing track is never touched) until the required
  reserve is free; the auto-loop calls it once before the outro
  insertion.  An earlier draft of the helper used
  `playout_status = 0` as the safety filter — that is the
  "overbooked" marker set by `CcShowInstances::updateScheduleStatus()`
  *after* the schedule pass, and in-slot future tracks have
  `playout_status = 1`, so the original filter matched zero rows
  and silently trimmed nothing in every realistic Intro+Auto+Outro
  test.  The `starts > NOW()` formulation is intent-based
  (don't touch the past) instead of relying on an enum that means
  something different than the helper's safety goal.  This makes the outro fit
  even for static playlists and fixed-time-limit smart blocks at
  the cost of trimming whole tail tracks of the autoplaylist —
  acceptable trade-off because tracks cannot be cut mid-stream
  and the autoplaylist length is operator-chosen, so a slightly
  shorter autoplaylist is a better outcome than an out-of-slot
  outro.

  No schema change.  Affects only the auto-build-1h-before-show
  path; the manual Show-Builder add-from-Library workflow already
  worked because it inserts items one-at-a-time and never tries
  to "fill" a slot.

- **Show-Logo upload silently failed on Windows.**  Selecting a
  logo in Calendar → New/Edit Show → Style and saving completed
  *without* error in the browser but the file was never written to
  `<storage>/imported/<owner-id>/show-images/<show-id>/` and
  `cc_show.image_path` stayed NULL — no DB row in the entire
  installation ever had a logo since RASTATIME setup.  Root cause:
  `ShowImageController::copyFileToStor()` built the destination
  filename via
  `substr($tempFilePath, strrpos($tempFilePath, '/'))` which
  assumes a POSIX upload tempfile like `/tmp/phpXYZ.tmp`.  On
  Windows the upload tempfile path uses backslashes (e.g.
  `C:\Temp\Python\phpD254.tmp`), so `strrpos('/')` returns `false`,
  `substr(s, false)` is coerced to `substr(s, 0)` and returns the
  *entire* path — the resulting "newFileName" embedded a drive
  letter and `@rename()` failed silently.  Replaced with
  `basename($tempFilePath)`, which handles both separators on every
  platform.  No schema change.

- **Dashboard: drag-and-drop from Library into the Playlist /
  Smart-Block editor tabs was silently broken** (only the
  double-click "Add" path worked).  Root cause was in
  `library_showbuilder.js::fnDrawCallback`: it chose
  `connectToSortable` as *either* `#show_builder_table` (Scheduled
  Shows timeline) *or* `.active-tab .spl_sortable` (Playlist /
  Block editor) with an if-else, but in the Dashboard
  (`showbuilder/index.phtml`) `#show_builder_table` is always
  present in the DOM as the initial "Scheduled Shows" tab — so the
  if-branch always won and the Playlist editor was never
  registered as a drop target.  Double-click still worked because
  it bypasses the sortable receive-handler and calls
  `AIRTIME.playlist.fnAddItems()` directly.  Fix: pass both
  selectors as a single comma-separated string to
  `connectToSortable`; jQuery UI resolves each independently and
  delegates the drop to whichever container is the actual visible
  target.  Affects all Library item types (Track, Smart Block,
  Webstream, Line-Input).

### Changed

- **Podcasts → Edit Podcast: Auto-Expiry helper text moved into
  a hover tooltip** (operator request 2026-05-21).  The grey
  inline span next to the days input field
  (`"Episodes expire this many days after download."`) was
  visually noisy and pushed the row width to the right.  Replaced
  with a `?` help-icon at the same position; the same wording
  surfaces as a qtip on hover.  Same hover convention as
  `.album_names.help_icon` already used inside the podcast edit
  dialog, so the visual style stays uniform.  Pure UX change —
  the underlying `auto_expiry_days` semantics are unchanged.
  Files: `application/views/scripts/podcast/podcast.phtml`,
  `public/js/airtime/library/podcast.js`.

- **Calendar New/Edit Show: minor label polishing**
  (operator request 2026-05-19).
  * Templates section: "Save as Template" button moved onto its
    own row below the Load-Template dropdown row for breathing
    room (`margin-bottom: 0.8em` between the two rows).
  * Record section: `Record this show` → `Record this show:`
    (trailing colon for consistency with the other "Name:" /
    "Description:" / "Default Length:" labels).
  * Autoloading Playlist section: `Add Autoloading Playlist ?` →
    `Add Autoloading Playlist?` (removed stray space before `?`).
  * Live Stream Input section: `Use LibreTime Authentication:` →
    `Use RASTATIME Authentication:`.  Hard-coded brand string in
    `AddShowLiveStream` only; the global `PRODUCT_NAME` constant
    stays "LibreTime" per the upstream-sync-tracking comment in
    `constants.php` (2026-05-16) so all other PRODUCT_NAME
    consumers (Powered-by footer, Help/About pages, file-not-
    found API errors, …) are unaffected.  Element id
    `cb_airtime_auth` is unchanged so JS selectors, template_data
    JSON keys and Icecast source-config remain compatible.

- **Calendar New/Edit Show: Templates promoted to a proper
  collapsible section.**  The Template "Load Template" dropdown,
  "Load" button (was "Apply") and "Save as Template" button used to
  live in a raw `<div>` above the "What" section; they're now
  enclosed in a standard `Templates` collapsible section that
  matches the visual pattern of every other section in the dialog
  (What, When, Record, Autoloading Playlist, Live Stream Input,
  Who, Style).  Default state is **collapsed**, in line with the
  other "advanced" sections, so the operator's eye is drawn to the
  required fields (What / When) on open and Templates is reachable
  with one click when needed.  No functional change beyond the
  Apply → Load button rename.
- **Calendar New/Edit Show: Record section is now default-
  collapsed.**  The Record section used to come up expanded
  because of a stale selector in `openAddShowForm()`: the
  legacy hide-list referenced `#schedule-record-rebroadcast`,
  which no longer exists at the top level since the
  record-per-show refactor (Section 23.13) renamed the section
  to `#schedule-show-record`.  Added the correct id to the
  initial-hide list while leaving the legacy selector in place
  as a harmless no-op.  Operator request 2026-05-19.

- **Webstream "Default Length" now accepts seconds** (Section 23.17).
  The Webstream edit dialog's Default-Length field previously
  validated only `HH+MM` (e.g. `01h 05m`) and silently dropped any
  sub-minute precision.  It now also accepts an optional seconds
  component (e.g. `01h 05m 05s`), matching the granularity of the
  Line-Input dialog so an operator preparing a short, time-critical
  stream entry no longer has to round to whole minutes.  Backwards-
  compatible (`01h 05m` without the seconds suffix is still valid by
  operator decision 2026-05-19).  The Edit-dialog readback always
  shows all three components, including zero seconds, for visual
  consistency (operator decision 2026-05-19).  The Library list shows
  the same `HHh MMm SSs` formatting because `LengthFormatter`
  pass-through preserves the Webstream-specific string unchanged.
  Scope: `Application_Model_Webstream` only — Line-Input and Smart
  Block were already seconds-aware; consolidating the three
  independent parsers into a shared helper was deferred (operator
  decision 2026-05-19, "nur Webstream anfassen").
  DB: `cc_webstream.length` is a Postgres `interval` so it already
  carries seconds at the storage layer — no migration needed; pre-
  2026-05-19 rows come back as `HH:MM:00` from the driver and
  validate as `00s` in the Edit dialog.

### Fixed

- **Auto DJ: shortening an auto-created show failed with
  "Cannot schedule overlapping shows", End-Time displayed one
  minute too early** (Section 23.20 v6, 2026-05-21).  Both
  symptoms shared one root cause: the gap returned by
  `findNextGap()` carries sub-minute timestamps (the preceding
  Operator show often ends at `:34` or similar due to
  crossfade-rounding), so the auto-created show inherited
  sub-minute `starts` / `ends` / `start_time` / `duration`
  values.  The Edit-Show form works at minute granularity and
  could not round-trip those values cleanly — End-Time
  rendered one minute short of the real end (16:59 for a
  17:00:00 ends), and `AddShowWhen`'s overlap-check refused
  to save a shortened version of the show because the form's
  recomputed end timestamp shifted relative to the original
  `cc_show_instances` row.  Fix in
  `AutoDjService::createGapFillingShow()`: round the gap
  start UP to the next whole minute (never earlier than the
  gap start, protects the preceding show) and round the gap
  end DOWN to the previous whole minute (never later than the
  gap end, protects the following show).  Shows now have
  whole-minute starts / ends / durations and survive the
  Edit-Show round-trip.  Forfeits at most ~59 s at each end
  of a gap.  If the rounded gap drops below the 60 s minimum
  the show is skipped.

- **Auto DJ: Edit-Show dialog showed wrong start/end time for
  auto-created shows** (Section 23.20 v5, 2026-05-21).  v3/v4
  wrote `cc_show_days.start_time` and `.timezone` as UTC,
  which made the calendar render correctly (because
  `cc_show_instances.starts` is the authoritative UTC
  timestamp and the calendar converts that to local) but the
  Edit-Show dialog reads the operator-local representation
  from `cc_show_days` directly — on a UTC+2 system an
  Auto-DJ show created for 15:08 local was displayed as 13:08
  in Edit-Show (and 14:59 as End Time for the 17:00 end).
  Fix: convert the UTC gap-start to the operator's
  `Application_Model_Preference::GetDefaultTimezone()` and
  store both `start_time` and `timezone` in that zone, the
  same convention `ShowService::setCcShowDays()` uses.  The
  `cc_show_instances.starts/ends` columns keep storing UTC.
  No schema change; only auto-created shows are affected.

- **Auto DJ chopped long gaps into a chain of 1–4 min sub-shows**
  (Section 23.20 v4, 2026-05-21).  `findNextGap()` bounded its
  Postgres query by `starts < lookahead_end` (= `NOW() + 1h`),
  which silently broke any gap whose follow-on show started
  beyond the lookahead window.  Example from operator's log:
  poll at 13:31:51 saw the 14:07–15:00 gap (53 min) but did
  NOT see the 15:00 show that bounds it (outside lookahead),
  so the cursor walked to `lookahead_end` (14:31:51) and the
  tail-gap branch returned a 25-min gap.  60 s later the next
  poll saw the rest (14:31:51–14:32:51) and created a 1-min
  show, and so on for 17 polls.  Fixed by widening the query
  to ALL upcoming instances (with a 200-row safety LIMIT) so
  the cursor sees the real next-show boundary, while still
  enforcing the operator-Q1 "only auto-create a show whose
  gap STARTS inside the lookahead window" rule.  The 12 h
  show-length cap in `createGapFillingShow()` still applies
  for the (mostly theoretical) "empty for a whole day" case.

- **Auto DJ Settings: Logo preview rendered as an `<img>`
  instead of a raw filesystem path.**  Previous version
  displayed the absolute server path in a `<code>` block; the
  browser cannot fetch absolute server paths so the operator
  had no visual confirmation that the upload actually
  produced a usable image.  Now the controller reads the
  configured logo file via `file_get_contents()` + base64,
  packages it as a `data:` URI and the view renders it as an
  `<img>` (max 200×200 px) — same pattern as
  `ShowFormService::imagePathToDataUri()` already uses for
  per-show logos.

- **Auto DJ pre-pass still failed after v2 — rewritten to direct
  Propel insertion** (Section 23.20 v3, 2026-05-21).  v2 swapped
  the auth storage to `Zend_Auth_Storage_NonPersistent` to dodge
  the session-write strict-mode guard, but
  `ShowService::addUpdateShow()` touches *additional* session-
  backed state internally (RabbitMQ helpers, intro/outro
  lookups, UserService construction) that ALSO trips the guard
  from a polling-job context — every poll continued to log
  `"You must explicitly start the session with Zend_Session::start()"`
  and no gap-filling show was ever created.  v3 abandons the
  ShowService path entirely and writes the three required rows
  (`cc_show` + `cc_show_days` + `cc_show_instances`) via Propel
  setters in a single transaction.  These are the only rows
  AutoPlaylistManager's `_upcomingAutoPlaylistShows()` query and
  the calendar event-feed need to find the show; no hosts, no
  rebroadcasts, no linked-show machinery — Auto-DJ shows stay
  intentionally bare.  Removed the `withAdminContext()` helper
  along with the unused ShowService dependency.  No schema
  change.

- **Auto DJ pre-pass crashed on every poll with "must explicitly
  start the session with Zend_Session::start()"** (Section 23.20
  v2, 2026-05-21).  v1 of `AutoDjService::withAdminContext()`
  swapped the Zend_Auth identity by writing into the *current*
  session storage adapter (`$auth->getStorage()->write($info)`).
  The polling-job context (PageLayoutInitPlugin) had read the
  session but not opened it for writing, so the write attempt
  hit Zend's strict-mode session guard and threw on every
  60 s poll — gap-filling shows were never actually created.
  v2 swaps the *storage adapter itself* for a
  `Zend_Auth_Storage_NonPersistent` (in-memory only) and
  restores the original adapter on exit (incl. via `finally`).
  No session is touched and the admin identity exists only for
  the duration of the show-create call — invisible to every
  other concurrent request.

### Added

- **Auto DJ Settings: "Show Logo" help-icon tooltip.**
  Added a `.help_icon` tooltip next to the "Show Logo" label
  carrying "Upload a JPG / PNG / GIF (max 2 MB)." — same
  pattern as the "Default Playlist" tooltip introduced in v3.

- **Auto DJ Settings UI polish** (Section 23.20 v4,
  2026-05-21).  Cumulative cosmetic pass after operator
  testing:
  * Tooltip-icon class unified to `.help_icon` (the same PNG
    "ⓘ" glyph used by `stream_username_help_icon` in
    Settings → Streams), no more inline unicode character.
  * Tooltip on "Default Playlist" carries both the short
    "what's this for" sentence and the longer "use a Smart
    Block with Limit to: Time remaining in show" tip — the
    tip used to be a paragraph under the dropdown but the
    hover surface is cleaner.
  * Colour-input labels trimmed to "Background Color" /
    "Text Color" (was "… (6-digit hex, without #)").
  * "No default logo set …" sentence moved below the Upload
    button so the upload-flow is the first thing the
    operator sees when the field is empty.
  * Button labels shortened to "Upload" / "Save".

- **Auto DJ Settings UI tweaks** (Section 23.20 v3,
  2026-05-21).  "Default Playlist" now appears as the first
  field inside "Auto DJ Show Defaults" (previously buried
  between the colour pickers and the fill-checkbox).  Long
  in-line label "Default Playlist (used as autoplaylist for
  created shows)" trimmed to just "Default Playlist" with a
  small ⓘ icon next to it — hovering opens a qtip tooltip
  with the longer explanation, same pattern as the
  `show_record_help_icon` in the Calendar's New-Show dialog.

- **Auto DJ: extended show-detail defaults** (Section 23.20 v2,
  2026-05-21).  Five additional cc_pref keys plus matching
  Settings → Auto DJ form fields so the operator can pre-stamp
  every auto-created show with URL, Genre, Description,
  Background Color and Text Color.  The values are passed
  straight through to `ShowService::setCcShow` and end up on
  the new cc_show row.  Empty defaults are safe — Propel just
  stores them as NULL/empty.  Form section renamed from
  "Defaults" to "Auto DJ Show Defaults", "State" to "Status",
  "Default Auto DJ Show Name" to "Show Name", and the
  Show-Logo upload moved from its own section into the
  Auto-DJ-Show-Defaults section as the final field.

- **Auto DJ** (Section 23.20).  New Settings → Auto DJ page plus
  a service that auto-creates and auto-fills shows in calendar
  gaps.  Operator workflow:
  1. Configure under Settings → Auto DJ:
     * **Enabled** (master switch)
     * **Default Auto DJ Show Name** (e.g. "Auto DJ")
     * **Default Playlist** (any cc_playlist; recommended: a
       playlist that wraps a smart block with
       "Limit to: Time remaining in show" so the slot fills
       exactly — same trick that powers Section 23.19)
     * **Automatically fill any show** (also tops up shows that
       end up incomplete after the per-show autoplaylist build)
     * **Default Auto DJ Show Logo** (uploads to
       `<storage>/imported/<owner>/auto-dj-logos/`)
  2. Every 60 s — same cadence as `AutoPlaylistManager` — the
     pre-pass scans the next hour of the calendar for the first
     unscheduled gap ≥ 60 s and auto-creates a single
     non-repeating show inside it, capped at 12 h length.  The
     new show has `has_autoplaylist = true` so the existing
     autoplaylist build loop in the same poll cycle picks it up
     and fills the slot.
  3. After the build loop, the fill-pass walks the next hour of
     upcoming instances; any whose unscheduled tail is more than
     5 s gets a final `addPlaylistToShow($auto_dj_playlist)`
     pass.

  Architecture notes:
  * No schema change.  Five new keys in `cc_pref`
    (auto_dj_enabled, auto_dj_show_name, auto_dj_playlist_id,
    auto_dj_fill_any_show, auto_dj_logo_path).
  * New `Application_Service_AutoDjService` is the central
    place.  Two public entry points (`runPrePass`, `runFillPass`)
    are called from
    `AutoPlaylistManager::buildAutoPlaylist()` — bookending
    the existing per-show build loop.
  * Programmatic show creation goes through
    `Application_Service_ShowService::addUpdateShow()` under
    `Zend_Auth` admin-context swap (via
    `Application_Model_User::getFirstAdmin()`) because that
    service hard-rejects non-Admin/PM callers.
  * Show defaults: no recording, no rebroadcast, no host, no
    intro/outro override, no linking — strictly minimal filler
    shows.
  * Logo upload re-uses the show-image MIME validation pattern
    (JPG/PNG/GIF, 2 MB client-side limit) but persists a single
    global path rather than per-show.

- **Line-In entries in Playlists** (Section 23.18, migration 0054).
  Operators can now drop a Line-In item from the Library into a
  Playlist editor (Doppelklick or drag-and-drop), the same way
  Tracks, Smart Blocks and Webstreams already worked.  When the
  Playlist is later scheduled into a Show, the Line-In slot becomes
  a live-source switch on the playout side — same end-result as if
  the operator had scheduled the Line-In directly into a Show
  (which was the only path before).
  * Migration 0054 adds `cc_playlistcontents.linein_id INTEGER`
    (no hard FK to `rastatime_linein` — Django/Propel ownership
    boundary, same call as `cc_schedule.linein_id` in migration
    0047).
  * New `cc_playlistcontents.type = 3` discriminator (was 0=file,
    1=stream, 2=block before).  Watch out: the SCHEDULE-side type
    enum is different (file=0, stream=1, linein=2); the Scheduler
    maps playlist-type 3 → schedule-type 2.
  * `Playlist::buildEntry()` gains a `linein` branch that fetches
    `rastatime_linein` via raw SQL (Propel skip-regen pattern, same
    as Webstream `input_gain_db`).  Default slot length 30 min when
    the Library record left `length` NULL.
  * `Playlist::insertPlaylistElement()` saves the row via Propel for
    the common fields, then writes `linein_id` via a follow-up raw
    SQL UPDATE (the Propel `CcPlaylistcontents` model was not
    regenerated for the new column).
  * `Playlist::getContents()` gains a fourth `UNION ALL` arm
    joining `rastatime_linein` so the Playlist editor sees Line-In
    rows alongside files / streams / blocks.
  * `Scheduler::scheduleItemsInPlaylistBranch` (the `type === 'playlist'`
    branch) gains a `type == 3` mapping that produces a schedule
    row with `type = 2` (linein) and zero-length fades — fades on a
    live mic source make no sense.
  * `update.phtml` renders the Line-In row with a disabled signal
    icon (no browser preview is possible for a server-local
    hardware input).
  * Doppelklick + DnD already worked because the Library already
    classified `ftype === "linein"` as `lib-stream` (same CSS class
    as Webstream) and the Library toolbar / DnD glue does not
    filter by item type.  The only thing that was blocking the
    flow was the server side throwing "Unknown file type" in
    `Playlist::buildEntry()` — that's now handled.

- **Show Templates.**  New feature for reusing show configurations
  across the Calendar's New-Show dialog and a Settings page.
  Operator workflow:
  1. Fill in a show's fields in the **New Show** dialog (name, URL,
     genre, description, duration, repeats, days, end date, record
     flag, autoloading playlist trio, auth flags, host list, BG /
     text colour, logo path).
  2. Click "Save as Template" — the show name becomes the template
     name (with overwrite-confirmation if the name already exists).
  3. Next time a New Show is opened, pick the template from the
     "Load Template" dropdown and click "Apply" — every captured
     field is populated.  Start date / start time are deliberately
     left alone so a click into the calendar still wins.
  4. The Settings → "Show Templates" page lists every template
     and allows rename / delete.

  Architecture & decisions (Section 23.16):
  * New table `cc_show_template` (migration 0053) with
    `template_data JSONB` snapshot.
  * Templates are **station-wide** (no per-user filter).
  * One-way stamp model: editing a template does NOT propagate to
    existing shows; templates are just blueprints.
  * `cb_custom_auth` live-stream password is **explicitly excluded**
    from the template payload (security).
  * Hosts are stored as `cc_subjs.login` strings, not as surrogate
    IDs, so a template survives the deletion-and-recreation of a
    user; missing logins at apply-time are silently skipped with
    an `INFO`-level log.
  * Show logo is stored as a path reference to the existing file
    in `cc_files`; if the source image is later deleted the
    template loses its image (operator's explicit choice 2026-05-19
    to keep storage flat).
  * Schema drift on `cc_show`: missing fields in older templates
    fall back to the show-form defaults at apply time; superfluous
    fields are silently ignored.  Operator-confirmed strategy
    "use defaults, manually refresh templates if needed".
  * Five new JSON actions on `ScheduleController`: list / get /
    save / rename / delete; the New-Show dialog and the Settings
    page share the same backend.
  * UI is rendered in **New-Show and Edit-Show** dialogs (operator
    follow-up 2026-05-19); deliberately omitted from the
    **Edit-Instance** dialog because a single repeating-show
    instance is a per-occurrence override and re-stamping it with a
    template would either silently propagate to the linked siblings
    or have no visible effect on them — both confusing.  In
    Edit-Show, Apply re-stamps the in-flight form values from the
    chosen template but does NOT auto-submit — the operator still
    has to click "Update show".  `start_date` / `start_time` are
    still skipped (one-way stamp model — Apply must never silently
    reschedule an existing show).

### Fixed

- **Show Templates: Apply inverted the "Repeats?" checkbox.**
  jQuery 1.8.3's default-action simulation for click events on form
  controls toggles the native checked state of a checkbox *after* the
  user handlers run.  The earlier `setCheck()` did
  `$el.prop("checked", on).trigger("click")` which (1) set the desired
  value, then (2) ran the existing click handler (which toggled the
  visibility fieldset correctly), then (3) the default-action
  simulation flipped the checkbox state back — leaving the box
  un-checked but the repeat-options fieldset visible.  Replaced the
  trigger-based approach with a single `prop("checked", on)` per
  field plus a new `syncDependentVisibility(form)` pass at the end of
  `applyShowTemplate()` that recomputes all toggle-driven UI sections
  (Repeats, Record/Rebroadcast, Autoplaylist, Custom auth, End-date,
  Repeat-type → day-picker / monthly-picker).
- **Show Templates: Linked-show state was sometimes lost after Apply.**
  Symptom of the same `.trigger("click")` problem above (linked was
  also a setCheck), plus an ordering issue: `add_show_record` was set
  *after* `add_show_linked`, and Record's click handler force-clears
  + disables Linked as a domain rule (a recorded show cannot be
  linked).  Both fixed in the single sync pass at the end of
  `applyShowTemplate()`, which evaluates the post-write Record state
  exactly once.
- **Show Templates: Add-this-Show stopped working after Save-as-
  Template.**  The two template-control buttons live inside
  `<form id="add-show-form">`; their click handlers did not stop
  propagation, so the click bubbled into the form and (depending on
  browser timing) left the form in a state where the subsequent
  Add-this-Show / Update-show click was discarded.  Added explicit
  `event.preventDefault() + event.stopPropagation() + return false`
  to both `#show-template-apply` and `#show-template-save` click
  handlers, and pinned the Save-as-Template payload to
  `$("#add-show-form").serializeArray()` instead of the broader
  `$("form")` selector that could pick up sibling forms on the page.

- **Smart Blocks: "Allow only tracks with expiry date" checkbox.**
  New entry in the Smart Block edit dialog's Advanced Options,
  directly under "Allow only tracks not played yet".  Adds a
  `WHERE cc_files.expires_at IS NOT NULL` filter to the candidate
  pool, restricting the block to perishable content (dated news
  segments, time-limited trailers, podcast episodes with auto-
  expiry).  Pairs naturally with the new "Earliest expiry first"
  sort: enable both for a block that always airs the most-urgent
  short-lived content first.  Persisted as a single
  `cc_block_criteria` row with `criteria='only_with_expiry'`
  (`value='0'/'1'`) — same pattern as `only_unplayed`.  Default off;
  backwards-compatible (missing row treated as off).
- **Smart Blocks: shortened "Allow only tracks not played yet"
  label** (was "Allow only selecting tracks not played yet") to
  match the new sibling checkbox's pattern and reduce visual noise
  in the Advanced Options panel.

- **Smart Blocks: "Earliest expiry first" sort option.**  New entry
  in the Smart Block edit dialog's Advanced Options → Sort Tracks
  dropdown, alongside "Randomly", "Newest", "Oldest", "Most
  recently played" and "Least recently played".  Sorts the
  candidate-pool query by `cc_files.expires_at ASC NULLS LAST`:
  tracks with the closest expiry date are picked first so the
  Smart Block airs them before the hourly pruner auto-disables
  them; tracks without an expiry go to the end of the queue so
  they do not dilute the air-before-expiry intent.  `filepath` is
  used as a stable secondary sort key for tracks sharing the same
  expiry second (e.g. a batch of episodes auto-expired by the same
  podcast setting).  Pairs naturally with the existing Track-Expiry
  / Podcast Auto-Expiry feature (ARCHITECTURE 23.11).

- **Smart Blocks: "Allow only selecting tracks not played yet"
  checkbox.**  New entry in the Smart Block edit dialog's "Advanced
  options" section (between "Allow last track to exceed time limit"
  and "Sort Tracks").  When enabled, the SQL projection in
  `Block::getListofFilesMeetCriteria()` adds a
  `WHERE cc_files.lptime IS NULL` filter, restricting the candidate
  pool to tracks the playout has never logged.  Useful for
  discovery / new-content-rotation blocks.  Persisted as a single
  `cc_block_criteria` row with `criteria='only_unplayed'`,
  `value='0'/'1'` — same pattern as the existing `repeat_tracks` and
  `overflow_tracks` toggles.  Default off; backwards-compatible with
  existing blocks (missing row treated as off).

- **Per-podcast default Track-Type.**  New dropdown "Track Type:" in
  the New / Edit Podcast dialog.  When set, every episode imported
  from that podcast (manual download or auto-ingest) gets
  `cc_files.track_type_id` pre-filled with the chosen value at
  download time, independent of the analyzer's ID3-based inference.
  Empty = no override (existing behaviour).  Existing already-imported
  episodes are not retroactively changed.
  Implementation pattern mirrors the Auto-Expiry feature
  (migration 0049 / 2026-05-16):
  * New column `imported_podcast.default_track_type_id` (FK to
    `cc_track_types.id`) via migration 0050.
  * Python model + `download_episode()` get the optional kwarg.
  * PHP `PodcastService` reads/writes the column via raw SQL
    (Propel regen not yet pulled).
  * Frontend `podcast.phtml` renders the dropdown options from the
    `podcast.track_type_options` field that
    `PodcastService::getPodcastById` now embeds directly into the
    podcast JSON payload — `Application_Model_Tracktype::getTracktypes()`
    is queried server-side once per editor open, no extra REST
    round-trip and no fragile `<script>` tag inside server-rendered
    HTML that is later injected via jQuery's `.html()`.

### Fixed

- **Library context-menu "Publish..." item re-enabled.**  Was
  hard-disabled upstream as part of the
  [LibreTime issue #1320](https://github.com/libretime/libretime/issues/1320)
  podcast-feature lockdown (which targeted the
  SoundCloud-integration and the Celery/RabbitMQ paths — neither of
  which exist in RASTATIME).  Now restored as a normal entry next
  to "Delete" and "Edit..." in the file context menu.  The Library
  toolbar's "Publish" button already worked the same way; both
  paths bottom out in `AIRTIME.publish.openPublishDialog`.

- **Publish-to-Station-Podcast: every save threw HTTP 400 with no
  episode created.**  `Application_Service_PodcastEpisodeService::
  publish()` called `_buildEpisode($id, $url, $guid, date('r'))`
  without passing `$title` or `$description`, so both got the
  default `null` and PostgreSQL rejected the INSERT with
  SQLSTATE[23502] (`NULL-Wert in Spalte »episode_title« ... verletzt
  Not-Null-Constraint`).  Now reads `cc_files.track_title` (fallback
  to `cc_files.name`, last-resort `"Track <id>"`) for the title and
  `cc_files.description` (fallback to `""`) for the description and
  passes both into `_buildEpisode`.  Existing call sites for
  RSS-feed-imported episodes were already passing real values and
  are unaffected.

- **Edit Track form: silent save-everything-fails when no Track-Type
  is chosen.**  `FileDataHelper::sanitizeData()` ran
  `intval($data['track_type_id'])` on the POSTed value, which
  collapses the empty-string placeholder (`''` = "Select a Type" in
  the Edit-Track dropdown) to `0`.  But `0` is not in the dropdown's
  Multi-Options list (valid IDs start at 1), so Zend's `InArray`
  validator silently rejected the WHOLE form.  Result: the dialog
  closed as if "Save" had worked, but NO field (Expiry, Description,
  Genre, etc.) was actually persisted, for every track without a
  chosen Track-Type.  Discovered while debugging a report that the
  Expiry field disappeared after save — turned out to be a much
  bigger bug that just nobody noticed because most tracks carry a
  Track-Type.  `sanitizeData` now keeps empty/null as an empty string
  (matches the placeholder option), and the existing
  `StoredFile::setDbColMetadata` mapping converts that back to `NULL`
  at DB-write time, so the storage shape is unchanged.  Also added a
  `WARN`-level log of `Zend_Form::getMessages()` on validation
  failure in `editFileMdAction` so the next silent-validation bug
  leaves a breadcrumb in `legacy.log`.
- **Edit Track form: `expires_at` UPDATE was a no-op on PostgreSQL.**
  The raw-SQL UPDATE that writes the operator-entered Expiry date
  reused the same `:exp` named placeholder twice (once for the value,
  once for the `disabled` flag's comparison).  PostgreSQL's PDO with
  native prepared statements (`ATTR_EMULATE_PREPARES=false`, the
  default) rejects same-name double-bound placeholders, the
  prepare/execute silently failed, no DB row was updated, no
  exception bubbled up.  Split into two distinct placeholders
  (`:exp_set` / `:exp_cmp`) that get bound to the same value;
  semantically identical SQL, but PDO now accepts it.  Latent bug
  that would have surfaced once the Track-Type validation fix above
  let the save actually reach this code path.

- **Smart Block: adding a dynamic block to a show timed out with
  HTTP 500 and the show stayed empty.**
  `Block::getListOfFilesUnderLimit()`'s "repeat tracks until limit
  reached" loop had no safety against the case where no remaining
  track fits the time-left budget (overflow off, shortest track in
  pool > time-to-limit).  `addTrack()` silently no-ops, `totalTime`
  stops growing, the `while` predicate never flips, PHP spins
  forever, mod_fcgid eventually kills it on its pipe-read timeout
  (~40 s), and the caller gets HTTP 500 with zero diagnostics in
  `legacy.log` because no `Throwable` is ever raised.  The
  operator's report 2026-05-18 triggered it with a Smart Block on
  two ~30-min episodes, 4 h limit, repeat=on, overflow=off — two
  tracks at a time cannot fill the residual cleanly.  Bounded the
  loop two ways: (a) precompute the minimum track length in the
  pool and bail out as soon as `(blockTime - totalTime) < minLen`
  since no track can ever fit again; (b) a hard 1000-iteration
  spin-guard as paranoia fallback that emits a `WARN` if it ever
  trips.  Pre-existing upstream LibreTime bug; not a RASTATIME
  regression.
- **showbuilder/schedule-add: PHP `Error` (not just `Exception`)
  now surfaces in operator log.**
  `ShowbuilderController::scheduleAddAction` only caught `Exception`,
  so PHP 7+ `Error` instances (`TypeError`, undefined-method, etc.)
  bubbled up as opaque HTTP 500 with no log entry.  Now catches
  `Throwable` (covers both) and logs class name + file + line +
  full stack trace.  Also bumped the request-parameter
  `Logging::debug` to `Logging::info` and added a `Logging::info('
  success')` marker on the happy path so every schedule-add is
  greppable in `legacy.log` for future diagnostics.

- **Calendar — New/Edit Show: DJs / Hosts selected under "Who" were
  silently dropped on save.**  The "Schedule" form submit used
  `$(...).attr("checked")` to extract checkbox state for the hosts
  list, days-of-week list, and several rebroadcast / record / live-
  link toggles.  Since jQuery 1.6 `.attr("checked")` returns the
  static HTML attribute (i.e. only the initial state, typically
  undefined), not the runtime DOM property — so every user-toggled
  checkbox was treated as unchecked at submit time.  Switched all
  19 affected sites in `add-show.js` to `.prop("checked")` / `.prop
  ("checked", true|false)`.  Fixes the DJ-save bug and likely also
  several latent rebroadcast / record / linked-show toggle bugs that
  no one had reported yet.
- **Calendar — Schedule Tracks dialog now always opens on the
  "Tracks" tab.**  Upstream picked whichever Library tab the
  operator was on most recently (via `location.hash`), so a previous
  click on Playlists / Smart Blocks / Webstreams / Podcasts persisted
  into the dialog.  `highlightMediaTypeSelector` in `schedule.js`
  now explicitly sets `#tracks` on every dialog open.
- **Calendar — Edit Show (non-repeating): renaming silently dropped
  due to locale-dependent `strftime` time format.**  The Propel-
  generated `BaseCcShowDays::getDbStartTime()` defaults to format
  `'%X'` ("preferred time representation"), which is locale-
  dependent.  On a 12-hour-clock locale (en_US default) `'%X'`
  applied to a start_time of `00:00:00` returns the string
  `"12:00:00 AM"` instead of `"00:00:00"`.  Callers that did
  `explode(':', $row->getDbStartTime())` then read the hour as
  `"12"` instead of `"0"`, and
  `Application_Service_ShowService::getInstance()` looked up the
  cc_show_instances row at 12:00 local time (10:00 UTC) instead of
  00:00 local time (22:00 UTC of the previous day).  The lookup
  failed, `createNonRepeatingInstance` threw "Could not find show
  instance with start time: ...", and the entire transaction rolled
  back — including the just-written name update.  The operator saw
  the dialog close successfully, but on reopen the old name was
  back.  Fixed by overriding `getDbStartTime()` in the
  hand-written `CcShowDays` subclass to default to the unambiguous
  24-hour `'H:i:s'` format.  One-line fix that corrects all 29+
  call sites in the codebase without touching Propel-generated
  code (which a future schema regen would overwrite).

- **Calendar — "Edit Instance" dialog: show name stays read-only.**
  The show name lives on cc_show (one row per series), not on the
  per-instance cc_show_instances row, so a name change made from
  the "Edit Instance" dialog would silently rename every other
  instance of the series too — confusing because the operator only
  opened the dialog for one specific instance.  `AddShowWhat::
  makeReadonly()` now greys out `add_show_name` along with every
  other "What" field.  Operators who want to rename the whole
  series use the separate "Edit Show" menu entry (which routes
  through editShowAction / addUpdateShow / setCcShow and now
  works correctly thanks to the getDbStartTime fix above).
- **Podcasts: imported episodes showed "0 sec" in the Library.**
  The Library DataTable computes a track's displayed length as
  `cueout - cuein` (StoredFile.php SQL projection), not by reading
  `cc_files.length` directly.  The standard analyzer pipeline sets
  `cue_in=0` and `cue_out=length` at import time so the subtraction
  yields the real length.  `download_episode()` bypassed the
  analyzer and forgot to set them, so every podcast episode showed
  `0:00` in the Library (Calendar ShowContent, which reads `length`
  directly, was correct).  Now sets `cue_in=0` and
  `cue_out=length` at episode import.  Migration
  `0052_backfill_podcast_cuein_cueout` back-fills the same two
  columns on every existing podcast-referenced cc_files row with
  NULL cuein/cueout — limited to rows referenced by
  `podcast_episodes.file_id` so non-podcast files with deliberately
  empty cue points (e.g. webstreams) are not disturbed.

- **Podcasts: episodes whose download failed were stuck on the
  spinning "downloading" icon forever.**  When the PHP frontend's
  synchronous `/api/v2/podcast-episodes/{id}/download` call returned
  an error, `_download()` just `return`ed without touching the
  placeholder `podcast_episodes` row that `addPlaceholder()` had
  just inserted — so the row stayed with `file_id IS NULL`, and the
  UI's `_getImportedPodcastEpisodeArray()` reported `ingested=-1`
  (pending) indefinitely.  Removing the stuck placeholder on failure
  flips the UI back to "not imported" so the operator can simply
  click Download again.  Already-imported episodes (`file_id` set)
  are never touched.  Migration `0051_cleanup_stuck_podcast_episodes`
  also one-shot deletes any rows that accumulated BEFORE this fix
  went in, so the operator's library does not stay polluted with
  permanently-spinning ghosts (`DELETE FROM podcast_episodes
  WHERE file_id IS NULL`).

### Changed

- **Edit Show form — Record section help-icon text shortened** from
  the long "When enabled, the show's on-air output..." paragraph to
  "When enabled, the Show is recorded to the folder configured in
  Settings → Local Machine".

- **Record-per-Show: recorder now writes its FFmpeg stderr to a
  per-recording log.**  Previously the recorder's subprocess sent
  stderr to `DEVNULL`, so a mid-show crash (rc=3419392776 in a
  recent test) left no diagnosable trace — only the playout's own
  log saying "already exited".  Now each `start()` opens
  `C:\rastatime\logs\ffmpeg-recorder-show<id>-<YYYYMMDD-HHMMSS>.log`
  and writes the full FFmpeg command line as a header, then captures
  every stderr line for the lifetime of that recording.  On
  non-zero exit the playout log now also includes the last ~2 KB of
  stderr inline so the failure is visible without hunting for the
  log file.  Pattern lifted 1:1 from `FfmpegStreamer` and
  `FfmpegLineinCapture` so all three FFmpeg subprocess types share
  the same log-dir convention (`RASTATIME_LOG_DIR` env override).

### Fixed

- **Record-per-Show: long source-switch gaps (~16 s) still produced
  short recordings.**  The mid-show watchdog poll-interval was 5 s
  and respawned the recorder exactly once per detected death.  When
  the recorder respawn _also_ died within the early-death window
  (e.g. `/rastatime` returning 404 because the Line-In Capture
  Tascam-race was still failing during a master->scheduled switch),
  the outer 5 s poll meant another 5-7 s of lost audio before the
  next attempt.  Two tightenings:
  * Poll interval 5 s -> 2 s so the watchdog notices a death within
    a few seconds.
  * Inner retry loop on each respawn: up to 8 attempts with the same
    3 s early-death window and 1 s backoff as the initial-start
    retry, so up to ~32 s of source unavailability are bridged
    without falling back to the outer poll.  Sufficient for the
    longest observed source-switch gap (~16 s for scheduled<->master
    with Line-In Capture flake).

- **Record-per-Show: recording was truncated when the upstream source
  briefly dropped mid-show.**  When `/rastatime` had a transient
  source-loss (Webstream AAC decode error + mpv reconnect,
  scheduled→master switch, Icecast hiccup, FFmpeg-streamer restart),
  the recorder's `-reconnect_*` flags gave up after roughly 3 reconnect
  rounds (~10 s of tries) and FFmpeg exited cleanly with rc=0.  The
  resulting .mp3 ended at the moment the drop started — operators saw
  11-second files from 5-minute shows (193) or 2:34 from 5:00 (194).
  Replaced the one-shot retry thread with a full per-show lifecycle
  thread in `playout_scheduler._show_record_lifecycle`: phase 1 is the
  existing initial-start retry (Line-In warmup 404 window); phase 2 is
  a new mid-show watchdog that polls FFmpeg every 5 s and, on death,
  respawns it in MP3-**append-mode** so the new segment concatenates
  byte-by-byte onto the same .mp3 (MP3 is frame-based and has no
  container header when written with `-write_id3v2 0 -write_xing 0`,
  so no post-processing is needed — every player decodes the joined
  file end-to-end).  The watchdog retries unlimited until SHOW_RECORD_END
  per operator decision; a dauerhaft source-loss log-spams once per
  5 s but the recording resumes the moment Icecast is back.
- **FfmpegLineinCapture: sporadic immediate-death on first dshow open
  killed Line-In shows.**  Tascam USB-audio + Windows dshow occasionally
  fails the very first open with rc=0xCCCC1008 — a known
  kernel-driver-handle-release race.  Added an initial-spawn retry
  (max 3 attempts, 1 s backoff) inside `FfmpegLineinCapture.start()`
  so a single transient failure is recovered before the Line-In show
  starts.  Distinct from the existing post-start watchdog (which only
  kicks in once the capture has been healthy at least once).

- **Record-per-Show: Line-In recordings reliably produced no file
  because FFmpeg gave up after 3 initial-open 404s.**  FFmpeg's HTTP
  demuxer has a hard 3-attempt limit on `avformat_open_input` when
  the server returns an HTTP error; the `-reconnect_*` flags only
  apply AFTER a successful connection.  The Line-In source warmup
  (FfmpegLineinCapture spawn + dshow handshake + mpv attach + 3
  streamer spawns) takes ~1.5-2 s, during which `/rastatime` returns
  404 — the entire 3-retry window expires inside the warmup.  Added
  a Python-side retry thread in `playout_scheduler._on_show_record_start`
  that respawns the recorder if it dies within a 3-second
  early-death window, up to 8 attempts (~32 s total).  The thread
  aborts cleanly if a back-to-back follow-up show has taken over
  the recorder slot.  Required two small `FfmpegRecorder` API
  additions: `current_show_id` property (so the retry thread can
  tell "died" apart from "another show took over") and idempotent
  cleanup of stale state in `start()` when called after a previous
  attempt died asynchronously.  No effect on file / webstream shows
  — those connect on the first attempt and the retry loop returns
  immediately.

- **Record-per-Show: Line-In show recordings silently crashed mid-show.**
  When a Line-In show followed another show, the playout engine's
  source-switch tore down and respawned the three FFmpeg streamers
  from scratch, leaving the `/rastatime` Icecast mountpoint without a
  source for ~2 seconds.  The recorder's FFmpeg saw an EOF on the
  body stream and the default behaviour is to terminate (exit code
  3419392776 in the log).  The recording file ended up zero bytes /
  missing.  Added `-reconnect_at_eof 1` and
  `-reconnect_on_network_error 1` to the recorder command so it
  rides out short Icecast gaps the same way the source-side mpv
  engine already does (those flags were already on mpv's
  `stream_lavf_o` line but missing from the recorder).
- **Record-per-Show: recording typically ~500 ms short of show length.**
  At SHOW_RECORD_END the recorder was stopped synchronously, so the
  tail of the Icecast output that had already been pushed by the
  streamer but not yet consumed by the recorder was lost.  Added a
  1-second post-roll: the deferred stop checks `stop_if_recording
  (show_id)` so a back-to-back follow-up recording is never
  interrupted by the previous show's post-roll timer.

- **Record-per-Show: filename used UTC instead of local time.**  The
  scheduler hands `show_starts_at` to the recorder as a naive UTC
  datetime, and `build_output_path()` formatted it directly — a show
  scheduled at 13:00 local time (Europe/Berlin, CEST = UTC+2) ended
  up as `... 11-00 - <show>.mp3` on disk, off by the operator's UTC
  offset.  Re-attached UTC tzinfo and called `.astimezone()` to
  render in the system's local timezone.  DST-safe: a 13:00 show
  produces `13-00` in both summer (CEST = UTC+2) and winter
  (CET = UTC+1).
- **Dashboard On-Air light + source switches lagged ~3-4 s behind
  reality.**  The dashboard polled `Schedule/get-current-playlist`
  every 5 seconds, so a sub-second backend state change (Icecast
  mount_add when a show starts, mount_remove when it stops) only
  surfaced on the next poll.  Lowered the interval to 2 s; the
  request load on the local Apache is negligible (small JSON
  endpoint), worst-case lag drops from ~5 s to ~2 s.  A push-based
  SSE/WebSocket fix would be cleaner but is a much larger change.

- **Record-per-Show: recorder never started — recording folder
  endpoint shadowed by REST detail route.**  The new
  `LocalRecordingFolderView` was registered at
  `/api/v2/preferences/local-recording-folder`, but
  `router.register("preferences", PreferenceViewSet)` already claims
  the entire `/preferences/<pk>` subtree for its REST detail route.
  DRF treated the path as `pk="local-recording-folder"`, found no
  integer-pk match, and 404'd before the explicit `path()` was ever
  consulted.  The playout's `_fetch_recording_folder()` saw the 404,
  returned `None`, and the show-record handler logged
  "no recording folder configured" and skipped silently — even
  though `cc_pref.local_recording_folder` was populated.  Moved the
  endpoint out of the `preferences/` subtree to `/api/v2/recording-folder`
  (router.py) and updated the client URL in
  `playout_scheduler._fetch_recording_folder` to match.
- **Record-per-Show: file showed 0 bytes during a live recording.**
  FFmpeg buffered output in RAM and only flushed on graceful exit, so
  the operator had no way to monitor the recording mid-show and a
  crash would have lost everything.  Added `-flush_packets 1` to the
  output side of the recorder command so each packet is written to
  disk as it arrives.
- **Record-per-Show: first ~7 seconds of every show were missing.**
  The recorder reached the Icecast mountpoint a few hundred
  milliseconds before the streamer pushed its first packet; the
  resulting 404 triggered FFmpeg's reconnect loop, which then waited
  up to 5 s before retrying.  Lowered `-reconnect_delay_max` from 5 s
  to 1 s so the worst-case loss is roughly one reconnect attempt.

- **Record-per-Show: schedule builder read wrong JSON key.**  The
  Django `ShowInstance` model exposes the `record` DB column under
  the Python attribute name `record_enabled`, and
  `ModelSerializer(fields="__all__")` puts the Python attribute name
  in the JSON.  The schedule builder checked
  `show_instance.get("record")` which was always `None`, so
  `generate_show_record_events()` was never invoked even after the
  endpoint issue above is resolved.  Fixed by reading
  `show_instance.get("record_enabled")` in
  `libretime_playout.player.schedule.get_schedule`.
- **Calendar: recording-enabled shows lost their fill-bar + content
  icons.**  `full-calendar-functions.js` gated the per-show progress
  bar and the empty / partial-filled / overbooked icons on
  `event.record === 0` — a Linein-era assumption that a "recorded
  show" had no schedule.  Under RASTATIME's parallel record-tap
  semantic, the show still has a normal schedule, so both gates are
  dropped; recording shows now render identically to non-recording
  shows.

### Changed

- **Edit Show form: Record section laid out like Autoloading
  Playlist.**  The previous inline paragraph above the checkbox was
  replaced with an info-icon (`.show_record_help_icon`) that opens
  the same explanatory text on hover via qtip2 — same component
  pattern as the existing Add-Autoloading-Playlist help-icon.  The
  checkbox + label + icon now sit on a single `<dt>/<dd>` row inside
  a `<fieldset>/<dl>`, so spacing, alignment and visual weight match
  the other collapsible sections of the Edit Show form.

- **`cc_show_instances.record` flag semantic broadened.**
  Upstream LibreTime used the record flag to mean "this show IS a
  Liquidsoap line-in recording": the dashboard rendered "Recording
  From Line In", the calendar context menu hid Schedule Tracks /
  View / Clear / Cancel, the showbuilder refused all editing on
  recorded-show rows, and the "Record" checkbox locked itself once
  saved.  RASTATIME's Phase B Record-per-Show feature redefines
  the flag as "tap the on-air output to a parallel MP3 recorder"
  — the show is otherwise a normal scheduled show.  All the
  Linein-specific code paths that gated normal operation on
  isRecorded() were dropped: Dashboard.php no longer returns the
  show's own name as a recording placeholder when no schedule
  items exist; CalendarService.php's full menu (Schedule Tracks /
  View / Clear / Cancel) is always available; ShowBuilder.php no
  longer early-returns isAllowed() for si_record == 1 and no
  longer sets row['record'] = true; ScheduleController.php and
  ShowFormService.php no longer disable the checkbox post-save.
  The isRecorded() method itself is preserved (used by form
  pre-fill and the calendar rebroadcast-conflict check).  See
  architecture **Section 23.13**.

### Added

- **Record-per-Show (per-show on-air recording).**  Shows flagged as
  "Record this show" in the Edit Show form now produce a single MP3
  of the on-air output, written to
  `<recording-folder>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM> - <show-name>.mp3`.
  Implementation taps the first configured Icecast output mountpoint
  (e.g. `http://localhost:8000/rastatime`) with FFmpeg `-c copy` —
  1-2 % CPU cost, no re-encode, recording quality matches what
  listeners hear, source switches (file track / web stream /
  line-in / master) captured automatically.  New event types
  `SHOW_RECORD_START` / `SHOW_RECORD_END` decouple the recorder
  lifecycle from the per-source event chain.  Recording folder is
  configured under Settings -> Local Machine (new "Recording
  Folder" section below the Import Folder), exposed to the playout
  via new endpoint `GET /api/v2/preferences/local-recording-folder`.
  The old Line-In-only label "Record from Line In?" on the show
  form is renamed to plain "Record this show".  See architecture
  **Section 23.13** for the full plumbing, considered alternatives,
  and operator-visible failure modes.

- **Local Import Folder (drop-folder semantics) under
  Settings -> Local Machine.**  Operator configures a single
  absolute folder path on the RASTATIME host; every 5 minutes a
  TaskManager job (`LocalImportScanTask`) walks the folder, hands
  every audio file to the standard `CcFiles::createAndImport`
  pipeline (organize -> analyzer -> cc_files), and deletes the
  source after each attempt — successful OR failed.  A "Scan Now"
  button bypasses the 5-minute throttle for immediate verification
  after configuring a new folder.  Reuses existing infrastructure
  end-to-end: no new analyzer, no new storage code, no schema
  change.  Audio formats recognised: mp3, wav, m4a, flac, ogg, oga,
  aac, opus; non-audio files are left untouched (operator may have
  placed them intentionally).  The Settings -> Soundcard page is
  renamed in the navigation to Settings -> Local Machine to cover
  both the existing audio-device sections and the new Import Folder
  section; the controller action is unchanged so existing
  bookmarks/links survive.  See architecture **Section 23.12**.

- **Track Expiry + Podcast Auto-Expiry feature with a shared
  hourly pruner.**  Operators can now attach an expiry date to any
  file in the library through one of three input pipelines:
  (1) a custom ID3v2 TXXX frame named `Expiry` with an
  ISO-8601 date value (`Expiry: 2026-12-21`), read by the analyzer
  on manual uploads; (2) per-podcast auto-expiry: the Edit-Podcast
  form gains an "Auto-Expiry" checkbox and a "Days" field, and
  the Django `download_episode` view computes
  `expires_at = now() + days` on every episode imported from that
  podcast (per design decision B, this overrides any ID3 tag the
  publisher set — subscribers own retention); (3) manual edit on
  the Library's Edit Audio MD form, with a YYYY-MM-DD text field.
  An hourly `TrackExpiryTask` (TaskManager) flips
  `cc_files.disabled = true` on every row where
  `expires_at < NOW()`.  Disabled tracks stay visible in the
  Library and in already-built Smartblocks (so scheduled shows
  keep playing them) but are excluded from NEW Smartblock
  evaluations via a `disabled = false` clause on the criteria
  query.  Two new optional columns in the library DataTable
  ("Expiry Date" and "Disabled") let the operator sort and bulk-
  delete the expired set at their leisure.  Migration
  `0049_add_track_expiry_and_podcast_auto_expiry`.  See
  architecture **Section 23.11** for the full design and the
  rationale for precedence decision B and disable-vs-delete
  decision A.

- **Per-webstream static input-gain.**  New column
  `cc_webstream.input_gain_db` (default 0, range -20..+20 dB) lets
  operators compensate for chronically quiet or loud third-party
  webstream feeds without leaning on the upstream feed operator to
  re-normalise.  Applied by the FFmpeg streamer and the mpv local
  monitor as a single `-af volume=<dB>dB` audio filter for the
  lifetime of the webstream event, using the same mechanism as the
  existing file-track ReplayGain pipeline (Section 23.8).  The
  webstream edit dialog gains an "Input Gain (dB)" numeric field
  between Default-Length and Save; legacy webstreams without a value
  fall back to 0 = no change to behaviour.  Migration
  `0048_add_cc_webstream_input_gain_db`.  See architecture
  **Section 23.10** for the full plumbing and the engine-parameter
  generalisation (`replay_gain_db` -> `gain_db`).

- **Distinct `RASTATIME_VERSION` constant for the fork.**  Introduced in
  `application/configs/constants.php` (currently `0.5`, in lockstep with
  the ARCHITECTURE.md version-history).  Settings -> Status now displays
  "RASTATIME Version 0.5" in the top row instead of the upstream
  LibreTime release.  The upstream version (from `frontend/legacy/VERSION`)
  is still available as `Config::getConfig()['airtime_version']` for
  callers that need upstream-sync tracking, API-response compatibility,
  etc.

- **Service-restart UI on Settings -> Status (admin-only).**  Adds a per-
  service Restart button for each of the six RASTATIME NSSM services
  (ANALYZER, API, APACHE, ICECAST, PLAYOUT, WORKER) plus a "Restart All
  Services" button.  Each row carries a short "what this service does
  and when to restart it" hint so the operator does not need to leave
  the page to make the right call.  All requests are CSRF-protected,
  POST-only, and the service name is matched against a constant
  whitelist before reaching the shell; the page itself is ACL-gated to
  the Admin role via the existing `systemstatus` resource entry.
  The upper status table's six RASTATIME-service rows now display a
  pure-icon running-state cell (green check via the existing `.check`
  class on RUNNING, red cross via the new `.fail` class otherwise),
  matching the look of the Postgres / Database / RabbitMQ dependency
  rows.  The previous `sc query` / `sc start` recovery hints were
  removed from those cells; the Restart button in the lower table is
  now the canonical recovery path.

  Apache restarts (single or as part of restart-all) are scheduled
  through a self-deleting temp .bat file spawned via
  `wmic process call create`, NOT via `start /B`.  `start /B` leaves the
  child in the same console as the Apache worker that issued it; when
  Windows tears down Apache's job object during the restart, the child
  goes with it and Apache hangs in SERVICE_STOP_PENDING
  ("Wird beendet") with nothing left to fire `nssm start` afterwards.
  This was the cause of the first restart-all hang on 2026-05-16 (only
  recoverable via `taskkill /F /IM httpd.exe`).  WMI spawns the child
  outside Apache's job object, and the batch file includes a short
  ping-based pre-delay so the JSON response to the operator reaches
  the browser before nssm reaches into Apache.  Restart-all also
  reorders services so Apache is restarted LAST, after a 6s delay
  (other services get 2s).  The JS auto-reload waits 15s before
  refreshing the status page.

- **ReplayGain is now actually applied** to scheduled file tracks.  The
  precomputed dB offset (``cc_files.replay_gain`` + ``cc_pref.replay_gain_modifier``)
  has been summed onto ``FileEvent.replay_gain`` since the early
  schedule-builder was written, but neither the FFmpeg streamers nor
  the mpv local-monitor consumed the value — it ran into the void.
  Both engines now accept a ``replay_gain_db`` parameter and apply
  it as a single ``volume=<dB>dB`` audio filter (FFmpeg: ``-af
  volume=...`` between input and encoder; mpv: ``af`` property
  ``lavfi=[volume=...]`` reset on every ``play()`` so live sources
  don't inherit a previous track's gain).  ``PlayoutScheduler``
  threads the value through from ``_on_file_start`` and caches it
  on ``_current_replay_gain_db`` so the resume path (DJ-disconnect
  fallback, hot-reload restart, schedule refresh mid-track) keeps
  the right correction in place.  Live sources (linein, webstream,
  master/show) pass ``None`` and are not gain-modified.  5 new unit
  tests in ``backend/playout/tests/engine/test_ffmpeg_streamer_replay_gain.py``
  cover the filter-emission paths.
- **FFmpeg-based playability check at file import time.** The upstream
  `analyze_playability` step required Liquidsoap on PATH; since RASTATIME
  intentionally ships without Liquidsoap (ADR-002), the check was a silent
  no-op on this platform and broken or partially-corrupted audio files were
  only surfaced at actual playout time (mid-show "Header missing" log
  spam, briefly muted last frames).  The new check runs
  `ffmpeg -v error -i <file> -f null -` against every imported file:
  - exit 0 + empty stderr → clean (no log)
  - exit 0 + decoder warnings → soft-warn (logged at WARNING; import
    allowed; typical "trailing-frame Header missing" pattern from
    poorly-encoded MP3s)
  - exit non-zero → hard reject via `UnplayableFileError` (existing
    upstream behaviour, importer skips the file)
- **Re-scan tool for the existing library**:
  `infra/scripts/maintenance/rescan-playability.py`.  Walks every
  ``cc_files`` row, applies the same FFmpeg-based check, and reports
  hard failures / soft warnings / missing-on-disk entries.  Run via the
  project venv's Python; reads storage root and DB creds from
  ``libretime.conf``.  Smoke-test on a 10-row slice surfaced 4 pre-
  existing soft-warn files plus one DB-row-without-file (id=1) in the
  current library.

- **Per-DJ source authentication against the LibreTime database** (Phase B.4
  #2).  Replaces the previous "single shared password per mount" model with
  Icecast 2.4's `stream_auth` URL-auth callback (Apache → light PHP at
  `public/icecast-source-auth.php`, no Zend bootstrap).  The PHP validates
  the source against `cc_pref` (master DJ) or the active show's
  `cc_subjs ∪ cc_show_hosts` set with md5 password comparison (show DJs,
  Legacy LibreTime hash format).  Operator-override fallback credentials
  (`source` / `master-secret` / `show-secret`) remain valid as a DB-down
  escape hatch.  Strict mode (Variant A): no active show → /show is
  rejected, no DJ may pre-connect.
- **`GET /source-state` endpoint** on the playout listener (`:8770`).
  Returns JSON `{master_connected, show_connected, current_state}` with a
  process-internal-state read; consumed by the legacy dashboard's "On Air"
  indicator instead of stale `cc_pref.{master_dj,live_dj}_switch` columns.
- **Reconciliation watchdog** in `libretime_playout.source_switcher`.  A
  daemon thread polls Icecast's `/admin/listmounts` every 10 s and syncs
  the `SourceSwitcher` state with whatever Icecast actually reports — auto-
  heals stuck `master_connected=True` / `show_connected=True` states caused
  by missed `mount_remove` notifications.  Worst-case stuck-state
  duration: ~10 s.
- **Direct-to-`:8770` source-event wiring** in `icecast.xml`.  Mount-level
  `mount_add` and `mount_remove` URL options now point straight at the
  playout's source-event listener, bypassing PHP.  PHP's async
  `popen('start /B …')` + curl path turned out to be unreliable on
  Windows fcgid — the curl child was reported as spawned (`popen=ok`) but
  did not consistently reach `:8770`.  Icecast 2.4 itself does proper
  outbound HTTP for these URLs, which we trust as the fast path; the
  reconciliation watchdog above is the slow safety net.
- **Friendly-name fallback for unstable USB audio endpoint GUIDs**
  (Phase B.4 #4).  Empirically, Windows can reassign the WASAPI endpoint
  GUID of a USB audio device after reboot / driver update / port re-
  enumeration — observed with Jabra USB headsets.  Both `rastatime_linein`
  and `rastatime_soundcard_settings` now carry a `device_name`-style
  column alongside the `device_id` stable-ID.  The shared resolver
  `WindowsAudioDeviceManager.find_device_by_id_or_name()` tries the saved
  GUID first and falls back to a case-insensitive friendly-name match,
  logging a WARNING that prompts the operator to re-save the picker
  once.  Migrations: `linein/0004_linein_device_name`,
  `soundcard/0002_add_output_device_names`.

### Changed

- **Playout engine gain parameter generalised from `replay_gain_db`
  to `gain_db`.**  The mechanism (single FFmpeg `volume` filter
  before the encoder, or mpv `af` property `lavfi=[volume=...]` for
  the local monitor) is unchanged, but the parameter now carries
  whatever per-event dB value applies for the current event type:
  precomputed ReplayGain sum for file events,
  `cc_webstream.input_gain_db` for webstream events, `None` for
  live sources (Master/Show/Linein).  The scheduler picks the
  right source value per event and passes the result.  Affected
  symbols: `PlayoutEngine.play()`, `FfmpegStreamer.start()`,
  `MpvPlayoutEngine.play()`, `VlcPlayoutEngine.play()`,
  `PlayoutScheduler._start_streamers()`, and the cached
  `PlayoutScheduler._current_replay_gain_db` field (renamed to
  `_current_gain_db`).  Test file
  `test_ffmpeg_streamer_replay_gain.py` renamed to
  `test_ffmpeg_streamer_gain.py` with the same five assertions
  updated to the new keyword; the tests do not depend on which
  feature the gain originated from.

- **`Preference::GetSourceStatus()` / `GetSourceSwitchStatus()` (legacy
  frontend)** now fetch live state from the playout's `/source-state`
  endpoint with a per-request static cache and a 500 ms timeout, falling
  back to `off` on playout unreachability.  Previously these read from
  `cc_pref.{master_dj,live_dj}` and `cc_pref.{master_dj,live_dj}_switch`
  columns that nobody writes anymore since the icecast-hook refactor,
  resulting in a permanently-dark "On Air" indicator.

### Fixed

- **Windows-service health probe was locale-dependent.**
  `check_windows_service()` ran `sc query <name>` and matched the literal
  string "RUNNING" in the output to decide whether a service was up.
  On any non-English Windows install (e.g. German "WIRD AUSGEFÜHRT")
  the match silently failed and the Settings -> Status table rendered
  a red-cross indicator for healthy services.  Two text-parsing
  iterations were tried (anchor on the literal label "STATE :",
  then parse by value-line position) and both regressed in subtle
  locale-specific ways because sc.exe localises labels, separators,
  and header lines independently.  Final fix switches the probe to
  PowerShell `Get-Service`, whose `.Status` property is the .NET
  ServiceControllerStatus enum --- its member names ("Running",
  "Stopped", "Paused", ...) are language-invariant regardless of OS
  display language.  Two further snags surfaced during deployment:
  (a) PowerShell on Windows defaults to UTF-16 LE output with a BOM,
  which PHP's exec() reads as NUL-interleaved bytes that never compare
  equal to the ASCII string `'Running'`; fixed by forcing
  `[Console]::OutputEncoding = [System.Text.Encoding]::UTF8` in the
  PowerShell command line.  (b) The Apache/NSSM service worker can run
  with a stripped-down PATH that does not contain
  `C:\Windows\System32\WindowsPowerShell\v1.0\` (NSSM service-account
  environment is not the same as the interactive user shell --- nssm.exe
  itself happened to be on PATH which masked this issue); fixed by
  resolving an absolute path via `getenv('SystemRoot')` with explicit
  fallbacks.  Results are static-cached for the lifetime of the request
  and pre-warmed with a single batched PowerShell call so the
  Settings -> Status page pays one process-start cost (~500ms) instead
  of six.  Affects all six RASTATIME NSSM service rows.

- **Settings -> Status icons (.check / .fail) were invisible because
  the empty status TD collapsed below the background image's height.**
  Added explicit `min-height: 24px; min-width: 24px` to
  `.solution.check, .solution.fail` in `config-check.css` so the cell
  is always tall enough to render the 16-pixel accept/delete glyph.
  Latent upstream issue that became visible the moment we added the
  six RASTATIME-service icon rows.

- **Playlist row preview silently no-op'd from the Library context menu.**
  Two compounding bugs:
  1. `Application_Model_StoredFile::searchFiles()` had a copy-paste typo —
     the per-row recompute block used `$r` (undefined) instead of `$row`
     (the loop's reference variable), so `Application_Model_Playlist::getLength()`
     and the Smart-Block `bl_type` flag never made it into the
     DataTables response.
  2. The icon-click and context-menu "Play" callbacks in `library.js`
     guarded the playlist branch with `data.length !== "0.0"`.  Combined
     with the typo above, every legacy playlist whose `cc_playlist.length`
     DB column was `00:00:00` (most of them) formatted to the literal
     string `"0.0"` and silently failed the guard.
  Both addressed: `$r → $row` rename, plus the strict-equality length
  check dropped from both JS callbacks (an empty player popup is better
  UX than a click that does nothing).
- **Dashboard header showed bare "," for active Line-In schedule rows.**
  `Schedule::getPreviousCurrentNextMedia()` only inspected `cc_schedule.file_id`
  and `cc_schedule.stream_id`, so Line-In rows (which carry their reference
  in `cc_schedule.linein_id`) fell into the "unknown type" branch with an
  empty `name`.  Dashboard JS then printed `name + ","` giving the
  observed comma-only display.  Added a raw-SQL bridge
  `_fetchLineinForScheduleId()` (Propel's CcSchedule base class isn't
  aware of `linein_id`; the legacy schema.xml was extended but the
  generated classes were never regenerated) and use it in the previous /
  current / next branches to populate `name` with the operator-given
  Line-In label (e.g. `"Jabra-Mikro"`) and `type='linein'`.
- **Library "Delete" button silently no-op on Line-In rows.**  The dashboard's
  "Delete" button and the row-level context menu's "Delete" entry both
  forwarded `{type: 'linein', id: ...}` to `library/delete`, but
  `LibraryController::deleteAction()` only handled `audioclip` / `playlist` /
  `block` / `stream` types.  Line-In items fell through the type-dispatch
  with no DELETE call and no error, leaving the row in the table.  Added a
  dedicated branch that calls `DELETE /api/v2/audio/linein/<pk>` on the
  Django API and surfaces non-2xx responses as a "Could not delete some
  Line-In sources" message.
- **"Stuck `master_connected=True`" state** that left the playout pointing
  FFmpeg streamers at an empty `/main` mount after a brief BUTT connection
  to `/main` was followed by a disconnect that Icecast 2.4 occasionally
  failed to surface via `mount_remove`.  Output mounts then carried
  silence even though the scheduler thought everything was healthy.
  Addressed by the reconciliation watchdog described above.
- **Per-DJ accountability on `/show` source connections**.  Pre-refactor,
  any client knowing the shared static `<password>show-secret>` could
  push to `/show` as any username with no DB check.  Now the URL-auth
  layer rejects sources whose user is not a configured host of the
  currently-running show (or the show's custom auth user, when the show
  has `live_stream_using_custom_auth`).

- **Settings -> General -> "Default Language" silently flipped the
  operator's UI language back to whatever the global default happens
  to be, on every save that did not touch the language dropdown.**
  The form pre-filled the language dropdown with `GetDefaultLocale()`
  (the global cc_pref.locale row, used as the seed value for new
  users).  Combined with the three-source-sync save handler
  introduced earlier on this date, any save where the operator
  changed an unrelated field (e.g. uploading a favicon) round-tripped
  the global default through `SetUserLocale()` and the
  `airtime_locale` cookie, overwriting the operator's own per-user
  language preference.  Fix: pre-fill the dropdown with
  `GetLocale()` (the operator's effective locale) so an untouched
  dropdown is a no-op on save.  Non-logged-in users still see the
  global default because `GetLocale()` falls back to it when no
  session user is set.

- **Settings -> General -> "Default Language" never visibly took effect**
  for the operator who flipped it.  Three issues compounded, all
  uncovered the moment the new `.po -> .mo` pipeline produced
  real translations to bind against:

  1. `PreferenceController::indexAction()` only wrote `cc_pref.locale`
     (the global default for new users).  RASTATIME has three Locale
     source surfaces and `GetLocale()` for a logged-in user prefers
     the per-user `cc_pref.user_locale` row, which the form save
     never updated.  The `airtime_locale` cookie additionally out-
     prioritises both in the pre-login and Edit-User paths and was
     also not refreshed.  Fix: the save now writes `SetDefaultLocale`,
     `SetUserLocale`, the cookie, and re-runs
     `configureLocalization()` inline so the "Preferences updated"
     confirmation and the re-rendered form labels are already in the
     newly selected language.

  2. `Application_Model_Locale::configureLocalization($locale = null)`
     contained a use-after-null bug: when called without an argument
     (the `PageLayoutInitPlugin` hot path on every request), it built
     `$lang` from `Preference::GetLocale()` correctly but then ran
     `putenv("LANGUAGE={$locale}")` with `$locale` still null,
     silently emptying the LANGUAGE env var that drives gettext's
     `.mo` lookup.  gettext then fell back to whatever LC_MESSAGES
     the Apache/fcgid worker carried from a previous request, which
     on a recycled worker pinned the UI to the first locale ever
     bound in that process ("sticky-stale German even after
     switching to English").  Fix: resolve `$locale` before the
     `putenv` call.  Also added a multi-format `setlocale` retry
     (`en_US.UTF-8` -> `en_US` -> `en-US`) for Windows hosts that
     reject POSIX locale names, and switched `bindtextdomain` to an
     absolute path so CWD churn under Apache/fcgid cannot
     misdirect the lookup.

  3. `application/configs/navigation.php` is loaded at Bootstrap
     time, before `configureLocalization()` runs.  It was calling
     `_('Calendar')`, `_('Settings')`, etc. directly while building
     the Zend_Navigation container, which translated against the
     half-set worker locale state and stored the translated text in
     the container.  `views/scripts/menu.phtml` then ran
     `_($page->getLabel())` at render time, but the label was
     already in the target language (e.g. "Kalender") and gettext
     msgid keys are always English, so the second pass was a no-op
     fallback.  Symptom: top-nav labels like "Calendar" / "Kalender"
     never changed when the operator switched language, while
     correctly-bound strings inside view scripts (e.g. "Smart Block"
     in `layout.phtml`) did switch.  Fix: navigation.php now stores
     plain English source strings; the .po extraction tools still
     pick up these msgids from the many other .phtml files that
     reference them.  Header comment in `navigation.php` updated to
     match the actual design.

### Added

- **Service restart controls on Settings -> Status (admin-only).**
  A new "Service Management" block underneath the existing status table
  exposes one "Restart" button per RASTATIME Windows service
  (ANALYZER, API, APACHE, ICECAST, PLAYOUT, WORKER) plus a
  "Restart All Services" button.  Each row carries a short description
  of what the service does and a one-line "when to restart" hint so
  the operator does not have to memorise which service owns which
  function.  Backend: `SystemstatusController::restartServiceAction`
  and `restartAllAction` shell out to `nssm restart <name>` after a
  POST + CSRF + whitelist check (only the six service names above
  are accepted; anything else is rejected before reaching exec).
  Apache restarts run detached (`start /B "" nssm restart ...`)
  because the Apache worker hosting the request would otherwise be
  killed mid-response; the UI shows a warning and auto-reloads after
  a 12-second delay.  ACL inherits from the existing `systemstatus`
  resource which is already restricted to role `A` (Admin) and
  above.  Also: the status table was extended to display health for
  the analyzer, icecast, and apache services that were previously
  not covered by `checkExternalServices()`.

- **Custom station favicon upload in Settings -> General.**  Operators can
  now upload a `.png`, `.jpg`, `.gif`, or `.ico` (<= 200 KB) and it
  replaces the bundled `public/favicon.ico` for every page in the
  legacy frontend (dashboard, library, login, radio page, etc.).
  Storage follows the same pattern as the existing station-logo upload:
  base64 blob in `cc_pref.station_favicon` plus a separate
  `cc_pref.station_favicon_mime` row.  Render path emits a `data:` URI
  in the `<link rel="icon">` tag, so no writes to `public/` happen at
  request time.  `PageLayoutInitPlugin` and `LoginController` both
  query `Preference::GetStationFaviconHref()` and fall back to the
  static `favicon.ico` when no custom upload exists.  Live preview
  on the form mirrors the station-logo upload, and a Remove button
  clears both cc_pref rows.

- **Operator-facing localisation guide** at
  `frontend/legacy/locale/README.md`.  Step-by-step instructions for
  editing a single translation, ratifying fuzzy entries, adding a new
  language (Locale.php + locale.gen + datatables-i18n + plupload-i18n
  + build script), and a short troubleshooting list for "string
  stubbornly in the wrong language".  Architecture **Section 23.9**
  links to it as the lower-abstraction operator reference.

- **Windows-native `.po → .mo` build pipeline for the legacy frontend
  locales.**  `infra/scripts/maintenance/build-locales.ps1` compiles
  every active language's `libretime.po` into a binary `libretime.mo`
  using mlocati's standalone `gettext-iconv-windows` distribution (no
  MSYS2 / Cygwin / WSL).  Until now, RASTATIME shipped the upstream
  `.po` source files but never the compiled `.mo` artefacts the PHP
  gettext extension actually reads — every language selection on
  Settings → General silently fell back to the English source string.
  See architecture **Section 23.9** for the toolchain choice and the
  rationale against MSYS2 / Chocolatey / pre-compile-at-CI.

### Changed

- **Filled all 234 previously-empty `msgstr` entries in `de_DE/libretime.po`**
  (Phase G).  225 strings went through a user-reviewed translation pass via
  `C:\Temp\rastatime-de-DE-translations-review.md` (HIGH/MEDIUM/LOW
  confidence buckets); 9 additional multi-line `msgid` blocks that the
  single-line extractor had missed (UsabilityHints linked-show banner,
  three embeddable-widget pre-flight checklists, the
  "cannot schedule outside a show" hint, the third-party-API description,
  and three password-reset email templates) were translated with
  best-effort and flagged for follow-up review.  `de_DE.mo` now contains
  985 translated entries; `msgfmt --check-format --check-domain` builds
  it without warnings.

- **Ratified three fuzzy translations in `fr_FR/libretime.po`.**
  Upstream had marked them `#, fuzzy` (translator-suggested but
  unconfirmed) so `msgfmt` excluded them from the compiled `.mo` and
  the strings rendered in English.  All three (`"Retreiving data from
  the server..."`, `"Select Track Type"`, `"Select track type"`) had
  accurate French translations already; we removed the fuzzy flag so
  they are now active.

- **Reduced the legacy frontend's language dropdown from 22 to 4
  maintained locales** (`en_US`, `de_DE`, `fr_FR`, `es_ES`).  The other
  18 entries were inherited Transifex / Weblate translations of varying
  staleness with no RASTATIME support pathway.  `Locale.php $locales`
  array trimmed, `locale.gen` updated, and the 18 unused
  `locale/<LANG>/` directories plus the matching
  `public/js/datatables/i18n/<LANG>.txt` and
  `public/js/plupload/i18n/<LANG>.js` files removed via the one-shot
  delete script `C:\Temp\delete-scripts\rastatime-delete-unused-locales.ps1`.
  Re-adding a language requires synchronised edits documented in
  `Locale.php`.

### Removed

- **Phantom "Feature Previews" setting on Settings → General.**  The radio-
  button pair stored a value to `cc_pref.feature_preview_mode` but the
  getter `Application_Model_Preference::GetFeaturePreviewMode()` was called
  in exactly one place — the form rebuilding its own current value on
  re-render — and the setter only by the form's save handler.  No feature
  anywhere in RASTATIME (or upstream) ever gated on the value, so toggling
  the radio had no observable effect.  Removed: form element +
  `preferences_general.phtml` render line + `PreferenceController` save
  line + `Preference::{Get,Set}FeaturePreviewMode` accessors.  The
  `cc_pref` row with `keystr = 'feature_preview_mode'` is left in place
  for legacy data preservation; nothing reads it now.

- **"Preview (coming in Phase B)" placeholder on Line-In Library rows.**
  Earlier the context menu installed a permanently-disabled "Preview"
  entry to signal a planned feature.  Product decision: don't offer
  Preview for Line-In at all.  A meaningful preview would require a
  per-row Preview-on-Demand FFmpeg capture-to-Icecast pipeline (start
  on right-click, stop on popup-close); the cost / benefit ratio
  doesn't justify it.  The menu entry is now ``unset`` for `linein`
  rows so operators see Edit + Delete only.

- **Phantom "Auto Switch On" / "Auto Switch Off" UI on Settings → Streams →
  Live Broadcasting.**  Both checkboxes saved a value to `cc_pref` but the
  only code path that consumed those values was
  `ApiController::updateSourceStatusAction()`, which dispatched RabbitMQ
  messages to the Liquidsoap-based Pypo playout — both removed in ADR-002.
  The replacement `libretime_playout.source_switcher.SourceSwitcher`
  performs Master > Show > Scheduled priority transitions
  unconditionally, so the operator-controllable gate the upstream
  checkboxes used to provide no longer has a dispatch target.
  Removed: form fields, view template fragments, qtip help popovers,
  `Application_Model_Preference::{Set,Get}{AutoTransition,AutoSwitch}` helpers,
  the `PreferenceController::liveStreamAction` save lines for them.
  Reduced `ApiController::updateSourceStatusAction()` to a no-op stub
  (kept for v1 API client backwards compatibility).  `cc_pref` rows
  with `keystr = 'auto_transition' / 'auto_switch'` are left in place
  for legacy data preservation; nothing reads them now.

- **FFmpeg-Streamer listener-auth via PHP** (`listener_add` URL option) on
  `/main` and `/show` — Icecast 2.4 was rejecting ~50 % of the playout's
  parallel listener-add bursts under load with HTTP 400 even when the
  Apache-side PHP responded 200.  Since `/main` and `/show` are
  `<hidden>1</hidden>` + `<public>0</public>` and Windows-firewall-bound
  to 127.0.0.1, the only realistic listeners are the playout's own mpv +
  FFmpeg streamers; static-password source-auth and `stream_auth` cover
  the authentication need without `listener_add`.

- **FFmpeg-based Icecast streaming.** Replaces VLC's broken sout/shout chain
  on Windows with a per-mount FFmpeg subprocess that reads the same audio
  file VLC plays locally and pushes it to Icecast via the built-in
  `icecast://` protocol. Stable across MP3, Ogg Vorbis, Opus, and AAC.
- **Multi-stream output.** Up to three simultaneous Icecast streams with
  independent codec, bitrate, sample rate, and mountpoint per stream
  (Settings → Streams).
- **Opus codec support** in stream outputs. Frontend dropdown, Backend
  encoder pipeline, and a sample-rate guard that forces 48 kHz when Opus is
  selected (libopus does not accept 44.1 kHz).
- **Sample-rate selector** (44.1 / 48 kHz) per stream output. The Frontend
  greys out 44.1 kHz when the codec is Opus; the Backend additionally
  clamps invalid values with a warning so misconfigured sources never
  reach Icecast.
- **Stream-config hot reload.** Stream-output settings are re-read from
  `cc_pref` on every schedule poll (≤120 s). When a track is playing, the
  new streamers re-attach mid-track at the correct seek position — no
  service restart required.
- **NSSM install / remove scripts** for `RASTATIME-API`, `RASTATIME-WORKER`,
  `RASTATIME-PLAYOUT`, and `RASTATIME-ICECAST` under `infra/nssm/`. All
  services run unattended at boot, with auto-restart, log rotation, and
  log files under `C:\rastatime\logs\`.
- **VLC playout engine (libVLC / `python-vlc`)** as the local-playback
  layer. Catch-up logic re-attaches to in-progress tracks across service
  restarts so a crash mid-show does not silence the air signal.
- **Per-mountpoint FFmpeg stderr logs** (`C:\rastatime\logs\ffmpeg-<mount>.log`)
  capture connection failures and encoder warnings that would otherwise
  vanish into a closed pipe.
- **Legacy v1 API notify** for the dashboard "On Air" indicator. The
  scheduler hits `/api/notify-media-item-start-play` on each track start
  so the red light flips on without depending on Liquidsoap.
- **GitHub Actions CI** (`python.yml`, `php.yml`). Ruff lint and format
  checks are hard-fails for `backend/`; per-package pytest jobs run for
  `analyzer`, `api-client`, `playout`, and `shared`. PHP CI runs
  `composer install` and `php -l` over `frontend/legacy/application/`.
- **Line-In sources** as a first-class equivalent to webstreams: multiple
  local hardware inputs that can be scheduled like any other source.
- **Soundcard settings** page (Settings → Soundcard) for explicit local
  input/output device mapping.
- **German UI translation** alongside the English default.

### Changed

- **Playout engine: Liquidsoap → libVLC → mpv (libmpv).** Liquidsoap is no
  longer required on Windows. All scheduling, queue management, and
  source switching go through the engine-agnostic `PlayoutScheduler`
  (renamed from `VlcScheduler` after the libVLC → mpv migration of
  May 2026) which talks to the `PlayoutEngine` interface — currently
  satisfied by the mpv-backed implementation in
  `libretime_playout.engine.mpv_engine`.
- **Worker: Celery → plain Python task runner.** Removes the RabbitMQ /
  AMQP broker hard-dependency from the worker process.
- **WSGI server: Gunicorn → Waitress** on port 8765, native to Windows.
- **Service manager: systemd → NSSM.** All four services use NSSM with
  identical install / remove / status scripts.
- **Audio output: ALSA / PortAudio / PulseAudio → WASAPI** via libVLC.
- **Filesystem layout.** Linux paths (`/etc`, `/srv`, `/var/log`) replaced
  with Windows paths (`C:\rastatime\config`, `C:\rastatime\media`,
  `C:\rastatime\logs`) repo-wide.
- **Default UI port (operator-facing):** Apache on port 80 (frontend),
  RASTATIME-API on port 8765 (no longer 8000), Icecast on port 8000.

### Removed

- **Liquidsoap dependency.** No `*.liq` template is generated or evaluated
  at runtime; the bundled fixtures remain only as upstream-snapshot
  references for diff'ing with LibreTime.
- **Linux-only installers / packaging** — no `.deb`, no systemd unit
  files, no `apt`-based bootstrapper.

### Notes for upgraders from LibreTime

- RASTATIME is a **functional fork**, not a drop-in replacement. The
  Postgres schema is compatible (LibreTime media libraries can be
  imported), but the playout / streaming subsystems are rewritten from
  scratch. Do not point a running LibreTime install at RASTATIME services.
- Legacy `cc_pref` keys (`stream_output_1..3`) are reused as the source of
  truth for stream-output settings. The Liquidsoap-era keys
  (`use_stream_output_*`, `output_sound_device`) are still read for
  backwards compatibility but are no longer the operative source for
  Icecast egress.

---

<!--
Future releases will go below this line, with the most recent at the top.
Each entry should follow the Keep-a-Changelog grouping:

  ### Added       — new features
  ### Changed     — changes to existing functionality
  ### Deprecated  — soon-to-be removed features
  ### Removed     — features removed in this release
  ### Fixed       — bug fixes
  ### Security    — vulnerability fixes (highlight in release notes!)
-->

[Unreleased]: https://github.com/vibesbuilder/RASTATIME/compare/v1.22.0...HEAD
[1.22.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.21.0...v1.22.0
[1.21.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.20.0...v1.21.0
[1.20.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.19.0...v1.20.0
[1.19.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.18.0...v1.19.0
[1.18.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.17.1...v1.18.0
[1.17.1]: https://github.com/vibesbuilder/RASTATIME/compare/v1.17.0...v1.17.1
[1.17.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.16.1...v1.17.0
[1.16.1]: https://github.com/vibesbuilder/RASTATIME/compare/v1.16.0...v1.16.1
[1.16.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.15.0...v1.16.0
[1.15.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.14.0...v1.15.0
[1.14.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.13.0...v1.14.0
[1.13.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.12.0...v1.13.0
[1.12.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.11.0...v1.12.0
[1.11.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.10.0...v1.11.0
[1.10.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.9.0...v1.10.0
[1.9.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.8.0...v1.9.0
[1.8.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.7.1...v1.8.0
[1.7.1]: https://github.com/vibesbuilder/RASTATIME/compare/v1.7.0...v1.7.1
[1.7.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.6.0...v1.7.0
[1.6.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.5.0...v1.6.0
[1.5.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.4.0...v1.5.0
[1.4.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/vibesbuilder/RASTATIME/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/vibesbuilder/RASTATIME/releases/tag/v1.0.0
