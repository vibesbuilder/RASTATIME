# Lokale Maschine

> **Wo Sie sich im Handbuch befinden.** Dieses Kapitel
> behandelt die Seite Einstellungen → **Lokale Maschine**,
> die jeden Aspekt besitzt, der an die *Operator-Maschine
> selbst* gebunden ist — Soundkarten-Ausgang,
> Line-In-Eingabegeräte, das Importformat und den lokalen
> Import-Ordner. Für
> die netzwerkseitigen ausgehenden Streams siehe
> [Streams](./STREAMS.md). Für den Bibliotheks-Item-Typ, der
> einen Soundkarten-Eingang *referenziert*, siehe
> [Line-In](./LINE_IN.md).

Die Seite **Lokale Maschine** ist, wo Sie RASTATIME über
die physischen Ressourcen der Operator-Maschine informieren:
welcher Lautsprecher-Ausgang abgespielt werden soll, welche
Geräte als Line-In-Kandidaten zählen, in welchem Format
verlustfreie Dateien in die Bibliothek kommen und welchen Ordner
der Analyzer auf importierte Tracks überwachen soll.

Die Seite ersetzt die "Soundcard"-Seite des ursprünglichen
LibreTime und fügt das Import-Ordner-Feature hinzu. Die
Legacy-URL funktioniert weiterhin; nur der Seitentitel und
der Slug ändern sich.

---

## 1. Die Seite

Einstellungen → **Lokale Maschine**.

**Ein Speichern für die Seite** *(seit 2026-10-27)*: Der Knopf
**Save** oben rechts und derselbe unten speichern jeden Abschnitt,
den Sie geändert haben - Soundkarte, Importformat, Import-Ordner
(mit dem Massenimport-Kästchen), FTP-Import, 24/7-Aufnahme,
Nachhör-Export und Sendungsaufnahme - nacheinander; unveränderte
Abschnitte werden nicht erneut gespeichert.  Jeder Abschnitt meldet
sein Ergebnis in einer eigenen Zeile, eine Zusammenfassung erscheint
neben dem Knopf.  Die Knöpfe, die sofort etwas tun - Apply now, Scan
Now, Fetch now, Check, Move library, Create key pair - bleiben in
ihren Abschnitten.

```
   ┌─────────────────────────────────────────────────────────────────┐
   │  Lokale-Maschine-Einstellungen                       [Speichern]│
   ├─────────────────────────────────────────────────────────────────┤
   │  Soundkarte                                                     │
   ├─────────────────────────────────────────────────────────────────┤
   │  Ausgabegeräte               │  Eingabegeräte                   │
   │  ─────────────────            ──────────────                    │
   │  ◉  Lautsprecher (Realtek)    ☑  Mikrofon (USB)                 │
   │  ◯  Kopfhörer (Realtek)       ☐  Line-Eingang (Realtek)         │
   │  ◯  USB-Headset                ☑  Mixer-Out (Behringer)          │
   │                                                                 │
   │  Standard-Ausgang für Cue/Monitor: [Lautsprecher (Realtek) ▾]   │
   ├─────────────────────────────────────────────────────────────────┤
   │  Importformat                                                   │
   ├─────────────────────────────────────────────────────────────────┤
   │  ☑ Verlustfreies Audio (WAV, FLAC, ...) beim Import in MP3      │
   │    mit 320 kbit/s umwandeln (?)                                 │
   ├─────────────────────────────────────────────────────────────────┤
   │  Lokaler Import-Ordner                                          │
   ├─────────────────────────────────────────────────────────────────┤
   │  Ordnerpfad:     [C:\rastatime\import\                  ]        │
   │  Zuletzt gescannt: 2026-05-21 14:32 — 0 neue Dateien gefunden   │
   │                                                                 │
   │  [ Jetzt scannen ]                                              │
   └─────────────────────────────────────────────────────────────────┘
```

Die Abschnitte sind voneinander unabhängig; weiter unten folgen
noch weitere (FTP-Import, Speicherort der Medienbibliothek,
Aufnahme-Ordner).

---

## 2. Soundkarte — Ausgabegeräte

Die Liste zeigt jedes Audio-Ausgabegerät, das die
Operator-Maschine exponiert (eingebaute Lautsprecher,
USB-Headset, HDMI-Audio usw.).

### Standard-Ausgang (der "Monitor")

Das ausgewählte Gerät ist der **Monitor- / Cue**-Ausgang:

- Die Schaltfläche **Anhören** des Dashboards spielt darüber.
- Die Schaltfläche **Vorschau** der Bibliothek (Track
  anklicken, um eine 10-s-Probe zu hören) spielt darüber.
- Die Vorschau des Show-Builders spielt auch darüber.

> **Was es NICHT ist.** Der Standard-Ausgang ist *nicht*
> der öffentliche Stream. Hörer hören nicht, was hier
> abgespielt wird. Der öffentliche Stream ist der
> Icecast-Ausgang, der in [Streams](./STREAMS.md)
> konfiguriert ist und vom Playout-Engine völlig getrennt
> von diesem Gerät gefüttert wird.

### Warum ein bestimmtes Gerät wählen

- **Stationen mit einzelnem Operator** mit nur einem
  Lautsprecherpaar — Standard belassen; das OS-Standardgerät
  funktioniert.
- **Stationen mit zwei Monitoren** mit einem
  "Air-Check"-Lautsprecher (zum Überwachen des
  öffentlichen Streams) und einem "Internen"-Lautsprecher
  (zum Vorhören von Tracks bevor sie live gehen) — wählen
  Sie hier den internen Lautsprecher, damit Vorschauen den
  Air-Check nicht unterbrechen.
- **Nur-Kopfhörer-Stationen** — wählen Sie das
  Kopfhörer-Gerät, damit Vorschauen nie in das Studio-
  Mikrofon lecken.

### "(System-Standard)" Pseudo-Gerät

Der erste Eintrag im Dropdown ist immer
**(System-Standard)**. Dies folgt dem, was das Windows- /
Linux-System als Standard-Audio-Ausgang markiert hat.
Nützlich, wenn:

- Der Operator das USB-Headset ab- / einsteckt und möchte,
  dass RASTATIME der OS-Wahl folgt.
- Die Operator-Maschine zwischen mehreren Benutzern mit
  unterschiedlichen Kopfhörer-Präferenzen geteilt wird.

> **Wie es unter der Haube funktioniert.** Geräte werden
> über `audio.soundcard.windows_manager` enumeriert (WASAPI
> unter Windows, portaudio unter Linux). Das ausgewählte
> Gerät wird in `cc_pref` als `default_output_device_id`
> persistiert (`(System-Standard)` ist der leere String).
> Die tatsächliche Wiedergabe verwendet das libVLC-
> Audio-Output-Modul mit der Geräte-ID pro Output gesetzt.
> Siehe ARCHITECTURE §9.

### „Off - stream only“ (seit 2026-11-02)

Die Liste **Main Output** hat einen festen Eintrag **Off - stream only
(no local monitor output)**. Wählen Sie ihn auf einer Maschine ohne
brauchbares Audiogerät - virtuelle Maschine, Server ohne Soundkarte,
ein Studio, das stattdessen den Icecast-Stream abhört: die
Playout-Engine rendert dann gar keinen lokalen Ausgang. Warum das
wichtig ist: ein Pufferunterlauf eines lokalen Ausgangs kann die ganze
Engine samt Streams anhalten (zweimal auf einer virtuellen Soundkarte
während der Installationsprobe beobachtet). Anwenden wie jede andere
Main-Output-Änderung („Jetzt anwenden“ unten); die Statuszeile zeigt
dann **off (stream only)**.

### Änderung anwenden — "Jetzt anwenden"

