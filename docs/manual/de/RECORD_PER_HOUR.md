# 24/7-Aufnahme (Record-per-Hour)

> **Wo Sie sich im Handbuch befinden.** Dies ist die
> stationsweite **24/7-Aufnahme**, konfiguriert unter
> [Einstellungen → Lokale Maschine](./LOCAL_MACHINE.md). Sie
> ist die Dauerlauf-Ergänzung zur sendungsbezogenen
> [Aufnahme pro Sendung](./RECORD_PER_SHOW.md).

Die **24/7-Aufnahme** zeichnet rund um die Uhr alles auf, was
auf Sendung geht — unabhängig von Sendungen — und teilt es in
**eine Datei pro Uhr-Stunde** - oder, seit 2026-12-17, in Stücke von
30, 15 oder 10 Minuten (**Split every**, §3.1). Sie erfasst die Lücken, die die
Aufnahme pro Sendung verpasst (Auto-DJ-Füller, Stille zwischen
Sendungen, ungeplante Inhalte, Notfälle) und ist damit das
richtige Werkzeug für **Compliance-Archive, Nachhören/Catchup
und Notfall-Backup**.

Wie der Sendungs-Recorder ist sie ein paralleler
**Output-Abgriff** am internen Liquidsoap-Bus: Sie ändert
nichts an Planung oder Wiedergabe — sie hört das On-Air-Signal
mit und schreibt es auf die Platte.

---

## 1. 24/7-Aufnahme vs. Aufnahme pro Sendung

Die beiden Recorder sind unabhängig und können gleichzeitig
laufen — in **getrennte Ordner**.

| | Aufnahme pro Sendung | 24/7-Aufnahme |
|---|---|---|
| **Umfang** | Eine Datei je als „Aufnahme" markierter Sendung | Eine Datei pro Uhr-Stunde (oder je 30 / 15 / 10 Minuten), immer an |
| **Erfasst** | Nur während eine aufgenommene Sendung läuft | Alles, 24/7 (inkl. Lücken, Füller, Notfälle) |
| **Konfiguriert** | Pro Sendung (Kalender) | Einmalig (Einstellungen → Lokale Maschine) |
| **Dateiname** | `<YYYY-MM-DD HH-MM-SS> - <Sendung>.<ext>` als Vorgabe, einstellbar (seit 2026-12-17) | `<YYYY-MM-DD HH-MM>.<ext>` (Beginn des Stücks; `HH-00` bei vollen Stunden) |
| **Qualität** | Fix 320 kbps MP3 | Format + Bitrate wählbar (Default 192 kbps MP3) |
| **Cue-Sidecars** | Nein | Ja (`.cues.json` pro Datei) |

> **Warum zwei Recorder?** Die Sendungs-Aufnahme liefert eine
> saubere, mit Sendungstitel benannte Datei für die Sendungen,
> die Ihnen wichtig sind. Die 24/7-Aufnahme liefert ein
> lückenloses Archiv der gesamten Ausstrahlung für Compliance
> und Catchup. Viele Stationen betreiben beides.

---

## 2. Wie es funktioniert

Ein zweiter Liquidsoap-`output.file`-Block greift denselben
internen Audio-Bus ab, der auch die öffentlichen Icecast-
Outputs speist, und rotiert an jeder Grenze der gewählten Länge
in eine neue Datei (jede volle Stunde oder alle 30 / 15 / 10
Minuten nach der Uhr):

```liquidsoap
output.file(
  id="recording_hourly",
  reopen_when=rec247_reopen,   # wahr, wenn ein neues Stück beginnt
  fallible=true,
  %ffmpeg(format="mp3", %audio(codec="libmp3lame", b="192k")),
  {rec247_path()},             # <Ordner>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM>.mp3
  bus,
)
```

Der Block wird **nur in das laufende Liquidsoap-Skript
gerendert, wenn Sie die Funktion aktivieren**; andernfalls ist
er ein No-Op-Kommentar und der Live-Stream bleibt unberührt.

> **Von Liquidsoap geschrieben.** Wie die Sendungs-Aufnahme
> wird die 24/7-Aufnahme von Liquidsoaps `output.file` am
> internen Bus erbracht (Liquidsoap ist seit dem 2026-09-10 die
> einzige Playout-Engine).

---

## 3. 24/7-Aufnahme aktivieren