> **Seit dem 16.09.2026 geschieht das von selbst.** Nach dem Speichern
> bemerkt das Playout das geänderte Gerät bei der nächsten
> Aktualisierung des Sendeplans (innerhalb von zwei Minuten) und startet
> die Audio-Kette im nächsten ruhigen Moment neu - bei einem
> 24/7-Programm zwischen zwei Datei-Titeln. Hörer bleiben über die
> Standby-Mounts verbunden. Dasselbe gilt für die 24/7-Aufnahme, die
> Track- und Show-Crossfade-Dauer und die Stream-Ausgänge. **Jetzt anwenden** bleibt
> der Weg, es sofort zu erzwingen.

Speichern legt das Gerät ab; der lokale Monitor wechselt
dadurch **noch nicht**. Die Playout-Engine kompiliert das
gewählte Gerät beim Dienststart in ihr Liquidsoap-Skript, und
Liquidsoap liest dieses Skript nur beim *eigenen* Start. Eine
Änderung braucht daher einen Neustart beider Dienste, in
genau dieser Reihenfolge.

Statt beim Speichern stillschweigend neu zu starten — was den
öffentlichen Stream ohne Vorwarnung unterbrechen würde —
bietet die Seite unter der Auswahl einen bewussten Knopf:

**Jetzt anwenden (startet Audiokette neu)** — startet
RASTATIME-PLAYOUT neu (rendert das Skript mit dem neuen Gerät)
und danach RASTATIME-LIQUIDSOAP (lädt es).

Über dem Knopf zeigt die Seite an, **welcher Ausgang gerade
wirklich den Monitor speist** — ausgelesen aus dem gerenderten
Liquidsoap-Skript, nicht aus der gespeicherten Einstellung. Weichen
beide voneinander ab (Änderung noch nicht angewendet, oder das Gerät
ließ sich nicht öffnen), sagt die Zeile das in Bernstein. Ein
gespeicherter Wert ist kein Beleg dafür, dass er auch benutzt wird.


> **Auswirkung auf den Sendebetrieb.** Der zweite Neustart
> trennt die Icecast-Quellverbindungen für einige Sekunden;
> Hörer nehmen eine kurze Lücke wahr. Am besten zwischen zwei
> Sendungen ausführen. Der Knopf fragt vorher nach.

> **Wie das Gerät zugeordnet wird.** PortAudio listet denselben
> Endpunkt einmal pro Windows-Host-API auf (MME, DirectSound,
> WASAPI, WDM-KS), und welche Kopie tatsächlich funktioniert,
> ist gerätespezifisch. RASTATIME probiert die Kandidaten daher
> beim Start durch — über PortAudios **blockierende** API, also
> genau den Weg, den Liquidsoap selbst nimmt — und nimmt den
> ersten, der wirklich aufgeht. Auf der Studio-Maschine bei
> 44,1 kHz gemessen: MME und DirectSound funktionieren für ein
> USB-Headset; WASAPI funktioniert, wenn das Windows-Format des
> Endpunkts passt (siehe nächster Hinweis), und WDM-KS beherrscht
> die blockierende API überhaupt nicht. Öffnet kein Kandidat,
> bleibt der OS-Standard-Endpunkt aktiv, und jeder Fehlergrund
> wird im Playout-Log vermerkt.

> **Das Gerät steht mit Namen im Skript, nicht mit Nummer.**
> PortAudio nummeriert seine Geräte in Aufzählungsreihenfolge, und
> auf einer Maschine, auf der Endpunkte nach einem Neustart spät
> erscheinen oder kommen und gehen (USB-Headsets, HDMI-Audio),
> verschieben sich diese Nummern. Seit dem 2026-09-05 benennt das
> Skript den Endpunkt daher (`device_name="…"`); Liquidsoap schlägt
> den Namen nach, wenn *es* startet, sodass eine Nummer, die sich
> zwischen den beiden Dienststarts geändert hat, den Monitor nicht
> mehr auf die falsche Buchse schicken kann. Der Name wird nur
> verwendet, wenn der Eintrag, den er auswählt, bekanntermaßen
> spielt (MME oder WASAPI, im selben Test wie oben geöffnet);
> andernfalls fällt RASTATIME auf die Nummer zurück und begründet
> das im Playout-Log. Die „Aktiv"-Zeile oben zeigt, was in Gebrauch ist.

> **Das Windows-Format des Geräts muss 44,1 kHz sein.** Liquidsoap
> läuft mit 44,1 kHz, und WASAPI im Shared-Modus verlangt exakt die
> eingestellte Mix-Rate des Endpunkts. Ein Gerät, dessen Windows-
> Standardformat auf 48 kHz steht, wird von jeder Host-API abgelehnt
> und wirkt tot — gemessen am Tascam US-16x08, der unbrauchbar war
> und in dem Moment funktionierte, als sein Format auf 44,1 kHz
> gestellt wurde (Windows-Sound → der Ausgang → Erweitert →
> Standardformat). Das Playout-Log verweist bei einer abgelehnten
> Abtastrate genau auf diese Korrektur. Eine Treiber-Neuinstallation
> kann das Format zurücksetzen; die Aktiv-Zeile oben zeigt dann die
> Abweichung. Ausgabe und Line-In-Aufnahme am selben Interface
> laufen gleichzeitig.

### Automatische Neustarts und Gesundheitswarnungen

Zwei Situationen starten die Audio-Engine ohne den Knopf neu, und
drei Dashboard-Warnungen wachen über sie (seit dem 2026-09-05; die
Sicherung und die dritte Warnung seit dem 2026-09-07):

- **Nach einem Neustart der Maschine.** Beide Dienste starten
  parallel, und die Engine kann das vorherige Skript laden, bevor
  das Playout das neue gerendert hat. Stellt das Playout fest, dass
  sein Render das Skript innerhalb der ersten zehn Minuten nach dem
  Hochfahren geändert hat, startet es RASTATIME-LIQUIDSOAP selbst
  neu. So früh ist nichts auf Sendung. Spätere Änderungen brauchen
  weiterhin den Knopf oder die manuelle Reihenfolge: zuerst
  Playout, dann Liquidsoap.
- **Geplanter Neustart.** Der Windows-Build von Liquidsoap verliert
  im Betrieb langsam Speicher, deshalb startet das Playout ihn
  gezielt neu. Wann: in einem Fenster ab 04:00 Uhr
  (Maschinen-Einstellung `RASTATIME_LIQUIDSOAP_NIGHTLY_RESTART`,
  `HH:MM` oder `off`), sobald die Engine älter als N Tage ist
  (`RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS`, Standard 1, `0` = aus)
  oder mehr als `RASTATIME_LIQUIDSOAP_RESTART_AT_MB` belegt (Standard
  1536); und zu jeder Tageszeit oberhalb von
  `RASTATIME_LIQUIDSOAP_RESTART_HARD_MB` (Standard 3072). Wie (seit
  2026-09-09): in einem ruhigen Moment, wenn nichts auf Sendung ist,
  oder bei 24/7-Programm zwischen zwei Titeln der laufenden Playlist,
  sodass die Lücke von etwa zwei Sekunden einen Crossfade ersetzt,
  statt in einen Titel zu schneiden. Ein Webstream oder Line-In auf
  einer Seite der Titelgrenze lässt den Neustart auf die nächste
  warten. Seit dem 2026-10-02 steigt der Titel nach dem Neustart um die
  paar Sekunden, die der Neustart gedauert hat, in sein Audio ein, damit
  die Sendung ihre Zeiten behält, statt bis zum Ende so viel zu spät zu
  laufen. Seit dem 2026-11-30 wartet der Neustart, solange ein DJ mit
  der Master- oder Show-Quelle verbunden ist, auch wenn der Sendeplan
  unter dem DJ weiterläuft oder sonst nichts auf Sendung ist, denn
  ein Neustart würde den DJ trennen; er folgt, sobald der DJ getrennt
  hat. Und braucht die alte Engine zum Beenden länger, als der
  Neustart-Befehl des Dienstverwalters wartet (am 2026-11-28 dauerte
  das Beenden drei Sekunden, und der Sender war 47 Sekunden still),
  wartet das Playout, bis sie beendet ist, und startet die Engine
  selbst: nach wenigen Sekunden statt nach mehr als einer halben
  Minute. Seit dem 2026-09-09 melden die DJ-Quellen ihr Verbinden
  und Trennen selbst, das Playout fragt die Engine also nicht mehr
  alle fünf Sekunden ab; diese Abfrage war die Hauptursache des
  Wachstums. Bleibt der Speicher eine Woche lang flach, kann
  `RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS` erhöht werden (7 bis 30).
  Beachten Sie dabei auch die weiche Speichergrenze: mit aktivem
  Stereo Tool startet die Engine bereits bei etwa 1000 MB, und ein
  voller Musiktag legt 16 bis 19 MB pro Stunde zu (etwa ein halbes
  Megabyte je gespielten Titel). Die Vorgabe von 1536 MB ist so nach
  rund 30 Stunden erreicht, und der Speicher-Auslöser startet die
  Engine jede zweite Nacht neu, egal was das Intervall sagt. Heben Sie
  `RASTATIME_LIQUIDSOAP_RESTART_AT_MB` an, damit über dieser Basis
  Luft bleibt (2560 MB auf einer Maschine mit 16 GB RAM); die harte
  Grenze von 3072 MB schützt die Maschine weiterhin. Heben Sie die
  Dashboard-Warnung `RASTATIME_LIQUIDSOAP_MEMORY_WARN_MB` mit an
  (2816 MB, zwischen beiden Grenzen), sonst steht das Banner jeweils den
  letzten Tag vor jedem geplanten Neustart.
- **Standby-Fallback für Hörer.** Ein zweites, kleines Liquidsoap
  (Dienst RASTATIME-STANDBY, Skript `standby.liq`, vom Playout mit
  denselben Encodern gerendert) streamt Stille auf eine `-standby`-
  Kopie jedes öffentlichen Mounts, und `icecast.xml` verweist jeden
  öffentlichen Mount als Fallback darauf. Während der zwei Sekunden
  eines Neustarts schiebt Icecast die Hörer auf den Standby-Mount und
  wieder zurück; niemand wird getrennt. Einmalig als Administrator mit
  `backend/playout/config/nssm-install-standby.ps1` installieren,
  nachdem das Playout `standby.liq` gerendert hat, danach Icecast
  einmal neu starten, damit es die Fallback-Mounts liest. Setzen Sie
  `RASTATIME_STANDBY_AUDIO` auf eine Audiodatei, wenn Sie ein
  Stations-Bett statt Stille bevorzugen. Wenn Sie einen Stream-Output
  umbenennen oder neu anlegen, folgt die Standby-Seite von selbst
  (RASTATIME-STANDBY neu starten, sobald das Playout-Log dazu
  auffordert); die Fallback-Blöcke von Icecast folgen nicht: tragen Sie
  in `icecast.xml` einen passenden Block für den neuen Mount ein und
  starten Sie Icecast neu. Das Playout warnt bei jedem Start im Log
  vor öffentlichen Mounts ohne Fallback.
- **Per Name oder gar nicht.** Unmittelbar vor jedem automatischen
  Neustart liest das Playout die Soundkarten-Liste neu ein und
  adressiert den Main Output über den Geräte-*Namen*. Ist das in
  diesem Moment nicht möglich (das Studio-Display schläft und sein
  HD-Audio-Endpunkt ist verschwunden, das Gerät wurde umbenannt,
  oder nur ein DirectSound/WDM-KS-Eintrag passt), entfällt der
  automatische Neustart und die laufende Engine spielt weiter; das
  Playout-Log nennt den Grund. Starten Sie manuell neu, sobald das
  Gerät wieder da ist. Hintergrund: am 2026-09-06 und 2026-09-07
  verwendete der 04:01-Neustart einen Geräteindex, der bei
  schlafendem Display ermittelt worden war; die frische Engine
  öffnete den falschen Endpunkt, starb nach zwei Sekunden und wurde
  bis zum Morgen in einer Schleife neu gestartet.
- **Speicher-Warnung.** Das Dashboard-Banner zeigt *Liquidsoap
  belegt N MB*, wenn der Speicher der Engine 2048 MB überschreitet
  (Maschinen-Einstellung `RASTATIME_LIQUIDSOAP_MEMORY_WARN_MB`).
  Starten Sie in einem ruhigen Moment das Playout und danach
  Liquidsoap neu. Seit dem 14.09.2026 hält das Playout-Log außerdem alle 15 Minuten
  den Speicher der Engine samt Zuwachs seit ihrem Start fest; suchen
  Sie in `playout-stdout.log` nach `Liquidsoap memory`, um den
  Verlauf zu sehen.
- **Main-Output-Warnung.** Das Banner zeigt *Main Output: Liquidsoap
  spielt auf … statt …*, wenn die Engine keine Audio-Sitzung auf
  dem gewählten Ausgabegerät hält, obwohl sie schon eine Weile
  läuft. Der Monitor liegt dann auf der falschen Buchse; starten
  Sie das Playout und danach Liquidsoap neu.
- **Main Output bleibt offen.** Seit dem 14.09.2026 öffnet die Engine
  den Main Output einmal beim Start und schließt ihn nicht mehr,
  solange sie läuft. Der kleine Puffer vor dem Gerät lief früher etwa
  zweimal am Tag leer; die Engine öffnete das Gerät dann mit einer
  veralteten Geräteliste neu und brach entweder ab oder spielte auf
  ein anderes Gerät. Jetzt überbrückt eine kurze Stille einen solchen
  Moment, und der Puffer passt das Abspieltempo unhörbar an, damit er
  gefüllt bleibt. Falls Sie diese Anpassung je in Verdacht haben,
  setzen Sie die Maschinen-Einstellung
  `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_ADAPTIVE` auf `false` und starten
  Sie das Playout und danach Liquidsoap neu; der Ausgang bleibt dann
  mit einem festen Puffer offen.
- **Gerätepuffer.** Seit dem 27.11.2026 gibt die Engine dem Main
  Output einen Gerätepuffer von einer Sekunde. Ist die Engine für
  Bruchteile einer Sekunde beschäftigt, spielt die Soundkarte aus
  diesem Puffer weiter; mit dem früheren, viel kleineren Puffer beendete
  ein solcher Moment die Engine, und Streams, Aufnahme und Main Output
  setzten 10 bis 15 Sekunden aus. Der Main Output spielt dadurch etwa
  eine Sekunde später als vorher. Die Maschinen-Einstellung
  `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_LATENCY` ändert den Wert in
  Sekunden (0,05 bis 5); `default` stellt den kleinen Standardpuffer
  von PortAudio wieder her. Starten Sie danach das Playout neu; es
  startet Liquidsoap selbst neu.
- **Engine-läuft-nicht-Warnung.** Das Banner zeigt *Liquidsoap läuft
  nicht* oder *Liquidsoap startet ständig neu (Absturzschleife)*,
  wenn kein Engine-Prozess existiert oder bei jedem Scan ein neuer
  auftaucht. Lesen Sie die neueste
  `logs/liquidsoap-stdout-*.log`-Scheibe (meist das Main-Output-
  Gerät), beheben Sie die Ursache und starten Sie dann das Playout
  und danach Liquidsoap neu.

---

## 3. Soundkarte — Eingabegeräte