**Einstellungen → Lokale Maschine → „24/7 Recording Folder"**
(der Abschnitt direkt über „Show Recording Folder"):

| Feld | Bedeutung |
|---|---|
| **Enable** | Hauptschalter. Bei „an" ist ein Ordner erforderlich. |
| **Folder path** | Absoluter Pfad auf dieser Maschine — wird beim Speichern angelegt, falls nicht vorhanden. Innerhalb oder außerhalb des Projektordners (z.B. `C:\rastatime\recordings-247` oder `D:\rec247`). Halten Sie ihn **getrennt** vom Show Recording Folder. |
| **Format** | MP3 / AAC / OGG (Vorbis) / Opus. Default **MP3**. |
| **Bitrate** | 96–320 kbps. Default **192** (archiv-tauglich, ~halber Platzbedarf von 320). |
| **Split every** | *(seit 2026-12-17)* 60 / 30 / 15 / 10 Minuten - wie oft eine neue Datei beginnt. Standard **60**. Wirkt ohne Neustart, siehe [§3.1](#31-split-every-seit-2026-12-17). |
| **Delete after (days)** | Automatisches Aufräum-Fenster. `0` = ewig behalten. |
| **Copy finished hours to** | *(seit 2026-12-06)* Zweiter Ordner, der eine Kopie jeder fertigen Stunde erhält, siehe [§6.5](#65-fertige-stunden-in-einen-zweiten-ordner-kopieren-seit-2026-12-06). Leer = aus. Kein Playout-Neustart nötig. |
| **Delete the original after the copy** | *(seit 2026-12-06)* Standardmäßig aus; entfernt eine Stunde aus dem 24/7-Ordner, sobald ihre Kopie geprüft ist, siehe [§6.5](#65-fertige-stunden-in-einen-zweiten-ordner-kopieren-seit-2026-12-06). |

**Save** klicken, dann den **Playout-Dienst neu starten**, um
die Änderung anzuwenden (siehe [§5](#5-änderungen-anwenden)).
Die Statuszeile erinnert daran.

> **Unter der Haube.** Save speichert die cc_pref-Schlüssel
> `local_247_recording_{enabled,folder,format,bitrate,retention_days}`.
> Beim Playout-Start werden sie gelesen und in `rastatime.liq`
> gerendert; der Aufräum-Daemon und der Cue-Writer lesen sie
> ebenfalls.

### 3.1 Split every *(seit 2026-12-17)*

**Split every** legt fest, wie lang eine Datei der 24/7-Aufnahme
ist: **60 Minuten** (Standard, wie bisher eine Datei pro
Uhr-Stunde), **30**, **15** oder **10 Minuten**.  Die Dateien
beginnen immer nach der Uhr - bei 15 Minuten um 14:00, 14:15, 14:30
und 14:45 - und heißen nach ihrem Beginn: `2026-12-17 14-15.mp3`.
Bei 60 Minuten bleiben die Namen wie bisher `HH-00`.

Wozu kürzere Stücke: Der
[Kopierordner](#65-fertige-stunden-in-einen-zweiten-ordner-kopieren-seit-2026-12-06)
und der [Nachhör-Export](#66-nachhör-export-an-rastarewind-seit-2026-12-06)
übernehmen eine Datei erst, wenn sie fertig ist.  Bei 60 Minuten
wartet eine Sendung, die um 14:07 endet, auf das Ende der Datei
14:00 um 15:00; bei 15 Minuten nur bis 14:15.  Über die Sendungen
eines Monats gemessen, beträgt die Wartezeit vom Sendungsende bis
zum Ende ihrer Datei im Schnitt 26 Minuten bei 60, 10 bei 30, unter
3 bei 15 und 2 bei 10 Minuten (höchstens 59 / 29 / 14 / 9), dazu die
wenigen Minuten, die Kopie oder Export selbst brauchen.

Eine Änderung **kürzt nie eine Datei**: Sie gilt ab der ersten
vollen Stunde, die mindestens zehn Minuten nach dem Klick auf
**Save** liegt (gespeichert um 14:52: ab 16:00; um 14:49: ab
15:00).  Bis dahin sagt die Zeile unter dem Feld in Orange, welche
Länge bis wann gilt.  **Ein Neustart ist nicht nötig** - das
Playout gibt die neue Länge bei seiner nächsten Aktualisierung an
den Recorder weiter, und der Recorder wechselt zu dieser vollen
Stunde von selbst.  Wer die gerade geltende Länge erneut speichert,
hebt eine noch nicht begonnene Änderung auf.

Gut zu wissen:

- Kürzere Stücke bedeuten mehr Dateien: 24 am Tag bei 60 Minuten,
  48 bei 30, 96 bei 15 und 144 bei 10 (je mit Cue-Sidecar, wenn darin
  etwas begann oder endete).  Der Plattenplatz bleibt gleich.
- Das Aufräumen (§6) löscht ganze Tagesordner und ist nicht
  betroffen.
- Mit eingeschaltetem Nachhör-Export erhält RASTAREWIND Stücke mit
  dem Namen `HH-MM` und muss sie nahtlos aneinanderfügen; die Seite
  zeigt einen Hinweis.  **Stimmen Sie eine Länge unter 60 Minuten vor
  dem Umstellen mit der RASTAREWIND-Seite ab** (Schnittstelle
  Revision g, siehe §6.6).

---

## 4. Wo die Aufnahmen liegen

```
   <Ordner>\<YYYY-MM-DD>\<YYYY-MM-DD HH-MM>.<ext>
   <Ordner>\<YYYY-MM-DD>\<YYYY-MM-DD HH-MM>.cues.json
```

Beispiel (Ordner `C:\rastatime\recordings-247`, MP3, **Split every**
60 Minuten):

```
   C:\rastatime\recordings-247\2026-06-05\2026-06-05 14-00.mp3
   C:\rastatime\recordings-247\2026-06-05\2026-06-05 14-00.cues.json
```

Bei 15 Minuten sind es für die Stunde ab 14:00 vier Dateien,
`2026-06-05 14-00`, `14-15`, `14-30` und `14-45`.

Die Zeiten sind die **lokale Wanduhrzeit des Studio-Rechners**,
damit der Dateiname dem entspricht, was auf Sendung war; ein Name
ist der Beginn seiner Datei.  Dateien rotieren an jeder Grenze; der
Übergang ist nahtlos (keine hörbare Lücke zwischen den Dateien).

### 4.1 Cue-Sidecars

Neben jeder Stunden-Audiodatei liegt ein JSON-**Cue-Sidecar**,
das markiert, was in dieser Stunde passiert ist — damit ein
künftiger Catchup-Player direkt zu einer Sendung oder einem
Track springen kann:

```json
{
  "version": 1,
  "recording": "2026-06-05 14-00.mp3",
  "hour_start": "2026-06-05T14:00:00",
  "audio_start": "2026-06-05T14:00:00",
  "audio_start_offset": 0.0,
  "marks": [
    {"t": 0.0,   "kind": "show",  "event": "start", "name": "Nachmittagsfahrt"},
    {"t": 0.0,   "kind": "track", "event": "start", "show": "Nachmittagsfahrt",
                 "title": "Song A", "artist": "Artist A"},
    {"t": 183.4, "kind": "track", "event": "end"},
    {"t": 600.0, "kind": "webstream", "event": "start", "show": "Nachrichten"}
  ]
}
```

`t` ist der Offset **in Sekunden ab Stundenbeginn** - genauer
ab dem Beginn der Datei: Bei **Split every** unter 60 Minuten ist
`hour_start` der Beginn des Stücks (14:15:00, der Schlüssel behält
seinen Namen), und das Sidecar führt zusätzlich `segment_minutes`
(15).  `kind` ist `track` / `show` / `webstream` / `linein`;
`event` ist `start` / `end`. Sendungsgrenzen werden aus einem
Wechsel der Sendung abgeleitet und decken daher jede Sendung mit
Inhalt ab. Ein Track, der über eine Grenze hinausreicht, hat
seinen `start` im Sidecar der vorherigen Datei und sein `end` in
der neuen.

Seit dem 16.09.2026 hält das Sidecar auch fest, wann die
Audiodatei der Stunde angelegt wurde: `audio_start` (Ortszeit) und
`audio_start_offset` (Sekunden nach `hour_start`). Eine volle
Stunde hat den Offset 0; die angebrochene erste Stunde nach einem
Neustart - täglich nach dem Neustart um 04:00 - beginnt später, und
ein Player springt dann in dieser Datei zu `t - audio_start_offset`.

> **Die doppelte Stunde der Herbst-Zeitumstellung (seit 28.10.2026).**
> Beim Zurückstellen zeigt die Wanduhr 02:xx zweimal.  Der Rekorder
> schreibt den zweiten Durchgang in `<Stunde>-00.2.<ext>`, das
> Cue-Sidecar ebenso: Die zweite echte Stunde bekommt
> `<Stunde>-00.2.cues.json`.  Jedes Sidecar trägt `hour_start_utc` und
> `utc_offset`, seine `parts` nennen nur die Audiodateien der eigenen
> Stunde, und `t` zählt ab dem Beginn dieser Stunde.  Ein Neustart in
> einer normalen Stunde fügt weiterhin einen zweiten Audioteil im selben
> Sidecar an.

---

## 5. Änderungen anwenden

> **Seit dem 16.09.2026 ist kein manueller Neustart mehr nötig.** Das
> Playout bemerkt eine gespeicherte Änderung bei der nächsten
> Aktualisierung des Sendeplans (innerhalb von zwei Minuten), rendert
> das Skript neu und startet Liquidsoap im nächsten ruhigen Moment neu
> - bei einem 24/7-Programm zwischen zwei Datei-Titeln. Hörer bleiben
> über die Standby-Mounts verbunden; die erste Stunde nach dem Neustart
> ist eine angebrochene Datei (siehe `audio_start` in §4.1); ein Neustart
> innerhalb einer Stunde schreibt in einer zweiten Datei dieser Stunde
> weiter (`… HH-00.2.mp3`, das Sidecar listet die Teile), es fehlen nur
> die wenigen Sekunden des Neustarts. Die Schritte
> unten bleiben der manuelle Weg.

Die 24/7-Einstellungen werden beim Playout-Start gelesen und in
das Liquidsoap-Skript eingebacken. Nachdem Sie eine Änderung
gespeichert haben (Enable, Ordner, Format, Bitrate), **starten
Sie den Playout-Dienst neu**, damit er das Skript neu rendert:

- Den Windows-Dienst **RASTATIME-PLAYOUT** neu starten (er
  rendert `rastatime.liq` neu und startet
  **RASTATIME-LIQUIDSOAP** neu).
- Einen Moment mit wenigen Hörern wählen — der Neustart
  verursacht eine kurze (~5 s) Stream-Unterbrechung.

Ausnahme ist der Wert **Delete after (days)**: der Aufräum-
Daemon liest ihn in jedem Zyklus neu, eine reine Retention-
Änderung wirkt also innerhalb einer Stunde ohne Neustart.  Auch
**Split every** braucht keinen Neustart (§3.1).

> **Rollback.** Enable abwählen, speichern, neu starten — der
> Recorder-Block wird nicht mehr gerendert und der Stream
> verhält sich exakt wie zuvor. Bereits aufgenommene Dateien
> bleiben auf der Platte.

---

## 6. Automatisches Aufräumen (Retention)

Ist **Delete after (days)** größer als 0, löscht ein Daemon im
Playout-Dienst ganze Tages-Ordner, sobald sie so viele Tage alt
sind. Er läuft etwa einmal pro Stunde.

Er fasst ausschließlich `YYYY-MM-DD`-benannte Tages-Ordner
**innerhalb des 24/7-Ordners** an — Ihr Show Recording Folder
und alle anderen Dateien bleiben unberührt. `0` deaktiviert das
Aufräumen (ewig behalten).

---

## 6.5 Fertige Stunden in einen zweiten Ordner kopieren *(seit 2026-12-06)*

**Copy finished hours to** nennt einen zweiten Ordner - üblicherweise
einen auf einem Netzlaufwerk.  Etwa zwei Minuten nach dem Ende einer
Stunde - oder eines kürzeren Stücks, siehe **Split every** (§3.1) -
liegen dort ihre Audiodatei (plus ein zweiter Teil
`… .2.<ext>`, falls der Recorder einen begonnen hat) und ihr
Cue-Sidecar:

- im selben Tagesordner wie im 24/7-Ordner
  (`<Ordner>\<YYYY-MM-DD>\…`), Dateinamen unverändert; das
  Cue-Sidecar kommt nach seiner Audiodatei an;
- jede Datei **einmal**: Eine Datei, die jemand weggeräumt hat, wird
  nicht wieder hingelegt;
- nur Stunden, die nach dem Setzen (oder Ändern) des Ordners fertig
  wurden, und keine, die älter als 14 Tage ist;
- am Ziel wird nie etwas gelöscht oder überschrieben -
  **Delete after (days)** gilt nur für den 24/7-Ordner; eine andere
  Datei gleichen Namens bleibt, die Kopie bekommt ` (2)`;
- die Kopie kommt zuerst unter einem vorläufigen Namen (`.part`) an,
  wird zurückgelesen und per Prüfsumme (SHA-256) mit dem Original
  verglichen und bekommt erst dann ihren richtigen Namen.

Geben Sie den Ordner als **Netzwerkpfad** an
(`\\server\freigabe\ordner`); die Seite weist einen verbundenen
Laufwerksbuchstaben und einen Ordner innerhalb des 24/7-Ordners ab.
Kopiert wird von derselben Windows-Aufgabe
**RASTATIME-RecordingCopy** wie bei den Sendungsaufnahmen - zur
einmaligen Registrierung siehe
[Aufnahme pro Sendung, Abschnitt 4](./RECORD_PER_SHOW.md#aus-dem-kopierordner-seit-2026-11-14).
Die Zeile unter dem Feld zeigt die letzte Meldung der Aufgabe; die
Zeilen der 24/7-Kopie in `logs\recording-copy.log` beginnen mit
`24/7:`.

**Delete the original after the copy** (standardmäßig aus) entfernt
eine Stunde (Audio und Cue-Sidecar) aus dem 24/7-Ordner, sobald

- ihre Kopie beim Anlegen zurückgelesen und als identisch befunden
  wurde,
- sich die Datei seitdem nicht geändert hat (gleiche Größe und Zeit),
- die Stunde vor mindestens zehn Minuten geendet hat und
- bei eingeschaltetem
  [Nachhör-Export](#66-nachhör-export-an-rastarewind-seit-2026-12-06):
  RASTAREWIND die Stunde hat oder sie aus dem Export-Zeitfenster
  gefallen ist.

Eine vor dem 2026-12-06 kopierte Datei trägt keine Prüfsumme und wird
nie gelöscht.  Die Zeile unter dem Kopierordner zählt auch die
gelöschten Originale.

> **Aufnahmen sind nicht Teil des [Backups](./BACKUP.md).**  Ist das
> Löschen eingeschaltet, ist die Kopie die einzige verbliebene Datei -
> legen Sie den Kopierordner auf ein Laufwerk, das selbst gesichert
> oder redundant ist.

---

## 6.6 Nachhör-Export an RASTAREWIND *(seit 2026-12-06)*

RASTAREWIND ist ein Nachhör-Player („Catch-up") auf einem eigenen
Server.  Einstellungen → Lokale Maschine → **Catch-up Export (RASTAREWIND)**
sendet ihm jede fertige Stunde der 24/7-Aufnahme per SFTP - jedes
fertige Stück, wenn **Split every** (§3.1) kürzer als 60 Minuten ist.
Das Senden beginnt etwa zwei Minuten nach dem Ende der Datei; mit der
Übertragung ist sie meist etwa fünf Minuten nach ihrem Ende vollständig
auf dem Server.  Was hinausgeht:

- die Audiodatei(en) der Stunde oder des Stücks, unverändert;
- eine Meta-Datei je Audiodatei (`<name>.meta.json`: Größe,
  SHA-256-Prüfsumme, Start- und Endzeit; *seit 2026-12-17* auch Beginn
  und Länge ihres Stücks, `segment_start` und `segment_minutes`);
- das Cue-Sidecar, reduziert: keine Stream-Adressen, keine
  Line-In-Bezeichnungen;
- einen Datenauszug `rastatime-export.json` mit dem Sendernamen, den
  Sendungen (*seit 2026-12-23* mit ihrem Show-Typ), den Episoden und
  dem Sendeprotokoll des Zeitfensters - nur öffentliche Felder, keine
  Personen, Logins oder Serverpfade;
- mit den Kästchen unter **Bilder** *(seit 2026-12-10)*: die Bilder der
  Sendungen, das Senderlogo und die Cover der gespielten Tracks (siehe
  „Bilder“ unten).

Jede Datei kommt als `.part` an und bekommt ihren richtigen Namen, wenn
sie vollständig ist.  RASTATIME löscht auf dem Server nie etwas;
RASTAREWIND entfernt alte Stunden selbst.  Die genaue Schnittstelle
steht in
[`docs/integration/RASTAREWIND_EXPORT.md`](../../integration/RASTAREWIND_EXPORT.md).

### Einrichten

1. Erfragen Sie beim Betreiber von RASTAREWIND den SFTP-Server und den
   Port, den Benutzernamen, den Eingangsordner und den
   SHA256-Fingerabdruck des Host-Keys des Servers.
2. Klicken Sie auf **Create key pair**.  Die Seite zeigt den
   öffentlichen Schlüssel (eine Zeile
   `ssh-ed25519 AAAA… rastatime-export`) und seinen Fingerabdruck.
   Senden Sie diese Zeile an den Betreiber von RASTAREWIND.  Der private
   Schlüssel bleibt auf dieser Maschine (`config\rewind\`, lesbar nur für
   SYSTEM und die Administratoren) und wird nirgends angezeigt.
3. Tragen Sie die Serverangaben und den Fingerabdruck ein, wählen Sie
   das **Window (days)**, setzen Sie das Kästchen **Enable** und
   klicken Sie auf **Save**.

Die Zeile unter **Enable** zeigt den letzten Lauf, die zuletzt
gelieferte Stunde, die noch wartenden Stunden und wann der Datenauszug
zuletzt gesendet wurde - oder den Fehler des letzten Laufs.

| Feld | Bedeutung |
|---|---|
| **SFTP server** / **Port** | Hostname oder IP-Adresse und SSH-Port (meist 22) |
| **User name** | das SFTP-Konto; die Anmeldung erfolgt mit dem Schlüsselpaar, ein Passwort gibt es nicht |
| **Inbox folder** | Ordner auf dem Server, mit `/`; leer, wenn das Konto direkt im Eingangsordner beginnt.  Er muss existieren; die Tagesordner darin werden angelegt |
| **Host key fingerprint** | `SHA256:` gefolgt von 43 Zeichen.  RASTATIME verbindet sich nur mit einem Server mit genau diesem Schlüssel; ein anderer Schlüssel hält den Export an, und die Statuszeile nennt, was der Server angeboten hat |
| **Window (days)** | heute plus so viele volle Tage davor; 1-60, Standard 7 (an einem Sonntag ist der ganze Sonntag der Vorwoche noch da).  Ältere Stunden werden nicht gesendet |
| **Days ahead** | „Tage voraus“, 0-60, Standard 0 = aus: Der Datenauszug enthält auch die geplanten Episoden für den Rest des heutigen Tages und so viele volle Tage danach - siehe „Die Tage voraus“ unten |
| **Upload limit (kbit/s)** | 0 = keine Grenze; zum Beispiel lässt 4000 bei einem Uplink mit 10 Mbit/s dem Stream genug Luft |
| **Key pair** | **Create key pair** / **Replace key pair**.  Das Ersetzen sperrt den Export aus, bis der neue öffentliche Schlüssel auf dem Server eingetragen ist |
| **Pictures** | **Send show pictures and the station logo** / **Send track covers**, beide anfangs aus - siehe „Bilder“ unten |
| **Statistics** | **Fetch the listening figures (Analytics → Listen Again)**, anfangs aus - siehe „Hörzahlen“ unten |

### Bilder *(seit 2026-12-10)*

Der Player von RASTAREWIND kann das Bild jeder Sendung zeigen und, in
einer späteren Stufe, das Cover jedes gespielten Tracks.  Zwei
Kästchen unter **Bilder** (**Pictures**) entscheiden, was hinausgeht;
beide bleiben aus, bis Sie sie anhaken:

- **Sendungsbilder und Senderlogo senden** - das Bild, das im Kalender
  für eine Sendung gesetzt ist, und das Logo aus Einstellungen →
  Allgemein;
- **Track-Cover senden** - das 512-Pixel-Cover jeder Datei der
  Mediathek, die im Zeitfenster gespielt wurde.  Cover von
  Veröffentlichungen sind Werke anderer: Ob sie im Netz gezeigt werden
  dürfen, ist eine Frage der Rechte und die Entscheidung des Senders.

Haken Sie ein Kästchen erst an, wenn der Betreiber von RASTAREWIND
gemeldet hat, dass der Empfang Bilder annimmt.  Dann gilt:

- Die Bilder kommen in einen Ordner `images/` auf dem Server, direkt
  vor dem Datenauszug, jedes benannt nach seiner Prüfsumme - der Name
  verrät nichts über das Studio.
- Gesendet werden nur JPEG, PNG und WebP bis 2 MB; andere Formate,
  größere und fehlende Dateien bleiben weg, die Sendung oder der Track
  hat dann kein Bild.
- Ein Bild geht einmal hinaus; erneut, wenn es sich geändert hat, wenn
  es nach einer Pause zurückkommt, bei einem neuen Ziel oder wenn Sie
  sein Kästchen aus- und wieder einschalten.
- Die erste Lieferung für ein Zeitfenster von 7 Tagen mit Covern hat
  etwa 150 MB, danach einige MB am Tag (Sendungsbilder und Logo:
  wenige MB); das **Upload limit** gilt auch für Bilder.
- Ein Problem mit Bildern hält nie eine Stunde oder den Datenauszug
  auf: Die Zeile unter **Aktivieren** zeigt dann in Orange „Bilder
  nicht gesendet: …“, und die Bilder folgen mit dem nächsten
  Datenauszug.  Sonst zeigt sie, wie viele Bilder der letzte Auszug
  nennt.

### Hörzahlen *(seit 2026-12-10)*

RASTAREWIND zählt die Wiedergaben seines Players und legt die Summen in
einer Datei `outbox/stats.json` auf seinem Server ab - Zahlen je Tag und
je Episode mit den Nummern, die RASTATIME seinen Sendungen und Episoden
gegeben hat; keine Adressen, keine Geräte.  Ist **Statistics**
angehakt, holt der Export diese Datei am Ende der Sitzung ab, die den
Datenauszug sendet, höchstens alle 15 Minuten - praktisch einmal pro
Stunde -, und **Analytics → Listen Again** (Nachhören) zeigt die Zahlen
(siehe [Analytics](./ANALYTICS.md) § 8).

- Nötig sind der eingeschaltete Export und die Datenbank-Migration
  0094; solange die Migration fehlt, sagt das die Zeile unter
  **Aktivieren**.
- Eine fehlende Datei ist kein Fehler: RASTAREWIND schreibt sie nur,
  solange es zählt.  Die Zeile unter **Aktivieren** zeigt dann in Orange
  „Hörzahlen: no outbox/stats.json on the server“; die Stunden werden
  wie gewohnt geliefert.
- Eine Datei, die RASTATIME nicht versteht (anderes Format oder andere
  Version, Zahlen außerhalb ihrer Tage), wird nicht übernommen; die
  vorher abgeholten Zahlen bleiben.
- Die Datei umfasst die letzten 30 Tage.  Jedes Abholen ersetzt diese
  Tage; ältere Tage bleiben in RASTATIME, so wächst die Geschichte über
  30 Tage hinaus.
- Sonst zeigt die Zeile, wann die Zahlen zuletzt abgeholt wurden.

### Die Tage voraus *(seit 2026-12-22)*

Steht **Tage voraus** (**Days ahead**) über 0, sagt der Datenauszug
RASTAREWIND auch, welche Episoden geplant sind: Sendung, Beginn, Ende und
Episodentext, für den Rest des heutigen Tages und so viele volle Tage
danach.  Der Player kann dann sagen, wann eine Sendung das nächste Mal
läuft.  Mehr wird dafür nicht gesendet - kein Audio und keine Namen von
Personen.

- 30 ist ein sinnvoller Wert.  RASTAREWIND zeigt die Termine, sobald sein
  Empfänger sie nimmt; ein älterer Empfänger ignoriert die Liste, Sie
  können sie also jederzeit einschalten.
- Eine Änderung im Kalender - eine Episode verschoben, abgesagt oder
  hinzugefügt - kommt mit dem nächsten Datenauszug an: nach dem nächsten
  Aufnahmestück, spätestens nach einer Stunde.
- RASTATIME legt die Termine wiederholter Sendungen selbst so weit im
  Voraus an, wenige Minuten nach dem Speichern.  Sie müssen dafür nicht
  im Kalender blättern.
- Auch Sendungen, die nur voraus Termine haben, stehen im Auszug, mit
  ihrem Bild, wenn **Sendungsbilder und Senderlogo senden** angehakt ist.
- Die Zeile unter **Aktivieren** zeigt, wie viele geplante Episoden der
  letzte Auszug enthielt und bis wann.  Mit 0 fehlt die Liste ab dem
  nächsten Auszug.

### Show-Typen *(seit 2026-12-23)*

Der Datenauszug nennt zu jeder Sendung ihren Show-Typ (Settings →
[Show-Typen](./SETTINGS.md)), mit Code und Bezeichnung.  In RASTAREWIND
kann eine Station Typen angeben, deren Sendungen nicht in der Liste der
Sendungen des Players stehen sollen - zum Beispiel Wiederholungen.  Ihre
Episoden bleiben bei den Tagen und lassen sich abspielen.

- Sie müssen nichts einschalten.  Ein älterer Empfänger ignoriert die
  Typen.
- Eine Änderung - ein anderer Typ für eine Sendung, eine andere
  Bezeichnung - kommt mit dem nächsten Datenauszug an, spätestens nach
  einer Stunde.
- RASTAREWIND erkennt einen Typ an seinem Code oder an seiner
  Bezeichnung.  Der Code bleibt, wenn Sie die Bezeichnung ändern.  Ändern
  Sie den Code eines Typs, der in RASTAREWIND eingetragen ist, dann
  ändern Sie ihn auch dort.
- Eine Sendung ohne Typ wird ohne Typ gesendet und bleibt in der Liste.

### Gut zu wissen

- Der Export läuft im Dienst **RASTATIME-WORKER**, jede Minute, in
  einem eigenen Thread (cba.media-Uploads werden nicht aufgehalten).
  Seine Zeilen in `logs\worker-stdout.log` tragen
  `rastatime_worker.rewind`.
- Der erste Start und jede Vergrößerung des Zeitfensters senden, was
  der 24/7-Ordner vom Zeitfenster noch enthält, die älteste Stunde
  zuerst - bei 128 kbps etwa 1,4 GB pro Tag.  Setzen Sie ein
  **Upload limit**, wenn der Uplink schmal ist.
- **Delete after (days)** der 24/7-Aufnahme muss mindestens das
  Zeitfenster plus eins betragen (oder 0 = behalten), sonst sind
  während eines Ausfalls verpasste Stunden weg, bevor sie gesendet
  werden konnten; die Seite zeigt einen Hinweis.
- Ist **Delete the original after the copy** (Abschnitt 6.5)
  eingeschaltet, bleibt eine Stunde im 24/7-Ordner, bis RASTAREWIND
  sie hat oder bis sie aus dem Zeitfenster gefallen ist.
- Jede Stunde wird einmal geliefert; die Lieferungen werden in der
  Datenbank festgehalten.  Ein geänderter Server, Port, Benutzername
  oder Eingangsordner gilt als neues Ziel: Das ganze Zeitfenster wird
  erneut gesendet.
- **Split every** unter 60 Minuten ändert, was RASTAREWIND erhält:
  Stücke mit dem Namen `<YYYY-MM-DD HH-MM>` statt Stunden
  (Schnittstelle Revision g).  Zuerst mit der RASTAREWIND-Seite
  abstimmen; die Änderung selbst gilt ab einer vollen Stunde, kein
  Stück wird gekürzt.
- Eine Stunde, in der nichts begonnen oder geendet hat (eine Sendung
  oder ein Stream läuft durch), hat keine Cue-Datei - das ist normal;
  der Datenauszug deckt sie trotzdem ab.  *Seit 2026-12-11* nennt der
  Datenauszug außerdem, bis wann jede Stunde vollständig auf dem Server
  liegt (`delivered_until`); RASTAREWIND stellt eine solche Stunde
  deshalb wenige Minuten nach ihrem Ende online, statt auf die nächste
  Stunde zu warten.

---

## 7. Antivirus-Ausnahme ist PFLICHT

> ⚠️ Gleiche Einschränkung wie bei [Aufnahme pro Sendung §3.5](./RECORD_PER_SHOW.md#35-antivirus-ausnahme-ist-pflicht)
> — und sie wiegt hier noch schwerer, weil der 24/7-Recorder
> **durchgehend** schreibt.

Echtzeit-Antivirus (Bitdefender, Windows Defender, …) scannt
jeden Schreibvorgang in die wachsende Datei und kann den
Encoder lange genug blockieren, dass Audio verloren geht.
**Fügen Sie den 24/7-Ordner zur Ausnahmeliste Ihres Antivirus
hinzu**, bevor Sie den Recorder aktivieren.

Kommt eine Stunden-Datei kürzer heraus, während sonst alles in
Ordnung ist, sind die üblichen Ursachen der Antivirus-Scan oder
eine Überlastung der Maschine (Liquidsoaps „Latency-Catchup"
unter hoher CPU-/Disk-Last kann Aufnahme-Audio verlieren). Die
erste Datei nach dem Aktivieren ist immer eine Teil-Stunde —
das ist erwartet.

---

## 8. Plattenplatz planen

Die 24/7-Aufnahme hört nie auf, dimensionieren Sie die Platte
also für den ganzen Tag × das Retention-Fenster:

| Bitrate | 1 Stunde | 1 Tag | 1 Woche |
|---|---|---|---|
| 128 kbps | ~58 MB | ~1,4 GB | ~9,5 GB |
| 192 kbps *(Default)* | ~86 MB | ~2,1 GB | ~14 GB |
| 320 kbps | ~145 MB | ~3,4 GB | ~24 GB |

Mit gesetztem **Delete after (days)** ist der Platzbedarf
begrenzt: etwa `1-Tag-Größe × Retention-Tage`. Die Cue-Sidecars
sind winzig (wenige KB pro Stunde).

---

## 9. Häufige Fragen

### „Warum ist die erste Datei kürzer als eine Stunde?"

Der Recorder startet, wenn Sie aktivieren + neu starten, meist
mitten in der Stunde — die erste Datei deckt also nur den Rest
dieser Stunde (oder dieses Stücks) ab. Jede weitere Datei ist eine
volle Uhr-Stunde (oder ein volles Stück der unter **Split every**
eingestellten Länge).

### „Nach einem Neustart läuft eine Datei ein paar Sekunden über ihr Ende"

Nachdem der Recorder eine Datei geöffnet hat, beginnt er fünf
Sekunden lang keine neue.  Startet das Playout Liquidsoap weniger als
fünf Sekunden vor einer Grenze neu, läuft die Datei vor der Grenze
deshalb diese paar Sekunden weiter, und die nächste Datei beginnt
entsprechend später (ihr Cue-Sidecar sagt, um wie viel:
`audio_start_offset`).  Es geht kein Ton verloren, und die Namen
stimmen.  Bis 2026-12-17 betrug diese Pause zwei Minuten; eine Datei
von davor kann also bis zu zwei Minuten über ihr Ende laufen.

### „Eine Stunde kam ein paar Minuten zu kurz — ein Fehler?"

Fast immer externe Last, nicht der Recorder: ein Antivirus-Scan
(siehe [§7](#7-antivirus-ausnahme-ist-pflicht)) oder eine
überlastete Maschine, sodass Liquidsoap beim Latency-Catchup
Audio verliert. Eine Abweichung von 1–3 Sekunden ist normale
MP3-Frame-Ausrichtung.

### „Kann ich 24/7 und pro Sendung gleichzeitig aufnehmen?"

Ja. Es sind unabhängige `output.file`-Abgriffe am selben Bus,
die in getrennte Ordner schreiben. Beide laufen ohne
zusätzliche Koordination zusammen.

### „Erfasst sie Live-DJ / Webstream / Line-In?"

Ja — sie greift den On-Air-Bus ab, also wird aufgenommen, was
die Hörer hören, unabhängig von der Quelle. (Cue-Marken für
eine Live-DJ-Harbor-Übernahme sind eine bekannte v1-Lücke — das
Audio wird trotzdem aufgenommen, der Live-Abschnitt bekommt nur
evtl. keine eigene Cue-Marke.)

### „Kann ich Format / Bitrate später ändern?"

Ja — in den Einstellungen ändern und den Playout-Dienst neu
starten. Vorhandene Dateien behalten ihr ursprüngliches Format;
neue Stunden nutzen die neue Einstellung.  **Split every** wirkt
ohne Neustart und ab einer vollen Stunde (§3.1).

---

## Weiterführend

* [Aufnahme pro Sendung](./RECORD_PER_SHOW.md) — der
  sendungsbezogene Begleit-Recorder.
* [Einstellungen → Lokale Maschine](./LOCAL_MACHINE.md) — wo Sie
  beide Recorder konfigurieren.
* [Streams](./STREAMS.md) — der On-Air-Output, den beide
  Recorder abgreifen.
* [`docs/operator/BACKUP.md`](../../operator/BACKUP.md) —
  Retention- / Off-Machine-Kopie-Politik.
* [`docs/integration/RASTAREWIND_EXPORT.md`](../../integration/RASTAREWIND_EXPORT.md) —
  die Schnittstelle des Nachhör-Exports (Abschnitt 6.6).