> **Hinweis (2026-10-20):** Die Liste der Eingabegeräte liegt nicht mehr
> auf dieser Seite. Das Aufnahmegerät eines Line-Ins wird im Line-In-Eintrag
> selbst gewählt (Bibliothek → Line-In → anlegen oder bearbeiten, siehe
> [LINE_IN.md](./LINE_IN.md)). Der Rest dieses Abschnitts beschreibt die
> frühere Liste zur Orientierung.

Die Liste zeigt jedes Audio-Eingabegerät, das die
Operator-Maschine exponiert (eingebaute Mikrofone,
USB-Mics, Mixer-Ausgänge, Line-In-Buchsen usw.). Das
Kontrollkästchen steuert, welche davon **Kandidaten** für
die Verwendung als benannte Line-Ins sind.

### Welche aktivieren

| Gerät | Ankreuzen? | Warum |
|---|---|---|
| **Studio-Mikrofon** | Ja | Der Grund, warum die meisten Stationen einen Line-In haben. |
| **Mixer-Ausgang** (XLR / TRS via Interface) | Ja | Der vollständige Studio-Mix als einzelne Quelle. |
| **Eingebautes Mikrofon** | Nur wenn verwendet | Abwählen unterdrückt es vom Line-In-Erstellungs-Dropdown, um versehentliche Auswahl zu vermeiden. |
| **Webcam-Mikrofon** | Nein (normalerweise) | Niedrige Qualität, wird oft versehentlich ausgewählt. |
| **Line-In-Buchse auf der Rückseite** (wenn nicht in Verwendung) | Nein | Dieselbe Unfall-Prävention. |

Ankreuzen / Abwählen **deaktiviert** das Gerät auf
OS-Ebene nicht — Windows sieht es weiterhin. RASTATIME
entfernt es nur aus dem Line-In-Erstellungs-Dropdown.

### Vom Eingabegerät zum benannten Line-In

Um ein Gerät als Scheduling-Quelle zu verwenden, erstellen
Sie einen benannten Line-In in der Bibliothek unter **Line
Inputs → + Neu** — seit dem 17.09.2026 ist dieser Dialog der
eine vollständige Editor (Name, Gerät, Kanäle); die
frühere Line-In-Sources-Sektion auf dieser Seite gibt es
nicht mehr.  Siehe [Line-In](./LINE_IN.md).

> **Operator-Tipp.** Ein Gerät muss hier *vor* dem
> Erscheinen im Geräte-Dropdown des Neuer-Line-In-Dialogs
> angekreuzt sein. Wenn Sie Ihr USB-Mikrofon im
> Line-In-Dialog nicht finden, ist der häufigste Grund,
> dass es auf dieser Seite nicht angekreuzt ist.

---

## 4. Standard-Ausgang für Cue / Monitor

Das Dropdown unter der Ausgabegeräte-Liste wiederholt den
Standard in Einzelzeilen-Form. Die Auswahl ist dieselben
Daten wie der Radio-Button oben; beide bleiben
synchronisiert.

(Operativ redundant; beibehalten für Ein-Klick-Auffindbarkeit
durch Operatoren, die an der Geräteliste vorbeiscrollen
und nach einer "Standard setzen"-Steuerung suchen.)

---

## 5. Importformat

*(Seit 2026-10-14.)*  Eine Checkbox: **Verlustfreies Audio (WAV, FLAC,
...) beim Import in MP3 mit 320 kbit/s umwandeln** — standardmäßig
**an**.  Sie gilt für jeden Weg, auf dem ein Track in die Bibliothek
kommt: Browser-Upload, lokaler Import-Ordner, FTP-Import und der
Massenimport-Befehl.  Klicken Sie auf **Save** (oben rechts oder unten);
der nächste Import folgt dem neuen Wert, ein Neustart ist nicht nötig.

Was der Import mit jeder Datei macht:

| Audio in der Datei | Was passiert |
|---|---|
| MP3, MP2, MP1, AAC in M4A / MP4, OGG Vorbis, Opus | Wird unverändert importiert — nie neu kodiert. |
| Rohes AAC (`.aac`) | Wird immer in eine `.m4a` umverpackt, **ohne** Neukodierung, ob die Checkbox an oder aus ist. Eine rohe AAC-Datei hat keinen Index, ihre Länge lässt sich nur schätzen (bei den geprüften Dateien etwa 2 s zu lang), und sie kann keine Tags tragen. |
| Windows Media Audio (`.wma`, verlustbehaftet oder verlustfrei) *(seit 2026-10-21)* | Wird immer in MP3 mit 320 kbit/s umgewandelt, ob die Checkbox an oder aus ist; Browser können WMA nicht abspielen, und es wäre das einzige nicht normalisierte Format in der Bibliothek.  Das Original wird nicht behalten. |
| Verlustfrei: WAV, FLAC, AU, Apple Lossless (ALAC) in M4A | Checkbox **an**: wird vor der Aufnahme in die Bibliothek in MP3 mit 320 kbit/s umgewandelt; das verlustfreie Original wird **nicht aufbewahrt**.  Checkbox **aus**: wird unverändert importiert. |

- **Es zählt das Audio, nicht die Endung.**  Eine `.m4a` mit Apple
  Lossless wird umgewandelt, eine `.wav` mit MP3-Daten nicht.
- **Tags und Cover wandern mit.**  Titel, Interpret, Album, Genre,
  Jahr, Tracknummer, Komponist, Copyright, Label, ISRC, BPM, Sprache,
  Kommentar, **Expiry**- und **Enable**-Datum, das **Land** und der **Media Type** werden
  in die MP3 geschrieben, ein
  eingebettetes JPEG- oder PNG-Cover bleibt erhalten.  Die Datei behält
  ihren Namen mit der neuen Endung (`Interview.wav` wird zu
  `Interview.mp3`); eine Datei ohne Titel-Tag zeigt diesen neuen Namen
  als Titel, wie jeder Upload ohne Tags.
- **Abtastrate und Kanäle.**  32, 44,1 und 48 kHz bleiben, wie sie
  sind; andere Raten (zum Beispiel 96 kHz) werden zu 44,1 kHz.  Mehr
  als zwei Kanäle werden auf Stereo heruntergemischt.
- **Gemessen nach der Umwandlung.**  Länge, Cue-Punkte, ReplayGain und
  Lautheit stammen aus der Datei, die in der Bibliothek landet.
- **Eine fehlgeschlagene Umwandlung kostet nie den Import**: Dann wird
  die Originaldatei unverändert importiert.
- Die Umwandlung läuft mit niedriger Priorität, damit ein großer Stapel
  dem Playout keine Rechenleistung wegnimmt; ein umgewandelter Track
  erscheint lediglich etwas später in der Bibliothek.
- **Podcast-Episoden werden nicht umgewandelt** — sie werden direkt in
  die Bibliothek heruntergeladen, ohne die Import-Analyse zu
  durchlaufen.

> **Warum es so funktioniert.**  Die Streams sind ohnehin verlustbehaftet,
> und eine FLAC- oder WAV-Datei braucht etwa drei- bis viereinhalbmal so
> viel Platz wie eine MP3 mit 320 kbit/s.  Der Rest der Bibliothek
> besteht aus MP3, und MP3 trägt das **Expiry**-Datum zuverlässig; in
> einer M4A verlieren es viele Programme.  Verlustbehaftetes Audio (MP3,
> AAC, Ogg Vorbis, Opus) bleibt unangetastet, weil das Umkodieren von
> einem verlustbehafteten Format in ein anderes nur Qualität kostet.
> Siehe ARCHITECTURE §23.57.

> **Vor dem 2026-10-14 importierte Tracks.**  Verlustfreie Dateien, die
> bereits in der Bibliothek lagen, wandelt ein Techniker einmalig mit
> dem Befehl `convert_lossless` um (zuerst ein Probelauf; ein Track, der
> gerade läuft oder in den nächsten sechs Stunden eingeplant ist, wird
> übersprungen, und während die Medienbibliothek umzieht, wird nichts
> umgewandelt).  Der Track behält seine ID, seinen Platz in Playlists
> und Sendungen und seinen Cue In; die Lautheit wird an der MP3 neu
> gemessen.

> **Wie es unter der Haube funktioniert.**  Die Einstellung ist der
> `cc_pref`-Schlüssel `convert_lossless_to_mp3` (fehlt = an).  Die
> Web-Anwendung schickt sie mit jeder Import-Nachricht an den Analyzer
> (`options.convert_lossless`); dessen Schritt `convert_format` läuft
> direkt nach dem Lesen der Tags.  Ein umgewandelter Track behält die
> md5 seines Originals in `cc_files.source_md5`, damit der Massenimport
> dieselbe WAV- oder FLAC-Datei weiterhin als bereits importiert
> erkennt.  Nur der Massenimport prüft die md5 überhaupt; Upload-Seite
> und Import-Ordner haben das nie getan.  Seit 2026-10-16 importiert
> `bulk_import --allow-duplicates` eine solche Datei trotzdem (gleiche
> Audiodaten, andere Tags), statt sie zu überspringen.  Seit 21.11.2026
> ersetzt `--allowed-extensions` die Liste der Dateitypen
> (`--allowed-extensions mp3,flac` importiert nur MP3 und FLAC); ohne
> die Option wird jeder Typ importiert, den auch der Upload annimmt.

---

## 6. Lokaler Import-Ordner

Der lokale Import-Ordner ist ein Verzeichnis auf der
Operator-Maschine, das der Analyzer auf neue Dateien
überwacht. Alles, was in den Ordner abgelegt wird, wird
beim nächsten Analyzer-Poll-Zyklus (standardmäßig alle
60 s) automatisch in die Bibliothek importiert.

**Massenimport: Duplikate importieren erlauben** (Kontrollkästchen unter dem Ordnerpfad, seit
2026-10-16, gespeichert mit dem **Save** der Seite seit 2026-10-27).  Es ist die Vorgabe für
den Massenimport über die Kommandozeile (`bulk_import`): aus, eine
Datei, deren md5 - oder die md5 ihres verlustfreien Originals - bereits
in der Bibliothek steht, wird übersprungen; an, sie wird als zweiter
Titel importiert, zum Beispiel dieselben Audiodaten mit anderen Tags.
Die Upload-Seite und dieser Import-Ordner prüfen nie auf Duplikate, für
sie ändert das Kästchen nichts.  Der Schalter `--allow-duplicates`
schaltet es für einen einzelnen Lauf ein.

### Den Ordner konfigurieren

| Feld | Hinweise |
|---|---|
| **Ordnerpfad** | Ein absoluter Pfad auf der Operator-Maschine. Muss existieren und vom RASTATIME-ANALYZER-Dienst lesbar sein. Standard: `C:\rastatime\import\`. Leer lassen, um die Funktion zu deaktivieren. |
| **Zuletzt gescannt** | Wann der Analyzer zuletzt einen Scan + Zusammenfassung des Ergebnisses ausgeführt hat. Aktualisieren Sie die Seite, um das Neueste zu sehen. |

Die Schaltfläche **Jetzt scannen** löst einen sofortigen
Scan aus, ohne auf den 60-s-Poll zu warten. Verwenden Sie
sie nach dem Ablegen eines Batches in den Ordner, um ohne
Verzögerung zu importieren.

### Wie Dateien verarbeitet werden

Der Scanner läuft alle 5 Minuten (und sofort bei **Scan Now**).  Für
jede Datei, die direkt im Ordner liegt:

1. **Nicht-Audio-Dateien werden übersprungen** und bleiben liegen —
   der Scanner nimmt nur Audiodateien (`mp3`, `wav`, `m4a`, `mp4`,
   `flac`, `ogg`, `oga`, `aac`, `opus`, `mp2`, `mp1`, `au`; seit
   2026-10-14 genau die Liste, die der Browser-Upload annimmt).  Die
   Statuszeile meldet sie als „non-audio files left alone".
2. **Noch nicht zur Ruhe gekommene Dateien bleiben für später (seit
   17.09.2026).**  Eine in den letzten 60 Sekunden veränderte Datei
   wird womöglich noch geschrieben (langsame Kopie, FTP-Upload); die
   Statuszeile meldet sie als „still being copied", ein späterer
   Durchlauf nimmt
   sie mit.
   Eine Datei, deren Änderungsdatum in der Zukunft liegt (manche
   Quellen stempeln Dateien mit dem Sendedatum, und das Kopieren
   behält dieses Datum), wird stattdessen ab dem Zeitpunkt gemessen,
   an dem sie im Ordner angekommen ist (seit 07.11.2026); vorher
   wartete sie bis zu diesem Datum.  Lässt sich dieser Zeitpunkt
   nicht lesen, meldet die Statuszeile die Datei als
   „with a modification date in the future".
3. Jede ruhende Audiodatei geht an die **Standard-Upload-Pipeline**:
   ein Bibliothekseintrag wird angelegt, die Datei wird in den
   `organize`-Bereich der Bibliothek **verschoben** (nicht kopiert),
   und der Analyzer übernimmt — Metadaten lesen, Umwandlung gemäß
   **Importformat** (Abschnitt 5), Abspielbarkeits-Prüfung, endgültiger
   Platz in der Bibliothek.  Ab da verhält sie sich genau wie eine über
   die Web-Oberfläche hochgeladene Datei.
4. **Schlägt die Übergabe fehl, wird die Datei in den Unterordner
   `_failed`** des Import-Ordners verschoben (seit 2026-10-14; bis
   dahin wurde sie gelöscht).  Sie behält dort ihren relativen Pfad
   (`Album/Song.wav` wird zu `_failed/Album/Song.wav`; ist der Name
   belegt, kommt eine Nummer dazu: `Song (2).wav`).  Der Scanner schaut
   nie in `_failed`, eine kaputte Datei wird also nicht bei jedem Scan
   erneut versucht — und eine abgewiesene Datei wird nie gelöscht.
   Scheitert sogar das Verschieben, bleibt die Datei, wo sie ist, und
   der nächste Scan versucht es erneut.

Der Ordner leert sich also nach jedem Durchlauf von Audiodateien —
bei Erfolg in die Bibliothek verschoben, bei Fehlschlag nach
`_failed`.  Nicht-Audio-Dateien bleiben.  Die Statuszeile nennt, wie
viele Dateien nach `_failed` gingen („2 failed (moved to _failed)").

### Unterordner und große Mengen (seit 2026-10-08)

Unterordner werden **durchlaufen**: Jede Audiodatei im Import-Ordner
und in jedem Unterordner wird importiert, Ordner für Ordner in
Pfadreihenfolge; ein Unterordner, den die Verschiebungen leer
zurücklassen, wird entfernt.  Ausnahme ist der Unterordner `_failed`:
Er wird nie durchlaufen und nie entfernt.  Die Ordnerstruktur wandert
nicht in die Bibliothek (sie ordnet Dateien nach ihren Metadaten),
taggen Sie die Dateien also vor dem Kopieren.

Ein Scan übergibt außerdem nichts, solange noch **300 oder mehr
Dateien** beim Analyzer anstehen (er verarbeitet etwa eine Datei pro
Sekunde); die Statuszeile zeigt diese Warteschlange.  So bleiben der
Bibliothek Zeilen erspart, die so lange warten, dass die stündliche
Aufräumaufgabe sie als fehlgeschlagen markiert.

Ein Scan übergibt höchstens **300 Dateien** und hält nach **20
Sekunden** an; der Rest wartet auf den nächsten Lauf (alle 5 Minuten
oder **Scan Now**), die Statuszeile nennt die Zahl der wartenden
Dateien.  So bleibt ein Scan innerhalb des PHP-Zeitlimits - ein
mitten im Verschieben abgebrochener Scan hinterließ früher eine halbe
Datei.  Der Analyzer arbeitet die Warteschlange danach Datei für Datei
ab; auf dieser Maschine braucht eine vierminütige MP3 etwa
1.1 s (Probe mit 50 Dateien, 2026-10-08), rechnen Sie also mit
rund 3.000 Titeln pro Stunde von Anfang bis Ende und für 20.000 Titel
mit etwa sieben Stunden.  Legen Sie den Import-Ordner auf dasselbe Laufwerk wie
die Mediathek (das Verschieben ist dann sofort und atomar), setzen Sie
vorher *Track Type Upload Default* (der Besitzer braucht keine
Einstellung: Hintergrund-Importe gehören dem ersten Administrator,
Scan-Now-Importe Ihnen) und kopieren Sie in Tranchen von einigen
tausend Dateien.

### Besitz

Bei **Scan Now** gehören die importierten Dateien dem Operator, der
den Knopf gedrückt hat.  Dateien aus dem Hintergrund-Scan gehören dem
ersten Administrator-Konto.

> **Wie es unter der Haube funktioniert.**  Der Scanner ist der
> `LocalImportScanTask` im Task-Manager des Legacy-PHP-Frontends: Er
> reitet auf normalen Web-Anfragen mit, läuft höchstens alle 300 s
> und aktualisiert die `cc_pref`-Schlüssel `local_import_last_run`
> und `local_import_last_status` (die Statuszeile auf dieser Seite).
> Siehe ARCHITECTURE §23.12 und, für den Ordner `_failed` und die
> gemeinsame Endungsliste, §23.57.

### Import vom FTP-Server

Unter dem Import-Ordner sitzt eine zweite Import-Quelle (seit
17.09.2026): RASTATIME holt alle 5 Minuten (oder sofort mit **Fetch
now**) Audiodateien von einem FTP-, FTPS- oder SFTP-Server und führt
sie durch den Import-Ordner oben — der dafür konfiguriert sein muss.
Aktivieren Sie die Checkbox, tragen Sie Server, Port (leer =
Protokoll-Standard), Konto und den **absoluten** entfernten Ordner
ein, dann **Save**.

- **Briefkasten-Semantik.**  Nach einem verifizierten Download wird
  die entfernte Datei gelöscht — das Konto braucht Löschrecht.
  Scheitert das Löschen, wird die Datei trotzdem importiert und der
  Status warnt, weil der nächste Zyklus sonst ein Duplikat holt.
- **Laufende Uploads sind sicher.**  Eine Datei wird erst geholt,
  wenn ihre Größe über zwei Prüfungen hinweg mindestens eine Minute
  unverändert war, und nach dem Download wird die Größe erneut
  verglichen.  Bis dahin zählt der Status sie als „settling".
- **Nicht-Audio-Dateien bleiben auf dem Server.**  Geholt werden nur
  die Audio-Endungen des Import-Ordners.  Ein entfernter Eintrag namens
  `_failed` bleibt unberührt.
- **Bevorzugen Sie FTPS oder SFTP** — Klartext-FTP überträgt das
  Passwort unverschlüsselt.  Das Passwort liegt wie die anderen
  Dienst-Passwörter in der Einstellungs-Datenbank, damit die
  Abholung unbeaufsichtigt anmelden kann; die Seite zeigt es nie
  wieder an.
- Jeder Zyklus startet höchstens eine Minute lang neue Downloads;
  was darüber hinausgeht, nimmt der nächste Zyklus mit („left for
  the next run" im Status).

---

## 7. Speicherort der Medienbibliothek

Seit dem 16.09.2026 ist der Ordner, in dem die Medienbibliothek liegt
(importierte Titel, Cover, Show-Bilder), eine Einstellung auf dieser
Seite und keine Zeile in `rastatime.conf` mehr. Die Konfigurationsdatei
liefert nur den Anfangswert; sobald Sie die Bibliothek einmal verschoben
haben, gilt die Einstellung.

Der Abschnitt zeigt den **aktuellen Speicherort**, woher der Wert
stammt (Einstellung oder Konfigurationsdatei), die Zahl der Dateien und
die Größe der Bibliothek. So verschieben Sie sie:

1. Geben Sie den **neuen Speicherort** ein - einen absoluten Pfad auf
   einem lokalen Laufwerk dieses Rechners, zum Beispiel `D:\stor`. Der
   Ordner wird bei Bedarf angelegt. Netzlaufwerke werden nicht
   unterstützt.
2. Klicken Sie auf **Prüfen**. RASTATIME bestätigt, dass es dort
   schreiben kann und dass genug freier Platz vorhanden ist (die
   Bibliothek plus zehn Prozent).
3. Klicken Sie auf **Bibliothek verschieben** und bestätigen Sie. Ein
   Fortschrittsbalken begleitet die Kopie.

Was während des Verschiebens passiert:

- Stream, Sendeplan, Aufnahmen und der lokale Monitor laufen weiter;
  nichts sendet direkt aus dem Bibliotheksordner, das Playout spielt
  aus seinem Cache.
- Importe pausieren: Uploads, die Prüfung des lokalen Import-Ordners,
  Podcast-Downloads und Bild-Uploads lehnen mit einer kurzen Meldung
  ab, bis der Umzug fertig ist.
- RASTATIME kopiert die Bibliothek mit robocopy, prüft dann, dass jede
  Datei in der richtigen Größe angekommen ist und dass jeder Titel der
  Datenbank am neuen Ort gefunden wird. Erst dann schaltet es die
  Einstellung um. Web-Anwendung und API folgen sofort, das Playout beim
  nächsten Aktualisieren des Sendeplans (innerhalb von zwei Minuten).
- Die **bisherige Kopie bleibt auf der Platte**. Löschen Sie sie
  selbst, sobald Sie zufrieden sind - und nur ihren Inhalt, nicht den
  in `rastatime.conf` genannten Ordner, weil die Web-Anwendung beim
  Start prüft, dass dieser Ordner existiert.

Startet der Dienst RASTATIME-API während einer laufenden Kopie neu,
zeigt der Abschnitt den Umzug als *unterbrochen*. Geben Sie dasselbe
Ziel erneut ein und verschieben Sie noch einmal: Die Kopie setzt dort
fort, wo sie stehen blieb, bereits kopierte Dateien werden übersprungen.
**Umzug abbrechen** stoppt eine laufende Kopie; das bisher Kopierte
bleibt am Ziel, ein späterer Umzug setzt darauf auf.

Sollte der eingestellte Speicherort einmal fehlen oder schreibgeschützt
sein - eine nicht eingebundene Platte, ein umbenannter Ordner - zeigt
das Dashboard-Banner *Media library location … is missing*, bis er
wieder da ist.

---

## 8. Aufnahme-Ordner (verwandt)

Einstellungen → Lokale Maschine hat **zwei** Aufnahme-Ausgabe-
Ordner:

### Show Recording

Wohin [Aufnahme pro Sendung](./RECORD_PER_SHOW.md) eine Datei je
als „Aufnahme" markierter Sendung schreibt. *(Umbenannt von
„Recording Folder", als die 24/7-Aufnahme dazukam — 2026-06-06.)*

Standard: `C:\rastatime\recordings\`.

**Format** und **Bitrate (kbps)** *(seit 2026-10-18)*: MP3
(Standard) / AAC / OGG Vorbis / Opus, 96–320 kbps (Standard 320).
Das Playout übernimmt eine Änderung im nächsten ruhigen Moment
(oder an der nächsten Titelgrenze); bereits geschriebene Dateien
behalten ihr Format, neue Dateien bekommen die passende Endung.

**Dateiname** und **Monats- und Wochentagsnamen** *(seit 2026-12-17)*:
wie die Aufnahmedateien heißen - eine Vorlage aus Blöcken wie
`{YYYY}`, `{MMMM}`, `{hh12}` oder `{show}` mit freiem Text dazwischen,
eingefügt mit den Knöpfen unter dem Feld, dazu die Sprache der
Monats- und Wochentagsnamen.  Eine Vorschau zeigt das Ergebnis für
ein Beispiel und für die nächste aufgenommene Episode.  Vorgabe:
`{YYYY}-{MM}-{DD} {hh}-{mm}-{ss} - {show}`.  Ein schon vorhandener
Name bekommt ` (2)` - nichts wird überschrieben.  Einzelheiten in
[Record-per-Show, Abschnitt 3.1](./RECORD_PER_SHOW.md).  API und
Playout brauchen nach dem Update einen Neustart.

**Fertige Aufnahmen kopieren nach** *(seit 2026-11-14)*: ein zweiter
Ordner, üblicherweise auf einem Netzlaufwerk, in den jede fertige
Sendungsaufnahme einmal kopiert wird, etwa zwei Minuten nach der Sendung
- alle in einen Ordner, Dateiname unverändert, dort wird nie etwas
gelöscht.  Geben Sie einen Netzwerkpfad an
(`\\server\freigabe\ordner`), keinen verbundenen
Laufwerksbuchstaben.  Benötigt die Windows-Aufgabe
RASTATIME-RecordingCopy unter einem Konto, das in den Ordner schreiben
darf; die Zeile unter dem Feld zeigt ihre letzte Meldung.  Details und
der Registrierbefehl in
[Record-per-Show, Abschnitt 4](./RECORD_PER_SHOW.md).  Leer = aus.

**Original nach dem Kopieren löschen** *(seit 2026-12-06, standardmäßig
aus)*: entfernt eine Aufnahme aus dem Aufnahmeordner, sobald ihre Kopie
zurückgelesen und als identisch befunden wurde (Prüfsumme), frühestens
zehn Minuten nach der Sendung und - bei eingeschaltetem
**Sendungsaufnahmen in die Bibliothek kopieren** - erst, wenn ihre
Bibliothekskopie existiert.  Eine Aufnahme, die sich nach dem Kopieren
geändert hat, wird nie gelöscht.  Aufnahmen sind nicht Teil des
Backups: Ist die Option eingeschaltet, bleiben nur die Kopien.  Details
in [Record-per-Show, Abschnitt 4](./RECORD_PER_SHOW.md).

**Aufnahmestart (s)** *(seit 2026-11-13)*: Sekunden, um die die
Aufnahme einer Sendung später (positiv) oder früher (negativ) beginnt
**und** endet als die Sendung selbst, von -60 bis 60 mit einer
Nachkommastelle; Standard 0.  Verwenden Sie den Wert, wenn eine Quelle
verzögert im Mix ankommt: Der Line Input hat eine Aufnahmeverzögerung
von einigen Sekunden, mit 0 beginnt die Datei daher mit dem Ende des
vorherigen Programms, und die letzten Sekunden der Sendung fehlen.
Start und Ende verschieben sich gemeinsam - die Aufnahme behält die
Länge der Sendung, und zwei aufgezeichnete Sendungen hintereinander
übergeben weiterhin im selben Moment.  Der Dateiname behält die
Startzeit der Sendung.  Gespeichert wird mit dem **Save** der Seite;
das Playout liest den Wert mit der nächsten Aktualisierung des
Sendeplans (nach dem Speichern sofort).  API und Playout brauchen nach
dem Update einen Neustart.

**Sendungsaufnahmen in die Bibliothek kopieren** *(seit 2026-10-19)*:
Ist das Kästchen gesetzt, wird von jeder fertigen Sendungsaufnahme
eine getaggte Kopie in die Bibliothek importiert (Track-Typ
„Recordings", Titel `<Sendung> <Datum Uhrzeit>`, verknüpft mit der
Episode); die Datei im Aufnahmeordner bleibt unverändert.
Details in [Record-per-Show, Abschnitt 3.6](./RECORD_PER_SHOW.md).
Gespeichert wird mit dem **Save** der Seite; das
Playout braucht nach dem Update einen Neustart, danach wirkt der
Schalter sofort.

### 24/7 Recording Folder

Wohin die durchgehende [24/7-Aufnahme](./RECORD_PER_HOUR.md) eine
Datei pro Uhr-Stunde schreibt (plus ein `.cues.json`-Cue-Sidecar),
unabhängig von Sendungen. Aktivieren, Format / Bitrate wählen und
ein Auto-Lösch-Fenster setzen Sie direkt in diesem Abschnitt.
Halten Sie ihn **getrennt** vom Show Recording Folder, damit das
Retention-Aufräumen nie Per-Sendung-Dateien anfasst. Der Ordner
wird beim Speichern angelegt, falls noch nicht vorhanden.

**Split every** *(seit 2026-12-17)*: 60 (Standard), 30, 15 oder 10
Minuten - wie lang eine Datei ist.  Die Dateien beginnen nach der
Uhr (14:00, 14:15, ...) und heißen nach ihrem Beginn,
`<YYYY-MM-DD HH-MM>`.  Eine Änderung gilt ab der ersten vollen
Stunde mindestens zehn Minuten nach dem Speichern (die Zeile unter
dem Feld sagt, ab wann) und braucht keinen Neustart.  Kürzere Stücke
kommen nach dem Ende einer Sendung früher im Kopierordner und beim
Nachhör-Export an; mit eingeschaltetem Export eine Länge unter 60
Minuten zuerst mit der RASTAREWIND-Seite abstimmen.  Details in
[24/7-Aufnahme, Abschnitt 3.1](./RECORD_PER_HOUR.md#31-split-every-seit-2026-12-17).

**Fertige Stunden kopieren nach** *(seit 2026-12-06)*: ein zweiter
Ordner, üblicherweise auf einem Netzlaufwerk, in den jede fertige
Stunde (Audio und Cue-Sidecar) einmal kopiert wird, etwa zwei Minuten
nach der Stunde - in ihren Tagesordner, Dateinamen unverändert, dort
wird nie etwas gelöscht.  Es gelten dieselben Regeln und dieselbe
Windows-Aufgabe RASTATIME-RecordingCopy wie bei der Kopie der
Sendungsaufnahmen oben.  **Original nach dem Kopieren löschen**
(standardmäßig aus) entfernt eine Stunde aus dem 24/7-Ordner, sobald
ihre Kopie zurückgelesen und als identisch befunden wurde, frühestens
zehn Minuten nach der Stunde.  Details in
[24/7-Aufnahme, Abschnitt 6.5](./RECORD_PER_HOUR.md).  Leer = aus.

### Catch-up Export (RASTAREWIND) *(seit 2026-12-06)*

Direkt unter dem Abschnitt der 24/7-Aufnahme: sendet jede fertige
Stunde der 24/7-Aufnahme per SFTP an den Nachhör-Player RASTAREWIND -
Audio, eine Meta-Datei mit Größe und Prüfsumme, die reduzierte
Cue-Datei und einen Datenauszug mit Sendungen, Episoden und dem
Sendeprotokoll.  Felder: SFTP-Server und Port, Benutzername,
Eingangsordner, Host-Key-Fingerabdruck, **Zeitfenster (Tage)** (heute plus
1-60 volle Tage davor, Standard 7) und eine Upload-Grenze.
**Schlüsselpaar erzeugen** erzeugt den SSH-Schlüssel auf dieser Maschine und
zeigt den öffentlichen Schlüssel für den Betreiber von RASTAREWIND; der
private Schlüssel wird nie angezeigt.  Der Export läuft im Dienst
RASTATIME-WORKER; die Zeile unter **Aktivieren** zeigt seinen letzten
Lauf.  Unter **Bilder** senden zwei Kästchen, beide anfangs aus,
zusätzlich die Sendungsbilder mit dem Senderlogo und die Cover der
gespielten Tracks *(seit 2026-12-10)*.  **Statistics** holt die
Hörzahlen von RASTAREWIND für Analytics → Listen Again (Nachhören)
*(seit 2026-12-10)*.  **Tage voraus** (0-60, 0 = aus) nennt auch die
geplanten Episoden, damit der Player sagen kann, wann eine Sendung das
nächste Mal läuft *(seit 2026-12-22)*.  Details in
[24/7-Aufnahme, Abschnitt 6.6](./RECORD_PER_HOUR.md#66-nachhör-export-an-rastarewind-seit-2026-12-06).

Keiner der Ordner ist ein Kandidat für die Bibliothek — Aufnahmen
sind eigenständige Dateien zum Download / Archiv, nicht
automatisch importiert. Um eine Aufnahme als Track zurück in die
Bibliothek zu legen, ziehen Sie sie manuell in den lokalen
Import-Ordner.

> **Änderungen durch Neustart des Playout-Dienstes anwenden.** Die
> Recorder-Einstellungen werden beim Start in das Liquidsoap-
> Skript eingebacken; starten Sie nach einer Änderung also
> **RASTATIME-PLAYOUT** neu (der Save-Dialog erinnert daran). Nur
> die 24/7-Werte **Delete after (days)** und **Split every** wirken
> ohne Neustart.

---

## 9. Häufig gestellte Fragen

### "Mein USB-Mikrofon erscheint in Windows, aber nicht in RASTATIME."

Drei Dinge zu prüfen:

1. Das Mikrofon ist auf der Eingabegeräte-Liste auf dieser
   Seite **angekreuzt**.
2. Der `RASTATIME-API`-Dienst läuft und der
   `/api/v2/audio/devices`-Endpunkt gibt das Mikrofon
   zurück — testen Sie mit
   `curl http://localhost:8765/api/v2/audio/devices`.
3. Der Windows-Audio-Treiber erlaubt weiterhin
   Eingangszugriff (einige Windows-Updates setzen dies
   zurück; prüfen Sie Einstellungen → Datenschutz →
   Mikrofon).

### "Lokaler Import-Ordner importiert nichts."

Diagnose-Reihenfolge:

1. Der Ordnerpfad ist korrekt und existiert.
2. Das Web-Frontend läuft (`RASTATIME-APACHE`) — der Scanner
   reitet auf Web-Anfragen mit, **Zuletzt gescannt** rückt also
   nur vor, solange die Oberfläche Verkehr sieht.  **Scan Now**
   erzwingt einen Durchlauf.
3. Eine in den letzten 60 Sekunden veränderte Datei zählt als
   „still being copied" — eine Minute warten und erneut scannen.
   Eine Datei mit einem Änderungsdatum in der Zukunft zählt ab dem
   Zeitpunkt, an dem sie im Ordner angekommen ist.
4. „N failed (moved to _failed)" in der Statuszeile heißt: die
   Übergabe schlug fehl, und die Datei liegt jetzt im Unterordner
   `_failed` (siehe nächste Frage).  Prüfen Sie die Datei in einem
   anderen Player und suchen Sie den Grund in `logs\legacy.log`; für
   den fertigen Import muss der Dienst `RASTATIME-ANALYZER` laufen.

### "Was mache ich mit den Dateien in `_failed`?"

Jede Datei dort ließ sich nicht an die Bibliothek übergeben.  Suchen
Sie ihren Namen in `logs\legacy.log`, um den Grund zu sehen, prüfen
Sie sie in einem anderen Player, reparieren oder exportieren Sie sie
bei Bedarf neu und verschieben Sie sie zurück in den Import-Ordner —
irgendwohin außerhalb von `_failed`; der nächste Scan importiert sie.
Löschen Sie, was Sie nicht mehr brauchen: RASTATIME leert `_failed`
nie selbst.

### "Ich habe eine WAV- oder FLAC-Datei importiert, und die Bibliothek zeigt eine MP3."

Das ist die Einstellung **Importformat** (Abschnitt 5): Verlustfreie
Dateien werden beim Import in MP3 mit 320 kbit/s umgewandelt, das
verlustfreie Original wird nicht aufbewahrt.  Um verlustfreie Dateien
unverändert zu importieren, nehmen Sie das Häkchen heraus und klicken
Sie auf **Speichern**, *bevor* Sie sie importieren.

### "Warum verschieben und nicht kopieren im lokalen Import-Ordner?"

Ein kopierbasierter Workflow hinterlässt dem Operator zwei
Kopien jeder importierten Datei und keine klare
Eigentümerschaft. Ein verschiebungsbasierter Workflow
garantiert, dass die Datei nach dem Import an genau einem
Ort ist. Operatoren, die das Original behalten möchten,
sollten eine Kopie in den Import-Ordner ablegen, nicht das
Original.

### "Kann der lokale Import-Ordner auf einer Netzwerkfreigabe sein?"

Ja, mit zwei Vorbehalten:

- Die Freigabe muss an dem Pfad gemountet sein, den
  RASTATIME sieht (z.B. `Z:\import\`). UNC-Pfade
  `\\server\share\import` sind *nicht* zuverlässig mit
  NSSM-gestarteten Diensten unter Windows.
- Das RASTATIME-ANALYZER-Dienstkonto muss Lese- +
  Schreib- + Lösch-Berechtigung auf der Freigabe haben.

### "Kann ich mehrere lokale Import-Ordner haben?"

Nein. Der Poller scannt ein konfiguriertes Verzeichnis.
Wenn Sie mehrere Drop-Punkte benötigen, mounten Sie sie
alle unter einer einzelnen Wurzel (z.B. `Z:\imports\` mit
Unterverzeichnissen für jede Quelle).

### "Was ist der Unterschied zwischen dem lokalen Import-Ordner und der Upload-Schaltfläche?"

| | Upload-Schaltfläche | Lokaler Import-Ordner |
|---|---|---|
| Herkunft | Browser-seitig | Server-seitiges Dateisystem |
| Am besten für | Eine oder zwei Dateien | Batches vieler Dateien |
| Timeout | Browser kann bei großen Batches Timeout | Kein Timeout (server-seitiger Poller) |
| Besitz | Eingeloggter Benutzer | Konfigurierter Standard-Besitzer |

### "Beeinflusst die Ausgabegerät-Auswahl, was Hörer hören?"

Nein. Das Ausgabegerät auf dieser Seite ist der **Monitor- /
Cue**-Ausgang. Hörer hören den
[Streams](./STREAMS.md)-Ausgang, der an Icecast gesendet
wird und unabhängig von diesem Gerät ist.

---

## Wohin als Nächstes

* [Line-In](./LINE_IN.md) — ein angekreuztes Eingabegerät
  in ein benanntes, einplanbares Bibliotheks-Item
  verwandeln.
* [Bibliothek](./LIBRARY.md) → §2 — Alternativen zum
  lokalen Import-Ordner (Browser-Upload, Podcast-
  Abonnement).
* [Streams](./STREAMS.md) — der hörer-seitige Audio-
  Ausgang.
* [`docs/operator/DEVICE_MISSING.md`](../../operator/DEVICE_MISSING.md)
  — wenn ein zuvor konfiguriertes Gerät verschwindet.
