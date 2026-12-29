# RASTATIME — Feature Backlog

> Evaluierte aber noch nicht implementierte Features, sortiert
> nach Status.  Wird über Sessions hinweg gepflegt.
>
> **Status-Marker:**
> - 🟢 **GO** — Operator hat oder gibt Go; Vorbedingungen erfüllt
> - 🟡 **DEFER** — empfohlen aber zu späterem Zeitpunkt (oder mit Vorbedingungen)
> - 🔴 **HOLD** — nicht empfohlen oder grundsätzliche Vorklärung nötig
> - 💡 **IDEA** — Future-Idee, noch nicht evaluiert
> - ✅ **DONE** — gebaut und abgenommen; bleibt als Beleg stehen (Datum + Commit in der Überschrift)

---

## ⏭️ Als Nächstes (Operator-Festlegung 2026-11-23)

Vom Operator nach der Backlog-Durchsicht am 2026-11-23 als nächste Punkte genannt.  Jeder Punkt
bekommt vor dem Bau die Evaluierung (sechs Punkte + Risiko) und ein Go.

| # | Punkt | Stand |
|---|-------|-------|
| 1 | ~~Geplanter Liquidsoap-Neustart an der Titelgrenze kennt keinen DJ~~ | ✅ A + B GEBAUT 2026-11-30 (Go des Operators, §23.141, ARCHITECTURE 0.174): Start nach STOP_PENDING + kein geplanter Neustart, solange ein DJ verbunden ist; wirksam nach dem PLAYOUT-Neustart (Eintrag „Geplanter Liquidsoap-Neustart an der Sendungsgrenze“) | Abnahme beim nächsten geplanten Neustart |
| 2 | ~~Firewall-Wächter (d) + (c)~~ | ✅ GEBAUT 2026-12-06 (Go des Operators: (d) Wiederholung zählt einmal, (c) 1 h; §23.147); LIVE seit PLAYOUT-Neustart 2026-12-06 14:55 (Wächter-Teil seit 10:52), Abnahme beim nächsten echten Fall |
| 3 | Off-Air-Text darf in Webstream-Slots gar nicht erscheinen - auch nicht 0-2 s | ✅ Nachprüfung 2026-12-23: seit 2026-11-27 nicht mehr aufgetreten (0 Anzeigen bei 260 Webstream-Starts); nichts zu bauen, Variante B bleibt bereit |
| 4 | Laufendes abschließen: ~~Abnahme DJ-Eingangspegel (§23.129) Di 2026-11-24 09:45~~ ✅ bestanden 2026-11-24 (-16,8 LUFS statt -9,0); ~~Probezeit „Sendeplan läuft unter dem DJ“ (§23.122)~~ ✅ ausgewertet 2026-11-29 (11 Sitzungen, alle `in step`), Go 2026-11-30: Standard, Variable nur noch Notschalter | erledigt 2026-11-30, wirksam nach PLAYOUT-Neustart |
| 5 | ~~Externe Mountpoints in Analytics → Listener Stats (Teil 2 der Evaluierung vom 2026-12-02)~~ | ✅ GEBAUT 2026-12-02 (Go des Operators, §23.144, ARCHITECTURE 0.177); in Betrieb seit 2026-12-02 14:35 (Relays abgezogen, beide externen Mounts OK) |

---

## 📋 Arbeitsreihenfolge (Operator-Festlegung 2026-09-02)

Verbindliche Abarbeitungsreihenfolge, vom Operator am 2026-09-02
festgelegt.  Jeder Punkt bekommt vor Implementierung die
6-Punkte-Evaluierung + explizites Go (siehe Projektregeln).

| # | Punkt | Sektion |
|---|-------|---------|
| 1 | ✅ Tascam-Ausgänge als lokales Monitoring | **DONE 2026-09-03** (`6464b17`) — Main-Output-Setting wirkt jetzt |
| 2 | ✅ Crossfade-Paket | **DONE 2026-09-27** — als „Show-Grenzen-Crossfade" gebaut (Operator-Go 2026-09-27): Track- und Show-Crossfade getrennt einstellbar, Show-Wert prägt Eingangswechsel, Titel-Attribut „No Fade during Crossover" (Migrationen 0059/0060; erst „Exclude from Crossover", gleicher Abend verfeinert: Überlapp bleibt, markierter Titel blendet nicht) ersetzt die 8-s-Regel, Fade-In/Out-Felder ausgeblendet; dabei den Butt-Splice des bisherigen Crossfades gefunden und behoben (Push vor Skip, Queue-Ahead).  Details CHANGELOG 27.09.; die 🟡-Items „Per-Track Crossfade" + „Frontend-Settings Fade" damit erledigt |
| 3 | ✅ CSRF-Token-Rotation entschärfen | **DONE 2026-09-10** — Rotation war wirkungslos (Session bereits schreibend geschlossen), Prüfung gehärtet (`7f51156`) |
| 4 | ✅ `getSqlTypes()`-Cast (DATETIME → PG) | **DONE 2026-09-10** — `datetime` → `timestamp` (`cdc8f0b`) |
| 5 | ✅ Show-Shift bei Overbook | **DONE 2026-09-27** — Filler-Erweiterung gebaut, zwei Live-Proben bestanden, zwei Juni-Bugs dabei gefunden und behoben (Marker `delayed_start_from` via Migration 0058, ganze Sekunden); Details CHANGELOG 27.09. |
| 6 | ✅ Seamless Bus-Mix | **CLOSED 2026-09-11** — alle drei Symptome durch die Liquidsoap-Migration erledigt (Belege im Item) |
| 7 | ✅ Storage-Umbau (Root → D:\stor) | **DONE 2026-09-16** — Stufe 1 flach/relativ (`6059dc4`), Stufe 2 Speicherort als Local-Machine-Einstellung mit Umzugs-Job (`c0b3c70`), Umzug nach D:\stor per UI abgenommen 09:43 |
| 7a | ✅ Cue-Marker-Test: 24/7-Aufnahme einschalten (Settings → Local Machine), Cue-Datei prüfen | **DONE 2026-09-16** — zwei Test-Shows 09:55–10:05 über die Stundengrenze: Paare mit Item-Kennung, kein überzähliger End-Marker, Offsets stimmen (Belege im Item „Cue-Marker-Test") |
| 8 | ✅ Stream-Metadaten (Stream Label, Off Air, Show-Namen) | **DONE 2026-09-13** — Off-Air-Text bei Stille, Stream Label wirkt, Webstream-Titel durchgereicht (`b997a7a`); live abgenommen 2026-09-13/14 (Datei-Show und Webstream-Show) |
| 9 | ✅ Recording-Loss bei Latency-Catchup | **CLOSED 2026-09-16** — Beobachtungsfrist bis 15.09. sauber: Catchups seit 06.09. einstellig pro Tag, seit 13.09. keine; 24/7-Stundendateien vom 16.09. exakt 3600 s (Belege im Item) |
| 10 | ✅ Backup/Restore via UI | **DONE 2026-09-17** — Stufe 1 (Manual, abgenommen 10:20), Stufe 2 (Media-Spiegel, abgenommen 15:31), Stufe 3 (Auto via Task Scheduler + Restore-Hinweis); Aufgaben-Registrierung durch den Operator offen — Details im Item |
| 11 | ✅ Pypo-NSSM-Resilience | **CLOSED 2026-09-16** — Beobachtungsfrist bis 15.09. sauber: seit 09.09. 20 PLAYOUT-Starts gegen 20 angeforderte Shutdowns, kein ungeplanter Neustart (Belege im Item) |
| 12 | ✅ Widgets | **DONE 2026-09-18** — drei Wellen + Player v2 (letztes Upstream-Widget, Wellen-Stil); alle 15 Embed-Endpoints live verifiziert; Player-Hör-Abnahme durch Operator 2026-09-18 |
| 13 | ✅ JavaScript-Stack-Modernisierung | **Kern DONE 2026-09-17** — Stufen 0-2 komplett, Migrate-Netz + FC1.5-Fork entfernt, UI-Politur; offen nur DataTables 2.0 (Entscheidung später, Operator 2026-09-17) + optionale Build-Pipeline — Details im Item |
| 14 | ✅ Testplan erstellen | **DONE 2026-10-06** — `docs/operator/TEST_PLAN.md`: Abnahme-Checkliste A1–A6 (Dienste/Boot, Sendeplan/Playout, DJ-Einwahl, Streams/HTTPS, Schutz, Datensicherheit), wiederkehrende Checks (täglich/wöchentlich/monatlich/quartalsweise), Probe-Werkzeuge mit Aufruf |
| 15 | ✅ Legacy-mpv-Code löschen | **DONE 2026-09-10** — Liquidsoap ist die einzige Engine, DJ-Kick per Harbor-Telnet (`2590cf2`) |
| 16 | ✅ Internet-Erreichbarkeit via HTTPS | **LIVE 2026-10-06** — Weg A, `https://radio.example.org` (Let's Encrypt, win-acme), Stream über `/stream/`, DJ-Einwahl :8001; Runbook GO_LIVE_HTTPS |
| 17 | ✅ **Live-Readiness** (Operator 2026-10-03, **komplett 2026-10-06**) | siehe Item „Live-Readiness" unten — Reihenfolge: 17a Windows-Härtung → 17b Entwicklungsregeln → DJ-Login-Abnahme, Line-In-Feeder-Latenz, Internet-Erreichbarkeit (16), Testplan (14) → 17c Passwörter zuletzt |

---

## 🚦 Stand vor dem Live-Betrieb (Aufräum-Durchgang 2026-10-23, Operator-Go)

Alles, was unten noch nicht ✅ ist, in einer Liste.  Reihenfolge der
nächsten Schritte vom Operator am 2026-10-23 festgelegt: **3 → 4 → 5,
dann 2 → 1, danach nach Bedarf**.

| # | Punkt | Status | Sektion / Notiz |
|---|-------|--------|-----------------|
| 1 | Datenbank-Passwort rotieren (Klartext im Apache-error_log vom 04.10.; Datei und Archiv-Einträge inzwischen weg, geprüft 24.10.) | ✅ 2026-10-24 11:53 (Rolle + rastatime.conf, Dienste 11:58–12:03 neu gestartet); mit rotiert: api_key, internal_listener | „Datenbank-Passwort rotieren" |
| 2 | Statisches Harbor-Rückfall-Passwort in rastatime.conf ersetzen, dazu Icecast-Quellpasswort | ✅ 2026-10-24: Harbor main/show (Liquidsoap 12:02 mit neuen Harbors), Icecast source/relay/admin in `config/icecast.xml` + Settings → Streams, Mounts 12:23:04 wieder verbunden | „Statisches Harbor-Rückfall-Passwort" |
| 3 | Windows-Updates Oktober 2026 + Lenovo-Firmware | ✅ 2026-10-23 18:01 (Build 26200.9711, BIOS M5OKT41A); offen nur die TPM-Firmware 15.25 | „Windows-Updates Oktober 2026" |
| 4 | Stereo Tool: Stream-Messung mit dem R128-Preset | ✅ 2026-10-23: Datei-Sendung −22,8 LUFS (5 min) / −24,1 LUFS (3 min), TP −11,5 dBTP; BBC-Webstream 19:01–19:06 −22,9 LUFS / TP −7,5 dBTP; Limiter-Decke (−1 dBTP) bleibt Offline-Nachweis vom 21.10. | „Ausgangs-Processing mit Stereo Tool" |
| 5 | Line-In: Live-Abnahme des frischen `input.http` je Slot (685dc17, 2026-10-21) | ✅ 2026-10-23 aus Logs + 24/7-Aufnahme: Slot 1 (22.10. 19:07–22:00, `linein_http_in_1`) und Slot 2 (23.10. 08:15–09:45, `linein_http_in_2`) je binnen 1 s auf Sendung, Aufnahme 08:15–09:45 durchgehend −21…−25 LUFS, kein silence_fallback | Memory linein_abnahme_stand |
| – | Zeitumstellung Nacht 24./25.10.: Show 1242 Electronic Evening 00:00–05:00 beobachten | ✅ 2026-10-25: 6 echte Stunden (22:00–04:00 UTC), 104/104 Zeilen gespielt, keine Lücke in der doppelten Stunde, 05:00-Folge pünktlich (siehe Abschnitt „Zeitumstellungsnacht 24./25.10.2026") | – |

**Defer mit Vorbedingungen (Operator-Entscheidung, nichts drängt):**
Geordneter Apache-Stopp Option B · Marke „libretime" → „rastatime" Stufe B ✅ LIVE 2026-10-29, Brücke entfernt 2026-11-01 ·
Liquidsoap-Upgrade gegen das `Unix.select`-Leck · Icecast 2.4.4 → 2.5.0 ·
Benutzergruppen-Audit · Stream-Metadaten „nicht weitergeben" · Legacy-PHPUnit ·
Show-Logos als WebP (~1 h) ·
Metadaten Energy/Tempo/Key/Timbre: Stufe 1 in Betrieb, Stufe 2 gebaut 2026-11-15 (Migration 0086 offen) · JavaScript-Build-Pipeline 🔴 Hold (2026-10-28) ·
Payware/Tier-System 🔴 Hold (bestätigt 2026-10-28).

**Ideen, nur notiert:** Import/Export Stufe 2 · Backup: Recordings in den Medienspiegel · Podcast-Downloads umgehen den Analyzer · Line-In-Gain live nachregeln · Kanalwahl im
Schnell-Editor · Speicherzuwachs Liquidsoap Ursachensuche (b) (weiche Grenze 2560 MB seit 2026-10-28) · Traffic Alerts Deadline-Skip ·
Expiry in M4A · bulk_import-Erweiterungsliste · die unbewerteten Ideen unter
„Future Feature Ideas".

**Nachtrag 2026-10-24:** PLAYOUTs geplanter Liquidsoap-Neustart meldet `nssm restart RASTATIME-LIQUIDSOAP exited 1: STOP: Der Vorgang wurde erfolgreich beendet` als ERROR, obwohl der Neustart klappt (nssm-Exitcode bei deutscher Locale) - Log-Kosmetik, 💡 bei Gelegenheit abfangen.  Dazu: ungenutzte Installer-Kopie `C:\Tools\Icecast\icecast.xml` löschen (Operator).

**Aufräumposten außerhalb des Backlogs:** Zombie-Ordner
`C:\Tools\liquidsoap-2.4.6` nach dem nächsten Reboot löschen · Composer-Audit
(phpseclib / symfony-yaml) · Bench-Umgebung librosa unter `C:/Temp/optd` bleibt
(Operator 2026-10-21).

---

## 🎯 Aktive Backlog-Items (warten auf Operator-Go)

### ✅ Fehler-Logs der Dienste ohne Datum: alte Fehler lesen sich wie neue (Befund 2026-12-29) - Weg A „Startmarke“ GEBAUT 2026-12-29 (Go des Operators; §23.184, ARCHITECTURE 0.214, TEST_PLAN A2.55)

Befund beim Neustart für v1.22.0: am Ende von `logs/api-stderr.log`
standen Tracebacks einer abgelehnten Datenbank-Anmeldung.  Sie waren alt
(PostgreSQL-Log des Tages ohne einen solchen Fehler) - die Zeilen der
Fehler-Logs tragen kein Datum, und NSSM schneidet erst bei 10 MB ab; das
API-Fehler-Log wächst um etwa 0,3 MB im Monat (1,1 MB seit 2026-08-26).
Die Größe ist kein Problem, das fehlende Datum schon.

- **A (gebaut):** API, WORKER, PLAYOUT und ANALYZER schreiben beim Start
  eine Zeile `=== RASTATIME-<DIENST> started <Datum> <Zeit> <Offset> (pid
  ..., version ...) ===` in ihr Fehler-Log
  (`rastatime_shared.startup.write_start_mark`).  Alles oberhalb der
  letzten Marke ist alt.  Wirkt je Dienst ab seinem nächsten Neustart.
- **💡 B (Idee, kein Go):** der Log-Janitor lässt NSSM die Dateien einmal
  im Monat rotieren; die Scheiben wandern wie bisher ins Archiv.
  Vorbedingung: Probe an einem Testdienst, ob NSSM 2.24 auf Zuruf auch
  unterhalb der 10-MB-Grenze rotiert und ob der Aufruf aus dem
  SYSTEM-Task läuft.  Nur sinnvoll, falls die Altlasten in den Dateien
  trotz Marke stören.
- Verworfen: zeitgesteuertes Leeren ohne Archiv - entfernt genau die
  Zeilen, die man nach einem Absturz braucht.

A2.55 geprüft 2026-12-29 nach dem Neustart der vier Dienste (20:55):
alle vier Fehler-Logs tragen die Marke mit der Startzeit und Version
1.22.0, die Dienste laufen wie zuvor.  Dabei ergänzt (RESTART_ORDER
Abschnitt 9): nach einer Rotation im laufenden Betrieb steht die Marke
in der jüngsten Scheibe, nicht in der neuen Datei - das trifft zuerst
das Fehler-Log des ANALYZER (10,19 MB von 10,49 MB bei der Prüfung).

### ✅ Show bearbeiten: späteres Startdatum löscht die künftigen Folgen davor (Befund 2026-12-29) - Option A „Änderungen gelten ab der bearbeiteten Episode“: GO 2026-12-29; GEBAUT 2026-12-29 (§23.183, ARCHITECTURE 0.213, TEST_PLAN A2.54); A2.54 ABGENOMMEN 2026-12-29
Befund 2026-12-29 09:17: eine 14-tägige Sendung (10:07-10:45) sollte ab
einer späteren Folge (13.01.) bis 11:00 dauern.  Der Dialog füllte die
nächste Folge der Serie ein (30.12., seit §23.158 so gewollt); mit der
neuen Endzeit lehnte das Speichern wegen einer Überlappung am 30.12. ab.
Mit dem von Hand auf den 13.01. gestellten Startdatum wurde gespeichert -
und die Folge vom 30.12. gelöscht.
Ursache (geerbt aus LibreTime, `ShowService::delegateInstanceCleanup`):
das Startdatum im Dialog ist der Beginn der Serie.  Ein späteres Datum
heißt "die Serie beginnt später": bei 2-/3-/4-wöchig und monatlich
löscht `deleteAllInstances` alle künftigen Folgen und legt sie ab dem
neuen Datum neu an, bei wöchentlich löscht `deleteInstancesBeforeDate`
die künftigen Folgen vor dem Datum.  Vergangene Folgen bleiben immer.
Gegen das Backup von 03:30 geprüft: gelöscht wurde genau eine Folge
(leer, ohne eigene Einstellungen); die 26 späteren Folgen wurden neu
angelegt (neue IDs, vorher ebenfalls leer und ohne eigene Werte, keine
gelöschten Folgen in der Serie) - sonst kein Verlust.
Wunsch des Operators: eine Änderung an einer wiederkehrenden Sendung
gilt ab der bearbeiteten Folge, Folgen davor bleiben unberührt.
Optionen:
- A "ab diesem Datum": der Dialog aus dem Kalender füllt das Datum der
  angeklickten Folge ein; ändert sich der Wann-Teil, gilt das ab diesem
  Datum; künftige Folgen davor werden weder gelöscht noch geändert noch
  in die Überlappungsprüfung einbezogen.  Eine Sendungs-ID bleibt.
  Offen: wie spätere Serien-Änderungen mit den stehengebliebenen Folgen
  umgehen; bewusstes Kürzen der Serie von vorne dann über "Folge
  löschen".
- B "Serie teilen": die bisherige Sendung endet vor dem Datum, eine
  Kopie mit allen Einstellungen beginnt am Datum.  Sauberes Modell,
  aber neue Sendungs-ID (Statistik, Archivierung, Nachhör-Export,
  Wiederholungs-Bezüge, Logins hängen an der ID), deutlich mehr Aufwand.
- C nur Schutz: vor dem Speichern Rückfrage mit den Folgen, die
  entfallen würden.  Verhindert die Überraschung, erfüllt den Wunsch
  nicht.
Operator 2026-12-29: Option A; die Folge vom 30.12. legt er von Hand
als einmalige Sendung an.
Evaluierung Option A 2026-12-29 (sieben Punkte, Kurzfassung):
- Machbarkeit: ja.  `populate-show-form` bekommt die angeklickte Folge
  schon mit (`instanceId`), das Formular trägt sie als
  `add_show_instance_id` zurück.  Die Überlappungsprüfung beginnt schon
  heute beim Datum im Dialog.  Das Anlegen (`createWeeklyRepeatInstances`
  / `createMonthlyRepeatInstances`) läuft ab dem Datum und passt
  vorhandene Folgen an Ort und Stelle an (`getInstance`) - IDs, Inhalt
  und eigene Werte bleiben.
- Regeln: (1) "Edit Show" aus dem Kalender füllt das Datum der
  angeklickten Folge ein (künftige Folge der Serie ab dem gespeicherten
  Serienbeginn; sonst wie heute) und zeigt eine Hinweiszeile "gilt ab
  ...".  (2) Wann-Teil unverändert: exakt der heutige Weg, keine Folge
  wird angefasst, der Serienbeginn wandert nicht.  (3) Wann-Teil
  geändert: gilt ab dem Datum im Dialog; künftige Folgen davor werden
  weder gelöscht noch verschoben; ab dem Datum bei gleichem Rhythmus
  Anpassung an Ort und Stelle, nur bei Rhythmus- / Wochentagswechsel
  oder einem Datum außerhalb des Rhythmus Neuaufbau ab dem Datum
  (gelöschte Folgen bleiben gelöscht, §23.156).  (4) Stehengebliebene
  Folgen gehören weiter zur Sendung; spätere Serien-Änderungen fassen
  sie nicht an (alle Lösch- und Verschiebewege bekommen die Grenze
  "ab Datum"), einzeln über "Edit Episode" / "Delete".
- Eingriff: `ShowService::delegateInstanceCleanup` (vier Löschwege und
  die Verschiebung der geplanten Inhalte mit Datumsgrenze, der
  Sonderfall 2-/3-/4-wöchig und monatlich nur noch bei echtem
  Rhythmuswechsel), `ShowFormService::populateFormWhen`,
  `formStartReference`, Vergleich "Wann-Teil unverändert", Hinweiszeile
  (msgid de/fr/es).  Keine Migration, kein Dienst-Neustart (Apache für
  die Übersetzung).
- Aufwand: ca. 150-250 Zeilen PHP, eine Probe mit Rollback gegen die
  echte Datenbank (ca. 25 Fälle: wöchentlich, 14-tägig im und außerhalb
  des Rhythmus, monatlich, Wann-Teil unverändert aus einer späten Folge,
  gelöschte Folgen, einzeln bearbeitete Folgen, der Fall vom 29.12.),
  Manual CALENDAR x4, ARCHITECTURE, TEST_PLAN.
- Dauer: 1 bis 1,5 Tage.
- Sinn: hoch - der Fall vom 29.12. wäre ohne Verlust und ohne neue IDs
  durchgelaufen; Sendezeit-Änderungen "ab Datum" sind an der Station
  Alltag (viele gleichnamige Sendungen entstanden durch Teilen von
  Hand).
- Risiko: mittel.  Der Speicherweg jeder Sendungs-Bearbeitung;
  Fehlerbild im schlimmsten Fall wie heute (Folgen fehlen, doppelt oder
  falsch verschoben).  Eingrenzung: der neue Weg greift nur, wenn sich
  der Wann-Teil ändert UND künftige Folgen vor dem Datum liegen; alles
  andere läuft durch den bisherigen Code.  Rückfall: `git revert` (PHP
  sofort live), Nacht-Backup + Vergleichswerkzeug.
- Empfehlung: Go.
Folge für den Betrieb: eine Serie bewusst später beginnen lassen heißt
dann, die Folgen davor einzeln zu löschen.  Nicht Teil von A: Ziehen /
Größe ändern im Kalender (bleibt wie heute).
Werkzeuge (nur lesend): `C:/Temp/optd/gw_probe.py`, `slot_probe.py`;
Backup-Vergleich wie am 2026-12-10 (`pg_restore --data-only -t
cc_show_instances`).
GEBAUT 2026-12-29 (Go des Operators): Regeln 1-4 wie evaluiert.
`ShowService` (Grenze „ab Datum“ für alle Löschwege und die Verschiebung
geplanter Inhalte, Neuaufbau bei 2-/3-/4-wöchig und monatlich nur noch,
wenn am Datum keine Episode der Serie liegt, `clickedEpisodeForForm`,
`normalizeEditStart`), `ShowFormService::populateFormWhen`,
`ScheduleController::editShowAction`, Hinweiszeile unter dem Startdatum
(de/fr/es).  Proben mit Rollback gegen die Stationsdatenbank:
`edit_from_probe.php` 134 Prüfungen (wöchentlich an einem und an
mehreren Wochentagen, 14-tägig, monatlich; kürzer / späterer Beginn ab
der dritten Episode, unverändert aus der vierten, andere Woche, anderer
Wochentag, wöchentlich zu 14-tägig mit gelöschten Episoden auf beiden
Seiten, abgewählte Monate ab einem Datum, fremde Sendung über einer
früheren Episode),
`edit_from_rows_probe.php` (geplante Inhalte wandern nur ab dem Datum),
`edit_from_ctrl_probe.php` (Dialog und Speichern über die echten
Controller-Actions).  PHP ist live; der Apache-Neustart lädt nur die
Übersetzung der Hinweiszeile.
A2.54 vom Operator abgenommen 2026-12-29.  Dabei gewünscht: die
deutsche Hinweiszeile ohne das Wort „Künftige“ („Episoden davor
bleiben, wie sie sind.“) - geändert, wirkt nach dem Apache-Neustart;
danach auch Englisch („Episodes before it stay as they are.“),
Französisch und Spanisch ohne das Wort (msgid geändert).
Bewusst nicht Teil: Ziehen / Größe ändern im Kalender; Ein-/Ausschalten
der Wiederholung baut weiter die ganze Sendung neu (eigener Punkt, falls
gewünscht).  `overlap_rebuild_probe.php` ist an Termine vom Dezember
2026 gebunden und seit deren Ablauf nicht mehr aussagekräftig (4 der 25
Prüfungen scheitern am Datum in der Vergangenheit).

### ✅ RASTAREWIND: Show-Typ je Sendung im Datenauszug (Vorschlag der Gegenseite 2026-12-23, Revision i) - GEBAUT 2026-12-23 auf Wunsch des Operators (§23.182, ARCHITECTURE 0.212, TEST_PLAN A2.53); LIVE seit 2026-12-23 13:33

- **Gebaut:** Schlüssel `type` mit Code und Bezeichnung in jedem Eintrag von `shows`, Vertrag Abschnitt 16.
  Kein Schalter, keine Migration, keine Änderung an der Oberfläche.
- **Live:** WORKER neu gestartet 2026-12-23 13:21; erster Auszug mit Show-Typen 13:33, ohne Fehler (256 Sendungen).
- **Offen:** Abnahme A2.53; Bestätigung der Revision i durch RASTAREWIND.
- **Für RASTAREWIND wichtig:** Der Code eines Typs bleibt beim Umbenennen gleich, die Station kann ihn unter
  Settings → Show Types aber ändern.  Eine einzelne Episode hat keinen eigenen Typ.
- **Bewusst weggelassen:** das Kennzeichen „Zählt als Wiederholung“ (im Vorschlag nicht gewünscht).

### ✅ CI-Job für die Worker-Tests und ganz `tests/unit` - GEBAUT 2026-12-22 (31bfb7f8, Go des Operators für Variante B); auf GitHub grün

**Ergebnis:** Job `unit` in `python.yml` mit Python 3.11 und 3.13, je 954 bestanden und 42 übersprungen in
knapp 20 s (etwa 100 s mit Einrichtung).  Der erste Lauf war rot: zwei Soundkarten-Tests (77195652) und ein
Zeitfehler in einem Playout-Test, unabhängig vom neuen Job (c6437066).  **Offen, eigener Punkt:** 💡 Variante C -
die API-Tests aus `backend/api` mit PostgreSQL.

**Befund:** Das CI prüft nur die Pakete analyzer, api-client, playout und shared.  Die 290 Worker-Tests
(Nachhör-Export, cba.media-Upload, Hintergrund-Jobs) und der übrige Baum `tests/unit` (706 Tests) laufen dort
nicht; auf den Worker-Code schauen nur ruff und CodeQL.  Der Kommentar in `python.yml` „worker - needs RabbitMQ“
ist überholt.

- **Machbarkeit:** Ja, gemessen in einer sauberen Kopie des Commits, ohne `rastatime.conf`, mit gesperrtem
  Netz und gesperrter Datenbank: 290 bestanden in 10 s, kein Verbindungsversuch.  Nötig sind die Pakete
  shared, api-client und api sowie `pytest-django` (liefert `api[dev]`); der Durchlauf mit dem echten `sftp.exe` braucht
  OpenSSH auf dem Runner, sonst wird er übersprungen.  Python 3.11 und der
  GitHub-Runner sind mit den Probeläufen geprüft.  Von dieser Maschine hängen drei Tests ab:
  ein PHP-Test (überspringt sich ohne PHP mit gettext) und zwei Soundkarten-Tests (erst der Probelauf zeigte es;
  auf GitHub übersprungen, sonst weiter streng).
- **Eingriff:** nur `.github/workflows/python.yml`; kein Produktcode, kein Neustart.
- **Varianten:** A nur `tests/unit/worker`; **B ganz `tests/unit`** (dazu 667 bestanden, 39 übersprungen in
  21 s, die übersprungenen brauchen eine Test-Datenbank); C zusätzlich die API-Tests mit PostgreSQL (eigener Punkt).
- **Aufwand:** etwa 30 Zeilen: eigener Job (Python 3.11 und 3.13, windows-latest), Auslöser um `tests/**`,
  `audio/**`, `playout/**` erweitern, Kommentar berichtigen.  Keine neue Abhängigkeit im Produkt.
- **Dauer:** etwa eine halbe Stunde, das meiste davon Warten auf die Probeläufe auf GitHub; je Push zwei Jobs mehr, parallel zu den anderen.
- **Sinn:** fängt Fehler vor dem Release, die heute nur der Lauf auf dem Studio-PC zeigt - auch solche, die
  hier verdeckt sind (installierte Extras, Python 3.11).  Am Sendebetrieb ändert sich nichts.
- **Risiko:** gering.  `test_runner.py` arbeitet mit echten Wartezeiten und kann auf langsamen Runnern
  gelegentlich fehlschlagen; einige Tests in `tests/unit` prüfen Doku-Dateien, eine Doku-Änderung kann das CI
  also rot machen.  Rückweg: Job entfernen.

### ✅ RASTAREWIND: geplante Episoden der nächsten Tage im Datenauszug (Vorschlag der Gegenseite 2026-12-22, Revision h) - GO 2026-12-22 mit „Days ahead“ und automatischem Auffüllen des Kalenders; GEBAUT 2026-12-22 (§23.181, ARCHITECTURE 0.211, TEST_PLAN A2.52); Auszug bei Planänderung nicht gewünscht

- **Gebaut:** Feld *Days ahead* (0-60, 0 = aus), Schlüssel `upcoming` im Auszug, Aufgabe `CalendarFillTask`,
  Statuszeile, Vertrag Abschnitt 15.  Keine Migration.
- **Nicht gewünscht (Operator 2026-12-22):** ein zusätzlicher Auszug innerhalb von etwa 5 Minuten nach einer
  Planänderung.  Folge: Eine kurzfristig verschobene Sendung kommt mit dem nächsten Auszug an (Länge des
  Aufnahmestücks plus wenige Minuten, höchstens eine Stunde).  Wieder aufgreifen, falls Erinnerungen von
  RASTAREWIND zur falschen Zeit kommen (Worker: Liste je Minute vergleichen, etwa 25 Zeilen).
- **Offen bei RASTAREWIND:** Push-Nachrichten stehen nicht im Vorschlag (nur die Liste „Coming up“);
  Favoriten nach Name statt nur nach Show-Nummer (30 Namen gehören zu 129 Shows); Wiederholungen sind eigene
  Shows ohne Hinweis auf das Original - bei Bedarf 💡 ein Schlüssel `repeat_of` in `shows`.
- **Live seit 2026-12-22 12:03:** WORKER und Apache neu gestartet, *Days ahead* = 28; erster Auszug mit 786
  geplanten Episoden.  **A2.52 vom Operator abgenommen 2026-12-22; Revision h von RASTAREWIND bestätigt**
  (Meldung des Operators 2026-12-22).

### ✅ RASTAREWIND: Stunden ohne Cue-Datei sofort als vollständig melden (Anfrage der Gegenseite 2026-12-11) - GO 2026-12-11 für Variante 1 (`delivered_until`); GEBAUT 2026-12-11 (§23.161, ARCHITECTURE 0.193, Vertrag Revision f); A2.36 ABGENOMMEN 2026-12-11; Variante 2 🟡 Defer

- **Gebaut wie geplant:** `find_hours` meldet die zurückgehaltenen Stunden, `delivered_until()` /
  `hour_bounds()` rechnen den Wert, der Auszug trägt ihn direkt nach `generated`, der Export-Zustand merkt
  ihn sich.  75 Tests (8 neu, inkl. `sftp.exe` gegen den Fake-Server), Worker-Suite 269; Trockenlauf nur
  lesend gegen Ordner + Ledger: 189 Stunden vollständig, laufende Stunde zurückgehalten, Wert = ihr Beginn.
- **A2.36 ABGENOMMEN 2026-12-11** (Operator).  WORKER-Neustart 22:02; gleich der erste Fall: Stunde
  21-00 ohne Cue-Datei um 22:05:10 geliefert (Audio + Meta), Auszug im selben Lauf 22:05:13 mit
  `delivered_until` = 22:00 (Ende dieser Stunde, die laufende 22-00 zurückgehalten); die Stunde war bei
  RASTAREWIND sofort online statt erst mit der nächsten Stunde.

Evaluierung 2026-12-11 (Grundlage):

- **Anlass:** Eine Stunde, in der nichts begann oder endete (z. B. mitten in einer langen Abendsendung),
  hat keine Cue-Datei (der Cue-Writer im Playout schreibt nur bei Marken).  Der Empfänger nimmt sie nach
  Vertrag Abschnitt 5 erst als vollständig, wenn die nächste Stunde da ist - etwa eine Stunde später
  online.  Ledger (nur lesend, 2026-12-11): 8 von 189 gelieferten Stunden ohne Cue-Datei, 6 davon
  zwischen 20 und 22 Uhr (RASTAREWIND zählt 10 von 240).
- **Variante 1 - `delivered_until` im Auszug (Wunsch der Gegenseite, Empfänger fertig und getestet):**
  Feld oben im Auszug, Format wie `generated`; jede Aufnahme, die vorher endete, ist vollständig
  hochgeladen; nie später als `generated`.  Plan: `find_hours` meldet auch die zurückgehaltenen Stunden
  (unfertig, nicht gesetzt, gesperrt); Wert = Beginn der frühesten Stunde im Fenster, die nicht ganz im
  Ledger ist (zurückgehalten, fällig oder nach einem Stopp nicht mehr gesendet), sonst Ende der jüngsten
  gelieferten Stunde; ohne Stunden fehlt das Feld.  Stundenbeginn/-ende aus dem Dateinamen über die
  Stationszeitzone, bei doppelter Wanduhrzeit die frühere (also vorsichtig).  Der Auszug geht schon heute
  im selben Lauf nach den Stunden, ein gescheiterter Lauf schickt keinen - die Reihenfolge ist erfüllt.
  Additiv, `schema_version` bleibt 1, Vertrag Revision f.  Keine Migration, keine neue Abhängigkeit, nur
  der Worker (Neustart RASTATIME-WORKER).  Etwa 40-60 Zeilen + 8-10 Tests, mit Doku 2-3 Stunden.
- **Variante 2 - Cue-Datei für jede Stunde (leere `marks`):** (a) der Export erzeugt sie beim Hochladen
  aus den Audioteilen (Teile, Erstellzeiten, `hour_start_utc`) - doppelt die Logik des Cue-Writers,
  die wiederholte Herbststunde bräuchte zwei Dateien; 3-4 Stunden; die 8 alten Stunden bekämen ihre Datei
  nachgeliefert.  (b) der Cue-Writer im Playout legt die Datei zu Stundenbeginn an - Eingriff in den
  laufenden Sendeprozess, PLAYOUT-Neustart, `parts` müsste zum Stundenende noch einmal aufgefrischt
  werden; 4-6 Stunden.  Beim Empfänger nur mit der Lesefunktion an einer Probedatei versucht.
- **Empfehlung:** Go für Variante 1 allein - kleiner, nur im Worker, beim Empfänger durch Tests
  abgedeckt, deckt auch kaputte/fehlende Cue-Dateien und Aufnahmelücken ab.  Variante 2 🟡 Defer.
- **Vorbedingungen für Variante 2:** nur falls `delivered_until` beim Empfänger im Betrieb nicht greift.
- **Risiko Variante 1:** Ein zu später Wert ließe RASTAREWIND eine Stunde freigeben, bevor alle Teile da
  sind - deshalb der vorsichtige Wert aus Ledger + zurückgehaltenen Stunden und Tests für Stopp,
  Lücken, Zeitumstellung.  Ein zu früher Wert ist nur der heutige Zustand (Warten).  Rückweg: Feld
  weglassen.

### ✅ RASTAREWIND-Export: Bilder von Sendungen und Tracks (Vorschlag der Gegenseite 2026-12-10, Revision d) - GEBAUT 2026-12-10 (Go des Operators; §23.159, ARCHITECTURE 0.191, TEST_PLAN A2.34); Einschalten wartet auf RASTAREWIND

- **Gebaut wie geplant:** zwei Kästchen unter Settings → Local Machine → Catch-up Export (beide aus), Bilder
  in eigenen Sitzungen direkt vor dem Auszug, Namensliste `config\rewind\images_delivered.json`, Vertrag
  Revision d (Abschnitt 13), Manual × 4, 48 Tests (13 neu, inkl. `sftp.exe` gegen den Fake-Server).
  Abweichung vom Vorschlag: Ein gescheiterter Bild-Durchlauf hält den Auszug nicht auf (der Empfang muss
  fehlende Namen ohnehin vertragen); die Bilder folgen mit dem nächsten Auszug.  Messung im Fenster
  (7 Tage, Leseprobe): 88 von 113 Sendungen mit Bild = 32 Dateien + Logo, 6,6 MB; 902 Cover, 142 MB.
- **Offen:** WORKER-Neustart durch den Operator; Kästchen erst nach Meldung von RASTAREWIND (P5); Abnahme
  A2.34.  Nebenbefund bleibt: einige laufende Sendungen verweisen auf eine fehlende Bilddatei.

Evaluierung 2026-12-10 (Grundlage):

- **Vorschlag:** Ordner `images/` im Eingang, Dateiname = SHA-256 des Inhalts (`jpg`/`png`/`webp`, ≤ 2 MB,
  längere Seite möglichst ≤ 1024 px); im Auszug `station.image`, `shows[].image`, `history[].image`
  (nur `library`); Bilder vor dem Auszug hochladen, geliefert wird, was der letzte gelieferte Auszug noch
  nicht nannte; RASTATIME löscht nie.  Zwei Schalter, beide aus: Sendungsbilder + Logo, Cover.  Additiv,
  `schema_version` bleibt 1.
- **Bestand (Messung 2026-12-10, nur lesend):** 157 von 221 Sendungen mit Episoden in -7..+30 Tagen haben
  ein Bild; 150 Dateien vorhanden (145 PNG, 5 JPEG, größte 1,29 MB, 4 mit längerer Seite > 1024 px bis
  1667 px), **7 Bilddateien fehlen** (Nebenbefund).  Cover: 1.347 verschiedene in 7 Tagen gespielt, alle
  haben die 512er-Version (JPEG, Median 159 KB, max. 336 KB, längere Seite ≤ 729 px).  Logo: PNG
  600 × 441, 85 KB, base64 in `cc_pref logoImage`.  Erstlieferung Cover bei 7 Tagen ≈ 215 MB (Vorschlag
  schätzte < 150 MB), danach wenige MB bis einige zehn MB pro Tag; Sendungsbilder ≈ 10-20 MB.
- **Plan bei Go:** Worker `rewind_export.py` (Bilder finden, Format am Inhalt erkennen, SHA-256 mit
  Zwischenspeicher, Namensliste des letzten Auszugs als Datei unter `config\rewind\`, Batch: Bilder vor
  dem Auszug), drei Schlüssel im Auszug, zwei Schalter unter Settings → Local Machine → Catch-up Export
  (+ Übersetzungen), Vertrag Revision d, Manual × 4, Tests mit dem Fake-SFTP-Server.  **Keine Migration**
  (der Ledger `cc_rewind_upload` erlaubt nur audio/meta/cues), **keine neue Abhängigkeit**: GIF/BMP/TIFF
  und > 2 MB werden in Stufe 1 weggelassen statt umgewandelt (heute keiner), Verkleinern auf 1024 px ist
  nur „SHOULD“.  Ein Bildproblem lässt das Bild weg, nie die Stunde.  WORKER-Neustart nötig.
- **Vorbedingungen fürs Einschalten (nicht fürs Bauen):** RASTAREWIND meldet, dass sein Empfänger im
  Betrieb Bilder nimmt (P5); die Station entscheidet über die Rechte an Covern (Schalter bleibt sonst aus).

### ✅ RASTAREWIND-Statistik in RASTATIME: Analytics → „Listen Again“ (Vorschlag der Gegenseite 2026-12-10) - GO 2026-12-10 mit Option A (Tabellen per Migration), eigener Schalter zusätzlich zum Export; GEBAUT 2026-12-10 (§23.160, ARCHITECTURE 0.192)

- **Gebaut wie geplant:** Schalter „Statistics“ unter Settings → Local Machine → Catch-up Export (aus),
  `-get` am Ende der Sitzung des Auszugs (höchstens alle 15 min), Prüfung, Tabellen `cc_rewind_stats_day` /
  `cc_rewind_stats_episode` (Migration 0094), Seite Analytics → Listen Again (Menüeintrag nur mit Schalter,
  Rollen wie Listener Stats), Vertrag Revision e (Abschnitt 14), Manual × 4, 67 Tests (19 neu, inkl.
  `sftp.exe` gegen den Fake-Server), Proben mit der echten Datei zurückgerollt (15/15, 19/19, 10/10): alle
  23 Episoden-IDs der Datei sind RASTATIME-Episoden mit gleicher Sendung und Startzeit.
- **Offen:** Migration 0094 + Neustart RASTATIME-WORKER und Apache durch den Operator, Schalter setzen,
  Abnahme A2.35 (Summen gegen die RASTAREWIND-Seite).

- **Operator 2026-12-10:** Go nach den Bildern, Speicher Option A; die Funktion soll sich zusätzlich zum
  Nachhör-Export ein- und ausschalten lassen.
- **S11.3 erledigt 2026-12-10:** `get` von `outbox/stats.json` von Hand mit dem Studio-Konto vom Studio-PC
  aus geklappt (3,2 KB, Format `rastarewind-stats` Version 1, gezählt seit 2026-12-09, Summen stimmig:
  Episoden je Tag = Tageswert, `hours[]` = Summe der Wiedergaben).  RASTAREWIND zählt also schon.

Evaluierung 2026-12-10 (Grundlage):

- **Vorschlag:** RASTAREWIND legt `outbox/stats.json` ab (Summen der letzten 30 Tage: Tage, Episoden,
  Stunden des Tages; keine Adressen, keine Geräte-Werte, nur IDs von RASTATIME).  RASTATIME holt die Datei
  mit `-get` in der stündlichen SFTP-Sitzung, ersetzt die Tage des Fensters, behält ältere Tage (längere
  Geschichte als 30 Tage) und zeigt sie unter Analytics.  `listeners`/`visitors` dürfen nicht über Tage
  summiert werden; Sekunden sind „geliefert“, nicht „gehört“.
- **Aufwand bei Go:** Worker: `-get` + Prüfung + Speichern (die Stunden-Sitzung gibt es ohnehin, der
  Auszug geht stündlich); Speicher: Option A Tabellen per Migration 0094 (Operator spielt ein), Option B
  JSON-Verlaufsdatei ohne Migration (Empfehlung A: abfragbar, im DB-Backup); neue Legacy-Seite mit flot wie
  Listener Stats (Tage, Rangliste Sendungen, meistgespielte Episoden, Stunde des Tages, Abstand zur
  Sendung, Alter der Zahlen), Übersetzungen × 3, Rollen wie Listener Stats, Manual × 4.  Etwa 2-3 Tage.
- **Vorbedingungen:** RASTAREWIND zählt im Betrieb und schreibt die Datei (laut Vorschlag noch nicht
  eingeschaltet); ein `get` von Hand mit dem Studio-Konto hat geklappt (S11.3, Verbindung nach außen nur
  mit Zustimmung des Operators); Operator wählt die Speicher-Option.  Bis dahin zeigt RASTAREWIND die
  Zahlen auf seiner eigenen Seite - es geht nichts verloren.

### ✅ Monatliche Sendungen: jedes Speichern baut alle Folgen neu (Befund 2026-12-10) - A + B1 GEBAUT 2026-12-10 (Go des Operators; §23.157, ARCHITECTURE 0.189); B2 GEBAUT 2026-12-10 (§23.158, 0.190); A2.32 + A2.33 ABGENOMMEN 2026-12-10

**Befund** (Frage des Operators nach A2.31, ob das 24.12.-Problem auch monatlich auftreten kann): Ja, und
öfter.  Beim Bearbeiten speichert der Legacy-Code monatliche Wiederholungen (nach Datum und nach Wochentag)
mit `cc_show_days.day = NULL` (`setCcShowDays`, aus LibreTime).  `delegateInstanceCleanup()` überspringt den
Wochentag-Vergleich nur für „monatlich nach Datum“ (Typ 2); bei „monatlich nach Wochentag“ (Typ 3) vergleicht
er den Wochentag aus dem Formular mit NULL, sieht „Wochentag geändert“ und löscht über
`deleteRemovedShowDayInstances()` alle künftigen Folgen, die dann neu angelegt werden.  Dieser Weg merkt sich
die einzeln gelöschten Folgen nicht (§23.156 hängt nur an den drei anderen Wegen) und die strenge Prüfung
greift nicht - **gelöschte Folgen kommen beim nächsten Speichern zurück, auch über einer anderen Sendung.**
Probe `monthly_rebuild_probe.php` (zurückgerollt): unverändertes Formular → 13 von 13 Folgen neu, die
gelöschte Folge live.  Log: 163 von 223 Speichervorgängen monatlicher Sendungen seit 2026-10-24 haben Folgen
neu angelegt.  Stand 2026-12-10: 108 laufende Sendungen „monatlich nach Wochentag“ mit `day = NULL`, 31
künftige gelöschte Folgen bei 5 Sendungen, davon 29 (bei 4 Sendungen) unter einer anderen Sendung (u. a. 18.12. und 24.12.).
Kein gelöschter Termin aus den Backups 11.11.-09.12. ist heute live, der Kalender hat keine Überlappung.
Nebenbefund: Liegt die erste Folge in der Vergangenheit, füllt der Dialog die nächste Folge als Startdatum
ein - bei 2-/3-/4-wöchigen und monatlichen Sendungen baut dann jedes Speichern neu auf (§23.156 schützt die
gelöschten Folgen, die Planung künftiger Folgen geht aber verloren: `cc_schedule` hängt per ON DELETE CASCADE
an der Folge; heute 3 geplante künftige Folgen monatlicher Sendungen).

**Vorschlag (Evaluierung):**
- **A - Sicherheitsnetz:** `rememberDeletedEpisodes()` auch vor `deleteRemovedShowDayInstances()`;
  `editRebuildsEpisodes()` erkennt den Wochentag-Weg.  Klein, aber jedes Speichern baut weiter neu auf, und
  die strenge Prüfung würde das Speichern von 4 Sendungen mit gelöschter Folge unter einer anderen Sendung
  ablehnen, auch wenn nur die Beschreibung geändert wird.
- **B1 - Ursache:** Wochentag-Vergleich auch für Typ 3 überspringen (wie Typ 2; der Wochentag ergibt sich
  bei „monatlich nach Wochentag“ aus dem Startdatum).  Unverändertes Speichern aktualisiert dann die
  vorhandenen Folgen (wie wöchentlich): gelöschte bleiben gelöscht, Planung bleibt.
- **B2 - Nebenbefund:** Neuaufbau nur, wenn das Startdatum vom vorausgefüllten Wert (nächste Folge)
  abweicht, nicht schon wenn es vom gespeicherten ersten Datum abweicht.
- **Empfehlung:** Go für A + B1 (eine Bedingung, ein Aufruf, Abgleich in `editRebuildsEpisodes`), B2 als
  eigener Schritt nach Probe.  Aufwand A + B1 etwa 2-3 h mit Probe, Manual ×4, §23.157, TEST_PLAN A2.32.
  Risiko gering bis mittel (Kernpfad des Kalenders; Probe in zurückgerollter Transaktion je Typ).
- **Go 2026-12-10 für A + B1, B2 danach als eigener Schritt.**  Gebaut: `isMonthlyRepeat()` überspringt den
  Wochentag-Vergleich für Typ 2 und 3, `rememberDeletedEpisodes()` vor `deleteRemovedShowDayInstances()`,
  `editRebuildsEpisodes()` meldet einen wiederholten Sendungstag ohne Wochentag.  Probes 89/89
  (`monthly_rebuild_probe.php`, 5 gefährdete + 1 nie bearbeitete monatliche, 3 Kontrollsendungen) und 6/6
  (`net_null_day_probe.php`), §23.156-Probe weiter 25/25.  Die Warnung „nicht speichern“ gilt nur noch für
  Sendungen, deren erste Folge zurückliegt (B2): dort baut Speichern weiter neu auf, gelöschte Folgen bleiben
  gelöscht (§23.156), eingeplante Inhalte künftiger Folgen gehen verloren.
- **A2.32 + A2.33 ABGENOMMEN 2026-12-10** (Operator).  Gegencheck: Speichern 17:10 und 17:12 ohne neu angelegte Folge (`created` unverändert), gelöschte Folgen weiter gelöscht, Planung erhalten, keine Überlappung.
- **B2 GEBAUT 2026-12-10 (Go des Operators, §23.158):** `ShowService::nextEpisodeForForm()` (nächste Folge der
  Serie zur Serienzeit, auch verschoben; sonst wie bisher) für Dialog und Vergleich, `formStartReference()` im
  CC-2351-Fall, im wöchentlichen „nach vorne verschoben“ und in `editRebuildsEpisodes()`.  Probes 134/134,
  6/6, 25/25, `push_forward_probe.php` 6/6.  Ursprüngliche Notiz: Vergleich mit dem vorausgefüllten Datum
  statt mit `first_show`; dabei beachten: der Dialog
  übernimmt Datum UND Uhrzeit der nächsten Live-Folge, auch wenn sie zu einem einmaligen Sendungstag gehört
  (Probe: eine Sendung lässt sich deshalb unverändert gar nicht speichern - Überlappung an einem späteren
  Termin, Ablehnung richtig, Ursache die Vorbelegung).

### ✅ Passwortstärke für Benutzerkonten - GEBAUT 2026-12-09 (Go des Operators: 12 Zeichen; §23.155, ARCHITECTURE 0.187); A2.30 ABGENOMMEN 2026-12-09

Gebaut wie vorgeschlagen (Stufe 1).  **Stufe 2** (beim nächsten Login prüfen und zum Ändern
auffordern): **nicht gewünscht (Operator 2026-12-09)**, wird nicht gebaut.  Skizze zur Einordnung: nur
beim Login ist das Klartext-Passwort bekannt; Varianten wären Hinweis-Banner, Zwang zur Änderung oder
Admin-Übersicht.  Haken: DJs nutzen dasselbe Passwort in der Streaming-Software, eine Änderung in der
UI muss dort nachgezogen werden; reine Streaming-DJs melden sich nie im Web an.
- **A2.30 ABGENOMMEN 2026-12-09** (Operator, nach dem Apache-Neustart).  Feinschliff vorher: Erklärung
  als Tooltip-Symbol, Label ohne Doppelpunkt (fd60543f).  Gegencheck: Settings → General gespeichert
  16:05 (200), der Wert steht in `cc_pref`, kein Eintrag in `legacy.log` / `error.log`.

Heute prüft RASTATIME nur „nicht leer“.  Passwörter entstehen an vier Stellen, alle im Legacy-PHP:
Users-Seite (`AddUser`), eigenes Profil (`EditUser`, Platzhalter `xxxxxx` = unverändert), Zurücksetzen
per Mail (`PasswordChange`) und Import `users.csv` (nur neue Konten; leer = Zufallspasswort).  Die API
setzt keine Passwörter (nur `createsuperuser` mit den Django-Validatoren, Standard 8 Zeichen).
- **Vorschlag:** mindestens 12 Zeichen (Einstellung, 8-64), höchstens 72 Byte, keine Zeichenart-Regeln,
  Leerzeichen erlaubt (Passphrasen), Sperrliste der 20.000 häufigsten Passwörter (liegt mit Django schon
  lokal vor, BSD-Lizenz, kein Download), nicht Login, Vor-/Nachname oder E-Mail-Name, kein Ablaufzwang.
  Gilt beim Setzen; bestehende Passwörter bleiben.  Stufe 2 (eigene Entscheidung): beim nächsten Login
  prüfen und zum Ändern auffordern (DJ-Streaming-Programme laufen mit dem alten Passwort bis dahin weiter).
- **Befund 72 Byte:** PHP `password_hash` schneidet bcrypt-Passwörter still nach 72 Byte ab (gemessen mit
  PHP 8.5.12), Python `bcrypt` 5.0 lehnt sie ab (`verify_password` → False).  Ein längeres Passwort ginge
  im Legacy-Login, aber nicht über die API.  Die Obergrenze löst das mit.
- **Aufwand:** Prüfklasse, vier Aufrufstellen, Einstellung, Sperrliste im Repo, Probe, Manual ×4; etwa
  1 Arbeitstag.  Risiko gering (betrifft nur neu gesetzte Passwörter).

### ✅ Deaktivierte Tracks in der Library ausgegraut - GEBAUT 2026-12-09 (Go des Operators; §23.155); A2.30 ABGENOMMEN 2026-12-09

Gebaut mit Zeilen-Klasse (halbe Deckkraft, Checkbox voll) und dem Grund in der Spalte *Disabled*
statt eines Tooltips.  **A2.30 ABGENOMMEN 2026-12-09** (Operator); vorher im Browser gemessen: 94 von
2000 Zeilen blass, Checkbox voll, Auswahlfarbe bleibt, Spalte *Yes (expired)*.

`disabled` steckt schon in jeder Feed-Zeile (`getLibraryColumns`, auch wenn die Spalte ausgeblendet ist).
Zeile im `fnRowCallback` markieren (Library, Playlist-Builder, Kalender-Inhalte): grauer Text, halbe
Deckkraft, Auswahl bleibt erkennbar; Tooltip mit Grund (von Hand / abgelaufen / Enabled From in der
Zukunft) aus den vorhandenen Feldern.  Etwa 1-2 Stunden + Browser-Test + Manual ×4.  Risiko sehr gering.

### 🟡 24/7-Recorder: Encoder läuft über den Stundenwechsel, Vorlauf je Datei - DEFER (Operator 2026-12-09, Evaluierung 2026-12-09)

Messung 2026-12-09 an einer temporären Liquidsoap-Instanz (2.4.6, Dateiwechsel alle 5 s, Proben
`C:/Temp/optd/rec247_seamless/`): Heute startet `output.file` je Stunde einen neuen Encoder.  An jeder
Stoßstelle springt die Zeitachse um 9-25 ms, je Wechsel verschieden (mit dem üblichen Trimmen gehen
1-17 ms verloren, ohne Trimmen kommen bis 25 ms Encoder-Vorlauf dazu) - beim Durchhören ein kleiner Hüpfer.
- **Machbar (Stufe 1):** `ffmpeg.encode.audio` codiert einmal, `output.file` mit `%audio.copy` wechselt nur
  die Datei.  Gemessen: Stoßstelle exakt 0 Samples, wenn die Dateien als Bytes aneinandergehängt (oder ohne
  Trimmen dekodiert) werden.  Einzeln dekodiert fehlen weiter 529 Samples Decoder-Verzögerung (12 ms) plus
  der Anlauf des Decoders (ohne Bit-Reservoir ~7 ms, mit ~20 ms).
- **Vorlauf (Stufe 2):** 1 MP3-Frame (26,1 ms bei 44,1 kHz, fast genau die vorgeschlagenen 25 ms) vor
  jeder Datei würde den Anlauf abfangen.  Einstellung nur in ganzen Frames sinnvoll.  Braucht zwei
  abwechselnde Ausgaben oder eine Nachbearbeitung, verschiebt die Cue-Zeiten und braucht ein neues Feld im
  Vertrag (z. B. `preroll_samples`), damit RASTAREWIND den Vorlauf überspringt.
- **Vorbedingungen:** RASTAREWIND sagt, wie es Stunden aneinanderhängt (Bytes / MSE → Stufe 1 reicht,
  Vorlauf unnötig; je Datei dekodiert → Stufe 1 + 2 mit genauer Vertragsregel).  Nur MP3 und AAC (Ogg/Opus
  haben Kopfdaten je Datei).  Recorder auf eigener Clock, damit ein Encoder-Fehler den Sendebus nicht
  anhält.  Liquidsoap-Neustart in einem ruhigen Fenster.
- **Aufwand:** Stufe 1 etwa 1 Tag + 24-h-Probe an einer temporären Instanz; Stufe 2 etwa 2-3 Tage.

### 🟢 Datenbank voll: „Verbindungen für SUPERUSER reserviert“ (Befund 2026-12-07) - Pakete 1-3 GEBAUT + LIVE 2026-12-08 (Go, §23.154), A2.29 ABGENOMMEN 2026-12-08

Analyse 2026-12-08 (nur lesend): 4.152 Zeilen in `legacy.log` (15.11. 14:10-14:51, 22.11. 08:32-08:37,
02.12. 22:10-22:15; knapp daneben 01.12. 08:26 und 06.12. 16:31).  Jedes Mal lud EIN Browser auf
`/showbuilder` tausende `/library/artwork` (bis 136/s über HTTP/2, bis zu 2000 Zeilen je Seite), jede
Anfrage = ganze Legacy-Anwendung mit zwei Verbindungen (Session + Propel), mod_fcgid ohne Obergrenze
(Standard 100).  PLAYOUT hielt 19-31 Verbindungen, meist von beendeten kurzlebigen Threads.
`max_connections` 100, davon 3 Superuser → 97.  Kein Sendeausfall nachweisbar; DJ-Logins und API wären in
den Fenstern gescheitert (22.11. 08:37 API 500).
- **Paket 1:** `FcgidMaxProcessesPerClass 25` in httpd.conf + INSTALL_APACHE (höchstens 50 PHP-Verbindungen).
- **Paket 2:** Cover über signierten Link `cover.php` ohne Anwendung, Session und Datenbank; nie 4xx
  (Firewall-Wächter); `library/artwork` bleibt für alte Links.
- **Paket 3:** PLAYOUT-Threads schließen am Ende ihre Verbindung (`db_threads.py`, Probe 5 → 0).
- **LIVE 2026-12-08:** Tag `live-2026-12-08` (auf 656a6c10), master 568d2b3c + Hotfix 10b7c377 (der Feed
  lädt CoverUrl.php per require_once - die Composer-Classmap kannte die neue Klasse nicht, der Feed brach
  ca. 1 Minute mit "class not found" ab; in dieser Minute zeichnete niemand die Library).  Feed-Probe:
  158/200 Zeilen mit cover.php-Link, alle lösen auf; cover.php über Apache 200 / 304 / No-Cover, ~17-22 ms.
  httpd.conf (Sicherung `C:/Temp/optd/httpd.conf.before-fcgid-cap-20261208-115517`) + Apache-Neustart
  12:17 (login 200, API über den Proxy 200); PLAYOUT-Neustart 12:18 mitten in einem 53-min-Titel (Catch-up
  im selben Titel, Liquidsoap blieb).  Verbindungen der Rolle: vorher 14-16 (mehrere seit Stunden ungenutzt,
  am 2026-12-08 vormittags bis 33), danach 5-8; über drei Titelwechsel und die Sendungsgrenze 13:15 mit neuem
  Live Text konstant 6 (kurz 8, nach einer Minute wieder 6).
- **A2.29 ABGENOMMEN 2026-12-08** (Operator, Library mit 2000 Zeilen geblättert).  Gegencheck 14:48:
  heute 4.924 `cover.php`-Abrufe (4.923 × 200, 1 × 304, kein 4xx), letzter `/library/artwork`-Abruf 11:53
  vor dem Merge, letzter "verbleibende Verbindungen"-Eintrag in `legacy.log` am 02.12. 22:15, 6 Verbindungen.
- **Nebenbefund:** am 22.11. 08:37:38 lieferte die API für Datei 1708 einen 500er (während der
  Lösch-Aktion); die Datei blieb in der Library.  Vom Operator geprüft 2026-12-08 - erledigt.

### 🟡 `max_connections` auf 200 - Defer (Evaluierung 2026-12-08)

Mehr Luft, verschiebt das Limit aber nur.  **Vorbedingungen:** nach den Paketen 1-3 (§23.154) nähert
sich die Verbindungszahl trotzdem 97; PostgreSQL-Neustart in einem ruhigen Fenster mit frischem Backup;
danach PLAYOUT, API und Worker neu starten (langlebige Threads behalten sonst tote Verbindungen);
`FcgidMaxProcessesPerClass` dann mit anheben.

### 🟡 Zend_Db und Propel teilen sich eine Verbindung - Defer (Evaluierung 2026-12-08)

Würde den Bedarf je Legacy-Anfrage halbieren.  **Vorbedingungen:** Paket 1 reicht nicht (Anfragen warten
spürbar auf php-cgi); Konzept, wie Session-Schreiben und Propel-Transaktionen sich nicht ineinander
verhaken (Session-Write am Request-Ende innerhalb einer offenen Propel-Transaktion); Probe mit
Rollback-Fällen.

### 🔴 `idle_session_timeout` in PostgreSQL - No-Go (Evaluierung 2026-12-08)

Würde auch die langlebigen PLAYOUT-, API- und Worker-Verbindungen kappen, die dann mit Fehlern
abbrechen.  Nur neu bewerten, wenn alle Dienste getrennte Verbindungen sauber neu aufbauen.

### 💡 `application_name` je Dienst (Idee 2026-12-08)

PLAYOUT, API, Worker, Analyzer und Legacy setzen `application_name` (Django `OPTIONS`, PDO-DSN), damit
`pg_stat_activity` die Verbraucher direkt zeigt (die Analyse vom 2026-12-08 musste Ports Prozessen
zuordnen).  Klein; Vorbedingung: nächster ruhiger Neustart aller Dienste.

### 💡 Apache „ran out of threads“ beobachten (Idee 2026-12-08)

`http-error` meldet vereinzelt `AH00326: Server ran out of threads` (mpm_winnt, 64 Threads): 02.12.,
04.12. und 08.12. 12:29 - also schon vor der php-cgi-Obergrenze (§23.154), am 08.12. ohne Cover-Ansturm.
Anfragen warten dann, statt zu scheitern.  Vorbedingung für eine Evaluierung (`ThreadsPerChild` anheben,
Keep-Alive-Zeiten): die Meldung wird häufiger oder fällt mit spürbar langsamer UI / DJ-Logins zusammen.

### ✅ Dead-Air-Alarm mit Sendung und DJ + Webstreams / Line Inputs duplizieren - GEBAUT 2026-12-03 (§23.145, §23.146), ABGENOMMEN

Evaluierung 2026-12-03, Go des Operators für 1 und 2 „mit Absicherung, Entwarnung und DJ-Info“.
- Dead-Air-Alarm + Entwarnung: Sendung im Kalender zu Beginn der Stille + verbundener DJ mit Login.
- Library: Duplicate Webstream / Duplicate Line Input; alle Duplikat-Aktionen nur POST und mit
  Edit-Rechten (vorher ohne Prüfung).  Übersetzungen DE/ES der alten Einträge korrigiert.
- Tests 14 (pytest) + Probe 27 (`C:/Temp/optd/duplicate_probe.php`), TEST_PLAN A2.21/A2.22.
- PLAYOUT (12:13, Liquidsoap blieb) + Apache (12:14) neu gestartet 2026-12-03; PLAYOUT-Log sauber
  (Alarm-Monitor läuft, Sendungsgrenze 12:15 regulär), Duplikat-Routen ohne Login 302 wie alle Library-Aktionen.
- Duplikat im Browser (Line Input + Webstream) vom Operator ABGENOMMEN 2026-12-03.
- Dead-Air-Text (Sendung + DJ) vom Operator ABGENOMMEN (gemeldet 2026-12-06).  Erledigt, ausgeliefert in v1.15.0.

### ✅ „Description“ als Feld der erweiterten Library-Suche - ERLEDIGT ohne Code (Variante A vom Operator abgenommen, gemeldet 2026-12-06)

Befund 2026-12-03: Die erweiterte Suche zeigt je sichtbarer Spalte ein Feld (`library.js
setColumnFilter`); *Description* ist bei Tracks nur ausgeblendet (21.802 von 25.202 Tracks haben eine
Beschreibung).  **Variante A** (ohne Code): Spalte über „Show / hide columns“ einblenden, dann erscheint
das Feld.  **Variante B** (~15-20 Zeilen JS + Manual ×4): das Feld steht immer in der erweiterten Suche,
auch bei ausgeblendeter Spalte.
**Vorbedingung für B:** Operator hat A probiert und will die Spalte nicht in der Tabelle.
**Ergebnis:** Variante A reicht (Operator, gemeldet 2026-12-06); B entfällt.

### ✅ Show-Werte nach Sendungsende: Category, Own production, Hosts involved - GEBAUT + ABGENOMMEN 2026-12-02 (§23.143, f359be19)

Evaluierung 2026-12-02 (Teil 1), Go des Operators am selben Tag: Kategorie, Eigenproduktion,
Namen der Moderierenden und Hosts involved auch nach dem Ende einer Sendung bearbeiten (Edit Show
gibt es nur bei Episoden, die noch nicht zu Ende sind).
- Kalender → Extras → **Category** (neu): Dialog mit der Kategorie der Sendung, Vorschläge wie in
  Edit Show.  Nur Admin / PM.
- Kalender → Extras → **People Involved**: oben „The show (all episodes)“ mit Own production,
  Host names, Hosts involved, darunter wie bisher die Gäste der Episode.  Werte der Sendung nur
  Admin / PM, Hosts sehen sie schreibgeschützt (403 beim Speicherversuch); Gäste weiter Admin / PM
  / Hosts.
- Rechte laut Operator: Archive Online Admin / PM / Hosts, Teasers und Category Admin / PM.
- Werte gehören zur Sendung: eine Änderung gilt für alle Episoden und die Berichte aller Jahre.
- Keine Migration; Probe `C:/Temp/optd/show_values_probe.php` (36/36), TEST_PLAN A2.19.
- Abgenommen 2026-12-02: Apache neu gestartet, Category und People Involved vom Operator im Browser
  erfolgreich getestet (legacy.log: Category gesetzt, People Involved mit Own production, Hosts, Namen).

### ✅ Externe Mountpoints in der Hörerstatistik - GEBAUT 2026-12-02 (§23.144)

Go des Operators am 2026-12-02 mit den Entscheidungen: Einstellung unter Analytics → Listener Stats
(nicht Settings → Streams), Relays am User-Agent erkennen und abziehen, die vier
Überwachungs-Clients ebenfalls nicht mitzählen, Linie „Total“ in der Grafik.
- Ein Probeaufruf der öffentlichen Now-Playing-API des Anbieters (mit OK des Operators): beide
  Mounts mit Hörern je Mount; lokal 6 Verbindungen = 2 Relays + 4 Überwachungs-Clients, 0 Hörer.
- Sammler: AzuraCast-API / Icecast `status-json.xsl` / Shoutcast `statistics?json=1`, eine Abfrage
  je Statistikseite, Timeout 10 s; Relays über `/admin/listclients` am User-Agent abgezogen.
- Seite: Feld „External Mount Points“ (Super Admin / Admin), Statuszeile je externem Mount, Linie
  „Total“.  Anbieter- und Gerätenamen trägt der Operator ein (nicht im Repo; Vorschlag nur
  `Liquidsoap`).
- Tests 23 (pytest) + Probe 41 (`C:/Temp/optd/external_mounts_probe.php`), TEST_PLAN A2.20.
- **In Betrieb seit 2026-12-02 14:35:50:** PLAYOUT + Apache neu gestartet, Operator hat 2 Adressen und 3
  User-Agents gespeichert (14:34:49).  Erste Abfrage: Playout-Log „6 connection(s) not counted
  (Liquidsoap 1, Relay 1, Überwachung 4)“, lokaler Mount 0 statt 6, extern 6 + 1, Total 7; Status
  ext1/ext2 OK.  Offen nur noch der Blick des Operators auf die Seite (Linien, Statuszeilen).

**Ursprünglicher Eintrag (Defer 2026-12-02):**

**Befund 2026-12-02 (lesend):** Der Sammler im PLAYOUT (`history/stats.py`, alle 120 s) fragt nur
die Streams aus Settings → Streams per `/admin/stats.xml` ab.  Mount `rastatime` in den letzten 30
Tagen: Mittel 1,67 Hörer, höchstens 8, 82 % der Messungen ≤ 1 - die eine Verbindung ist fast immer
das Relay des Anbieters (AzuraCast).  Die eigentlichen Hörer hängen am Anbieter-Server und fehlen
in Listener Stats und Show Listener Stats.

**Evaluierung (Teil 2):** machbar ohne Migration - `cc_mount_name` nimmt beliebige Namen, die
Grafik zeigt eine Linie je Mount, Show Listener Stats addiert alle Mounts.
- Settings → Streams: neue Liste „External mount points“ (Bezeichnung, Typ, Adresse, Mount, an/aus;
  JSON in `cc_pref`, nicht im Repo).
- Sammler: Abfrage je Typ ohne Passwort - Icecast `status-json.xsl`, AzuraCast „Now Playing“-API,
  Shoutcast v2 JSON; Timeout 10 s, nach den lokalen Mounts; Status je Eintrag im Statusfeld der
  Listener-Stats-Seite.  Admin-Zugänge fremder Server nur, wenn es keinen öffentlichen Weg gibt.
- Optional: „ist Relay von Stream N“ zieht die Relay-Verbindung beim lokalen Mount ab (sonst zählt
  Show Listener Stats sie doppelt).
- Aufwand ~600-700 Zeilen (Hälfte Tests), ~1,5 Tage; wirksam nach PLAYOUT- (Liquidsoap bleibt) und
  Apache-Neustart.  Risiko niedrig bis mittel, nur Statistik; Summen springen ab dem Starttag.

**Vorbedingungen:**
- ~~Teil 1 (Show-Werte nach Sendungsende) abgeschlossen und abgenommen.~~ ✅ 2026-12-02
- Operator nennt den externen Server und den Typ (vermutlich AzuraCast beim Anbieter) und ob die
  „Now Playing“-API der Station öffentlich ist; ein einzelner lesender Probeaufruf an den Anbieter
  nur mit seinem OK (Stationsname in der Adresse).
- Entscheidung Relay-Abzug ja / nein.

### 🟡 Gäste mit Namen je Episode (People Involved) - Defer (Operator 2026-11-24)

Stufe 1 (Namen der Moderierenden je Sendung, §23.133) ist gebaut: jede Person mit Namen zählt
einmal im Jahr.  Gäste bleiben eine Zahl je Episode (Extras → People Involved) und zählen in jeder
Episode.

**Idee:** Im Episoden-Dialog statt (oder neben) der Zahl Namen aus demselben Verzeichnis
(`cc_person`), Zuordnung `cc_episode_person`.  Dann zählt auch ein Host der einen Sendung, der in
einer anderen zu Gast ist, nur einmal.

**Offen beim Go:**
- Soll ein wiederkehrender Gast einmal im Jahr zählen (Personen) oder weiter je Auftritt (heutige
  Regel)?  Die Jahresstatistik fragt vermutlich nach Personen.
- Gäste ohne Namen (nur Zahl) weiter erlauben - wie bei den Hosts als Übergang?
- Datenschutz: Gäste sind seltener öffentlich bekannt als Moderierende; nur PM/Admin sehen die Namen.

**Vorbedingungen:** Stufe 1 einige Wochen im Betrieb, Namen der Moderierenden weitgehend erfasst.

### 🟡 Liquidsoap-Dekodierprüfung auch im Preflight (nächste 48 h) - Defer (Operator 2026-11-24)

Anlass: Dead Air 2026-11-23 19:07-20:00 (eine Sendung lang) - Liquidsoaps eingebautes FFmpeg lehnte
eine MP3 ab, die das eigenständige ffmpeg ohne Meldung dekodiert.  Gebaut am 2026-11-24 (§23.132):
Prüfung beim Import (Variante a, verlustfreies Neuverpacken, sonst Ablehnung) und der Bestands-Scan
`scan_liquidsoap_decode`.  Offen als Sicherheitsnetz:
- **Preflight:** dieselbe Probe (`check_liquidsoap.liquidsoap_decodes`) für alle Dateien der nächsten
  48 h, alle 15 min (~300 Dateien ≈ 4 s, eigener kurzlebiger Prozess); Warnung im Dashboard + Alarm.
  Fängt auch Dateien, die erst ein künftiges Liquidsoap-Update unlesbar macht.
- **(b) Erkennung im Betrieb:** PLAYOUT bemerkt eine abgelehnte Anfrage (Queue leer statt Titel) und
  springt zur nächsten Zeile oder spielt eine Notfall-Playlist; **(c)** allgemeine Notfall-Playlist
  nach N s Stille.  Beide Architekturfragen, nicht bewertet.

**Erläuterung 2026-11-24 (Operator: bleibt im Backlog):**
- Deckt drei Lücken der Import-Prüfung ab: Liquidsoap-Update (anderes eingebautes FFmpeg), Dateien,
  die am Import vorbei geändert werden (direkt im Speicherordner ersetzt, Tag-Editor schreibt ein
  neues Cover - bei 8668 war das Bild die Ursache), Altbestand (heute per Scan erledigt).
- Zwischenspeicher (Pfad + Größe + Änderungszeit + Liquidsoap-Version): nur neue oder geänderte
  Dateien prüfen; nach einem Liquidsoap-Update automatisch alles.  Fail-open wie beim Import.
- **Grenze:** Autoloading und Auto DJ befüllen erst ~1 h vor Sendungsbeginn (23.11.: Episode 18:07
  geplant, Sendung 19:07) - für solche Sendungen nur ~45-60 min Vorlauf statt 48 h.
- Der Preflight warnt nur; gegen Stille auf Sendung helfen nur (b) oder (c).
- **Offen beim Go:** nur warnen oder auch automatisch neu verpacken (nicht für Dateien, die in den
  nächsten Minuten laufen); Alarm oder nur Dashboard-Warnung; auch Playlists / Smart Blocks ohne
  Einplanung prüfen (eher ein regelmäßiger, z. B. nächtlicher Bestands-Scan).

**Vorbedingungen:** Ergebnis des ersten vollen Bestands-Scans (2026-11-24: 25.311 Dateien, 2 Funde,
beide repariert) und einige Wochen Import-Betrieb; nach einem Liquidsoap-Update den Bestands-Scan
einmal wiederholen.

### ✅ ffmpeg 9.1: Analyzer anpassen, bevor ffmpeg im Studio aktualisiert wird - GEBAUT 2026-11-22 (Go B, §23.130)

**Erledigt 2026-11-22:** Ursache (1) ffprobe 9.1 schreibt den Kommentar als `comment-<Sprache>`
- beide Schreibweisen werden gelesen.  Ursache (2) war nicht ffprobe, sondern der AAC-Encoder von
9.1 (kleinere erste Frames) - die ADTS-Länge war schon immer nur eine Bitraten-Schätzung, ein
stiller Anfang machte aus 6 s rund 90 s.  Länge und Bitrate roher ADTS-Dateien kommen jetzt aus
der Summe der Pakete (auch `probe_duration`).  Tests unter 9.0.1 und 9.1 grün; CI testet 9.0.2
(py3.11) und 9.1.0 (py3.13).  Der Studiorechner kann bei der nächsten Komponentenrunde auf 9.1.

Befund 2026-11-22: der GitHub-Runner bekam per Chocolatey ffmpeg 9.1.0 (letzter grüner Lauf
2026-11-17 mit 9.0.2, Studio 9.0.1).  Zwei Analyzer-Tests schlugen fehl:
`test_wav_with_id3_chunk` (der Kommentar aus dem ID3-Chunk einer WAV-Datei fehlt - beim Import ginge
der Kommentar verloren) und `test_raw_adts_with_id3_header_does_not_abort` (Länge einer rohen AAC
mit ID3-Kopf 3,50 statt ~3 s).  Sofortmaßnahme (Go A): CI auf ffmpeg 9.0.2 festgeschrieben
(`.github/workflows/python.yml`), COMPONENTS.md vermerkt „noch nicht auf 9.1".
**Zu tun (B):** ffmpeg 9.1 in einem Testordner nachstellen (Download mit OK des Operators), die
Tag-Zuordnung (WAV-Kommentar) und die Längenbestimmung im Analyzer an 9.1 anpassen, Tests für beide
Versionen, dann den CI-Pin anheben.
**Vorbedingung:** vor jedem ffmpeg-Update auf dem Studiorechner (nächste Komponentenrunde) oder
wenn 9.0 aus der Pflege fällt.

### ✅ Firewall-Wächter sperrt nach „Unblock" und nach erfolgreichem Login erneut - (a) + (b) GEBAUT 2026-11-21 (Go, §23.125); (c) + (d) GEBAUT 2026-12-06 (Go, §23.147) (Befund 2026-11-21 Mittag)

Ein DJ (Show Source) wurde viermal nach 1-3 Minuten getrennt.  Ablauf: sein Encoder schickte
um 12:10 und 12:48 ein falsches Passwort und wiederholte sofort - je fünf Ablehnungen in rund
2 s, also sofort die Login-Bremse in PLAYOUT (5 in 10 min, 15 min).  Der Firewall-Wächter
(`infra/scripts/rt-firewall-watch.ps1`, alle 5 min, Rückblick 60 min, ab 5 × „DJ bad password"
eine Windows-Firewall-Regel für 24 h) machte daraus um 12:12 eine Sperre.  Nach jedem „Unblock"
unter System Status (räumt alle Ebenen) verband sich der DJ mit dem richtigen Passwort - und
der nächste Wächterlauf zählte dieselben alten Fehlversuche (noch im 60-min-Fenster, x10)
erneut und sperrte wieder; die laufende Verbindung riss 5-6 s danach ab (Liquidsoap „Timed out
after waiting for 5 s": 12:52:08 → 12:52:13, 12:57:06 → 12:57:12, 13:02:06 → 13:02:12).  Erst
der Eintrag in die Allowlist (13:06) beendete die Schleife (13:07:06 „skipped").
**Lücken:** der Wächter kennt weder das „Unblock" des Operators noch einen erfolgreichen Login
nach den Fehlversuchen; 24 h Firewall für fünf Fehlversuche in 2 s (ein Tippfehler mit
schnellem Encoder-Retry) ist härter als die PLAYOUT-Bremse.
**Mögliche Schritte (keiner beauftragt):** (a) „Unblock" merkt sich einen Zeitpunkt, der Wächter
zählt nur Fehlversuche danach; (b) der Wächter zählt für eine Adresse nur Fehlversuche nach
ihrem letzten erfolgreichen DJ-Login; (c) DJ-Fehlpasswörter ganz der PLAYOUT-Bremse überlassen
oder milder (höhere Schwelle, kürzere Sperre); (d) PLAYOUT zählt einen Retry-Burst desselben
Encoders als einen Fehlversuch.
**Evaluierung (a) + (b) 2026-11-21 - Empfehlung Go für beide, wartet auf Entscheidung:** (a) „Unblock" (Oberfläche und `rt-blocks.ps1`) schreibt je Adresse den Zeitpunkt in `<config dir>/unblocked.txt`, der Wächter ignoriert in allen drei Zählern (4xx, Scanner, DJ-Passwort) die Zeilen bis dahin - eine Datei statt der legacy.log-Zeile, damit das Skript nicht am Log-Wortlaut hängt; (b) der Wächter liest auch die „accepted"-Zeilen der DJ-Logins und zählt Fehlpasswörter einer Adresse nur nach ihrem letzten Erfolg (wie die PLAYOUT-Bremse, die beim Erfolg schon zurücksetzt).  Etwa 8-10 Dateien, ~150-200 Zeilen, keine Migration, kein Neustart (Wächter greift beim nächsten 5-min-Lauf, PHP sofort); Probe: Replay des 2026-11-21 mit -DryRun und injizierbarer Uhr.  Mit (a) oder (b) wären 12:52/12:57/13:02 nicht gesperrt worden; die erste Sperre um 12:12 bleibt (dafür wäre (d) nötig).
Vorbedingung: Evaluierung und Go des Operators.
**Datenpunkt 2026-11-24 für (c)/(d):** der Encoder einer DJ-Sendung wählte von 09:37 bis 09:40 (vor dem
5-Minuten-Fenster) und von 10:00 bis 10:26 (nach dem Sendungsende) alle 2 s erneut - 756 Abweisungen,
alle `not-host, not counted`; der Wächter zählt nur `rejected (bad password)`, keine Sperre.  Retry-Serien
ohne Passwortfehler sind also schon unschädlich; (d) betrifft nur echte Fehlpasswörter.
**Evaluierung (c) + (d) 2026-12-06 - Go des Operators am selben Tag ((c) mit 1 h), GEBAUT (§23.147):** Bestand seit dem
Go-Live: 5 Firewall-Sperren wegen DJ-Passwort - eine Probe (Test-Adresse 2026-10-06) und vier am 2026-11-21
(derselbe DJ); kein echter Rateversuch, dagegen 711 Scanner-Sperren.  (d) PLAYOUT zählt dasselbe falsche
Passwort desselben Logins von derselben Adresse innerhalb von 10 min nur einmal (Vergleich über einen
HMAC mit Zufallsschlüssel je Prozess, nur im Speicher, nie im Log); Wiederholungen loggen
`rejected (bad password, repeated - not counted)` und zählen damit auch im Wächter nicht.  Ein Encoder, der
40 min mit demselben alten Passwort weiterwählt, erreicht die Wächter-Schwelle trotzdem (Rückhalt gegen den
Speicherverbrauch, dazu die Warnung §23.142).  (c) eigene Sperrdauer für DJ-Passwörter (Vorschlag 1 h statt
24 h, Parameter `-BadPasswordBlockHours`), Scanner / 4xx bleiben 24 h.  Mit (d) wäre am 2026-11-21 (Encoder-Wiederholung, also dasselbe Passwort) auch die
erste Sperre (12:12) nicht entstanden.  **Live:** Wächter-Teil (c) seit dem Lauf 2026-12-06 10:52 (Skript im Repo),
PLAYOUT-Teil (d) seit dem PLAYOUT-Neustart des Operators 2026-12-06 14:55 (Liquidsoap lief weiter, Catch-up sauber,
keine Fehlerzeile).  Abnahme beim nächsten echten Tippfehler eines DJs (Log zeigt dann `repeated - not counted`).

### ✅ Kalender als PDF exportieren (Monat / Woche / Tag) - GEBAUT 2026-11-21 (Go B in zwei Stufen, Zeit + Sendung, A4 quer, kein Monatsraster; §23.124)

Wunsch des Operators 2026-11-21: ein Knopf über dem Kalender-Raster links von Day/Week/Month,
der die aktuelle Ansicht als PDF ausgibt.  Variante 1 wie Kalender bzw. Widget Multi-View
Schedule, Variante 2 der Tag als Liste wie die Widgets Weekly Schedule / On Air Today.
Befund: Kalender ist FullCalendar 6 (Knopf als eigener Toolbar-Knopf machbar); pdfmake 0.1.70
samt Schriften liegt schon im Projekt (Playout History, direkter Download, Vektortext); 24-35
Sendungen pro Tag (week-info der nächsten 14 Tage) - ein Monatsraster mit allen Sendungen ist
auf A4 nicht lesbar, der Bildschirm kürzt dort selbst.
**Technik-Optionen:** (A) Druckansicht des Browsers mit eigenem hellen Print-CSS (1:1, aber
PDF über den Druckdialog, Raster-Höhe und dunkles Theme per CSS); (B) pdfmake im Browser
(direkter Download, Layout aus den Kalenderdaten selbst gebaut); (C) Bildschirmfoto als PDF
(neue Bibliotheken, Rasterbild) - nein; (D) serverseitig (Edge headless, dompdf, reportlab) -
neuer Prozess oder neue Abhängigkeit auf der Sendemaschine - nein.
**Vorschlag:** B in zwei Stufen - Stufe 1 Listen (Tag, Woche je Tag, Monat je Tag, ~1 Tag),
Stufe 2 Raster für Woche und Tag wie Multi-View (+1,5-2 Tage), Monatsraster nur gekürzt.
Vorbedingungen: Go je Stufe; offen: Spalten der Liste, Papierformat (A4 quer?).

### ✅ Pegel der DJ-Eingänge (Master Source / Show Source) - Variante 3 GEBAUT 2026-11-21/22 (Go: Schalter an, -23 LUFS fest; §23.129; ABGENOMMEN 2026-11-24); Variante 2 bleibt Defer

**Abnahme 2026-11-24 (24/7-Aufnahme, nach Stereo Tool, ffmpeg ebur128):** dieselbe DJ-Sendung wie am
2026-11-17, DJ vorab verbunden 09:40:01, on air 09:45:00 bis zum Sendungsende 10:00:00.
- DJ 09:45-10:00 **-16,8 LUFS** (2026-11-17 ohne Regelung: -9,0); Line-In-Sendung davor -16,6,
  Sendeplan danach -16,4, Dateien 08:00-08:15 -16,4 LUFS - der DJ liegt jetzt auf Programmhöhe statt
  ~7 dB darüber.
- Jede Minute -16,1 bis -18,2 LUFS (2026-11-17: -6,5 bis -12,1); LRA 5,6 LU (vorher 10,9).
- True Peak gesamt +0,4 dBTP (vorher +1,6); nur 2 von 15 Minuten über 0 dBTP (+0,1 / +0,4, vorher 12
  von 15) - dekodierte 128-kbit/s-MP3, Überschwinger der Kodierung inbegriffen.
- Einstieg: 3 s fast still (Rauschboden des DJ-Eingangs, Spitze -51 dBFS, wie am 17.11.), dann die
  bekannten ~2 s laut (Momentary -3,6 / -11,7 LUFS, Spitze -0,1 dBFS), ab der dritten Sekunde nach dem
  Einsatz -15 bis -20 LUFS.  Die stillen 3 s wurden nicht angehoben (Schwelle -45 LUFS greift); nach
  Gehör nicht geprüft.
- Variante 2 (fester Gain je DJ) nicht nötig.

Befund 2026-11-18 (Operator: eingewählte DJs etwa -10 dB, Sendeplan etwa -20 dB): Die R128-Anpassung
ist ein Gain pro Datei (Messung beim Import). Line-In und Webstreams haben ein eigenes Gain-Feld,
Master Source und Show Source keines - sie laufen mit dem Pegel, den der DJ-Encoder liefert. Stereo
Tool („16 LUFS clean", fest +7 dB, kein AGC) bearbeitet sie mit, gleicht aber nicht an.
24/7-Aufnahme 2026-11-17 (nach Stereo Tool): DJ-Sendung einer Schule 09:45-10:00 -9,0 LUFS, True
Peak +1,6 dBTP (jede Minute -8 bis -12 LUFS, Spitzen bei oder über 0 dBFS); Line-In-Sendung davor
-16,2 LUFS, Sendeplan danach -17,5 LUFS. Kurztest derselben Schule 2026-11-16: -45 LUFS.

**Optionen (Evaluierung 2026-11-18):**
- (3) Empfehlung Go: automatische Pegelregelung nur auf den DJ-Eingängen - Liquidsoap
  `normalize(lufs=true)` (Stdlib 2.4.6) vor dem Umschalter, Ziel -23 LUFS, Gain-Grenzen und
  Schwelle, `track_sensitive=false` (ICY-Titel des DJs dürfen den Gain nicht zurücksetzen),
  Schalter unter Settings -> Streams, live abschaltbar. Etwa 15 Dateien, keine Migration;
  Parameter vorher an einer Offline-Probe einstellen.
- (2) Defer: fester Gain für Master Source (Settings -> Streams) und je Sendung (Live Stream
  Input), über die Login-Antwort an Liquidsoap. Etwa 30 Dateien, Migration auf `cc_show`; der
  Wert muss je DJ erst ermittelt werden.

**Vorbedingungen für (2):** nur falls nach (3) ein DJ außerhalb des Regelbereichs bleibt (etwa
leiser als -35 LUFS) oder (3) nach Gehör nicht taugt.

### ✅ Publish to My Podcast: Veröffentlichung bis zu einem Datum - GEBAUT 2026-11-14 (Go B, Datum inklusive, Download mitgesperrt; §23.113; Migration 0084 live 2026-11-14 vom Operator, Probe 27/27)

**Wunsch (Operator 2026-11-14):** Beim Veröffentlichen eines Tracks im Sender-Podcast festlegen, dass er nur
bis zu einem bestimmten Datum veröffentlicht bleibt.

**Ist-Stand:** „Publish" legt eine Zeile in `podcast_episodes` an (Sender-Podcast id 1, öffentlich, derzeit
2 Episoden vom 2026-11-13); „Unpublish" löscht sie.  Diese eine Zeile entscheidet an vier Stellen: RSS-Feed
(`PodcastService::createStationRssFeed`), Datei-Download für Podcast-Apps (`Acl_plugin::isVerifiedDownload`
→ `StationPodcast::hasEpisodeForFile`), öffentliche Podcast-Seite (`IndexController`, `getPodcastEpisodes`)
und Status im Publish-Dialog.  Es gibt kein Ablaufdatum und keinen Zeitplan.

**Optionen:**
- **A - Ablauf beim Lesen:** neue Spalte `podcast_episodes.published_until` (Datum, leer = ohne
  Ende).  Alle vier Stellen blenden abgelaufene Episoden aus, auf die Minute genau, ohne Hintergrundlauf.
  Die Zeile bleibt: Der Dialog zeigt „abgelaufen am …" und lässt das Datum verlängern oder neu
  veröffentlichen.
- **B - Automatisch zurückziehen:** gleiche Spalte, dazu ein TaskManager-Lauf, der abgelaufene Episoden
  wie „Unpublish" löscht.  Hängt am Task-Takt (läuft mit den Playout-API-Aufrufen, also einige Minuten
  verspätet), ohne zusätzlichen Lesefilter steht die Episode bis dahin noch im Feed; danach ist nicht mehr
  sichtbar, was wann veröffentlicht war.  (Nachgemessen 2026-11-14, siehe Evaluierung B: höchstens etwa
  7 Minuten nach Mitternacht.)
- **C - ohne Schema (JSON-Einstellung je Episode):** keine Migration, aber Filter nur in PHP, verwaiste
  Einträge, kein SQL-Join.  Nicht empfohlen.

**Offene Entscheidungen:** (1) Datum inklusive - „bis 31.12." heißt am 31.12. noch online, ab 01.01. 00:00
Senderzeit weg (Vorschlag; das Track-Ablaufdatum zählt dagegen ab 00:00 des Tages als abgelaufen).
(2) Download sperren: ja (Vorschlag) - sonst bleibt die Datei über den bekannten Link abrufbar; bereits
heruntergeladene Kopien in Hörer-Apps kann niemand zurückholen.  (3) Datum auch für schon veröffentlichte
Episoden nachträglich setzbar: ja (im Dialog, „Change").

**Evaluierung (Option A):**
1. **Machbarkeit:** ja, alles im vorhandenen Stack (Legacy PHP + eine Django-Migration).
2. **Eingriff:** eine Spalte (Migration 0084, nullable), Propel-Modell + Map von Hand, Django-Modellfeld;
   Filter in Feed, Download-Prüfung, öffentlicher Seite, Dialog-Status; REST `rest/media/{id}/publish`
   nimmt das Datum an; Publish-Dialog bekommt ein Feld „Published until" (YYYY-MM-DD, leer = ohne Ende)
   und bei „Published on" das Datum mit „Change"; Liste „My Podcast" zeigt die Spalte.  Kein Playout-Pfad.
3. **Aufwand:** ca. 300-400 Zeilen in 12-15 Dateien, keine neue Abhängigkeit; Übersetzung de/fr/es;
   Manual PODCASTS ×4.
4. **Dauer:** ca. 1 Arbeitstag (Bau 4-6 h, Prüfung + Doku 2 h).
5. **Sinn:** Zeitlich begrenzte Inhalte (Rechte, Aktionen, Gewinnspiele) verschwinden pünktlich von selbst,
   ohne dass jemand an „Unpublish" denken muss.  Heute noch wenig Episoden, der Nutzen wächst mit dem Podcast.
6. **Empfehlung:** Go für A, Datum inklusive, Download mit gesperrt.  *(Überholt: nach der Evaluierung B
   unten Empfehlung B.)*
7. **Risiko:** niedrig - nur Feed, Download und Dialog des Sender-Podcasts, kein Sendebetrieb.  Fehlerbild:
   Feed oder Dialog mit Fehler 500 bis zum Rückbau (Podcast-Apps zeigen solange den alten Stand).  Reihenfolge
   zwingend: erst Migration (Operator), dann Legacy-Code (sonst fragt der Feed eine fehlende Spalte ab).
   Rückfall: `git revert`, die leere Spalte darf bleiben.

**Evaluierung (Option B, Operator-Wunsch 2026-11-14):**

*Nachgemessen:* Der TaskManager läuft nur in Legacy-`/api/`-Anfragen ohne Login.  Heute 10-14 Uhr: Playout
schickt `push-stream-stats` alle 2 Minuten (120 in 4 h), dazu `notify-media-item-start-play` je Titel und die
Widget-Abrufe `/api/track`.  Der Takt steht also mindestens alle 2 Minuten.  Vorbild im Code:
`TrackExpiryTask` (stündlich, Track-Ablaufdatum) - gleiches Muster, eigene Spalte, Spaltenprüfung vor der
Migration (`trackDatesReady`).

1. **Machbarkeit:** ja.  Neue Klasse `StationPodcastExpiryTask` in `TaskManager.php` (wird automatisch
   erkannt), Intervall 5 Minuten.  Sie löscht die Episoden des Sender-Podcasts, deren `published_until`
   vor dem heutigen Tag in der Senderzeitzone liegt - genau wie der Knopf „Unpublish", mit einer Logzeile
   je Episode.  Holt verpasste Läufe beim nächsten Mal nach (Abfrage „vor heute", nicht „gestern").
2. **Eingriff:** eine Spalte `podcast_episodes.published_until` (Datum, Migration 0084, leer = ohne Ende),
   gelesen/geschrieben per SQL ohne Änderung der generierten Propel-Klassen; Django-Modellfeld.  Feed,
   Download, öffentliche Seite und Dialog-Status bleiben unverändert - eine Episode ist da oder nicht.
   Neu: Feld „Published until" im Publish-Dialog (leer = ohne Ende, kein Datum in der Vergangenheit), bei
   „Published on" das Datum mit „Change"; REST `rest/media/{id}/publish` nimmt das Datum an; Liste
   „My Podcast" zeigt die Spalte.  Kein Playout-Pfad (der Task läuft nur im Takt von dessen API-Aufrufen,
   eine Abfrage auf ~215 Zeilen, Fehler abgefangen).
3. **Aufwand:** ca. 250-350 Zeilen in 12-14 Dateien, keine neue Abhängigkeit; Übersetzung de/fr/es.  Das
   Manual hat noch KEIN Kapitel zu My Podcast (nur Erwähnungen in ARCHIVING und USERS_AND_ROLES) - neues
   Kapitel MY_PODCAST ×4 + Inhaltsverzeichnis ×4 (Publish, Unpublish, Feed, Datum).
4. **Dauer:** ca. 1 Arbeitstag (Bau 4-5 h, Prüfung 1-2 h, Doku mit neuem Kapitel 2 h).
5. **Sinn:** wie A - zeitlich begrenzte Inhalte verschwinden von selbst.  Einfacheres Modell: „abgelaufen"
   heißt dasselbe wie „Unpublish".  Die Verspätung (höchstens ~7 Minuten nach Mitternacht) spielt keine
   Rolle: Podcast-Apps holen den Feed ohnehin nur alle paar Stunden.
6. **Empfehlung:** Go für B (statt A).  Weniger berührte Lesestellen (eine Wahrheit: Zeile da oder nicht),
   bewährtes Muster, Code darf schon vor der Migration live sein.  A nur, wenn abgelaufene Episoden
   sichtbar bleiben und sich mit ursprünglichem Veröffentlichungsdatum verlängern lassen sollen.
7. **Risiko:** niedrig.  Live-Auswirkung: keine auf den Sendebetrieb.  Fehlerbild: falsche Datumsabfrage
   zieht zu viel oder zu wenig zurück - begrenzt auf Episoden MIT Datum (`published_until IS NOT NULL`),
   jede Löschung im Log, Dateien bleiben in der Library, Wiederveröffentlichen jederzeit; Probe in
   zurückgerollter Transaktion vor dem Einschalten.  Rückfall: `git revert`, die leere Spalte darf bleiben.

*Unterschied zu A für den Betrieb:* Nach Ablauf ist die Episode weg, als hätte jemand „Unpublish" gedrückt.
Wer sie wieder will, veröffentlicht neu - sie bekommt dann ein neues Veröffentlichungsdatum und steht in den
Podcast-Apps wieder oben.  Was wann veröffentlicht war, steht nur noch im Log.

💡 Später möglich: Standard-Laufzeit für neue Episoden (z. B. 30 Tage) in den Einstellungen von My Podcast.

### ✅ Menüpunkt Widgets → Song Request + Suchfeld im Song-Request-Widget - GEBAUT 2026-11-13 (Go A + C, §23.111; API-Neustart 2026-11-14); eigene Texte (B) GEBAUT 2026-11-14 (§23.112)

Operator-Frage 2026-11-13: warum fehlt das Song-Request-Widget unter WIDGETS?  Lücke, keine Entscheidung: die
Widget-Seiten entstanden 2026-05-22 (Vorschau, Texte, Einbettungscode), das Widget kam 2026-06-07 als Phase 4
des Song-Request-Features (`eca37b84`) nur mit der Pool-Auswahl unter Settings → General.  Zugang heute nur über
die Adresse `/embed/song-request` (Manual SONG_REQUESTS §6).

**Nebenbefund (wichtiger als der Menüpunkt):** das Widget hat kein Suchfeld und zeigt ohne Suchbegriff höchstens
500 Titel (`AVAILABLE_LIMIT`, sortiert nach Künstler).  Der Pool hat 5.124 Titel; Titel 500 ist noch beim
Buchstaben A - rund 90 % des Pools sind für Hörer unerreichbar.  Die API kann schon suchen (`?q=`, ab 2 Zeichen,
höchstens 25 Treffer), das Widget nutzt es nicht.  Nutzung: letzte Wünsche 2026-06-16 (15 gespielt, 3 verfallen),
im November 3 Aufrufe der Widget-Seite.

**Optionen:**
- **A Seite** Widgets → Song Request: Status (Pool gesetzt, Zahl der wünschbaren Titel, offene Wünsche, Blöcke mit
  „Use requests", Link zur Pool-Auswahl), Vorschau (dunkel), Einbettungscode mit Script-Zeile, Parameter
  `theme`.  Controller-Aktion, View, Navigation; keine Einstellung, keine Migration.
- **B Texte** wie auf den anderen Widget-Seiten: 8 Texte (Laden, keine Titel, Knopf, Erfolg, doppelt, Limit,
  Fehler, nicht verfügbar) als cc_pref, leer = übersetzter Standard (folgt heute schon der Standardsprache).
- **C Suchfeld** im Widget: über der Tabelle, Verzögerung 300 ms, ab 2 Zeichen Suche über den ganzen Pool,
  leer = Liste wie heute mit Hinweis „Suchen Sie in 5.124 Titeln"; Trefferzahl 25 → 50 (API-Konstante).  Drossel
  60 Suchen/min je IP reicht mit Verzögerung.

**Aufwand:** A ~3-4 h (≈ 250 Zeilen PHP/phtml, Übersetzungen de/fr/es), B ~2 h (Formular, 8 Getter/Setter,
Template), C ~2-3 h (≈ 70 Zeilen JS + Template, API-Test); Manual WIDGETS + SONG_REQUESTS ×4, CHANGELOG ~1-2 h.
A + C ≈ 1 Tag, mit B ≈ 1¼ Tage.  Legacy live ohne Neustart; nur C mit Trefferzahl 50 braucht einen API-Neustart.

**Risiko:** niedrig - nur Verwaltungsseite und öffentliche `/embed/`-Seite, Sendebetrieb unberührt.  Fehlerbild:
Widget lädt nicht oder Suche läuft in die Drossel (429 → Meldung „Limit erreicht").  Rückfall: Revert, Legacy
sofort wirksam.  Keine neue öffentliche Schnittstelle (Such-Endpunkt ist schon offen).

**Empfehlung:** Go für A + C; B nur, wenn eigene Formulierungen gewünscht sind (die Texte folgen schon der
Standardsprache).

**Go 2026-11-13:** A + C; B nicht gewünscht.  Korrektur zur Evaluierung: die Hörertexte hatten gar keine
Übersetzung (nur englisch) - de / fr / es im selben Paket ergänzt.
**Gebaut 2026-11-13:** Seite (`EmbeddablewidgetsController::songRequestAction`,
`Application_Service_SongRequestStatus`, Menüpunkt nach Track History), Suchfeld im Widget (300 ms Verzögerung,
alte Antworten verworfen, Hinweis „die ersten 500 von …" / „verfeinern"), API `SEARCH_LIMIT` 50 + `limit`.
Nebenbefunde im selben Paket: Antwort auf einen Wunsch erscheint unter dem angeklickten Titel (stand nach
500 Zeilen außer Sicht), lange Titel schneiden den Knopf nicht mehr ab.  Geprüft: API-Tests 5, Browser lesend
(Suche, Hinweise, Antwortzeile mit abgefangenem Senden, Seite).
**API-Neustart 2026-11-14 13:30** (Operator): Suche liefert 50 Treffer mit `limit`, das Widget zeigt den
Hinweis „verfeinern" (geprüft 13:46, Pool inzwischen sechs Tagesplaylists = 20.142 Titel).  💡 Die Widget-Seiten sind
insgesamt englisch (keine Übersetzung), die neue auch.

**Go B 2026-11-14:** Operator möchte eigene Texte.  **Gebaut 2026-11-14:** Abschnitt *Listener texts* auf
Widgets → Song Request, zwölf Texte statt der acht der Evaluierung (mit C kamen Suchfeld, keine Treffer und
die beiden Hinweise dazu).  Eine Einstellung `widget_song_request_texts` (JSON) statt zwölf Zeilen (das Widget
liest sie bei jedem Aufruf); leer = Standardtext in der Sendersprache, im Feld grau zu sehen (auch wenn die
Verwaltung in einer anderen Sprache läuft).  Zahlen als `{total}` / `{shown}`.  Geprüft: CLI (Übersetzungen,
Formular, Speichern in zurückgerollter Transaktion), Browser ohne Speichern (Seite, Tooltips, Widget-Kopie mit
eigenen Texten).  Kein Neustart nötig.

### ✅ Widgets passen ihre Höhe selbst an (statt fester iframe-Höhe) - GEBAUT 2026-11-12 (Go A, Stufe 1 + 2, `c86b26fb`, §23.106; Nebenbefunde mit erledigt)

**Befund:** jedes Widget ist ein iframe mit fester Höhe und `scrolling="no"` (Weekly 670×670, Multi-View 100 %×600,
Track History 100 %×500, On Air Today 340×250 …).  Wächst der Inhalt (mehr Zeilen, `?limit=`, `?art=on`), wird er
abgeschnitten; Weekly ist auf dem Handy breiter als der Bildschirm.  Kein Widget meldet heute seine Höhe nach außen
(kein postMessage / ResizeObserver).

**Optionen:**
- **A (empfohlen) iframe mit Höhenmeldung:** das Widget misst seinen Inhalt (ResizeObserver) und schickt die Höhe per
  `postMessage`; ein kleines Skript auf der Website (`/embed/embed.js` oder ~15 Zeilen inline) setzt die iframe-Höhe.
  Auto-Modus nur nach Handshake mit dem Skript - ohne Skript bleibt alles wie heute (feste Höhe als Rückfall).
  Isolation, gleicher Ursprung für die Daten (kein CORS), Theme/Sprache bleiben.  Pro Widget ein Inhaltshöhen-Modus:
  Weekly ohne innere 520-px-Leiste, Multi-View FullCalendar `height: auto`, Track History ohne 100vh-Liste, Modale
  an die sichtbare Stelle (Skript meldet den sichtbaren Ausschnitt).  Player-Leiste bleibt fest (56/80 px).
- **B JavaScript-Widget ohne iframe** (Custom Element + Shadow DOM, Daten per fetch): Höhe automatisch, aber
  Neubau aller neun Widgets, CORS auf `/embed/*-data`, Übersetzungen in den Client, FullCalendar im Shadow DOM
  ungewiss, unser JS läuft mit vollen Rechten in der Website.  🔴 nicht empfohlen.
- **C nur Snippet ändern** (`height: 80vh` + innerer Scroll): sofort, kein Code, passt sich der Bildschirmhöhe an,
  aber nicht dem Inhalt.  Als Übergang möglich.

**Aufwand A:** Stufe 1 (Kindskript, Website-Skript, Inhaltshöhe für Now Playing, Next/Latest, On Air Today, Weekly)
~1 Tag; Stufe 2 (Multi-View, Track History, Song Request, Modale) ~1 Tag; Snippets auf 8 Widget-Seiten, Manual
WIDGETS ×4, Architektur-§ ~½ Tag.  Kein Neustart (Legacy-PHP/JS live), keine Migration.

**Risiko A:** niedrig - Sendebetrieb unberührt (nur `/embed/`-Seiten).  Fehlerbild: falsche Höhe auf der Website
(Ober-/Untergrenze klemmen), Rückfall Skript aus dem Snippet nehmen bzw. Revert.  Externes Skript = Vertrauen der
Website in unseren Server (Alternative: Inline-Listener ohne fremde Datei, oder SRI-Hash).  Cookie-Consent-Plugin
der Website muss Skript und Frame zulassen (wie heute schon den Frame).

**Vorbedingungen:** Operator-Go für A (Stufe 1, optional 2); vorher klären, ob das Joomla der Website `<script>` in
Modulen erlaubt (sonst Weg über Template/Custom-HTML-Modul ohne Editor-Filter).

**Umsetzung 2026-11-12:** Operator-Go A Stufe 1 + 2, Joomla erlaubt Scripts in Modulen.  Gebaut wie oben (Kindskript
`autoheight.js` in allen neun Widgets, `/embed/widgets.js` als statische Datei, Auto-Modus nur nach Handshake, Multi-View
80 % der Fensterhöhe, Dialoge im sichtbaren Ausschnitt, Messung zusätzlich sekündlich wegen gedrosselter Fremd-Frames),
Embed-Codes und Vorschauen auf sieben Widget-Seiten, Manual WIDGETS/SONG_REQUESTS/API ×4.  Nebenbefunde im selben
Commit: `min_sec`, Frame-Regel ohne Groß-/Kleinschreibung (wirksam nach Apache-Neustart), fünf Legacy-Lesepfade hinter
dem Schalter, `show-tracks` ohne Webstream-URL/Login, `show-history-feed` antwortet anonym.  Offen: Script-Zeile auf
der Website eintragen (Operator).

### 🟡 Speicher-Warnung vor einem ohnehin geplanten Liquidsoap-Neustart - Defer (Operator 2026-11-12)

In der Nacht zum 2026-11-12 kam der Alarm „Audio engine memory high" um 03:15, 03:45 und 04:15
(OK): die Banner-Schwelle `RASTATIME_LIQUIDSOAP_MEMORY_WARN_MB` (2816 MB) lag unter dem Stand vor
dem Fenster, der weiche Neustart (`RASTATIME_LIQUIDSOAP_RESTART_AT_MB` 2560 MB) läuft aber erst ab
04:00 - drei Mails für einen Zustand, der sich um 04:03 selbst erledigte (Grenz-Neustart, 5,1 s).
Auslöser war das Poll-Leck nach dem entfernten Line-In (behoben 2026-11-12, siehe CHANGELOG), im
Normalbetrieb erreicht Liquidsoap 2816 MB vor dem Fenster kaum.

**Optionen:**
- (a) Warnung (Banner + Alarm) unterdrücken, solange die weiche Grenze überschritten ist, ein
  Neustart im nächsten Fenster ansteht und die harte Grenze (3072 MB) noch nicht absehbar ist.
- (b) Warnung bleibt, der Text sagt „planned restart from 04:00" statt „restart PLAYOUT, then
  LIQUIDSOAP" - kein Handlungsbedarf erkennbar.
- (c) Warn-Schwelle relativ zur harten Grenze statt absolut.

**Vorbedingungen:** eine Woche ohne Poll-Leck beobachten (kommt die Warnung überhaupt noch?), dann
Option wählen.

### ✅ Puffer-Track für kleine Restlücken (Auto-DJ) - GEBAUT 2026-11-13 (Go Stufe 1 + 2, Variante a; §23.107; LIVE seit 2026-11-13 11:50, erster Echtfall 12:45 abgenommen)

(Überschrift am 2026-11-12 von `81c27e40` überschrieben, 2026-11-13 wiederhergestellt.)

Operator-Idee 2026-11-12 nach der Stille vom 2026-11-11 13:44 (30,8 s Rest am Ende einer
Podcast-Sendung; der Auto-DJ-Block hatte keinen passenden kurzen Titel, Dead-Air-Alarm).  Ein eigens
produzierter, mehrere Minuten langer Titel (jederzeit ausblendbar) füllt eine Restlücke, wenn der
Auto-DJ nichts Passendes findet; er darf als einziger Titel das Sendungsende überschreiten und wird
dort geschnitten oder ausgeblendet.

**Häufigkeit (30 Tage bis 2026-11-12):** rund 10 Sendungen endeten mit 6-31 s Stille, eine mit 180 s,
dazu 10 Webstream-Sendungen mit 5-20 s Rest.

**Entwurf Stufe 1 (Schnitt):**
- Settings → Auto DJ: „Buffer Track" (Titel), „Maximum Gap" (s), „At the End of the Show" (Cut /
  Fade Out).  Prüfung beim Speichern: Titellänge > maximale Lücke + Crossfade.
- `AutoDjService::runFillPass`: nach dem normalen Anhängen den Rest neu messen; 5 s < Rest ≤ Maximum
  → Puffer-Track nach der letzten Zeile anhängen (darf überbuchen).  Größere Reste wie heute.
- Kappung am Sendungsende gibt es schon (API `get_cue_out` / `get_ends_at`), der Übergang zur
  Folgesendung läuft über die Show-Form (Show-Crossfade 1 s).
- Pflicht: `ShowShiftService` (Inhaltsende = `MAX(ends)`) darf die Puffer-Zeile nicht als Überlauf
  werten - 12 Sendungen haben „Allow delayed start", die Folgesendung würde sonst um Minuten
  verschoben oder geleert.  Ebenso: Wiederholungs-Kopie (Puffer-Zeile nicht mitkopieren), Show
  Builder / Kalender (Überbuchung als Puffer kennzeichnen), Preflight (Puffer-Track fehlt /
  deaktiviert).
- Puffer-Zeile erkennen: (a) über die Datei-Id aus den Settings (keine Migration) oder (b) eigene
  Spalte in `cc_schedule` (Migration, robust gegen einen Wechsel des Titels).  Empfehlung (b).
- Nebenbefund: `get_cue_out` liefert bei überbuchten Zeilen „Sendungsende − Start" statt
  „Cue-In + Sendungsende − Start" - jede überbuchte Zeile endet um ihren Cue-In zu früh (Fall
  2026-11-07 17:15: 0,03 s).  Fix im selben Paket.

**Stufe 2 (Ausblenden):** Fade-Länge je Übergang (wie `rt_dur`) für die Show-Form, bis BUFFER (3 s)
ohne neuen Mechanismus; PLAYOUT + Template, geplanter Liquidsoap-Neustart.  🟡 Defer: Fades > 3 s
(brauchen `fade.out` mit Metadaten an der Queue, Bench zuerst) und ein Fade, wenn der Puffer-Track in
Stille endet (heute harter Schluss am Cue-Out; nur bei Lücken < 60 s zwischen zwei Sendungen).

**Alternative ohne Code geprüft (Operator-Frage 2026-11-13):** „Allow last track to exceed time
limit" am Auto-DJ-Block schaltet die Auswahl um - ohne Häkchen Teilsummen-Suche (`SSPSolution`, beste
Füllung), mit Häkchen zufällige Titel, bis die Zeit überschritten ist (`Block::getListOfFilesUnderLimit`);
`Scheduler::pickRemainingBlock` nimmt aus bis zu 8 Ziehungen den kleinsten Überhang.  Folge: JEDE
Auto-DJ-Befüllung endet mit einem abgeschnittenen Titel (1-s-Show-Fade), und eine Folgesendung mit
„Allow delayed start" wird um den Überhang verschoben statt geschnitten.  Zweiter Block nur mit dem
Puffer-Track (Häkchen an) hinter dem exakten Block: bekommt meist < 1 s Restzeit, fügt den Titel
trotzdem ein (Prüfung erst nach dem Einfügen) → kurzer Fetzen im Crossfade, Minuten Überbuchung,
verschobene Folgesendung.  Beides nicht empfohlen.

**Grenze:** der Fill-Pass arbeitet nur vor Sendungsbeginn (1 h voraus); Lücken, die erst während
der Sendung entstehen, deckt der Puffer-Track nicht ab.

**Offen beim Go:** Mindestlücke (5 s wie heute?), ein Titel oder mehrere zur Abwechslung,
Fade-Länge (≤ 3 s genügt?), Puffer auch nach einem festen Outro und in Webstream-Sendungen,
Variante (a) / (b).

**Go 2026-11-13:** ab 5 s; mehrere Titel als Playlist (wie die Show-Shift-Filler-Playlist);
Fade bis 3 s; egal womit die Sendung gefüllt ist; Variante (a); Nebenbefund mitnehmen.
**Gebaut 2026-11-13:** Settings → Auto DJ → Buffer Track (Playlist, Maximum Gap, Cut / Fade
Out + Dauer, Statuszeile), `AutoDjService::appendBufferTrack` im Fill-Pass (Rest frisch aus
cc_schedule, Titel > Rest + 5 s, am längsten nicht gespielt zuerst), `bufferAwareEndSql` in
time_filled / Show-Shift / Show Builder, Wiederholung ohne Puffer-Zeile, API
`buffer_fade_out` + Cue-In-Fix + `GET /api/v2/auto-dj/buffer`, PLAYOUT Fade-Länge im dritten
Mode-Feld der Show-Form, Preflight `auto_dj_buffer_unusable`.  Geprüft: API 44 / PLAYOUT 919
Tests, Liquidsoap-Bench (3 s / 1,5 s / Hauswert exakt), Legacy-Probe
`C:/Temp/optd/buffer_probe.php` (10/10), Einstellungsseite live im Browser.
**Live 2026-11-13:** Operator hat die Buffer Playlist angelegt (6 Titel, 62-118 s, alle
„Do not forward") und gesetzt (Maximum Gap 60 s, Fade Out 3 s); Neustart API → PLAYOUT 11:50,
Liquidsoap-Neustart durch PLAYOUT mit der neuen Vorlage.  **Erster Echtfall 12:45 abgenommen:**
Fill-Pass hängte um 11:50:18 einen 97-s-Titel an eine Episode mit 7,4 s Rest (Podcast-Sendung,
danach Podcast-Sendung); API Cue-Out 7,37 s / Ende = Sendungsende / `buffer_fade_out` 3.0;
Übergang `show/new/3.00` (`[rt_cross] show/new/3.0`, tail 2,99 s); Mitschnitt am lokalen
Icecast: Puffer-Titel 7,3 s, davon ~4,4 s voller Pegel, dann 3-s-Ausblendung, Folgesendung
ohne Lücke; Live Text blieb beim Sendungsnamen; kein Stille-Alarm.
🟡 Defer: Fade > 3 s und Fade vor Webstream / Line-In / Stille (braucht `fade.out` mit
Metadaten an der Queue, Bench zuerst).  Verknüpfte Sendungen bekommen keinen Puffer-Track,
bis B2 (Fill-Pass nur EINE Instanz) entschieden ist.  💡 Die Auto-DJ-Einstellungsseite ist
insgesamt nicht übersetzt (nur englisch); die neuen Texte darauf auch nicht, Banner und
Show-Builder-Hinweis schon.

### 🟡 Radioplayer Feed (Distributionspartner) - GEBAUT und eingeschaltet 2026-11-10 (`10c66559`, `a69d0e17`, §23.103), wartet auf Antworten des Partners

`/embed/radioplayer-events` liefert previous / now / next im Format der Radioplayer-v4-„events“-Abfrage; live geprüft 2026-11-10 18:15 (200, 7 Titel, laufender Titel mit Bild, nächste Sendung), noch ohne Zugangsschlüssel.

Vorbedingungen / offene Fragen an den Partner (Operator fragt an, Stand 2026-11-10: keine Antwort):
- Unter welcher Adresse fragt der Partner ab, und passt ein Schlüssel in der Adresse (`?key=`)?  Danach: Schlüssel setzen, volle Adresse übergeben.
- Vergibt der Partner eine Kennung (`rpId`)?  Dann in den Einstellungen eintragen.
- Zeitstempel als Text (wie im Beispiel des Partners, so geliefert) oder als Zahl?  Bei „Zahl“: kleine Code-Änderung in `_buildRadioplayerEvents`.
- Beobachtung: „next“ nennt die nächste Sendung, wenn der eine nächste Eintrag des Sendeplans ein Kurztitel (Jingle) ist; bei Bedarf zum übernächsten Titel weiterschauen.
- Seit 2026-11-10 eingebaut: **Delay (s)** (0..60, Standard 0, `3ee35bf0`, §23.104) - bei 0 lassen, bis der Partner live ist und die App mit dem Gehörten verglichen werden kann.

### 🟡 Radioplayer Feed per FTP-Push statt Abruf auf dieser Maschine - Evaluierung 2026-11-10, Operator: erst Antworten des Partners abwarten

**Ziel (Operator):** externe Partner sollen nicht direkt auf die Studiomaschine zugreifen.  Das Playout fragt den
Feed alle ~5 s lokal (`127.0.0.1`) ab und lädt die JSON-Datei nur bei geänderter Antwort auf einen FTP-/FTPS-/SFTP-Server
(Upload-Funktion aus Live Text wiederverwenden); die Verzögerung wirkt automatisch mit.  Neu in den Einstellungen:
FTP-Felder wie bei Live Text (nur sichtbar mit Schalter) und **„Answer requests from outside“** (Standard an; aus = der
Feed antwortet nur noch lokalen Abfragen).  Aufwand Stufe 1 ~1 Tag (Python ~120 Zeilen + Tests, PHP ~60 Zeilen, Manual ×4),
PLAYOUT-Neustart.  Risiko niedrig (eigener Thread, Fehler abgefangen; bei Ausfall bleibt die letzte Datei stehen).

**Haken:** die `imageUrl` (Cover / Sendungsbilder) zeigen weiter auf diese Maschine.  Stufe 2 (~½ Tag): Bilder einmal je
Track-ID mit hochladen und die URLs auf den Webspace umschreiben.

Vorbedingungen:
- Neue Fragen an den Partner (zusammen mit den offenen oben): Passt eine statische JSON-Datei auf unserem Webspace als
  Abfrage-Adresse?  Wer ruft die Bild-URLs ab - die Middleware des Partners (einmal je Titel) oder jede App?  Davon hängt
  ab, ob Stufe 2 nötig ist.
- Webspace: liefert die Datei per HTTPS und ohne minutenlangen Zwischenspeicher (kein CDN-Cache auf `.json`); nach dem
  Bau per Abruf prüfen.
- Danach Operator-Go für Stufe 1 (und ggf. 2); Außenzugang erst abschalten, wenn der Partner auf die Datei-Adresse umgestellt hat.

### ❌ Kurze Abrisse an den Sendestationen (DEVA DB6400 schaltet auf Fallback) - GESTRICHEN 2026-11-14 (Operator; Evaluierung 2026-11-09 bleibt als Beleg)

**Kette:** Liquidsoap -> Icecast `/rastatime` (MP3 CBR 320 kbit/s = 40.000 B/s) -> Apache `/stream/rastatime`
(HTTPS, mod_proxy) -> Relay des Streaming-Anbieters (Liquidsoap 2.4.0 auf Linux, holt seit 2026-11-05 15:00)
-> Icecast des Anbieters -> DEVA.  Die Geräte verbinden sich NICHT mit unserem Icecast; Burst und Puffer, die
sie sehen, kommen vom Server des Anbieters.

**Unsere Werte** (`config/icecast.xml`, global; der Mount `/rastatime` überschreibt nichts): queue-size
524.288 B (13,1 s bei 320k), burst-size 65.535 B (1,6 s), source-timeout 10 s, header-timeout 15 s,
client-timeout 30 s, clients 100, sources 8; `/rastatime` fällt auf `/rastatime-standby` (fallback-override 1,
fallback-when-full 1).  Apache: `ProxyPass ... retry=0 timeout=30`, Timeout 60 (Standard), ProxyIOBufferSize
Standard.

**Ereignisse auf unserer Seite seit dem Relay-Start** (Icecast-Logs): die Relay-Verbindung riss nur bei
Apache-Neustarts (2026-11-07 15:57:41, 11-08 11:42:48, 11-08 14:51:28; Wiederverbindung nach 1-2 s) und am
ersten Tag 11-05 15:29-16:00 (5x, Einrichtung beim Anbieter); seit 11-08 14:51:29 durchgehend verbunden.
Liquidsoap-Neustarts schieben den Hörer auf den Standby-Mount, und der sendet **Stille** (`blank()` in
`standby.liq`): 11-05 23:36:56 (14 s), 11-06 13:51:06 (5 s), 11-07 00:47:56 (4 s), 11-07 12:51:26 (5 s),
11-09 14:20:59 (5 s), 11-09 21:22:12 (3 s).  Eine Stille-Erkennung am DEVA unter etwa 5 s schaltet dabei auf
Fallback; Stille lässt sich nicht wegpuffern (sie ist Audio).

**Vorbedingungen:** (1) Zeitstempel der DEVA-Umschaltungen aus dem Gerätelog gegen die Liste oben
abgleichen (gab es Abrisse schon vor 2026-11-05 15:00, liegt es nicht an uns); (2) vom Anbieter: burst-size,
queue-size, source-timeout, Fallback-Mount (was läuft, wenn das Relay uns verliert), Format und Bitrate des
ausgelieferten Mounts (kodiert das Relay neu?), Puffer des Relays; (3) am DB6400: Prebuffer / Puffergröße,
Audio-Loss-Schwelle und -Dauer, Recover-Zeit.  **Mögliche Maßnahmen bei uns** erst nach dem Abgleich:
Standby sendet hörbares Material statt Stille; Relay holt direkt von Icecast statt über Apache (Firewall nur
für die Anbieter-Adresse, Apache-Neustarts treffen das Relay nicht mehr); burst-size auf `/rastatime` 3-5 s
(schnelleres Wiederauffüllen des Relays, braucht Icecast-Neustart); weniger Liquidsoap-Neustarts zur
Sendezeit.  Unsere queue-size / burst-size allein zu ändern wirkt nicht auf die Geräte.

### ✅ Sendestationen (Exstreamer / DEVA) bekommen ein zu leises Signal - Preset GEBAUT 2026-11-09 (Go C1, R128 mode 0; `config/stereotool/rastatime-16-clean.sts`, LIVE seit 2026-11-09 14:21 - Pfad vom Operator eingetragen, geplanter Liquidsoap-Neustart an der Titelgrenze; R128-Mount für ORF kommt vom Streaming-Anbieter, bei uns nichts zu bauen)
**Abnahme-Messung 2026-11-09 14:22–14:52 (Stream):** 30 min -15,9 LUFS, TP -0,9 dBTP (MP3), LRA 6,5 LU; je 5 min -15,3 … -16,5 LUFS.

Operator 2026-11-09: „Einstellung von -23 auf -16 ändern?"  Befund: die -23 ist das
R128-Ziel von RASTATIME (Settings → Streams), nicht Stereo Tool; das Preset
`rastatime-r128-transparent.sts` ändert den Programmpegel um 0,0 dB (nur Spitzen über -1 dBTP).
Seit R128 (2026-09-29) läuft der Stream bei ≈ -23 LUFS, vorher im ReplayGain-Modus ≈ -13 … -16
→ 7–10 dB leiser.  Messung 10:51–10:53 (dynamische Sendungsdatei, integriert -24,1, wegen
True-Peak-Deckel nicht angehoben): -29,6 / -29,2 LUFS, TP -6,7 dBTP.  Tascam-Endpunkt in
Windows 100 % / 0 dB.  Kein Exstreamer/DEVA im Icecast- oder Apache-Log → die Sender holen
das Signal über einen anderen Weg (offen: welcher).
Optionen: **A** lauteres Stereo-Tool-Preset (-16 LUFS / -1 dBTP; empfohlen, deckt sich mit der
Entscheidung 2026-11-05), **B** R128-Ziel -16 (True-Peak-Deckel bremst ~7.700 leisere Titel,
Webstream-/Line-In-Gains neu), **C** Pegel an den Empfängern/Sendern, **D** eigener
Sender-Mount mit eigenem Processing.  **Vorbedingungen:** Operator-Go; seit wann leise,
Zuführungsweg zu den Sendern, Processing am Senderstandort.
**Antworten 2026-11-09:** vermutlich seit Ende September; der gemietete Streaming-Server relayt unseren Stream ohne
Processing - offizieller Output für Hörer UND Sendestationen; an den Standorten gibt es
Processor/AGC; die Einspeisung bei **ORF Sound muss EBU-R128-konform sein** (-23 LUFS).
Go für A mit -16 nur unter Vorbehalt: -16 auf dem einzigen Stream bricht R128 für ORF Sound
(R128 war 2026-10-02 auch der Grund für Stereo Tool) → Rückfrage: zwei Mounts (R128 -23 für
ORF Sound, -16 für Hörer/Sender; zweite Bearbeitungsstufe im Studio + zweiter Relay-Mount beim
Streaming-Anbieter) oder ein R128-Stream und Pegel an den Standorten (C).  Preset-Inhalt erklärt
(nur Final Limiter, netto 0 dB; Stereo Tools R128-Modus ist eine Obergrenze, kein Normalisierer).
**Offline-Messung 2026-11-09** (Operator: ORF-R128 kommt aus dem Processing am Relay; Go A mit -16;
311 s echtes Programm mit R128-Gains): C1 *+7 dB + True-Peak-Limiter* = -16,0 LUFS, TP -1,0,
kein Regeln (Dynamik bleibt); Stereo-Tool-R128-Modus auf -16 = nur -18,3 LUFS und bis 5,7 dB
Regeln (aus lassen); AGC greift erst mit heißem Eingang, Werkszeiten regeln in Musik 1,7–3,4 dB
(Pumpen); leichte AGC L12 = -16,2 LUFS, 0,6–1,0 dB.  Empfehlung C1, AGC-Feintuning nur in der
Stereo-Tool-Oberfläche nach Gehör.  Offen: Operator-Wahl C1/L12 nach Hörprobe, dann Preset ins
Repo + Pfad in Settings → Streams.

### ✅ Track Type aus dem Tag „Media Type" (ID3 TMED) beim Import - GEBAUT 2026-11-09 (Go Option A: TMED statt eigenem „Content Type", Code und Name, Re-read Tags ja; `3bbe55b6`, `72708fa4`, `1bf18e1c`, §23.101; wirksam nach ANALYZER-/API-Neustart)

Wunsch: trägt eine Datei ein Tag „Content Type" mit einem bekannten Track Type, landet der Track
genau in diesem Typ; unbekannter oder leerer Wert wird verworfen.  Befund 2026-11-09: kein
einziger der 24.979 Bibliotheks-Tracks trägt das Tag (voller Scan, TXXX / Vorbis / MP4); die
sechs Typen (`show`, `music`, `jngl`, `news`, `ads`, `recs`) sind alle sichtbar.  Der Typ
steuert heute schon VOR der Analyse, ob Cue-Punkte gemessen werden (`analyze_cue_points` je Typ,
`RabbitMq::SendMessageToAnalyzer`) - ein Typwechsel erst im Rückruf käme dafür zu spät.
Plan (Option A): Analyzer liest das Tag wie Country/Expiry (`_CUSTOM_TAGS`, jede Schreibweise),
Legacy schickt die sichtbaren Typen (id, code, name, analyze_cue_points) in der Import-Nachricht
mit, der Analyzer gleicht ab (code vor name, ohne Groß/Klein) und misst Cue-Punkte nach dem
Tag-Typ; der Rückruf prüft den Typ noch einmal (existiert + sichtbar).  Formatumwandlung trägt
das Tag mit; Re-read Tags optional.  Keine Migration, nur ANALYZER-/API-Neustart, Reihenfolge
egal.  ~200 Zeilen + Tests, ~10 Dateien, ein halber Tag mit Doku ×4.  Option B (Legacy liest
per getID3 vor der Übergabe) verworfen: zweiter Tag-Leser neben mutagen.
**Entscheidung 2026-11-09:** TCON bleibt Genre; Tag ist der Standardframe **TMED** („Media
Type"; `MEDIATYPE`/`MEDIA` in anderen Formaten), Abgleich gegen Code und Name, Re-read Tags
übernimmt einen bekannten Typ.  Gebaut wie geplant (Option A).  Offen: Operator-Abnahme mit
einer getaggten Datei.  Nebenbei dokumentiert: *Analyze cue points* je Track-Typ (SETTINGS),
die Track-Typen-Liste zeigt die Einstellung nicht.

### ✅ ICY-Titel / Live Text fehlen beim ersten Titel einer Datei-Sendung nach einer Datei-Sendung - GEBAUT 2026-11-09 (Go Stufe 1+2, §23.102); ABGENOMMEN 2026-11-23 (10,7 Tage: 3.486 von 3.490 Übergängen mit Titel bei Icecast) (Befund 2026-11-07, seit etwa 2026-11-01)
**Abnahme 2026-11-23** (2026-11-12 23:18 bis 2026-11-23 15:59; jede Queue-Übergabe `[rt_cross]` im Liquidsoap-Log gegen
Icecast `/admin/metadata`, Fenster -1 s bis Rest + 6 s, jedes Update nur einer Übergabe zugeordnet; ausgenommen 28
Übergaben unter einem DJ, wo der Sendeplan ungehört weiterläuft, und 190 Übergaben in die Stille; Skript
`C:/Temp/optd/icy_acceptance.py`):

| Übergangsform | vorher 03.-09.11. ok / verloren | jetzt ok / verloren |
|---|---|---|
| Überblendung, neuer Titel zuerst (`track/-`) | 1346 / 0 | 1780 / 0 |
| Abfolge ohne Überlappung (Jingles, `sequence`) | 366 / 447 | 1380 / 4 |
| Show-Formen | 85 / 56 | 256 / 0 |
| erster Titel nach Stille, Webstream oder Line-In | 21 / 72 | 66 / 0 |
| `track_skip` | 17 / 0 | 4 / 0 |

Der Wächter speiste 744-mal nach (~70 pro Tag, 727-mal `crossfade output: no`): die Abfolge-Formen verlieren ihr
Paket live weiterhin im cross (Ursache weiter offen, in der Replik nicht nachstellbar); der Titel kommt dann etwa
1-2 s nach dem hörbaren Start.  Off-Air-Text in Webstream-Slots steht nur noch 0-2 s zum Slot-Beginn, dann der
Sendungsname (vorher der ganze Slot; Operator 2026-11-23: soll gar nicht erscheinen, eigener Eintrag unten); sonst erscheint er nur bei echten Lücken (z. B. 2026-11-18 16:00-16:30, leerer
Slot mit Dead-Air-Alarm).  Rest: 4 Verluste, davon 3 immer direkt nach derselben kurzen StationID (3 von 3
Ausstrahlungen; der Wächter speist den Folgetitel nach 1,97 s nach, er kommt trotzdem nicht bei Icecast an).
💡 Bei Gelegenheit in der Replik nachstellen; kein Go, Auswirkung ein Titel ohne Anzeige etwa einmal in drei Tagen.
**Live seit 2026-11-09 21:22:13; erste Stunde (21:22-22:05):** 15 Queue-Übergaben, 0 ohne Titel bei Icecast (8 Abfolgen, 7 Überblendungen).  Der Wächter speiste 6 der 8 Abfolgen nach, alle mit `crossfade output: no` -> live verlässt das Paket bei `sequence`-Formen den Cross-Operator gar nicht (Verlust IN cross, nicht dahinter); Titel kommt dort ~1 s nach dem hörbaren Start.  Offen: 24-h-Statistik, Webstream-Slots (erster Titel danach, kein Off-Air-Text) ab 2026-11-10 morgens.

Icecast-Zugriffslog (`/admin/metadata` = Titel-Update von Liquidsoap): an den Datei->Datei-Sendungsgrenzen
08:15 / 12:15 / 17:15 kam bis Ende Oktober täglich ein Update; ab 2026-11-01 fehlt es zunehmend (17:15
ab 11-02 durchgehend, 12:15 11-01/11-06/11-07, 08:15 11-06), am 2026-11-06 alle drei, heute 12:15, 13:45
und 17:15.  Folge: der Stream-Titel bleibt beim ersten Titel der neuen Sendung auf dem Vortitel stehen
(heute 17:15-17:17:49), Live Text und Aufnahme-Tags ebenso (keine „Live Text"-Zeile im Playout-Log zu
diesen Momenten, also kam gar kein Metadaten-Paket der neuen Sendung bis zu den Ausgängen).  Updates
kommen dagegen zuverlässig bei: Webstream->Datei, Teaser->Datei (show/old), Grenzen mit Haltezeit
(show_hold mit blank, 08:07/10:00/10:07/12:00) und heute 08:15 (show/- mit 3 s verspäteter Kette) - also
nicht streng an die Transitionsform gebunden, eher an das Timing zwischen cross-Vorpufferung (3 s
Analyse des neuen Kopfes) und dem Metadaten-Paket der Anfrage.  Innerhalb der Sendung (track-Form, add
mit neuem Titel zuerst) immer ok.  Kein Zusammenhang mit den heutigen Änderungen (gestern 08:15 schon
betroffen, vor §23.92).  Kandidaten für den Auslöser um den 2026-11-01: Rollouts 2026-11-01/02
(a30b0abb §23.78, Engine-Zustandsspiegel c795a320, Öffentliche-Flächen-Paket) - noch nicht eingegrenzt.
**Option (a) Replikat-Probe:** zweite Liquidsoap-Instanz mit cross + show-Formen und `on_metadata`-Log,
Übergänge mit/ohne Tail, ~1-2 h.  **Option (b) Template:** in den show-Formen die Metadaten des neuen
Titels explizit einspeisen (`new.metadata` per insert_metadata am Beginn von `new.source` bzw. `add` mit
neuem Titel zuerst wie bei track_natural), ~30 min + geplanter Liquidsoap-Neustart; heilt das Symptom
auch ohne die Ursache zu kennen.  **Empfehlung:** (b) zuerst, (a) wenn (b) nicht reicht.
**Vorbedingungen:** Operator-Go.  Diagnose-Tabelle: Scratchpad-Skript dieser Sitzung (Icecast access.log,
Fenster -6..+12 s um die Grenzen).
**Nachtrag 2026-11-08 Mittag (Hörer-Simulation 11:58-12:20 direkt + Proxy, ICY-Blöcke mitgeschrieben):**
reproduziert - 12:00 TOH-Jingle (Line-in -> Datei, track/new): kein Titel, erst der zweite Titel 12:00:10;
12:07 Intro (Teaser -> Datei, show/both): kein Titel und keine Live-Text-Zeile bis zum zweiten Titel
12:07:09; 12:15 (show/-): bis 12:20 kein Titel.  Also: **der erste Titel nach einer Grenze verliert sein
Metadaten-Paket**, der zweite trägt es.  Zweiter Befund: **während der Webstream-Slots steht der Off-Air-Text
(„Back on air soon") als Stream-Titel und Live Text**, ausgelöst beim Öffnen des Webstream-Gates (heute
07:01:06, 12:01:06; 08:01:06 sofort wieder überschrieben), erstmals 2026-11-04 (11 Treffer), davor nie.
Primärer Kandidat: `4c7bcc39` (2026-11-02, „delayed off-air mark at the bus-arm transition"): die
Off-Air-Marke wird 0,5 s nach der Bus-Arm-Transition gesetzt, wenn `scheduled_q` nicht bereit ist - im
Webstream-Slot ist die Queue leer, also greift die Marke fälschlich; dieselbe Stelle ist verdächtig für das
verlorene erste Paket.  Zweiter Kandidat: `a5bdc4da` (2026-11-03, `blank.detect` dead_air auf dem Bus hinter
icy_rewrite, live seit 11-04).  **Vorschlag für die Evaluierung:** Off-Air-Marke nur setzen, wenn weder Queue
noch ein Live-Arm (Webstream/Line-in/DJ-Gates) bereit ist, und die Metadaten des neuen Titels in den
Show-Formen explizit einspeisen (Option (b)); Replikat-Probe davor, Liquidsoap-Neustart danach.
**Ursachenanalyse 2026-11-09 (Replik + Live-Statistik):** Statistik 2026-11-03..09, jede Queue-Übergabe
(Liquidsoap rt_cross) gegen Icecast /admin/metadata: Überblendung mit neuem Titel zuerst in `add` 1346/0
verloren, track_skip 17/0, **Abfolge-Formen** (Jingles mit 0,0 s = `sequence([old, new])`) 447/813 = 55 %
verloren, **Show-Formen** (`sequence`) 56/141 = 40 %, **nach Webstream/Line-in** 72/93 = 77 %.  Alle drei
Ausgänge (Icecast, 24/7-Aufnahme, Studio) haben dieselbe Metadaten-Historie (Telnet `<output>.metadata`)
-> Verlust in der gemeinsamen Kette.  Replik (zweite Liquidsoap-Instanz 2.4.6, Blöcke aus dem Live-Skript,
volle Kette inkl. Stereo Tool / icy_rewrite / blank.detect, Telnet 1239, C:/Temp/optd/meta_replica_*):
(1) **Bus-Umschaltung reproduziert** - `bus_transition` / `bus_dj` = `add([fade.out(old), fade.in(new)])`,
`add` reicht nur die Metadaten der ERSTEN Quelle weiter -> erster Titel nach Webstream/Line-in verloren
(0/3), mit neuem Arm zuerst 3/3; dieselbe Reihenfolge lässt die Off-Air-Marke des auslaufenden Datei-Arms
im Webstream-Slot gewinnen (Befund 2).  (2) **Abfolge-Formen in der Replik NICHT reproduziert** (alle
Pakete kommen an) - Mechanismus live-spezifisch, noch offen.  Ursache NICHT 4c7bcc39 (betrifft nur die
Off-Air-Marke beim Wechsel auf den leeren Datei-Arm).

### 💡 Abgelehnte DJ-Logins treiben Liquidsoaps Speicher hoch (Befund 2026-11-28) - (d) GEBAUT 2026-12-01 (§23.142)

2026-11-28 meldete sich ein Encoder von außen von 19:03 bis 20:11 rund 3,5-mal pro Sekunde am Show-Mount an;
dj-auth lehnte jeden Versuch ab (`not-host`: der Login war kein Host der laufenden Line-In-Sendung; um 13:45
schon 180 Versuche).  In dieser Zeit stieg der Speicher der Liquidsoap-Hauptinstanz von 1.656 auf 3.046 MB
(≈ 1.300 MB/h statt der üblichen ≈ 19 MB/h), grob 100 KB je abgelehnter Verbindung (~13.000 Versuche).  Seit
der Login um 20:11 als Host angenommen wurde, ist der Speicher flach (3.046 → 3.052 MB in 25 min).  Banner
„Liquidsoap uses 3051 MB (threshold 2816 MB)“.  Der Firewall-Wächter zählt diese Ablehnungen nicht (keine Sperre).
Kein manueller Neustart: der harte Neustart (3.072 MB) bzw. der weiche im 04:00-Fenster (2.560 MB) kommt
zwischen zwei Datei-Titeln, ohne den DJ zu trennen.  **Nachtrag 2026-11-30:** so war es nicht - der harte
Neustart kam um 22:00:00 genau an der Sendungsgrenze Line-In → Datei, der DJ war noch verbunden, und er
dauerte 47 s (nächster Eintrag).  Nach 22:00 kamen nur noch 5 Ablehnungen; die frische Instanz stand um
22:08 bei 1.006 MB.

**Risiko:** In einer langen Line-In- oder Webstream-Sendung gibt es keine Datei-Titelgrenze für den harten
Neustart; ein Encoder in der Dauerschleife könnte Liquidsoap stundenlang weiter aufblähen.

**Ideen (keine Evaluierung, kein Go):**
- (a) Probe an einer temporären Liquidsoap-Instanz: wie viel Speicher kostet eine abgelehnte harbor-Anmeldung
  (auth-Callback false) unter Windows, und liegt es am harbor selbst oder an der Rückfrage beim Playout?
  Bei einem echten Leck: Issue bei Liquidsoap (wie PortAudio-Punkt C).
- (b) dj-auth bremst wiederholt abgelehnte Logins derselben Adresse (z. B. ab 20 Ablehnungen pro Minute
  60 s sofort ablehnen) - hilft nur, wenn (a) das Leck in der Rückfrage findet.
- (c) Firewall-Wächter zählt `not-host`-Ablehnungen ab einer hohen Rate doch (z. B. > 1.000 pro Stunde) -
  Vorsicht: DJs vor ihrer Sendung dürfen nicht ausgesperrt werden (Lehre 2026-11-06 / 2026-11-21).
- (d) Hinweis an den Operator (Preflight / Alarm), wenn in 10 min mehr als N DJ-Logins abgelehnt wurden.
  **✅ GEBAUT 2026-12-01** (Go Variante A, ARCHITECTURE 0.175 §23.142, TEST_PLAN A2.18, Tag `live-2026-12-01`):
  statt „N in 10 min“ die Dauer - derselbe Login von derselben Adresse ≥ 15 min mit ≥ 100 Versuchen, Lauf
  endet nach 5 min Pause oder Annahme; Preflight-Warnung `dj_login_rejections` (Scan alle 15 min), Banner +
  E-Mail/Telegram mit Quelle und Login, ohne Adresse (Banner sieht jede Rolle).  Auswertung der Logs seit
  Oktober: 20 Läufe, kurze 1-6 min (≤ 185 Versuche), schädliche 26 und 68 min.  Wirksam nach PLAYOUT-Neustart,
  de/fr/es-Texte nach Apache-Neustart.  Abnahme: der nächste echte Fall (Log `preflight: Show login ...`).

**Probe (a) 2026-11-30** (temporäre Instanz, eigener Port, `C:/Temp/optd/restart_gap/run_probe.py`): das Leck
ist nachgestellt - 300 bis 1.000 abgelehnte Icecast-Anmeldungen (PUT mit falschem Login) kosten 46-62 KB je
Versuch, mit Auth-Rückfrage per http (wie dj-auth) 54 KB, mit `auth` = false ohne Rückfrage 62 KB.  Das Leck
sitzt also im Harbor selbst, nicht in der Rückfrage beim Playout: Idee (b) (Bremse in dj-auth) hilft nicht;
helfen kann nur, dass die Verbindungen Liquidsoap gar nicht erreichen (c, Firewall) oder ein Fix in
Liquidsoap (Issue).  Produktion ≈ 100 KB je Versuch (anderer Encoder, längere Laufzeit).

**Zweiter Fall 2026-12-01:** der Encoder einer Live-Sendung (09:45-10:00, früh angenommen 09:40) wählte
schon ab 09:35 an (`not-host`) und nach dem Sendungsende ab 10:00 weiter, alle ≈ 2,1 s.  Gemessen in der
Produktion 10:05-10:07: 39 Ablehnungen in 90 s, Liquidsoap +1,9 MB = **52 KB je Versuch** (≈ 80 MB/h bei
dieser Rate, ≈ 19 MB/h Grundlast).  Muster wie am 28.11.: ein Encoder mit automatischem Neuverbinden, der
nach der eigenen Sendung nicht abgeschaltet wird.  Ein Hinweis (d) hätte den Operator früh informiert.

**Vorbedingung:** Sieben-Punkte-Evaluierung von (c) und Issue-Text für Liquidsoap ((d) gebaut 2026-12-01).

### ✅ Geplanter Liquidsoap-Neustart an der Sendungsgrenze: 47 s ohne Ton (Befund 2026-11-30) - A + B GEBAUT 2026-11-30 (§23.141)

**Status:** Befund aus der Auswertung der Probezeit „Sendeplan läuft unter dem DJ“ (2026-11-29) und dem
24/7-Mitschnitt; Probe + Evaluierung 2026-11-30 (unten).  **A + B gebaut 2026-11-30** (Go des Operators;
ARCHITECTURE 0.174 §23.141, TEST_PLAN A2.17, Manual LOCAL_MACHINE ×4, Tag `live-2026-11-30c` davor):
- A: `restart_liquidsoap_service` liest nach einem gescheiterten `nssm restart` den Dienststatus
  (`liquidsoap_service_status`); STOP_PENDING → alle 0,25 s bis STOPPED (höchstens 20 s), STOPPED →
  `nssm start` (`_start_after_slow_stop`).  Andere Zustände, ein Stopp über 20 s oder ein gescheiterter
  Start → Prüfung und Wiederholung wie bisher.  Log: „stopped … after nssm gave up on the stop - starting
  it“, „started after the slow stop“.
- B: `_restart_waits_for_dj` (Master oder Show verbunden, nicht nur „auf Sendung“) an drei Stellen:
  Grenz-Neustart in `_on_file_start` bleibt scharf und wartet; `_maybe_nightly_restart` und
  `_maybe_settings_restart` kehren ohne Neustart und ohne Scharfschalten zurück (eine DJ-Sendung ohne
  Datei-Zeilen sah „ruhig“ aus und wäre sofort neu gestartet worden).  Log einmal je Wartezeit: „Planned
  Liquidsoap restart (…) waits: a DJ is connected“.  Auch die harte Speichergrenze wartet.
- C: nur der Docstring von `_boundary_allows_restart`; D nicht gebaut.
- Tests: 21 neue (`test_liquidsoap_service.py`, `test_restart_waits_for_dj.py`), Suite 1.123.
**Offen:** wirksam erst nach dem PLAYOUT-Neustart des Operators (Skript unverändert, kein
Liquidsoap-Neustart); Abnahme beim nächsten geplanten Neustart (Log-Zeilen oben; ein echter
STOP_PENDING-Fall nur bei der nächsten Gelegenheit oder mit einem Wegwerf-nssm-Dienst).

**Befund 2026-11-28 22:00** (harter Speicher-Neustart, Folge des Eintrags oben):
- 22:00:00,003 STOP der Line-In-Zeile, 22:00:00,019 PLAY der ersten Datei der nächsten Sendung,
  22:00:00,045 „Planned Liquidsoap restart (at the track boundary before …)“.  Der DJ der endenden Sendung
  war noch verbunden; getrennt wurde er erst 22:00:01,5.
- `nssm restart` endete nach 3 s mit `Unexpected status SERVICE_STOP_PENDING in response to STOP control`:
  Liquidsoap brauchte zum Beenden länger, als nssm wartet, und nssm startete den Dienst danach nicht.
- Die Prüfung `_liquidsoap_restarted_recently` wartete 30 s auf eine frische Instanz, die niemand startete,
  dann 5 s Pause; erst Versuch 2 (22:00:43) startete den Dienst.  Liquidsoap war 22:00:44 zurück, der erste
  Titel lief mit Catch-up ab +47,0 s.
- 24/7-Mitschnitt: `22-00.mp3` der alten Instanz endet 22:00:00,4, `22-00.2.mp3` der neuen beginnt
  ≈ 22:00:44 (Cue-Datei: erster Titel bei 47,04 s).  Rund 45 s ohne Ton auf allen Ausgängen; der
  Dead-Air-Alarm war für den Neustart absichtlich 180 s stumm, es kam keine Meldung.
- Die geplanten Neustarts davor (19.11., 22.11., 26.11., 27.11.) endeten alle mit „STOP: Der Vorgang wurde
  erfolgreich beendet“ und waren nach 4-12 s zurück; STOP_PENDING ist neu.

**Zwei Ursachen im Code (gelesen, nicht gebaut):**
1. `restart_liquidsoap_service` (`liquidsoap_service.py`): auf STOP_PENDING folgt kein Start; die Prüfung
   wartet 30 s, dann 5 s Pause.  Idee: bei STOP_PENDING den Dienststatus bis STOPPED abfragen (begrenzt,
   z. B. 15 s; danach den Liquidsoap-Prozess per PID beenden) und sofort `nssm start`; die 30-s-Prüfung nur
   nach einem echten Start.
2. `_boundary_allows_restart` (`playout_scheduler.py`): `_on_stop` setzt `_current_event` auf None, bevor die
   nächste Datei startet.  Die Prüfung hält die erste Datei nach einer Line-In- oder Webstream-Zeile darum
   für den „allerersten Titel“ und erlaubt den Neustart - entgegen ihrer Absicht („a webstream or line-in on
   either side keeps waiting“).  Idee: die Art des Vorgängers beim STOP merken; Neustart erst an der
   nächsten echten Datei→Datei-Grenze.  (Ob der noch verbundene DJ das langsame Beenden verursacht hat:
   nein, siehe Probe.)

**Was beim Beenden wirklich hing (Ereignisprotokoll + Liquidsoap-Log, 2026-11-30):** Liquidsoaps eigenes
Herunterfahren war um 22:00:00 fertig (`>>> LOG END`, `show_dj: Feeding stopped` in derselben Sekunde).
Danach hing der Prozess in der Stereo-Tool-Bibliothek (`Waining for instance 1 to enter Disabled state...`,
im Log seit 16.11. nur dieses eine Mal bei 9 Beendigungen).  nssm (Ereignisse 1040/1011/1023): STOP
22:00:00,418, Prozess per Kill beendet 22:00:03,452 (Strg+C 1,5 s + WM_CLOSE 1,5 s, Standard, keine
AppStopMethod-Werte gesetzt).  `nssm restart` gab schon nach 2,85 s auf - 0,2 s zu früh -, und START kam
erst 22:00:43,144.

**Probe 2026-11-30** (temporäre Instanz ohne Soundkarte/Icecast, eigene Ports, beendet wie nssm: Strg+C in
die Konsole, Kill nach 3 s; `C:/Temp/optd/restart_gap/run_probe.py`, Ergebnisse `results_*.txt`):

| Variante | Strg+C → Prozessende |
|---|---|
| ohne Stereo Tool (6 Läufe) | 0,27-0,37 s |
| mit Stereo Tool, ≈ 970 MB (4) | 0,77-1,57 s |
| Stereo Tool + verbundener Client (3) | 0,49-1,54 s |
| Stereo Tool + Client + 1.000 abgelehnte Logins (1) | 0,61 s |

Nie gekillt, die Stereo-Tool-Meldung kam nie.  Der verbundene DJ ist also nicht die Ursache; der Hänger vom
28.11. (Stereo Tool beim Entladen, nach 33 h und 3 GB) ist selten und kurz nicht nachstellbar.  Stereo Tool
allein kostet bis 1,2 s beim Beenden - der Abstand zur 2,85-s-Grenze von `nssm restart` ist klein.
Probe-Lehren: Prozesse aus dem Bash-Tool erben „Strg+C ignorieren“ (Launcher setzt es zurück); das
venv-`python.exe` startet ein Kind (Liquidsoap per Name suchen); eine liegengebliebene Probe-Instanz hielt den
Port und Windows ließ eine zweite Instanz denselben Port binden - Läufe ungültig, wiederholt mit Port-Prüfung.

**Evaluierung 2026-11-30 (sechs Punkte + Risiko):**
- **A - nach STOP_PENDING trotzdem starten** (`restart_liquidsoap_service`, nur der Fehlerzweig): bei Exit ≠ 0
  den Dienststatus per `nssm status` abfragen; STOP_PENDING/STOPPED → bis STOPPED warten (alle 0,25 s, höchstens
  20 s), dann `nssm start`, dann die bestehende Prüfung; RUNNING/START_PENDING → Prüfung wie heute.  Machbar
  (`nssm status` nutzt der Code schon), ~60-80 Zeilen + ~8 Tests, kein Skript, keine Datenbank.  Wirkung
  28.11.: ≈ 8 s statt 47 s.  Risiko gering: der Normalweg (Exit 0 oder Prüfung bestätigt) bleibt, nur der
  Fehlerzweig ändert sich; schlimmster Fall wie heute (Wiederholung).  **Go empfohlen.**
- **B - Grenz-Neustart wartet, solange ein DJ verbunden ist** (= Eintrag „… kennt keinen DJ“): seit der
  Sendeplan unter dem DJ Standard ist (2026-11-30), starten Datei-Zeilen auch unter einem DJ - jeder
  Grenz-Neustart in einer DJ-Sendung würde den DJ trennen.  Bedingung: Master oder Show-DJ verbunden
  (`is_show_connected` / Master-Flag des Switchers, nicht nur „auf Sendung“ - am 28.11. stand der Switcher
  schon auf Sendeplan, der DJ war noch 1,5 s verbunden) → weiter warten, einmal loggen.  ~15-25 Zeilen +
  ~5 Tests.  Risiko gering: der Neustart verschiebt sich um die DJ-Zeit; Speicher wächst weiter (Normalfall
  ≈ 19 MB/h; eine Login-Flut endet, sobald der DJ angenommen ist), 15,4 GB RAM.  **Go empfohlen.**
- **C - Datei nach einer Line-In-/Webstream-Zeile als Grenze** (`_current_event` None): Verhalten lassen - die
  Live-Zeile ist vorbei, die Grenze ist so gut wie Datei→Datei; mit B hätte der 28.11. ohnehin bis zum
  nächsten Titelwechsel (22:02:45) gewartet.  Nur Docstring berichtigen.
- **D - nssm-Stoppzeiten verkürzen** (AppStopMethodSkip / -Console, Dienst-Einstellung): **No-Go** - Stereo
  Tool braucht beim normalen Beenden bis 1,6 s; ein Kill nach 1,5 s träfe fast jedes Beenden, A macht es
  überflüssig.
- **Dauer A + B:** ≈ 3-4 h mit Tests und Doku (ARCHITECTURE §23.27/§23.122, CHANGELOG, Manual ×4 wo der
  geplante Neustart steht); live nur ein PLAYOUT-Neustart (Skript unverändert, kein Liquidsoap-Neustart).
  Echte STOP_PENDING-Abnahme nur mit einem Wegwerf-nssm-Dienst (Admin, Operator) oder beim nächsten Fall.

### ✅ Off-Air-Text darf in Webstream-Slots gar nicht erscheinen - auch nicht 0-2 s (Operator 2026-11-23) - Nachprüfung 2026-12-23 bestanden, nichts gebaut

**Status:** ✅ Operator-Vorgabe 2026-11-23; evaluiert 2026-12-06, Operator: Defer bis 2026-12-20 (beobachten; Variante B nur, wenn es wieder auftritt).
**Nachprüfung 2026-12-23** (`offair_scan.py "2026-11-27 18:00:00"`, nur lesend): 0 Anzeigen bei 260 Webstream-Starts
seit 2026-11-27 18:00 - es ist nicht wieder aufgetreten, also wird nach der Vorgabe nichts gebaut.
**Vorbedingungen:** Evaluierung (sechs Punkte + Risiko) mit Replik-Probe; Liquidsoap-Neustart nur in
einem ruhigen Sendefenster.

**Befund (ICY-Abnahme 2026-11-23, Eintrag oben):** seit dem Metadaten-Wächter (§23.102) steht der
Off-Air-Text in Webstream-Slots nur noch 0-2 s zum Slot-Beginn als Stream-Titel und Live Text, danach der
Sendungsname; vorher stand er den ganzen Slot.  Der Operator will ihn dort gar nicht sehen - Hörer und
Radioplayer-Feed sollen beim Einstieg in einen Webstream nie „off air“ lesen.

**Bekannt aus der Replik 2026-11-09:** `bus_transition` = `add([fade.out(old), fade.in(new)])` reicht nur
die Metadaten der ersten Quelle weiter; beim Wechsel vom leeren Datei-Arm auf den Webstream-Arm kann die
Off-Air-Marke des auslaufenden Datei-Arms (`4c7bcc39`: 0,5 s nach der Bus-Arm-Transition, wenn
`scheduled_q` nicht bereit ist) gewinnen, bis die Metadaten des Webstream-Arms nachkommen.  Zu klären,
warum die Off-Air-Verzögerung von 5 s (§23.118) hier nicht greift.

**Ansätze für die Evaluierung:** Off-Air-Marke nur setzen, wenn weder die Queue noch ein Live-Arm
(Webstream, Line-In, DJ) bereit ist oder gerade öffnet; beim Arm-Wechsel die Metadaten des neuen Arms
(Sendungsname) zuerst einspeisen.  Messung wie in der Abnahme: Icecast `/admin/metadata` und Live Text je
Webstream-Slot-Beginn über mehrere Tage (`C:/Temp/optd/icy_acceptance.py` erweitern).

**Messung 2026-12-06 (Evaluierung, nur lesend; jede Live-Text-Zeile „Back on air soon“ aus den Playout-Logs
samt Archiv neben den Gate-Ereignissen ±10 s, Skript `C:/Temp/optd/offair_scan.py [Startzeit]`):**
- vor der 5-s-Regel (bis 2026-11-16 11:52): an fast jedem Webstream-Ende und an vielen Anfängen / Line-In-Starts.
- 2026-11-16 12:00 bis 2026-11-27: 9 kurze Anzeigen an Webstream-Grenzen bei ~128 Slots - 5 am Slot-Beginn
  (0,1-2,8 s; viermal der 05:01-Slot: zwischen Ende des Intros und Öffnen des Gates lagen ≥ 5 s echte
  Stille, die Marke war nach der Regel „berechtigt“), 4 am Slot-Ende (immer 06:06, Webstream → Datei
  derselben Sendung, 0,2-0,3 s).
- **seit 2026-11-27 18:00: 0 Anzeigen bei 90 Webstream-Slots und 26 Line-In-Starts**; Icecast
  `/admin/metadata` zeigt am 03./05./06.12. genau ein Titel-Update je Webstream-Grenze (kein Aufblitzen).
  Vermutlich hat die Timer-Reihenfolge (§23.136, live 2026-11-26 14:50) die Slot-Enden geheilt; Slot-Anfänge
  mit ≥ 5 s Stille vor dem Gate gab es seit 2026-11-21 nicht mehr.
- Optionen: (A) beobachten, ohne Code; (B) PLAYOUT setzt `offair_text` (interaktive Variable) von 10 s vor
  bis 10 s nach einem Webstream-Slot auf „Sender - Sendung“ - jede Off-Air-Marke zeigt dann den
  Sendungsnamen, auch bei einem Ausfall mitten im Slot; kein Liquidsoap-Neustart, nur PLAYOUT;
  (C) `offair_after` prüft zusätzlich eine von PLAYOUT gesetzte „Live-Quelle kommt“-Zeit - Skriptänderung,
  Liquidsoap-Neustart, deckt nur die Grenzen ab.  Empfehlung der Evaluierung: A bis 2026-12-20, B bereit.

### ✅ Dead Air 2026-11-27 (04:42, 15:59, 17:00) - Puffer-Playlist seit 2026-11-16 leer + langes Fade-out (Befund 2026-11-27) - Sofortmaßnahme erledigt, A + B ABGENOMMEN 2026-11-28 (§23.139), C-a GEBAUT 2026-11-28 (Go, §23.140) - Bestand geschrieben 2026-11-28 16:46 (3.574 Titel), Beobachtung abgeschlossen 2026-12-06 (Operator)

**Status:** Analyse 2026-11-27.  Zwei Ursachen.  **Erledigt 2026-11-27 (Operator):** Puffer-Playlist 715
wieder gesetzt (Ende jetzt Cut statt wie bis 16.11. Fade Out); Cue-Out des Titels von 04:42 neu gesetzt
(405,4 → 389,6 s).  **D gestrichen:** der Melder bleibt bei −50 dB / 8 s, als Werkzeug für Fehlersuche und
um lange Fade-in/-out-Titel zu finden.
**A + B gebaut 2026-11-28** (Go des Operators, mit Log-Zeile; `17664d94`, ARCHITECTURE 0.171 §23.139,
TEST_PLAN A2.15): `form_complete` als letztes Feld von Settings → Auto DJ **und General** (dort hätte ein
halbes Formular Live-Text-/FTP-/Radioplayer-Felder geleert; My Profile ist sicher), fehlendes Feld bei
vollständigem Formular = unverändert, Änderungszeile im legacy.log, Logo per `preference/auto-dj-logo`.
**Abgenommen 2026-11-28 11:14:** Speichern der Auto-DJ-Seite durch den Operator, legacy.log
`Auto DJ settings saved: no change`, Logo 200 (396.699 Bytes), ganze Seite 883 → 268 KB; Apache-Neustart
11:15 (Übersetzung des Hinweises).  Nachtrag: der Browser holte das Logo bei jedem Aufruf neu
(Session-Header `Pragma: no-cache` + `Expires: 1981`); behoben `bae973a0` (Header entfernt,
Last-Modified/304), Live-Nachweis 11:21: zweiter Aufruf ohne Logo-Anfrage.  C evaluiert 2026-11-28
(siehe „Evaluierung C" unten).
**C-a gebaut 2026-11-28** (Go des Operators: −50 dB, Cue-In eingeschlossen, alle Track Types; `3a8f0bc5`,
ARCHITECTURE 0.172 §23.140, TEST_PLAN A2.16): Regel `rastatime_shared.cue_levels` + PHP-Zwilling in
`CuePoints` (gemeinsame Testfälle `backend/shared/tests/cue_level_cases.json`, PHP-Gegenprobe
`scripts/cue_levels_check.php`), Library-Knopf, `cue_redetect_all.php` (Trockenlauf behält von Hand gesetzte
Cue-Punkte, Kennzeichen `manual`), Analyzer-Import und Podcast-Download.  „Alle Track Types" umgesetzt als
alle Typen mit „Analyze cue points" (heute show, music, jngl, ads, teasr; news und recs haben die Analyse
aus - `--types` würde sie einschließen).  Obergrenzen 30 s Ende / 15 s Anfang (darüber nur Meldung
`tail-over-cap`/`head-over-cap`; Stichprobe: 1 von 3.000 Titeln).  Probe: PHP und Python auf fünf echten
Titeln identisch; die Titel der Alarme 02:12 und 04:42 bekämen 354,2 / 387,4 s (die Handwerte bleiben).
Legacy ist live (PHP); der Library-Knopf misst seither auf Sendepegel.
**Neustart ANALYZER + API durch den Operator 2026-11-28 14:08** (beide ohne Fehler, Playout unberührt).
**Trockenlauf 2026-11-28 13:27-15:09** (3 Teile, ffmpeg per Wächter auf „unter normal“, Liquidsoap ohne
Catch-up; Berichte `logs/cue_redetect-20261128-122739-{0,1,2}.csv`, Durchsichtliste
`logs/cue_redetect-20261128-review.csv`): 25.062 Dateien gemessen, 0 übersprungen; 3.629 würden sich
ändern (music 3.613, show 15, teasr 1, jngl 0): Cue-Out 3.266× (Mittel 5,3 s, Median 4,5 s, > 8 s 346,
> 15 s 42, max 29,3 s), Cue-In 520× (Mittel 5,3 s, > 10 s 33, max 15,0 s); 71 von Hand gesetzte behalten
(u. a. die Alarm-Titel von 02:12 und 04:42, die Teaser mit 49,98 s), 14 über der Obergrenze.  55 geänderte
Zeilen tragen ein Kennzeichen (45 `cuein>10s`, 6 `head-over-cap`, 4 `tail>30s`) → `--apply --skip-flagged`
schreibt 3.574.  Nur 3 künftige Sendeplan-Zeilen betroffen (eine Musiksendung).
**Apply 2026-11-28 16:46** (Operator-Go nach Stichproben, Tag `live-2026-11-28d`):
`cue_redetect_all.php --apply --skip-flagged` mit den drei Berichten → 3.574 Dateien in 2 s geschrieben,
Nachprüfung 3.574/3.574 mit den neuen Werten, die 55 gekennzeichneten unverändert.  Die laufende Sendung
blieb unberührt (nur Zeilen, die noch nicht begonnen haben); eine kommende Musiksendung (17:15-19:00, 7
betroffene Titel) neu gelegt → endete 40,8 s zu früh → der Auto-DJ-Fill-Pass hängte 16:47:30 den
Puffer-Track an (§23.107), Sendung wieder voll.  Playout-Abruf 16:46:48 ohne Fehler.
Rückfall: `--restore` mit denselben drei Berichten.
**Die 55 gekennzeichneten 2026-11-28 17:32** (Operator: alle drei Gruppen, ausgenommen ein Titel mit
gewolltem leisem Intro; Liste `logs/cue_redetect-20261128-flagged.csv`, Tag `live-2026-11-28e`): 54 per
`--apply logs/cue_redetect-20261128-flagged-apply.csv` geschrieben (45 → 44 mit späterem Cue-In 6,9-15,0 s,
18 davon auch mit kürzerem Ende; 6 `head-over-cap` und 4 `tail>30s` nur Ende), Nachprüfung 54/54, keine
künftige Sendeplan-Zeile betroffen.  Der ausgenommene Titel behält 0,319 s / 298,452 s.  Rückfall
`--restore` mit derselben Liste.
**Erledigt 2026-12-06:** (1) der Analyzer misst neue Dateien auf Sendepegel (`cue points at the on-air
level` u. a. 2026-12-01 bei zwei neuen Uploads); (2) Beobachtungswoche bis 2026-12-05 abgeschlossen - die
kurzen Alarme (u. a. 8 am 2026-12-04, 2-12 s) hat der Operator selbst ausgewertet: Ursache Quelle bzw.
Titel, kein Fehler der Cue-Punkte.

**1. 15:59 und 17:00 - der Puffer-Track war ausgeschaltet.**
- 15:59: Podcast-Sendung 15:30-16:00 (Episode 33030), Autoloading eine Folge mit 29:38,6, Rest 21,4 s
  („21.4 s free at the end"); der Fill-Pass fand in der Auto-DJ-Playlist nichts so Kurzes.  Echte Stille
  15:59:38,5-16:00:00,1 = 21,6 s.
- 17:00: Musiksendung 16:00-17:00 (Episode 24042), vom Fill-Pass bis 6,0 s vor dem Ende gefüllt; die
  strikte Sendungsgrenze ließ die Lücke stehen (`already in its tail window - not queued`).  Echte Stille
  5,8 s, dazu ~2,3 s Ausklang des letzten Titels unter −50 dB → knapp über den 8 s des Melders.
- Beide Lücken liegen im Bereich des Puffer-Tracks (> 5 s, ≤ Maximum Gap 60 s).  Aber `cc_pref
  auto_dj_buffer_playlist_id` ist leer, `auto_dj_buffer_end_mode` = cut: Backup 2026-11-16 03:30 noch
  715 / fade / 60 / 3.0, Backup 2026-11-17 03:30 leer / cut / 60 / 3.0.  Letzter Puffer-Track im legacy.log
  2026-11-16 14:30:38.  Dazwischen zwei Speichervorgänge von Settings → Auto DJ (2026-11-16 16:58:27 und
  17:13:12, Letzterer 5 s nach einem Neuladen, davor ein abgebrochener Seitenaufruf).
- **Mechanismus (sehr wahrscheinlich):** alle vier Puffer-Felder stehen gleichzeitig auf ihrem
  Standardwert, auch Fade Out → Cut.  Genau das ergibt ein POST ohne diese Felder, denn `autoDjAction`
  schreibt für jedes fehlende Feld den Standard.  Die Seite ist ~785 KB groß, weil das Auto-DJ-Logo
  (PNG 397 KB) als base64-Data-URI (~530 KB) vor dem Abschnitt „Buffer Track" eingebettet ist.  Der
  Save-Knopf oben (`form=`-Attribut) ist schon klickbar, während der Browser die Seite noch einliest; ein
  Klick vor dem Abschnitt schickt das Formular ohne die Puffer-Felder.  Danach speicherte der Operator die
  Seite noch viermal (18.11. zweimal, 19.11., 21.11.), jeweils mit der dann angezeigten Auswahl „— No
  buffer track —".
- Kandidaten seit 2026-11-16 (Autoloading-Rest 5-60 s, ob der Fill-Pass sie noch füllte, ist nicht
  geprüft): Episoden 19498 (32,6 s), 14185 (13,8 s), 14250 (11,0 s), 16428 (15,4 s), 33030 (21,4 s).

**2. 04:42 - keine Lücke, ein langes Fade-out.**
Mitten in einer Musiksendung, Übergang pünktlich (Nachfolger startete mit 1,7 s Rest des Vorgängers,
Überblendung 3 s).  Der Vorgänger blendet über ~20 s aus: unter −50 dB RMS ab ~392 s, Cue-Out bei 405,4 s
(Datei 408,8 s).  Die Cue-Messung setzt das Cue-Out dort, wo Spitzen unter −60 dB bleiben
(`CuePoints::SILENCE_NOISE_DB`); der Melder (`blank.detect` threshold −50 dB, max_blank 8 s, min_noise 2 s)
misst RMS.  Der Nachfolger blendet ein (−47 dB bei 0 s).  Hörbar: ~10 s fast nichts.

**Nebenbefunde zum Melder:** „after N s" zählt ab dem Alarm, der selbst erst nach 8 s kommt; „Audio is
back" kommt erst nach 2 s durchgehendem Signal (min_noise), dazu ~1,5-2 s Weg bis zum Melder.  Der
Stundenjingle hat bei 1,5 s eine Pause von 0,5 s (−58 dB), deshalb meldete er erst nach 5 s Entwarnung.

**Sofortmaßnahme (Operator):** Settings → Auto DJ → Buffer Playlist = Playlist 715, At the End of the Show
= Fade Out, 3 s; vor dem Speichern warten, bis die Seite ganz geladen ist.

**Ansätze für die Evaluierung (nicht begonnen):**
- (A) Formular-Schutz: ein verstecktes Feld als letztes Element des Formulars; fehlt es im POST, speichert
  `autoDjAction` nichts und meldet „Seite war noch nicht vollständig geladen".  Ebenso für die anderen
  Settings-Seiten mit Save oben prüfen.
- (B) Logo per URL statt Data-URI → Seite von ~785 KB auf ~250 KB.
- (C) Mix-Punkt für lange Fade-outs: zweiter Messpunkt, an dem der Ausklang unter z.B. −40 dB fällt, und die
  Überblendung dort beginnen statt am Cue-Out.  Vorher den Bestand zählen (Titel mit > 8 s zwischen
  −50-dB-Punkt und Cue-Out).
- (D) Melder-Schwelle −50 → −60 dB oder max_blank 8 → 10 s - versteckt das Fade-out nur, nicht empfohlen.

**Evaluierung C 2026-11-28 (lange Fade-outs).**
- **Bestandszählung** (Stichprobe 3.000 von 23.988 Musiktiteln, zufällig, `C:/Temp/optd/fade_count/`: `export.php`,
  `measure.py`, `analyse.py`, Ergebnis `sample3000.csv`, 316 s): RMS je 100 ms über die letzten 60 s vor dem Cue-Out
  und die ersten 30 s nach dem Cue-In, verschoben um den R128-Gain (= Sendepegel vor Stereo Tool).  Ausklang unter
  −50 dB vor dem Cue-Out: > 4 s 12,6 % (~3.000 Titel), > 8 s 1,4 % (~340), > 12 s 0,4 % (~100).  Einblendung unter
  −50 dB nach dem Cue-In: > 3 s ~2,4 % (~580).  Zufällige Übergänge mit 3 s Überblendung: 0,9 % ergeben ≥ 8 s
  Modell-Stille.  Abgleich: 02:12 am 28.11. (Titel 12805, Ausklang 17,3 s mit dem alten Cue-Out, vom Operator um
  09:28 korrigiert) - Modell 14,4 s, Melder ~11 s → das Modell liegt ~3 s zu hoch (Stereo Tool sitzt vor dem
  Melder).  Wirklichkeit: 7 kurze Alarme (12-14 s) seit 2026-11-18, ~320 Titelübergänge am Tag, nach jedem Alarm
  ein Cue-Out von Hand (26., 27., 28.11.).
- **Grenze der Architektur:** die Zeitleiste stimmt nur, wenn jeder Übergang die volle Zeilenlänge spielt (Lehre
  „Leiser Schwanz" 2026-10-01) → der Mix-Punkt muss vorab gemessen in den Cue-Punkten stehen, nichts darf auf der
  Luft nach Pegel entscheiden.  `cross` puffert nur BUFFER = 3 s vom Titelende.
- **(C-a) Cue-Punkte auf Sendepegel messen - Empfehlung Go:** Cue-Out = letzter Punkt ≥ −50 dB Sendepegel + 1 s
  (Cue-In = erster Punkt ≥ −50 dB − 0,5 s), nur Track Type Music, nur wenn sich der Punkt um > 3 s verschiebt
  (Ausklang bis ~4 s deckt die Überblendung schon ab).  Von Hand gesetzte Cue-Punkte bleiben (Abgleich mit den
  Berichten des Bestandslaufs vom 2026-11-01).  Orte: `CuePoints` (Library-Knopf „Cue Points"),
  `cue_redetect_all.php` (Trockenlauf-CSV → Durchsicht → `--apply` → `--restore`), Analyzer für neue Importe
  (Zwilling mit gemeinsamen Konstanten und Testdaten wie beim heutigen silencedetect).  Kein Playout-, Liquidsoap-
  oder Migrationsanteil.  Aufwand ~300 Zeilen Code + ~200 Zeilen Tests + Probe + Doku (ARCHITECTURE, CHANGELOG,
  Manual LIBRARY ×4, TEST_PLAN); Dauer ~1 Tag Bau + ~1,5 h Bestandslauf (niedrige Priorität) + Durchsicht.
  Hörbare Teile eines langen Fade-outs bleiben (Ausklang unter −40 dB > 8 s: 8,6 %); wer kürzere Übergänge will,
  wählt −45/−40 dB → Geschmacksfrage des Operators.  Risiko niedrig bis mittel (Massenänderung ~3.000 Cue-Outs,
  aber nur 2 künftige Musikzeilen vorgeplant; Analyzer-Fehler darf nie einen Import scheitern lassen → bei
  Messfehler alter Wert).  Rückfall: Restore-CSV, live-Tag + `git revert`, ANALYZER-Neustart.
- **(C-b) eigener Mix-Punkt, Schwanz läuft unter dem Nachfolger weiter - No-Go (💡 Idee):** Überlappung länger als
  BUFFER → `cross`-Puffer 3 → ~20 s für jeden Titel oder zwei Player im Wechsel; berührt Queue-Ahead (BUFFER + 5 s),
  Skip-Regeln, `scheduled.remaining`, Paar-Regel Legacy/Playout, neue Spalte + UI.  Wochen, hohes Risiko, Mehrwert
  gegenüber C-a klein (der Teil unter −50 dB ist ohnehin unhörbar).
- **(C-c) nur Liste, Korrektur von Hand:** der Trockenlauf von C-a liefert sie ohnehin; ~340 Titel > 8 s à ~1 min
  = ~6 h Handarbeit, neue Importe bleiben ungeprüft.  Rückfall, falls der Operator keine Automatik will.

### ✅ Dead Air nach einem Titel kürzer als die Überblendung - zwei Starts in derselben Sekunde (Befund 2026-11-26) - A + B GEBAUT 2026-11-26 (Go, §23.136); live seit dem PLAYOUT-Neustart 2026-11-26 14:50

**Status:** ✅ gebaut 2026-11-26 (`6079879f`, Go des Operators für A + B), ARCHITECTURE 0.168 §23.136,
TEST_PLAN A2.12.  Sofortmaßnahme: der Operator hat den Titel deaktiviert (2026-11-26).
**Live:** PLAYOUT-Neustart durch den Operator 2026-11-26 14:50 (Liquidsoap-Skript unverändert, kein
Liquidsoap-Neustart).  **Offen:** im Log auf `starting it first` / `already plays ... skipped` /
`catching it up now` achten (der Fall ist selten - frühere Paare im Abstand von Tagen).
**Probe 2026-11-26** (temporäre Liquidsoap 2.4.6, Replik-Kette, echter Scheduler und echte Engine,
`C:/Temp/optd/same_second_probe`): alter Code mit der Reihenfolge vom 25.11. - Stille, nachdem der
lange Titel aus der Queue flog; neuer Code mit erzwungener falscher und mit natürlicher Reihenfolge -
keine Lücke; verlorene lange Zeile - neuer Code holt sie bei +3,0 s nach (2,9 s Stille: das Netz greift
am Zeilenende des kurzen Titels, dessen Ton wegen der Überblendung davor schon früher endete), alter
Code still bis zum Ende.  Playout-Tests 1071 bestanden (18 neue).
**Nicht gebaut:** C (Überblendung in der Legacy-Zeitleiste begrenzen) - nicht nötig, seit der Playout
den Fall verkraftet.

**Evaluierung 2026-11-26 (A + B):**
- A in drei Teilen, nur `playout_scheduler.py`: (A1) eine Sperre um die Datei-Start- und Queue-ahead-
  Callbacks, mit Zeitlimit (danach wie heute ohne Sperre weiter); (A2) ein Datei-Start, dessen spätere
  Zeile schon läuft, wird übersprungen - mit dem vorhandenen `_precedes_playing`, das der Catch-up-Pfad
  seit 2026-09-28 nutzt; (A3) Queue-ahead in Zeilenreihenfolge (eine frühere, noch nicht gequeute Zeile
  geht vor - der vorhandene Weg `_deferred_queue_ahead` von 2026-10-03).  Am 2026-11-25 liefen auch die
  beiden Queue-ahead-Timer gleichzeitig (23:24:50.051) und queuten beide hinter dem Showteaser.
- B: endet eine Datei-Zeile und folgt nichts (keine Queue, nichts on air), sucht der Scheduler unter den
  scharfen Zeilen eine, die laut Uhr läuft (Rest ≥ 2 s, vor dem Zeilenende), und holt sie sofort per
  Catch-up nach (lokal, ohne API-Abruf); nicht unter einem DJ, nicht über das Sendungsende.
- Aufwand ~150 Zeilen Code, ~300 Zeilen Tests (Replay 2026-11-25 und 2026-11-15, gleichzeitige
  Queue-aheads, Catch-up-Grenzen), Doku ARCHITECTURE/CHANGELOG/BACKLOG/TEST_PLAN, kein Manual (keine
  Bedienänderung), keine Migration.  Dauer ~1 Tag inklusive Probe.
- Risiko niedrig bis mittel: A sitzt im Pfad jedes Titelstarts (Sperre mit Zeitlimit als Rückfall), B
  ist neues Verhalten (Fehlerbild: eine Zeile wird nachgeholt, die nicht mehr laufen sollte).  Rückfall:
  live-Tag, `git revert`, PLAYOUT-Neustart.

**Vorfall 2026-11-25 23:25:01-23:25:41 (39 s Stille, Dead-Air-Alarm 23:25:31, aufgehoben 23:25:43):**
- Ein Musiktitel mit 3,06 s Clip (Datei 5,94 s: ~3 s Ton, dann digitale Stille; Cue-Out richtig
  gemessen) stand in einer Autoloading-Sendung vor einem langen Titel.  Bei 3 s Überblendung beginnt die
  Folgezeile 0,064 s nach ihm - beide Start-Timer liegen auf derselben ganzen Sekunde.
- `threading.Timer` garantiert keine Reihenfolge: die Folgezeile lief zuerst und übernahm die Queue
  (adopt), danach behandelte der kurze Titel die Folgezeile als Vorgänger, sah 0,0 s Rest (Engine) gegen
  310 s (Zeilen), stoppte die Engine und spielte sich selbst neu - der `stop` warf den langen Titel aus
  der Queue.  Nach 3 s lief der kurze Titel aus, und kein Timer stand mehr an (die Folgezeile galt als
  gestartet, die nächste Zeile erst 5 min später).  Erst der Schedule-Refresh 23:25:35 fand die laufende
  Zeile und stieg per Catch-up bei +43 s ein.
- Dieselbe Konstellation (derselbe Titel) gab es seit 2026-11-06 an fünf Terminen (am 2026-11-06 viermal
  hintereinander); am 2026-11-15 20:00:01 kamen die Timer in der richtigen Reihenfolge, ohne Stille.  In der Bibliothek ist
  er der einzige Musiktitel mit Clip unter 4,5 s (dazu 6 Jingles).

**Ansätze für die Evaluierung:**
- (A) Reihenfolge erzwingen: ein Datei-Start, dessen spätere Zeile derselben Episode schon läuft, ist
  überholt - überspringen statt die Engine zu stoppen (oder Starts derselben Sekunde der Reihe nach
  unter einer Sperre abarbeiten).
- (B) Netz: fällt der Bus auf `silence_fallback`, während laut Sendeplan eine Datei-Zeile läuft,
  sofort Catch-up statt auf den nächsten Refresh zu warten (hier 34 s).
- (C) Planung: Überblendung höchstens so lang wie ein Teil des Clips (z. B. die Hälfte), damit zwei
  Zeilen nie in derselben Sekunde beginnen - greift in die Zeitleiste der Legacy ein, größerer Umbau.
- Sofortmaßnahme ohne Code: den Titel deaktivieren (Track Disabled), falls er nur ein Bruchstück ist.

### ✅ Dead Air am Ende einer Podcast-Folge - heruntergeladene Folgen bekommen keine Cue-Punkte (Befund 2026-11-26) - A + B GEBAUT 2026-11-26 (Go, §23.137); C Defer

**Status:** ✅ A gebaut 2026-11-26 (`40406b7e`, Go des Operators für A + B), ARCHITECTURE 0.169
§23.137, TEST_PLAN A2.13, Manual LIBRARY ×4; Abgleich mit der Analyzer-Logik über 199 Folgen: 0
Abweichungen; API-Tests 328 grün.  B ausgeführt 2026-11-26: 197 gemessen, 42 geändert, 39 geschrieben
(eine künftige Instanz neu ausgelegt), Bericht `logs/cue_redetect-20261126-203613.csv`, Rückfall
`--restore` mit demselben Bericht.  Rückfallpunkt Tag `live-2026-11-26b`.
**Erledigt 2026-11-27:** RASTATIME-API neu gestartet 09:18:53 (A wirkt); zwischen B und dem
Neustart wurde keine Folge heruntergeladen.  Die drei Ausreißer auf Wunsch des Operators mit den
gemessenen Werten gesetzt (Tag `live-2026-11-27`, Bericht `logs/cue_redetect-20261127-outliers.csv`,
Rückfall `--restore` mit diesem Bericht): 25715 Cue-In 2,905 s / Cue-Out 506,412 s, 25716 0 /
2.740,916 s, 25740 4,401 / 4.724,641 s; keine davon eingeplant.  25715 bleibt inhaltlich fraglich
(nur 8,4 von 45,8 min Ton, vermutlich fehlerhafte Folge der Quelle).  **Offen:** bei der ersten neuen
Folge nach dem Neustart die Zeile `podcast episode N: cue points ...` im API-Log prüfen.  **C (Library-Knopf über 15 min):** Defer - Vorbedingung: Bedarf,
lange Dateien öfter von Hand nachzumessen; dann mit Zeitbudget je Aufruf (`FcgidIOTimeout 120`).
**Fakten:** Dead-Air-Alarm 2026-11-26 11:26:14 (Aufnahme: Stille 11:25:44,7 - 11:26:51,3 = 66,6 s).
Die Wiederholung einer Podcast-Folge (Datei 25740, 4.790 s, eine Zeile füllt die ganze Sendung) endet
mit 65,4 s digitaler Fast-Stille (Mittel −85 dB, Spitze −61 dB); Cue-Out stand auf der vollen Länge,
die Zeile lief planmäßig bis 11:26:50, die nächste Sendung begann 11:26:51.  Der Playout hat richtig
gearbeitet.  Bei der Erstausstrahlung (2026-11-13) endete die Sendung 27 min vor dem Dateiende - die
strikte Sendungsgrenze schnitt, die Stille lief nie; die Wiederholung war genau so lang wie die Datei.
**Ursache:** `podcasts/download.py` (`download_episode`) schreibt `cc_files` selbst mit Cue-In 0 /
Cue-Out = Länge und schickt seit 2026-10-24 nur die Lautheitsmessung (`loudness_only`) an den Analyzer
- die Cue-Punkt-Messung (`analyze_cuepoint`) läuft für heruntergeladene Folgen nie.  Die Nachmessung
des Bestands (2026-11-01, `cue_redetect_all.php`) war vor diesem Download; der Library-Knopf „Cue
Points" überspringt Dateien über 15 min (`DETECT_MAX_SECONDS`).  Der Analyzer würde für 25740 Cue-In
4,40 s / Cue-Out 4.724,64 s setzen.
**Umfang (Messung 2026-11-26, nur lesend, Analyzer-Logik, `C:/Temp/optd/podcast_cues/podcast_silence.csv`):** 199 von
260 Folgen stehen auf Cue 0 / Länge - 102 davon von vor dem 2026-11-01, damals mitgemessen und ohne
Stille; die 97 seither heruntergeladenen nie gemessen, 44 davon mit Stille zum Kürzen.  Stille am Ende ≥ 30 s: drei Folgen - 25740 (65 s, heute gesendet), 25716
(161 s) und 25715 (2.244 s: nur 8,4 min Ton, danach 37 min digitale Stille - vermutlich fehlerhafte
Folge der Quelle); 25715/25716 waren nie eingeplant.  Sonst Ende 1-8 s bei 9 Folgen, Anfang 1-5 s bei
18.  Keine künftige Zeile betroffen (Stand 2026-11-26).  Podcast-Folgen liefen in den letzten 30 Tagen
in 93 Sendungen.
**Ansätze (für eine Evaluierung):**
- **A - Download misst mit:** der `loudness_only`-Auftrag misst für Podcast-Folgen auch die Cue-Punkte
  und schreibt sie zurück (oder `download_episode` misst selbst).  Offen: Zeilen, die vor dem
  Rückschreiben eingeplant wurden, behalten die alten Werte (Durchreichen wie `applyToFutureRows`).
- **B - Bestand:** `cue_redetect_all.php --dry-run` / `--apply <csv>` (vorhanden, nimmt lange Dateien
  mit, legt Instanzen neu aus); die drei Ausreißer (Ende > 30 s) markiert das Werkzeug - von Hand
  entscheiden (25715 eher neu herunterladen oder löschen als auf 8 min kürzen).
- **C - Library-Knopf für lange Dateien:** Grenze von 15 min anheben (Messung etwa 4 s je Stunde Audio).
- Zu beachten: eine gekürzte Folge in einer Sendung, die genau auf die Dateilänge zugeschnitten ist,
  hinterlässt eine Restlücke am Ende - die muss Auto-DJ / Puffer-Track füllen (Puffer-Maximum 60 s).
- Nicht empfohlen: Stille innerhalb einer laufenden Datei im Playout überspringen (Sprechpausen).

**Evaluierung 2026-11-26 (A, B, C) - Empfehlung A + B Go, C Defer; wartet auf den Operator:**
- **A - im Download messen, bevor die `cc_files`-Zeile entsteht** (statt Analyzer-Auftrag: der
  Analyzer schreibt über `/rest/media/<id>` = `CcFiles::updateFromArray`, das Cue-Änderungen NICHT in
  eingeplante Zeilen durchreicht; beim Download gibt es noch keine Zeile).  Analyzer-Parameter
  (highpass 80 Hz, −60 dB, 0,3 s, erste/letzte Stille), nur wenn der Standard-Track-Type der Podcast-
  Sendung `analyze_cue_points` hat (wie Uploads; „Shows" ja, „Recordings" nein); ffmpeg wie
  `find_ffmpeg` plus Rückfall `C:/ffmpeg/bin` (der API-Dienst hat ffmpeg nicht im PATH, nur der
  Analyzer per NSSM); Fehler/Zeitüberschreitung = Cue 0 / Länge wie heute, Download gelingt immer; Ende
  > 30 s = Warnung im Log.  Aufwand: neues Modul ~70 Zeilen + ~15 in `download.py`, ~150 Zeilen Tests,
  Doku (ARCHITECTURE §23.137, CHANGELOG, TEST_PLAN, Podcast-Kapitel ×4).  Dauer ~½ Tag.  Download
  wird um ~4-10 s je Stunde Audio länger (Legacy-Aufruf 300 s Grenze, Apache-Aufruf aus der UI 120 s).
  Einspielen: RASTATIME-API-Neustart (kein PLAYOUT-/Liquidsoap-Neustart).  Risiko niedrig.
- **B - Bestand mit dem vorhandenen Werkzeug** (kein neuer Code): Eingabe-CSV mit den 197 Folgen
  vom Typ „Shows" als `skipped`-Zeilen → `cue_redetect_all.php --dry-run <csv>` (~137 h Audio, ~10-15
  min) → Durchsicht → `--apply --skip-flagged` → die drei Ausreißer von Hand.  44 von 199 Folgen
  ändern sich; keine künftige Zeile betroffen.  Rückfall `--restore <csv>`.  Nach A, damit keine neue
  ungemessene Folge dazukommt.  Kein Neustart.  Risiko niedrig.
- **C - Library-Knopf über 15 min:** synchroner Aufruf unter `FcgidIOTimeout 120` - Grenze anheben nur
  mit Zeitbudget je Aufruf (~60 s, Rest als „nicht gemessen, erneut wählen"), neuer UI-Text in vier
  Sprachen + Manual ×4.  ~3-4 h.  Nach A + B selten gebraucht (Titel-Editor setzt Cue-Out von Hand).
  Empfehlung Defer.
- Gemeinsam: eine gekürzte Folge macht aus Stille in der Datei freie Zeit in der Sendung - die kann
  Auto-DJ füllen (Puffer bis 60 s), Stille in einer Datei nie.

### ✅ Liquidsoap-Absturz durch PortAudio-Underflow (Befund 2026-11-26) - A GEBAUT 2026-11-27 (Go, §23.138); C Issue-Text beim Operator; B, D, E Defer

**Status:** ✅ A gebaut 2026-11-27 (`405197f4`, Go des Operators für A + C; die zusätzliche Verzögerung am
Tascam ist laut Operator nicht relevant), ARCHITECTURE 0.170 §23.138, TEST_PLAN A2.14, Manual
LOCAL_MACHINE ×4; Playout-Tests 1099 bestanden.  Rückfallpunkt Tag `live-2026-11-27b`.
**Probe 2026-11-27** (`C:/Temp/optd/crash_pa`): Einfrieren des Prozesses (`NtSuspendProcess`, bis 6 s)
löst nie einen Underflow aus - winmm füttert MME aus einem Thread im selben Prozess, der mit einfriert.
Erzwungene GC-Hänger (`gc_probe.py`, nur die OCaml-Threads stehen) zeigen das Produktionsbild: alter
Puffer stirbt bei 0,19 s, `latency=1.0` übersteht 0,63-1,06 s; minimale Reproduktion ohne Renderer
ebenso (stirbt beim zweiten Hänger von 0,63 s, mit 1,0 s zehn Hänger von 0,63-0,69 s).  Öffnen-Probe am
Tascam mit Stille und `latency=1.0` bestanden, Produktion unberührt.
**Live seit 2026-11-27 11:21** (PLAYOUT-Neustart durch den Operator): `latency=1.0` im gerenderten
`rastatime.liq`, Startlog `device buffer 1.0 s`, Liquidsoap geplant neu gestartet (etwa 8 s bis zum
Catch-up, Weg „ruhiger Moment" beim Playout-Start), Audio-Session aktiv am Tascam, ein `safe_blank` beim
Start, danach keiner.  Dauertest Realtek mit 1,0 s (11:04-12:04, 120 Messungen): Brücke nach dem Start 1,94-2,14 s,
kein Underflow, kein `Buffer emptied`.
**Offen:** (1) beobachten - kein `Output underflowed` mehr in `liquidsoap-stdout*.log`; ein Absturz
damit trotz A wäre die Vorbedingung für E.  (2) C: Issue-Text
`C:/Temp/optd/crash_pa/liquidsoap_issue_portaudio_underflow.md` postet der Operator gegebenenfalls
selbst.  (3) B Defer (nur mit eigenem Wächter sinnvoll), D Defer (Vorbedingung: Ursache der Hänger
belegt oder Hänger über 1 s beobachtet), E Defer (Vorbedingung: weitere Underflow-Abstürze trotz A).
**Häufigkeit (Liquidsoap-Logs seit 2026-09-02, NSSM-Ereignisse seit 2026-11-10):** sechs Abstürze mit
`Portaudio error in write_stream: Output underflowed` - 2026-09-17 10:32 (danach fehlte der Tascam kurz in
der Geräteliste, eigener Fall), 2026-11-05 23:36, 2026-11-16 17:27, 2026-11-19 15:56, 2026-11-22 08:33,
2026-11-26 00:12.  Jedes Mal 10-15 s ohne Liquidsoap (Streams, Aufnahme, Tascam), NSSM startet neu (Exit
2), PLAYOUT holt den laufenden Titel per Catch-up nach, kein Dead-Air-Alarm (unter 30 s).  Instanzalter
4,0 h bis 87 h - kein Speicherthema.  Liquidsoap 2.4.6 seit 2026-10-10, erster Absturz damit 2026-11-05 -
kein Versionsthema.
**Mechanismus (Quelltext 2.4.6, `portaudio_io.ml`, `clock.ml`):**
- `output.portaudio(device_name=...)` nimmt den ersten Namenstreffer, den MME-Eintrag des Tascam (Index
  4); ohne `latency` gilt dessen „default high output latency" = 0,18 s Gerätepuffer (DirectSound 0,24 s,
  WASAPI 0,01 s).
- Schreibt der Uhr-Thread des Ausgangs länger als 0,18 s nichts nach, meldet `Pa_WriteStream`
  `paOutputUnderflowed`.  Bei PortAudio ist das nur ein Hinweis (die Daten werden geschrieben), Liquidsoap
  macht aber jeden PortAudio-Fehler in `write_stream` zur `Failure`.
- `Clock.wrap_errors`: ohne `on_error` an der Uhr wird die Ausnahme weitergeworfen - Uhr-Thread tot,
  „Main loop exited", ganzer Prozess beendet.  Die eigene `portaudio_clock` mit 2-s-Brücke schützt nur
  vor einer späten Haupt-Uhr (Tage mit vielen Haupt-Uhr-Verspätungen ≥ 0,18 s ohne Absturz: 2026-10-23,
  10-27, 11-24), nicht vor einem Hänger des ganzen Prozesses.
- Upstream (main) unverändert, kein Issue zu „Output underflowed".
**Auslöser:** Hänger des ganzen Prozesses von 0,20-0,54 s (alle Uhren melden in derselben Sekunde
„catchup").  Bei 3 von 5 November-Fällen (11-16, 11-19, 11-26) in genau der Sekunde, in der PLAYOUT den
nächsten Titel per Queue-ahead übergab (Liquidsoap löst die Anfrage auf: Tags, FFmpeg-Probe), jeweils 1-5 s
nach dem Start einer Station-ID.  Die Tags dieser Folgetitel sind klein (14-131 kB) - kein Cover-Problem.
11-22: Haupt-Uhr eine Minute lang 0,2-0,5 s zu spät; 11-05: alle Uhren 0,26-0,54 s.  Die eigentliche
Ursache der Hänger (Laufzeit-Sperre von OCaml 4.14, GC, Datenträger) ist nicht belegt.
**Nebenbefund:** Webstream-Brücken geben ihre Uhr bis zum Prozessende nicht frei - beim Absturz 11-26
liefen noch 34 `webstream_bridge_N.consumer`-Uhren (Instanz 87 h).  Bekannt als Speicher je Slot
(Speicherwoche 2026-09-15); dazu kommen Threads, die weiterlaufen.
**Optionen:**
- (A) Größerer Gerätepuffer: `latency=` an `output.portaudio` (z. B. 1,0 s; Maschinen-Einstellung
  `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_LATENCY`, leer = wie heute).  Hänger knapp unter diesem Wert
  übersteht der Ausgang; Preis: der Tascam läuft entsprechend später (heute schon 2 s Brücke).  Vorher
  Probe an einer temporären Instanz (Realtek, Prozess per `NtSuspendProcess` 0,3 / 0,6 / 1,2 s anhalten;
  erwartet: heute Absturz bei 0,3 s, mit 1,0 s übersteht er 0,6 s).  Aktivierung: PLAYOUT- und
  LIQUIDSOAP-Neustart in einem ruhigen Fenster.  Etwa ½ Tag.
- (B) `on_error` an `portaudio_clock`: der Prozess überlebt, Liquidsoap hängt den Ausgang aber ab - der
  Tascam bleibt still bis zum nächsten Neustart, Streams und Aufnahme laufen weiter.  Für den Sendeweg über
  den Tascam schlechter als 10-15 s Ausfall; nur mit eigenem Wächter und Neustart sinnvoll.
- (C) Upstream: Underflow in `write_stream` nicht als Fehler behandeln (Issue oder Patch bei
  savonet/liquidsoap; Veröffentlichen nur mit Operator-OK).  Echter Fix, wirkt erst mit einem Release.
- (D) Hänger verkleinern (Brücken-Uhren freigeben, Queue-ahead-Auflösung entlasten) - Ursache nicht belegt.
- (E) Tascam über einen eigenen Zuspieler-Prozess (Notfallplan Option A, ~1,5-2,5 Tage) - entkoppelt
  vollständig.
**Empfehlung der Analyse:** A nach bestandener Probe, C als Issue-Text; B, D, E Defer.

**Evaluierung 2026-11-27 (A + C):**
- (A) Machbarkeit: ja.  `latency` wirkt auch mit `device_name` (der Name wird zur Geräte-ID, dann gilt
  `latency` statt des Standardwerts; der Doku-Satz „only used when specifying device ID" ist veraltet);
  `Pa_WriteStream` läuft außerhalb der OCaml-Laufzeitsperre.  Offen bis zur Probe: ob MME 1,0 s annimmt.
  Eingriff: nur der Renderer (`liquidsoap_config.py`, Block des lokalen Ausgangs, auch der `device_id`-
  Rückfall) und das Einlesen der Maschinen-Einstellung (`__main__.py`), Standard 1,0 s,
  `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_LATENCY=default` = heutiges Verhalten; keine Migration, keine UI.
  Aufwand: ~50 Zeilen Code, ~100 Zeilen Tests (`test_local_output_bridge.py`), Probe-Skript außerhalb des
  Repos (temporäre Liquidsoap auf Realtek, `NtSuspendProcess` 0,3 / 0,6 / 1,2 s, alt gegen neu, dazu
  Brücken-Füllstand nach dem Start und ~1 h Lauf), Doku ARCHITECTURE/CHANGELOG/TEST_PLAN/Manual
  LOCAL_MACHINE ×4.  Dauer ~½ Tag.  Sinn: hoch - vier Ausfälle aller Ausgänge in elf Tagen; Hänger bis
  knapp unter 1 s laufen danach folgenlos durch.  Risiko niedrig: schlimmster Fall, MME lehnt den Wert am
  Tascam ab, dann startet Liquidsoap nicht (NSSM-Schleife, alle Ausgänge weg) - daher vor der Aktivierung
  Öffnen-Probe am Tascam selbst mit Stille (zweiter MME-Client im geteilten Modus, nicht hörbar), Rückfall
  per Maschinen-Einstellung oder `git revert` + PLAYOUT-Neustart; Tascam ~0,8 s später.  Aktivierung:
  PLAYOUT-Neustart, Liquidsoap startet geplant im ruhigen Moment bzw. zwischen zwei Titeln (~2 s Lücke),
  danach Session-Sonde Tascam und im Log kein `Switch to safe_blank` / `Buffer emptied` nach dem Start.
  Empfehlung: Go.
- (C) Machbarkeit: ja, Issue bei savonet/liquidsoap mit Analyse, bereinigten Logauszügen (keine Pfade,
  Sender-, Sendungs- oder Titelnamen) und Patch-Vorschlag: `paOutputUnderflowed` (-9980) in
  `write_stream` loggen und weiterlaufen - so wie `output.alsa` bei einem Underrun („Underrun! ...
  increasing the buffer size", `Pcm.recover`).  Eingriff in RASTATIME: keiner.  Aufwand ~1 h Text; kein
  eigener PR (Liquidsoap für Windows lässt sich hier nicht bauen und testen).  Dauer: unsere Seite ~1 h,
  upstream offen (2.5.0 ist im RC-Stadium, 2.4.x hat Rolling Releases); die Übernahme wäre ein eigenes
  Liquidsoap-Update mit Evaluierung.  Sinn: mittel, langfristig - beseitigt die Absturzklasse auch für
  Hänger über 1 s.  Risiko: betrieblich keins; Veröffentlichung nur mit Operator-OK (der Operator postet
  selbst oder gibt das Posten frei), Inhalt ohne identifizierende Daten.  Empfehlung: Go für den Text.

### ✅ Hörer-Aussetzer beim Sendungsstart 12:07 (foobar2000, Stream 1 über den Apache-Proxy) - ERLEDIGT 2026-11-14 (Operator; Befund 2026-11-07)

Operator hörte beim Start der 12:07-Sendung: erster Titel ~1 s hörbar, dann 2-3 s nichts, dann weiter.
Ausgeschlossen: Playout (kein Hold, Kette -0,04 s), Liquidsoap (normale show/old-Transition, keine
Meldung), Sendebus (24/7-Stundenaufnahme lückenlos, nur 0,25 s natürliche Lücke 12:06:59,98), Icecast
(kein Hörer-Disconnect 12:05-12:30, Fehlerlog leer), Apache-Fehlerlog leer.  Aufnahme und Stream 1 lesen
denselben prozessierten Bus (Stereo Tool, Limiter, icy_rewrite, blank.detect davor).  Mitschnitte von
Stream 1 (Audio + ICY-Rohbytes): zwei In-Show-Crossfades 12:33/12:35 und die Grenze 13:45 sauber (keine
Stille, keine Encoder-Köpfe mitten im Strom, keine Dekoder-Warnung); Hörer-Simulation 13:48-13:56 direkt
und über /stream/rastatime identisch, 0 Transport-Stillstände.  Einziges Ereignis am Moment: ICY-Update
12:06:59 (2x admin/metadata, Streams 1+2) und bus_show-Metadatum beim Sendungsstart.  Hörweg des
Operators: foobar2000 -> https /stream/rastatime (Apache mod_proxy) -> Icecast.
**Offen:** Reproduktion mit Hörer.  Werkzeuge: `stream_stall_probe.py` (Hörer-Simulation mit ICY,
Stillstände/Titel/Stille) und `stream_capture_check.py` im Scratchpad dieser Sitzung; Hintergrundlauf
2026-11-08 11:58:30-12:20 (12:00 Webstream -> 12:07 Hinweis-Sendung -> 12:15 Musiksendung, gleiche Struktur
wie heute) auf beiden Wegen.  **Operator:** morgen Mittag mit foobar2000 über Stream 1 mithören, vorher
View -> Console öffnen und die Zeile zum Zeitpunkt des Aussetzers notieren.  Verdächtige, falls der Strom
sauber bleibt: foobar2000-Verhalten beim ICY-Titelwechsel / Netzwerkpuffer; falls der Proxy-Weg stockt:
Apache mod_proxy (ProxyIOBufferSize/flushpackets) oder der WAN-Weg.

### ✅ Fill-Pass auf einer verknüpften Sendung befüllt alle künftigen Instanzen; Task-Manager-Lock läuft während langer Zyklen ab; 429 vorbefüllte Instanzen (Befund 2026-11-07) - B2 + C GEBAUT 2026-11-21 (Go, §23.128); A entfallen (Sendung vom Operator gelöst, keine vorbefüllten Episoden mehr)

Hinter dem Deadlock vom 2026-11-06 (unten, ✅) steckt ein zweiter Befund: die 17:07-Sendung
(show 1225, die 8-min-Hinweis-Sendung) ist **verknüpft**, ihre Autoloading-Playlist (id 10) ist
**leer**, also füllt sie der Auto-DJ-Fill-Pass jeden Tag mit Zufallstiteln der Auto-DJ-Playlist.
`Scheduler::insertAfter` verteilt einen Insert in eine verknüpfte Sendung auf ALLE künftigen
Instanzen: am 2026-11-06 16:07-16:13 bekamen 429 Instanzen bis 2028-01-09 je 2-3 Musikzeilen
(time_filled ≈ 8:00, autoplaylist_built = false), 982 Dateien stehen seitdem auf `is_scheduled`
(Library „scheduled", Löschsperre).  Folge wie beim BBC-Fall vom 2026-11-05: sobald Playlist 10
Inhalt bekommt, findet das Autoloading diese Instanzen voll und plant die Hinweise NICHT
(„Autoloading ersetzt nichts").  Zweiter Mechanismus: `TaskManager::TASK_INTERVAL_SECONDS` = 30
ist ein Zeitstempel, kein gehaltener Lock - ein Zyklus länger als 30 s lässt den nächsten Request
einen zweiten Zyklus starten (drei RequestablePoolSync-Zeilen in derselben Sekunde 16:13:12).
Seit 9231a211 (Instanz-Sperre, Fill-Pass NOWAIT) verklemmen sich parallele Fill-Pässe nicht mehr,
die Verteilung auf 429 Instanzen und der ablaufende Lock bleiben.
**Option B2 (Empfehlung):** der Fill-Pass füllt auch bei verknüpften Sendungen nur die EINE
Instanz - Scheduler-Flag `setLinkedExpansion(false)`, in `insertAfter` ausgewertet (~15 Zeilen);
Autoloading-Builds prüfen, ob sie denselben Pfad nehmen (Verdacht: ja, bisher nur deshalb ohne
Schaden, weil Playlist 10 leer ist).  **Option B1:** Fill-Pass überspringt verknüpfte Sendungen
(`AND NOT s.linked`, 1 Zeile) - dann liefe die 17:07-Sendung leer, solange Playlist 10 leer ist
(Dead Air); nur zusammen mit Inhalt für Playlist 10.
**Option C:** Task-Manager hält für die Dauer des Zyklus einen Session-Advisory-Lock
(`pg_try_advisory_lock`) statt des 30-s-Zeitstempels - keine parallelen Zyklen mehr (~20 Zeilen).
**Option A (Bereinigung, Live-Datenänderung):** die 429 vorbefüllten Instanzen von show 1225
leeren (wie `clear_prefilled_bbc.php`: DELETE cc_schedule, time_filled 0, ein PushSchedule) und
`updatePastFilesIsScheduled` laufen lassen (982 Flags).  Reihenfolge: erst B2 (sonst befüllt der
nächste Fill-Pass wieder alle 429), dann A; die heutige 17:07-Instanz (23947, 3 Zeilen, 3 s
Überlauf = erster Live-Test des strikten Schnitts um 17:15) wäre mit betroffen.
**Aufwand:** B2 + C ≈ 1,5 h mit Probe, A ≈ 30 min (Dry-Run, dann --live).  **Risiko:** B2/C
gering (Legacy-PHP, Revert); A ist ein Massen-Delete auf künftigen Zeilen, Dry-Run zuerst, Backup
der Nacht vorhanden.  **Vorbedingungen:** Operator-Go je Option; Entscheidung, ob Playlist 10
Inhalt bekommt oder die Sendung weiter vom Auto-DJ leben soll.
**Stand 2026-11-08:** Playlist 10 hat jetzt Inhalt (Intro-Datei + Smart Block 357), die
08:07-Schwester (show 1229, nicht verknüpft) spielt die Hinweise.  Die 17:07-Instanzen von
show 1225 bleiben vorbefüllt (428 ab heute, je 2-3 Musikzeilen, voll) - das Autoloading findet
keinen Platz, dort laufen weiter Musiktitel statt Hinweise.  Operator 2026-11-08: kein Go.

### ✅ Sendung beginnt bis zu ~8 s VOR ihrer Startzeit, wenn die Vorgänger-Zeilen früher enden - GEBAUT 2026-11-07 (Befund 2026-11-07 00:00, Operator-Regel: nie früher - lieber Stille, Go Option B 2026-11-07)

Befund an der Grenze 00:00 (2026-11-06/07): die letzte Zeile der Vorgängersendung endete
23:59:56,99 (Autoloading: „3,0 s frei am Ende"), die Nachfolgesendung stand mit 00:00:00 in den
Zeilen.  Das Queue-Ahead legte den ersten Titel der neuen Sendung hinter den laufenden Titel,
`cross` übergab am Audio-Ende des Vorgängers - die neue Sendung lief ab ≈23:59:57, drei Sekunden
vor der Wanduhr.  Log: „file chain runs -1.00 s behind the rows" ist der Klemmwert
(`max(-1.0, …)` in `playout_scheduler.py`), real ≈ -3 s.  Mechanik: `_on_file_queue_ahead`
queued den Nachfolger, sobald der Vorgänger noch ≥ 0,5 s hat; die Lücke zwischen Zeilenende und
Zeilenstart wird verschluckt.  Lücken > ≈ BUFFER + 5 s (≈ 8 s) sind schon heute Stille + normaler
Start („the predecessor is over: a gap follows, normal start").  Betroffen sind also nur Lücken
von 0,3 … ≈ 8 s an Sendungsgrenzen (Autoloading-Rest, Handplanung mit Luft).
**Operator-Regel 2026-11-07:** eine Sendung darf nie vor ihrer Startzeit beginnen; Stille in der
Lücke ist richtig.  Innerhalb einer Sendung bleibt es lückenlos (Annahme, nicht Teil der Regel).
**Option A - PLAYOUT überspringt das Queue-Ahead über eine Sendungsgrenze mit Lücke:** endet der
Vorgänger (Engine-Rest, sonst Zeilen) mehr als 0,3 s vor dem Zeilenstart des Nachfolgers, kein
Enqueue; der erste Titel startet den bewährten normalen Weg am Zeilenstart (`_wait_for_exact_time`
+ Push, ≈ 0,25 s Kettenverzug → Start ≈ 0,2-0,3 s nach der Grenze).  Nur PLAYOUT, ~15 Zeilen +
Test, PLAYOUT-Neustart (Liquidsoap danach NICHT von Hand).  Nachteil: ohne Partner in der Queue
läuft die Endtransition allein - der letzte Titel der alten Sendung spielt bis zu seinem Ende
ohne den 1-s-Show-Fade-out.
**Option B - Haltezeit in der Show-Transition (Empfehlung):** PLAYOUT misst am Queue-Ahead die
Lücke (wie `rt_cut`: Engine-Rest gegen `start_exact`) und setzt `var.set rt_hold = <s>`; die
„show"-Form wird `sequence([fade.out(old), blank(duration=hold), new.source])`.  Fade-out bleibt,
Start sample-genau am Zeilenstart (kein Push-Verzug), begrenzt auf ≈ 8 s durch das
Queue-Ahead-Fenster.  ~40 Zeilen PLAYOUT + ~10 Zeilen Template + Tests; braucht einen
Liquidsoap-Neustart (geplanter Neustart an der Titelgrenze, nicht von Hand).  Blank im Sequence
ist im Template schon in Gebrauch (Wartebranch der Track-Form); Dead-Air-Alarm greift erst ab 30 s.
**Risiko:** gering - beide Wege ändern nur Grenzen mit Lücke; Rückfall = Commit zurück +
Neustart.  B berührt das Template (Liquidsoap-Neustart im ruhigen Fenster), A nur PLAYOUT.
**Gebaut 2026-11-07 (Option B, Commit siehe CHANGELOG, §23.94):** `_show_boundary` +
`_boundary_hold` im Scheduler, fünfte Mode-Komponente -> `var.set rt_hold`, Show-Form
`sequence([fade.out(old), blank(duration=hold), new])`; Schwanzfenster-Guard (Rest < Puffer + 1 s
beim Queue-Ahead -> nicht queuen, normaler Start auf der Zeile), Kettenverzug rechnet die
gehaltene Stille heraus.  Tests 901 grün, `liquidsoap --check` am Live-Skript bestanden.
**Abnahme 08:07/08:15 2026-11-07:** Mode-Komponente kommt an, aber Haltezeit 3,07 s statt 0,95 s -
Sendung ~2 s zu spät, und der strikte Schnitt griff um 08:15 trotz ~2-3 s Verzug nicht: der
Engine-Rest (`<queue>.remaining`) läuft dem Sendeton um den cross-Puffer (~3 s) voraus.  Beide
Messungen auf das Zeilenmodell `_file_audio_end` umgestellt (§23.96, Commit siehe CHANGELOG).
**Abnahme Haltezeit bestanden 2026-11-07** (live seit 10:26): 12:00 Hold 0,6 s -> Kette 0,00 s, 12:07
-0,04 s, 12:15 Lücke 0,05 s -> kein Hold, pünktlich; vorher 10:00/10:07 noch Hold 3,0 s und Kette ~2,9 s
spät.  **17:15 2026-11-07:** KEIN Schnitt nötig - die API kappt bei überbuchten Zeilen den Cue-Out an der
Sendungsgrenze (Queue-Ahead sah den Vorgänger um 17:14:59,97 enden, Übergabe pünktlich).  Der
rt_cut-Pfad greift damit nur bei Laufzeitverzug der Kette (> 0,3 s an einer strikten Grenze), was mit dem
Zeilenmodell selten ist - er bleibt live ungesehen, und das ist in Ordnung.

### ✅ Auto-DJ-Fill-Pass und Handplanung sperren sich gegenseitig - GEBAUT 2026-11-07 (c)+(b) (Deadlock in cc_files.is_scheduled, Befund 2026-11-06 16:09-16:13, Go 2026-11-07)

`legacy.log` 2026-11-06: Instanz 23883 blieb nach dem Autoloading-Lauf 16:07:46 mit 480 s frei
(0 Zeilen gefüllt); `AutoDjService::runFillPass` scheiterte danach viermal (16:09:28, 16:09:43,
2× 16:13:11) an `UPDATE cc_files SET is_scheduled … WHERE id IN (…)` mit `40P01 Deadlock
detected` bzw. `40001 Serialization failure`.  Korrektur 2026-11-07: KEIN Operator-Eingriff - die 1.092 „adjusting"-Zeilen 16:07:47-16:13:11
sind der Fill-Pass selbst, der die Auto-DJ-Playlist in alle 429 künftigen Instanzen der
*verknüpften* Sendung schrieb (5,5 min); der Task-Manager-Lock (30-s-Zeitstempel) lief ab,
weitere Zyklen starteten parallele Fill-Pässe derselben Sendung, die sich gegenseitig auf
`is_scheduled` verklemmten, bis der Lauf 16:13:11 gewann.  Kein Sendeausfall; Folgebefund
(429 vorbefüllte Instanzen, Verteilung auf verknüpfte Sendungen, Lock-Ablauf) siehe eigenen
🟡-Eintrag oben.
**Optionen:** (a) Fill-Pass bei 40P01 / 40001 nach 1-3 s zufälliger Pause einmal wiederholen
(Transaktion ist atomar, Wiederholung gefahrlos) - ~15 Zeilen; (b) `is_scheduled`-Updates in
Fill-Pass und Scheduler nach `id` sortiert absetzen (klassische Deadlock-Vermeidung) - ~10 Zeilen,
hilft nicht gegen 40001; (c) Fill-Pass überspringt eine Instanz, deren
`cc_show_instances`-Zeile gerade gesperrt ist (`SELECT … FOR UPDATE SKIP LOCKED`) und kommt beim
nächsten Lauf wieder - ~20 Zeilen, sauberste Trennung.
**Gebaut 2026-11-07 (Go (c)+(b), (a) verworfen - hilft nur dem Fill-Pass; Commit siehe CHANGELOG,
§23.95):** `Scheduler::lockInstances` als erster Schritt jeder Scheduler-Transaktion (FOR UPDATE in
Id-Reihenfolge, verknüpfte Sendung = alle künftigen Instanzen), Fill-Pass mit NOWAIT ->
`ERR_INSTANCE_BUSY` -> Info-Zeile und nächster Lauf; `Scheduler::lockFilesInOrder` vor beiden
is_scheduled-Schreibern.  Probe C:/Temp/optd/fill_lock_probe.php bestanden.  Live ohne Neustart.
**Rest (💡, kein Go gefragt):** SERIALIZABLE-Abbruch auf Operator-Seite bleibt theoretisch
möglich, wenn der Fill-Pass eine gerade gelesene Datei in einer anderen Sendung kippt; ganz weg
nur mit Ausschluss von Hand geplanter Sendungen aus „Automatically fill any show" (je Sendung).

### 💡 Widget für Producers („Editorial Teams") - IDEA (Operator 2026-11-07, noch nicht recherchiert)

Frage des Operators: die Editorial Teams als Widget anbieten (für die Stations-Website).
Hinweis: „Editorial Teams" heißen in RASTATIME seit 2026-11-04 **Producers** (Abschnitt
CBA-Anbindung, Nachtrag 2026-11-04).  Offen: was das Widget zeigt, welche Angaben öffentlich
sein dürfen (Namen, Sendungen, Kontakt), Anschluss an die öffentlichen Lesepfade und den
Schalter *Public RASTATIME API* (Abschnitt „Öffentliche API und Widgets").
**Vorbedingungen:** Recherche + Evaluierung auf Operator-Wunsch.

### 🟡 RASTATIME über GitHub aktualisieren - DEFER (Operator 2026-11-21) (= Stufe 2/3 des Update-Wegs; Idee 2026-11-07)

Wunsch: RASTATIME direkt aus den GitHub-Releases aktualisieren können.  Ein Plan dafür steht
schon im Abschnitt „Veröffentlichung auf GitHub, Releases, Update-Weg": Stufe 2 `rt-update.ps1`
(UPGRADE.md automatisiert, Rollback auf den vorigen Tag + DB) und Stufe 3 Knopf in der UI
(Settings → Updates, Versionsprüfung gegen die Releases-API), beide 🟡.  Releases selbst gibt es
seit v1.0.0 (aktuell v1.2.0).  Bei Wiederaufnahme dort weiterführen, keinen zweiten Plan anlegen.
**Vorbedingungen:** Operator-Go für Stufe 2; Stufe 3 erst, wenn zwei echte Releases über Stufe 2
gelaufen sind.

### 💡 Anmeldung per LDAP / SSO - IDEA (Operator 2026-11-07, noch nicht recherchiert)

Frage des Operators: LDAP- oder SSO-Anmeldung hinzufügen?  Bekannt: der geerbte Legacy-Code
kennt LDAP/FreeIPA/Header-Anmeldung, auf der Station ist `general.auth` = local, nicht aktiv und
nicht getestet (Rollen-Audit 2026-10-25); die API kennt nur API-Key + PHP-Sitzung (Eintrag
„SSO / OAuth für API").  Offen: welcher Dienst (Active Directory, Keycloak, Google/Microsoft),
Zuordnung auf die vier Rollen, lokaler `admin` als Notzugang.
**Vorbedingungen:** Recherche + Evaluierung auf Operator-Wunsch.

### ✅ Aufnahme je Sendung: Vorlauf und Nachlauf einstellbar - ERLEDIGT 2026-11-14 (Operator; „Record Start" seit 2026-11-13, §23.109; Idee 2026-11-07)

Wunsch: je Sendung einstellen, wie viele Sekunden die Aufnahme vor dem Sendungsstart beginnt
und nach dem Sendungsende weiterläuft; manche Sendungen brauchen 5-10 s.  Bezug: Recording je
Sendung (`cc_show_days.record` → `cc_show_instances.record`), Kopie der Aufnahme in die Library
(§23.66), Archivierung zu cba.media.  Offen: Standard 0 s, Obergrenze, Überlappung mit der
Vorgänger- und Nachfolgesendung, Wirkung auf Länge und Metadaten von Kopie und Archiv.
**Vorbedingungen:** Recherche + Evaluierung auf Operator-Wunsch.

### ✅ Expiry Date aus dem Tag beim Import - GEBAUT 2026-11-08 (Go: Namen `Expiry` und `Expiry Date`, Formate `2026-11-08` und `20261108`; `6c2f66c8`, wirksam nach ANALYZER-Neustart)

Gibt es schon (2026-05-16): der Analyzer liest einen ID3-TXXX-Frame namens **„Expiry"** (ohne
Groß-/Kleinschreibung, nur dieser Name) bzw. den ffprobe-Tag `expiry` bei anderen Formaten,
Format nur JJJJ-MM-TT; `CcFiles::updateFromArray` schreibt `expires_at` und `disabled`
(zuletzt 2026-10-25, Datei 25557).  Ein Frame **„Expiry Date"** greift nicht.  Scan der
Bibliothek 2026-11-08 (24.974 Dateien): kein Datei-Tag mit Expiry/Enable.
Plan: Frame-Namen normalisieren (Kleinbuchstaben, ohne Leer-/Binde-/Unterstriche: `expiry`,
`expirydate`, ...), optional weitere Datumsformate (TT.MM.JJJJ); Analyzer-Tests.  ~25 Zeilen +
Tests, ~1 h, nur ANALYZER-Neustart.  Risiko gering (unbekannter Name/Format = wie bisher kein
Datum, Warnung im Log).  **Vorbedingungen:** Operator-Go; genauer Frame-Name und Datumsformat
(Beispieldatei).

### ✅ Enabled From (Track erst ab einem Datum aktiv) + Tag beim Import - GEBAUT 2026-11-08 (Go Option A + Zusatz Sendezeit; Migration 0080 live 14:22, `a4b2fe58`, `bb123875`, §23.99)

Neues Feld `cc_files.enabled_from` (Migration 0080): bis zu diesem Tag (00:00) ist der Track
deaktiviert.  Problem der heutigen Ableitung „von Hand = disabled und Ablauf nicht erreicht"
(§23.98): wird das Enable-Datum erreicht, sieht ein noch gesperrter Track wie „von Hand" aus,
der stündliche Lauf könnte ihn nicht freigeben.  **Option A (Empfehlung):** zusätzlich
`disabled_by_hand` (Migration, Rückfüllung aus der heutigen Ableitung), `disabled` wird zum
abgeleiteten Wert `von Hand ODER Ablauf erreicht ODER Enable-Datum in der Zukunft`, der
stündliche Lauf rechnet in beide Richtungen nach.  **Option B:** ohne Grund-Spalte, der Lauf gibt
frei, was seit dem letzten Lauf sein Enable-Datum erreicht hat (Zeitfenster, bei ausgefallenem
Lauf fragil).  **Zusatz (empfohlen):** Smart Blocks beim Befüllen nach der Sendezeit der Zeile
beurteilen (Fill-Kontext, wie §23.63) statt nach `disabled` zur Bauzeit: Autoloading baut eine
Stunde vorher, eine 00:07-Sendung am Enable-Tag würde den Track sonst nicht bekommen, und ein
Track mit Ablauf um 00:00 kann heute noch für eine 00:07-Sendung gewählt werden.  Dazu: Feld in
Edit Track + Mehrfachbearbeitung, Dialog-Regeln wie beim Ablaufdatum, Library-Spalte, Prüfung
Enable < Expiry, Analyzer-Tag (Namen wie oben, z. B. „Enable Date", „Enabled From").
~350-450 Zeilen, 1-1,5 Tage; Migration (Backup, außerhalb von Sendungsgrenzen), API-, ANALYZER-,
Apache-Neustart.  Risiko mittel-gering: ändert, welche Tracks Smart Blocks wählen; Probe in
Transaktion, Nachrechen-Abfrage vorher als Trockenlauf (erwartet 0 Änderungen), Rückweg
Code-Revert + Migration rückwärts.  **Vorbedingungen:** Operator-Go, Wahl A/B, Frame-Name.

### ✅ Country importieren + Jahresübersicht Musik nach Herkunft („Musikquote") - GEBAUT 2026-11-08 (Go, Kombinationen als eigene Zeile; Migration 0081 live 14:22, 5.512 Länder rückgefüllt, `d56d97a0`, `9fa11ab8`, §23.100; Re-read Tags übernimmt das Land, die Daten nicht)

Scan 2026-11-08: `TXXX:COUNTRY` in 5.345 MP3 + 167 M4A (`----:com.apple.iTunes:COUNTRY`),
saubere englische Ländernamen, 34 Werte (USA 1.214, Austria 1.040, UK 980, Germany 944, ...;
eine Kombination „Germany/Switzerland" 18, ein Tippfehler 1).  „MusicBrainz Album Release
Country" (11.099, ISO/XW/XE) ist das Veröffentlichungsland des Albums, nicht die Herkunft -
kein Ersatz.  Abschätzung ab 2026-10-01: 5.968 Musik-Ausstrahlungen, **68,5 % ohne Country**,
Austria 9,9 %, USA 6,6 %, UK 5,0 %, Germany 4,4 %.  Abspielverlauf erst ab 2026-05-08, Lücken
Juni-September → 2026 unvollständig, ab 2027 vollständig.  Live gespielte Musik (DJs, Line-In,
Webstreams) steht nicht im Verlauf und zählt nicht.
Plan: `cc_files.country` (Migration), Analyzer liest COUNTRY (ID3 + ffprobe für andere
Formate), einmalige Rückfüllung NUR leerer Werte aus den Datei-Tags (nicht über Re-read Tags,
das alle Tag-Felder ersetzt; Re-read Tags bekommt country künftig dazu), Feld in Edit Track +
Mehrfachbearbeitung (Vorschläge aus vorhandenen Werten), Library-Spalte + Suche, Smart-Block-
Kriterium „Country".  Bericht Analytics → „Music by Country": Jahr, Ausstrahlungen und Minuten je
Land mit Anteil, Zeile „No country", Monatsübersicht, CSV, dazu die meistgespielten Musiktitel
ohne Country (zum Nachtragen).  Basis: `cc_playout_history` × Track-Typ Code `music`, Land wie
heute in der Library.  ~550-650 Zeilen, 1,5-2 Tage; Migration, ANALYZER-, Apache-Neustart.
Risiko gering (neue Spalte, Bericht nur lesend, Rückfüllung schreibt nur leere Werte).
**Vorbedingungen:** Operator-Go; Kombinationen als eigene Zeile oder aufteilen.

### 💡 Alarm-Entwarnung geht bei einem PLAYOUT-Neustart verloren - IDEA (Befund 2026-11-07, Update auf 1.3.0)

Befund 19:51:42: Der Analyzer war für die Paket-Neuinstallation gestoppt, PLAYOUT meldete
`alert raised: service:RASTATIME-ANALYZER` (Mail/Telegram gehen dabei raus, kein Fehler im
Log).  21 s später wurde PLAYOUT neu gestartet.  Die offenen Alarme liegen nur im Speicher
(`AlertManager._open` in `rastatime_shared/alerts.py`), die neue Instanz kennt den Alarm nicht
und schickt deshalb nie die Entwarnung „OK", obwohl der Analyzer wieder läuft.  Ideen: offene
Alarme in eine kleine JSON-Datei neben dem Scheduler-Cache schreiben und beim Start prüfen
(Bedingung weg → Entwarnung senden); oder geplante Neustarts per `suppress()` ankündigen.
Bezug §23.84.
**Vorbedingungen:** Evaluierung auf Operator-Wunsch.

### 💡 PLAYOUT-Neustart ohne Sendelücke - IDEA (Befund 2026-11-07, Update auf 1.3.0)

Ein PLAYOUT-Neustart schickt beim Herunterfahren `engine.stop()` (`PlayoutScheduler.shutdown`)
und stoppt damit den laufenden Titel in Liquidsoap.  Bis die neue Instanz den Sendeplan geholt
hat (Abruf ~8,4 s) und per Catch-up am Offset weiterspielt, läuft `silence_fallback`.  Gemessen
2026-11-07: Stille 19:52:03 → 19:52:16, ~13 s.  Dokumentiert als „brief audio gap"
(`docs/operator/RESTART_ORDER.md`).  Idee: beim Herunterfahren den laufenden Titel in
Liquidsoap weiterlaufen lassen (nur Timer abbrechen, Aufnahme schließen) und beim Start den
spielenden Titel per Catch-up übernehmen statt neu zu starten.  Fallstricke: Webstream- und
Line-In-Zeilen, vorgelegter Nachfolger in der Queue, Neustart-Schutz §23.89.
**Vorbedingungen:** Evaluierung auf Operator-Wunsch.

### ✅ Kommentar je Allowed Address - GEBAUT 2026-11-23 (Go Option A 2026-11-23, §23.131)

**Erledigt 2026-11-23:** Option A gebaut - zweiter cc_pref-Schlüssel `allowed_address_notes`
(Eintrag → {comment, added}), Spalten „Comment" + „Added", Kommentarfeld neben „Add", Bearbeiten
per Klick (Enter/Save, Escape/Cancel), neuer Endpunkt `systemstatus/allowed-address-comment`;
Liste, `config/allowlist.txt`, PLAYOUT, Wächter und `rt-blocks.ps1` unverändert.  Probe
`C:/Temp/optd/allow_comment/allow_comment_probe.php` 17/17, JS gegen simulierte Antworten,
TEST_PLAN A5.6.  Übersetzungen DE/FR/ES erst nach einem Apache-Neustart sichtbar.

Wunsch: jede Zeile unter *System Status → Allowed addresses* bekommt einen Kommentar (wem
die Adresse gehört, warum sie erlaubt ist).  Heute: cc_pref `allowed_addresses` = JSON-Liste
von Strings (`Application_Model_AllowedAddresses`), gespiegelt nach `config/allowlist.txt`
für PLAYOUT (`dj_auth.AllowList`) und `rt-firewall-watch.ps1`; beide Leser kennen nur
ganze `#`-Zeilen, ein Kommentar hinter der Adresse würde die Zeile unbrauchbar machen.
**Option A (Empfehlung):** zweiter cc_pref-Schlüssel `allowed_address_notes` (JSON-Objekt
Eintrag → Kommentar); Liste und Spiegeldatei unverändert, PLAYOUT und Wächter unberührt;
Remove löscht den Kommentar mit.  UI: Spalte „Comment", Kommentarfeld neben „Add",
Bearbeiten per Klick; „Allow" aus der Sperrliste legt ohne Kommentar an.  ~1–2 h inkl.
Manual USERS_AND_ROLES ×4, keine Migration, nur Apache-Neustart (Übersetzungen).
**Option B:** `allowed_addresses` auf Objekte {entry, comment} umbauen - alle Leser inkl.
LoginAttempts betroffen, altes Format muss lesbar bleiben; ein Lesefehler bremst erlaubte
Adressen wieder (Aussperrung wie 2026-11-06).  ~3 h, nicht empfohlen.
**Vorbedingungen:** Operator-Go (Option A oder B).

### ✅ Wiederholungen eigener Produktionen zählen nicht als eigene Wiederholung - ERLEDIGT 2026-11-06 durch den Operator, Weg (a) (Befund 2026-11-06)

**Erledigt 2026-11-06:** Operator hat die 18 (WH)-Shows angehakt und die zwei fehlenden
„Repeat of"-Verknüpfungen gesetzt; Probe bestätigt 22/22 (WH) mit `repeat_of_show_id` und
Own production.  Weg (b) (Erben im Bericht) damit nicht nötig.  Der Bericht liest den
aktuellen Haken, gilt also rückwirkend für das ganze Jahr.

Befund (Liste der aktiven Shows 2026-11-06, Probe `C:/Temp/optd/wh_repeat_flags.php`):
Analytics → Programme Minutes zählt Wiederholungsminuten nur für Shows, die *selbst*
„Own production" tragen (`YearlyReportService`, `sh.own_production` + `is_repeat`).
Keine der 22 aktiven (WH)-Shows ist angehakt, 18 davon wiederholen eine eigene Produktion →
ihre Minuten landen unter „andere".  Zwei (WH)-Shows (IDs 1153, 1202) fehlt zudem
`repeat_of_show_id` (würden angehakt als Erstsendung zählen).
Wege: (a) Operator hakt die 18 an und setzt die zwei Verknüpfungen (kein Code);
(b) der Bericht erbt den Haken über `repeat_of_show_id` von der Original-Show
(~10 Zeilen SQL + Test + Manual ANALYTICS ×4, ~1 h).  Vorbedingung: Operator-Entscheidung.

### 🟡 Öffentliche Studio-Instanz führt zum Betreiber (neu 2026-11-02; Paket 1 gebaut 2026-11-02, Mounts offen)

Die Weboberfläche der Studio-Instanz ist aus dem Internet erreichbar und zeigt im Login, im
Seitentitel, im Favicon und in Widgets/Embeds das RASTATIME-Branding; die öffentliche Subdomain
ähnelt zudem dem Produktnamen und steht in den Zertifikats-Transparenz-Logs.  Sobald das Repo
öffentlich ist, führt der Produktname (Suchmaschine, Internet-Scanner, CT-Logs) zum Sender und
damit zum Betreiber - und umgekehrt.  Repo und Historie selbst sind seit 2026-11-02 frei von
Betreiberdaten (lokale Commit-Sperre außerhalb des Repos).

Mögliche Hebel (zu evaluieren): (a) `X-Robots-Tag: noindex` bzw. `robots.txt` für die
Weboberfläche; (b) Login-Seite mit Sender- statt Produkt-Branding; (c) Produktname aus öffentlich
ausgelieferten Widgets, Embeds, HTTP-Headern und Meta-Tags nehmen; (d) Subdomain umbenennen (DNS,
Zertifikat, Stream- und DJ-Einwahl-URLs, Widgets auf der Sender-Website).

**Vorbedingungen:** Evaluierung nach Konvention (inkl. Risiko-Punkt); Bestandsaufnahme, wo der
Produktname nach außen sichtbar ist; für (d) Abstimmung mit DJs und Website sowie ein ruhiges
Sendefenster.

**Stand 2026-11-02 (Bestandsaufnahme von außen, Evaluierung, Operator-Go Paket 1 Variante A):**
- Gefunden: Login-Fußzeile mit Produktname und Link aufs GitHub-Repo; Login-Kopf mit
  `PRODUCT_NAME`/`COMPANY_NAME`, `TRACKTYPES` und `TEASER_SHOWS` (alle Sendungen mit Sendezeiten)
  für anonyme Besucher; Icecast-Statusseite `/stream/` öffentlich (Mounts, Off-Air-Text mit
  Produktname); Entwickler-Kommentare im HTML von Startseite und Player-Widget; genaue Versionen
  in `Server`/`X-Powered-By`; Mount-Namen = Produktname.  Unauffällig: Seitentitel, ICY-Name und
  -Beschreibung, `/api/v2/info`, übrige Widgets.
- ✅ Paket 1 gebaut (siehe CHANGELOG): (a) `X-Robots-Tag: noindex, nofollow`, (b) Login ohne
  Fußzeile - Lizenz/Quellcode nur noch unter Help → About hinter dem Login (Variante A; Variante B
  wäre ein neutraler Hinweis mit `/source`-ZIP der laufenden Version, falls die AGPL-§13-Grauzone
  stört), (c) Globals/Kommentare/Statusseite/Versions-Header.  Off-Air-Text ohne Produktname setzt
  der Operator in Settings → Streams (erledigt 2026-11-02).
- 🟡 Mounts umbenennen: macht der Operator selbst (Settings → Streams, `icecast.xml`,
  Sender-Website, Verzeichnisse; alte URLs per Icecast-`<alias>` erhalten).
- 🔴 (d) Subdomain: No-Go - hoher Aufwand, der alte Name bleibt in den CT-Logs, die Ähnlichkeit
  ist schwach.
- Grenze: Wer mit dem System arbeitet (DJs, Team), kennt den Produktnamen; Scanner-Datenbanken
  haben die alten Seiten seit dem HTTPS-Start vermutlich erfasst.

### 🟡 lxml 5.4 → 6.1 (neu 2026-11-02, Operator: Defer)

Dependabot-Warnung GHSA-vfmq-68hx-4jfw (XXE über `iterparse()` und `ETCompatXMLParser()` in
der Standardeinstellung).  Uns betrifft sie nicht: das Playout liest nur die lokale
Icecast-Statistik mit `etree.fromstring(..., parser=etree.XMLParser(resolve_entities=False))`
(`history/stats.py`); die Warnung ist auf GitHub als „vulnerable code not used“ geschlossen.
Das Update ist ein Major-Sprung (Pin `lxml>=4.5.0,<6.0.0` in `backend/playout/setup.py`), und
die kompilierte lxml-Bibliothek lässt sich unter Windows nur bei gestopptem PLAYOUT ersetzen.

**Vorbedingungen:** nächste Komponentenrunde oder ein neuer lxml-Fund, der uns betrifft;
Probelauf in einer Wegwerf-venv (`stats_test` + Playout-Suite); Austausch bei gestopptem
PLAYOUT in einem ruhigen Moment, danach Hörerstatistik (`history.stats`) prüfen.

### 🟡 Auto DJ füllt auch die laufende Sendung (neu 2026-10-26, Operator: Defer 2026-10-27)

**Anlass 26.10.:** Operator-Testsendung „rock hour" (Instanz 30685, 22:15–23:08)
blieb leer und lief in `silence_fallback` (ab 22:14:57).  Der
Autoloading-Bau um 21:16:34 ließ die 60:27-Folge aus („0 of 1 items fit"),
weil „Allow last track to exceed time limit" erst um 22:03 gesetzt wurde.
Auto DJ war um 21:16 vermutlich aus; nach dem Einschalten während der
Sendung kam keine Befüllung mehr.
**Ursache:** `AutoDjService::runFillPass()` wählt nur Instanzen mit
`starts > NOW()` und `starts < NOW() + 1 h`, und zwar nur mit „Fill any show"
(`auto_dj_fill_any_show`).  Eine bereits laufende Sendung ist nie Kandidat,
und der Pre-Pass legt nur Sendungen in Kalenderlücken an.  Damit bleibt eine
laufende Sendung, die leer ist oder vorzeitig ausläuft, still bis zur
nächsten Sendung.
**Skizze (Option A aus der Besprechung):** Der Fill-Pass nimmt zusätzlich die
laufende, unmodifizierte Instanz, wenn ab „jetzt" nichts mehr eingeplant ist
und mehr als `FILL_THRESHOLD_SECS` frei bleiben.  Die Auto-DJ-Playlist wird
dann ab „jetzt + Vorlauf" (~30 s, damit der Playout-Abgleich sie rechtzeitig
übernimmt) bis zum Sendungsende angehängt.  Die heutigen Ausschlüsse bleiben:
ungebautes Autoloading, Wiederholung ohne Kopie.  Aufwand ~1 h + Probe an
einer temporären Instanz (Live-Regel 3).
**Vorbedingungen:**
- Bedarf aus dem Betrieb (Operator 2026-10-27: Fall sehr selten).
- Klären, ob absichtlich leere Sendungen (DJ-Login / Line-In ohne Zeilen)
  ausgenommen werden müssen.
- Vorlauf gegen Queue-Ahead und den 2-min-Abgleich festlegen.

### ✅ PHP 8.3 → 8.5 (Operator-Go 2026-10-21, DONE 2026-10-22)

**Ergebnis 2026-10-22:** PHP **8.5.12** NTS x64 (VS17) live seit 08:52 (Tag
`live-2026-10-22`).  SHA256 gegen die offizielle Liste geprüft; `php.ini`
bereinigt (`session.sid_length`/`sid_bits_per_character`/`disable_classes`
auskommentiert, `opcache.enable=0` - Entscheidung: aus wie bisher);
Vorproben mit 8.5 bestanden (CLI/CGI ohne Warnung, alle 11 Erweiterungen,
Lint von 677 Legacy-Dateien ohne Befund, Bootstrap + DB, Show-Formular,
Smart-Block-Formular, gettext DE, HTTPS).  Tausch: 3 verwaiste php-cgi
beendet, Ordner umbenannt, Apache-Start in derselben Pause wie
`SSLUseStapling off`.  Abnahme live: alle php-cgi 8.5.12; Login/REST 401/
live-info/week-info/Player/Feed wie erwartet; 24 Seiten der Navigation 200;
event-feed (215 Sendungen), populate-show-form, show-content-dialog,
builder-feed, Kontextmenü, Metadaten-Editor, Podcast-Suche 200; im Browser
Dashboard, alle Bibliotheks-Tabs, Kalender, Kontextmenü + „Schedule Tracks",
Settings/Streams („Connected"), Upload ohne Konsolenfehler; `legacy.log` und
Apache-Fehlerlogs nach dem Start ohne Fehler, AH02218/AH02604 weg.
`E_STRICT` aus `airtime-boot.php` / `AirtimeLog.php` entfernt; Propel-DSN
trägt Benutzer/Passwort nur im DSN (8.4-Vorrangänderung ohne Wirkung).
Nicht geprüft, weil zustandsändernd: Speichern von Einstellungen, Drag im
Kalender, Upload einer Datei, manuelles Backup - beim nächsten regulären
Gebrauch auf neue `ErrorException` achten.  `legacy.log` einige Tage
beobachten.  Rückfall bleibt `C:\Tools\PHP-8.3.36` (Ordner tauschen +
Apache neu, ~2 min).  Nebenbefund: `library/get-file-metadata` (kein
UI-Aufrufer mehr) bricht mit „Undefined array key MDATA_KEY_ARTWORK_DATA"
ab - unter 8.3 genauso, toter Endpunkt.
Die verwaisten php-cgi sind als eigenes Item unten weitergeführt.

**Ursprünglicher Plan:**

**Anlass:** PHP2Shell (CVE-2026-109618/-109619, 2026-10-21).  Am 21.10. abends
auf **8.3.36** aktualisiert (gleiche Linie, reine Sicherheitskorrekturen) - die
Lücke ist damit zu.  Evaluierung 21.10.: 8.3 bekommt Sicherheitskorrekturen nur
noch bis 31.12.2027 (aktive Pflege endete Ende 2025); 8.4 bis 31.12.2028,
**8.5 bis 31.12.2029**.  8.4 lohnt als Zwischenschritt nicht (gleicher
Testaufwand, 8.5 enthält dessen Änderungen, ein Jahr länger gepflegt, mit .12
ausgereift).
**Bekannte Punkte (aus den offiziellen Inkompatibilitätslisten + Code-Scan):**
- Fehler-Handler (`airtime-boot.php`) schaltet Deprecations ab - die vielen
  neuen Hinweise in ZF1/Propel sind harmlos.  **Neue Warnungen** werden dagegen
  zu `ErrorException` und brechen ab: 8.5 warnt u. a. beim Zerlegen von
  Nicht-Arrays (`[$a, $b] = $x`), bei Float→Int-Casts außerhalb des
  Int-Bereichs und bei NAN-Casts, bei `|` in `$_SESSION`-Schlüsseln,
  `SimpleXML::xpath` ohne Knotenmenge.  Code-Scan fand keine offensichtlichen
  Stellen - finden lässt sich das nur im Betrieb.
- php.ini: `session.sid_length` / `session.sid_bits_per_character` (ab 8.4
  veraltet) und `disable_classes` (in 8.5 entfernt) entfernen; OPcache ist in
  8.5 immer geladen → bewusst `opcache.enable=0` (wie bisher, Edits sofort live)
  oder einschalten (schneller, Edits nach `revalidate_freq` live) - Entscheidung.
- Windows-Build VS17: VC++-Laufzeit 14.44 vorhanden.  `mb_trim` & Co. kommen aus
  dem Symfony-Polyfill mit `function_exists`-Schutz - kein Konflikt.
- `E_STRICT` in `airtime-boot.php` / `AirtimeLog.php` ist ab 8.4 veraltet
  (Deprecation, harmlos) - bei der Gelegenheit entfernen.
- PDO_PGSQL: DSN-Zugangsdaten haben ab 8.4 Vorrang vor Konstruktor-Argumenten -
  Propel-DSN prüfen.
**Ablauf:** Zip + SHA256 nach `C:\Temp\php-update`, neben dem laufenden PHP
nach `C:\Tools\PHP-8.5.x` entpacken, `php.ini` (bereinigt) + `cacert.pem`
übernehmen, CLI-Proben (Bootstrap + DB, Show-Formular, gettext, HTTPS) mit
umgelenktem `extension_dir`; dann Apache stoppen, verwaiste `php-cgi.exe`
beenden (siehe unten), Ordner tauschen, Apache starten, Testdurchlauf:
Kalender (Formular, Schedule Tracks, Drag), Bibliothek (Suche, Kontextmenüs,
Playlist/Block-Editor), Upload/Import, Podcasts, Import/Export, Einstellungen
speichern, Backup (manuell), REST/Widgets, Login; `legacy.log` auf neue
`ErrorException` beobachten (einige Tage).  **Rückfall:** Ordner zurücktauschen
(`C:\Tools\PHP-8.3.36` bleibt liegen) + Apache neu starten, ~2 min.
Danach `docs/operator/COMPONENTS.md`, INSTALL_APACHE, CHANGELOG.
**Nebenbefund 21.10.:** nach Apache-Neustarts bleiben `php-cgi.exe`-Prozesse
als Waisen liegen (10 Stück, ältester vom 08.10., Elternprozess weg) - sie
bedienen nichts mehr, halten aber Speicher und Dateisperren auf
`C:\Tools\PHP`.  Vermutlich der NSSM-Stopp-Timeout (siehe Legacy-i18n-Notiz).
Beim Update mit beenden; dauerhafte Lösung (Stop-Methode / Aufräumen beim
Dienststart) mitprüfen.
**Mitnehmen (Operator 21.10.):** `SSLUseStapling off` in
`infra/apache/rastatime-https.conf` (Zeile 45, dazu `SSLStaplingCache`).
Seit der Zertifikatserneuerung am 18.10. meldet Apache bei jedem Start
AH02218/AH02604 ("no OCSP URI in certificate") - Let's Encrypt schreibt
keine OCSP-Adresse mehr ins Zertifikat, Stapling ist damit wirkungslos;
HTTPS selbst funktioniert.  `httpd -t` vor dem Neustart, danach
`https-error-*.log` ohne die Meldungen.

### ✅ Verwaiste php-cgi.exe nach Apache-Stopp (neu 2026-10-22, Operator-Go (a), DONE 2026-10-22)

**Ergebnis:** (a) wie geplant ging nicht - NSSM 2.24 (2014) kennt weder
`AppEvents` noch `AppKillProcessTree` (kamen erst mit den 2.24-101-Vorabversionen).
Operator-Entscheidung stattdessen: Aufgabe **RASTATIME-PhpCgiReaper** (SYSTEM),
ausgelöst von den NSSM-Ereignissen 1040 (START/STOP-Control) und 1008 (httpd
gestartet, auch nach Absturz-Neustart) von RASTATIME-APACHE im
Anwendungsprotokoll; Skript `infra/scripts/rt-php-cgi-reaper.ps1` wartet, bis der
Dienst nicht mehr *Pending ist, und beendet nur php-cgi.exe aus `C:\Tools\PHP`
ohne lebenden httpd-Elternprozess (Log `logs/php-cgi-reaper.log`), Registrierung
`infra/scripts/register-php-cgi-reaper.ps1`, INSTALL_APACHE §5.1.  Tests:
künstliche Waise (php-cgi -b, Elternprozess beendet) abgeräumt, laufende Worker
unberührt; der Stopp/Start 09:26-09:29 löste NICHT aus - Ursache `<ValueQueries>`
(Data[2] an das Skript): mit ihnen feuert der Auslöser hier nie; ohne sie lösten
drei markierte Test-Ereignisse (Quelle nssm, 1040 „TRIGGERTEST", 09:32-09:33 im
Anwendungsprotokoll - keine echten Stopps) aus und räumten die zwei Waisen des
Stopps um 09:26 ab.  **Abnahme an echten Stopps 10:18/10:19 bestanden:** je ein
Lauf beim STOP (wartete bis Stopped, 10:19:04 / 10:19:32) und je zwei beim
START/Started; Waisen gab es diesmal keine (mit 5 s Ctrl+C-Wartezeit lebt der
httpd-Kindprozess beim harten Beenden noch, NSSM erwischt den ganzen Baum).

**Befund:** Nach jedem `nssm stop RASTATIME-APACHE` bleiben php-cgi.exe-Prozesse
mit totem Elternprozess liegen (21.10.: 10 Stück seit 08.10.; 22.10.: 3).  Sie
bedienen nichts, halten aber Speicher und Dateisperren auf `C:\Tools\PHP`
(Ordnertausch scheitert) und die alte `php.ini`.  Ursache: NSSM schickt
Ctrl+C, der httpd-Kindprozess beendet sich sauber, seine php-cgi-Kinder nicht;
NSSMs Prozessbaum-Kill (`AppKillProcessTree`, Standard an) läuft über die
Eltern-PID und findet sie nicht mehr, weil der Elternprozess schon weg ist.
**Optionen:** (a) NSSM-Hook `AppEvents Stop/Post` + `Start/Pre` mit einem
kleinen Repo-Skript, das php-cgi.exe aus `C:\Tools\PHP` ohne lebenden
Elternprozess beendet (deckt Stopp, Neustart und Absturz ab; `nssm set` durch
den Operator); (b) nur `Start/Pre` (räumt beim nächsten Start auf, Waisen
leben bis dahin); (c) Aufräumen im nächtlichen Log-Janitor 03:50 (keine
NSSM-Änderung, Waisen bis zu 24 h); (d) so lassen und nur bei PHP-Updates
manuell beenden (Stand heute).  Empfehlung (a).  Entscheidung Operator.

### ✅ Apache-Stopp dauert 30 s (neu 2026-10-22, Operator-Go A + D, DONE 2026-10-22)

**Ergebnis:** Evaluierung 22.10.: Ctrl+C von NSSM führt hier nicht zu einem
geordneten Herunterfahren - direkt danach verstummt das Access-Log (das
Dashboard fragt alle 2 s), httpd lebt aber bis zum Timeout weiter und wird dann
hart beendet; die 30 s waren reine Wartezeit.  Umgesetzt: **(A)**
`AppStopMethodConsole` 30000 → 5000 (`nssm set`, Wert des Installationsskripts;
NSSM liest ihn beim Stopp, griff sofort); **(D)**
`infra/scripts/rt-apache-restart.ps1` (`httpd -t` vorab - kaputte Konfig stoppt
nichts, Exit 2; Stopp und Warten auf Stopped; Waisen melden/beenden; Start und
Warten auf Running; Login 200 über 127.0.0.1; `-StopOnly`/`-StartOnly` für
PHP-Updates; Log `logs/apache-restart.log`), INSTALL_APACHE §5.2/§6, COMPONENTS.
Abnahme 10:18/10:19 (Operator, zwei Läufe): Stopp 12,8 s / 10,5 s statt ~31 s,
Gesamtneustart 19,5 s / 17,3 s, Login 200, keine Waisen.  Die restlichen ~5 s
über dem Ctrl+C-Timeout sind vermutlich NSSMs nächste Stoppmethode (WM_CLOSE,
`AppStopMethodWindow` 5000) - siehe 🟡 „Geordneter Apache-Stopp".

**Befund (vorher):** Jeder `nssm stop RASTATIME-APACHE` dauert rund 30 s (22.10.:
08:49:40 → 08:50:11, 09:26:49 → 09:27:20).  NSSM schickt Ctrl+C, wartet die
volle Zeit (`kill_console() has waited 20000 of 30000 milliseconds`) und
beendet dann den httpd-Elternprozess hart; Apache selbst loggt keinen
Shutdown (kein „Received shutdown signal" in `http-error-*.log`) - Ctrl+C
kommt offenbar nicht als geordnetes Herunterfahren an.  In der Registry steht
`AppStopMethodConsole = 30000` (Window/Threads 5000), `install-apache.ps1`
setzt aber 5000 für alle drei - woher die 30000 kommen, ist offen (kein
Commit im Repo, keine Doku).  Folgen: 30 s Weboberfläche weg
je Neustart; ein `nssm start` in dieser Zeit scheitert mit „Es wird bereits
eine Instanz des Dienstes ausgeführt" (22.10. 09:27, Apache blieb danach
gestoppt, bis der Operator erneut startete).  **Zu prüfen:** warum httpd das
Ctrl+C ignoriert (Konsole von NSSM, `AppNoConsole`, mpm_winnt-Handler), ob
`httpd -k stop`/Shutdown-Ereignis sauberer wäre, Wert 5000 vs. 30000, Wirkung
auf die php-cgi-Waisen.  Evaluierung vor Umbau.

### 🔴 Geordneter Apache-Stopp (Option B, neu 2026-10-22) - Hold (Operator 2026-10-28: kein Go)
**Operator 2026-10-28:** kein Go; die Dauer eines Apache-Neustarts ist nicht entscheidend. Waisen räumt der
RASTATIME-PhpCgiReaper ab, das Neustart-Skript (Option D) wartet auf den echten Stopp. Nur auf Operator-Wunsch wieder aufnehmen.


**Ziel:** Apache beim Dienst-Stopp geordnet herunterfahren (laufende Anfragen
beenden, Shutdown im Fehlerlog, php-cgi über mod_fcgid beendet) statt nach
dem Ctrl+C-Timeout hart.  **Fakten 22.10.:** `AppNoConsole = 1` für alle
NSSM-Dienste (Installationsskripte, SERVICE_TOPOLOGY); nach dem Ctrl+C keine
Access-Log-Zeile mehr, kein Shutdown im Fehlerlog (rotatelogs bekommt das
Ctrl+C vermutlich mit und stirbt), NSSM-stderr-Mitschrift leer (httpd lenkt
stderr nach dem Start ins Fehlerlog); beim Stopp 10:19:22 meldete NSSM für den
Prozessbaum den Exit-Code 0xC000013A (STATUS_CONTROL_C_EXIT), beim Stopp
10:18:51 Exit-Code 0; Stopp mit 5000 ms dauert 10,5-12,8 s.
**Vorbedingung:** temporäre Probe-Instanz in einem ruhigen Fenster (Live-Regel
3) - Wegwerf-NSSM-Dienst `RASTATIME-APACHE-PROBE` auf 127.0.0.1:18080 mit
Minimal-Konfiguration + php-cgi, Varianten wie live / `AppNoConsole = 0` /
`AppStopMethodSkip = 1` (kein Ctrl+C) / `AppStopMethodSkip = 6` (kein
WM_CLOSE/WM_QUIT - spart vermutlich die zweiten 5 s), je Stopp-Dauer, letzte
bediente Anfrage, Shutdown-Zeilen, Waisen; danach Dienst entfernen.  Aufwand
~1-1,5 h.  Nutzen klein (Apache-Neustarts selten und gewollt, Waisen räumt
RASTATIME-PhpCgiReaper ab).

### ✅ PHP → Playout-Benachrichtigung läuft in den 2-s-Timeout (neu 2026-10-22, Operator-Go 1 + 2 + 3, DONE 2026-10-22)

**Abnahme 2026-10-22:** PLAYOUT-Neustart 11:16:37 durch den Operator (aktivierte
auch `bb86f84`; `rastatime.liq` hatte sich geändert → geplanter
Liquidsoap-Neustart an der Titelgrenze, 4,9 s, Einstieg bei +112,8 s).
`/reload-schedule` antwortet in 1,5 ms; drei schnelle Aufrufe → zwei Refreshes
(„queued behind the running refresh").  Abruf im Playout 1,9-3,0 s statt
5,1 s direkt vor dem Neustart (das Fenster wuchs bis Mittag auf 36 Zeilen /
6 Instanzen: neuer Code ~2 s / 50 Anfragen, alter 4,6 s / 109).  Operator-Probe
„Climate Corner" 15 min kürzer + 15 min verschoben (11:25:27, 11:26:02): zwei
Reloads, „refresh done in 2,52 / 2,73 s", kein WARN/ERR im `legacy.log`.

**Ergebnis:** Ursache gemessen: `get_schedule` holte je Zeile Instanz und
Sendung einzeln (30 Zeilen aus 5 Instanzen = 91 API-Anfragen, 3,6 s; seit dem
19.10. mehr Zeilen im 24-h-Fenster → Median 3-5 s, Spitzen 19 s).  Gebaut
(§23.70): **(1)** `/reload-schedule` antwortet sofort `200 ok`, Refresh und
Preflight-Rescan laufen auf zusammenfassenden Hintergrund-Runnern
(`_CoalescingRunner`); **(2)** `get_schedule` holt jede Instanz/Sendung einmal
pro Abruf (Kopie je Zeile) - live gemessen 35 statt 91 Anfragen, ~1,3 s statt
~3,6 s; **(3)** `error_clear_last()` nach dem unterdrückten Fehlschlag in
`RabbitMq.php` (kein doppeltes ERR mehr) - **live sofort**.  Tests: Paket-Suite
819 bestanden (vorher 812, +7 neu).  **Offen:** PLAYOUT-Neustart in einem
ruhigen Fenster (aktiviert 1 + 2, dazu `bb86f84` Line-In-Vorlauf 15 s vom
21.10.), dann Abnahme: Kalender-Änderung → kein WARN/ERR im `legacy.log`,
Playout-Log „refresh done in ~1-2 s", bei mehreren Änderungen „queued behind
the running refresh".

**Befund:** `NotifyPlayoutScheduleChanged` (`RabbitMq.php:48`, `file_get_contents`
mit 2 s Timeout auf `http://127.0.0.1:8770/reload-schedule`) läuft seit dem
19.10. fast immer in den Timeout: 19.10. 38, 20.10. 112 von 127, 21.10. 140 von
145.  Playout empfängt den Aufruf, lädt den Sendeplan aber **vor** der Antwort
neu (`fetch 2,7-5,0 s` vom API), PHP gibt nach 2 s auf.  Der Reload passiert
trotzdem - Wirkung: jede Kalender-/Show-Änderung wartet ~2 s länger, je ein
WARN + ERR („Failed to open stream: HTTP request failed!") im `legacy.log`.
Unabhängig von PHP 8.5 (07:34 noch unter 8.3.36, Häufung seit 19.10.).
**Zu prüfen:** Playout-Endpunkt sofort antworten lassen und den Reload im
Hintergrund ausführen (Entprellen mehrerer Aufrufe), warum der Schedule-Abruf
seit dem 19.10. 2,7-5 s braucht (Kalenderumfang? Wiederholungs-Kopien?),
ob die ERR-Zeile aus dem `@`-unterdrückten Aufruf überhaupt ins Log gehört.
Evaluierung vor Umbau.

### ✅ Live-Readiness: RASTATIME dauerhaft auf dieser Maschine (Operator-Entscheidung 2026-10-03, KOMPLETT 2026-10-06)

**Stand 2026-10-23 (Aufräum-Durchgang):** 17a Windows-Härtung, 17b Live-Regeln, DJ-Login, HTTPS (Weg A, 2026-10-06), Brute-Force-Schutz (a)(b)(c) und Testplan sind abgenommen; siehe Arbeitsreihenfolge Punkt 17.  Offen nur noch die Punkte der Tabelle „Stand vor dem Live-Betrieb".

**Entscheidung:** Keine Neuinstallation.  Befund 2026-10-03: alle zehn Dienste
laufen mit Starttyp Automatisch (kommen nach Stromausfall ohne Anmeldung hoch),
23 Tage Laufzeit, Liquidsoap-Neustart alle 7 Tage aktiv, Backup nächtlich 03:30
nach `D:\backups` (03.10. OK: DB-ZIP + Medienspiegel 2 523 Dateien / 7,9 GB),
C: 868 GB / D: 1,68 TB frei, DB 23 MB, Arbeitsbaum sauber.  Eine Neuinstallation
nach Runbook ergäbe denselben Stand ohne die gerätespezifischen Funde (Tascam per
Name, MME-Feeder, Defender-Ausnahmen, Icecast-Fallback-Mounts, CA-Bundle).

**Nicht gewollt (Operator):** Test-Sendungen jetzt per Skript räumen.  Stattdessen
werden **kurz vor dem Live-Gang alle vergangenen Sendungen gelöscht** (Operator,
über die UI / ein dann vorbereitetes Skript) — als Vorbereitungs-Schritt hier
notiert, kein Feature.

**Reihenfolge (Operator):** 17a → 17b → DJ-Login-Live-Abnahme, Line-In-Feeder-
Latenz, Internet-Erreichbarkeit (Punkt 16), Testplan (Punkt 14) → 17c zuletzt.

**17a · Windows-Härtung für 24/7** — Operator-Vorgaben 2026-10-03.
**Stand 2026-10-03:** Runbook `docs/operator/WINDOWS_24_7.md` geschrieben (Befund,
Befehle für Update-Richtlinie / Autologon / Energie, BIOS-Hinweise, Verifikation,
Test-Neustart, Rollback).  Befund: keine Update-Richtlinie, Autologon aus,
„Windows Hello erforderlich" an (`DevicePasswordLessBuildVersion = 2`), Schnellstart
aus, Standby/Ruhezustand nie, Display 15 min, USB-Selective-Suspend Standard.
**Gesetzt und verifiziert 2026-10-03 (Operator, erhöhte Shell; Verifikation lesend):**
Update-Richtlinie `AUOptions 2 / NoAutoUpdate 0 / NoAutoRebootWithLoggedOnUsers 1 /
AlwaysAutoRebootAtScheduledTime 0 / ExcludeWUDriversInQualityUpdate 1`, „neueste
Updates sofort" aus; Autologon per Sysinternals Autologon64 (`AutoAdminLogon 1`,
Benutzer `studio`, kein Klartext-Kennwort in der Registry), Hello-Pflicht aus
(`DevicePasswordLessBuildVersion 0`); Ruhezustand weg (`hiberfil.sys` fehlt,
`powercfg /a` ohne Ruhezustand), USB-Selective-Suspend und PCIe-Link-Power aus,
Standby weiterhin nie.  Nicht gesetzt (optional): Sperre nach Anmeldung.
**Test-Neustart 2026-10-03 19:05 — bestanden.** Der Operator startete über die
Windows-Update-Benachrichtigung neu; dabei liefen die **vor** der Richtlinie bereits
heruntergeladenen Updates durch (Intel-PMT-Treiber 19:05, KB5129195 fertig 19:09 nach
einem zweiten, von TrustedInstaller ausgelösten Neustart 19:06:23 → Boot 19:07:00).
Beide Boots ohne Eingriff: `studio` automatisch angemeldet (Konsolensitzung 19:07),
alle zehn Dienste 88 s nach dem Boot *Running*, PLAYOUT löst den Tascam per Name
(PortAudio 3 MME), Liquidsoap-Telnet 19:07:15, Stereo Tool lizenziert, Icecast-Mounts
mit Off-Air-Text, Preflight ohne Warnung, kein weiterer Neustart ausstehend, Build
26200.9457.  Nebenbefund: `logs/playout-stderr.log` wird von nssm nie rotiert und
zeigt noch Tracebacks vom 10.09. (NameError, längst behoben `c8b4818`) — in den
Janitor aufnehmen (💡).  BIOS „Power on after power loss" vom Operator gesetzt
(2026-10-03).  **17a abgeschlossen.**
- Windows darf **nie selbständig neu starten**, Updates werden **nicht automatisch
  installiert** (Installation nur manuell im Wartungsfenster nach dem 03:30-Backup).
  Befund: keine Update-Richtlinie gesetzt (`HKLM\SOFTWARE\Policies\Microsoft\
  Windows\WindowsUpdate\AU` leer).  Weg: Richtlinie `NoAutoUpdate = 1` (oder
  `AUOptions = 2` „nur benachrichtigen") + `NoAutoRebootWithLoggedOnUsers = 1`,
  zusätzlich in Einstellungen → Windows Update → „Updates so schnell wie möglich
  erhalten" aus und Nutzungszeit setzen.  Systemeinstellung → **Operator setzt sie
  selbst** (erhöhte Shell nötig; Sicherheits-/Systemeinstellungen ändert nur der Operator),
  ich liefere die Befehle und prüfe danach die Registry.
- **Automatische Anmeldung** eines Benutzers bei jedem Neustart (für Tascam/MME-
  Audio-Endpunkte und die Desktop-Werkzeuge; die Dienste selbst brauchen keine
  Anmeldung).  Weg: Sysinternals **Autologon** (speichert das Kennwort verschlüsselt
  als LSA-Secret) statt Klartext-`DefaultPassword` in der Registry; vorher
  `netplwiz` → „Benutzer müssen … eingeben" abwählen, falls Windows Hello das
  blockiert.  Kennwort tippt der Operator — nie in einer Sitzung mit mir.
- Dazu einmal prüfen: BIOS „Power on after power loss", Energieoptionen (kein
  Ruhezustand, Display-Schlaf lässt den DELL-HD-Audio-Endpunkt verschwinden — siehe
  Tascam-Lore), Bildschirmsperre vs. laufende Audio-Endpunkte.
- Abnahme: Registry-Werte lesen, Testneustart in einem Sendefenster, Dienste und
  Audio-Endpunkte nach dem Neustart ohne Eingriff da.

**17b · Entwicklungsregeln auf der Produktionsmaschine** (Operator: „sehr gut"):
Die App läuft direkt aus dem Git-Checkout `C:\RASTATIME`, jede Änderung ist sofort
live.  Regeln ab sofort:
1. Vor jedem Live-Eingriff ein `git tag` als Rückfallpunkt (`live-YYYY-MM-DD`),
   Rollback = `git checkout <tag>` + betroffene Dienste neu starten.
2. Kein unkommittierter Stand über Nacht; `git status` am Sitzungsende leer.
3. Riskante Umbauten nur in ruhigen Sendefenstern, Proben an temporären Instanzen
   (`ap_fill_test.php --live`, `move_probe.php`, Crossfade-Probe), nie an echten
   Sendungen.
4. Migrationen (API `manage.py migrate`) nur mit frischem Backup (03:30 oder
   manuell per UI) und außerhalb von Sendungsgrenzen.
Diese Regeln stehen seit 2026-10-03 in den Projektregeln; erster Rückfallpunkt
`live-2026-10-03` gesetzt (Operator-Go 2026-10-03).  **17b in Kraft.**
Alternative für später: zweiter Rechner als Entwicklungsumgebung (Anschaffung).

**17c · Produktions-Passwörter (zuletzt, direkt vor dem Live-Gang):** Admin-Konto,
DB-Passwort (`config/rastatime.conf` + Dienste neu starten), Icecast-Source-/Admin-
Passwort (`C:\Tools\Icecast\icecast.xml` + Streams-Einstellungen), statisches
DJ-Rückfallpasswort (Settings → Streams), RabbitMQ-Benutzer.  Operator setzt die
Werte, ich liefere die Stellen-Liste und prüfe anschließend Stream, DJ-Login und
Backup-Lauf.

**Erster Durchlauf des lesenden Teils von TEST_PLAN A (2026-10-06 13:00–13:15): alles
grün** — A1.1/1.3/1.4/1.5, A2.1 (Sendungsstarts +58…+169 ms), A2.3, A2.4 (0,05 s frei),
A2.5 (0 Abweichungen), A2.6, A2.8 (ALL OK), A3.2 (no-show nicht gezählt), A3.3 (5 ×
falsch → 15 min, Entsperren per rt-blocks.ps1), A4.1–A4.7, A5.1 (11. Versuch 429),
A5.2, A5.3 (Trockenlauf 24 h: 10 Scanner; 10-min-Fenster im Echtlauf bisher 0 →
Fenster evtl. auf 60 min), A5.4 (Secrets custom; Passwörter in rastatime.conf nur
teilweise in Anführungszeichen), A6.1/6.3/6.4.  Offen für den Operator: A1.2, A2.2,
A2.7, A2.9, A3.1/3.4/3.5/3.6, A4.1 vom Mobilfunk, A6.2.
**Live-Readiness abgeschlossen 2026-10-06:** 17a ✅, 17b ✅, DJ-Login ✅, Line-In ✅ (war
erledigt), Internet via HTTPS ✅ (Punkt 16), Brute-Force-Schutz (a)(b)(c) ✅, Testplan ✅
(Punkt 14), 17c Passwörter ✅ (vorgezogen in Stufe 0).  Offen nur noch das Löschen der
vergangenen Sendungen kurz vor dem Live-Gang (Operator) und 💡 2FA/Allowlist.

**Danach (gemäß Reihenfolge):** ✅ DJ-Login-Live-Abnahme (2026-10-03 19:44–19:50,
Host-Login `djuser` per UI-Login an Testshow 2315: vor Sendebeginn abgelehnt,
Login → `scheduled -> show` 17 ms, sauberes Trennen → Timeout 5 s → Resume +76,2 s,
falsches Passwort abgelehnt, harter Abbruch → ECONNRESET → Resume +124,7 s; damit
Master-, Custom- und Host-Login live abgenommen — Details im Item „DJ-Logins"),
✅ Line-In-Feeder-Latenz / stabile Keys — bei der Durchsicht 2026-10-03 als
bereits erledigt erkannt (der Eintrag stammte aus einer veralteten Memory-Zeile):
Startlücke 6 → 2 s bzw. 0,15 s vorgewärmt (Paket 2026-09-04, Item „Line-In-
Startlücke"), Event-Keys mit Identität (Option B, 2026-09-10).  Übrig ist nur die
systembedingte Durchlauf-Latenz der Kette (Feeder → ffmpeg → http → 2-s-Puffer →
Bus → Encoder → Icecast, ~2–3 s bis zum Stream): kein Mangel, sondern der Grund,
warum DJs über das Pult und nie über den Stream abhören.  Kein Handlungsbedarf.
Internet-Erreichbarkeit (Punkt 16, Evaluierung offen), Testplan erstellen
(Punkt 14 → wird die Live-Readiness-Checkliste).

---

### ✅ Marke: „libretime" → „rastatime" in Bezeichnern (Stufe B) — LIVE 2026-10-29 14:16, Phase 2 (Brücke entfernt) 2026-11-01 (evaluiert 2026-10-03, gekoppelt an GitHub 2026-10-28)

**Stand 2026-10-29 (Operator-Go, GitHub-Phase 1):** Repo-Teil gebaut - fünf Pakete `rastatime_*` (git mv +
Sweep über 328 Dateien), Distributionen/Kommandos `rastatime-*`, Präfix `RASTATIME_`, `config/rastatime.conf`,
gettext-Domäne `rastatime`, PHP-Klassen `Rastatime_*`, Session-Namespace `rastatime`, `wavesurfer/rastatime.js`.
**Brücke (Operator: fünf Tage, bis 2026-11-03; am 2026-10-29 auf 2026-11-01/02 vorgezogen):** Stub-Pakete `backend/shared/libretime_*` + Meta-Path-Finder
`rastatime_shared.compat.legacy_names` (gleiche Modulobjekte, `-m libretime_*` und `DJANGO_SETTINGS_MODULE` alt
laufen), Konfig-Loader/Click/PHP lesen `LIBRETIME_*` nach `RASTATIME_*`, `libretime.conf` gilt neben fehlender
`rastatime.conf`, alte Konsolen-Kommandos als zweite Entry-Points.  Suiten grün (api 195, playout 845, unit 739,
shared inkl. Brücken-Tests).  **Außerhalb des Repos (Umschalt-Skript `C:\Temp\optd\stufe_b_switch.ps1`, Operator,
ruhiges Fenster):** Dienste stoppen, `rastatime-analyzer` neu installieren (EXE war gesperrt), vier Pfad-Junctions
entfernen (überbrücken bis dahin die laufenden Prozesse), nssm-Parameter API/PLAYOUT/ANALYZER/WORKER,
`libretime.conf` löschen (Kopie `rastatime.conf` liegt), Dienste starten.  **Phase 2 ab 2026-11-01/02:** Stubs,
Finder, Legacy-Präfix, zweite Entry-Points, PHP-Fallbacks, `.gitignore`-Zeile `config/libretime.conf` entfernen.
**Umgeschaltet 2026-10-29 14:12–14:16:** die vier Python-Dienste laufen mit `rastatime_*`-Modulen, `rastatime-analyzer.exe` und `RASTATIME_CONFIG_FILEPATH=…
astatime.conf`; Junctions entfernt, `libretime.conf` gelöscht (hash-gleich).  Liquidsoap startete planmäßig am Titelende neu (gerendertes Skript änderte nur Kommentarzeilen, Aufhol-Seek +119,9 s); `standby.liq` ebenso nur Kommentare, STANDBY-Neustart nicht nötig.  Das Skript brach zweimal ab (TimeSpan-Literal `00:00:60`; natives stderr unter `2>&1` wird in PowerShell 5.1 zum Abbruchfehler), Schritte 2a–4 von Hand; Skript als Protokoll korrigiert.
**Inventur + Instrumentierung 2026-10-29 nachmittags (Operator-Go):** kein geplanter Task, keine
Umgebungsvariable, keine Apache-Direktive, kein weiterer Dienst zeigt auf alte Namen; Analyzer-Retry-Queue
leer; 25 Probe-Werkzeuge in `C:\Temp\optd` auf neue Namen gezogen (Sicherung `_pre_stage_b_sweep/`).
Die Brücke meldet jetzt jede Nutzung: Python-Finder `legacy name used (stage B bridge)` mit Aufrufer
(stderr/Dienstlog), Konfig-Loader `legacy environment used` (Variablennamen), PHP `stage B bridge` im
Apache-Fehlerlog `logs/http-error-*.log`.  **Go für Phase 2 = null Treffer** nach einer Nacht (Backup 03:30,
Janitor 03:50, 04:00-Fenster) und dem Wochenende: PowerShell `Select-String -Path C:\RASTATIME\logs\*.log -Pattern "stage B bridge" -List` ohne Ausgabe (Git-Bash: `grep -l "stage B bridge" logs/*.log`).  Phase 2 am
**2026-11-01 oder 2026-11-02** (Operator 2026-10-29); Rückfall danach nur `git revert` + Neustart.
**Phase 2 erledigt 2026-11-01 (Operator-Go nach dem Log-Check):** `Select-String` über alle Logs ohne Treffer
(29.10. 14:16 bis 01.11. 09:30, drei Nächte, Backup/Janitor/Wochenende), Dienst-Logs fehlerfrei.  Entfernt:
Stubs, `rastatime_shared.compat`, `LEGACY_ENV_PREFIX` + `report_legacy_env()`, zweite Click-Variable,
`LIBRETIME_*`-Rückfälle in Python und PHP, `libretime-*`-Entry-Points + `find_packages`-Ausschluss,
`.gitignore`-Zeile, Brücken-Tests; UPGRADE.md beschreibt den harten Schnitt.  Suiten grün (api 195,
playout 845, unit 739, shared 36); Login 200 (PHP sofort live).  **Neustart der vier Python-Dienste durch den
Operator 2026-11-01 10:25–10:26 (abgenommen 10:30):** alle Running, API-Health und Login 200, Liquidsoap nahm
den laufenden Titel per Catch-up wieder auf, drei Icecast-Mounts senden, Analyzer neu installiert (`pip show`
findet die Distribution, die EXE war im ersten Lauf gesperrt) und an RabbitMQ verbunden, `PYTHONUTF8=1` jetzt
auch bei PLAYOUT/ANALYZER/WORKER (Nebenbefund: PLAYOUT-stderr war cp1252, 103 Logging-Fehler bei
Sonderzeichen-Pfaden), keine Fehlerzeile in den acht Dienst-Logs, kein Brücken-Treffer.
Rückfall: `git revert 73be94d8` + Neustart.  Tag `live-2026-11-01` davor.

**Operator 2026-10-28:** Stufe B wird **Vorbedingung des GitHub-Themas** (Abschnitt „Veröffentlichung auf
GitHub, Releases, Update-Weg", Stufe 0) und erst dort angegangen; bis dahin Defer, nicht erneut vorschlagen.
Begründung: der Nutzen ist nach innen gerichtet und für den Operator unsichtbar; real wird er erst, wenn fremde
Entwickler Paketnamen, Kommandos und Konfigdatei sehen (`rastatime_api` neben dem Produktnamen RASTATIME wirkt wie
eine halbe Umbenennung).  Zählung 2026-10-28 (ohne Vendor/Upstream): backend/api 354 Dateien / 971 Treffer,
backend/playout 229 / 572, analyzer + shared 73 / 182, frontend/legacy 65 / 175, tests 56 / 181, infra + config +
scripts 17 / 107, docs 81 / 494 - überwiegend Import-Pfade, Umgebungsvariablen und der Konfigdateiname.
**Vorgehen bei Wiederaufnahme (ersetzt den Stack-Stopp):** Übergangsbrücken statt eines Schnitts - (1) Pakete
umbenennen, unter den alten Namen schlanke Alias-Module, nssm-Parameter danach einzeln nachziehen; (2) Konfig-Loader
nimmt `RASTATIME_` vor `LIBRETIME_` an, Dienste bekommen die neue Variable, die alte fällt eine Woche später;
(3) Konfigdatei unter neuem Namen, alter Name als Verweis für die Übergangszeit; (4) gettext-Domäne und PHP-Klassen
zuletzt (repo-intern, per Lint und Probe-Skript prüfbar); (5) Brücken nach einer ruhigen Woche entfernen.  Aufwand
weiter ≈ 1 Arbeitstag + Beobachtungswoche; Fehlerbild sinkt von „Dienst startet nicht" auf „ein Dienst meldet beim
Neustart einen Fehler, der alte Name trägt weiter".

**Befund 2026-10-03:** 483 Dateien / 4 962 Treffer im Repo (ohne Upstream-Kopien
und `vendor/`: 388 / 2 214); 348 Pfade tragen den Namen (fünf Python-Pakete).
Datenbank sauber (keine Tabelle, kein `cc_pref`-Schlüssel, Django-App-Labels kurz).
Drei Klassen: **A kosmetisch** (~70 %) — ✅ **erledigt 2026-10-03** (Stufe A, siehe
CHANGELOG: Produktname-Konstanten, UI-Strings, Kataloge, Willkommens-Dialog,
Backend-`verbose_name`/Titel/Beschreibungen, produktbezogene Kommentare);
**B Bezeichner mit Laufzeitbindung** (~25 %) — dieses Item; **C tabu** (~5 %) —
🔴 nie: Composer-Paket `libretime/propel1` (Vendor-Pfad/Autoloader), Upstream-
Referenzkopien `docs/upstream` + `infra/upstream`, Lizenz/Attribution (AGPL-Fork),
Upstream-URLs, Herkunfts-Erwähnungen in Doku/History.

**Stufe B umfasst:** Paketnamen `rastatime_api`, `rastatime_playout`,
`rastatime_analyzer`, `rastatime_shared`, `rastatime_api_client` (Import-Pfade,
`setup.py`-Namen + Entry-Points `libretime-*.exe`, `INSTALLED_APPS`, `ROOT_URLCONF`,
`DJANGO_SETTINGS_MODULE`), 15 Umgebungsvariablen `RASTATIME_*`
(`RASTATIME_CONFIG_FILEPATH` 79×, Präfix in `rastatime_shared/config/_base.py`),
Konfigdatei `config/rastatime.conf` (+ `.example`), gettext-Domäne `libretime`
(+ `.po/.mo`-Dateinamen, `Makefile`, `Locale.php`), PHP-Klassen
`Rastatime_Auth_Adaptor_*`, `Rastatime_Model_FreeIpa`, `RastatimeFileNotFoundException`,
Session-Namespace `libretime` (`Auth.php`), systemd-Units (Linux-Reste),
CI-Workflows, Linux-User `libretime`.  Außerhalb des Repos: vier nssm-Dienste
(`-m rastatime_playout`, `DJANGO_SETTINGS_MODULE`, `RASTATIME_CONFIG_FILEPATH`,
`rastatime-analyzer.exe`), Editable-Installationen im `.venv` (5 Finder, 4 EXEs),
`rastatime.liq` / `standby.liq` (6 Treffer), Apache/Icecast nur Kommentare.
Präzedenz: `rastatime_worker` (bereits umbenannt, `install-worker.ps1`).

**Risiko:** ein vergessener Treffer in einem Dienstparameter = Dienst startet nicht
= Sendeausfall.  Nutzen rein ästhetisch (saubere Fork-Identität für Entwickler);
für Operatoren unsichtbar.

**Vorbedingungen für ein Go:** Live-Readiness 17a + 17b erledigt; Wartungsfenster
außerhalb des Programms (Stack-Stopp 15–30 min); frisches Backup; `git tag` +
gesicherte nssm-Parameter als Rollback; danach Volltest aller Dienste und ein
Tag Beobachtung.  Aufwand ≈ 1 Arbeitstag.  Alternativ bewusst **nie** — Operator-
Entscheidung bei Fälligkeit.

---

### ✅ Ausgangs-Processing mit Stereo Tool, optional (Operator-Entscheidung C 2026-10-02 — LIVE seit 2026-10-02 17:20, Preset `8565bfa` 2026-10-21)

**Stand 2026-10-23 (Aufräum-Durchgang):** Lizenz eingetragen, Repo-Preset „R128 transparent" (`config/stereotool/rastatime-r128-transparent.sts`, nur True-Peak-Limiter −1 dBTP, kein AGC) gebaut und vom Operator eingetragen (2026-10-21).
**Stream-Messung 2026-10-23 (ffmpeg ebur128 am MP3-Mount, nach dem Neustart 18:01 mit gültiger Lizenz):**
18:16–18:19 (3 min, „Channel Special", Titelwechsel im Fenster) −24,1 LUFS / LRA 8,0 / TP −11,2 dBTP;
18:19–18:24 (5 min, „Like It or Not" + „When the Gun Draws", beide R128-normalisiert) **−22,8 LUFS** / LRA 10,6 /
TP −11,5 dBTP.  Die Kette ist damit transparent bestätigt (Titel-Gain führt zu −23 ± 1 LUFS am Stream), der
−1-dBTP-Limiter greift bei dieser Quelle nie (Spitzen liegen 10 dB darunter) und wurde nur im Offline-Harness
(21.10.) nachgewiesen.  BBC-Webstream 19:01–19:06 (5 min, Input Gain −2 dB): −22,9 LUFS / LRA 4,9 / TP −7,5 dBTP
- auch die lauteste Alltagsquelle bleibt 6 dB unter der Decke; alle drei Quellenarten (Datei, Line-In, Webstream)
liegen damit am Stream bei −23 ± 1 LUFS.  Logs
`C:/Temp/optd/st_stream_measure*_2026-10-23.log`.

**Anlass:** Distributionspartner brauchen einen R128-konformen Stream unabhängig von der Quelle; Stufe 1
normalisiert nur Dateien, DJ-Zuspielungen bleiben ungeregelt.  Optionen waren A Live-Regler (normalize lufs),
B Regler am Bus, C Stereo Tool am Ausgang, D Compliance-Report aus den 24/7-Aufnahmen.  Operator: C, optional,
standardmäßig aus (GitHub-Nutzer ohne Lizenz); Stufe 2 danach nur falls nötig.

**Gebaut 2026-10-02:** Settings → Streams → Output Processing (Schalter, DLL-Pfad mit Existenzanzeige, Preset,
Lizenzschlüssel write-only); Renderer `${STEREOTOOL_BLOCK}` (nach Limiter, vor ICY/Ausgängen); Fingerprint;
Sicherheitsnetz: nur rendern wenn DLL existiert, `_settle_after_restart` rendert ohne Stereo Tool und startet
neu wenn die frische Instanz stirbt (Lockout bis PLAYOUT-Neustart), Preflight `stereotool_unavailable`.
Architektur §23.47 / 0.60, Handbuch STREAMS ×4, 9 Tests.  **Offen:** Operator lädt die 64-Bit-DLL
(C:\Tools\stereotool\) und kauft nächste Woche die Lizenz; Bench mit echter DLL (Laden, CPU, Latenz),
dann aktivieren, Preset nach Gehör (2026-10-21: Preset "R128 transparent" im Repo, nur True-Peak-Limiter -1 dBTP, Operator will keine AGC), Nachmessung an der Aufnahme.  Option D (Compliance-Report) vom Operator
abgelehnt 2026-10-02.  DLL liegt seit 2026-10-02 12:02 unter C:\Tools\stereotool\libStereoTool_64.dll (die .lib
daneben ist nur die Import-Bibliothek fürs Kompilieren, nicht nötig).
**Bench mit echter DLL 2026-10-02 12:07 (Sinus, 40 s, output.dummy):** lädt (Log: Stereotool initialized, Valid
license: true auch ohne Schlüssel = freie Version, keine lizenzpflichtigen Features genutzt), Stereo Tool
11.05 (API 256), Latenz 93 ms, CPU +1,0 s je 33 s (ca. +3 % eines Kerns), **Arbeitsspeicher 827 MB nach 33 s
(ohne: 87 MB), später 432 MB** -> Speicher-Trigger des Nacht-Neustarts (1536 MB weich) prüfen.  Shutdown:
erster Lauf hing nach "Shutdown started!" > 18 min als nicht beendbarer Zombie (1 Thread, Prozess 13596 lebt
noch), zweiter Lauf (mit Telnet-Port 1235) beendete sich sauber und gab den Port frei -> vor der Aktivierung
den echten Dienst-Neustart (nssm stop, kill nach 3 x 1,5 s) in einem ruhigen Moment beobachten.
**Aktiviert 2026-10-02 17:13 (Settings -> Streams, DLL-Pfad, ohne Lizenz/Preset):** PLAYOUT-Neustart 17:13:31
(Fingerprint, Neustart an die Show-Grenze gelegt), Liquidsoap-Neustart 17:20:00 an der Grenze zur Testshow:
alte Instanz nach 'Shutdown started!' sauber beendet, frische Instanz nach 3 s zurueck (Stereotool initialized,
Valid license true, Latenz 0,09 s, Mounts /rastatime, -aac, -ogg verbunden, Main Output nach 2 s), kein Lockout.
Erste Messung Default-Preset (Aufnahme 17:21-17:22, Musik mit R128-Titel-Gain): -22,4 LUFS integriert, LRA 2,7 LU,
True Peak -12,1 dBTP (ohne Stereo Tool heute -23,4..-23,7 LUFS bei Ceiling -1 dBTP) -> Default-Preset drueckt
die Spitzen stark; Preset-Wahl folgt.  Arbeitsspeicher 853-854 MB in den ersten 3 min (flach), 91 Threads.
Nacht-Neustart: weicher Speicher-Trigger 1536 MB (im Fenster) wird bei ~8,5 MB/h nach ~3,3 Tagen erreicht,
harter 3072 MB nach ~11 Tagen -> RESTART_EVERY_DAYS=7 greift weiterhin zuerst oder gleichzeitig; beobachten.
**Nachmessung Testshow 17:20-17:50 (6 Titel, Default-Preset):** jeder Titel -23,3..-23,5 LUFS (StationID -22,4),
ganze Show -23,4 LUFS, LRA 4,8-6,6 LU, True Peak -10,2..-11,6 dBTP (Default-Preset limitiert ~10 dB unter dem
R128-Ceiling -1 dBTP; Preset-Wahl offen).  Speicher: Private Bytes (Preflight-Metrik) 1001 -> 1006 MB in 0,5 h
(+10 MB/h wie ohne Stereo Tool), Working Set nach dem Start von 1043 auf 300 MB getrimmt -> weicher Trigger
1536 MB im Fenster nach ~2 Tagen, also faktisch Nacht-Neustart alle 2-3 Tage statt 7; Trigger ggf. anheben.
Crossfades normal (Analyse-Zeilen, 3,0-s-Tails, leiser Schwanz Binder -58 dB blieb).
**Nacht 2026-10-02/03 (Testshows 19:10-23:40 und 00:10-07:00, 12 Stunden Musik, Default-Preset):** jede Stunde
-23,3..-23,5 LUFS, LRA 4,6-7,5 LU, True Peak -7,6..-10,2 dBTP; Private Bytes 1028 -> 1149 MB in 13,5 h (9,0 MB/h,
wie ohne Stereo Tool); keine Fehler/Warnungen in PLAYOUT und Liquidsoap.  09:16 PLAYOUT sauber gestoppt/gestartet
(Operator?), Skript 'content changed' -> Liquidsoap-Neustart im ruhigen Moment (nichts auf Sendung), neue Instanz
PID 4092 mit 1003 MB.
**Befund (nicht Stereo Tool):** alle Titel der Show liefen +3,9 s hinter der Zeilenzeit (Jingle +3,4..3,9 s;
heute frueh ohne Neustart +0,30 s): `_on_file_start` fuehrt den Grenz-Neustart synchron aus (3,8 s) und
pusht den ersten Titel danach mit seek 0 statt mit der verstrichenen Zeit; die Kette traegt den Versatz bis
zum naechsten Live-Element.  Siehe eigener Eintrag unten.

### ✅ Grenz-Neustart: erster Titel ohne Aufhol-Seek (Kette +3,8 s) - Weg (a) gebaut 2026-10-02
Beobachtet 2026-10-02 17:20 (Stereo-Tool-Aktivierung an der Show-Grenze): `_on_file_start` blockiert fuer den
geplanten Liquidsoap-Neustart (~3,8 s) und startet den Titel danach mit dem urspruenglichen seek 0; alle
Folgetitel der Datei-Kette laufen +3,9 s hinter ihrer Zeilenzeit (Jingle +3,4..3,9 s), die Show endet 3,9 s
spaeter.  Ein Live-Element (Webstream/Line-In/DJ) oder eine Luecke synchronisiert wieder (Hold max 4 s).
Optionen: (a) nach dem Grenz-Neustart die verstrichene Zeit seit `start_exact` als Aufhol-Seek mitgeben
(schneidet ~3,8 s vom Intro des ersten Titels, Show bleibt im Raster); (b) so lassen (Titel vollstaendig,
Raster verschoben bis zum naechsten Live-Element).  Operator: Go fuer (a) 2026-10-02 -> gebaut
(`_catch_up_after_boundary_restart`, Schwelle 0,5 s, 3 Tests); wirksam nach PLAYOUT-Neustart, Nachmessung beim
naechsten Grenz-Neustart (Nachtfenster oder Einstellungs-Aenderung).
Nacht 2026-10-02/03: kein Grenz-Neustart aufgetreten (Instanz zu jung, Speicher 1149 < 1536 MB) -> Fix noch nicht
live geprueft.  Raster der Datei-Ketten: test1 +0,35 s, nach dem PLAYOUT-Neustart 19:40 (Resume-Seek) -0,25 ->
-0,15 s; test2 +0,25 -> +0,50 s ueber 7 h (Drift ~0,03 s/h, vernachlaessigbar).  Musik-Ausreisser +1..+5,5 s in
der Korrelation sind Loop-Mehrdeutigkeiten (Terror: Selbstaehnlichkeit 0,89 bei 4,5 s), nicht Sendeversatz.

### ✅ Queue-Ahead: aufeinanderfolgende Jingles kuerzer als das Vorlauffenster vertauschen und verdoppeln - gebaut 2026-10-03
Beobachtet 2026-10-02 23:36 (test1): Sweetlove -> StationID tief (3,2 s) -> StationID Kreisky (4,9 s) -> Butter.
Das Vorlauffenster (BUFFER 3 s + 5 s) ist laenger als die Jingles: der Queue-Ahead von Kreisky fand tief auf der
Queue und ersetzte ihn als 'stale' (flush), der von Butter ersetzte Kreisky.  Dann pushten die eigenen Timer tief
und Kreisky frisch -> auf Sendung: Kreisky, tief, 0,2 s Luecke, Kreisky noch einmal, Butter +2,9 s spaet (Kette bis
zum Show-Ende, Intimzone +2,85 s gemessen).  Einzige zwei 'replaces the stale queued track'-Ereignisse im Log.
Vorschlag: in `_on_file_queue_ahead` eine bereits gequeute Zeile nur ersetzen, wenn sie wirklich weg/umgeplant ist
(kein Start-Timer mehr in `_timers`); eine noch geplante, frueher startende Zeile bleibt, die spaetere startet ueber
ihren normalen PLAY hinter dem laufenden Jingle.  Operator-Go 2026-10-03 -> gebaut (abbcba2, `_armed_events`-Identitaet,
3 Tests, Suite 779); wirksam nach PLAYOUT-Neustart; Nachmessung bei der naechsten StationID-Folge.
**Nachmessung Testshow 2026-10-03 12:15-13:15 (drei einzelne kurze StationIDs):** 'stays queued ahead' 3x im Log,
kein Vertauschen mehr.  Kreisky (4,9 s) -> Plansch +0,21 s ohne Luecke.  Aber: (1) tief (2,7 s) -> Voodoo Asses
0,6 s digitale Stille (der Musiktitel wird erst zur Zeilenzeit gepusht, cross hat keinen Partner); (2) Baeume (3,9 s)
lief doppelt, Terror ~3,5 s spaet: der Schedule-Refresh fiel auf dieselbe Sekunde wie der Start-Timer
(12:17:55) -> 'truncated to past' stoppte den Vorgaenger, Catch-up 'started 0s ago' pushte den Jingle ein zweites
Mal.  Zwei Folge-Eintraege unten.

### ✅ Queue-Ahead: zurueckgestellte Zeile beim Start des kurzen Jingles sofort nachqueuen - gebaut 2026-10-03
Seit abbcba2 bleibt der Jingle auf der Queue, der folgende Musiktitel startet ueber seinen eigenen PLAY zur
Zeilenzeit - bei einem 2,7-s-Jingle bleiben dafuer 0,3 s, 2026-10-03 12:40:23 entstand eine 0,6-s-Luecke.
Vorschlag: die zurueckgestellte Zeile merken und beim Adopt des Jingles (`_on_file_start`) sofort
`_on_file_queue_ahead` dafuer aufrufen -> cross hat den Partner die ganze Jingle-Laenge lang.  Test: nach
'stays queued' und Jingle-Adopt ist der Musiktitel gequeut.  Operator-Go 2026-10-03 -> gebaut
(`_deferred_queue_ahead` / `_queue_deferred_ahead`, 2 Tests); wirksam nach PLAYOUT-Neustart.

### ✅ Refresh und Start-Timer in derselben Sekunde: Catch-up startet den Titel doppelt - gebaut 2026-10-03
2026-10-03 12:17:55: Refresh-Tick (120 s) traf die Startsekunde des Jingles.  Der Refresh sah den Vorgaenger als
'truncated to past' (Ende <= now um 0,08 s) und stoppte ihn (flush der Queue), dann den Jingle als 'in progress,
started 0s ago' und pushte ihn per Catch-up, waehrend sein Timer-PLAY schon lief -> Jingle doppelt, Kette +3,5 s
bis zum naechsten Skip.  Erstes Auftreten im Log (Timer auf ganzen Sekunden, Refresh-Phase zufaellig).
Vorschlag: `_on_file_start` markiert den Schluessel als 'startet gerade' (try/finally); der Catch-up ueberspringt
markierte oder gerade spielende Zeilen; der 'truncated to past'-Abbau unterbleibt, wenn der Nachfolger auf der
Queue liegt und die Zeile erst in dieser Sekunde endete (STOP-Timer und Queue uebernehmen).  Operator-Go
2026-10-03 -> gebaut (`_starting` im try/finally-Wrapper, 1,5-s-Schwelle, 4 Tests, Suite 785); wirksam nach
PLAYOUT-Neustart (14:50).
**Nachmessung Show 2026-10-03 14:55-15:25 (VIECH 4,2 s, tief 2,7 s, drei laengere Jingles als Kontrolle):**
beide kurzen Jingles 'stays queued ahead' -> beim Jingle-Start 'was held back ... queuing it now' (Funaki 4,1 s,
Poem 2,5 s vor dem Jingle-Ende gequeut), keine Luecke in der Aufnahme (tief: nur der 0,05-s-stille Dateikopf).
Liquidsoap meldet beim 2,7-s-Jingle 'crossfade duration is longer than the track's duration' (cross kann keine
3 s puffern) und sequenziert ohne rt_cross - hoerbar folgenlos.  Keine Refresh-Kollision (Ticks :17), keine
Fehler.  Kette lief +1,1..1,25 s hinter den Zeilen: die erste Zeile (Sweetlove) endet im Layout 0,757 s vor
ihrem Audio-Ende (ends-starts 165,000 s, clip 165,757 s - einzige solche Zeile im ganzen Plan, Show-Builder-
Platzierung auf volle Sekunde); der Playout spielt das Audio aus, die Kette erbt den Rest.  Beide Fixes
abgenommen.

### ✅ Cue-Punkte prüfen: Cue-Out hinter dem Dateiende, stille Datei-Enden (neu 2026-09-30, Operator-Go 2026-09-30, DONE 2026-09-30)

**Gebaut 2026-09-30 (Reihenfolge 3 → 2 → 1, Weg A, Library-Mehrfachauswahl):**
`Application_Model_CuePoints` (detect / clamp / applyToFutureRows / relayoutInstances),
Titel-Editor kappt und reicht durch, Toolbar-Knopf „Cue Points" (`library/redetect-cue-points`,
> 15 min übersprungen).  Trockenlauf `C:/Temp/optd/cue_dryrun.php`: TOH 10 Uhr → 0–9,035 s,
Intro → 0–4,981 s, Showteaser unverändert; Durchreichen für Datei 593 trifft genau die 26
alten Zeilen der Dienstag-Serie.  Endpunkt live (200, JSON).  Architektur §23.45 / 0.52.
**Abnahme 2026-09-30 12:00:** Operator hat „Cue Points" auf alle 241 Jingles angewendet
(43 geändert, 239 Instanzen neu ausgelegt, 19 s; danach 0 abweichende Zeilen, 0 Dateien
mit Cue-Out > Länge, TOH-Jingles 9,01–9,12 s).  Aufnahme der 12:00-Folge: alle drei
Jingle-Übergänge Stoß an Stoß (Rest ≤ 0,3 s unter −60 dB = Datei-Inhalt), BBC setzt bei
Intro-Ende ein (max. 50 ms Senke), Kette 0,3 s hinter den Zeilen.  Verbleibende Stille:
3,8 s am Sendungsende (BBC-Zeile 302 s fest, Sendung 3,9 s unterfüllt) → Operator kann
die Webstream-Zeile verlängern.
  **Nachtrag 2026-10-01 10:00 (Instanz 2163, BBC 305 s):** Jingles
Stoß an Stoß, BBC am Intro-Ende (Gate-Wartezeit 1,11 s, Senke ≤ 0,1 s), Showteaser nach
der BBC ohne Lücke.  Gegenrichtung Live → Datei läuft weiter auf der ganzen Sekunde:
Showteaser startete 0,6 s vor seiner Zeile, Folge endet 1,6 s vor 10:07:00 (heute folgt
nichts).  Symmetrischer Fix gebaut 2026-10-01 nach Operator-Go (`a949a76`): `_wait_for_exact_time`
für Datei-Push nach Live-Item, vorgewärmtes Live-Item nach Live-Item und Live-STOP (max.
1,5 s, nicht bei Catch-up / hinter laufender Datei / DJ); 748 Tests grün.  PLAYOUT-Neustart
2026-10-01 10:47; 12:00-Folge: BBC → Dayteaser exakt (Warten 0,07/0,04 s), Sendungsende 0,95 s
Lücke ✓ — aber Intro 2,4 s zu früh zu Ende (2,6 s Stille vor der BBC).
**Ursache gefunden 2026-10-01 (15:00-Folge ohne Vorsendung sauber, Bench reproduziert):** die
Übergangsfunktion behandelte einen Schwanz leiser als −50 dB wie einen leeren (`old.db_level`,
50-ms-Übergabe) und verwarf damit die ganzen gepufferten 3 s — Sofa Rockers (langer Fade-out,
R128-Gain) → StationID 3,0 s vor seiner Zeile (Hüllkurven-Korrelation: alle anderen Titel der
Vorsendung +0,9…+1,4 s hinter der Zeile, der StationID −1,6 s), der BBC-Block erbte den Sprung.
Shortcut entfernt; Bench Nachfolger 28,1 s → 31,1 s.  **Abnahme 2026-10-02 08:00** (Testsendung mit
sieben Musiktiteln und 3-s-Crossfades, StationID, dann BBC): StationID nach dem −52-dB-Ausklang von
„Künstler" bei +0,30 s wie alle anderen Titel (vorher −1,6 s); TOH, Dayteaser, Showteaser auf
±0,1 s; Intro spielt bis zum Ende; Sendungsende 1,0 s Lücke.  Rest: 0,35 s Stille vor der BBC, weil
die 0,3-s-Layout-Lücke vor der Sendungsgrenze auf der Luft verschluckt wurde und das Lag-Modell
noch +0,3 s annahm → `_carry_file_chain_lag` (Lag folgt dem übernommenen Titel über Lücken), wirksam
nach dem nächsten PLAYOUT-Neustart.

**Befund (Testsendung 2026-09-30):** `cc_files.cueout` darf heute größer als die
Dateilänge sein (ID 593: 6,90 s bei 5,97 s — vermutlich Datei ersetzt, Cue blieb),
und der Analyzer setzt Cue-Out per `silencedetect` (−60 dB, ≥ 0,3 s) nur beim
Import; Jingles mit stiller Nachlaufzeit (576: 1,08 s) bleiben lang.  Bei
Überlapp 0 wird jede dieser Stellen als Pause hörbar.  **Ideen:** (a) Speichern im
Titel-Editor und Ersetzen der Datei kappen Cue-Out auf die Länge; (b) Job „Cue-Punkte
neu messen" für Bibliothek oder Track-Typ (wie „Measure missing files now"); (c)
Bericht „Titel mit Cue-Out > Länge / stillem Ende > 0,5 s".  Vorbedingung: Evaluierung.

**Nachtrag 2026-09-30:** Neu-Einfügen durch den Operator kopierte die neuen
Cue-Punkte in 213 von 239 Instanzen (verlinkte Serien); die Dienstag-17-Uhr-Serie
(1056 … 1839, 26 Zeilen) blieb alt.  Alle 24 TOH-Jingles enden 1,05–1,25 s vor
Cue-Out 9,90 still → jede volle Stunde ~1 s Pause.

**Evaluierung 2026-09-30 (Operator-Anfrage):**
1. *Machbarkeit:* ja.  Stille-Erkennung existiert im Analyzer (`analyze_cuepoint`,
   ffmpeg `silencedetect` −60 dB ≥ 0,3 s), läuft nur beim Import; `relayoutFutureInstances()`
   liest `clip_length` der Zeilen → Punkt 2 muss nur `cue_in/cue_out/clip_length` der
   künftigen, nicht gestarteten Zeilen nachziehen und dann neu auslegen.
2. *Eingriff:* Punkt 3 (Cue-Out ≤ Länge kappen) und Punkt 2 (Durchreichen) sind reines
   Legacy (`StoredFile::setDbColMetadata`, `Scheduler`).  Punkt 1 hat zwei Wege:
   **A** Legacy misst selbst (ffmpeg synchron je gewählter Titel, gleiche Parameter wie
   der Analyzer, Messung + Durchreichen + Layout in einer Transaktion; Nachteil:
   Erkennung doppelt implementiert, lange Dateien langsam → Schutz „> 15 min
   überspringen").  **B** Analyzer mit `cue_only` (Muster `loudness_only`), PUT an die
   API, dann Rückruf API → Legacy-v1-Endpunkt fürs Durchreichen (neue
   Abhängigkeitsrichtung Django → PHP, asynchron, aber jede Dateigröße).
3. *Aufwand:* Punkt 3 ~30 Zeilen; Punkt 2 ~80 Zeilen + Trockenlauf-Werkzeug; Punkt 1
   A ~150 Zeilen (Library-Mehrfachauswahl „Re-detect Cue Points", Controller,
   ffmpeg-Aufruf), B ~200 Zeilen über drei Komponenten.  Handbuch ×4, Tests.
4. *Dauer:* Punkte 3+2 ~0,5 Tag; Punkt 1 A +0,5 Tag, B +1 Tag.
5. *Sinn:* hoch — mit Überlapp 0 wird jede stille Nachlaufzeit hörbar (241 Jingles);
   ohne Punkt 2 muss nach jeder Cue-Änderung neu befüllt werden.  Nebenwirkung: kürzere
   Jingles verschieben die Stille ans Sendungsende (BBC-Zeile 302 s fest → ~3 s vor
   der nächsten Sendung), Webstream-Zeile entsprechend verlängern.
6. *Empfehlung:* Go in der Reihenfolge 3 → 2 → 1 (Weg A).  Offene Operator-Entscheidung:
   Weg A oder B für Punkt 1; Auslöser als Library-Mehrfachauswahl (empfohlen) oder je
   Track-Typ in den Settings.

### ✅ Crossfade je Track-Typ und „Exclude from Crossover" — 5 s Stille vor dem BBC-Webstream (Operator-Go 2026-09-29, DONE 2026-09-30 — Testsendung abgenommen)

**Abnahme 2026-09-30 08:00 (Testsendung „BBC", Instanz 2001, Log + 24/7-Aufnahme):**
Jingle-Folge Stoß an Stoß (`track/-/0.00`, Nachfolger startet am Ende des
Vorgängers, Kette läuft konstant 0,30 s hinter den Zeilen), das Relais-Gate
öffnete 08:01:07,02 nach der neuen Wartezeile „0.94 s of audio left" — die
BBC setzt in der Aufnahme bei 67,08 s ein, exakt Zeilenende + Lag.  Die 5-s-Stille
ist weg.  **Restliche Stille kommt aus den Dateien, nicht aus dem Playout:**
„Intro BBC News" (ID 593) hat Cue-Out 6,90 s bei nur 5,97 s Dateilänge (0,93 s
Leerlauf) und endet selbst mit 0,95 s Stille → 1,9 s Pause vor der BBC; „TOH-Jingle
8 Uhr" (576) endet 1,08 s vor seinem Cue-Out still, „Showteaser" (518) beginnt 0,4 s
leise.  Abhilfe: Cue-Punkte der Jingles nachziehen (siehe 💡 unten).  Dabei
gefunden und behoben: Live-Item nach Datei kam 1 s zu früh (`8c8d1c5`, Timer auf
ganzer Sekunde, Architektur §23.44 Nachtrag).

**Stand 2026-09-29 abends:** gebaut (Option C, beide Wege; `b28bc98`, `f36de90`).  Operator-Entscheidungen: Paar-Regel = kleinerer Wert;
Jingles 0 s; die 100 „No Fade"-Jingles auf „wie Track-Typ" zurückgesetzt (Sicherung
`C:/Temp/optd/no_fade_flags_backup_20260929.txt`); Quellenwechsel Datei ↔ Webstream/Line-In im Layout auf den
Show-Wert angeglichen.  639 kommende Instanzen neu ausgelegt.  **Offen:** API- und PLAYOUT-Neustart durch den
Operator, Apache-Neustart für die Übersetzungen, dann Abnahme an der nächsten Jingle-Folge (kein Vorlauf, keine
Stille vor dem Relais; nächste BBC-Instanz 2026-10-06) oder an einer Testsendung.

**Befund:** Die stündliche Folge TOH-Jingle → Dayteaser → Intro BBC News →
BBC-Webstream ist im Kalender Stoß an Stoß gelegt (Zeilenlänge ≈ Cliplänge,
Überlapp ≤ 1 s), der Track-Crossfade steht aber auf 3 s.  Liquidsoap
beginnt jeden Übergang 3 s vor dem Ende des alten Titels, der Nachfolger
startet also ~2–3 s vor seiner Zeile; nach zwei Übergängen endet das Intro
um 10:01:00,9, der Webstream beginnt planmäßig 10:01:06 → 5 s Stille
(24/7-Aufnahme: −70 LUFS von 10:01:01 bis 10:01:05, jede Stunde).
**Optionen (nicht evaluiert):** (a) Zeilen beim Ändern des Track-Crossfades
neu auslegen (Legacy-Scheduler, auch für bestehende Sendungen); (b) der
Playout begrenzt die Überblendung je Übergang auf den tatsächlichen
Zeilen-Überlapp; (c) kurze Elemente (Jingles unter N Sekunden) per
„No Fade during Crossover" kennzeichnen.  Vorbedingung: Evaluierung.

**Evaluierung 2026-09-29 (Operator-Frage: Track-Typ, Exclude-Flag oder beides?):**
- *Fakten:* Track-Typen Shows 31 / Music 64 / Jingles 241 (3–50 s, Ø 20 s) /
  News 0 / Ads 0, 42 Dateien ohne Typ; 100 der 241 Jingles tragen „No Fade
  during Crossover"; 312 künftige Jingle-Zeilen in 639 Instanzen.  Die
  bestehenden Zeilen der Stunden-Folge liegen Stoß an Stoß — bei Überlapp 0
  für Jingles passen sie OHNE Neu-Befüllen.  „Exclude" war am 27.09. schon
  gebaut (`07e6e1f`: Layout-Regel + „cut"-Form) und wurde am selben Abend
  zugunsten „No Fade" zurückgenommen (`336e86e`) — der Code liegt im Verlauf.
- *Gemeinsamer Kern beider Wege:* Überlapp D je ÜBERGANG statt global:
  (1) Liquidsoap-Form mit D als Variable (0 … BUFFER; D = 0 = Titel spielt
  aus, Nachfolger folgt), (2) Playout sendet D mit der Form, (3)
  Legacy-Layout legt das Zeilenpaar mit demselben D, (4) Job „künftige
  Zeilen neu auslegen" bei Änderung.
- *Option A — Crossfade je Track-Typ:* Feld „Crossfade Duration" am
  Track-Typ (leer = globaler Wert); Paar-Regel D = min(Typ links, Typ
  rechts).  + einmal einstellen, neue Importe erben; − Ausnahmen brauchen
  doch einen Schalter, 42 Dateien ohne Typ.
- *Option B — „Exclude from Crossover" je Titel:* Flag, schließt „No Fade"
  aus (UI sperrt wechselseitig).  + einfach, präzise, Code bekannt; − je
  Titel zu setzen (241 Jingles), neue Importe vergisst man, nur 0 oder
  global.
- *Option C — beides:* Typ liefert die Vorgabe, am Titel ein Dreiwege-Feld
  „Crossover: wie Track-Typ / No Fade / Exclude".  Aufwand: Kern ~1,5 Tage,
  A +0,5, B +0,5, Handbuch ×4 + Tests → ~2,5–3 Tage.
- *Empfehlung:* C in zwei Schritten — zuerst Kern + A (löst die Stille für
  alle Jingles auf einen Schlag, ohne Kalender-Eingriff), dann B als
  Ausnahme-Schalter.  Offene Operator-Entscheidungen: Paar-Regel (min),
  Wert für Jingles (0 oder 0,5 s), was mit den 100 „No Fade"-Jingles
  geschieht, Quellenwechsel Datei ↔ Webstream/Line-In (Layout nutzt heute
  den TRACK-Wert, der Playout blendet mit dem SHOW-Wert).

**Nachtrag 2026-09-29 (Frage „hilft Neu-Befüllen?"):** Nur teilweise.  Der
Legacy-Scheduler legt beim Befüllen JEDE Folgezeile um den Track-Crossfade
überlappend (`nextStart = end − crossfade`, ohne Typprüfung, auch vor einem
Webstream).  Bei 3 s: keine Stille mehr, aber der Block wird 9 s kürzer
(BBC-Relais beginnt ~10:00:58 statt 10:01:06), der Webstream startet 3 s
vor dem Ende des Intros und blendet es per Show-Crossfade (1 s) weg, und
das 6,9-s-Intro besteht fast nur aus Ein- und Ausblende.  Kern: 3 s
Crossfade passt nicht zu kurzen Jingles → Option (b) oder ein Crossfade je
Track-Typ (Jingle 0–0,5 s) ist der eigentliche Fix.

### ✅ Loudness nach EBU R128 im Processing (Stufe 1 in Betrieb seit 2026-09-29, Pegel-Abnahme 2026-10-02 — Stufe 2 nur bei Bedarf)

**Pegel-Entscheidung 2026-10-02:** Webstreams werden von Stufe 1 nicht gemessen; ihr Input Gain
(fester dB-Wert auf dem Webstream-Arm, wirkt in allen Modi) ist der Hebel.  Rohpegel gemessen
(ffmpeg ebur128, 45 s): BBC −20,7 LUFS, Cloud/Event Calendar −19,1, Partner Radio −24,4 →
Operator setzte Input Gain BBC +3 → −2 dB, Event Calendar 0 → −4 dB, Partner Radio 0 → +1 dB.
**Abnahme 10:00-Folge** (24/7-Aufnahme): TOH −23,4, Dayteaser −23,5, Intro −23,4, BBC −23,7 (305 s;
erste 60 s −24,8, Sprechpausen), Showteaser −23,5 LUFS — alle Quellen innerhalb ±1 LU um −23.
Ziel bleibt −23 (kein Anheben).  **Stufe 2 (Live-Regler)** nur, wenn Quellen mit unbekanntem Pegel
dazukommen (DJ via BUTT, wechselnde Relais) — 🟡 Defer.  Stufe 0 (Meter) vom Operator abgelehnt.

**Ist-Stand (geprüft 2026-09-28):**
- Einzige Lautheits-Verarbeitung heute: ReplayGain je Datei.  Der Analyzer
  misst mit ffmpegs `replaygain`-Filter — das ist **ReplayGain 1.0**
  (RMS-basiert, 89-dB-Referenz), NICHT die BS.1770/R128-Messung; 308 von
  377 Dateien haben einen Wert (Ø −4,8 dB, −14,9 … +16,7).  Angewendet als
  `replaygain_track_gain` im annotate → `amplify(override=…)` auf dem Bus;
  Schalter „Enable Replay Gain" + Modifier-Slider unter Settings → Streams
  (`enable_replay_gain` = 1).  Webstreams haben ein manuelles Input-Gain.
- Live-Quellen (DJ-Harbor, Webstream, Line-In) laufen ohne jede Regelung;
  kein Limiter am Bus-Ende.
- Werkzeuge vorhanden (Bench `xbench/bench_r128.liq` auf dem installierten
  Build): Liquidsoap 2.4.4 hat `lufs()` (Momentary/Short-term/Integrated
  nach R128), `normalize(lufs=true, target=…)` (LUFS-AGC, reines
  Liquidsoap), `limit()`, und die ffmpeg-Filter `loudnorm`, `ebur128`,
  `alimiter` (Filtergraph über die Tracks-API, eigener Clock; im Bench
  regelte `loudnorm` einen −9,7-LUFS-Ton sofort auf −23,0).  ffmpeg 9.0
  (C:\ffmpeg) hat `ebur128` + `loudnorm` für die Offline-Messung.

**Stand 2026-09-28 abends:** Stufe 1 gebaut (`b258e44`),
Zielwert frei mit Vorgabe −23 LUFS (Operator-Entscheidung).  Stufe 0 (Meter)
vom Operator vorerst abgelehnt.  Stufe 2 (Live-Regler) offen, Operator will
erst verstehen, was der Regler tut.  **Inbetriebnahme Stufe 1:**
ANALYZER-, API- und PLAYOUT-Neustart durch den Operator, dann Settings →
Streams → Loudness Normalization = EBU R128, Save, „Measure missing files
now" (≈ 377 Dateien, wenige Minuten), Hörprobe.

**Inbetriebnahme 2026-09-29:** Modus r128 / −23 LUFS / −1 dBTP seit 08:51,
Bibliothek 373 von 373 gemessen (Ø −14,7 LUFS, −35,8 … −4,9).  Dabei
behoben: Wrapper-Parameter (`c41e27c`, PLAYOUT startete nicht),
True-Peak-Kappung nur für Anhebungen (`83b5749`), Titel-Verstärkung auf der
Queue statt auf dem Bus (`60b3f56` — seit dem Crossfade-Umbau galt die
Verstärkung des ersten Titels für die ganze Strecke), tolerantes Lesen der
ffmpeg-Ausgabe (`a361002`).  Skript mit Queue-Gain aktiv seit 09:08.
**Pegel-Abnahme bestanden 2026-09-29 10:00** (24/7-Aufnahme, ffmpeg ebur128):
TOH-Jingle −23,6 / Dayteaser −23,3 (nach Crossfade) / Intro −24,1 (3 s) /
Dayteaser −23,5 LUFS, Spitzen −8,4 … −10,5 dBFS; BBC-Webstream −17,1 LUFS
(Input-Gain +3 dB), Cloud-Webstream −17,2 LUFS (Gain 0).
**Offen:** (2) Operator-Entscheidung zum Pegelsprung Datei ↔ Live-Quelle —
der Cloud-Webstream kommt mit −17,2 LUFS an (gemessen), also 6 dB über dem
Ziel: Zielwert anheben, Webstream-Gain senken oder Stufe 2.

**Plan in Stufen (jede einzeln abnehmbar):**
- **Stufe 1 — R128-Messung + Zielwert + Limiter (~1,5–2 Tage):**
  Analyzer misst mit `ebur128` statt `replaygain`: integrierte Lautheit
  (LUFS), True Peak (dBTP), Loudness Range (LU) → neue Spalten in
  `cc_files` (Migration 0061), `replay_gain` bleibt als abgeleiteter Wert.
  Settings → Streams: Modus „Off / ReplayGain (bisher) / EBU R128",
  Ziel-Lautheit (Vorgabe −23 LUFS; Streaming-Praxis liegt bei −16 … −18,
  frei wählbar), True-Peak-Grenze (−1 dBTP).  `schedule.py` rechnet die
  Titel-Verstärkung = Ziel − gemessene Lautheit (statt RG + Modifier), über
  das bestehende annotate-Feld → keine Liquidsoap-Änderung für Dateien.
  Am Bus-Ende `limit()` als Peak-Sicherung (Sample-Peak; echtes True-Peak
  braucht Oversampling — bei −23 LUFS Ziel ist der Headroom groß).
  Neu-Messung des Bestands als Job (Analyzer-Queue; ~377 Dateien ≈ 20 min).
  Tests, Handbuch ×4.
- **Stufe 0 (optional, in Stufe 1 integrierbar, ~0,5 Tag) — Meter:**
  `lufs()` am Bus, Werte per Telnet/HTTP → Anzeige „Lautheit jetzt /
  letzte Stunde" (Settings oder Dashboard) zur Kontrolle der Einhaltung.
- **Stufe 2 — Live-Quellen (~1 Tag):** `normalize(lufs=true,
  target=Ziel, window=3, gain ±12 dB)` auf den Live-Armen (DJ, Webstream,
  Line-In), per `interactive.bool` schaltbar, Ziel per Telnet; Hörprobe
  mit BUTT und einem Webstream.  Reines Liquidsoap, kein ffmpeg-Graph im
  Sendeweg (Speicher-/Thread-Disziplin auf dem Windows-Build, vgl.
  Select-Leck).
- **Nicht empfohlen als Standard:** `loudnorm` in Echtzeit über den ganzen
  Bus.  Der Filter regelt im Einpass-Modus dynamisch (hörbares Pumpen bei
  Musik), legt einen eigenen ffmpeg-Clock in den Sendeweg und macht die
  Titel-Messung überflüssig — als Option für reine Sprachsender denkbar.

**Sinn:** Gleichmäßige Lautheit zwischen Titeln, DJs und Zuspielern ist
für Hörer das spürbarste Qualitätsmerkmal; R128 ist die Norm dafür, die
heutige RG-1.0-Messung ist ein Näherungswert.  **Aufwand gesamt:** ~3–4
Tage inkl. Proben.  **Vorbedingungen:** Operator-Go je Stufe;
Zielwert-Entscheidung (−23 LUFS Norm vs. lauteres Streaming-Ziel);
Neu-Messung läuft im Hintergrund, Sendebetrieb bleibt unberührt, bis der
Modus umgeschaltet wird.

### ✅ Catch-up steigt am Offset ein, Zeilenverschiebung der laufenden Zeile ohne Neustart (Operator-Go 2026-09-28, DONE 2026-09-28 — beide Proben bestanden)

**Status 2026-09-28:** Teile A und B gebaut und getestet (`0f62b14`, 699
Tests grün, CHANGELOG „Fixed", Architektur §23.40).  Wirksam nach
PLAYOUT-Neustart.
**Probe A bestanden 2026-09-28 19:59:** Neustart im Titel → „Catch-up …
entering at +36.2 s", `cue_in=36.63s` (0,40 + 36,2), Titel lief an der
richtigen Stelle weiter.
**Probe B bestanden 2026-09-28 20:27:23:** spätere Zeile der laufenden Sendung
entfernt → „Playing event …file-6272 is keyed …18-27-20#file-6272 (same item,
re-timed) - rebinding, no teardown“, kein Stop, kein PLAY-Neuansatz; zusätzlich
„Catch-up skipped: … precedes the playing item“ für die ebenfalls neu
terminierte Vorgängerzeile.  Die Probe deckte einen dritten Fehler auf: der
geplante Liquidsoap-Grenz-Neustart (Skript geändert) leerte die Queue, der
Scheduler adoptierte den vorgelegten Nachfolger aus der alten Instanz →
Stille bis zur nächsten Zeile; behoben `29236a9` + `d098f1a` (Queue-Ahead-
Buchführung nach jedem erkannten Liquidsoap-Neustart verworfen).  Live um
20:44:54 zusätzlich bestätigt: Plausibilitätsgrenze („50.4 s left cannot
belong to …, no skip“) und Grenz-Refresh-Schutz griffen ohne Aussetzer.
**Historie Probe B:** 20:00:08 und 20:05:53 wurde jeweils der LAUFENDE Titel
entfernt — LibreTime kürzt den auf „jetzt" (Truncate), der Scheduler stoppt
zu Recht und der Nachfolger steigt am Offset ein.  Der Fall von 18:30
(laufende Zeile neu terminiert, gleiche Row-ID) braucht das Entfernen
einer SPÄTEREN Zeile der laufenden Sendung.  Erfolgskriterium: kein
„removed from schedule" für die laufende Zeile, kein PLAY-Neuansatz.
**Nebenbefund 20:05:35 (behoben, eigener Changelog-Eintrag):** Refresh über
eine Titelgrenze holte den Vorgänger nach + implausibles Engine-„remaining"
→ 19 s Stille; Fixes `_precedes_playing()` und Plausibilitätsgrenze.

**Befund (Playout-Log 2026-09-28):**
- **Neustart mitten im Titel (18:21):** Catch-up spielt den laufenden
  Titel von vorn (`PLAY 'Fade'` obwohl 141 s gelaufen; beim nächsten
  Titel „predecessor has 140.3 s of audio left, rows said 2.3 s").  Der
  Hörer hört den Anfang noch einmal, am Zeilenende schneidet der
  STOP-Timer hart ab.  Die Resume-Pfad nach DJ-Auflegen (`Resume
  scheduled: … at +N s`) seekt bereits per `liq_cue_in`; der Catch-up in
  `_arm_file_event` reicht den Versatz nur nicht weiter.
- **Show-Builder-Änderung an der laufenden Sendung (18:30:16, `POST
  /showbuilder/schedule-remove`):** LibreTime terminiert die Folgezeilen
  neu, auch die laufende (Row 6252: Start 16:26:41 → 16:26:50, Cue-In
  0 → 2,18 s, gleiche Row-ID).  `_same_scheduled_item` vergleicht
  Row-ID **und Start** → „removed from schedule", Stop, Catch-up startet
  denselben Titel von vorn, eine Sekunde später übernimmt der Nachfolger
  per `track_skip`.  Hörbar: kurzer Neuansatz von „Lovemachine".
  Derselbe Identitätsvergleich lässt auch einen vorgelegten Nachfolger
  (`_queued_ahead`) nach einer Verschiebung als „stale" verwerfen →
  harter Schnitt statt Crossfade.

**Plan (zwei Teile, je ein Commit):**
- **A — Catch-up am Offset (≈ 20 Zeilen + Test):** Catch-up-Zweig in
  `_arm_file_event` übergibt `seek = now - event.start`;
  `_on_file_start(key, event, seek=0.0)` addiert ihn auf `cue_in`
  (Muster des Resume-Pfads, Zeile ≈ 3123); liegt der Versatz hinter
  `cue_out`, kein Start (Zeile ist vorbei, STOP-Timer läuft ohnehin).
  Log „Catch-up … at +N s".
- **B — Zeilenverschiebung ohne Neustart (≈ 30 Zeilen + Tests):**
  Identität für Datei-/Webstream-Zeilen = Row-ID + Medium (Datei-ID /
  URL), Start nicht mehr Teil der Identität (Line-In behält Gerät +
  Kanal-Mapping).  Im Refresh-Block: gleiche Zeile, neuer Start ≤ jetzt →
  nur Key rebinden, kein Teardown; neuer Start in der Zukunft → wie
  bisher stoppen und zum neuen Start regulär starten.  Vorgelegter
  Nachfolger überlebt die Verschiebung (Zeile 1534 nutzt dieselbe
  Identität).
- **Live-Probe:** PLAYOUT-Neustart mitten im Titel (A); Zeile im
  Show-Builder aus der laufenden Sendung entfernen (B), Log auf
  „rebinding" statt „removed from schedule" prüfen.

**Aufwand:** ~50 Zeilen in `playout_scheduler.py`, ~80 Zeilen Tests in
`test_scheduler_linein.py`; keine Migration, keine UI, keine neue
Abhängigkeit.  **Dauer:** A 1–2 h, B 2–3 h inkl. Live-Proben, zusammen
ein halber Tag.  **Risiko:** gering — A nutzt den bestehenden
Resume-Mechanismus, B entschärft einen Vergleich, der 2026-09-04 gegen
Key-Instabilität eingeführt wurde (Row-IDs sind serial, werden nie
wiederverwendet).  **Vorbedingung:** Operator-Go; PLAYOUT-Neustart nach
dem Commit.

### ✅ Benutzergruppen-Audit: Wer darf was? (Operator 2026-09-17) - ERLEDIGT 2026-10-25 (Pakete 1-5, Folgepunkte, PM/DJ-Abnahme) (Operator 2026-11-21)

**Stand 2026-10-25 (Operator: angehen):** Ist-Matrix, geprüfte Befunde, Vorschlag Soll-Matrix und
Maßnahmenpakete in `docs/operator/ROLE_AUDIT_2026-10.md`.  Sieben Sofort-Befunde S1-S7 (u. a.
Konto-Übernahme über `user/edit-user`, API-Key durch jede Sitzung umgangen, Line-In- und
Soundkarten-API ohne Anmeldung öffentlich, Icecast-`/main`/`/show` mit eingebauten Ersatz-Logins,
Custom-Live-Passwörter für Gäste lesbar, Glob über `D:/stor` beim Löschen) und Rollen-Lücken R1-R13.
Antworten zu den Settings-Fragen unten: Backup, FTP-Import, Speicherort, Streams sind Admin-only
(Controller-ACL `preference`); Line-In-Seite Admin-only, aber Löschen über die Bibliothek für DJs (R10).
**Operator 2026-10-25:** alle fünf Pakete; Soll-Matrix: DJs keine Show-Logos und keine Podcasts,
Podcasts/Widgets/Stationssprache/Line-In-Geräte für Programm-Manager und Admins.
**Paket 1 (S1-S7) LIVE 2026-10-25 16:50** (`2d3794f`, `20e9543`): nach dem zweiten API-Neustart liefern
Line-In/Soundkarte/Geräte/Preflight/Stream-Status von außen 403 (auch mit gefälschtem X-Forwarded-For),
Playout über Apache mit Key 200, PHP direkt 200, Soundkarten-Seite und Line-In-Editor über die Proxys.
Erster Neustart griff nicht: Waitress 3 verwarf X-Forwarded-For (jetzt PROXY_OPTIONS).
**Paket 2 (R1-R11, R13) LIVE 2026-10-25 ~17:10** (`16daab1`, PHP, sofort wirksam): Show-Inhalt leeren/Vorlagen,
Stationssprache, Widgets, Show-Logos, Podcasts, Sendeprotokoll-Bearbeitung, Line-In-Verwaltung nur
PM+; Playlists/Blöcke/Metadaten nur Besitzer oder PM+; herabgestufter Host plant nicht mehr.  R4 bewusst
offen (selbstkorrigierend).  Nachtrag Operator (gleicher Tag): DJs/Gäste nur Tracks (Webstreams und
Line-Ins unsichtbar, nicht in Playlists/Sendungen einfügbar), DJs bearbeiten das Sendeprotokoll ihrer
eigenen Sendungen, Podcast-Knöpfe für DJs ausgeblendet.  Abnahme mit PM- und DJ-Konto: Operator.
**Paket 3 Phase 1 LIVE 2026-10-25 ~18:10:** Cookie SameSite=Lax + HttpOnly (ab nächster Anmeldung),
X-CSRF-Token an jedem jQuery-Schreibaufruf, zentrale Prüfung in `Acl_plugin` nur protokollierend
(`CSRF monitor` im legacy.log).  **Vorbedingung Phase 2 (scharf, 403):** Monitor-Log nach normalem
Betrieb aller Rollen ruhig (oder verbleibende Sender ohne jQuery nachgezogen), dann
`LEGACY_CSRF_ENFORCE = true` mit Operator-Go.  Stand 2026-10-25 18:30: UI-Test (Gast/DJ/Admin, 185
Schreibzugriffe) ohne Monitor-Zeile, Auto-DJ-Formular bekam sein Token-Feld; der Test bestand fast nur
aus Lesen - echte Speichervorgänge aller Rollen (Playlist, Sendung, Benutzer, Einstellungen) im
normalen Betrieb abwarten.  **Operator-Go Phase 2 (2026-10-25)** nach dieser Empfehlung: Auswertung
und Scharfschalten ab 2026-10-27.
**Paket 3 Phase 2 LIVE 2026-10-27 08:42:** Monitor-Log 25.-27.10. ausgewertet - einziger Rest die
sieben Widget-Einstellungsseiten (reine Formular-Posts, 4 Zeilen am 25.10.) → Feld `csrf` (`a1ac692`),
Probe-Speicherung „Weekly Schedule" durch den Operator ohne Monitor-Zeile; `LEGACY_CSRF_ENFORCE = true`,
live geprüft (jQuery-POST 200, `fetch` ohne Header 403 + `CSRF refused`).  **Paket 3 erledigt.**
**Paket 4 umgesetzt 2026-10-25 ~19:00:** `/main` + `/show` aus `config/icecast.xml` (+ `.example`),
Auth-Skripte und `api/icecast-listener-allow` gelöscht; Icecast-Neustart 19:00:48 sauber (Quellen
nach 3 s zurück, Streams 200, `/main` 404), Firewall-Regeln „RASTATIME Icecast“ + 2x „icecast“ vom
Operator deaktiviert - **Paket 4 erledigt.**  (Der Rückfall auf Icecast 2.4.4 mit den alten Mounts in
`icecast.xml.2.4.4-backup` ist seit 2026-11-23 entfernt.)
**Abnahme mit PM- und DJ-Konto: Operator 2026-10-25 durchgeführt.**  **Paket 5 erledigt 2026-10-25:** Handbuch `USERS_AND_ROLES` ×4 neu, Rollen-Aussagen in SETTINGS,
LINE_IN, CALENDAR, LIBRARY, SHOW_TEMPLATES, ANALYTICS ×4 korrigiert.  Offen aus dem Audit (Phase 2
CSRF erledigt 2026-10-27, PM/DJ-Abnahme 2026-10-25): Ideen siehe unten (Super-Admin-Hinweis im
Benutzer-Dialog, Show Templates/Widgets-Seite für PM, SETTINGS-Kapitel mit erfundenen Funktionen).
**Offene Frage (Soll > Ist):** Gäste laden die Bibliothek auf dem Dashboard nicht (ACL ohne
`library`/`usersettings`/Podcast-Liste, schon vor dem Audit; 403 im UI-Test), die Soll-Matrix sagt
„Bibliothek ansehen: Gast ✓“.  Optionen: (a) Gästen nur die Lese-Aktionen freigeben (Feed,
Metadaten, Tabellen-Einstellungen), (b) Bibliotheksbereich für Gäste ausblenden, (c) so lassen.

**Ursprüngliche Aufgabe:**

**Anlass:** Die Rechte-Prüfung steht aus — vor allem für die neuen
Features.  Zu klären, je Rolle (Admin / Programm-Manager / DJ / Gast):
- Settings → Backup (Ordner, Auto-Backup, Download der ZIPs mit
  Config-Passwörtern!) — heute Controller-ACL `preference` wie alle
  Settings-Seiten.
- Import vom FTP-Server (Zugangsdaten!) + Import-Ordner-Pfad.
- Media Library Location (Umzugs-Job!).
- Line-In-Editor nach der Konsolidierung 2026-09-17: Kanäle kann
  jetzt jeder mit Line-Inputs-Zugriff ändern (vorher Admin-Sektion;
  der Aktiv-Schalter wurde am selben Tag ganz entfernt) —
  bewusste Entscheidung auf der Ein-Personen-Instanz, beim Audit
  wieder anfassen.
- Podcasts, Widgets-Konfiguration, Restart-Aktionen.
**Vorgehen bei Go:** Ist-Matrix aus ACL/Controller-Ressourcen erheben,
Soll-Matrix mit dem Operator festlegen, Lücken schließen, Manual
USERS_AND_ROLES aktualisieren.  Aufwand grob 1-2 Tage.

> **Leitlinie (Operator, 2026-09-04):** *„Ich möchte so weit wie möglich
> einen Seamless-Mix beim Wechseln zwischen verschiedenen Inputs
> erreichen."*  Gilt für alle Übergänge File ↔ Webstream ↔ Line-In.
> Darauf zahlen ein: „Quellen vorwärmen — Gate im Bus-Switch",
> „Webstream-Puffer-Nachlauf", das Crossfade-Paket (#2) und die
> Line-In-Latenz-Arbeit.  Bei Bewertungen dieser Punkte ist das
> Kriterium „hörbar nahtlos?" das entscheidende.

Diese sind technisch evaluiert, empfohlen, und können starten sobald
der Operator das Signal gibt.

### ✅ Event-Keys stabil machen — „Option B" (neu 2026-09-04, umgesetzt 2026-09-10)

**Umgesetzt 2026-09-10 (Operator-Go, Punkt 3):** Keys
`<Zeitstempel>#<Typ>-<Identität>` (`make_event_key`), Details im
CHANGELOG „Event-Keys mit Identität".  Option A (Rebinding) bleibt als
Absicherung.  Live-Abnahme: Show-Folge Line-In → Jingles + Webstream →
Line-In ohne Rebinding-Logzeilen (`grep -i rebind logs/playout-stdout.log`).

**Problem:** `player/schedule.py::insert_event` bildet Event-Keys aus
dem Startzeitpunkt und hängt bei Kollisionen `_0`, `_1`, … nach
**Einfügereihenfolge** an.  Show-Record-Start/-End, das
Webstream-Buffer/Output-Paar und der erste Inhalt einer Show teilen sich
regelmäßig eine Sekunde.  Fällt ein solches Event aus dem Abruffenster
(z. B. das Record-End der Vorshow, sobald die Vorshow vorbei ist),
rutschen die Suffixe der Überlebenden nach — derselbe laufende Slot kam
live als `…-09-07-00_0` und einen Refresh später als `…-09-07-00`
zurück (2026-09-04 11:08:17, Teardown + Catch-up = 9 s Loch).

**Stand:** Option A ist umgesetzt (2026-09-04, `ff567ce`): Removed-Check
und Catch-up vergleichen Item-Identität statt Keys und binden nur um.
Live-Abnahme 14:55–15:20: die Wanderung trat erneut auf (Line-In
`…-13-07-00_0` → `…-13-07-00` um 15:08:50, Webstream `_1` → `_0` um
15:12:52) und wurde beide Male per Rebinding ohne Teardown abgefangen.
Das neutralisiert das Symptom vollständig, lässt die Ursache aber
stehen — jeder Refresh produziert weiterhin Rebinding-Logzeilen.

**Option B (empfohlen, Operator-Bauchgefühl 2026-09-04 ebenfalls):**
Keys deterministisch aus Zeitstempel **plus Identität** bilden
(Typ + Row-ID bzw. Show-Instanz), nie aus Einfügereihenfolge.  Dann
gibt es keine Suffix-Wanderung mehr, Logs werden lesbarer
(`2026-09-04-09-07-00#linein-4711` statt `_0`), und Option A wird zur
reinen Absicherung.

**Vorbedingungen / Aufwand:**
- Formatwechsel im ganzen Playout-Modul; Keys sind dort zwar opak
  (nur `start_key`/`end_key` werden aus Zeitstempeln gebildet, nichts
  parst Keys), aber jede Stelle, die Keys loggt oder vergleicht, muss
  einmal durchgesehen werden.
- Sechs Upstream-Fixtures in `backend/playout/tests/player/schedule_test.py`
  pinnen das `_0`/`_1`-Format und müssen nachgezogen werden.
- Sortierung `dict(sorted(events.items()))` bleibt zeitlich korrekt,
  solange das Suffix hinter einem Trennzeichen steht, das nach Ziffern
  sortiert (`#` oder `~`).
- Muss in einem Rutsch stimmen (kein Mischbetrieb alter/neuer Keys);
  Live-Abnahme mit der Show-Folge Line-In → Jingles + Webstream → Line-In.
- ~80–120 Zeilen + Tests, ~3 h.

### ✅ Webstream-Puffer verschiebt und verkürzt das Folgeelement (beobachtet 2026-09-04, durch die Bus-Gates erledigt, abgehakt 2026-09-10)

**Abgehakt 2026-09-10:** mit den Gates aus „Paket 2" schließt
`webstream_stop` zuerst das Gate (Playout-Log 2026-09-08: STOP
15:14:00,016 → „webstream_gate: closed" 15:14:00,065), der Switch
fällt sofort auf den Sendeplan zurück und der Rest im 5-s-Puffer wird
verworfen statt abgespielt; die Folgeelemente der Phase-E-Shows
starteten sekundengenau.  Die Beobachtung stammt vom Nachmittag des
04.09., vor dem Paket.

**Beobachtung (Live-Abnahme 14:55–15:20):** Der Webstream-Zweig hängt
hinter `buffer(buffer=5.0, …)` (Phase-E-Clock-Bridge).  Beim
`webstream_stop` läuft dieser Puffer erst leer, bevor `switch.2` auf
den Scheduled-Zweig zurückfällt — der Showteaser (15:06:08–15:06:58,
50 s) startete daher erst 15:06:13 und wurde um 15:06:58 nach 45 s
abgeschnitten.  Analog um 15:20:05.  Beim Start dagegen 5 s (BBC) bzw.
9 s (cloud.example.org) Stille bis `Switch to amplify` — das ist die
dokumentierte Buffer-up-Latenz.

**Nicht Teil der 2026-09-04-Fixe** (Verhalten war vorher identisch, die
Fixe haben es nur sichtbar gemacht, weil die Übergänge jetzt stimmen).

**Ideenrichtung (nicht evaluiert):** (a) `webstream_stop` mit
`buffer`-Flush statt Leerlaufen; (b) den Folge-Push um die
Pufferlänge vorziehen; (c) Puffer 5 → 2–3 s, gegen Reconnect-
Robustheit abwägen (Phase-E-Lektion: zu kleiner Puffer → „Buffer
emptied"-Flattern).  Vorbedingung: Operator-Go + Hörtest, Sendeweg.

### ✅ Cue-Sheet: überzähliger „end"-Marker bei überholtem STOP (beobachtet 2026-09-04, behoben 2026-09-10)

**Behoben 2026-09-10 (Operator-Go, Punkt 4):** (a) und (b) zusammen —
der Marker wird erst nach dem Ownership-Re-Check geschrieben, und
`start`/`end` tragen `item` = Schedule-Row-ID.  Details im CHANGELOG
(Fixed).

**Mechanismus:** `_on_stop` schreibt `cue_item_end(kind)` *vor* dem
Ownership-Re-Check.  Gewinnt der Nachfolger das Rennen (live bei
**jedem** File→File-Übergang der Fall: „superseded … during
teardown"), ist `_current_event` schon der Nachfolger, und der Marker
landet ~30 ms nach dessen `start`-Marker als „end" seines Typs.  Der
Sidecar (`cue_writer.py`, flache Markerliste, kein Item-Bezug) enthält
dann `start(B) → end(B)` im Abstand von 30 ms.  **Vorbestehend** — der
alte Pfad schrieb denselben Marker und überschrieb danach zusätzlich
die Buchführung.

**Vorbedingung:** Es gibt noch keinen Leser für `*.cues.json` im Repo
(nur Writer + Test).  Sobald der 7-Tage-Catchup / die Cue-Auswertung
gebaut wird, entscheiden: (a) Marker erst nach dem Re-Check schreiben
(überholter STOP schreibt nichts; `start` des Nachfolgers impliziert
das Ende) oder (b) Marker mit Item-Identität (row_id) versehen, damit
der Leser Paare bilden kann.  (b) ist robuster.

### ✅ Quellen vorwärmen — Gate im Bus-Switch (Operator-Idee 2026-09-04, umgesetzt 2026-09-04 abends als „Paket 2", abgehakt 2026-09-10)

**Abgehakt 2026-09-10:** seit „Paket 2" (CHANGELOG „Nahtlose
Eingangswechsel: Bus-Gates, Übergangsfunktionen, Vorwärmen") live —
`PREPARE_LEAD_SECONDS` = 10, Gates `webstream_live`/`linein_live`,
Playout-Log z. B. 2026-09-09 17:06:50 „Prepare … pre-buffering",
17:07:00 „was pre-buffered - opening the gate".  Die Überschrift war
veraltet.

**Idee (Operator):** Webstreams und Line-Ins ~10 s vor dem Play-Zeitpunkt
laden, damit sie beim Start sofort spielen.

**Befund:** Möglich, aber nicht „einfach früher starten" — der Bus
wählt heute jede Quelle, sobald sie `source.is_ready` ist
(`rastatime.liq`: `switch([... (is_ready(webstream), webstream),
(is_ready(linein), linein), ({true}, scheduled)])`).  Früh verbinden
hieße früh auf Sendung = das Vorgänger-Element wird abgeschnitten.
Es braucht ein **Gate**: `webstream_live = interactive.bool(...)`,
`linein_live = interactive.bool(...)`; Prädikat `{webstream_live()
and source.is_ready(webstream)}`; Telnet `var.set`.  Pypo bekommt pro
Event einen zweiten Timer „prepare" bei T−10 s (Verbinden/Capture +
http-Quelle starten, Gate zu), bei T nur noch Gate auf → Umschaltung
sofort; Stop = Gate zu + Quelle stoppen.

**Nutzen:** Webstream-Startstille (5 s = `buffer(buffer=5.0)`-
Vorpufferung; BBC 5–6 s, cloud.example.org 5–9 s) → ~0 s, ohne den
Puffer zu verkleinern (Phase-E-Lektion: kleiner Puffer flattert bei
Jitter).  Line-In-Startlücke → ~0 s.  **Kein Effekt auf das
Abschneiden am Line-In-Ende** (Latenz L bleibt) — siehe Eintrag
„Line-In-Startlücke".

**Randfälle:** Vorgänger ist Line-In auf demselben Gerät mit anderer
Kanalwahl → Capture kann nicht früh gebounct werden (Vorgänger würde
stumm) → kein Prepare, Bounce bei T wie heute.  Gleiche Kanalwahl →
Same-Device-Transition ist schon nahtlos, Prepare überflüssig.
Schedule-Refresh: ein bereits „prepared" Item, das verschwindet, muss
zurückgebaut werden (Gate zu, Quelle stoppen).  DJ auf Sendung: Gate
irrelevant (DJ steht höher im Switch).

**Aufwand:** `.liq`-Template ~40 Zeilen (2 Bools, 2 Prädikate, 4
Server-Kommandos), Telnet-Client +4, Engine +4, Scheduler ~150 Zeilen
(Prepare-Timer, Handler, Refresh-Rückbau), ~12 Tests, Manual 4×.
~1 Tag + Live-Abnahme (Clone-Workflow + Monitor vorhanden).
Eingriff: Bus-Switch + Scheduler = Sendeweg, aber mit klarem Fallback
(Gate-Variablen default `true` = heutiges Verhalten).

**Erweiterung 2026-09-04 (nach der Latenz-Runde, Rest = 2 s vorne und
2 s hinten):** Das Gate kann auch das **Slot-Ende** retten.  Heute
schließt der Nachfolger die Quelle bei E sofort; die 2 s im Puffer
gehen verloren.  Mit Gate: bei E nur `linein_live := false` → der
Bus-Switch wechselt zum Nachfolger **mit Übergangsfunktion**
(`switch(transitions=…)`: alte Quelle ~2 s ausblenden, während ihr
Puffer ausläuft, neue Quelle einblenden) → die letzten 2 s des
Moderators sind hörbar, unter dem beginnenden Jingle; `linein_stop`
+ Capture-Stop erst bei E+3 s (Timer).  Heute hat der Bus-Switch keine
Übergangsfunktionen (nur `cross` innerhalb der Queue).  Gleiches
Prinzip beim Webstream-Ende (5-s-Puffer-Nachlauf → kurzer Crossfade
statt Verzögerung des Folgeelements).  Das ist die technische Form der
Leitlinie „Seamless-Mix".  Aufwand +~0,5 Tag (Transition-Funktion,
verzögerter Stop, Tests), Gesamt ~1,5 Tage.  Designfrage an den
Operator: Crossfade-Länge (1–2 s) und Charakter (echtes Überblenden
vs. „Ducking": Jingle sofort voll, Line-In darunter ausblenden).

**Empfehlung:** Go — nach Paket „Line-In-Latenz" (abgenommen) ist das
der nächste Schritt zur Leitlinie.

**UMGESETZT 2026-09-04 (abends, Go des Operators; Crossfade 1 s,
0 = Ducking):** Teil A (`eabf798`, `b92c08a`, `1a150a0`): Gates +
Übergangsfunktionen im Bus-Switch, Haus-Crossfade aus Settings →
General.  Teil B (`6820158`): Prepare-Timer, Gate-Start, Freigabe
mit Drain, Refresh-Rückbau, Gate-Reset beim Start.  Der exakt
gerenderte Bus-Block wurde isoliert mit Sinus-Quellen geprüft
(Crossfade 1 s: 1,0 s aus / 1,0 s ein; Ducking: neu sofort voll, alt
über 1 s darunter aus).  **Live abgenommen 2026-09-04 19:50–20:22**
(sechs Shows, Crossfade 1 s, Ohr + Monitor): Line-In vorgewärmt 0,15 s
Startlücke, gleiches Gerät nahtlos, Freigaben mit hörbarem Nachlauf,
BBC/Cloud sofort auf Sendung, Showteaser pünktlich.  Zwei
Nachbesserungen (`59c8e8f`): Prepare bei Refresh im Fenster sofort;
gleicher Stream → gleicher Stream als Übergabe.  Zuvor: Sendeausfall
19:26–19:35 durch Typfehler bei den DJ-Armen (`acdde5c`), Lehre
„Prüf-Render in Produktionsform".

### ✅ Cloud-Stream-Aussetzer — Ursache gefunden, Webstream-Wächter gebaut 2026-09-06 (`405b200`), abgenommen 2026-09-08 mit Plan A (`1eb8713`)

**Stand 2026-10-23 (Aufräum-Durchgang):** Wächter plus frische `input.http`-Quelle je Slot (Plan A) seit 2026-09-08 live bestätigt (12:07, Phase E, 17:07, Stall-Test 22:20); Zombie-Eingänge räumt der Reaper ab.  Plan B (Harbor-Relais) bleibt Reserve.

**Beobachtung 2026-09-04 20:07:** Die einzige vorgewärmte Cloud-
Verbindung des Abends (`cloud.example.org:3001`, Prepare 20:06:50,
Gate auf 20:07:00) wurde 17 s nach dem Verbinden vom Server
zurückgesetzt (`Error 10054`), danach Puffer leer → Stille →
Reconnect 20:07:29 → erneut Abriss 20:07:39 → `-138` → Reconnect
20:07:59.  Icecast-Ausgänge blieben verbunden (kein Stream-Abriss),
die Show war aber bis ~20:08 zerhackt.  Die 20:12-Show auf demselben
Stream (Übernahme, kein Prepare) lief fehlerfrei; BBC (vorgewärmt
20:00:53) ebenfalls.

**Hypothesen:** (a) Upstream-Wackler zu genau dieser Zeit (`-138` =
Host unreachable spricht dafür); (b) der Server kickt einen Client,
der während der Gate-zu-Phase nicht liest — rechnerisch stallt die
Kette aber erst nach Bridge-`max` (10 s) + `max_buffer` (10 s) = 20 s,
der Reset kam bei 17 s.

**Test:** Zwei Cloud-Shows mit ≥ 10 s Vorlauf (vorgewärmt) und zwei
per Übernahme/ohne Vorlauf, jeweils Log auf `10054`/`-138` und
„Buffer emptied" prüfen.  Tritt der Reset nur vorgewärmt auf:
Prepare-Vorlauf für Webstreams auf 5 s senken (unter Bridge-`max`)
oder Bridge-`max` erhöhen.

**Ergebnis 2026-09-05 (erledigt):** Vier Cloud-Slots live (11:42–
12:15) plus isolierte Runden (`C:/Temp/prewarm_ab.py`, `prewarm_ab2.py`:
Gate 10 s bzw. 20 s geschlossen, mit/ohne `output.dummy`-Keep-alive,
direkt ohne Vorlauf).  Der Shoutcast-Upstream stallt in **jedem**
Modus (Muster: ~45–65 s Ton, dann „Buffer emptied" → `-138` nach
weiteren 20–25 s → Reconnect), auch mit Keep-alive-Konsument, auch bei
sofort offenem Gate; BBC läuft in allen Modi stabil.  `-138` ist
Windows/MSVC `ETIMEDOUT` (nicht „host unreachable"), `10054` =
WSAECONNRESET.  Hypothese (b) ist damit widerlegt — das Vorwärmen ist
nicht die Ursache.  Follow-up ist ein Upstream-/Netzthema (Cloud-
Server bzw. Strecke), kein Playout-Fix; Pre-Warm bleibt wie gebaut.

**Hörtest des Operators (11:36, Show „vah", Cloud-Stream):** ~60 s
ohne Signal.  Log: Verbindung 11:35:50 (Prepare), erstes dekodierbares
Audio erst 11:36:06 (16 s — länger als der 10-s-Vorlauf), auf Sendung
11:36:11, Puffer leer 11:36:18 (der Server stallte nach 7 s), `-138`
11:36:23, Reconnect dekodiert 11:37:05, wieder auf Sendung 11:37:10 →
52 s Stille.  Gleiches Muster wie in den A/B-Runden.
**Optionen, falls der Upstream so bleibt (Go nötig, je ~30 min):**
(a) `timeout` des Webstream-`input.http` 10 → 5 s und `poll_delay`
2 → 1 s: Erholung ~25 s statt ~50 s; (b) Prepare-Vorlauf für
Webstreams 10 → 15 s (`PREPARE_LEAD_SECONDS` je Typ), damit ein
langsamer Erst-Connect wie hier vor dem Slot-Start fertig ist.

**Bewertung 2026-09-05 abends (Operator: „Können wir den Upstream
angehen?"):** Server ist `DEVAStreamServer 1.4` (DEVA-Broadcast-
Encoder/Appliance, `icy-name: Event Calendar`, 320 kbit/s),
Host `ip10.isp.example.net` (203.0.113.10, the provider), Pfad ~25 ms
ohne Hop-Verluste, ICMP geblockt.  Zwei nackte, ständig lesende
Hörer (`C:/Temp/cloud_probe.py`, 19:09–19:15): 360 von 360 Sekunden
Daten, keine Lücke, kein Abbruch.  Log-Statistik seit 29.08.: die
täglichen 12:07/17:07-Cloud-Shows liefen am 01.–03.09. ohne
Aussetzer; alle Aussetzer treffen die Verbindung in den ersten
6–60 s nach dem Verbinden (02.09. 17:07:18, 04.09. 20:07 Reset nach
17 s, 05.09. 11:36 nach 7 s auf Sendung, 17:06:56 `-138` sechs
Sekunden nach dem Pre-Warm-Connect), die zweite Verbindung hält dann
(heute 17:07–17:15 lückenlos).  Zweite Sonde (`cloud_probe2.py`,
19:17–19:32): zehn frische Verbindungen im 90-s-Takt, jede mit ersten
Daten nach ~150 ms und ohne Lücke; Kontrolle 15 min sauber; der
absichtlich langsame Leser (4 KB/s statt 40) bekam nach 48 s
(192 KB) **keine Daten mehr** und wurde nach 328 s vom Server
zurückgesetzt (10054).  Die DEVA stoppt also einen Client, der nicht
mitliest, und wirft ihn später raus — vom Studio-Netz aus sind frische
Verbindungen abends dagegen unauffällig.  Die Live-Aussetzer fielen
alle in Phasen mit mehreren Verbindungen von unserer IP (Live-Show
plus Tests) bzw. in die Sendezeiten der DEVA — der Betreiber (der
Operator selbst) prüft Listener-Limit, Puffer und Log der DEVA.
**Optionen:** (1) Erholung beschleunigen: Webstream-`input.http`
`timeout` 10 → 3 s, `poll_delay` 2 → 0,5 s, Bridge 5 → 10 s, optional
`format="mp3"` per Webstream-Zeile (Autodetect kostet ~5 s) — ein
Stall unter ~10 s wird unhörbar überbrückt, ~1 h; (2) **Dauerverbindung
(„pinned")** für diesen Stream: Quelle bleibt 24/7 verbunden, Slot-
Start öffnet nur das Gate — nutzt den Befund „frische Verbindungen sind
fragil, stehende halten"; entweder Flag am `webstream`-Datensatz mit
Scheduler-Sonderfall (Release schließt nur das Gate) oder zweite
`input.http`-Quelle mit eigenem Bus-Arm, ~½ Tag; (3) Server-Seite:
DEVA-Weboberfläche (Listener-Limit, Puffer, Logs) durch den Betreiber
prüfen; (4) falls der Inhalt eine produzierte Schleife ist: als Datei
in die Library, kein Netz im Sendeweg.  Empfehlung: 1 sofort, 3
parallel anfragen, 2 wenn die Sonde die Fragilität frischer
Verbindungen bestätigt.

**Umgesetzt 2026-09-05 (Operator-Go, `860ebee`): Option 1.**
`timeout` 3 s, `poll_delay` 0,5 s, Bridge 10 s (`max` 20 s), Webstream-
Vorlauf 20 s (`WEBSTREAM_PREPARE_LEAD_SECONDS`, Line-In bleibt 10 s).
Nebenbefund E1 (`C:/Temp/prewarm_drain.py`): bei geschlossenem Gate
liest Liquidsoap 100 s lang durchgehend weiter (`webstream.buffer_length`
≈ 0, Server sah keinen blockierten Send) — das Vorwärmen erzeugt
keinen Backpressure, die DEVA-Aushungerung trifft uns dadurch nicht.
**A/B E2 (`C:/Temp/stall_ab.py`, lokaler Server, der jede Verbindung
30 s nach dem Connect für 6 s schweigt, ohne Burst beim Reconnect):**
alte Werte — erster Stall vom Startpuffer geschluckt, zweiter Stall
hörbar (11 s Stille: 6 s Stall + 5 s Neu-Puffern); neue Werte — erster
und zweiter Stall unhörbar (Timeout nach 3 s, Reconnect + Decode in
~2 s), dritter Stall hörbar (14 s Stille), weil jeder Reconnect ~5–6 s
Puffer kostet und der Testserver nichts nachliefert.  Lehre: **ein**
Stall bis ~9 s wird überbrückt, wiederholte Stalls innerhalb einer
Minute leeren die Bridge trotzdem; und wenn es doch zum Aussetzer
kommt, dauert das Neu-Puffern jetzt 10 s statt 5 s.  Die echte DEVA
stallt pro Verbindung höchstens einmal (Show-Start) und hält ~5 s
Client-Puffer, der beim Reconnect als Burst kommt — damit füllt sich
die Bridge nach jedem Reconnect wieder.
Option 4 entfällt (Live-Signal).  Option 2 (Dauerverbindung) bleibt
🟡 in Reserve: die Sonden zeigten frische Verbindungen abends stabil;
Option 3 macht der Operator (betreibt die DEVA selbst): Listener-Limit,
Puffer, Log zu den Stall-Zeiten 02.09. 17:07:18, 04.09. 20:07:17,
05.09. 11:36:13 und 17:06:50.

**Live-Testlauf 2026-09-06 (zwei Phasen, sechs Cloud-Slots): Option 1
war der falsche Weg, echte Ursache gefunden, Wächter gebaut
(`405b200`).**  Von acht Shows liefen drei tot bis Slot-Ende (Signal
weg ab +10 s), zwei zeigten am Anfang den falschen Stream.  Diagnose
am echten DEVA:
- **Der Server ist gesund.** Sonde vom Studio: eine Einzelverbindung
  liefert 20 s makellos in jedem der acht Zyklen; zehn gleichzeitige
  Verbindungen 40 s durchgehend, die elfte bekommt `HTTP 503 Too many
  connections` (Listener-Limit 10, `DEVAStreamServer 1.4`).
- **input.http erkennt einen Stall MITTEN im Stream nicht.** Zwischen
  „Buffer emptied" und dem Slot-Ende steht KEIN Reconnect im Log; das
  `-138`/die ffmpeg-Assertion kommen erst beim Teardown.  Das
  `timeout` (3 s) gilt nur beim Verbinden, nicht für einen stillen
  Read mitten im Stream.  Die stehengelassene Zombie-Verbindung belegt
  einen der zehn DEVA-Plätze → nach ein paar toten Slots `503` → tote
  Slots.  Erklärt die Verschlechterung über den Lauf (Show 1 gut, 2
  erholt, ab 3 tot).
- **Widerlegt:** Rückstau/Nicht-Leser (Liquidsoap liest bei
  geschlossenem Gate durchgehend weiter, `C:/Temp/prewarm_deva.py`);
  ffmpeg-`reconnect`-Optionen (hängen in einer Reconnect-Schleife,
  `rwtimeout_test.py`).
- **Option 1 verschlimmerte beides:** Bridge 5→10 s verdoppelte das
  Falscher-Stream-Fenster, Vorlauf 10→20 s die Leerlaufzeit.  **Zurück-
  genommen** auf Bridge 5 s / Vorlauf 10 s; `timeout` 3 s / `poll`
  0,5 s bleiben.
- **Wächter (der Fix):** Während ein Webstream sendet, pollt der
  Scheduler alle 2 s `source.is_ready(webstream)` (Telnet
  `webstream.ready`); nach zwei toten Abfragen, die auf eine lebende
  folgen, sauberes `webstream.stop` + `webstream.start`.  Frische
  Verbindung < 200 ms, sauberer Stop gibt den DEVA-Platz frei.  End-
  to-End bewiesen (`C:/Temp/watchdog_repro.py`, Server verstummt
  dauerhaft): zwei Stalls, zwei saubere Erholungen in ~6 s statt tot.
  Konstanten `WEBSTREAM_WATCHDOG_INTERVAL_SECONDS` 2,0 /
  `WEBSTREAM_WATCHDOG_STARVE_TICKS` 2.
- **Erledigt 2026-09-08:** Stall-Tests unter Plan A (DEVA 10 s bzw.
  60 s stromlos, 08:22/08:26 und 22:20): Erholung wie gebaut, Operator
  zufrieden („kurzer Hacker, verschmerzbar").  Der folgende Punkt ist
  damit abgehakt.
- **Offen (historisch):** Live-Abnahme am 2026-09-07 (Operator will die Erholung
  hören und die Latenz bis zur Rückkehr messen; Konstanten ggf.
  straffen).  Der „falsche Stream am Anfang" ist nur auf ~5 s
  zurückgestutzt (Bridge-Rest des Vorgänger-Streams), nicht beseitigt
  — eigener Punkt „Bridge leeren", unten.

### ✅ Webstream: falscher Stream (~5 s) am Slot-Anfang nach einem anderen Stream (neu 2026-09-06, erledigt 2026-09-08 durch Plan A)

**Befund:** Beim Umschalten auf einen ANDEREN Webstream spielt der Bus
zuerst den gepufferten Rest des vorherigen Streams — die Clock-Bridge
(`buffer`) ist FIFO und gibt den alten Inhalt zuerst aus.  Live am
2026-09-06 mehrfach gehört (5–20 s, verschlimmert durch die Option-1-
Bridge von 10 s; nach dem Zurücknehmen wieder ~5 s).  Betrifft nur den
Wechsel zwischen VERSCHIEDENEN Streams, nicht denselben Stream und
nicht Datei→Stream.
**Fix-Optionen (Go nötig):** (a) beim Wechsel die Bridge frisch
aufsetzen — `source.dynamic` mit einer neu erzeugten `buffer()`-Quelle
(die Signatur braucht ein Funktions-Argument, `2026-09-06` erste
Fassung scheiterte am fehlenden Argument; korrekt: `source.dynamic(id=…,
fun () -> buffer(...))` plus `.set(...)` beim Wechsel); (b) Bridge auf
2 s verkleinern (Phase-E-„Haker"-Risiko, jetzt vom Wächter abgefedert);
(c) beim Anderer-Stream-Start das Gate erst öffnen, wenn `webstream.
ready` NACH dem Start neu wahr wurde UND die Bridge einmal
durchgelaufen ist.  Empfehlung: (a), im Replikat testen bevor live.
**Beobachtung 2026-09-07 (Phase C, derselbe Stream):** Auch beim
SELBEN Stream hört der Operator in den ersten ~5 s einen kurzen
„Hacker" (Slots 2 und 3; Slot 1 mit leerer Bridge nicht): die Bridge
gibt erst 5–10 s alten Inhalt des vorigen Slots aus, dann folgt der
Zeitsprung zum frischen Material.  Messbar: `webstream.ready` war
schon 11,6 s VOR dem Slot wahr (vor dem Vorwärmen), weil die Bridge
nach dem Slot-Ende voll bleibt.  Fix (a) behebt beides.
**✅ Erledigt 2026-09-08:** mit der frischen Quelle pro Slot (Eintrag
„Webstream-Eingang: frische Quelle pro Slot" unter „Cloud-Stream-
Aussetzer") bekommt jeder Slot eine neue Bridge — kein Rest, kein
Hacker.  Live-Abnahme mit der nächsten Cloud-Sendung.

### ✅ Webstream: 5 s alte Puffer-Reste spielen nach einem PLAYOUT-Neustart (neu 2026-09-05, erledigt durch Plan A, geprüft 2026-09-09)

**Geprüft 2026-09-09 (Operator-Go):** seit Plan A (frische Quelle pro
Slot, `1eb8713`) tauscht jedes `webstream.stop` eine leere Quelle
(`source.fail()`) ein und verwirft die alte Brücke; nach dem 17:07-Slot
meldete Telnet `webstream.status = stopped`, `webstream.ready = false`.
Ein PLAYOUT-Neustart (`reset_gates`) findet also keine Reste mehr vor.

**Befund 17:50:52:** Beim PLAYOUT-Neustart öffnete `reset_gates()`
beide Gates; die Webstream-Bridge (`buffer(buffer=5.0)`) hielt noch
Reste vom 17:15 gestoppten Cloud-Stream, `source.is_ready(webstream)`
war damit wahr → der Bus schaltete für 5 s auf 35 min alten Cloud-Ton
(„Switch to amplify" 17:50:52, „Buffer emptied" 17:50:57).  Betrifft
jeden PLAYOUT-Neustart nach einer Webstream-Show, hörbar auf Sendung.
**Fix-Optionen (Go nötig, ~1 h):** (a) Gates beim Reset geschlossen
lassen und im nicht-vorgewärmten Start-Pfad explizit öffnen; (b) die
Bridge beim Release leeren (kein Telnet-Kommando vorhanden → Quelle
per `webstream.url` auf leer + kurzes `start/stop` ist kein Flush);
(c) `webstream_live` erst öffnen, wenn `webstream.buffer_length` nach
einem `start` wieder wächst.  Empfehlung: (a).

### ✅ „Latency is too high" jede Sekunde auf `clock.portaudio_clock` (verschwunden seit 2026-09-05, abgehakt 2026-09-09)

**Abgehakt 2026-09-09 (Operator-Go):** `liquidsoap.log` zählt am
2026-09-04 81.222 dieser Warnungen, am 2026-09-08 noch 5, am 2026-09-09
keine.  Verschwunden mit den Änderungen vom 05.09. (synchrone Queue
`request.queue_sync`, kein Dauer-Poller mehr); kein Test mehr nötig.

**Befund 2026-09-04:** ~3.560 Warnungen pro Stunde, den ganzen Tag,
seit dem Main-Output-Umbau (Monitor über `buffer(buffer=2.0, bus)` +
`clock.assign_new(id="portaudio_clock", sync="cpu")`).  Betrifft den
lokalen Monitor-Ausgang (Tascam), **nicht** den Sendeweg (Icecast-
Uhr meldet nichts).  Werte 0,3–1,2 s „catchup".  Kandidaten: `sync="cpu"`
gegen die Gerätetaktung des Tascam (44,1 kHz), Blockgröße/Latenz von
`output.portaudio`, `buffer`-Größe.  Nebenwirkung: 60 MB Log/Tag.
Test: Werte bei Jabra vs. Tascam als Main Output vergleichen;
`settings.log.level` für die Uhr senken, falls harmlos.

**Ergebnis 2026-09-05:** Ursache ist das Zusammenspiel
`clock.assign_new(sync="cpu")` + `output.portaudio` (blockierende
Writes, `self_sync=true`): der Ausgang taktet die Uhr über die
Gerätesamplerate, `sync="cpu"` will sie zusätzlich an der Wanduhr
halten → jede Sekunde „catchup".  Beweis ex negativo: nach dem Reboot
um 11:15 verschwanden die Meldungen (4 statt 3.560/h) — weil die
Instanz auf einem **DirectSound**-Gerät landete, dessen blockierender
PortAudio-Write ein Stub ohne Wirkung ist (kein Ton, keine Taktung).
Die Meldung ist also das Zeichen für einen FUNKTIONIERENDEN WASAPI-
Ausgang; harmlos für den Sendeweg, aber 60 MB Log/Tag.
**Fix-Optionen (Go nötig):** (a) `sync="auto"` für die `portaudio_clock`
— die Uhr folgt dem Gerät, `buffer(buffer=2.0)` fängt die Drift zur
Haupt-Uhr ab (so ist die Bridge gedacht); Risiko: bei einem Gerät ohne
echte Taktung (DirectSound-Stub!) liefe die Uhr frei → dann muss der
Geräte-Fix (Eintrag „PortAudio-Index instabil") zuerst kommen; (b)
`settings.log.level` der Uhr senken (Symptom kaschieren).  Empfehlung:
(a) zusammen mit dem Geräte-Fix, ~1 h inkl. Prüf-Render.
**Umgesetzt 2026-09-05 (`462d684`):** (a) `sync="auto"`; Replika mit
dem Tascam (MME): „Switching to self-sync mode", 0 Warnungen.

### ✅ „possible source leak, 61 sources" (letzte Warnung 2026-09-05, abgehakt 2026-09-09)

**Abgehakt 2026-09-09 (Operator-Go):** letzte Warnung am 2026-09-05
17:50 (58 Quellen), seither keine — die Quellen sammelten sich mit dem
alten `request.dynamic`-Poller an, der am 05.09. entfernt wurde.

**Befund:** Warnung seit 2026-09-03 (54 Quellen), am 2026-09-04 abends
59–61; Liquidsoap-Speicher 232 MB nach 53 min.  Jeder Bus-Übergang
erzeugt `add`/`fade_in`/`fade_out`/`track_audio_amplify`-Quellen, die
Queue-Crossfades ebenso.  Test: Quellenzahl und Speicher über einen
Sendetag beobachten (Zählung aus „Current sources" im Log); steigt sie
monoton, Übergangsquellen nach `transition_length` prüfen.

**Ergebnis 2026-09-05:** Falscher Alarm.  Die Warnung feuert ab
`settings.clock.leak_warning` (Default 50); unsere Kette hat ~45
statische Quellen, jeder Bus-Übergang/Queue-Crossfade legt kurzzeitig
10–13 dazu (`clock.dump_all_sources`: `fade_in`/`fade_out`/`audio.add`/
`source.dynamic`/`track_audio_amplify`, dazu je Übergang ein `fail`-
Clock-Stub) und die Zahl pendelt zurück (50 → 63 → 50 → 59 → 50).
Nicht monoton, kein Quellen-Leck.  Fix: `settings.clock.leak_warning := 200`
im Template — umgesetzt 2026-09-05 (`462d684`).  **Das echte
Speicherleck ist ein anderes** — siehe nächster Eintrag.

### ✅ Liquidsoap-Windows-Speicherleck: ~5 KB pro `Unix.select` — Milderung umgesetzt 2026-09-05 (`462d684`, `1dbeb71`), geschlossen 2026-09-15 (7-Tage-Neustart)

**Stand 2026-10-23 (Aufräum-Durchgang):** Speicherwoche ausgewertet (≈ 8,5 MB/h Leerlauf), `RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS=7` seit 2026-09-15; Liquidsoap 2.4.6 seit 2026-10-21 auf Haupt- und Standby-Dienst.  Die echte Heilung (Upstream-Fix) steht als 🟡 im nächsten Item.

**Befund 2026-09-05:** Die Live-Instanz (Start 11:15:27) wuchs auf
3,2 GB um 13:11 (Mittel 0,46 MB/s; 0,15 MB/s im Leerlauf, bis
0,8 MB/s während Shows).  `runtime.memory` (Telnet): OCaml-Heap
konstant 78 MB; `runtime.gc.full_major` + `compact` geben nichts frei
→ C-seitig.  Read-only-Speicheranalyse (`C:/Temp/memscan*.py`,
`structdecode.py`, `symlookup.py` über die COFF-Symboltabelle der
liquidsoap.exe): 16-MB-NT-Heap-Segmente voller nie freigegebener
Blöcke à 2032 + 3104 Byte (Einheit 5136 Byte), Funktionszeiger darin
= `read_pipe_poll`, Felder = Windows-HANDLEs des Duppy-fd-Sets.  Das
ist OCamls Windows-Emulation von `Unix.select` (`otherlibs/win32unix/
select.c`, SELECTDATA + Worker-Thread für Pipes; Liquidsoap 2.4.4 ist
mit OCaml 4.14.1 gebaut).  **Jeder `Unix.select`-Aufruf des Duppy-
Schedulers leakt ~5 KB.**  Bekannt als savonet/liquidsoap #1122
(2020, „Memory leak on windows using telnet commands", offen).
Vor dem Reboot lief die Instanz 15,5 h — die Rate hängt an der
Wakeup-Frequenz, nicht an der Laufzeit.

**Auslöser (Replika-Bisektion, `C:/Temp/leak_*.py`, Kopien der Live-
.liq mit eigenen Ports/Mounts):** frische Instanz ohne Requests bleibt
flach — mit PortAudio auf jedem Gerät, mit drei Icecast/FFmpeg-
Encodern, nach einer Webstream-Show, mit dauerhaft offener oder halb
geschlossener Telnet-Verbindung, und auch nach einem Titel aus der
Initial-Queue.  **Ein expliziter `scheduled.push` im laufenden Betrieb
(so pusht der Playout jeden Titel) startet den asynchronen Fetch-Task
von `request.dynamic`; sobald die Queue leer ist oder ein Request
scheitert, pollt der Task mit `retry_delay` (Default 0,1 s) für immer
weiter** — ein erfolgreicher Titel danach beendet ihn nicht.  Gemessen:
ein Push → +50–80 KB/s, zwei Pushes → +100 KB/s; live ~33 Selects/s
= 0,15 MB/s im Leerlauf, in Shows mehr.  Telnet-Kommandos kosten je
~2 Selects (vernachlässigbar).  Fehlende Datei = „Unknown protocol
URI", unlesbare Datei = „Error while checking file's content" (der
Jingle „StationID Friska Viljor.mp3" schlägt mit
`Channel_layout.Unsupported` fehl — eigener Punkt, siehe unten).

**Milderungen gemessen (Replika, 150–180 s):**
- `retry_delay={2.0}` (eigene `request.queue`-Kopie mit Parameter):
  Leck ~10 KB/s statt 50–100; Pushes starten sofort — **außer** nach
  einem Decoder-Fehler, dann wartet der nächste Push bis zu
  `retry_delay` (bei 5 s gemessen: Start erst beim nächsten Poll).
- **`synchronous=true`** an `request.dynamic` (Kopie der Stdlib-
  `request.queue` mit diesem Parameter): **flach** (124–126 MB), auch
  nach fehlgeschlagenem Push; alle Pushes sofort vorbereitet.  Die
  Auflösung läuft dann im Telnet-Handler-Thread (lokale, bereits
  heruntergeladene Dateien: Millisekunden) — kein Duppy-Task, kein
  Polling.  Schutz: `timeout=5.0` an der Queue, damit eine kaputte
  Datei den Push (und damit den Playout-Telnet-Aufruf) nicht 20 s
  blockiert.

**Optionen (Trade-offs, Go nötig):**
1. **Template-Fix:** `scheduled_q` auf die synchrone Variante umstellen
   (Stdlib-`request.queue` kopiert, `synchronous=true`, `timeout=5.0`);
   Prüf-Render mit DJ-Armen, Unit-Test auf den gerenderten Block,
   Live-Abnahme einer Jingle-Folge.  ~1,5 h.  Restrisiko: Pushes von
   Nicht-Datei-URIs (gibt es im Scheduled-Pfad nicht).
2. **Betriebs-Sicherung:** Speicher-Schwelle im Preflight (Warnung ab
   2 GB im UI) und ein geplanter Neustart PLAYOUT → LIQUIDSOAP in der
   Nacht als Netz und doppelter Boden (Stream-Abriss ~5 s).  ~2 h.
3. **Upstream:** Meldung an savonet mit dieser Beweiskette (5136 Byte
   pro Select, `read_pipe_poll`, Trigger `request.dynamic`-Retry);
   Fix wäre ein OCaml-5-Build oder ein Socketpair statt Pipe für den
   Duppy-Wakeup.  Zeit bis Fix unbekannt.
**Empfehlung:** 1 sofort (behebt den einzigen dauerhaften Poller),
2 als Schutznetz, 3 parallel.  Bis dahin: Speicher der Instanz
beobachten (`Get-Process liquidsoap`), Neustart ab ~4 GB.

**Umgesetzt 2026-09-05 (Operator-Go):** Option 1 als
`request.queue_sync` im Template (`462d684`), Option 2 als
Preflight-Warnung `liquidsoap_memory_high` (2048 MB, Fehler ab 4096)
plus nächtlicher Neustart im ruhigen Fenster ab 04:00 durch den
Scheduler (`1dbeb71`, `RASTATIME_LIQUIDSOAP_NIGHTLY_RESTART`).
Replika des Produktions-Renders gegen Icecast + Tascam: Speicher flach
(94 MB konstant), alle Pushes sofort, auch nach Fehl-Push.  **Offen:**
Option 3 — Entwurf liegt in
`docs/upstream/2026-09-05-liquidsoap-windows-unix-select-leak.md`,
Operator postet ihn bei savonet.

**Vorfall 2026-09-06/07 — Nacht-Neustart in Absturzschleife (behoben
2026-09-07):** beide 04:01-Neustarts endeten in einer NSSM-Schleife bis
08:21 (Display schlief → HD-Audio-Endpunkt `DELL U2419HC` weg →
PortAudio-Indizes verschoben; PLAYOUTs Geräteliste stammte vom
Prozessstart; Namens-Probe scheiterte mit MME error 2; Fallback
`device_id=18` öffnete ein anderes Gerät; `nssm restart` Exit 1 →
dreifacher Retry; Preflight blind, weil nur Prozesse > 90 s beurteilt).
Fix: Re-Enumeration vor jeder Auflösung, „per Name oder gar nicht",
Verifikation per `uptime`, Bleibt-oben-Prüfung, Preflight
`liquidsoap_unavailable`.  Details CHANGELOG / Architektur-Addendum
2026-09-07.  Aktiv nach PLAYOUT-Neustart; erste scharfe Nacht danach
im Log prüfen (`grep "Nightly" logs/playout-stdout.log`).

### 🟡 Liquidsoap-Upgrade als echte Heilung des `Unix.select`-Lecks (Operator 2026-09-09, evaluiert 2026-09-09: Defer; erneut evaluiert 2026-10-28: Defer)

**Stand 2026-10-28 (Operator: Defer):** Die Vorbedingung „Windows-Build auf OCaml 5" ist seit
2026-10-09 erstmals erfüllt, aber nur als Release Candidate: **2.5.0-rc1** liefert ein win64-Zip auf
**OCaml 5.5.0** mit allen benötigten Bibliotheken (portaudio, stereotool, ffmpeg-av 2.0.0, srt, ssl,
samplerate, winsvc); ebenso der Rolling-Build `45249fd-2.5.0` (2026-10-05).  Unser 2.4.6 bleibt auf
OCaml 4.14.1.  Gegen ein Upgrade jetzt: savonet rät selbst von Produktion ab; 2.5 lässt Rückrufe
parallel auf mehreren Kernen laufen (unsere Skripte teilen Referenzen zwischen Rückrufen — Frame-
Zähler, Quellen-Umschalter, Gains; Rückfall `settings.scheduler.legacy`); Bruch bei Fade-
Übersteuerungen aus den Metadaten (trifft `rt_cross`); Daemon-Modus entfernt; ffmpeg-Bindung 2.0,
Encoder nun mehrfädig (`threads=1` für altes Verhalten).  Ob das Leck weg ist, ist **offen**: OCamls
`select_win32.c` hat in 5.x dieselbe Bauart (SELECTDATA je Aufruf + Arbeitsthreads), savonet #1122
seit 2020 unverändert offen.  **Nächster Schritt, wenn gewünscht:** reine Replikat-Messung mit dem
rc1-Build (Operator lädt das Zip nach `C:\Temp`; `leak_compare.py` / `wd_cost_probe` mit eigenen
Ports, kein Live-Kontakt, 2–3 h) — das Ergebnis entscheidet, ob sich das Upgrade nach 2.5.0 final
überhaupt lohnt.  Upgrade selbst frühestens mit 2.5.0 final + Windows-Build + Replikat-Bench.

**Evaluierung 2026-09-09 (Go, Reihenfolge-Punkt 4):** Stand savonet:
2.4.5 (15.06.2026, win64-Zip 47 MB) ist die neueste Version mit
Windows-Build; die Rolling-Version 2.5.x (18.08.2026) verlangt OCaml 5.5
und hat keinen Windows-Build.  Die `liquidsoap-2.4.5-win64.config` weist
**OCaml 4.14.1** aus — derselbe Compiler wie 2.4.4, also dieselbe
`win32unix/select.c`.  Messung (`C:/Temp/liq245/leak_compare.py`, 400
`uptime`-Kommandos über eine offene Telnet-Verbindung): Minimal-Skript
2.4.4 = 3 KB, 2.4.5 = 2 KB je Kommando; **produktionsnahes Replikat**
(`make_replica_prod.py`: echter Render, Telnet 8823, Harbor 8831,
Icecast-Mounts `-leaktest`, Dummy statt PortAudio) **2.4.4 = 46 KB,
2.4.5 = 48 KB je Kommando** — kein Unterschied; das Leck skaliert mit
dem fd-Set, nicht mit der Liquidsoap-Version.  2.4.5 prüft unseren
Render (`--check`) sauber und hat alle benötigten Operatoren; seine
Fixes (Crash bei EOF externer Eingänge, Crossfade außerhalb des Clock-
Threads, `Strings.Mutable`-Leck) treffen bei uns kein bekanntes Problem.
**Empfehlung: Defer.**  Bleiben bei 2.4.4; erneut prüfen, sobald savonet
einen Windows-Build auf OCaml 5 veröffentlicht (2.5.x) — dann dieselbe
Replikat-Messung wiederholen.  Der 2.4.5-Download liegt in
`C:\Temp\liq245` (Zip + entpackt) für spätere Tests.

**Status:** Idea — Operator 2026-09-09: „Wir merken uns dieses Leck mit
diesem Windows-Build.  Unter Umständen updaten wir irgendwann einmal
zu einer aktuelleren Version von Liquidsoap."  Bis dahin gilt der
Betrieb mit den Milderungen (Option d, kein Telnet-Poll, geplanter
Neustart alle ~7 Tage, Standby-Fallback).
**Stand der Milderungen (2026-09-09):** Leerlauf ~5 MB/h (ursprünglich
~150), Webstream-Slot-Start +7–12 MB einmalig.
**Vorbedingungen für ein Upgrade:**
- Ein Windows-Build einer neueren Liquidsoap-Version, dessen `Unix.select`
  nicht mehr pro Aufruf leckt (OCaml 5 / socketpair-basiertes Select oder
  korrigiertes `win32unix/select.c`) — vorab mit `telnet_leak_probe`/
  `wd_cost_probe` im Replikat messen (Kommando-Kosten, Verbindungs-Kosten,
  `thread.run.recurrent`-Tick).
- Gleiche Fähigkeiten wie 2.4.4: `%ffmpeg`-Encoder (mp3/aac/ogg),
  PortAudio-Ausgang per Gerätename, `input.harbor`, `input.http` mit
  `source.dynamic`, `http.post`, `bus.on_frame`, Telnet-Server.
- Replikat-Test des vollen Renders (`liquidsoap --check` + Laufzeit gegen
  Icecast + Tascam) und der Standby-Render; Prüfung, ob der wieder-
  verwendete `input.http` (Duppy-Weckbyte) und das DJ-Auflegen (30-s-
  Harbor-Timeout) in der neuen Version anders reagieren.
- Wartungsfenster mit Rückweg (alte `liquidsoap.exe` behalten; NSSM-
  Pfad umschalten).

### ✅ Liquidsoap-Leck: Kosten pro Telnet-Kommando — Poll-Design (neu 2026-09-07, abgeschlossen 2026-09-09; Scheduler-Poll-Rückfall entfernt 2026-09-15)

**Messung 2026-09-07 an der Produktionsinstanz (nichts auf Sendung):**
jede Telnet-**Verbindung** +262 KB, jedes **Kommando** über eine offene
Verbindung +87 KB (≈17 `Unix.select` à ~5 KB); offene, stille
Verbindung kostet nichts.  PLAYOUTs Client ist persistent, also:
SourceSwitcher-Statuspoll alle 5 s ≈ 66 MB/h Leerlauf (≈1,6 GB/Tag),
Webstream-Wächter alle 2 s ≈ 157 MB pro Webstream-Stunde; der 1-s-
Messpoller der Phase C allein +340 MB in 20 min.  Der nächtliche
Neustart (seit 2026-09-07 gehärtet) ist die tägliche Nullstellung;
die 2048-MB-Warnung wird bei mehreren Webstream-Stunden am Tag
trotzdem erreicht.
**Optionen (Go nötig):** (a) Switcher-Poll 5 s → 10–15 s (DJ-Umschalt-
Latenz steigt entsprechend; ~1 GB/Tag gespart, 1 Zeile); (b) Wächter-
Intervall 2 s → 4 s (Erkennung 8 s statt 4 s, halbe Kosten, 1 Zeile);
(c) Wächter in Liquidsoap selbst (`thread.run.recurrent` alle 2 s +
`source.is_ready(webstream)` + Gate-Prüfung, stop/start im Prozess,
~9 MB/h; Scheduler pollt gar nicht; Template-Änderung + Test im
Replikat, ~2 h); (d) Switcher ereignisgesteuert über Harbor-
`on_connect`/`on_disconnect` (größerer Umbau).  Empfehlung: (c) + (a);
(d) später.  Echte Heilung nur upstream (OCaml 5 / socketpair).

**Stand 2026-09-07 abends:** (c) umgesetzt, aber als **Frame-Zähler**
statt Timer — Replikat-Messung über 15 min: Telnet-Poll +57 MB (66 KB/
Kommando), `thread.run.recurrent`-Timer +25 MB (~31 KB/Tick; die „~9
MB/h" von oben waren falsch, das Leck pro Select skaliert mit dem
fd-Set), `bus.on_frame`-Zähler +0,1 MB = flach.  Live nach Neustart
PLAYOUT → LIQUIDSOAP (Details CHANGELOG „Webstream-Wächter läuft jetzt
in Liquidsoap selbst").  **(a) vom Operator abgelehnt** (DJ-Latenz),
**(b) hinfällig**, **(d) offen**: Leerlauf-Wachstum der
Produktionsinstanz weiterhin ~150 MB/h (19:34 1582 → 19:49 1620 MB),
2048-MB-Banner erscheint daher täglich am Abend, Nacht-Neustart setzt
zurück.  Scheduler-Poll bleibt als Rückfall (`RASTATIME_WEBSTREAM_
WATCHDOG=scheduler`) und als Übergangs-Notnagel, wenn eine ältere .liq
geladen ist; nach einer Woche ohne Auffälligkeit entfernen.

**Stand 2026-09-09 — (d) umgesetzt (Ziel c des Operators):** Harbor-
Callbacks `on_connect`/`on_disconnect` posten `source=master|show&
status=on|off` an PLAYOUTs Listener (`/source-event`); PLAYOUT
übernimmt sofort, verifiziert 1 s nach jedem Ereignis und sonst alle
`RASTATIME_DJ_RECONCILE_SECONDS` (120 s) per Telnet; eine alte .liq
ohne Callbacks wird erkannt (Probe `rastatime.source_events`) und wie
bisher alle 5 s gepollt.  Replikat: Verbinden → Ereignis in
Millisekunden, Kick sofort, Auflegen erst nach dem 30-s-Harbor-Timeout
(wie der Status-Poll zuvor; eigener 💡-Eintrag unten).  Erwartetes
Leerlauf-Wachstum danach wenige MB/h statt ~150 MB/h.  **Offen:**
Speicher der LIQUIDSOAP-Instanz eine Woche beobachten (2048-MB-Banner,
Task-Manager, `memscan`), dann `RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS`
auf 7–30 setzen.  **Live seit 10:19 (PLAYOUT 10:19:03, LIQUIDSOAP
10:19:24, Probe im Log „posts harbor events").  Messung 10:20–10:50,
nichts auf Sendung: Private Bytes 97 → 104 MB = 14 MB/h** (vorher
~150 MB/h).  Der Rest ist erklärt: der Telnet-Server trennt stille
Verbindungen nach 30 s (`settings.server.timeout`), beide PLAYOUT-
Clients verbinden sich daher alle 2 min neu (30 Neuverbindungen in
30 min à ~262 KB ≈ 16 MB/h).  Umgesetzt (Go 2026-09-09):
`settings.server.timeout.set(-1.)` im Template → erwartet ~5–8 MB/h;
live seit 11:25 (Operator-Neustarts).  **Nachmessung 11:27–11:57,
nichts auf Sendung: 96 → 103 MB = wieder 14 MB/h.**  Die
Neuverbindungen sind weg (keine „New client"-Zeilen mehr nach dem
Wiederanbinden 11:27:37), waren aber nicht der Rest: übrig bleiben
3 Telnet-Kommandos je 120 s (Scheduler `uptime` zur Neustart-Erkennung
+ Umschalter `master_dj.status`/`show_dj.status`) ≈ 155 KB je
Kommando bei der jetzigen fd-Menge.  Dritter Schritt (Go 2026-09-09,
umgesetzt): Neustart-Erkennung über die Prozesstabelle (PID/Alter der
Hauptinstanz, ohne Telnet; `uptime` nur Rückfall) und Verifikations-
Intervall 120 → 600 s → ~0,4 Kommandos je 120 s, erwartet ~2 MB/h,
weiche Grenze erst nach ~4 Wochen; dabei behoben: die Prozess-Probe
nahm seit dem Standby-Dienst die älteste = Standby-Instanz (jetzt
`main_instances` per Skriptname).  **Nachmessung 16:40–17:10 (PLAYOUT
seit 16:39): ruhiger Teil 16:40–17:05 93 → 95 MB = ~5 MB/h** (vorher
14, ursprünglich ~150); der Webstream-Slot 17:07 kostete beim Start
einmalig +7 MB (frischer input.http + Brücke, bekannt) und lief dann
flach.  Damit: weiche Grenze 1536 MB im Leerlauf nach ~12 Tagen, mit
einigen Webstream-Slots pro Tag nach ~6–7 Tagen → `RESTART_EVERY_DAYS`
7 ist der realistische Wert, 30 nicht.  Rechnung für das Intervall: bei 14 MB/h erreicht die
Instanz die weiche Grenze 1536 MB nach ~4 Tagen, bei ~8 MB/h nach
~8 Tagen → 7 Tage realistisch, 30 nicht (harte Grenze 3072 MB nach
~15 Tagen).

### ✅ 24/7-Programm: geplanter Neustart an der Titelgrenze + Standby-Fallback (2026-09-09, Go a+b — in Betrieb seit 2026-09-15, Aufhol-Seek `56e6dc5` 2026-10-02)

**Stand 2026-10-23 (Aufräum-Durchgang):** Intervall 7 Tage, Speicher-Auslöser 1536/3072 MB, Einstellungs-Neustart per Fingerprint (`6be216a`), RASTATIME-STANDBY mit Liquidsoap 2.4.6; Go-Live-Block 3 (`a8d87f1`) erledigt.

**Befund:** Mit durchgehendem Programm (normal bei Example Radio, um 04:00
läuft eine Playlist) fand der Nacht-Neustart nie einen ruhigen Moment
und entfiel → Speicher wächst 150–180 MB/h unbegrenzt.
**Umgesetzt:** a) Auslöser Fenster/alle N Tage/Speicher weich 1536 MB
im Fenster/Speicher hart 3072 MB jederzeit (`RASTATIME_LIQUIDSOAP_
RESTART_EVERY_DAYS|_AT_MB|_HARD_MB`), Ausführung im ruhigen Moment oder
zwischen zwei Datei-Titeln (`_on_file_start`); b) Standby-Quelle
`standby.liq` (Dienst RASTATIME-STANDBY, `nssm-install-standby.ps1`)
und Icecast-Fallback-Mounts → keine Hörer-Trennung, ~2 s Stille an
einer Titelgrenze.  **Inbetriebnahme durch den Operator:** PLAYOUT neu
starten (rendert standby.liq), `nssm-install-standby.ps1` als Admin,
RASTATIME-ICECAST einmal neu starten (einmalige Trennung), Standby-
Mounts in `status-json.xsl` prüfen.  **Ziel c) = Option d** (Switcher
ereignisgesteuert, Leck weg): umgesetzt 2026-09-09 (Leck-Eintrag oben);
`RESTART_EVERY_DAYS` auf 7–30 setzen, sobald eine Woche Speicherverlauf
flach ist.  Offen: Live-Abnahme des Titelgrenzen-Neustarts in der ersten
Nacht mit Programm.

### ✅ DJ-Auflegen erst nach 30 s erkannt (Harbor-Timeout, Windows-Build) — umgesetzt 2026-09-09 (`timeout=5.`)

**Umgesetzt (Operator-Go 2026-09-09, Reihenfolge-Punkt 2):** der Renderer
setzt `timeout=5.` an beiden Harbors (`RASTATIME_HARBOR_TIMEOUT_SECONDS`,
Minimum 1).  Kern des Problems: PLAYOUT schiebt keine Titel nach, solange
es einen DJ für live hält → nach dem Auflegen bis zu 25 s leere
Warteschlange.  Replikat: Trennen nach 5,06 s gemeldet.  Aktiv nach
PLAYOUT- und LIQUIDSOAP-Neustart.

Replikat 2026-09-09 (Befund): schließt ein DJ-Client nur den Socket, meldet
`input.harbor` auf dem Windows-Build das Ende nicht sofort (`select`
sieht das FIN nicht), sondern erst mit „Timed out after waiting for
30.00 sec" — Audio fällt wegen des 5-s-Puffers trotzdem sofort auf den
Sendeplan zurück, nur Dashboard-Status und Scheduler-Reaktion hängen
30 s nach (vorher mit dem Status-Poll genauso).  Option: `timeout=`
am `input.harbor` auf z. B. 10 s senken (Trade-off: ein DJ mit 10 s
Netzstörung fliegt raus).  Operator-Entscheidung; kein Handlungsdruck.

### ✅ Statisches Harbor-Rückfall-Passwort in rastatime.conf ersetzen (Operator 2026-09-10) - DONE 2026-10-24
**Stand 2026-10-24:** `stream.harbor.main_password` / `show_password` ersetzt (PLAYOUT rendert, Liquidsoap 12:02 mit neuen Harbors); Icecast source/relay/admin in `C:\RASTATIME\config\icecast.xml` (die Datei, mit der der Dienst läuft) und Settings → Streams (alle drei Ausgänge) neu gesetzt.  Lehren: die Kopie unter `C:\Tools\Icecast` ist tot; nach jeder Änderung der Datei Icecast neu starten; Settings-Werte per Kopieren einsetzen (ein Tippfehler an Position 7–9 kostete 12:16–12:23 den Stream).

**Nachtrag 2026-09-13:** beim Rendern des Replikats fiel auf, dass auch das
Icecast-Quellpasswort (Settings → Streams, Source Password) noch der
Auslieferungsstandard ist; bei derselben Gelegenheit mit ändern (Icecast-
Konfiguration + Settings → Streams + LIQUIDSOAP-Neustart).

**Status:** Idea/Defer — vom Operator am 2026-09-10 für später notiert.
`stream.harbor.main_password`/`show_password` sind noch Installations-
Platzhalter.  Seit den UI-Logins greifen sie nur, wenn PLAYOUT nicht
erreichbar ist (Benutzer `source`), also gerade im Notfall.  To do:
beide Werte in rastatime.conf durch echte Passwörter ersetzen, dann
PLAYOUT (rendert) und LIQUIDSOAP neu starten; Werte nie ins Log/Chat.

### ✅ DJ-Logins: die Oberfläche wird zur Wahrheit (Operator-Go Option 2, umgesetzt 2026-09-10, Host-Login live abgenommen 2026-10-03)

**Nachtrag 2026-10-03 (Live-Readiness):** fünf Runden mit BUTT als registrierter
Host `djuser` (UI-Login) an Testshow 2315, 19:44–19:50 — vor Sendebeginn abgelehnt,
Login akzeptiert → Switcher 17 ms → Audio nach 5-s-Puffer, sauberes Trennen → Timeout
5,00 s → Resume +76,2 s, falsches Passwort abgelehnt ohne Nebenwirkung, harter
Abbruch → ECONNRESET → Resume +124,7 s.  Alle drei Login-Arten (Master, Custom, Host)
sind damit live abgenommen.

**Befund 2026-09-10:** BUTT-Login schlug fehl.  Die Harbors prüften nur
`source` + statisches Passwort aus rastatime.conf; Settings → Streams
zeigte Port 8000 (Icecast-Ära), der Harbor hörte auf 8001; Master-Source-
und per-Show-Logins aus der UI wurden nie benutzt.
**Umgesetzt:** Harbor-`auth` → PLAYOUT `/dj-auth` → Legacy
`check-live-stream-auth` (Master aus Settings, Show = laufende Show mit
Host- oder Custom-Login); statisches Passwort nur als Rückfall bei
unerreichbarem PLAYOUT; Ports/Mounts aus `stream.inputs` (jetzt 8001,
main/show).  Details CHANGELOG „DJ-Logins".  **Live-Abnahme 2026-09-10
13:20–13:23 (Operator, BUTT als Master Source in einer eigenen
Test-Show, drei Runden):** Login → `dj-auth … accepted` → Switcher
`scheduled -> master` binnen 25 ms, Audio-Umschaltung nach dem 5-s-
Harbor-Puffer; sauberes Trennen → Harbor-Timeout 5,00 s → `master off`
+ „Resume scheduled … at +86.6s" in derselben Sekunde; harter
Prozessabbruch → `ECONNRESET` sofort → `off` + Resume nach 0,8 s, Audio
zurück, sobald der gepufferte DJ-Ton abgespielt war (~9 s).  Operator:
alle Übergänge klangen gut.  **Show-Login 13:35/13:36 ebenfalls
abgenommen:** Login über den Custom-Login der laufenden Show akzeptiert,
Switcher `scheduled -> show` nach 22 ms, Audio nach dem 5-s-Puffer,
Trennen → Timeout 5,0 s → `show off` + Resume an der richtigen Stelle.

### ✅ Gerenderte Einstellungen ohne manuellen Neustart (DONE 2026-09-16)

**Operator-Frage 2026-09-16:** „Muss ich nach dem Aktivieren/Deaktivieren des
24/7-Recordings immer den Dienst neu starten?  Kann man das automatisch
durchführen?" — Evaluierung: Go, auch für den Main Output.  Umgesetzt
(`6be216a`): Fingerprint der gerenderten
Einstellungen, Abgleich bei jedem Refresh, geplanter Neustart im ruhigen
Moment oder an der Titelgrenze.  Nicht umgesetzt (💡 bei Bedarf): Ein/Aus
der Aufnahme ganz ohne Neustart per Telnet (`recording_hourly.start/stop`,
Ordner als interaktive Variable) — ~1 Tag, Format/Bitrate bräuchten den
Neustart trotzdem.
**Live 2026-09-16 10:32 (Bitrate 128 → 192):** Refresh 10:32:35 erkannte die
Änderung, Render, LIQUIDSOAP-Neustart, wieder oben 10:32:38 — dabei gefunden
und behoben: `output.file` kürzte die laufende Stundendatei — `append=true`
(`bfa216e`) half nicht (ffmpeg-Muxer), daher Fortsetzung in `<Stunde>-00.2.mp3`
+ `parts` im Sidecar (`3cb5e33`); außerdem übernimmt der Pfad jetzt auch ein beim
PLAYOUT-Start geändertes Skript (`render_restart_pending`).
**Live 2026-09-16 12:37 (Fortsetzungsteile):** PLAYOUT-Start 12:37:30 mit
geändertem Skript → Neustart im ruhigen Moment, LIQUIDSOAP wieder oben
12:37:34; `12-00.mp3` (ab 12:00:00, 54 MB) unversehrt, `12-00.2.mp3` ab
12:37:32, Rotation 13:00 normal.  `parts` im Sidecar erscheint erst mit der
nächsten Marke der Stunde (in Stunde 12 kam nach 12:37 keine mehr).
**Live 2026-09-16 16:53 / 17:24 (Ordner + Bitrate):** Ordnerwechsel nach
`D:\\recordings\\24-7` um 16:53 sofort übernommen; Bitrate 192 → 128 um
16:59 erst um 17:24 — die 30-Minuten-Sperre galt auch nach Erfolg (behoben,
`4edc6ec`).  ffprobe: 192 kbit/s bis 17:24:01, dann
128 kbit/s in `17-00.2.mp3`.

### ✅ Cue-Marker-Test der 24/7-Aufnahme (Arbeitsreihenfolge 7a, DONE 2026-09-16)

**Ablauf:** Operator schaltet 24/7-Aufnahme ein (MP3 128 kbit/s,
`C:\\Users\\studio\\Music\\Permanent Recordings`, Aufbewahrung 10 Tage — der
Aufräum-Thread löschte beim PLAYOUT-Start 15 Tagesordner von Juni/August, wie
vorgegeben), Neustart PLAYOUT (rendert `recording_hourly`) und LIQUIDSOAP
09:53; zwei Test-Shows „testshow" 09:55–10:00 und „testshow2" 10:00–10:05, je
ein Titel + Station-ID (Crossfade), Show-Wechsel genau auf der Stundengrenze.

**Ergebnis (`C:/Temp/optd/cue_check.py 2026-09-16 09|10`):**

| Stunde | Marker | Befund |
|---|---|---|
| 09 | show start 3300,18; track start 6162 (3300,18); track start 6163 (3587,11); track end 6163 (3598,08) | Paare konsistent, Item-Kennungen vorhanden; 6162 hat keinen eigenen End-Marker — der Start von 6163 impliziert ihn (Fix 2026-09-10 `2b208a0` wirkt: kein 30-ms-Nachzügler mehr) |
| 10 | show end/start 0,09; track start 6164 (0,09); track start 6165 (287,12); track end 6165 (299,08) | Paare konsistent; Show-Grenze auf der Stundengrenze in die neue Datei geschrieben |

Offsets gegen das Playout-Log: 09:55:00,162 → t=3300,18; 09:59:47,060 →
3587,11; 10:00:00,064 → 0,09; Abweichung ≤ 0,1 s.  Audio: `09-00.mp3` 6,3 MB
= 6,6 min (Start 09:53:24 bis Rotation exakt 10:00:00), `10-00.mp3` läuft.
Die Wiedervereinigung nach dem LIQUIDSOAP-Neustart (PLAYOUT 09:55:05
„restarted under PLAYOUT", `recording.stop` an die Show-Aufnahme) hat die
Stunden-Aufnahme nicht berührt.

**Befund umgesetzt (Operator-Go 2026-09-16, `642dd0c`):**
`audio_start` + `audio_start_offset` im Sidecar, aktiv nach PLAYOUT-Neustart.
**Ursprünglicher Befund:** Bei einer angebrochenen
ersten Stunde (Aufnahme startet mitten in der Stunde — täglich nach dem
04:00-Neustart, sowie nach jedem manuellen Neustart) beginnt die Audiodatei
nicht am Stundenanfang, die Marker zählen aber ab Stundenanfang.  Die
Cue-Datei kennt nur `hour_start`, nicht den tatsächlichen Aufnahmebeginn; ein
Catch-up-Player müsste ihn aus der Dateierstellzeit ableiten.  Vorschlag:
Feld `audio_start` (Erstellzeit der Audiodatei) beim ersten Marker der Stunde
in die Cue-Datei schreiben (~15 Zeilen in `cue_writer.py` + Test), Handbuch
RECORD_PER_HOUR §4.1 ergänzen.  Vorbedingung: Operator-Go.

### ✅ Scheduler-Poll-Rückfall entfernen (fällig ab 2026-09-15, Operator 2026-09-09) — DONE 2026-09-15

**Erledigt 2026-09-15 (Operator-Go, `de822e4`):** Kriterien
erfüllt (kein Stall, ein regulärer Reap, 14 von 15 Starts ≤ 3 s, einer 8 s
mit erfolgreichem zweiten Versuch vor Slot-Beginn, Nacht-Neustarts sauber),
Umfang wie geplant umgesetzt, Standard-Render byte-gleich; Details CHANGELOG
„Removed" und ARCHITECTURE §23.31.  Wirksam nach PLAYOUT-Neustart.
**Ursprünglicher Plan:** Nach einer ruhigen Woche mit Plan A + Reaper (live seit 2026-09-08
22:45) den Telnet-Poll-Rückfall aus PLAYOUT ausbauen: Modus-Schalter
`RASTATIME_WEBSTREAM_WATCHDOG`, Poll/Reconnect-Pfad im Scheduler, Probe
„hat die geladene .liq den internen Wächter", Scheduler-Modus-Stub des
Renderers, zugehörige Tests, Handbuch-Satz EN/DE/FR/ES, CHANGELOG
„Removed".  Wirksam nach PLAYOUT-Neustart, LIQUIDSOAP unberührt
(Standard-Render bleibt gleich), risikofrei für den Sendebetrieb.
Kriterien „ruhig": keine Wächter-Reconnects außer echten Stalls,
`reaped=0` außerhalb von Stall-Tests, alle Starts 1–4 s, Nacht-Neustart
täglich sauber.  Operator wird ab dem 15.09. erinnert.

### ✅ Webstream-Eingang: frische Quelle pro Slot (Plan A, 2026-09-08, `1eb8713`, live bestätigt 2026-09-08)

**Befund 2026-09-08:** Live-Stall-Test (DEVA zweimal stromlos) erholte
sich wie gebaut (11 s bzw. Ausfalldauer + 5 s), aber Phase D danach:
zwei Vorwärm-Starts dekodierten erst nach 48 s / 97 s, der BBC-Slot kam
nie auf Sendung, anschließend hing jeder Start an der Produktions-
instanz > 90 s in „starting"/„polling", Stop in „stopping", plus BBC-
Zombie-Verbindung (`ffmpeg_io.ml:121 Assertion failed`).  Ursache im
Quelltext: `input.http` verbindet über EINEN Duppy-Async-Task mit
Pipe-Weckbyte; auf dem Windows-Build wird das Weckbyte unter Last spät
oder doppelt zugestellt.  Replikat-Aufteilung (je 6 Start/Stop-Zyklen):

| Replikat | Ergebnis |
|---|---|
| Grundgerüst | 12/12 in 3,7 s |
| nur Icecast-Ausgänge | 1 Hänger („polling", > 100 s) |
| nur PLAYOUT-Telnet-Poll (5 s) | 1 Hänger („polling", 110 s) |
| Icecast + Poll + PortAudio | 1 Hänger („starting"), 1× 19,6 s |
| Icecast + Poll, Warten auf „stopped" vor Start | 2 Hänger |
| **frische Quelle pro Zyklus (source.dynamic), Icecast + Poll** | **9/9 in 3,7 s (Cloud) / 0,7 s (BBC)** |

**Umgesetzt (Operator-Go „Plan A"):** `source.dynamic(id="webstream")`
als Bus-Arm, `webstream.start` = neuer `input.http` + neue Bridge,
`webstream.stop` = stoppen und verwerfen, Wächter erholt sich mit
frischer Quelle; Telnet-Vertrag unverändert.  Kosten ~1 Thread/Slot bis
zum Nacht-Neustart.  **Plan B (falls A enttäuscht):** Relais in PLAYOUT
holt den Stream per HTTP (Socket-Timeout = Stall-Erkennung in Python)
und schiebt die Bytes als Source-Client in `input.harbor` (wie der
Line-In-Feeder); Liquidsoap öffnet dann keine HTTP-Quellen mehr.
Aufwand ~1 Tag.  **Live-Abnahme 2026-09-08 bestanden:** Cloud-Sendung
12:07 (Vorwärmen −10 s, Dekodieren +3 s, Gate 12:07:00, keine Stille)
und Phase E 15:00 (drei Cloud-Slots + BBC: jeder Slot mit frischer
Quelle `webstream_in_5…8`, Dekodieren 3 s bzw. 0 s, Hörer-Ton exakt zum
Slot-Start, keine Wächter-Ereignisse, Operator: alle vier „gut
gelungen").  **Bekannte Kosten:** ~12 MB und ~1 Thread pro Slot-Start
bleiben bis zum Nacht-Neustart (verworfene Quelle/Bridge werden nicht
freigegeben); bei wenigen Slots/Tag vernachlässigbar gegenüber dem
Leerlauf-Leck.  **Stall-Test unter Plan A live 22:20 (DEVA zweimal
stromlos):** Erholung über frische Quellen 6–7 s nach Rückkehr des DEVA
(Stille 29 s / 58 s = Ausfall + Bridge), kurzer „Hacker" beim Übergang
von Stille auf den frischen Puffer (Operator: verschmerzbar).  Befund:
verworfene Eingänge pollten weiter und hielten nach der Rückkehr je
einen DEVA-Platz (Stop geht in `input.http` verloren, solange es einen
toten Server pollt) → **Reaper** im Frame-Zähler (`webstream_reap`,
`start`+`stop` beim ersten „connected"), Replikat: jede verworfene
Quelle binnen 3 s weg.  Aktiv nach Neustart PLAYOUT → LIQUIDSOAP.

### ✅ Jingle „StationID Friska Viljor.mp3" ist für Liquidsoap unlesbar (neu 2026-09-05) — Fehlalarm, geklärt 2026-09-10

**Geklärt 2026-09-10 (Operator-Go, Punkt 1):** die Datei, die der
Replika-Push am 05.09. ablehnte, war nicht der Jingle, sondern der
**Artwork-Cache** der Library: `imported/<owner>/artwork/<Dateiname>`
ist die Cover-Grafik als Text-Datei (`data:image/...;base64,...`), dazu
die Größen `-32`/`-64`/`-128`/`-256`/`-512` (Data-URI) und `.jpg`
(binär).  Weil der Track-Dateiname selbst auf „.mp3" endet, heißt die
Cache-Datei ebenfalls „StationID Friska Viljor.mp3" — Inhalt beginnt
mit `data:ima`, mutagen: „can't sync to MPEG frame".  Der echte
Jingle liegt unter `imported/2/Example Radio/StationID/StationID Friska
Viljor.mp3.mp3` (Analyzer hängt die Endung an): MPEG-1 Layer 3,
320 kbit/s, 48 kHz, Stereo, 9,96 s, ID3v2.3 mit Cover; Liquidsoap
`request.resolve` = true, Dauer 9.96 s.  Kein Handlungsbedarf; ein
Library-Scan nach unlesbaren Dateien bleibt ein Preflight-Kandidat
(💡, nicht dringend).

**Befund:** Replika-Push der Datei aus `media/imported/2/artwork/`
scheitert mit `[decoder:2] Error while checking file's content:
Audio_converter.Channel_layout.Unsupported` — ein Kanal-Layout, das
der Decoder nicht wandelt (vermutlich Mono/Mehrkanal-Tag).  Im Live-
Betrieb würde der Titel still ausfallen UND den Retry-Poller starten.
**Test:** `ffprobe` auf die Datei (Kanäle/Layout), Datei als Stereo
neu kodieren oder in Liquidsoap `audio_to_stereo`/Decoder-Settings
prüfen; danach Library auf weitere Dateien mit demselben Layout
scannen (Preflight-Kandidat: „Datei nicht dekodierbar").

### ✅ PortAudio-Geräteindex instabil → `device_name` statt `device_id` — umgesetzt 2026-09-05 (`1dbeb71`), gehärtet 2026-09-07 (`e66e675`) und 2026-09-14 (`9b0aa3e`)

**Befund:** Der Index desselben Tascam-WASAPI-Endpunkts war 11:15 = 14,
12:10 = 18, 12:33 = 15 (sounddevice und Liquidsoaps PortAudio stimmen
überein; Endpoints kommen und gehen — Jabra-USB, HDMI).  Nach dem
Reboot löste PLAYOUT 11:15:18 Index 14 auf, Liquidsoap öffnete
11:15:28 Index 14 = inzwischen Realtek: **der Main Output lag den
ganzen Tag auf der Realtek-Onboard-Buchse** (Session-Sonde
`C:/Temp/audio_sessions.py <pid>`, pycaw in `C:/Temp/pylibs`), auf
dem Tascam kam nichts an.  Zweite Gefahr: ein ungültiger Index beim
Öffnen (`Invalid number of channels` / `Invalid sample rate` / WDM-KS
„Blocking API not supported") ist eine unbehandelte Exception im
Clock-Thread → Prozess-Exit 2 → NSSM startet mit derselben .liq neu →
**Neustart-Schleife = Sendeausfall** (heute 11:15:15 einmal passiert,
gerettet nur, weil PLAYOUT dazwischen neu gerendert hatte).
**Semantik `device_name` (gemessen):** exakter Namensvergleich, erster
Treffer in PortAudio-Reihenfolge (MME → DirectSound → WASAPI → WDM-KS);
MME-Namen sind auf 31 Zeichen gekürzt.  „Tascam-Lautsprecher
(US-16x08)" (30 Zeichen) → **MME-Eintrag** (8 Kanäle, blockierend OK,
Windows resampelt; Session landet auf dem Tascam); „Realtek-
Lautsprecher (Realtek(R) Audio)" → DirectSound (Stub, kein Ton!).
Nicht-Treffer → Fehlermeldung listet alle Gerätenamen (Prozess-Exit).
**Optionen (Trade-offs, Go nötig):**
1. Renderer schreibt `device_name="<PortAudio-Name>"` statt
   `device_id` — indexunabhängig, aber Host-API nicht wählbar (Tascam →
   MME statt WASAPI: höhere Latenz, kein Mix-Format-Zwang mehr).
   ~2 h inkl. Resolver-Anpassung, Prüf-Render, Tests.
2. `device_id` behalten, aber der Boot-Race-Fix (Option 2 dort:
   PLAYOUT startet LIQUIDSOAP nach dem Render) plus **Geräte-Watchdog**:
   Session-Sonde alle 15 min im Preflight — liegt die Liquidsoap-
   Session nicht auf dem gewählten Endpunkt → Warnung im UI.  Löst
   den Index-Drift zwischen Render und Öffnen nicht.  ~3 h.
3. Beides: `device_name` für Robustheit + Watchdog für Sichtbarkeit.
**Empfehlung:** 3, beginnend mit 1.  **Betriebsregel bis dahin:**
nie LIQUIDSOAP allein neu starten — immer PLAYOUT (rendert den Index
neu) → LIQUIDSOAP, danach Session-Sonde: Session muss auf
„Tascam-Lautsprecher (US-16x08)" liegen.

**Umgesetzt 2026-09-05 (Operator-Go, `1dbeb71`):** Option 3.
Renderer schreibt `device_name=` wenn der erste exakte Namens-Treffer
ein Ausgang auf MME/WASAPI ist und im blockierenden Probe öffnet
(Tascam → MME-Eintrag), sonst weiter `device_id=` mit Begründung im
Log; Boot-Race-Fix (PLAYOUT startet LIQUIDSOAP im 10-min-Boot-Fenster
selbst neu); Preflight-Watchdog `main_output_session_missing`
(Session-Sonde alle 15 min, pycaw/comtypes im venv).  Replika:
Session liegt auf dem Tascam.  Die Betriebsregel bleibt für manuelle
Neustarts außerhalb des Boot-Fensters sinnvoll (Index-Drift zwischen
Render und Öffnen ist mit `device_name` aber entschärft).

### ✅ Line-In-Startlücke: Capture-Kette verkürzen (neu 2026-09-03, Paket umgesetzt und abgenommen 2026-09-04, abgehakt 2026-09-09)

**Abgehakt 2026-09-09:** das Paket „Line-In-Latenz" (unten) ist seit
2026-09-04 live und abgenommen — Startlücke 6 → 2,0 s, Abschneiden am
Ende 6 → ~2 s.  Die restlichen ~2 s sind die Kette selbst; weiter nur
über „Quellen vorwärmen — Gate im Bus-Switch" (💡 oben).  Der folgende
Absatz ist der Stand vor dem Paket.

**Stand (vor dem Paket):** Die Lücke zwischen Show-Ende und erstem hörbaren Line-In-
Signal liegt bei **~6 s** (vorher ~7 s).  Der 2026-09-03er Tuning-
Schritt (`input.http` `max_buffer` 4,0 → 2,0 s, `poll_delay` 2,0 →
0,5 s, http-Quelle parallel zum Feeder-Start scharfgeschaltet) hat nur
~1 s gebracht — `max_buffer` ist **nicht** der dominierende Anteil.

**Messung (15:15-Show):** PLAY bei +0,005 s, `linein_start_http` bei
+0,054 s (Parallel-Arming greift), ffmpeg meldet „streaming" bei
+1,6 s — bis Liquidsoap die Quelle übernimmt vergehen aber weitere
~4 s.  Der Löwenanteil steckt also in der Capture-Kette selbst:
Gerät öffnen → sounddevice-Feeder-Health-Check (~1,5 s) → ffmpeg-
Encoding → genug MP3 im Icecast-Mount, damit ein Decoder einrastet.

**Evaluierung 2026-09-04 (nach Hörtest 15:55–16:20, Go ausstehend):**
Der Operator hat die Sekunden live ins Mikrofon gesprochen — die
**letzten ~6 s der Line-In-Show fehlen** auf dem Stream.  Das ist
dieselbe Größe wie die Startlücke: die **Durchlauf-Latenz L** der
Kette.  Was zur Studiozeit t gesprochen wird, erreicht den Stream bei
t+L; beim Slot-Ende E steckt alles aus [E−L, E] noch in der Kette und
wird mit dem Schließen der Quelle verworfen.  Vorwärmen behebt nur die
Startlücke, NICHT das Abschneiden — nur ein kleineres L hilft beidem.

Aufschlüsselung von L (~6 s) — **korrigiert nach Messung am echten
Mount (16:56, vier isolierte Hörer):**
- ~~Icecast `burst-size` 65535 B (2,7 s)~~ — der `/linein-capture`-
  Mount hat seit 2026-05-13 bereits `burst-size 0` (`config/icecast.xml`
  ist die Live-Konfiguration, `-c C:\rastatime\config\icecast.xml`).
  Meine erste Zuordnung war falsch.
- **FFmpeg-Format-Autodetection ≈ 5 s** (dominant): Icecast-
  `access.log` zeigte Quelle und Hörer ab +0,0 s verbunden, Audio ab
  +0,7 s, Decoder erst bei +6 s.  Hörer mit Default-Argumenten: 6 s;
  mit `format="mp3"`: **1 s**; `format` + Probe-Argumente: 2 s; nur
  Probe-Argumente: 6 s.  Ein ffmpeg-HTTP-Server im Reinraum zeigte das
  nicht (1 s) — er sendet einen Header, Icecast-Hörer steigen mitten
  im Datenstrom ein.
- `input.http max_buffer` = 2,0 s → permanente Latenz.
- Decoder + Switch-Transition ≈ 0,5–1 s.
- Feeder → ffmpeg: 0,1 s; ffmpeg bereits `nobuffer/low_delay/flush_packets`.
- Nur Startlücke: Health-Check `time.sleep(1.5)`.

**Paket „Line-In-Latenz" — UMGESETZT 2026-09-04 (Go des Operators):**
1. `linein_http`: `format="mp3"` (Konstante `LINEIN_HTTP_FORMAT`).
2. `max_buffer` 2,0 → 1,0 s.
3. Health-Check 1,5 → 0,75 s (`_STARTUP_HEALTH_CHECK_S`).
Kein ICECAST-Neustart nötig; PLAYOUT + LIQUIDSOAP.  **Live-Abnahme
2026-09-04 17:45–17:50 (Operator zählt Sekunden ins Mikrofon + Monitor):
Startlücke 6 → 2,0 s** (Feeder streamt +0,93 s, Decoder bereit +2,0 s,
keine Decoder-Fehler), **Abschneiden am Ende 6 → ~2 s**.  Damit ist
das Paket abgenommen.  Die verbleibenden 2 s an beiden Enden sind die
Kette selbst (Feeder-Start + Poll + Decoder bzw. Puffer + Decoder) —
weiter nur über „Quellen vorwärmen — Gate im Bus-Switch" (Start) und
den dort beschriebenen Gate-Off-Crossfade (Ende).

Die verbleibenden ~2 s sind normale Sendeketten-Latenz; Moderatoren
enden entsprechend früher (Studio-Praxis, im Manual dokumentieren).
Nicht empfohlen: „Drain" am Slot-Ende (Quelle L Sekunden länger halten)
— verschiebt jedes Folgeelement um L, Jingles/Stundenwechsel unpünktlich.

### ✅ Testplan erstellen (neu 2026-09-02, Reihenfolge-Punkt 14, DONE 2026-10-06)

**Stand 2026-10-23 (Aufräum-Durchgang):** `docs/operator/TEST_PLAN.md` (Abnahme-Checkliste A1–A6, Restore-Probe A6.2 `facab94`), `scripts/run_tests.ps1` für die drei Suiten (`8a974a7`); Soll seit 2026-10-22: unit 739/38, playout 819/3, api 151.

**Status (alt):** Idea — Operator-Wunsch 2026-09-02, Umfang noch zu klären.
**Kontext:** Bisher wird punktuell getestet (pytest-Suiten für
playout/audio/api, plus manuelle Live-Verifikation nach UI-Commits
laut Projektregeln).  Was fehlt, ist ein **zusammenhängender,
dokumentierter Testplan** — insbesondere für die Dinge, die nur
live prüfbar sind (Sendekette, Line-In, Recording, Show-Übergänge).
**Vor der Evaluierung mit dem Operator zu klären:**
- Zielgruppe: nur Operator-Selbsttest, oder übergabefähig für Dritte?
- Umfang: reine Abnahme-Checkliste (manuell) vs. automatisierte
  Regressionsschicht vs. beides?
- Auslöser: vor jedem Release / nach Maschinenwechsel / periodisch?
- Soll die Live-Verifikations-Konvention aus den Projektregeln darin
  aufgehen?
**Erfahrungswert aus der Line-In-Abnahme (2026-09-01/02):** die
teuersten Fehler waren NICHT im Code (Voice-Clarity-APO, Erdschleife,
verklemmter Capture-Handle).  Ein guter Testplan braucht daher auch
**Umfeld-Checks** (Windows-Audio-Effekte aus, Pegel/Rauschabstand
messbar, Geräte-IDs aktuell), nicht nur Software-Tests.

### ✅ Line-In: Kanal-Auswahl auf Multi-Input-Devices (DONE 2026-08-31, `e91ae9b`)

**Status:** Implementiert nach Operator-Go 2026-08-31 — Code + Tests +
Doku committet (`e91ae9b` Feature, `e003f08` Manual/Architecture).
**Wichtige Abweichung vom Evaluierungs-Plan:** Der PoC (Schritt 1)
widerlegte die WASAPI-shared-Annahme — das Windows-Mix-Format des
Tascam-Endpoints steht auf Stereo und PortAudio deckelt hart;
exclusive lehnt der Treiber ab, DirectSound liefert Stille, WDM-KS
kann kein Blocking-Read.  **MME** liefert nachweislich alle 16
echten Kanäle (Per-Lane-Bitvergleich des ADC-Rauschens) und wurde
der Feeder-Modus.  Zweite Abweichung: Der Live-Pfad ist die
Liquidsoap-Engine (F-2, dshow direkt in-process) — dafür kam eine
zweite Source `input.http(id="linein_http")` auf den lokalen
`/linein-capture`-Mount hinzu (Phase-F-Muster), per `fallback` in
denselben Switch-Arm gefaltet; Stereo `1/2` bleibt unverändert auf
dshow-direkt.
**Verifiziert:** Feeder live gegen das Tascam (16 ch @ 48 kHz, Kanäle
5/6 → Stereo); UI-Picker live (Tascam → 24 Optionen, Jabra → „Mono
1"); playout-Suite 295 passed, audio-unit 196 passed.
**Offen (Deploy + Abnahme):**
1. **PLAYOUT-Dienst-Neustart** (rendert rastatime.liq mit
   linein_http; kurze On-Air-Unterbrechung → Operator wählt den
   Moment).  Bis dahin: Multichannel-Pfad inaktiv, Stereo-Betrieb
   unverändert.
2. Operator legt die Studio-Line-Ins an (ein Line-In pro Paar) und
   fährt einen Hörtest über eine geplante Line-In-Show auf einem
   Paar > 1/2.
3. Alt-Zeilen einmal neu speichern (device_name-Pflicht für den
   Feeder; ohne Namen fällt der Pfad laut loggend auf dshow 1/2
   zurück).

Ursprüngliche Evaluierung (2026-08-31, als Referenz):
**Anforderung:** Am US-16x08 hängen mehrere Studios (ein Stereo- bzw.
zwei Mono-Inputs pro Studio).  Ein Line-In soll nicht nur das Device,
sondern auch **welche Kanäle** (Stereo-Paar oder Mono-Kanal) wählen.

**Befund (Ist-Zustand, live verifiziert):**
- Windows exponiert das US-16x08 als **einen** 16-Kanal-WASAPI-
  Endpoint („Mikrofon", channels: 16) — keine Per-Paar-Devices.
  Device-Manager liest die Kanalzahl bereits aus (WAVEFORMATEX).
- Das Feature ist **halb gebaut**: `rastatime_linein.channel_mapping`
  (DB + Domain-Validierung + API) und sogar das UI-Feld „Channel
  Mapping" (Komma-Indizes, `0,1`) existieren — aber die Capture
  (`FfmpegLineinCapture`, dshow) **wendet das Mapping nie an**.
- Und sie **kann es dort auch nicht**: der Tascam-dshow-Pin bietet
  laut `-list_options` **max. 2 Kanäle** (= fix Inputs 1+2); `-channels
  16` wird abgelehnt.  Die 16 Kanäle sind nur via WASAPI erreichbar;
  der ffmpeg-Build hat kein WASAPI-Input (nur dshow/openal).

**Lösungsweg (Option A, empfohlen):** Kleiner Python-**WASAPI-Feeder**
(sounddevice/PortAudio, shared mode) öffnet den 16ch-Endpoint,
extrahiert die `channel_mapping`-Kanäle (Paar → Stereo, ein Kanal →
Dual-Mono) und pipet s16le-PCM an ffmpeg-stdin; ffmpeg encodiert
unverändert weiter nach `/linein-capture`.  Bestehender
Watchdog-Pfad bleibt wirksam (Feeder-Stall → ffmpeg-`time=`-Freeze;
Device-Verlust → PortAudio-Error → Pipe-EOF → bestehende
Restart-Logik).  **2-Kanal-Devices bleiben auf dem bewährten
dshow-Pfad** — der Feeder greift nur bei >2-Kanal-Devices.
UI: Textfeld → Picker („Input 1/2", „3/4", …, „Mono 5", gespeist aus
`channels` der Device-API).
**Verworfen:** Tascam-Mixer-Routing (nur global, nicht pro Studio),
Liquidsoap-Umbau (bricht Phase-B-Design), virtuelle Audio-Kabel
(Fremd-Infra im Sendepfad).

**Aufwand:** Feeder ~150–250 LoC + Capture-Anpassung + UI-Picker
~100–150 LoC + Tests + Manual (4 Sprachen); neue Dependency
`sounddevice` (pip-only, bündelt PortAudio-DLL).  ~1.5–2.5 Tage.
**Vorbedingung / Schritt 1 nach Go:** 15-min-PoC — sounddevice
installieren, 1-s-16ch-WASAPI-Capture gegen das Tascam als harte
Machbarkeitsbestätigung (shared-mode-Format-Frage), erst dann bauen.

**Modus-Frage (Operator 2026-08-31, „ASIO oder WDM?"):** Klarstellung:
das „WASAPI" im Device-Picker ist nur das Enumerations-Label
(MMDevice); die heutige Capture läuft über **DirectShow/WDM** — genau
der Pfad mit dem 2-Kanal-Deckel.  Entschieden: **kein
Operator-sichtbarer Modus-Schalter**, sondern Automatik — ≤2ch-Device
→ bewährter dshow-Pfad, >2ch-Device → WASAPI-**shared**-Feeder
(Endpoint bleibt für andere Apps frei); versteckter
Config/Env-Fallback shared↔exclusive nur, falls der PoC
Format-Probleme im shared mode zeigt.  **ASIO verworfen:** (1) nicht
in ffmpeg und nicht in Standard-PortAudio/sounddevice-Wheels
(Steinberg-SDK nicht redistributierbar → eigener Build wäre zu
pflegen), (2) Single-Client — RASTATIME würde das Interface für jede
andere ASIO-Nutzung sperren, plus WDM/ASIO-Samplerate-Kopplung der
Tascam-Treiber, (3) kein Nutzen: der ms-Latenzvorteil verpufft in der
~0.5–0.8-s-Kette (Encoder + Icecast + Monitor).  MME/DirectSound
(ebenfalls 2ch) und WDM-KS (fragilster PortAudio-Backend, nur
Notnagel) bringen nichts.
**Nachtrag nach PoC (selber Tag):** Zwei Annahmen dieses Absatzes
waren falsch — WASAPI shared ist real aufs 2ch-Mix-Format gedeckelt,
und MME meldet nicht 2ch, sondern liefert **alle 16 echten Kanäle**.
Der Feeder-Modus wurde daher MME (siehe ✅-Status oben); das
ASIO-No-Go bleibt unverändert gültig.

**Nachtrag 2026-09-03 („Option B"):** Auch die Automatik-Entscheidung
„≤2ch → dshow" ist gefallen.  Der dshow-Pfad adressiert das Gerät als
`audio=@device_cm_{...}\wave_{<GUID>}` aus der gespeicherten Windows-
Audio-**Endpoint**-GUID — DirectShow führt aber eine eigene
Geräte-GUID-Liste und kennt diese nicht.  An der 15:20-Testshow
(„Tascam 1-2") antwortete ffmpeg `Could not find audio only device`
und der Slot ging **stumm auf Sendung**.  Seither läuft jeder geplante
Line-In über den MME-Feeder (löst per Anzeigename auf); dshow ist nur
noch Fallback für Alt-Zeilen ohne `device_name`.  Kein
Operator-Schalter — die Automatik bleibt, nur ihre Bedingung ist jetzt
„device_name vorhanden?" statt „Kanalzahl?".

### ✅ Listener-Statistik zeigt keine Daten (DONE 2026-08-30, `00ce768`)

**Status:** Behoben — Sammel-Kette komplett, E2E live bewiesen.
**Ursache (deckte sich mit dem 🟡-Defer-Eintrag unten):** Der
`StatsCollectorThread` existierte, wurde aber nur im verwaisten
`main.py` gestartet — der aktive Entry-Point `__main__.py` kannte ihn
nicht → `cc_listener_count` blieb leer, beide Analytics-Views
korrekterweise ohne Daten.  Zusätzlich wäre die Output-Quelle
(`rastatime.conf outputs:`) seit dem Phase-D-Cutover leer gewesen.
**Fix:** Collector-Start in `__main__.py` (120-s-Poll); Poll-Liste
kommt jetzt via `outputs_from_stream_settings()` aus den live
`cc_pref stream_output_N`-Settings (Admin-Creds inklusive; Einträge
ohne Admin-Passwort werden mit Warnung übersprungen).  4 neue Tests.
**E2E-Beweis:** 2 Test-Listener (mp3/aac) erschienen im nächsten
Zyklus als exakt 1/1/0 in `cc_listener_count`.
**Browser-Check (2026-08-30, 18:20):** Chart rendert mit allen drei
Mounts in der Legende; `get-data` liefert live Punkte im
2-Minuten-Takt (letzter Punkt ≤ 2 min alt).  **Show Listener Stats**
funktioniert wie designt: Tabelle füllt erst nach Filter-Klick und
lässt Shows ohne Datenpunkte im Sendefenster weg — Sammlung begann
17:42 (Playout-Neustart mit dem Patch), daher erscheinen Shows ab
der 08:07-Sendung am 2026-08-31.  Rest-Check: dann einmal
draufschauen.
**Doku:** neues Manual-Kapitel ANALYTICS (EN/DE/FR/ES, `96cc252`).

### ✅ Migration: Backup→Restore-Durchlauf auf der alten Maschine validiert (2026-06-16)

**Status:** ERLEDIGT 2026-06-16 — isolierter Trockenlauf gefahren (Temp-DB +
Temp-Pfade, Live-DB nur gelesen, danach aufgeräumt). **Ergebnis: bestanden** —
DB-Round-Trip 47/47 Tabellen identisch (0 `pg_restore`-Fehler), Pfad-Rewrite
307/307 + idempotent, 307/307 Medien-Dateien auf Disk vorhanden, `rastatime.conf`
parst. **Dabei gefundene MIGRATION.md-Fehler korrigiert** (Commit `70bb994`):
eine DB statt zwei (`libretime` = totes Leftover), Pfad-Rewrite auf
`rastatime.cc_files` statt `libretime.cc_music_dirs` (Tabelle existiert nicht),
`cc_music_dirs`/`storage_path`-Schritte gestrichen, Config-Pfad `\config\` statt
`\etc\`, neuer §4.8 für die neue IP. Nächster Schritt: echter Umzug.

**(Historie der Vorbedingung — erfüllt:)** vor dem echten Umzug auf die
neue Maschine den kompletten Backup→Restore-Weg **einmal auf der alten
Maschine durchspielen**, um `docs/operator/BACKUP.md` (Full-Backup) +
`docs/operator/MIGRATION.md` Phase A/C (Restore) als reproduzierbar zu
beweisen, bevor man sich beim Cutover darauf verlässt.
**Operator-Wert:** Hoch — Migration ist betriebskritisch; ein validierter
Restore ist die Versicherung gegen einen fehlgeschlagenen Umzug.

**Vorbedingung / Durchführung:** in **isolierte Ziele** restoren, damit die
alte Maschine als Rollback-Quelle unangetastet bleibt:
- DB-Dumps in **temporäre DB-Namen** (z.B. `rastatime_restore_test`) statt
  der Live-DB restoren.
- Medien-/Config-Restore in **temporäre Pfade** statt der Live-Pfade.
- Verifizieren: Track-Count DB vs. Dateien, 3 Stichproben abspielbar (analog
  MIGRATION.md §4.5), Config-Parsing; danach Test-Artefakte aufräumen.

**Parameter für den echten Lauf (2026-06-16):** neue Maschine bekommt **neue
IP/Hostname** (nicht „gleiche IP") → MIGRATION.md §6.3 + `public_url` +
Icecast + Firewall + externe Stream-/Embed-URLs entsprechend anpassen.
Station derzeit **nicht live** → Downtime unkritisch, kein Low-Traffic-Fenster
nötig.

### ✅ Podcast-Downloads: ACL sperrt den studio-User aus — BEHOBEN 2026-08-27

**Status:** ERLEDIGT 2026-08-27. **Root Cause bestätigt:** `download.py`
lud in den %TEMP% des Dienstkontos (`NamedTemporaryFile` ohne `dir=`) und
`shutil.move` = Same-Volume-Rename **behält die Quell-ACL** (NTFS) — die
restriktive SYSTEM-Temp-ACL wanderte so in die Library. **Fix:** Temp-Datei
wird jetzt direkt im Ziel-Ordner geboren (`NamedTemporaryFile(dir=import_dir,
prefix="podcast_tmp_")`) und per `os.replace` im selben Ordner umbenannt —
erbt die Library-ACL ab Erstellung, kein icacls nötig. Regressionstests
`podcasts/tests/test_download.py` (Temp-Dir-Spy + Failure-Cleanup, 2 passed);
E2E-verifiziert auf der Live-Library (`studio:(I)(F)` vererbt). BACKUP.md
trägt jetzt die elevated-Warnung + Robocopy-Log-Prüfschritt. Bestand auf der
neuen Maschine war bereits sauber (Transfer vererbte ACLs neu); alte Maschine
bleibt unangetastet (Rollback-Box). `download.py` war die einzige
NamedTemporaryFile-Stelle im Backend.
**(Ursprünglicher Befund zur Historie:)** gefunden 2026-06-17 beim
Medien-Transfer zur neuen Maschine.
**Symptom:** Die per Podcast-Feature heruntergeladenen Episoden
(`media/imported/2/podcast_ep*.mp3`, **33 Stück, in `cc_files` referenziert**)
haben eine Windows-ACL **ohne** `studio`/`Benutzer` — `studio` kann sie nicht
einmal lesen (`icacls` → „Zugriff verweigert"). Normale Tracks haben
`VORDEFINIERT\Benutzer:(I)(RX)`. Der Downloader läuft offenbar als
SYSTEM/Dienstkonto und setzt eine restriktive, nicht vererbte ACL.

**Auswirkung:**
- **Playout funktioniert** (Liquidsoap-Dienst läuft als SYSTEM/Admin, darf lesen).
- **Aber jedes Backup/Robocopy als `studio` überspringt diese Dateien
  stillschweigend** — betrifft `docs/operator/BACKUP.md` (Full-Backup) **und**
  den Migrations-Medien-Copy (32 Dateien / 2,86 GB fielen beim ersten
  LAN-Robocopy aus, exit ≥8).

**Fixes:**
1. **Sofort (Migration):** Medien-Robocopy **elevated** laufen lassen
   (Administratoren haben `(F)`) → kopiert die fehlenden Podcasts.
2. **Dauerhaft:** Quell-ACL korrigieren — `icacls … /reset` (Vererbung vom
   Eltern-Ordner → `Benutzer:(RX)`) und/oder den Podcast-Downloader so
   anpassen, dass er die ACL nicht restriktiv setzt.
3. **BACKUP.md** muss den Medien-Robocopy elevated empfehlen **oder** auf
   nicht-lesbare Dateien prüfen — sonst stille Backup-Lücke.

### ✅ INSTALL.md / MIGRATION.md auf den realen Liquidsoap-Stack nachziehen — DONE 2026-08-27

**Status:** ERLEDIGT 2026-08-27. Umfang wuchs beim agenten-gestützten
Voll-Audit von 2 auf **16 Dateien**: INSTALL.md (7-Dienste-Topologie, §2.0
Windows-Prep/SAC/statische IP, RabbitMQ+VC-Redist+Liquidsoap+Icecast+FFmpeg
als Prereqs, YAML-Config, venv-Sequenz inkl. psycopg2 + editierbare Pakete,
Step 9a–9h mit Engine-Env + .liq-Render, Checkliste), MIGRATION.md (ANALYZER
in allen Listen, Recordings-Ordner-Trio, AV-Liste, §4.7-Alternative ohne
NSSM-Dumps, neuer §4.9 .liq-Render, 8765-Healthcheck), INSTALL_APACHE.md
(VC-Redist, Module, ZF1-Rewrite inkl. HTTP_AUTHORIZATION, /api/v2-Proxy),
BACKUP.md (7-Dienste-Env-Export, elevated-Warnung, Robocopy-Log-Check,
`rastatime` statt `rastatime_user`), RESTART_ORDER.md + SERVICE_TOPOLOGY.md
(Voll-Umbau auf 7 Dienste), UPGRADE.md, CRASH_RECOVERY.md, DEVICE_MISSING.md,
LINE_IN_BROKEN.md, README.md, LIQUIDSOAP_CUTOVER.md (Hist.-Hinweis),
Manual RECORD_PER_SHOW (EN/DE/FR/ES Pfad), ADR-002/-006 (Superseded-Notes).
Code-seitig: `bootstrap.ps1` Required/Optional-Tausch (RabbitMQ required,
VLC optional; funktional getestet, Exit 0) + `install-api.ps1`-Header 8765.
Adversarial verifiziert (3-Agent-Pass gegen Skripte + Live-System).
**Nachtrag 2026-08-27 — beide Infra-Folge-Fixes ERLEDIGT:**
`status.ps1` kennt jetzt alle **7** Dienste (inkl. HTTP-Proben für API
:8765/health, Apache :80, Icecast :8000; Port-Tabelle + Install-Hints
korrigiert; live getestet — 7× Running, 3× HTTP 200) und die
„prüfe die anderen drei separat"-Workarounds sind wieder aus INSTALL/
RESTART_ORDER/CRASH_RECOVERY/README entfernt.  `run-api.ps1` Default-Port
8000 → **8766** (Operator-Entscheid; kollidiert weder mit Icecast 8000
noch mit dem Produktions-API-Dienst 8765 — Dev-Server lief im Test
parallel zum vollen Stack), WINDOWS_DEV_STATUS.md nachgezogen.
**(Ursprüngliche Befundliste zur Historie:)**

1. **API-Port ist 8765, nicht 8000.** `install-api.ps1` bindet Waitress auf
   Param-Default `$ApiPort = 8765` (Header-Kommentar „8000" ist tot);
   `install-playout.ps1` pollt `http://127.0.0.1:8765/health` + setzt
   `RASTATIME_API_URL=http://127.0.0.1:8765`. **Port 8000 gehört Icecast.**
   → INSTALL.md §9a und MIGRATION.md §5 (`…:8000/health`) korrigieren auf 8765.
2. **RabbitMQ fehlt als Voraussetzung.** `install-analyzer.ps1` + die PHP-Uploads
   brauchen RabbitMQ (Queue `analyzer`, vhost `/rastatime`, Port 5672) + Erlang.
   Steht in **keiner** Prereq-Liste (INSTALL.md §2, MIGRATION.md §3.3). → ergänzen.
3. **Echte Topologie = 7 Dienste:** `API, WORKER, PLAYOUT, ANALYZER, APACHE,
   ICECAST` (in `infra\nssm\`) **+ LIQUIDSOAP** (eigenes Skript). INSTALL.md nennt
   4 (libVLC-Ära), MIGRATION.md 6 (vergisst **ANALYZER**). → beide angleichen.

**Nebenpunkte:** INSTALL.md §9c `-VlcPluginPath` existiert im echten
`install-playout.ps1` nicht mehr (libVLC-Reste); `RASTATIME_PLAYOUT_ENGINE=
liquidsoap` wird von `install-playout.ps1` **nicht** gesetzt (muss separat als
AppEnvironmentExtra ans PLAYOUT-Service, sonst Default-Engine); `rastatime.conf.
template` heißt real `rastatime.conf.example`.

**Weitere Funde beim echten Install 2026-08-26:**
- `psycopg2` wird von keinem backend-Paket als Dependency deklariert —
  venv-Aufbau nach INSTALL.md ergibt einen API-Stack ohne DB-Treiber
  (`pip install psycopg2-binary` manuell nötig). → in backend/api
  pyproject.toml deklarieren oder in INSTALL.md §4 aufnehmen.
- INSTALL.md Step 7: `manage.py` liegt unter `backend\api\rastatime_api\
  manage.py` (nicht `backend\api\manage.py`); `collectstatic` ist mit den
  prod-Settings gar nicht lauffähig (kein `STATIC_ROOT` gesetzt) und im
  Deployment auch nicht nötig → Schritt streichen/korrigieren.
- INSTALL.md nennt VLC/libVLC als Pflicht + `python-vlc` in requirements.txt —
  seit dem Liquidsoap-Cutover obsolet (Neue Maschine läuft ohne VLC).
- `infra\scripts\dev\bootstrap.ps1` prüft VLC als *required* und RabbitMQ
  als *optional* — für den Produktiv-Stack genau invertiert.
- Icecast: Live-Config (`config/icecast.xml`) ist auf **2.4.4**-Semantik
  gebaut (`stream_auth`, `mount_add/remove`); `install-icecast.ps1`-Default
  (`C:\Program Files\Icecast\bin\icecast.exe`) + MIGRATION.md-AV-Liste
  (`Icecast2.exe`) passen nicht zum realen Layout `C:\Tools\Icecast\bin\
  icecast.exe` (Betriebsort auf alter wie neuer Maschine).
- MIGRATION.md §2.2(5)/§4.6 + §3.2-AV-Liste nennen den Recordings-Pfad
  `C:\Users\studio\Music\Recording` — seit dem Record-per-Hour-Umbau
  (2026-06-06) real: `Music\Show Recordings` + `Music\Permanent Recordings`
  (+ `Music\Import` als Local-Import-Quelle); Pfade kommen aus `cc_pref`
  (`local_recording_folder`, `local_247_recording_folder`,
  `local_import_folder`).
- Apache-Host-Setup: die produktive `httpd.conf` (Rewrite-Front-Controller,
  `/api/v2`-ProxyPass, **`RewriteRule ^ - [E=HTTP_AUTHORIZATION:...]`** für
  fcgid) war nie im Repo/Doc — INSTALL_APACHE.md um die drei Blöcke ergänzen
  (bei der Migration 2026-08-26 aus der alten Maschine rekonstruiert).

**Operator-Wert:** Mittel — kein Live-Risiko, aber jeder künftige Install/Umzug
läuft sonst gegen falsche Ports/fehlende Prereqs. **Aufwand:** ~1–2 h Doku in
EN (+ DE/FR/ES falls Manual betroffen). **Vorbedingung:** Migration durch — die
realen Schritte werden beim echten Install dieser Maschine ohnehin verifiziert,
danach 1:1 in die Docs übernehmen.

### ✅ Import-Ordner: Ruhe-Prüfung vor dem Import (evaluiert + umgesetzt 2026-09-17)

**Umgesetzt 2026-09-17 (Operator-Go; `67db437`; Details im CHANGELOG „Fixed"):**
`QUIET_SECONDS = 60` in `LocalImportScanTask` — importiert wird nur, was
60 s unverändert ist; Statuszeile zählt „settling".  FTP-Server und
FTP-Polling: Operator 2026-09-17 „eventuell später" (💡 unten bleibt).
**Nebenbefund:** Manual LOCAL_MACHINE „How files are processed" beschreibt
einen nie gebauten Ablauf (Staging-/.failed-Ordner, rekursive Unterordner
mit Album-Zuordnung) — der Code verschiebt nach organize, löscht
Fehlschläge und ignoriert Unterordner; Doku-Drift, Korrektur in 4 Sprachen
steht aus (🟡).  **Korrigiert 2026-09-17** in allen vier Sprachen
(Abschnitte + Fehlersuche; `46c0ce3`).

**Anlass (Operator-Fragen 2026-09-17):** Was passiert nach dem Import
(Antwort: Audio wird in die Bibliothek VERSCHOBEN, fehlgeschlagene
Importe werden absichtlich gelöscht - Design 2026-05-16 gegen
Dauerwiederholung; Nicht-Audio und Unterordner bleiben liegen)?  Gehen
Netzlaufwerke oder FTP als Quelle?

**Befund:** `LocalImportScanTask::scanOnce` hat KEINEN Schutz gegen halb
geschriebene Dateien - der 5-Minuten-Scan kann eine Datei mitten im
langsamen Upload wegziehen (kaputter Import + Quelle gelöscht =
Verlust).  Lokal nie aufgefallen, bei Netz-/FTP-Zulieferung real.

**Empfehlung (Go ausstehend):** Ruhe-Prüfung - nur Dateien importieren,
deren mtime älter als ~60 s ist; ~1-2 h inkl. Test + Manual-Hinweis
LOCAL_MACHINE (4 Sprachen).  Vorbedingung für jede Netz-/FTP-Quelle.

**Quellen-Varianten:**
- FTP-Server AUF der Studiomaschine mit Wurzel = Import-Ordner: kein
  RASTATIME-Code, Operator installiert/verwaltet (z. B. FileZilla
  Server); empfohlen für Zulieferung von Vorproduktionen.
- NAS per UNC-Pfad: Validierung akzeptiert UNC heute schon (nur
  is_dir/is_writable), Scan läuft aber als LocalSystem im Apache-PHP →
  Freigabe müsste für das Computerkonto/Gast erreichbar sein oder das
  Dienstkonto von RASTATIME-APACHE umgestellt werden (Betriebsarbeit);
  gemappte Buchstaben (Z:) gehen prinzipiell nicht (Session-gebunden).
- 💡 Aktives FTP-Polling durch RASTATIME: zum vollen Item aufgewertet,
  siehe „Import from FTP Server" direkt darunter (2026-09-17).

### ✅ „Import from FTP Server“ als zweite Import-Quelle (evaluiert + umgesetzt 2026-09-17)

**Umgesetzt 2026-09-17 (Operator-Go mit Antworten: löschen nach
Abholung ja, FTP+SFTP — geliefert FTP/FTPS/SFTP via PHP-curl —,
Zugangsdaten in cc_pref, 5-min-Takt, Import-Ordner-Abhängigkeit in UI +
Handbuch; `75d52f8`; Details im CHANGELOG „Added“).**  Entfernte Ruhe-Regel
nach Replikat-Befund (wachsende Datei schlüpfte durch die reine
Nach-Download-Probe): zwei größenstabile Sichtungen ≥ 60 s.  Live-Test:
pyftpdlib (Abholen+Löschen+wachsende Datei bleibt) + SFTP-Listing gegen
test.rebex.net.  ARCHITECTURE 0.38 (§23.36).

**Operator-Wunsch 2026-09-17:** zusätzlich zum Import-Ordner einen
entfernten FTP-Server als Quelle, manuell aktivierbar/deaktivierbar.
Klarstellung: genau das IST das FTP-Polling — FTP kennt kein Push,
RASTATIME muss regelmäßig nachsehen und abholen.

**Design (Evaluierung):** Abhol-Task im PHP-Task-Manager (5-min-Takt
wie der Ordner-Scan + „Fetch now"), lädt per PHP-curl (FTP/FTPS) in den
lokalen Import-Ordner herunter — ab dort übernimmt die bestehende Kette
inkl. Ruhe-Prüfung, kein zweiter Import-Pfad.  Einstellungen in cc_pref
(enabled, host, port, user, password, remote path, FTPS); UI-Sektion
unter dem Import-Ordner.  Aufwand ~1 Tag inkl. Live-Test mit
Wegwerf-FTP-Server (pyftpdlib aus der venv) und Handbuch ×4.

**Klärfragen vor dem Go:** (a) nach Abholung entfernt löschen?
(empfohlen: ja = Briefkasten-Semantik, braucht Löschrecht; sonst
Merkliste nötig); (b) FTP oder FTPS — was kann der Ziel-Server?
(Klartext-FTP überträgt das Passwort offen); (c) Zugangsdaten in
cc_pref wie andere Dienst-Passwörter ok?; (d) 5-Minuten-Takt
ausreichend?  Voraussetzung: Import-Ordner bleibt konfiguriert.

**Alternative ohne Code** (Operator 2026-09-17 „eventuell später"):
FTP-Server AUF der Studiomaschine mit Wurzel = Import-Ordner; braucht
Erreichbarkeit von außen (Portfreigabe, Härtung).

### ✅ Backup/Restore via UI (Settings-Submenü) — DONE 2026-09-17

**Stufe 3 gebaut 2026-09-17 (Operator-Go; `a522ede`):** Auto-Sektion (alle N Tage, Aufbewahrung, cc_pref
`local_backup_auto`), Kommando `backup_auto` (Fälligkeit selbst geprüft,
derselbe BackupJob, Aufräumen mit Überlebensgarantie fürs neueste ZIP),
Runner `scripts/backup-auto.ps1` für die einmalige Aufgabenplaner-
Registrierung (Befehl im Skriptkopf + Handbuch), schlanke
Restore-Sektion.  **In Betrieb seit 2026-09-17 15:48:** API neu
gestartet (Operator), Aufgabe „RASTATIME-Backup" registriert (täglich
03:30, SYSTEM; nach PowerShell-Quoting-Stolperer des Operators in der
erhöhten Sitzung übernommen), zwei Probeläufe mit Exit 0 und korrektem
„nothing to do: disabled"; Log `logs/backup-auto.log` sauber
(PYTHONPATH-Nachtrag im Runner).  **Offen nur noch:** Auto-Sektion in
der UI aktivieren + ersten Nachtlauf im Log prüfen.


**Neu-Evaluierung + Operator-Go 2026-09-16 (Arbeitsreihenfolge Punkt 10):**
Die Lücke von damals (Async-Job/Progress-Infra) existiert seit dem
Storage-Umzugs-Job nicht mehr — Stufe 1 (Manual Backup: DB im
pg_dump-Custom-Format + alle Config-Dateien + Manifest als ein ZIP,
Backup-Ordner als Einstellung, Liste + Download, Job im API-Prozess nach
dem MoveJob-Muster) **gebaut 2026-09-16** (`df53122`; Details im CHANGELOG
„Added"; Settings → Backup, 5 API-Routen, PHP-Proxies, Handbuch-Kapitel
BACKUP in 4 Sprachen, ARCHITECTURE §23.35).  DB-Zugangsdaten aus
rastatime.conf (Operator-Entscheidung).  Grundsatzfragen beantwortet:
Scheduler = Windows-Aufgabenplaner + Management-Command (Worker bleibt
Stub); Speicherort = serverseitiger Zielordner + Liste; Restore =
schlank (Browser + Anleitung, kein 1-Klick-Restore).  **Live abgenommen
2026-09-17 10:20:** erstes Operator-Backup über die UI, ZIP-Integrität OK,
`db.dump` per `pg_restore --list` gelesen (47 Tabellen mit Daten), Config
+ Manifest vollständig.  **Offen: Stufe 2**
(Media serverseitig per robocopy-Spiegel + Verify) **und Stufe 3**
(Auto-Backup-Sektion + `backup_run`-Command + Aufbewahrung, Restore-
Sektion als Backup-Browser).  **Stufe 2 gebaut 2026-09-17** (`72e13c7`): Option „Include media library",
robocopy-/MIR-Spiegel nach `<Ordner>/media` mit Verify, Phasen +
Fortschritt + Cancel; Tests mit echtem robocopy inkl. Purge-Nachweis.
**Live abgenommen 2026-09-17 15:31** (nach dem Checkbox-Proxy-Fix
`3a31f5b`): 2512 Dateien / 6,7 GB in 24 s, Spiegel deckungsgleich.

**Status (ursprünglich 2026-05-31):** Defer — A + B empfohlen & gut machbar (architektur-angepasst),
C bewusst schlank.  Start erst nach Grundsatz-Entscheidung (Scheduler) +
Operator-Go.  **Nicht für HW-Wechsel nötig** — das CLI-Backup aus
`docs/operator/BACKUP.md` deckt die Migration vollständig ab.
**Evaluiert:** 2026-05-31.
**Operator-Wert:** Hoch (Auto-Backup) bis mittel (Manual).  Backup ist
betriebskritisch; eine UI senkt die Hürde ggü. CLI.  Restore-via-UI: gering.

**Vom Operator vorgeschlagen:** Settings-Submenü „Backup/Restore", 3 Sektionen:
- **A) Auto-Backup:** Activate-Checkbox + Häufigkeit (alle X Tage) + Include-Media.
- **B) Manual Backup:** Button + Include-Media + „Speicherort-Fenster".
- **C) Restore:** Button + Include-Media + „Backup-Auswahl-Fenster".

**Zentraler Architektur-Konflikt (Browser ≠ Server-Dateisystem):** Ein
Browser kann **keinen OS-Dateidialog auf dem Server** öffnen (auch nicht
Single-Machine, Security-Sandbox).  „Speicherort/Backup wählen" geht nur via
(a) Browser-Download/-Upload oder (b) server-seitig konfigurierter Zielordner
+ Backup-Liste.  Die Media Library (100+ GB) sprengt jeden Browser-Transfer
→ Media-Backup **muss server-seitig** (robocopy) bleiben, nie über den Browser.

**Empfohlenes (angepasstes) Design:**
- Server-seitiger **Backup-Zielordner** (Settings-Feld, z.B. `D:\rastatime-backups`)
  statt OS-Dialog; UI **listet** vorhandene Backups (löst Speicherort + Auswahl).
- **DB + Config** (klein, MB): ZIP, optional als Browser-Download.
  **Media** (groß): immer server-seitig via `robocopy /MIR` — das ist
  **inkrementell gratis** (nur Geändertes), erfüllt den Operator-Wunsch ohne
  eigenes Change-Tracking.
- Backup-Job läuft server-seitig; UI **pollt Status** (`cc_pref`
  last_run/last_status — Muster „Local Import Scan" existiert bereits).
- **C) Restore bewusst schlank:** UI = Backup-Browser (Liste + Metadaten) +
  Schritt-für-Schritt-Anleitung (BACKUP.md §7).  **Kein** 1-Klick-DB-Restore
  aus dem laufenden Web-UI (privilegiert + disruptiv: Dienste stoppen, DB als
  Superuser droppen/neu anlegen — das System zieht sich den Teppich unter den
  Füßen weg).  Echter Restore bleibt CLI/offline (oder dediziertes Offline-Script).

**Bausteine vorhanden (Präzedenzfälle):** Settings-Page-Muster „Local Machine"
(nav-Eintrag in `navigation.php` + `PreferenceController`-Action + plain
`.phtml`, kein Zend_Form nötig + JS + `cc_pref`/`rastatime_*`-Django-Model).
Datei-Download an Browser (`FileResponse(as_attachment=True)`, Windows-Branch
in `storage/views/file.py`).  Status-Polling (`local_import_last_status`).

**Net-new / Lücken:**
- **Auto-Backup-Scheduler — größte Lücke:** `rastatime_worker` ist aktuell ein
  Stub; der echte `BackgroundRunner` (Interval-Runner) existiert + ist getestet,
  aber **nicht verdrahtet**.  Kein APScheduler/cron im Code.
- Upload-Limits (PHP/Django) nicht gepinnt (nur Linux-Artefakte 512M; Django
  Default 2.5 MB) — nur relevant bei Restore-via-Upload, das wir ohnehin nicht
  empfehlen.
- Async-Job/Progress-Infra: nur synchron-blockierend vorhanden.

**Aufwand:** B (Manual, DB+Config, Download) ~1–2 Tage; + Media (server-seitig)
~+1–2 Tage; A (Auto inkl. Scheduler) ~2–4 Tage; C (schlank) ~0,5–1 Tag.
Voll: **~1–2 Wochen**.

**Vorbedingungen / offene Grundsatz-Entscheidungen (vor Start klären):**
1. **Auto-Backup-Scheduler:** Windows Task Scheduler (robust, idle-box-tauglich,
   BACKUP.md nutzt es bereits) **[empfohlen]** vs. `BackgroundRunner` aktivieren
   (in-app, mehr Arbeit, berührt den frisch umgestellten Worker-Dienst).
2. **Speicherort-Modell:** server-seitiger Zielordner + Backup-Liste bestätigen.
3. **Restore-Scope:** schlank (Backup-Browser + Anleitung) bestätigen.

**Risiko Live-Betrieb:** A + B niedrig (additive, server-seitige Features).
C (echter Restore) hoch — daher bewusst ausgeklammert.
**Randnotiz:** Tote `cc_backup`-Tabelle (Airtime-Erbe) nicht wiederverwendbar;
kann mit dem Storage-Cleanup mitentfernt werden.

### ✅ Show-Shift: nachfolgende Show schiebt sich bei Overbook (seit 2026-06-15 live, Filler-Erweiterung `b7d2890` 2026-09-27, zwei Live-Proben bestanden)

**Statusberichtigung 2026-09-23 (Punkt-5-Aufnahme):** Die Funktion ist seit
2026-06-15 KOMPLETT GEBAUT und LIVE — Stufe B: `ShowShiftService` (Kaskade
Anchor/Clearing/Shift, forward-only), `ShowShiftTask` alle 2 min (letzter
Lauf heute 23:06), Checkbox „Allow delayed start?" im Show-Formular,
Handbuch `DELAYED_START.md` EN/DE/FR/ES, CHANGELOG (Commits fe630ec →
53788ba).  Die Neubewertung vom 2026-09-10 unten war ein Buchungsfehler
(ging von ungebaut aus).  **Was wirklich offen ist:** 0 von 489 Shows haben
die Checkbox gesetzt, 0 verschobene Instanzen in 90 Tagen, 0 Log-Zeilen —
die Funktion hat im Betrieb noch nie gearbeitet und wurde nie mit einem
echten Overrun live verifiziert; der PHP-Service hat KEINE automatischen
Tests (die „zehn Scheduler-Testdateien" sind Playout-Tests, nicht dieser
Service).  Design-Entscheide (Stufe, Ende der verschobenen Show, Kaskade,
Obergrenze über 15-min-Lead) sind im Service-Docblock festgehalten.
Nächster Schritt = Operator-Entscheid: kontrollierte Live-Abnahme mit
Testshow-Overrun oder dunkel lassen bis zum ersten Opt-in.

**Status (alt, überholt):** Go vom 2026-05-22; Operator 2026-09-10: „für später gemerkt".

**🟢 Erweiterung „Filler statt Kürzung" — GEBAUT 2026-09-27 (Operator-Go,
Entscheide D1: Outro bleibt, davor ersetzen · D2: bis ≥ Lücke füllen, letzter
Filler gekürzt · D3: mehrere Titel · D4: nur B; Details CHANGELOG „Added").
Live-Probe 2026-09-27 BESTANDEN (Details CHANGELOG „Fixed" 27.09.).
**Marker-Bug BEHOBEN 2026-09-27** (Migration 0058, `delayed_start_from`; Details
CHANGELOG „Fixed" 27.09.).  Ursprüngliche Evaluierung:** Im SHIFT-Fall wird der überstehende
Schluss von Show B nicht gekürzt, sondern die nicht mehr passenden
Schluss-Titel werden entfernt und die Lücke bis B.ends aus einer unter
Settings → General wählbaren **Filler-Playlist** (Picker wie
„Traffic-Alert Smart Block", aber `getPlaylistNames`) mit passend langen
Titeln gefüllt.  Datenlage komplett: `cc_playlistcontents.cliplength`
liefert Dauern, der Shift läuft in einer Transaktion mit anschließendem
PushSchedule, Insert-Form für cc_schedule ist bekannt (Scheduler.php).
Kein Schema-, kein Playout-Eingriff.  Aufwand ~400-500 LoC PHP + Manual
×4, 1,5-2,5 Tage inkl. Live-Probe mit Testshows (die auch den bisher nie
ausgelösten Basis-Shift abnimmt).  Offene Entscheide: (D1) letzten Titel
oder letzten Titel VOR dem Outro-Jingle ersetzen; (D2) Rest-Politik —
Empfehlung: bis ≥ Lücke füllen, der letzte Filler wird gekürzt (nie
Stille, nie ein Show-Titel gekürzt); (D3) mehrere Schluss-Titel entfernen,
wenn der Überhang länger als einer ist; (D4) Geltung auch für As eigene
Kürzung im ANCHOR-Fall; (D5) Wiederholungs-Vermeidung der Filler (v2).
Hinweis: Legacy-PHP hat keine Test-Infrastruktur — Auswahl-Logik als
reine Funktion bauen, Abnahme per Probe-Protokoll.
Die Vorbedingung ist inzwischen erfüllt (zehn Scheduler-Testdateien,
~2.900 Zeilen).  **Neubewertung 2026-09-10:** Stufe A nur im Playout
(Checkbox pro Show, die Timer der Folgeshow werden um den Überhang des
letzten Titels verschoben, Datenbank und Anzeige bleiben unverändert, die
Folgeshow wird am Ende gestaucht; ~600 Zeilen, 2–3 Tage) oder Stufe B wie
unten (Zeilen der Folgeshow in der Datenbank verschieben, Dashboard,
Aufnahme und History folgen; mehrere Wochen).  Vor dem Start ein
Design-Entscheid in eigener Sitzung: Stufe, Verhalten am Ende der
verschobenen Show, Obergrenze des Überhangs, Zusammenspiel mit der
Einstellung „Overbooked trimmen" (`schedule_trim_overbooked`), die das
Gegenteil tut.
**Status (alt):** Go, mit Vorbedingung (Scheduler-Tests erst).
**Evaluiert:** 2026-05-22.
**Operator-Wert:** Sehr hoch — echtes Live-Radio-Problem (Musik überzieht, News wird mitten im Wort gecuttet).
**Differenzierung:** Echter Unterschied ggü. Airtime / LibreTime.

**Features:**
- Neue Checkbox in Edit/New Show: "Start der Show verschieben zulassen"
- Bei Overbook der Vorshow + shiftable nachfolgender Show: Tracks der Overbook-Show zu Ende, danach geschobener Start
- Optionale Phase 2: Auto-Befüllungs-Rebuild bei autoloading-playlist nach Shift

**Aufwand:** ~3750 LoC, ~5-7 Wochen.
**Vorbedingung:** Scheduler-Test-Suite ausbauen (~1500 LoC Tests vorab).
**Risiko Live-Betrieb:** Hoch ohne Tests — eine fehlerhafte Shift bringt Show zur falschen Zeit auf Sendung.
**Empfohlene Ausrollung:** Feature-Flag, opt-in pro Show; 30 Tage Beobachtung; dann Default.

### ✅ Record-per-Hour (Vorstufe für 7-Tage-Catchup) — DONE 2026-06-06

**Status:** ✅ **IMPLEMENTIERT 2026-06-06** — neu auf die Phase-C5-
Liquidsoap-Aufnahme-Architektur aufgesetzt (**nicht** der ursprüngliche
FFmpeg-Tap-Plan unten, der seit dem FfmpegRecorder-Delete obsolet war):
zweiter Liquidsoap-`output.file` auf dem Bus mit stündlicher
`reopen_when`-Rotation; Format/Bitrate/Retention/Enable per Settings-UI
(eigener „24/7 Recording Folder", „Recording Folder" → „Show Recording
Folder" umbenannt); Pypo-Retention-Daemon; Cue-Sidecars (`.cues.json`).
Commits `80c3dbf` (Recorder) + `0127ff0` (Retention) + `7b9a8bc`/`84c5c34`
(UI) + `9b3d857` (Cue) + `58515c8`/`7ae8c64`/`75310e1`/`8abd631`
(Doku EN/DE/FR/ES).  Live-verifiziert (11-h-Lauf, nahtlose Übergänge).
Das **7-Tage-Catchup-Frontend** (nutzt die Sidecars) bleibt offen.
Original-Evaluierung unten zur Historie:

**Evaluiert:** 2026-05-22.
**Operator-Wert:** Hoch — Compliance, Catchup, Notfall-Backup.

**Features:**
- FFmpeg-Segment-Mux mit `-segment_atclocktime` für Stunden-Grenzen
- Neuer NSSM-Service `RASTATIME-RECORDER`
- Settings → Local Machine: Folder-Path + Enable + Retention-Days
- Optional: Show-Cue-Markers als JSON-Sidecar
- Co-Existenz mit Record-per-Show (beide tappen Icecast unabhängig)

**Aufwand:** ~1750 LoC, ~2 Wochen.
**Vorbedingung:** Keine.
**Risiko Live-Betrieb:** Niedrig — paralleler Prozess.
**Folgeprojekt:** 7-Tage-Catchup-Frontend nutzt diese Chunks als Input.

### ✅ Seamless Bus-Mix — Output-Stack-Politur (CLOSED 2026-09-11)

**Status:** ✅ Geschlossen 2026-09-11 (Arbeitsreihenfolge Punkt 6,
Statusprüfung auf Operator-Wunsch).  Alle drei Symptome sind durch die
Liquidsoap-Migration (Phase 0–D, Cutover 2026-05-28) und die Folgearbeiten
erledigt:
- **#1 Listener-Reconnect / Counter-Reset:** Liquidsoap hält je Mount eine
  persistente Icecast-Quelle.  Beleg 2026-09-11 08:20 (`status-json.xsl`):
  `rastatime`, `rastatime-aac`, `rastatime-ogg` verbunden seit 2026-09-10
  13:28:15 = seit dem letzten LIQUIDSOAP-Start, über alle Titel- und
  Showwechsel hinweg.
- **#2 Tail-Cut bei kurzen Titeln:** Liquidsoap spielt die Queue gapless;
  `cue_out` läuft als Annotation mit, der Titel läuft in der Überlappung zu
  Ende statt abgeschnitten zu werden.  Live-Abnahmen: Paket 2 (`ff567ce`,
  2026-09-04) und die Sechs-Show-Sequenz 2026-09-10 11:00 („alle Shows
  klangen gut", Übergang Show 1→2 nahtlos).
- **#3 1–2 s Stille beim Webstream-Wechsel:** Vorwärmen mit Gate (Paket 2)
  und frische `input.http`-Quelle je Slot (Plan A, `1eb8713`, 2026-09-08),
  live bestätigt 2026-09-08 (12:07, 17:07, Stall-Test 22:20).
- **Obsolet-Liste:** `mpv_engine.py`, `ffmpeg_streamer.py`, `_stop_streamers`
  und der Tail-Flush-Wait sind am 2026-09-10 gelöscht (`2590cf2`).
  `Scheduler::calculateCrossfades` (PHP) bleibt bewusst: sie legt die
  Überlappung in der Zeitachse (`cc_schedule.starts/ends`) aus
  `default_crossfade_duration` an, derselben Quelle wie der Liquidsoap-
  Crossfade.  Der Rollback-Plan (Feature-Flag zu mpv) ist mit der Löschung
  hinfällig.

**Ursprünglicher Eintrag (2026-05-25):**

**Status (alt):** Go in zwei Phasen.  Phase 1 sofort (Tail-Cut-Bug),
Phase 2 später (Architektur-Eingriff für persistente Icecast-PUT-
Verbindung).
**Evaluiert:** 2026-05-25.
**Operator-Wert:** Sehr hoch — direkte Hörer-Erfahrung.

**Drei beobachtete Symptome am aktuellen Output-Stack**
(mpv → 3× FfmpegStreamer → Icecast PUT, hard stop+start bei
jedem Track-/Show-Wechsel):

| # | Symptom | Lösungsklasse |
|---|---|---|
| 1 | Listener-Player muss bei Track-/Show-Change neu verbinden, Stream-Dauer-Counter resetted | Architektur — persistente Icecast-PUT-Verbindung nötig |
| 2 | Track-Ende um 1–2 s abgeschnitten, besonders bei kurzen Files (4–10 s) und vor Webstream-Items | Bug — Stop-Trigger hängt an Scheduler-Clock statt mpv's `end-file`-Event |
| 3 | 1–2 s Stille beim Wechsel zu Webstreams | Folge aus #1 — verschwindet wenn persistente Verbindung steht |

**Phase 1 (sofort, 2–3 Tage) — Option D: Tail-Cut-Bug-Fix**
- Im `playout_scheduler.py::_on_file_start` (analog für webstream
  / linein) hängt der Hard-Stop des laufenden mpv an einer
  scheduler-clock-basierten Timer-Berechnung.  Bei kurzen Files
  ist die Cue-Out-Zeit ggü. mpv's Decode-Latenz pessimistisch
  → die letzten Frames werden abgeschnitten.
- Fix: Trigger an mpv's `end-file`-Event (reason=0) hängen +
  Timeout-Fallback wenn das Event ausbleibt.  Falls der nächste
  Track-Slot noch nicht erreicht ist, wartet der Scheduler.
- Aufwand: ~150 LoC + Live-Test.
- Risiko: niedrig (isolierter Pypo-Code-Pfad, easy revert).

**Phase 2 (in Arbeit ab 2026-05-25) — Variante A: Voll-Migration
mpv → Liquidsoap als alleiniges Audio-Backend**

Operator-Entscheidung 2026-05-25: nach 3 Phase-1-Fix-Iterationen
(cb20df6, 2b2a787, 952ec3b) bleibt der Tail-Cut bei einigen
kurzen Tracks bestehen.  Plus die Phase-2-Probleme (Listener-
Reconnect, Stille beim Webstream-Wechsel) sind durch keinen
Workaround im mpv-Stack zu lösen.  Statt zusätzlicher Pflege-
Schleifen am Custom-Stack: Voll-Migration zu Liquidsoap als
Audio-Backend (Subprocess hinter Pypo-Scheduler).  Eliminiert
~1500 LoC Custom-Code (mpv_engine, FfmpegStreamer × 3,
Crossfade-Berechnung in PHP, mein Tail-Cut-Wait-Hack), bringt
~700 LoC neuen Adapter-Code dazu → netto –800 LoC.

**Was Liquidsoap nativ kann (löst all diese Probleme):**
- Persistent Icecast-PUT × 3 Mountpoints (Listener-Reconnect-
  Problem weg)
- Gapless transitions zwischen Tracks (Tail-Cut weg, kein
  Wait-Hack mehr nötig)
- Crossfade nativ (PHP-Scheduler-Crossfade-Berechnung obsolet)
- ICY-Metadata-Push automatisch beim Track-Wechsel (notify-
  media-started-Hack obsolet)
- Source-Switching master_dj / live_dj / scheduled via
  `switch(...)` (eigener SourceSwitcher obsolet)
- Replay-Gain via `amplify(override="replaygain_track_gain")`
- Cue-Points nativ via `cue_cut(...)`

**Was Python-seitig bleibt:**
- Pypo-Scheduler (Timer, Schedule-Sync mit Frontend-API)
- FfmpegRecorder (per-show Recording)
- FfmpegLineinCapture (Windows-dshow → localhost:8000/linein-
  capture → von Liquidsoap als input.http konsumiert)
- Library-Cache (Download-Pipeline vom Frontend)
- LiquidsoapEngine-Adapter (neuer Python-Wrapper, ~300 LoC,
  Telnet/Socket-Client für Server-Commands)

**Phasen-Plan (Tasks #88–#92, Gesamt 6–8 Wochen kalendarisch):**

- **Phase 0** (Operator-Aktion, 1 Tag): ✅ DONE 2026-05-25.
  Liquidsoap 2.4.4 Windows-Build läuft stabil; `%ffmpeg(...)`
  encoder als Production-Format identifiziert.
- **Phase A** (~1 Woche): 4h Burn-In mit MP3-Stream läuft seit
  2026-05-25 (reduziert von 18h auf 4h auf Operator-Wunsch nach
  ersten stabilen ~77 MB-Snapshots).  Mit dem verkürzten Test
  bleiben subtile Memory-Leaks (~5–10 MB/h) unentdeckt, werden
  aber in Phase D A/B-Test gegen mpv über Tage sichtbar.
- **Phase B** (~2 Wochen): `LiquidsoapEngine` Python-Adapter +
  Telnet-Client + NSSM-Service.  Feature-Flag
  `RASTATIME_PLAYOUT_ENGINE=liquidsoap` als env-var (statt
  Frontend-Preference — env-var-Pattern existiert schon im
  Code für `vlc`-Fallback).
- **Phase C** (~3–4 Wochen, hochgesetzt von 2–3 wegen
  Recording-Migration): Migration aller Source-Typen + DJ-Source-
  Receiver-Wechsel + Recording-Migration zu Liquidsoap.
- **Phase D** (~2 Wochen): Live-A/B auf Test-Mount, Bug-Fix,
  Doku in 4 Sprachen, Cutover als operator-explicit Aktion.

**Operator-Entscheidungen 2026-05-25 (Phase-B-Kickoff):**

| Frage | Entscheidung | Konsequenz |
|---|---|---|
| Liquidsoap-Process-Lifecycle | Eigener NSSM-Service `RASTATIME-LIQUIDSOAP` | NSSM-Install-Script in `backend/playout/config/nssm-install-liquidsoap.ps1`.  Operator startet/stoppt Liquidsoap unabhängig von Pypo. |
| DJ-Source-Receiver (Master / Show) | Liquidsoap `input.harbor` | Operator-DJ-Software muss in Phase C auf neuen Liquidsoap-Port (8001 master / 8002 show) umstellen.  Verzichtet auf Icecast `/source` für DJ.  Native crossfade zwischen DJ und Scheduled. |
| Recording-Migration | Wird mit nach Liquidsoap migriert | FfmpegRecorder entfällt in Phase D.  `output.file` mit metadata-driven filename + `reopen_when` macht das per-show Recording.  Phase C wird größer (3–4 Wochen statt 2–3). |

**Rollback-Plan:** Feature-Flag `audio_backend` erlaubt jederzeit
Fallback zu mpv ohne Service-Reinstall — nur Preference-Toggle
+ Service-Restart.

**Risiko Live-Betrieb:** mittel.  Output-Pipeline-Eingriff geht
direkt an die Hörer.  Gestaffelter Rollout: Phase 0/A/B sind
unsichtbar (testen nur), Phase C/D unter Feature-Flag, finaler
Cutover erst nach 1–2 Wochen A/B-Vergleich.

**Bei Voll-Migration werden obsolet** (wird in Phase D entfernt):
- `mpv_engine.py` (~450 LoC)
- `ffmpeg_streamer.py` (~500 LoC)
- `Scheduler::calculateCrossfades` (PHP, ~300 LoC)
- `_stop_streamers` Parallel-Stops (eigener Hotfix 2b2a787,
  obsolet weil ffmpeg nicht mehr unsere Sache ist)
- Tail-Flush-Wait (Commits cb20df6 + 952ec3b, obsolet weil
  Liquidsoap gapless macht)

### ✅ Storage-Struktur-Bereinigung (Root → D:\stor + owner-id weg) — DONE 2026-09-16 (`6059dc4`, `c0b3c70`, Umzug abgenommen 09:43)

**Status:** 🟢 **ENTBLOCKT 2026-09-02** — die zusätzliche Festplatte ist
geliefert (Operator-Meldung 2026-09-02); als Reihenfolge-Punkt 7
eingeplant.  Vor Umsetzung: 6-Punkte-Evaluierung + Wartungsfenster
vereinbaren (Sendepause nötig), Backup vorher verifizieren.

**Evaluierung 2026-09-15 (Arbeitsreihenfolge Punkt 7):** Empfehlung **Go**
in drei Stufen, wartet auf Operator-Go und Wartungsfenster.

*Ist-Stand:* `D:` = Intel-RAID-1-SSD, 1,86 TB, NTFS, leer, gesund,
Authentifizierte Benutzer haben Ändern-Recht (Dienste laufen als
LocalSystem).  Bibliothek `C:\rastatime\media`: 4,3 GB, 2.489 Dateien
(344 Audio, 2.120 Cover unter `imported/2/artwork`, 1 Show-Bild, 1 Auto-DJ-
Logo, 4 hängende Importe vom 2026-05-20 in `organize/`, deren cc_files-Zeilen
599/616/627/631 leeren `filepath` und `import_status=2` haben).  Die
Storage-Wurzel steht nur in `rastatime.conf` (`storage.path`); PHP
(`Config::getStoragePath`), API (`settings.CONFIG.storage.path`), PLAYOUT
(`config.storage.path`, Direktzugriff auf die Bibliothek für den Cache) und
Analyzer (Zielordner kommt je Import-Nachricht aus PHP) lesen sie von dort.
Kein Apache-Alias, keine Tabelle `cc_music_dirs`.

*Abweichungen von MIGRATION.md §4.4/§4.5 (dort nicht erfasst):*
- Die owner-id-Ebene wird an **vier** Stellen erzeugt, nicht nur in
  `MediaService.php:35`: `backend/api/rastatime_api/podcasts/download.py:169`
  (Podcast-Downloads, `imported/<owner>` bzw. `imported/podcast`),
  `PreferenceController.php:1055` (Auto-DJ-Logos) und
  `ShowImageController.php:168/292` (Show-Bilder).
- `cc_files.filepath`: 343 Zeilen unter `imported/2/`, davon **36 mit
  führendem Schrägstrich** (`/imported/2/podcast_…`, Podcast-Importe) — das
  Muster in §4.4(c) (`^imported/[0-9]+/`) träfe sie nicht; nötig ist
  `^/?imported/[0-9]+/`.  Kein Interpret-Ordner ist rein numerisch (die
  Idempotenz-Warnung greift nicht).
- `cc_files.artwork`: 216 Zeilen `imported/2/artwork/…` — ebenfalls umschreiben.
- `cc_show.image_path` (29 Zeilen) und `cc_pref.auto_dj_logo_path` halten
  **absolute** Pfade `C:/rastatime/media/imported/2/…` — brechen schon durch
  den Wurzelwechsel, müssen auf `D:/stor/imported/…` umgeschrieben werden.
- PLAYOUT entfernt einen führenden Schrägstrich selbst (`lstrip("/")`),
  PHP joint per `OsPath::join`, API per `Path(...) / rel` — die Schreibweise
  der DB-Pfade darf bleiben.

*Eingriff:* (1) `rastatime.conf` `storage.path: D:/stor`; (2) vier
Code-Stellen ohne owner-id-Segment (PHP live ohne OpCache, API/Worker
Neustart); (3) eine DB-Transaktion: `cc_files.filepath`, `cc_files.artwork`
(`^/?imported/[0-9]+/` → `imported/`), `cc_show.image_path` und
`cc_pref.auto_dj_logo_path` (Präfix `C:/rastatime/media/imported/2/` →
`D:/stor/imported/`); (4) Dateien: `imported/2/*` → `D:\stor\imported\`
(flach), `organize/` → `D:\stor\organize\`; (5) Neustart API, WORKER,
ANALYZER, PLAYOUT — LIQUIDSOAP, STANDBY, Icecast und Apache bleiben laufen
(Liquidsoap spielt aus dem PLAYOUT-Cache `C:\rastatime\scheduler`); (6)
Umfeld: Windows-Search-Indexierung auf `D:` ist an (für `D:\stor` abschalten),
Defender-Ausnahme für `D:\stor` (siehe Nebenbefund).

*Ablauf in drei Stufen:* **A** Vorbereitung ohne Betriebseingriff:
Migrations- und Prüfskript mit Trockenlauf (zählt, schreibt nichts),
Vorkopie `robocopy /MIR` der 4,3 GB nach `D:\stor` im laufenden Betrieb, DB-
Dump.  **B** Wartungsfenster ~15 min ohne geplante Datei-Sendung
(Webstream-Slots sind unbetroffen, Hörer bleiben verbunden, der Stream zeigt
den Off-Air-Text): Dienste API/WORKER/ANALYZER/PLAYOUT stoppen, Schluss-Sync
(Sekunden), Conf + Code + DB-Transaktion, Dienste starten, Prüfung (3 Titel
abspielen, ein Cover, das Show-Bild, ein Test-Upload, ein Podcast-Download).
**C** `C:\rastatime\media` bleibt 7 Tage als Rückfall liegen, dann löschen.
Rückfall in B: Conf zurück, DB-Dump einspielen, Dienste starten — die Dateien
liegen noch an beiden Orten.

*Aufwand:* Code ~10 Zeilen an vier Stellen + API-Test für den Podcast-Pfad;
Migrationsskript mit Trockenlauf ~150 Zeilen (PowerShell/Python); DB-
Transaktion ~20 Zeilen; MIGRATION.md §4.4/§4.5 korrigieren, CHANGELOG,
ARCHITECTURE (Minor: Storage-Layout), BACKLOG, INSTALL.md/Handbuch-Stellen mit
dem Pfad.  *Dauer:* Stufe A ~3 h, Stufe B ~15–30 min, Stufe C 7 Tage warten.
*Sinn:* mittel — Bibliothek auf der gespiegelten Datenplatte, raus aus dem
Repo-Baum, sauberere Backups und Pfade; kein Platzdruck (C: 848 GB frei).
*Regel:* die DB-Umschreibung ist der eine direkte SQL-Schreibzugriff, den die
Betriebsregel „nur per API" sonst verbietet — nur im Fenster, nur mit
explizitem Go, in einer Transaktion.

*Offene Entscheidungen für den Operator:* (a) Fenster-Termin; (b) die 4
hängenden Importe in `organize/`: Zeilen löschen und Dateien neu importieren,
oder mitnehmen; (c) Aufnahme- und Import-Ordner (`C:\Users\studio\Music\…`,
Settings → Local Machine) ebenfalls nach `D:` (eigene Einstellung, kein Teil
dieses Umbaus); (d) Cover-Ordner `artwork` liegt danach unter
`D:\stor\imported\artwork` neben den Interpreten-Ordnern (wie heute unter
`imported/2/`).

**Stufe 1 umgesetzt 2026-09-16 (Operator-Go, `6059dc4`):** fünf Code-Stellen ohne owner-id-Ebene, Show-Bilder und
Auto-DJ-Logo relativ, Django-Befehl `storage_flatten` (Trockenlauf/`--apply`,
eine Transaktion, Rückgängig bei Fehler).  Trockenlauf in Produktion: 80
Einträge, 343 + 216 + 29 + 1 Zeilen, 343/343 Pfade auflösbar.
**Ausgeführt in Produktion 2026-09-16 09:10 (Operator, nach DB-Dump
`C:\\Temp\\optd\\db_before_flatten_20260916_091032.dump`):** 80 Einträge
verschoben, 343 + 216 + 29 + 1 Zeilen umgeschrieben, 343/343 Pfade
auflösbar, `imported/2` entfernt.  Live geprüft: Show-Logo und Auto-DJ-Logo
(HTTP 200), Cover-Endpunkt, drei Downloads über die API, Track-Metadaten.
RASTATIME-API-Neustart für den Podcast-Pfad durch den Operator.

**Neue Richtung (Operator 2026-09-15): Speicherort als Einstellung**
Nicht nur einmal nach `D:\stor` umziehen: unter Settings → Local Machine
soll der Speicherort der Bibliothek wählbar sein, wie der Import Folder.
Evaluierung 2026-09-15, Empfehlung Go in drei Stufen (wartet auf Go):

- *Machbarkeit:* ja.  Jeder Leser der Wurzel kann die Einstellung statt
  `rastatime.conf` fragen: PHP (`Config::getStoragePath`, pro Request), API
  und Worker (`settings.CONFIG.storage.path` → Preference pro Aufruf), PLAYOUT
  (bei jedem Refresh wie die ICY-Werte), Analyzer (Zielordner kommt je Import
  aus PHP).  Vorbedingung: alle DB-Pfade relativ zur Wurzel (Stufe 1), sonst
  bricht jeder Wechsel Show-Bilder und Auto-DJ-Logo.
- *Eingriff:* neuer cc_pref-Schlüssel `local_storage_folder` (leer =
  `rastatime.conf`); Feld + Knopf „Verschieben" auf der Local-Machine-Seite
  mit Fortschritt; API-Endpunkt Prüfen/Starten/Status; Umzugs-Job (kopieren →
  zählen/prüfen → Wurzel umschalten → alte Kopie stehen lassen, Hinweis zum
  Löschen), Importe während des Jobs gesperrt; Prüfungen: Pfad
  erreichbar/beschreibbar, nicht innerhalb der alten Wurzel, genug Platz.
- *Aufwand:* ~600–900 Zeilen (PHP/JS/Python) + Tests, Handbuch
  LOCAL_MACHINE EN/DE/FR/ES, ARCHITECTURE (Minor).  *Dauer:* Stufe 1
  (einmalige Bereinigung: owner-id-Ebene an vier Stellen, führende
  Schrägstriche, `cc_files.artwork`, Show-Bilder und Logo relativ) ~½ Tag
  inkl. ruhigem Moment für die DB-Transaktion; Stufe 2 (Einstellung + Job)
  2–3 Tage; Stufe 3 = erster Umzug nach `D:\stor` über die UI als Abnahme.
- *Sinn:* hoch für den Operator-Wunsch, keine Hand-Edits an
  `rastatime.conf` mehr, der Umzug wird wiederholbar (weitere Platte, Backup-
  Rückspielung).  *Empfehlung:* Go; Stufe 1 ist auch für den reinen Umzug nötig
  und kann sofort beginnen.

**Stufe 2 umgesetzt 2026-09-16 (Operator-Go; Entscheidungen: alte Kopie löscht
der Operator selbst, keine Netzlaufwerke in v1, Aufnahme-/Import-Ordner bleiben
eigene Einstellungen; `c0b3c70`):** Einstellung,
Auflöser in PHP/API/PLAYOUT, Umzugs-Job, Import-Sperre, Preflight-Warnung,
Handbuch.  **Abnahme 2026-09-16 09:43 (Operator, über die Oberfläche):**
„Check" OK (1,9 TB frei), „Move library" → 2.489 Dateien / 4,5 GB in 9 s
kopiert, geprüft, umgeschaltet; Wurzel `D:/stor` (Quelle: Einstellung);
PLAYOUT folgte beim nächsten Refresh, Preflight ohne Warnung; danach
Show-Logo, Cover und drei API-Downloads von der neuen Wurzel geprüft.  Alte
Kopie unter `C:\\rastatime\\media` liegt noch (Operator löscht sie selbst,
Erinnerung ab ~2026-09-23).  Damit ist Arbeitsreihenfolge Punkt 7 erledigt.

**Stufe 2 im Detail (Evaluierung 2026-09-16):**

*Wahrheit und Leser:* neuer cc_pref-Schlüssel `local_storage_folder`
(leer = `storage.path` aus `rastatime.conf`, das damit nur noch Startwert
ist).  Ein Auflöser je Seite: PHP `Config::getStoragePath()` fragt zuerst die
Einstellung (pro Request, wie `local_import_folder`); API/Worker
`rastatime_api.storage.root.get_storage_root()` (Einstellung → Config, 15 s
Cache) an den drei Stellen `storage/views/file.py` (2×),
`podcasts/views/podcast.py` und als Standard von `storage_flatten`; PLAYOUT
holt die Wurzel bei jedem Refresh von `GET /api/v2/storage/location` (fällt
ohnehin auf den API-Download zurück, wenn der Direktzugriff fehlschlägt);
Analyzer bekommt das Ziel je Import aus PHP.  `conf.php` prüft beim Start
weiter, dass der Konfig-Pfad existiert — das alte Wurzelverzeichnis bleibt
daher als leerer Ordner stehen (die Löschfunktion leert nur den Inhalt).

*Umzugs-Job (im API-Prozess, Thread; Zustand als JSON in cc_pref
`local_storage_move`, überlebt einen API-Neustart als „unterbrochen →
fortsetzen"):* 1 Prüfen (absolut, lokales Laufwerk — kein UNC in v1,
anlegbar/beschreibbar per Testdatei, nicht in der alten Wurzel und
umgekehrt, freier Platz ≥ Bibliotheksgröße + 10 %) → 2 Importe sperren (eine
Prüfung `Application_Common_Storage::assertWritable()` in MediaService,
LocalImportScanTask, Show-Bild- und Logo-Upload; Podcast-Download in der
API) → 3 Kopieren mit `robocopy <alt> <neu> /E /COPY:DAT /R:2 /W:2 /NP`
(wiederaufnehmbar, Fortschritt = Bytes im Ziel gegen Ausgangsgröße alle 2 s)
→ 4 Prüfen (Dateizahl und Bytes gleich, jede `cc_files.filepath` im Ziel
vorhanden) → 5 Umschalten (Einstellung setzen; PHP/API sofort, PLAYOUT beim
nächsten Refresh) → 6 alte Kopie bleibt; Knopf „Alte Kopie löschen" mit
Rückfrage, nur wenn Schritt 4 grün war.  Abbruch während 3 erlaubt (Ziel
bleibt teilkopiert, ein neuer Start setzt fort); nach 5 kein Rückweg per
Knopf, Rückfall = Einstellung leeren (alte Kopie liegt noch).

*Zugriffsschutz:* Start/Abbruch/Löschen nur über PHP-Actions hinter Login +
CSRF (wie `restart-audio-chain`); PHP ruft die API auf localhost mit dem
API-Key auf.  Die API-Endpunkte `storage/location`, `storage/move` (POST
start/cancel/delete-old, GET status) verlangen den API-Key — anders als die
Soundkarten-Endpunkte, die ohne Auth auf 0.0.0.0:8765 antworten.

*Oberfläche (Local Machine, Abschnitt „Media Library Location"):* aktueller
Pfad, Herkunft (Einstellung/Konfiguration), Bibliotheksgröße, freier Platz am
Ziel; Feld + „Prüfen" + „Verschieben" (Rückfrage), Fortschrittsbalken
(Poll alle 2 s), danach Hinweis auf die alte Kopie mit Löschknopf; bei
„unterbrochen" ein „Fortsetzen".  Tooltips per rtTooltip.  Preflight-Warnung
`storage_root_unavailable` (Wurzel fehlt/nicht beschreibbar, z. B. Platte
weg) im Dashboard-Banner.

*Eingriff:* API ~350 Zeilen + Tests ~250; PHP ~350 (Config/Storage,
Controller-Actions, Sperren, Seite + JS); PLAYOUT ~40 + Tests; Handbuch
LOCAL_MACHINE EN/DE/FR/ES, INSTALL.md/MIGRATION.md (Konfig-Pfad = Startwert),
CHANGELOG, ARCHITECTURE Minor (0.34).  *Dauer:* ~2 Tage Bau, Abnahme = Umzug
nach `D:\stor` über die Oberfläche (4,3 GB ≈ 1 min Kopie).  *Risiken:*
API-Neustart während der Kopie (wiederaufnehmbar), Defender-Echtzeitscan
auf dem Ziel (Ausnahme setzen), ACL: Zielordner erbt vom Laufwerk
(Authentifizierte Benutzer: Ändern — Backups ohne Erhöhung möglich, anders
als die Podcast-Dateien von 2026-06), lange Pfade (robocopy kann sie,
Prüfschritt nutzt `\\?\`-Präfix).
*Sinn:* hoch (Operator-Wunsch, wiederholbar, kein Hand-Edit).
*Empfehlung:* Go.  Offene Entscheidungen: (a) Löschen der alten Kopie per
Knopf oder nur manuell; (b) Netzlaufwerke (UNC) in v1 ausschließen; (c)
Aufnahme-/Import-Ordner bleiben eigene Einstellungen.

*Nebenbefund (eigenes Thema):* Auf der Maschine läuft **Microsoft Defender**,
nicht Bitdefender, und **keine einzige Pfad- oder Prozess-Ausnahme** ist
gesetzt — die Liste aus MIGRATION.md §3.2 gilt damit für Defender und ist
nicht umgesetzt.  Echtzeitscan auf `C:\rastatime\scheduler`, den Aufnahmen und
Liquidsoap kann I/O-Spitzen verursachen; Operator-Entscheidung.

**(Vorgeschichte:)** ERNEUT DEFER (Operator-Entscheid 2026-08-26 bei der Migration):
die neue Maschine hat **keine zweite SSD/D:** — Medien bleiben unter
`C:\RASTATIME\media`, MIGRATION.md §4.4/§4.5 wurden übersprungen (kein
MediaService-Patch, kein cc_files-Rewrite; 340/340 DB-Pfade auf Disk
verifiziert). **Neue Vorbedingung:** D:-Laufwerk nachrüsten — Operator
erhält die zusätzliche Festplatte laut eigener Aussage in den Tagen nach
dem 2026-08-26; danach als eigenes Wartungsfenster nach §4.4/§4.5
durchziehen (Doku bleibt gültig; Reihenfolge: Platte als D: formatieren →
Dienste stoppen → §4.4 a–c Code/Conf/DB → §4.5 robocopy-Flatten →
3-Track-Verifikation → Dienste starten).
**(Ursprünglicher Plan unten zur Historie:)**
**Status (alt):** Geplant für die Hardware-Migration nächste Woche.
**Evaluiert:** 2026-05-29 (Operator-Wunsch "kosmetische Dinge").
**Operator-Entscheidung 2026-05-29:** in die Hardware-Migration
integrieren statt isoliert auf der Live-Maschine (Daten-Migration,
nicht kosmetisch).

**Zwei Wünsche, beide an der Storage-Struktur:**
1. **Root-Folder weg vom Projektordner.**  Aktuell
   `C:/rastatime/media` (= rastatime.conf storage.path, im Repo-Baum).
   Ziel: `D:\stor` auf SSD-B der neuen Maschine.
2. **owner-id-Unterordner `imported/2/` wegsparen.**  Die `2` ist die
   User-ID des importierenden Operators (`MediaService.php` Z.35
   `'/imported/' . $fileOwnerId`).  Bei Single-Operator überflüssig.
   Ziel: `D:\stor\imported\<artist>\<album>\...` ohne owner-id-Ebene.

**Warum nicht jetzt isoliert:** beides ist Daten-Migration
(cc_files.filepath + cc_music_dirs.directory umschreiben + Files
physisch verschieben).  Auf der Live-Maschine = Sendeausfall-Risiko
bei unvollständiger Migration.  Bei der Hardware-Migration werden die
Files eh alle verschoben → risikofrei + keine Doppelarbeit.

**Vollständig dokumentiert in `docs/operator/MIGRATION.md` §4.4 + §4.5:**
- Code-Patch MediaService.php (owner-id-Segment raus)
- rastatime.conf storage.path → D:/stor
- DB-Transaktion: cc_music_dirs.directory + cc_pref + regexp_replace
  auf cc_files.filepath (`imported/<digits>/` → `imported/`)
- robocopy-Flattening beim Restore
- Verifikation (3 Tracks abspielen vor Go-Live)

**Side-Fund 2026-05-29:** MIGRATION.md hatte einen falschen
Storage-Pfad (`C:\rastatime\stor` existiert nicht, echt ist
`C:\rastatime\media`) — beim Audit gefunden + korrigiert (sonst hätte
das Media-Backup die Library verfehlt).

**Offen bei der Migration:** show-images + auto-dj-logos behalten
vorerst ihre `imported/<owner-id>/`-Subtrees (selten, klein); optionale
DB-Spalten-Bereinigung dokumentiert aber nicht Pflicht.

**Aufwand:** Teil der Migration (kein separater Aufwand); Code-Patch
~3 Zeilen, DB-Transaktion ~10 Zeilen SQL.
**Risiko:** Niedrig im Migrations-Kontext (geplanter Wartungs-Stopp +
Verifikations-Schritt vor Go-Live).

### ✅ Legacy-mpv-Code-Delete (erledigt 2026-09-10)

**Status:** ✅ **DONE 2026-09-10** (Arbeitsreihenfolge Punkt 15, Operator-Go).
Gelöscht: `mpv_engine.py`, `ffmpeg_streamer.py`, der Streamer-Test, alle
`streaming_handled_externally`-Zweige im Scheduler, Icecast-`killsource`,
Listener-Relais-Zugangsdaten, Stream-Output-Hot-Reload, der Icecast-
`listmounts`-Poller und `engine_kind` im Switcher, Engine-Auswahl in
`__main__` (`RASTATIME_PLAYOUT_ENGINE` nur noch `liquidsoap`, sonst
CRITICAL + Abbruch).  DJ-Kick jetzt per Harbor-Telnet
(`master_dj.stop`/`show_dj.stop`); Capture-Restart-Callback und
Webstream-Resume bewaffnen die Liquidsoap-Quellen statt URLs in die
Request-Queue zu schieben.  Details CHANGELOG „Legacy-mpv-Engine
gelöscht", ARCHITECTURE §23.28.  **Abweichung vom Plan:**
`ffmpeg_linein_capture.py` bleibt — es ist seit Option B (2026-09-03)
der aktive MME-Feeder-Pfad jedes geplanten Line-Ins, kein Legacy-Rest;
`_stable_id_to_dshow_audio` musste daher nicht umziehen.  ffmpeg.exe
bleibt damit als Feeder-Encoder in Betrieb.

**Ursprünglicher Plan (historisch):**

**Status (alt):** Go nach 1 Woche stabilem Live-Betrieb.
**Evaluiert:** 2026-05-29.  Phase E + F Code-DONE + Live-Test
beide erfolgreich (Phase E: BBC-Webstream am 2026-05-29 18:40,
Phase F: Line-Input am 2026-05-29 spätabends).

**Polish-Items (deferred zur Hardware-Migration):**
- Phase-E + Phase-F: kleine Haker während Webstream/Line-Input —
  Operator-Hypothese: CPU-bound auf i3-1315U.  Test auf neuer
  Lenovo M70s Gen 5/6 ohne Bottleneck.

**Was zu löschen ist (~2800 LoC):**
- `backend/playout/rastatime_playout/engine/mpv_engine.py` (~450 LoC)
- `backend/playout/rastatime_playout/engine/ffmpeg_streamer.py` (~500 LoC)
- `backend/playout/rastatime_playout/engine/vlc_engine.py` (falls obsolet)
- `backend/playout/rastatime_playout/engine/ffmpeg_linein_capture.py`
  (~806 LoC) — **ABER VORHER** den reinen Helper
  `_stable_id_to_dshow_audio` (dshow-Spec aus Device-GUID) in ein
  neutrales Modul herauslösen (z.B. `engine/dshow_device.py`): der
  Liquidsoap-Pfad seit Phase F-2 (`input.ffmpeg(dshow)`) importiert
  diesen Helper und würde sonst brechen.  Operator-Entscheid
  2026-05-30: FfmpegLineinCapture-Löschung an diesen mpv-Cleanup
  gekoppelt (statt Einzel-Löschung).
- Pypo-Scheduler-Branches `_on_*_start` mpv/VLC-Pfade + die
  `_linein_capture`-Konstruktion/Watchdog-Verdrahtung in
  `playout_scheduler.__init__` + Legacy-Line-In-Pfade
  (`_on_linein_start`/`_on_stop`/Resume) (~250 LoC)
- DeprecationWarning + env-var-Fallback (`RASTATIME_PLAYOUT_ENGINE=
  mpv|vlc`) in `__main__.py`
- Plus zugehörige Tests (`test_ffmpeg_streamer_*`, `test_mpv_*`;
  `test_scheduler_linein.py` Legacy-Pfad-Tests anpassen, der
  FfmpegLineinCapture-Mock im Liquidsoap-Pfad entfällt)

**Side-Effect**: ffmpeg.exe-Dependency extern komplett weg — seit
Phase F-2 nutzt nur noch der Legacy-mpv-Line-In-Pfad
FfmpegLineinCapture; mit dem mpv-Delete fällt auch das letzte externe
Subprozess-Spawning weg.  liquidsoap-internal libavcodec/format bleibt.

**Aufwand:** ~3-4 h inkl. Helper-Umzug + Tests-Updates + voller
Regression-Check.
**Vorbedingung:** Neue Hardware in Betrieb + 1 Woche Stabil-Lauf
mit Phase-E + Phase-F aktiv (deferred zur Hardware-Migration).
**Risiko Live-Betrieb:** Niedrig — wir löschen nur Code-Pfade die
nicht mehr aktiv sind (`streaming_handled_externally=True` ist seit
Phase-D Cutover fest).


### ✅ Phase-E Polish: Webstream-Buffer + Switch-Verhalten — ROOT CAUSE BEHOBEN 2026-08-30

**Status:** ERLEDIGT 2026-08-30 (`428805e` + cc_pref-Update) — und die
Ursache war **weder Buffer noch Switch noch Hardware**: Auf Windows löst
`localhost` AAAA-first (`::1`) auf, Icecast 2.4.4 lauscht nur IPv4 —
jeder **ICY-Metadata-Update-Call** der Icecast-Outputs (pro Trackstart,
für mp3+aac-Mount) verbrannte ~5 s im IPv6-Connect und fror die
Liquidsoap-**Hauptclock** ein (~10 s gestapelt). Bei Webstream-Shows
fraß jeder Freeze-Catchup den 5-s-Brückenpuffer → Switch-Flip → neuer
Trackstart → nächster Freeze = der 11-s-Ping-Pong (Symptome 1+3).
Datei-Shows hatten dieselben Freezes an jedem Trackwechsel (4–9/Show).
Symptom 2 (Mount-Abriss): seit Cutover 0× — Alt-Hardware-Artefakt.
**Beweiskette** (autonom, 0 On-Air-Impact, Testbett auf /polish-test):
3-Tage-Log-Korrelation (Webstream 50–86, Datei 4–9, Leerlauf 0 Catchups)
→ Quelle sekundengenau glatt (320 kbit/s) → T1/T2/T5/T7 isoliert sauber
→ **T9 host=localhost: 25 Tracks = 25 Catchups (1:1)** →
**T10 host=127.0.0.1: 26 Tracks = 0 Catchups**.
**Fix:** (a) `cc_pref stream_output_1..3` host → `127.0.0.1`;
(b) Renderer-Härtung `_normalize_loopback_host()` in
`liquidsoap_config.py` (+6 Tests, 81/81 grün). Live seit 2026-08-30
17:16 (Referenz: 17:07-Show 9 min vor dem Fix hatte noch 12 Catchups).
**Rest-Validierung:** Show-Fenster 2026-08-31 (08:07 Datei / 12:07 +
17:07 Webstream lokal) müssen ~0 Catchups zeigen —
`Select-String C:\RASTATIME\logs\liquidsoap-stdout.log -Pattern '2026/08/31.*catchup'`.
**(Ursprüngliche Symptom-Analyse unten zur Historie:)**
**Evaluiert:** 2026-05-29 (Phase-E Live-Tests).

**Beobachtete Symptome im Live-Test 19:00-19:09:**

1. **Regelmäßige kleine Haker** während Webstream läuft —
   möglicherweise input.http buffer-underrun bei Network-Jitter,
   ODER CPU-Bottleneck auf der aktuellen i3-1315U-Hardware.
2. **Mountpoint /rastatime verschwand kurz** während kurzer
   Scheduled-Tracks — Icecast PUT-Verbindung abriss (sollte mit
   Liquidsoap eigentlich persistent sein). Möglicherweise PortAudio-
   underflow → Liquidsoap-Cascade.
3. **Falscher Track (Intro BBC News kurz) wurde mittendrin im
   Webstream hörbar** — wenn webstream.is_ready=false (Buffer leer)
   flippt der switch kurz zu scheduled; wenn dort noch ein Track in
   der queue hängt, kommt er als Schnipsel raus.

**Hypothesen:**
- Initial-Buffer von 5 s (post-fix) reicht möglicherweise immer noch
  nicht bei Network-Jitter oder CPU-Last-Spitzen.
- Switch-Flip bei kurzem Buffer-Underrun ist zu aggressiv —
  bräuchte Debounce (z.B. minimum 3 s nicht-ready bevor wegschalten).
- Scheduled queue sollte beim webstream.start geleert werden (Pypo
  ruft `engine.stop()` was deferred-stop ist; eventuell racy bei
  back-to-back Track→Webstream-Übergängen).

**Diagnose-Plan (nach Hardware-Migration):**
1. Burn-In auf neuer Maschine (i5-14400 oder Core Ultra 5 225) ohne
   CPU-Bottleneck — wenn Haker weg → Hardware war Ursache, fertig.
2. Wenn Haker noch da: Buffer 5s → 10s erhöhen, Live-Test.
3. Wenn Haker noch da: Switch-Debounce via `source.available(...)`
   wrapper testen.
4. Mountpoint-Verschwinden: PortAudio-Logs prüfen, ggf. buffer-Größe
   für PortAudio-Bus-Split erhöhen.

**Aufwand:** ~4-8 h für Diagnose + Polish-Iterationen.
**Vorbedingung:** Hardware-Migration durch (Lenovo ThinkCentre M70s
mit dezenter CPU).
**Risiko Live-Betrieb:** Niedrig — Code-Pfad steht, nur Tuning.

**Workaround heute:** Phase-E funktioniert, mit den o.g. kleinen
Haker-Symptomen. Akzeptabel für die nächsten Tage bis Hardware kommt.


### ✅ Internet-Erreichbarkeit via HTTPS — Weg A (Operator-Entscheidung 2026-10-04, LIVE 2026-10-06)

**Stufe 3 bestanden 2026-10-06 08:40–08:52 (Operator von extern, 198.51.100.20):**
UI-Login, Calendar inkl. Dialoge, Streams aac/ogg/mp3 über `/stream/`, HTTP→HTTPS, DJ-
Einwahl über `radio.example.org:8001` als Host `djuser` (08:51:00 accepted →
`scheduled -> show` → Trennen 08:51:22).  Von hier: API über Name und LAN-IP 200,
sensible Pfade (`/.git/*`, `/.env`, `/config/*`, `/server-status`) → Login-Redirect,
nichts außerhalb des Docroots erreichbar.  Widgets ungeprüft (noch nicht in Verwendung).
Befund: Internet-Scanner treffen die Seite bereits (Dutzende IPs in den ersten Stunden,
`/.git/config`, `/.htpasswd`, `/api/.env`) — alles abgewiesen; Login-Brute-Force-Schutz
fehlt (💡 unten).  **Punkt 16 erledigt.**

**Entscheidung 2026-10-04:** **Weg A** (Studio-PC direkt, feste öffentliche IP),
öffentliche URL `https://radio.example.org` für Planer-UI und Hörer-Stream;
die **DJ-Einwahl bleibt HTTP** (Harbor :8001 direkt weitergeleitet, kein TLS —
Operator-Entscheidung; Empfehlung: für Remote-DJs Custom-Login der Sendung statt
UI-Konten, weil die Zugangsdaten im Klartext reisen).  `cloud.example.org` ist
ein eigener Server, aber nicht als Edge brauchbar.  Stufenplan:
**0 Vorbedingungen** — 17c Secrets (vorgezogen), PostgreSQL + RabbitMQ auf
127.0.0.1, Firewall-Eingang nur 80/443/8001.  **1 Code** (RASTATIME) — interne
API-Basis vom `public_url` trennen, `public_url` = https://…, Django
`ALLOWED_HOSTS`/`CSRF_TRUSTED_ORIGINS`, HTTP→HTTPS-Redirect + HSTS, Stream-Proxy
`/stream/<mount>` → Icecast :8000 (ICY-Header, kein Puffern), Widgets/CORS gegen
die neue URL.  **2 Infrastruktur** (Operator) — DNS-A-Record, Router-Forwards
80/443/8001 → 192.168.1.164, win-acme (Let's Encrypt, Auto-Renewal), Apache-SSL-
vHost (conf aus dem Repo), Hairpin-NAT/Split-DNS fürs LAN.  **3 Abnahme** —
von außen (Mobilfunk): UI-Login, Stream, BUTT-Einwahl, Widgets, HSTS, SSL-Labs-
Note, aus dem LAN per öffentlichem Namen.
**Stand 2026-10-04 — Stufe 0 vorbereitet (Operator-Go):** Runbook
`docs/operator/GO_LIVE_HTTPS.md` §0 mit Secrets-Inventar (Werte nie ausgegeben):
UI-`admin` noch Standardpasswort, DB- und RabbitMQ-Passwort = Beispielwerte,
RabbitMQ-`guest` (administrator) existiert, Icecast source/relay/admin 5 Zeichen,
Harbor-Rückfall 8 Zeichen; `api_key`/`secret_key`/`internal_listener`/Master-
Source bereits custom.  Code: Line-In-Capture nimmt die Icecast-Zugangsdaten aus
Settings → Streams (vorher fest `admin`).  Befund Netz: PostgreSQL (pg_hba nur
localhost), RabbitMQ und API lauschen auf 0.0.0.0; Firewall-Regeln 80/443/8001
+ obsolet 8002, Programmregeln „any port" für Erlang/epmd/liquidsoap (eine auf
`C:\temp\liq245`).  **Block 1 (DB-Passwort + PostgreSQL auf localhost) erledigt 2026-10-04 16:40,
verifiziert:** DB-Login mit dem Wert aus `rastatime.conf` ok, 5432 nur 127.0.0.1/::1,
UI 200, API 200, Playout armed=8, kein Auth-Fehler mehr seit 16:38.  Lehre: ein
Passwort mit führendem `!` ohne Anführungszeichen macht die YAML-Datei ungültig —
alle Dienste standen ~10 min, der YAML-Parser schrieb den Wert in zwei Logs
(maskiert); seither „Passwörter in rastatime.conf immer in Anführungszeichen"
im Runbook.  **Block 2 (RabbitMQ) erledigt 2026-10-04 16:58, verifiziert:** Benutzer nur noch
`rastatime` (`guest` weg), Passwort custom, AMQP-Listener nur 127.0.0.1:5672
(`rabbitmq.conf`), Analyzer „Listening for messages", Worker idle, Playout ohne
Fehler, PHP erreicht localhost:5672 (IPv4).  Nebenbefund: pika löst `localhost`
zuerst nach `::1` auf → 2 s Verzögerung + Fehlerzeilen je Verbindung; Abhilfe
`listeners.tcp.local_v6 = ::1:5672` als zweite Zeile (optional).
**Block 3 (Icecast + Harbor) erledigt 2026-10-04 17:16, verifiziert:** icecast.xml
source/relay/admin/master custom, Settings → Streams Ausgänge 1–3 Passwort + Admin-
Passwort custom, `stream.harbor.*` custom; PLAYOUT renderte beide .liq 17:13:05,
STANDBY auf den Fallback-Mounts seit 17:13:24, Hauptinstanz nach erzwungenem
`nssm restart` 17:15:52 auf allen drei Mounts, Hörerstatistik (`/admin/stats.xml`)
mit neuem Admin-Passwort 200.  Lehre: der Playout schiebt den Liquidsoap-Neustart
auf, solange ein Item läuft (Webstream 17:07–17:15) → Stream war 17:12:54–17:15:52
leer; im Runbook jetzt `nssm restart RASTATIME-LIQUIDSOAP` als fester Schritt und
„nicht während eines laufenden Items".  **Block 4 (API-Bind + Firewall) erledigt 2026-10-04 17:35, verifiziert:** API nur
127.0.0.1:8765 (LAN-Zugriff 000), Apache-Proxy `/api/v2/version` 200, Playout lädt
den Plan weiter; Firewall-Eingang jetzt 80, 443, 8000 (Icecast, LAN), 8001 (Harbor),
Apache- und Liquidsoap-Programmregel — 8002, Erlang, epmd und die `C:	emp`-Liquidsoap-
Regel sind weg.  Nebenbefund: UltraVNC lauscht auf 5800/5900, Intel LMS auf 16993
(nur LAN, keine Weiterleitung — bei Punkt 17c/Stufe 2 bewusst entscheiden).
**Block 5 (UI-`admin`) erledigt 2026-10-04 17:40.  Prüfung 0.7 bestanden — Stufe 0
abgeschlossen:** alle Secrets „custom" (api_key, secret_key, DB, RabbitMQ,
internal_listener, Harbor ×2, Icecast ×3, Streams-Ausgänge ×3), UI-Admins ohne
Standardpasswort, RabbitMQ nur `rastatime`, Listener außerhalb Loopback nur 80, 8000,
8001 (+8002 Liquidsoap, nicht weitergeleitet), alle Dienste laufen, UI 200, drei
Mounts.  **Stufe 1 (Code) erledigt 2026-10-04 (`a0fc2f3`):** `general.internal_url` +
`internal_base_url()` (Playout v1-Client, DJ-Auth, Analyzer-Callback, Notify),
Hörer-URL `<public_url>/stream/<mount>`, `infra/apache/` (Stream-Proxy, ACME-Alias,
443-vHost), Django ALLOWED_HOSTS/CSRF/Proxy-Header, CORS-Origin-Bug behoben; Suite
739 passed, Apache-Syntax mit Includes OK, `/embed/player` liefert `/stream/`-URLs.
**Offen (Operator, Stufe 1 aktivieren):** zwei `Include`-Zeilen in httpd.conf
(stream-proxy, acme), `C:\RASTATIME\acme` anlegen, Apache/PLAYOUT/ANALYZER neu
starten; Prüfung `http://192.168.1.164/stream/rastatime`.  Nebenbefund: `config/
icecast.xml` ist versioniert und trägt seit Block 3 die echten Passwörter im
Arbeitsbaum — nicht committen; Vorschlag: aus dem Index nehmen + `.example`.
**Stufe 1 aktiviert 2026-10-05 09:30 (Operator: Includes nach Notepad++-als-Admin,
Apache neu):** `/stream/rastatime` über Apache 200/audio/mpeg mit ICY-Headern, ACME-
Alias liefert Testdatei als text/plain, Player/Widgets auf `/stream/`, Playout und
Analyzer intern auf 127.0.0.1.  Nachbesserung `e7113e5`: Status/Admin/Playlist-Pfade
unter `/stream/` waren noch erreichbar (Location-Reihenfolge) — wirksam beim nächsten
Apache-Neustart (mit Stufe 2).  `icecast.xml` aus dem Index (`f89cf83`, `.example`).
**2026-10-05 10:15 LAN-Adresse → 192.168.1.64** (Operator, DHCP-Bereich; IP bleibt statisch,
IPv6 bleibt an — nur Link-local, kein AAAA-Record geplant): `public_url` + Icecast-
`<hostname>` nachgezogen, Repo/Werkzeuge/Memory bereinigt; Router-Forwards in Stufe 2
auf 192.168.1.64.  **Stufe 2 bis Punkt 3 erledigt 2026-10-05 22:36:** Zielnetz (Profil Privat, NTP
`*.pool.ntp.org`, Gateway/DNS 192.168.1.1), A-Record `radio.example.org →
203.0.113.10` (kein AAAA, extern aufgelöst), Forwards 80/443/8001 → 192.168.1.64
(Hairpin per IP funktioniert), Module ssl/socache_shmcb/http2, Zertifikat per win-acme
(Let's Encrypt, gültig bis 2027-01-03, Aufgabe „win-acme renew" 09:00, Renewal-Skript
nach Fix `ca1b991` getestet), TLS-Host aktiv: TLS 1.3, HSTS, Redirect nur für den
öffentlichen Namen, LAN per IP ohne Redirect, Stream und ACME-Pfad über den Namen,
Icecast-Status/Admin/Playlists 403; Handy-Test (Mobilfunk) vom Operator bestanden.
Zweimal musste die httpd.conf-Bearbeitung wiederholt werden (Notepad++ ohne Admin
speichert still nicht — immer mit `Select-String` gegenprüfen).  **Offen:** Router-
DNS-Override `radio.example.org → 192.168.1.64` fürs Haus (Gateway cacht NXDOMAIN),
dann Punkt 2.4 `public_url = https://radio.example.org` + Neustart API/PLAYOUT/
ANALYZER — **erledigt 2026-10-06 08:30** (Gateway löst den Namen inzwischen auf, Hairpin trägt das
Haus; Override optional): API über den Namen 200, Settings `ALLOWED_HOSTS`/CSRF/CORS auf
`radio.example.org`, Playout/Analyzer intern 127.0.0.1, Player/Widgets/Embed auf
`https://…/stream/<mount>`, Stream + Widgets über 443 200.  Nachbesserung `0b2453e`:
LAN-Adresse (automatisch ermittelt) und `allowed_cors_origins` bleiben in
`ALLOWED_HOSTS`/`CSRF_TRUSTED_ORIGINS`, sonst war `http://192.168.1.64` für API-Seiten tot
(API-Neustart nötig).  Daten-Fix: Station-Podcast-URL `http://localhost/feeds/station-
rss` (Installationswert, als RSS-Link auf jeder Seite) → `https://radio.example.org/
feeds/station-rss`.  **Jetzt Stufe 3** (Abnahme von außen).
**Evaluierung 2026-10-03 (6 Punkte, Live-Readiness Punkt 16):**  **Befund:** alles nur im LAN — Apache
2.4.68 nur :80 (mod_ssl/http2/remoteip vorhanden, nicht konfiguriert), Icecast
2.4.4 :8000 (+8080/8443 ohne TLS; libssl-DLLs liegen bei), Harbor :8001 Klartext
(Liquidsoap-Harbor kann kein TLS), API :8765 auf 0.0.0.0 (zusätzlich von Apache
unter /api/v2 proxied), **PostgreSQL :5432 und RabbitMQ :5672 auf 0.0.0.0**
(nur Firewall davor), Firewall an, Eingangsregeln 8001/443 aktiv.  `public_url`
= http://192.168.1.164 wird vom PLAYOUT als Basis des Legacy-v1-API-Clients und
der DJ-Auth-Prüfung benutzt (32 Dateien) → muss intern bleiben, wenn die
öffentliche URL eine andere wird (`RASTATIME_DJ_AUTH_WEB_URL` existiert; v1-
Client braucht eine eigene interne Basis).  Legacy setzt `session.cookie_secure`
nur bei `$_SERVER['HTTPS']` → hinter einem TLS-Proxy `SetEnvIf X-Forwarded-Proto`;
Django `ALLOWED_HOSTS = ["*"]`, kein `CSRF_TRUSTED_ORIGINS`.  Secrets sind
Einrichtungswerte (17c).  **Wege:** A direkte Exponierung (Port-Forwards 80/443
→ Studio-PC, mod_ssl + win-acme, Apache proxied Icecast, Harbor via stunnel/VPN)
— ein Rechner, aber der Sende-PC steht im Internet und Hörerlast liegt auf dem
Studio-Uplink; **B Edge-Server** (VPS, Caddy/nginx mit Auto-TLS, Icecast-Relay
oder RASTATIME pusht `output.icecast` dorthin, Studio nur ausgehend bzw. per
WireGuard) — Studio ohne Eingangsport, Hörerlast in der Cloud, ein kleiner
Zusatzrechner; C Cloudflare Tunnel (+ Access) für die UI — kein Eingangsport,
SSO-Tor, aber kein Dauer-Audio über den Tunnel.  **Empfehlung:** Stufenplan
0 Secrets + DB/RabbitMQ auf 127.0.0.1 binden (Vorbedingung) → 1 Public Stream
per Push auf einen Cloud-Icecast hinter TLS (B) → 2 Remote-UI per WireGuard
(Admins) oder Cloudflare Tunnel + Access (DJs/Planer) → 3 DJ-Einwahl von außen
nur per VPN.  Codeanteil in RASTATIME ~50 Zeilen (interne API-Basis getrennt
von `public_url`, Forwarded-Proto, CSRF-Origins).  Offene Fragen an den
Operator: ist `cloud.example.org` ein eigener Server (dann Edge = dort), und
wer braucht UI / DJ-Einwahl von außen?  **Vorherige Idee (2026-08-26):**
**Kern:** Router-Forwards minimal halten (nur Stream; UI/DJ besser via VPN),
DynDNS/Domain + A-Record, `public_url` auf öffentliche URL (erfordert
Hairpin-NAT oder Split-DNS für LAN-Zugriff), TLS via Reverse-Proxy (Mixed-
Content: HTTPS-Website blockt HTTP-Stream → auch Icecast hinter TLS).
**Harte Vorbedingung:** Secrets-Härtung — `api_key`/`secret_key`
(change-before-production), Icecast source/relay/admin = `admin` (inkl.
`cc_pref stream_output_*`), Harbor `changeme`, `internal_listener`-Default;
PostgreSQL/RabbitMQ niemals forwarden. Bei Interesse formale Evaluierung
nach Konvention (6 Punkte).

### ✅ Login-Brute-Force-Schutz für die öffentliche UI (notiert 2026-10-06, (a)(b)(c) gebaut und abgenommen 2026-10-06, `7bb67a7`)

**Stand 2026-10-23 (Aufräum-Durchgang):** Neustarts und Aufgabe „RASTATIME-FirewallWatch" sind erledigt (Live-Readiness komplett 2026-10-06).  Später 2FA/Allowlist bleibt 💡.

**Stand 2026-10-06:** (a) Web-Login je Adresse 10/15/15 hart, je Benutzer 20/60/5 weich
(429 + Retry-After, Migration 0064) und (b) Harbor-Drossel 5/10/15 im Playout gebaut,
live geprobt (Web) bzw. getestet (15 Tests); Details CHANGELOG 06.10., Handbuch
USERS_AND_ROLES §8, Architektur §23.53.  **(c) gebaut 2026-10-06:** Grund-Header (zu frühe DJ-Einwahl zählt nicht), Playout-
Endpoints, System Status „Gesperrte Adressen" mit Entsperren, `rt-blocks.ps1`,
`rt-firewall-watch.ps1` (Trockenlauf 48 h: 9 Scanner).  **Offen (Operator):** PLAYOUT-
Neustart, Apache-Neustart (.mo), Aufgabe „RASTATIME-FirewallWatch" registrieren, Seite
einmal ansehen; später 2FA/Allowlist (💡).
**Ursprüngliche Idee:**  Seit dem Go-Live treffen Scanner die Seite im Stundentakt; die
Legacy-Login-Seite kennt weder Sperre noch Verzögerung nach Fehlversuchen, und auf
Windows gibt es kein fail2ban.  Optionen: (a) Zähler in `cc_pref`/Session + wachsende
Verzögerung je IP/Benutzer im `LoginController` (~60 Zeilen), (b) Apache `mod_security`
(Windows-Build schwierig) oder `mod_evasive` (nicht verfügbar), (c) Skript, das
`https-access.log` auswertet und IPs per `New-NetFirewallRule` zeitweise sperrt
(Aufgabenplaner, 5-min-Takt).  Empfehlung: (a) zuerst, (c) als Ergänzung.  Dazu
2FA/Allowlist für Admin-Konten erwägen.  Vorbedingung: Operator-Go, Testplan (14).

### ✅ Icecast 2.4.4 → 2.5.x Upgrade (Future) - erledigt 2026-10-24 (2.5.0 live, Bewährung bis 2026-11-23 bestanden, Rückfall 2.4.4 entfernt 2026-11-23)

**Status:** Idea — bewusst NICHT in der Hardware-Migration 2026-08 gemacht
(Operator-Entscheid: 2.4.4 wie alte Maschine, kein Versionssprung im Umzug).
Die Live-`icecast.xml` ist empirisch auf 2.4-Semantik abgestimmt: Source-Auth
via `<authentication type="url">` + `stream_auth`, DJ-Connect/Disconnect via
`mount_add`/`mount_remove` direkt an den Playout-Listener :8770. Icecast 2.5
ersetzt diese Optionen durch `event-bindings` — Upgrade erfordert Portierung
der Auth-/Notify-Verdrahtung + Livetest des kompletten DJ-Pfads (Master/Show
connect, Source-Switch, Watchdog). 2.5.0-win64-Installer lag bereits vor
(`C:\_install\icecast_win64_2.5.0.exe`). **Vorbedingung:** stabiler Betrieb
nach Migration + eigenes Wartungsfenster mit Rollback (2.4.4-Baum unter
`C:\Tools\Icecast` sichern).

### ✅ Phase-E ICY-Metadata-Forwarding → Stream-Metadaten komplett (DONE 2026-09-13)

**Status:** Erledigt 2026-09-13 (Arbeitsreihenfolge Punkt 8, Operator-Go,
`b997a7a`).  Umfang gewachsen: nicht nur Webstream-Titel,
sondern Stream Label (drei Varianten), Off Air Metadata bei Stille,
Show-Name für DJ/Webstream/Line-In, Mount-Genre/URL.  Details CHANGELOG
„Stream-Metadaten" und ARCHITECTURE §23.29; Replikat-E2E acht Schritte grün.
**Live-Abnahme 2026-09-13/14 (nach dem Operator-Neustart aller Dienste):**
Datei-Show 13.09. 16:17–16:20: „C-60 - Mutters kleine Helfer" auf MP3/AAC
binnen 5 s nach dem Start, 2 s nach dem Ende wieder der Off-Air-Text.
Webstream-Show „Event Calendar" 14.09. 08:07–08:15: Show-Name ab
08:07:00 (der Cloud-Stream sendet keine eigenen ICY-Titel), Off-Air-Text ab
08:15:00.  OGG jeweils im Stream geprüft (Opus-Tags); die Icecast-Statusseite
zeigt für OGG-Mounts keinen Titel.  Rückwirkend nicht belegbar: das
Icecast-`access.log` protokolliert `/admin/metadata` ohne Titeltext.  Nach
dem außerplanmäßigen LIQUIDSOAP-Neustart 14.09. 03:51 hat PLAYOUT die Werte
neu gesetzt (siehe Item „Liquidsoap stirbt beim Wiederöffnen des
Tascam-Ausgangs nach Pufferleerlauf").
**Ursprünglicher Eintrag:**
**Status (alt):** Idea — nice-to-have, nicht eilig.
**Evaluiert:** 2026-05-29.

Aktuell setzt Pypo per `var.set webstream.gain = X` den Stream-Gain,
aber die LIVE-ICY-Metadata vom Webstream (z.B. BBC's aktueller Track-
Title) wird nicht an Hörer durchgereicht. Die Hörer sehen weiterhin
die Pypo-Schedule-Metadata (Show-Name), nicht die Stream-internen
Title-Updates.

input.http hat `on_metadata` callback → könnte via Liquidsoap-Script
in Bus-metadata gepumpt werden. Aufwand: ~50-100 LoC Template + Test.

### ✅ Widgets — drei Wellen (DONE 2026-09-18, alle 15 Embed-Endpoints live verifiziert)

**Status:** Go in Wellen statt Big-Bang — alle drei Wellen plus Player v2 geliefert (Arbeitsreihenfolge Punkt 12).
**Evaluiert:** 2026-05-22.
**Operator-Wert:** Hoch — Widgets sind die Public-Face der Station.
**Risiko Live-Betrieb:** Niedrig (isoliert vom Stream).

**Welle 1 (~1 Woche):**
- ✅ **DONE** Current Show + Current Track Widget mit Restzeit (Section 23.22, Commits 64a0b15 + Polish a5452c6)
- ✅ **DONE** Widget-Polish 2026-05-22: 300 px Breitencap, `?overflow=ellipsis|marquee`, operator-konfigurierbare Empty-State-Labels via neuem Submenu **Widgets → Current Show/Track**
- ✅ **DONE** Next Shows / Latest Shows Widget mit Show-Filter via `?show_id=N` (Stable über Recurring-Instanzen) und `?show=Name` als Fallback. Shared template + JSON-Endpoint, ASC/DESC-Ordering, `modified_instance=TRUE`-Filterung wie internes Dashboard. Settings-Submenu **Widgets → Next/Latest Shows** mit Show-Picker-Dropdown + 2 Empty-State-Labels + Preview + Embed-Code-Generator.
- ✅ **DONE** On-Air-Today Widget mit Header-Band, Time-Range + Show-Name pro Zeile, current-Row bold, Show-Links (target="_blank"). Code-Default 6 Zeilen (`ON_AIR_TODAY_DEFAULT_LIMIT`), URL-Override `?limit=N` (1..20), optionaler `?day=YYYY-MM-DD` für historische/zukünftige Tagesübersichten. Station-Kalendertag hart gedeckelt — nie morgige Shows. Settings-Submenu **Widgets → On Air Today** mit 1 Empty-State-Label + Preview + Embed-Code.

**Welle 2 (~1.5 Wochen):**
- ✅ **DONE** Weekly Schedule modernisiert (Wave-1-Style): ±N-Wochen-Navigation (`?week_offset`), Link-Embedding mit `?link=plain|underline` (default plain), LibreTime-Branding raus, optionales BG-Bild via `?bg=URL`, `?theme=auto|dark|light`, vollständiger Vanilla-JS-Stack ohne jQuery/Handlebars. Settings-Submenu **Widgets → Weekly Schedule** mit Label + Preview + Embed-Code.
- ✅ **DONE** Multi-View Schedule Widget (`/embed/multi-view-schedule`) basierend auf FullCalendar 6.1.10 (lokal gehostet, kein CDN). Day / 2-Day / Week Views umschaltbar (`?view=` + in-widget Buttons). Show-Slots aus `cc_show.background_color`, Klick → Modal mit Description + URL-Button. Auto-Scroll zur now-Linie. ~5min Cache-Default. Settings-Submenu **Widgets → Multi-View Schedule**.

**Welle 3 (~1 Woche):**
- ✅ **DONE** Track History Widget (`/embed/track-history`) für letzte 7 Tage mit HTML5-Date-Picker + Now-Button + Pagesize-Dropdown (10/20/50/100), Time-Filter, Load-More-Pagination, Klick → Modal mit Show-Kontext + "Played in the show:"-Label. Webstream-Inklusion via LEFT JOIN + Metadata-COALESCE. Source: `cc_playout_history` LEFT JOIN `cc_files` LEFT JOIN `cc_show_instances → cc_show` mit Fallback auf `cc_playout_history_metadata`. Exclude-Short-Tracks Filter (Preference + URL-Override). Settings-Submenu **Widgets → Track History**.

**Nachwelle (2026-09-18, Operator-Go Option A):**
- ✅ **DONE** Stream-Player-Widget v2 — das letzte Upstream-Widget
  (2015er jQuery-Player) im Wellen-Stil neu gebaut; Details im
  CHANGELOG „Changed" 2026-09-18.  Damit ist der öffentliche Bereich
  jQuery-frei und Punkt 12 der Arbeitsreihenfolge komplett.
- 💡 Falls der Stations-Podcast öffentlich geschaltet wird
  (displayRssTab): Radio-Page braucht einen seiteneigenen Podcast-
  Tab-Link — der alte In-Player-Knopf (iframe-Injektion) wurde mit
  dem v2-Player entfernt.

**Aufwand gesamt:** ~1700 LoC + ~400 LoC Doku (Wellen 1-3) + ~700 LoC
Player v2.

**Welle 4 — Ideen-Sammlung (2026-09-18, Operator-Frage „was haben
andere Stationen, das uns fehlt?").  Noch KEIN Go — Bestandsaufnahme
der Datenlage + Priorisierung.  ENTSCHIEDEN am 2026-09-18: nur W4.1
gebaut, alles Übrige vom Operator abgelehnt.**

- ✅ **W4.1 Cover-Artwork in den Widgets — DONE + abgenommen 2026-09-18** (Operator-Go;
  Nachschärfung: Player per gespeicherter Checkbox, Track History ohne Cover;
  Details im CHANGELOG „Added").  Player + Track History default AN, Now
  Playing opt-in per `?art=on` (height="50"-Einbettungen).  **Offen als
  Betriebs-Aufgabe, kein Code:** nur 13 von 64 Musiktiteln haben Artwork
  (202 der 216 Cover hängen an Jingles) — Cover werden erst breit
  sichtbar, wenn die Musikdateien Bilder bekommen.  Ursprüngliche
  Notiz: — der
  verbreitetste Baustein auf Sender-Seiten, bei uns überall Text-only.
  Datenlage GUT: 216 von 372 Dateien haben `cc_files.artwork`, der
  Endpoint `/api/track?id=N&return=artwork` existiert und wird vom
  Song-Request-Widget schon genutzt.  Betrifft Now-Playing-Track,
  Player v2 und Track-History-Zeilen; überall mit Platzhalter für die
  42 % ohne Bild.  Aufwand ~0,5-1 Tag.
- ❌ ABGELEHNT (Operator 2026-09-18): **W4.2 Podcast-/On-Demand-Widget** (`/embed/podcasts`) — Liste der
  letzten Episoden mit Abspiel-Knopf; bei Sendern mit Nachhör-Angebot
  Standard, bei uns gar nicht vorhanden.  Datenlage GUT: 5 Podcasts,
  95 Episoden, 1 Stations-Podcast.  Aufwand ~1-1,5 Tage.  Vorfrage an
  den Operator: nur Stations-Podcast oder auch importierte Feeds?
- ❌ ABGELEHNT (Operator 2026-09-18): **W4.3 „Zum Kalender hinzufügen" (.ics)** — pro Show-Slot eine
  Termindatei; kleine, praktische Ergänzung für On-Air-Today /
  Weekly / Multi-View.  Datenlage vorhanden (Schedule).  Aufwand
  ~0,5 Tag.
- ❌ ABGELEHNT (Operator 2026-09-18): **W4.4 Hörerzähler** (`/embed/listeners`) — „N Hörer gerade".
  Datenlage GUT: Icecast-status-json live + 39.072 Zeilen
  `cc_listener_count`.  ZWEISCHNEIDIG: bei kleinen Zahlen öffentlich
  eher kontraproduktiv; falls gebaut, per Default AUS und optional als
  Tages-/Wochen-Höchstwert statt Momentanwert.
- ❌ ABGELEHNT (Operator 2026-09-18): **W4.5 Meistgespielt-Charts** (`/embed/top-tracks`) — Klassiker
  („Top 10 der Woche").  Technisch machbar: `cc_playout_history`
  (2.617 Zeilen) gefiltert auf `cc_track_types.code='music'`.
  ABER dünn: nur 64 Musik-Dateien im Bestand, Spitzenreiter 22 Plays
  in 90 Tagen — die Liste zeigt faktisch die kleine Rotation.  Ohne
  Track-Type-Filter dominieren Jingles/Teaser (241 Jingle-Dateien).
  Erst sinnvoll, wenn die Musik-Bibliothek deutlich wächst.
- ❌ **W4.6 Show-/DJ-Profil-Widget — ABGELEHNT (Operator 2026-09-18);
  war ohnehin BLOCKIERT durch leere Metadaten.**
  Auf Sender-Seiten üblich (Sendungsbild, Beschreibung, Moderation,
  nächste Termine), bei uns NICHT baubar: von 489 Shows haben nur 29
  ein `image_path`, 2 eine `description` und 9 eine `url`.  Das Widget
  wäre zu ~99 % leer.  **Vorbedingung:** Sendungs-Metadaten pflegen
  (Operator-Aufgabe, kein Code) — lohnt sich unabhängig davon, weil
  Multi-View-Modal und On-Air-Today dieselben Felder anzeigen.
- ❌ ABGELEHNT (Operator 2026-09-18): **W4.7 Grüße/Widmung im Song-Request** — freier Nachrichtentext
  zusätzlich zum Titelwunsch.  Erweiterung des bestehenden Widgets,
  kein neues.  Braucht Moderations-/Missbrauchs-Überlegung, bevor
  öffentlich freitext-Eingaben ins Haus kommen.
- ❌ **Bewusst NICHT vorgeschlagen:** Live-Chat (Moderationslast),
  Sleep-Timer/Wecker (Nischenfunktion, Browser-untauglich),
  „Listen on TuneIn/Alexa"-Kacheln (bloße Links, kein Widget).

---

### ✅ Line-In Metadaten in Track History (DONE 2026-05-22 v17)

**Status:** DONE — vereinfachte Variante umgesetzt.
Operator-Wunsch: nur den Line-Input-Namen loggen, keine
echten Stream-Metadaten.

**Was wurde gebaut:**
- `HistoryService::insertLineInLog()` + `endLineInLog()`
  — schreiben/schließen `cc_playout_history`-Rows mit
  `file_id = NULL` + Metadaten-Keys `track_title` /
  `artist_name`.
- `DashboardController::switchSourceAction` Hook — bei
  ON/OFF eines `master_dj` oder `live_dj` Source-Switches
  wird der History-Eintrag automatisch geschrieben /
  geschlossen.
- `widget_line_input_label` Preference (default "Line
  Input"), operator-editierbar unter Settings → Widgets
  → Track History.
- Track History Widget + Analytics Playout History
  Dashboard zeigen die Einträge automatisch (das LEFT
  JOIN + COALESCE-Pattern war schon da von der
  Webstream-Inklusion).

**Was wurde explizit NICHT gebaut** (war im ursprünglichen
Plan, aber Operator hat es verworfen):
- Liquidsoap-Skript-Modifikation zum Auslesen echter
  Line-In-Metadaten — Operator wollte das nicht, das
  Label-only Logging reicht ihm.
- Differenzierte Settings-Labels für master_dj vs
  live_dj — beide nutzen das gleiche `track_title`, im
  `artist_name` steht der raw source identifier
  ("Master Source" / "Show Source") falls eine spätere
  UI-Erweiterung sie unterscheiden möchte.

**Bekannte Grenzen:**
- Greift nur bei Source-Switches **via Dashboard-UI**.
  Direkter Liquidsoap-Source-Connect ohne Operator-
  Eingriff (z.B. ein DJ verbindet sich direkt zum
  Icecast-Source-Endpoint) löst den Hook nicht aus —
  würde Liquidsoap-/Pypo-Bridge-Erweiterung erfordern.
  Operator-Workflow ist aber typischerweise via
  Dashboard, daher in der Praxis kaum relevant.

**Folge-Iteration v18 (2026-05-23)** — die obige
Grenze ist für den häufigsten Fall (Show ohne
Scheduled Items, Liquidsoap auto-switcht auf
master_dj) inzwischen geschlossen, ebenso die analoge
Lücke für Webstream-als-Show-Inhalt:
- **Webstream als Show-Inhalt** —
  `HistoryService::insertPlayedItem()` schreibt jetzt
  auch für `cc_schedule`-Items mit `stream_id` einen
  synthetischen Block-Eintrag (vorher `early return`).
- **Live-Show ohne Items** —
  `HistoryService::ensureLiveShowLogged()` als
  opportunistischer Side-Effect in
  `ApiController::liveInfoAction(V2)` schreibt idem-
  potent einen Eintrag mit `artist_name = "Live Show"`.
- Übrig bleibt nur: ein DJ verbindet sich direkt zum
  Icecast-Source-Endpoint, ohne dass ein Show-Slot
  existiert UND ohne dass ein Operator den Dashboard-
  Switch betätigt — sehr seltener Praxisfall.

**Hotfix v18.1 (2026-05-23)** — v18 hatte die dritte
cc_schedule-FK-Spalte übersehen.  RastaTime-spezifisch
hat `cc_schedule` neben `file_id` und `stream_id` auch
`linein_id` (Migration 0047, Line-In-Library Phase A).
- **Line-In als Show-Inhalt** —
  `insertPlayedItem()` hat jetzt einen `linein_id`-
  Branch, liest `cc_schedule.linein_id` per Raw-SQL
  (Propel-Klasse kennt die Spalte nicht), looked
  `rastatime_linein.name` für Title/Artist und schreibt
  einen synthetischen Block-Eintrag.  Auch ein
  `Logging::debug` für jeden insertPlayedItem-Aufruf
  und ein `Logging::warn` für unerwartete Schedule-
  Row-Shapes — Diagnose-Trace falls in Zukunft eine
  weitere Variante auftaucht.

### ✅ AutoDj max-show-duration 12 h → 24 h (DONE 2026-05-23 v18)

**Status:** DONE.
Operator-Verdacht (2026-05-23) bestätigt: die ursprüngliche
12 h-Obergrenze aus `AutoDjService::MAX_SHOW_DURATION_SECS`
(Q2 vom 2026-05-21) war für lange Live-Events und Overnight-
Blöcke zu knapp.  Cap auf 24 h gehoben, Kommentare in
AutoDjService.php nachgezogen.  Kein Architektur-Eingriff,
keine Migration nötig — nur ein Konstanten-Bump.

---

## 🛠️ Technical Debt / Refactor-Backlog

### 🟡 JavaScript-Stack-Modernisierung (Hybrid/Vanilla-First — Re-Eval 2026-05-31; Kern ✅ 2026-09-17; Rest: DataTables 2.0 🟡 Defer, Build-Pipeline ❌ VERWORFEN 2026-11-23)

**Verworfen 2026-11-23 (Operator, Backlog-Durchsicht):** die Build-Pipeline.  Sie bräuchte Node auf dem Studio-PC (oder
eingecheckte Bundles), und JavaScript-Änderungen wären nicht mehr nach F5 live.  Nicht erneut vorschlagen;
ein Linter als reines Entwicklungswerkzeug bliebe die einzige Ausnahme (siehe Vorbedingungen unten).

**DataTables 2.0 - Stand 2026-11-23 (🟡 Defer, Operator hat nachgefragt, keine Entscheidung):** im Einsatz
1.13.11, die letzte Version der 1.x-Reihe; laut Hersteller ist 1.x seit dem Erscheinen von 2.0 (Februar 2024)
abgekündigt, Fehlerbehebungen gibt es nur für die neueste Version.  16 Dateien nutzen DataTables, rund 450
Stellen in der alten Schreibweise von 1.x (`fnDraw`, `aoColumns`, `sDom` …), dazu alte Plugins (FixedHeader,
FixedColumns, Buttons).  Risiko heute gering (nur hinter dem Login).  **Empfehlung:** Defer mit Termin
1. Quartal 2027 - zuerst einen Tag Inventur der Stellen (Schätzung festklopfen, bisher 1,5-3 Wochen), dann
Tabelle für Tabelle mit Rückfallschalter wie bei jQuery 3, Library zuletzt.  **Vorbedingungen:** Evaluierung
+ Go; früher, wenn eine Sicherheitslücke in 1.13 bekannt wird oder jQuery 4 ansteht.


**Operator 2026-10-28: Build-Pipeline 🔴 Hold** (nach genauerer Erklärung).  Ist-Stand: kein package.json, kein
Node auf STUDIO, 58 App-Dateien / ~25.500 Zeilen unminifiziert einzeln über `headScript()` (~25 globale + 15-20
seitenspezifische Skripte je Seite), Cache-Buster aus mtime+Größe (JS-Korrektur nach F5 live), 52 Dateien an jQuery,
3 mit moderner Syntax, 11 mit fetch.  Eine Pipeline (Vite/esbuild, Bundles, optional TS/Linter) brächte eine neue
Abhängigkeit auf die Produktionsmaschine oder eingecheckte Bundles, nähme den Live-Vorteil (Build je Änderung), und
die eigentliche Arbeit wäre der Umbau der window-Globalen und Script-Reihenfolge in Module (2-4 Wochen) plus geforkte
DataTables-Plugins als lokale Pakete - für null Operator- und Betriebsnutzen (LAN-intern).  Risiko gering (nur
Frontend, Rückfall per Git).  Der Trigger der Strategie (stark reaktive Komponente) ist nie eingetreten.
**Vorbedingungen für eine Wiederaufnahme:** GitHub-Veröffentlichung beschlossen (fremde Entwickler erwarten
package.json + Linter) - dann zuerst nur Linter/Formatter als Entwicklungswerkzeug ohne Build-Schritt für die
Produktion (~½ Tag), Bundling weiterhin nur per eigenem ADR.  Nicht erneut vorschlagen.

**Status: Kern ABGESCHLOSSEN 2026-09-17** (Bewährungs-Signal des Operators
für jq3 + FC6 nach drei ruhigen Monaten; Abschluss-Block: dataTransfer-Fix
+ 5b + FC1.5-Fork-Entfernung + UI-Politur, Commit-Hashes im CHANGELOG
„Removed"/„Fixed" 2026-09-17).  Verbleibend: DataTables 2.0 (eigene
Entscheidung später) + optionale Build-Pipeline.  Ursprünglicher Status:
In Arbeit — Strategie geklärt (Operator 2026-05-31: **Hybrid,
Vanilla-First**), **Stufe 0 (Quick Wins) gestartet**.  Ersetzt die grobe
Erst-Eval 2026-05-22, deren Bestandsaufnahme an mehreren Stellen falsch war
(s. Korrekturen).
**Re-evaluiert:** 2026-05-31 (verifizierte Inventur des realen Stacks, Agent).
**Operator-Wert:** Security (jQuery-CVE), Wartbarkeit, EOL-Hygiene.
**Relativierung:** Frontend ist Operator-only (authentifiziert, intern, nicht
öffentlich) → das XSS-CVE ist real, aber kein anonymer Angriffsvektor; stärkerer
Treiber ist Wartbarkeit.

**Strategie (Operator-Entscheid 2026-05-31): Hybrid, Vanilla-First.**
- **Default** jeder Ablösung: modernes ES6+ (fetch, querySelector, native
  `<dialog>`/`<audio>`) + moderne Libs als **vendored Bundle** (kein npm/Build —
  genau wie FullCalendar 6 bereits eingebunden ist).  Einbindung wie gehabt über
  Zend `headScript()`.
- **Build-Pipeline** (Vite+Vue+TS) NUR, falls eine Komponente stark
  reaktiv/zustandsbehaftet ist UND in Vanilla unverhältnismäßig viel Boilerplate
  erzeugt → dann erst **eigener ADR + Operator-Go**.  Einziger plausibler
  Kandidat: Podcast-Editor — aber klein genug für Vanilla.

**Verifizierte Bestandsaufnahme (2026-05-31) — es gibt KEINE Build-Pipeline:**
kein package.json / Bundler / TS / Linter / node_modules; alle Libs
hand-vendored `.min.js`, statisch via `headScript()`; `assets.json` ist nur ein
MD5-Cache-Buster.

| Library | Version | Status | Footprint | Schwierigkeit |
|---|---|---|---|---|
| jQuery | 1.8.3 (global) + 1.10.2 (nur Embed-Player) | veraltet, CVE-2020-11023 | 47/53 app-JS + alle Plugins | am härtesten (Substrat) |
| DataTables | 1.9.4 (2012) | veraltet | 28 Sites/12 Dateien, server-side, 2 geforkte Plugins | sehr hart |
| FullCalendar (Schedule) | 1.5.4 (2012) | EOL | 3 Dateien, drag/resize, **zeitzonen-gepatcht** | hart + fragil |
| FullCalendar (Embed) | 6.1.10 (2023) | modern (RASTATIME) | 1 Datei | schon modern |
| qtip2 | nightly 2012 | EOL | 22 Sites/11 Dateien, flach | mittel |
| AngularJS | 1.4.5 | EOL 2022 | **2 JS / 4 Views** (nur Podcast) | eher leicht (isoliert) |
| jPlayer | 2.7.0 (2014) | archiviert | 2 Dateien / 3 Sites + toter Flash-Fallback | leicht (native `<audio>`) |
| Bootstrap (JS) | 2.x (2012) | uralt | global, Modals | mittel |
| plupload | 1.5.4 | alt | 1 Datei (Dropzone koexistiert) | leicht |
| div. (jQuery UI 1.8.24, Underscore 1.5.1, Handlebars, Flot, blockUI, **Tipsy** = 2. Tooltip-Lib, contextMenu, datetimepicker, sprintf, colorpicker) | 2011-2013 | alt | versch. | versch. |
| wavesurfer 4.6.0 (2024), dayjs, FC6, Embed-Widgets | aktuell | modern (RASTATIME) | — | schon modern |

**Korrekturen ggü. Erst-Eval 2026-05-22:**
- jQuery 1.8.3 + 1.10.2 laden **nicht** parallel auf einer Seite (1.10.2 nur im
  Embed-Player, eigene Seite) → „Quick-Win Doppel-Load" war gegenstandslos.
- AngularJS in **4** Views (nicht 7), nur Podcast/Publish.
- **Zwei** FullCalendars (alt 1.5.4 Schedule + neu 6.1.10 Embed), nicht „~1.6".
- Stack viel größer als die 6 Libs (Bootstrap-JS 2.x, jQuery UI, 2 Tooltip-Libs …).
- Fork hat bereits moderne Inseln (Embed-Widgets = Vanilla JS, FC6, wavesurfer 4.6).

**Stufenplan (alles Vanilla-First, risiko-aufsteigend):**
- **Stufe 0 — Quick Wins (🟢 niedrig, ✅ ABGESCHLOSSEN 2026-06-01):**
  - ✅ **0a DONE** (`324ca80`): AngularJS nicht mehr global — nur noch per-page
    (Podcast/Showbuilder laden `angular.min.js` selbst vor `podcast.js`).
  - ✅ **0b DONE** (`38c4525`): Tooltip-Dedupe — Tipsy (2. Tooltip-Lib, nur 1
    Nutzung in `user.js`) global raus, die eine Stelle auf qtip2 migriert
    (qtip2 bleibt, eingebauter `.ui-tooltip-tipsy`-Stil → Optik 1:1).
  - ✅ **0c DONE** (`9792349`): jPlayer→native `<audio>` für die Audio-Preview
    (= jPlayer Teil 1/3, s.u.).
- **✅ jPlayer-Ablösung KOMPLETT (2026-06-01):** alle 3 Nutzer auf natives
  `<audio>` migriert, dann die Lib (2.7.0, 2014) global entfernt:
  - ✅ **Teil 1/3:** Audio-Preview (`9792349`).
  - ✅ **Teil 2/3:** Dashboard-Stream-Player (`b2b11b4`) — inkl.
    `reachableStreamUrl()`-Fix (localhost→`window.location` für Remote-Hörer).
  - ✅ **Teil 3/3:** Radio-Page Podcast-Player (`86a4ef0`), custom Skin behalten
    + nativ angesteuert. Live-Stream-Player (Embed/Muses) bekam denselben
    localhost-Fix (`bd5d9ca`).
  - ✅ **Lib entfernt** (`9fa39e8`): `js/jplayer/*` (13 Dateien), globaler Load,
    totes Header-Div, 7 `assets.json`-Einträge. Verifiziert, kein 500.
- **Player-Follow-ups:**
  - ✅ **Player-Design wie bei LibreTime wiederhergestellt** (`6312961` +
    `69ab09a`, 2026-06-01) — Preview + Dashboard-Stream haben wieder einen
    custom jPlayer/LibreTime-Skin (dunkle Leiste, orange Balken, CSS-Buttons,
    an natives `<audio>` gebunden, ohne jQuery-UI/Bootstrap/Sprite). Radio-Page
    behielt ihr Skin bereits (Teil 3/3).
  - ✅ **Preview für „Scheduled Line-Input" — ehrliche Behandlung DONE
    2026-09-17 (Operator-Go; `c65d0ca`)** — der
    Player kennt Typ 2 jetzt: Zeile „[live input]" (gedimmt), nichts wird
    geladen, Auto-Weiter überspringt sie (vorher kaputter null-Eintrag,
    der die Kette stoppte).  💡 **Echtes Reinhören** in den Eingang wäre
    ein eigenes Feature: ein zweiter, on-demand Vorschau-Feeder auf dem
    MME-Gerät (Shared Mode), der WAV über HTTP an den Browser streamt —
    ~1-2 Tage, Fragen: Gerätekonkurrenz zum Sende-Feeder während einer
    laufenden Line-In-Show, Aufräumen nach dem Schließen des Popups.
- **✅ Stufe 1 — isolierte EOL ABGESCHLOSSEN (2026-06-01):**
  - ✅ **AngularJS 1.4.5 → Vanilla/jQuery KOMPLETT** — die einzigen 3 Controller
    (Publish, Podcast, StationPodcast) / 4 Views auf vanilla migriert, dann die
    Lib + Loads entfernt.  Commits: `6b79128` (Publish-Pilot), `ede7c12`
    (Podcast+Station), `62fbe18` (Lib raus), `b30326e` (My-Podcast ins
    Hauptmenü).  Strategie: Low-Diff (Controller-Bodies fast unverändert, nur
    `$http`→`$.ajax` + Form-Glue + Bootstrap), ~750 Z. DataTables unberührt.
  - ✅ **qtip2 → Floating UI KOMPLETT** — ~31 Tooltips über 14 Dateien auf den
    eigenen `rtTooltip`-Wrapper (Floating UI vendored) migriert, dann qtip2-Lib
    (~3.800 Z.) + Load + assets.json entfernt.  Commits: `f07c53c`
    (Wrapper+Pilot), `4cba934` (Rest, qtip-Kompat-Schicht), `d63394f` (Lib raus).
    (Realer Footprint war ~31/14, nicht die geschätzten 22/11.)
- **Stufe 2 — harte Kerne, EINZELN m. Fallback (🟡, IN ARBEIT):**
  - ✅ **FullCalendar 1.5 → 6 (Schedule) — FC6 ist Default seit 2026-06-01**
    (`8ce8ec1` a1 Shell, `5abaab5` a2 Rich-Rendering, `169106d` b1 Klick-
    Interaktionen, `688e466` b2 Drag/Resize, `81d8c8d` c1 Default-Flip).  FC6
    6.1.10 (vanilla, kein jQuery) ersetzt den geforkten EOL-FC1.5.4.  **Zeitzonen-
    Patch gelöst** (= Hauptrisiko 1 unten): naive Stationszeit-Strings + FC6
    `timeZone:'local'` + natives `now` auf Stationszeit — derselbe Ansatz wie das
    Embed-Widget, kein Lib-Handpatch mehr.  Verifiziert: 3 Views, Stationszeit,
    Status-Icons + Fill-Bar, Grid-Dropdown (1/5/10/15/30/60m), Create + **alle
    Recurrence-Rhythmen** (weekly+Wochentage, every 2/3/4 weeks, monthly day-of-
    month, monthly day-of-week, 5. Donnerstag), ContextMenu, Drag/Resize,
    Sperrlogik.  FC1.5-Fork bleibt als Rollback (`?fc6=0`) + Safety-Net.
    - ✅ **FC1.5-Fork entfernt (DONE 2026-09-17)** — Bewährungs-Signal des
      Operators; Fork, css/fullcalendar.css, ?fc6-Flag, FC1.5-Zweig und die
      fünf toten Callbacks raus (dayClick/windowResize/addQtipsToIcons
      bleiben — FC6 ruft sie).  Ursprünglicher Plan: (`js/fullcalendar/` inkl. Fork-
      Zeitzonen-Patches, `css/fullcalendar.css`, FC1.5-Branch in
      `createFullCalendar()`, toter Code `viewDisplay`/`eventRender`/
      `eventAfterRender`/`dayClick`/`eventDrop`/`eventResize`, ScheduleController-
      Load, assets.json-Einträge, Flag-Logik).  **Vorbedingung:** FC6 hat sich im
      echten Livebetrieb über eine Bewährungsphase stabil gezeigt (Operator gibt
      Signal).  Bis dahin Sofort-Rollback behalten.
    - ✅ **Kalender-Design-Politur DONE (2026-06-01, `be429da`)**: neues
      `css/schedule-fc6.css` (dark "LibreTime"-Theme — graue Tagesleiste, dunkle
      Zellen + Grid-Linien, graue Toolbar-Buttons, Brand-Orange Now-Linie, kein
      gelber Today-Tint, dezente Event-Kanten, Fill-Bar-Fix für Kurz-Events) +
      No-Leading-Zero-Uhrzeiten ("8:00").  Scoped auf `#schedule_calendar` →
      Rollback/Embed unberührt.  Operator-verifiziert.
    - ✅ **ENTFÄLLT (2026-09-17): User-Manual-Screenshots** — das Kalender-
      Kapitel ist reiner Text, es gibt keine Screenshots zu aktualisieren.
      Ursprüngliche Notiz: (Schedule-Kapitel, alle 4 Sprachen)
      auf den FC6-Look aktualisieren — Bedienung unverändert, daher niedrige
      Prio; sinnvoll gebündelt mit der FC1.5-Fork-Entfernung.
  - ✅ **jQuery 1.8 → 3.7 KOMPLETT (5b DONE 2026-09-17)** — Migrate-Netz +
    Legacy-Assets + Flag-Logik entfernt (Details im CHANGELOG „Removed");
    vorher der dataTransfer-Fix in library.js ($.event.props ist in jQuery 3
    weg).  Historie: `?jq3=0` bleibt der Rollback (wie FC6). Resume-Details:
    - **Flag:** `?jq3=1` setzt Session-Cookie `rt_jq3`, `?jq3=0` löscht; Helper
      `PageLayoutInitPlugin::rtUseJquery3()`. Weitere Helfer: `rtJqueryUiThemeCss()`
      (redmond 1.8.8 vs `css/redmond-1.13/`) + `rtDataTablesCore()` (DT 1.9 vs
      `js/datatables-1.13/`).
    - **DONE (committet, operator-verifiziert auf jq3):**
      - `841141a` 26× `.live()`→`.on()` + `$(window).load`→`.on` (safe auf 1.8).
      - `7e673d9` jQuery 3.7.1 + jquery-migrate 3.5.2 + jQuery UI 1.13.3 vendored
        + Flag (PageLayoutInit + IndexController).
      - `9afafc9` `$.browser`-Shim (`js/libs/jquery-browser-shim.js` — blockUI/
        jquery.ui.timepicker.js/contextMenu lasen `$.browser.msie`) + jQuery-UI-
        1.13-redmond-Theme (`css/redmond-1.13/`, CSS+13 Bilder) + Grau-Umfärbung.
      - `d9eba9e` DataTables 1.9→**1.13** Core (1.13 behält Legacy-Hungarian-
        Optionen + Server-Side-`sEcho/aaData` → **Backend + Init unverändert**).
        builder.js `fnStateLoadParams` `abVisCols`-Guard (1.13 änderte State-Format).
      - `abdacd0` Fork-Foundation: ColReorder 1.6.2 + Buttons 2.4.2 (+colVis)
        vendored; Table-Widget lädt sie auf jq3 statt der alten ColVis/colReorder.
      - **Verifiziert läuft auf jq3:** User/Tracktype-Tabellen, Dialoge, Kalender
        (FC6+Add-Show+Overlap), Kontextmenü, Settings/Streams, Showbuilder-Tabs+
        -Timeline.
    - **PENDING (Reihenfolge):**
      1. **DataTables-Fork-Init-Umbau** (der große Brocken):
         - ✅ **library.js (Library-Tabelle) DONE (2026-06-03/04, `f51a3c6` +
           Styling-Commit).** Wurzel-Bug: die 38-Spalten-Tabelle, verschachtelt im
           `<"dataTables_scrolling">`-sDom-Wrapper, bricht den 1.13-Init **still**
           ab (Tabelle wird beim DOM-Build detached, kein Fehler/Alert/Warning).
           Fix: `t` bare im sDom + Scroll-Container **post-init** wrappen; der
           Buttons-`B`-sDom-Buchstabe bricht den Init genauso → colvis
           **programmatisch** nach dem Init (`collectionLayout:'fixed'` = zentriertes
           Panel, da Inline-Collection vom `overflow:hidden` geclippt würde);
           ColReorder via `R`; Flex-Layout für Suche→Toolbar→Tabelle→Footer-
           Reihenfolge; Toolbar-Buttons via `.library_toolbar`-Fallback (das
           jQuery-UI-`.fg-toolbar` gibt's auf DT 1.13 nicht mehr); moderne Buttons/
           ColReorder-CSS via `AirtimeTableView::injectTableCssDependencies()` +
           `body.rt-jq3`-Styling (Suche/Button/Pagination/Checkbox-Dropdown).
         - ✅ **builder.js (Showbuilder rechtes Panel / „Scheduled Shows") DONE
           (2026-06-04, `cb84741`).** Wurzel-Bug: DT 1.13 baut die verschachtelten
           `<"sb-padded"<"H"C>>` / leeren `<"F">`-sDom-Slots nicht (H/F sind
           reservierte sDom-Buchstaben → nur der *innere* Div entsteht), und das
           jQuery-UI-`.fg-toolbar` fehlt → Timerange + Select/Trim/Remove/Jump/
           Cancel/Columns waren weg.  Fix: jq3-conditional sDom mit dem library-
           erprobten flachen `<"H"<"sb_toolbar"C>>`-Muster + Toolbar-Fallback auf
           `.sb_toolbar` + programmatischer Buttons-colvis (Icon-only) + operator-
           getunte Layout-Offsets (28/59/90 px).  Plus: `$menu` von global auf
           lokal gezogen (das `$menu = undefined` am Funktionsende clobberte sonst
           das geteilte Library-`$menu` → Library-Toolbar-Buttons verschwanden).
         - ✅ **colvis-„Columns"-Dropdown unter den Button verankert (beide Panels)
           DONE (2026-06-04, `6a4adad`).** Neuer `js/airtime/common/colvisanchor.js`
           (`$.fn.rtColvisAnchor`, Floating UI: bottom-end + flip + shift +
           autoUpdate, MutationObserver-Teardown).  `collectionLayout:'fixed'`
           zentrierte das Panel mittig (Workaround gegen `overflow:hidden`-Clipping);
           der Anchor setzt es jetzt direkt unter den Button (zentriert bleibt der
           Graceful-Fallback, falls Floating UI fehlt).  Inline-`!important` via
           `setProperty` schlägt das `!important` der Fallback-CSS.  Beide colvis-
           Buttons jetzt Icon-only (gedrängte Toolbar).
         - ✅ **podcast.js / Table-Widget DONE (2026-06-05, `5f3d85d`).** Beide
           Widget-Tabellen (Podcast-Liste `#podcast_table` + Podcast-Episoden)
           laufen über das geteilte `AIRTIME.widgets.Table`; ein Fix im Widget
           (`table.js`) repariert beide: jq3-conditional sDom (bare `t` + Post-
           Init-`.dataTables_scrolling`-Wrap + echter `<"dataTables_footer">`-Div,
           da `F` reserviert), programmatischer Buttons-colvis nach den Toolbar-
           Buttons, Flex-Spalten-Layout (`.rt-jq3-widget`-Marker), und Initial-
           `fnDraw()` auf jq3 (deferLoading=1 wird auf 1.13 honoriert → server-
           side-Liste blieb sonst leer bis zum ersten Sortieren).  **Kein State-
           Strip nötig** (die Podcast-Tabellen nutzen kein `bStateSave` — mein
           früherer Hinweis war eine falsche Extrapolation).  **Plus** Scoping-
           Fix der Right-Panel-CSS: `.sb-content .btn-toolbar .btn-group{top:59px}`
           + `#show_builder .dataTables_scrolling{top:90px}` leakten in die
           Podcast-Tabellen (auch unter `.sb-content`/`#show_builder`) → auf den
           `.sb_toolbar`-Slot eingegrenzt + Widget-Scrolling-Override.
         - ✅ **playouthistory/historytable.js DONE (2026-06-05, `faf249d`).**
           Die 3 Analytics-Tabellen (Log Sheet / File Summary / Show Summary)
           rendern auf jq3.  Mehrere Versions-Gap-Bugs: (a) der Tabellen-Build
           lief im jQuery-UI-`show`-Tab-Event, das UI 1.10+ in `activate`
           umbenannt hat (feuert nicht mehr, auch nicht für den initialen Tab) →
           `activate` + manueller Initial-Build; (b) `dtModern` hing an
           `$.fn.dataTable.Buttons`, aber die Seite lädt nur den DT-Core (kein
           Buttons) → Check via `versionCheck("1.10")`; (c) jq3-sDom (bare `t` +
           `<"dataTables_footer">` + `.history_toolbar`-Slot, Length-Menü in den
           Footer) + Post-Init-Wrap; (d) Show-Summary-Accordion:
           `accordion("destroy")` vor Init wirft auf UI 1.13 → Guard auf
           `.ui-accordion`.
         - ✅ **showlistenerstat.js + Flot-Grafik DONE (2026-06-05, `9deac05`).**
           **Show Listener Stats** (Tabelle): jq3-sDom (bare `t`, `T`/TableTools
           raus, `<"dataTables_footer">`-Wrapper), Post-Init-Wrap, `dtModern` via
           `versionCheck` (Seite lädt kein Buttons); plus `.blur(validateTimeRange())`
           → `.blur(validateTimeRange)` (das `()` band den Rückgabe-Wert als
           Handler → jQuery-3-`apply`-Fehler).  **Listener Stats** (Grafik):
           Flot 0.7 (jQuery-3-inkompatibel) → **Flot 0.8.3** vendored (+ neues
           `jquery.flot.time.js` für `mode:"time"`).  Beide rendern auf jq3
           (DataTable + Flot-Canvas verifiziert); sind nur leer, weil aktuell
           keine Listener-Stats vorliegen (→ separates 🔴-Item oben).
         - ✅ **Übrige Seiten-Verifikation (Schritt 4) DONE (2026-06-05).** Sweep
           über die restlichen Seiten auf jq3 (Drag-Reorder, Slider, Autocomplete,
           Template-Reorder, Prefs, Users, Smartblock-Generate, Radio-Seite) sauber.
           Einziger Fund: **Datei-Upload 500** — als vorbestehender Backend-/PHP-8-
           Bug entlarvt (REST-CSRF-Feldname `csrf` vs gelesenes `csrf_token`; bei
           multipart zusätzlich `null['csrf_token']`-Crash auf PHP 8), **nicht**
           jq3-verursacht (Legacy identisch).  Fix `1f66224` (ACL-Plugin akzeptiert
           `csrf`|`csrf_token` + Null-Guard für nicht-JSON-Bodies), verifiziert auf
           `?jq3=1` **und** `?jq3=0`.
      2. ✅ **Advanced/Per-Column-Library-Filter DONE (2026-06-04, `62923e3`).**
         Der geforkte 2012er `columnFilter` (nur DT-1.9-API) war auf jq3
         übersprungen → Panel da, Felder tot.  Neuer `wireModernColumnFilter()`
         befüllt die vorhandenen `#advanced_search`-Slots + verdrahtet `fnFilter`
         (Text→ILIKE, numerisch/Länge/Datum→`from~to`-Range, Track-Typ→exakt),
         Spalten-Index reorder-fest per Datenname, 350 ms Per-Spalten-Debounce.
         **Backend byte-genau unverändert** (DT 1.13 sendet im Legacy-Kompat-Modus
         weiter `sSearch_{N}`/`mDataProp_{N}`, `fnServerData` sendet `advSearch`).
         Legacy behält das Plugin.  *(Operator-Wunsch 2026-06-04.)*
         **Plus Regressions-Fix (gleicher Commit):** `fnStateSaveParams` strippte
         die Suche per DT-1.9-Namen (`oSearch`/`aoSearchCols`), damit sie nicht
         über Seitenwechsel persistiert — DT 1.13 hat die State-Felder umbenannt
         (`search` + `columns[].search`), der Strip lief ins Leere → Suche leakte
         in den gespeicherten State (Tabelle kam gefiltert zurück, Panel leer +
         zu).  Jetzt auch die 1.13-Form gestrippt, beim Speichern **und** Laden;
         Library **+** rechtes Showbuilder-Panel (`builder.js`, gleicher Bug).
      3. ✅ **Buttons/ColReorder-CSS — OBSOLET (2026-09-17):** Buttons lädt
         nur auf Library, Showbuilder und Podcasts, und alle drei wurden im
         Juni gestylt; die übrigen Tabellen-Seiten laden die Extension gar
         nicht — es gibt nichts mehr anzugleichen.
      4. ✅ **Kosmetik-Politur DONE 2026-09-17** (Commit im CHANGELOG „Fixed"):
         Schließen-✕ für alle Dialoge (1.13 ließ den Knopf als nacktes
         <button> ohne Icon zurück), Datepicker dunkel (letzter Blau-Rest),
         `.ui-widget-content`-Rand entblaut.  Nicht reproduzierbar, geparkt
         bis zu einem Operator-Zeigefinger: „Scheduled-Tracks-Dialog zu
         hoch" + „Add/Edit-Show zu hell" (Notizen von vor dem dunklen
         Dialog-Theme vom 31.08.).  Ursprüngliche Liste: Scheduled-
         Tracks-Dialog sitzt zu weit oben; View-Dialog-Schließen-Icon unsichtbar;
         Add/Edit-Show-Hintergrund zu hell; restliche blaue Reste (Borders/
         Datepicker-Tage/Icons).
      5. **Flag→Default flippen + Migrate-Netz entfernen** (gestaffelt):
         - ✅ **5a Default-Flip DONE (2026-06-05, `87c1d35` + CHANGELOG `9514981`).**
           `rtUseJquery3()` Default `false → true` → ohne Flag/Cookie laden jetzt
           jQuery 3.7.1 + migrate + UI 1.13.3 + DataTables 1.13 (App-Layout +
           Radio-Page; `rtDataTablesCore()` hängt am selben Flag → 1.13 im
           Gleichschritt).  Rollback: `?jq3=0` (Cookie, per Session) + Commit-Revert
           (global).  jquery-migrate bleibt als Netz.  Live-verifiziert per curl
           (Default→jquery-3.7.1 HTTP 200, `?jq3=0`→jquery-1.8.3).
         - 🟡 **5b DEFER — Migrate-Netz + Legacy-Assets entfernen.** Zu entfernen:
           jquery-migrate 3.5.2 + die Legacy-Assets (jQuery 1.8.3, jQuery UI 1.8.x +
           redmond-1.8, DataTables 1.9, `$.browser`-Shim) + die `?jq3`-Flag-Logik
           (`rtUseJquery3`/`rtJqueryUiThemeCss`/`rtDataTablesCore` + alle
           Conditional-Loads in PageLayoutInitPlugin/IndexController) + die
           zugehörigen `assets.json`-Einträge.
           **Vorbedingungen (beide nötig):**
           1. Der jq3-Default hat sich über eine Bewährungsphase im Livebetrieb
              stabil gezeigt (Operator gibt Signal — testet ab 2026-06-05 einige
              Tage).
           2. Die `JQMIGRATE`-Konsolen-Warnungen sind seitenübergreifend sauber —
              sonst entfernt man Shims, auf die noch Code baut (vgl. Hauptrisiko 2:
              `method` vs `type` kann AJAX still auf GET kippen).  Prüfung:
              `jQuery.migrateWarnings` pro Seite.
           Bis dahin Legacy + Migrate als Sofort-Rollback behalten.  Abschluss:
           CHANGELOG-Eintrag (ARCHITECTURE.md existiert nicht → CHANGELOG ist die
           Quelle, wie bei FC6).
  - 🟡 **DataTables 1.13 → 2.0** (eigener späterer Schritt nach jQuery 3):
    server-side-Format (sEcho/aaData → draw/data) + Init auf neue API umstellen.
    Modernitäts-Wette, nicht jQuery-3-blockierend.  **Evaluiert 2026-09-17:
    Defer** — DT 2 kappt die 1.9-Kompatibilität, auf der der gesamte Bestand
    fährt (Hungarian-Init inkl. der Juni-sDom-Kniffe von Library/Builder,
    Legacy-Server-Protokoll in Datatables.php + 4 weiteren PHP-Stellen);
    ~11 JS-Init-Stellen + 5 PHP-Dateien, Buttons 3/ColReorder 2, kein
    DT2-Pendant für die 2012er FixedColumns/FixedHeader-Forks, State-Format
    wandert erneut.  ~1,5-3 Wochen für null sichtbaren Betriebsnutzen;
    konkurriert strategisch mit der Grundsatzfrage Legacy-Frontend.
    **Wiedervorlage-Trigger:** (a) Sicherheitslücke/EOL der 1.x-Linie, die
    uns trifft; (b) konkretes DT2-only-Bedürfnis (Barrierefreiheit,
    Extension); (c) Entscheidung „Legacy-Frontend bleibt auf Jahre".
    Bis dahin 1.13 vendored + gepinnt.
- **(Optional) Build-Pipeline:** 🔴 Hold (Operator 2026-10-28, s. Kopf des Items); vorher: nur bei Trigger
  (s. Strategie), eigener ADR.

**Hauptrisiken (Stufe 2 absichern):**
1. ✅ **FullCalendar-Zeitzonen-Patch — GELÖST (2026-06-01)** — war: Schedule-Grid
   lief auf Server- statt Browser-Zeit via hand-gepatchter 2012-Lib
   (`fullcalendar/AIRTIME_DEV_README`), fragilste Kopplung.  Die FC6-Migration
   ersetzt den Handpatch durch naive Stationszeit-Strings + FC6
   `timeZone:'local'` + natives `now` auf Stationszeit (wie das Embed-Widget).
   Der Fork bleibt nur noch als Rollback bis zur Entfernung.
2. **jQuery-1.8-Semantik-Falle** — `soundcardsetting.js:228` dokumentiert
   `method` vs `type` (1.9+); ein jQuery-Bump kann AJAX **still** auf GET
   umstellen („200 OK, speichert aber nicht").
3. **Lokal geforkte** Plugins (DataTables columnFilter/ColVis, serverbrowser,
   tipsy, contextmenu) — Patches bei Lib-Update von Hand neu anwenden.

**Aufwand:** Stufe 0 ~1 Woche · Stufe 1 ~3-4 Wochen · Stufe 2 ~4-6 Wochen.
Voll ~8-12 Wochen, über Monate verteilt.
**Vorbedingung:** ruhige Phase (kein paralleler Feature-Rollout) — HW-Wartezeit
passt für Stufe 0/1.
**Risiko Live-Betrieb:** Stufe 0/1 niedrig (isoliert/additiv); Stufe 2 mittel
(Legacy parallel als Fallback halten, Live-Verifikation pro Seite).

---

## 🤔 Strategische Entscheidungen (vor Implementation klären)

### 🔴 Payware / Feature-Gating (Tier-System)

**Status:** Hold — juristisch + strategisch vorklären.  **Bestätigt Operator 2026-10-28** nach genauerer Erklärung.
**Stand 2026-10-28:** AGPL-3.0 (LICENSE im Repo, Code überwiegend von LibreTime-Autoren) - Gates sind für jeden
sichtbar und legal entfernbar, Relizenzierung des verwobenen Kerns nicht möglich; direkte Spannung mit dem
GitHub-Thema (Payware nur als getrennte, nicht veröffentlichte Erweiterung neben dem offenen Kern denkbar); ein
einziger Betreiber, keine zweite Installation - Tiers, Grandfathering, Konkurrenzanalyse setzen Kunden voraus, die
es nicht gibt.  Technische Präzedenzen, falls je nötig: Rollen-System (vier Rollen, Zend ACL, Menü- + Aktions-Ebene)
und der Stereo-Tool-Lizenzschlüssel (Settings-Feld steuert ein Feature); ein Tier wäre eine fünfte Dimension neben
den Rollen (signierter Schlüssel in cc_pref, Prüfung im Acl_plugin, Feature-Katalog, Spiegelung in der API).  Risiko
live: Gate-Fehler sperrt den Operator aus Sendefunktionen (Line-Inputs, Restart Services) aus.
**Zusätzliche Vorbedingungen (vor den vier unten):** (0a) juristische Auskunft zur AGPL-Verträglichkeit, (0b)
Entscheidung GitHub-Veröffentlichung ja/nein.  Realistische Alternative bleibt Donation / bezahlter Support statt
bezahlter Funktionen.  Nicht erneut vorschlagen.
**Evaluiert:** 2026-05-22.
**Geschäftlicher Wert:** Hoch (Monetarisierung).
**Technischer Aufwand:** ~3250 LoC, 6-10 Wochen.

**Kandidaten-Features für Gating** (Operator-Wunschliste):
Line-Inputs, Analytics, Auto-DJ, ausgewählte Widgets, Show Templates,
Local Machine, Restart Services, Podcast Auto-Expiry, etc.
Sowohl Menü-Ebene als auch Einzelfeld-Ebene gewünscht.

**Vorbedingungen (kein Code vor diesen Klärungen):**
1. **License-Modell juristisch klären** — RASTATIME ist Fork von LibreTime (AGPL). Paid-Tier auf AGPL-Fork ist tricky: Source bleibt offen, jemand könnte Gates entfernen und re-distribuieren. Dual-Licensing oder eigene Re-Lizenzierung wäre nötig.
2. **Pricing-Tiers definieren** — welche Features in welchem Tier (Marketing-Entscheidung)
3. **Kommunikations-Strategie** für bestehende Operator (Grace-Period? Grandfathering?)
4. **Konkurrenzanalyse** — Airtime Pro, RadioDJ, BroadcastBuddy

**Alternative**: Donation-Modell (wie OBS Studio) — gleiche Open-Source-Reputation, deutlich weniger juristischer Aufwand, keine Gates im Code.

**Empfehlung:** Erst die vier Vorbedingungen klären, dann technisch entscheiden ob Payware oder Donation.

---

## 💡 Future Feature Ideas (nicht evaluiert, nur notiert)

### 💡 Show-Werte je Jahr bzw. je Episode (notiert 2026-12-02)

Category, Own production und Hosts involved gehören heute zur Sendung (`cc_show`,
`cc_show_archiving`, `cc_show_person`); die Berichte lesen immer den aktuellen Wert, eine Änderung
wirkt also auch auf frühere Jahre (§23.143).  Soll ein Bericht für ein abgeschlossenes Jahr stabil
bleiben, bräuchte es Werte je Jahr oder je Episode (Schnappschuss beim Senden oder beim
Jahresabschluss).  Größeres Datenmodell; bei der Evaluierung 2026-12-02 ausdrücklich nicht empfohlen.

### ✅ Bibliotheks-Knopf „Tags und Cover aus Datei neu einlesen" (notiert 2026-10-08) — als „Re-read Tags" gebaut 2026-10-21 (`08a4b9f`, §23.69)

**Stand 2026-10-23 (Aufräum-Durchgang):** Knopf liest die Tag-Spalten und Dateiwerte (md5, Größe, Bitrate) neu; das eingebettete Cover wird dabei **nicht** neu gelesen (nicht gewünscht gewesen; bei Bedarf eigener Punkt).

**Status:** 💡 Idee aus der Evaluierung „Metadaten/Covers" 2026-10-08.
Operator-Entscheidung: Massenbearbeitung der Metadaten in RASTATIME (gebaut),
Cover-Suche im Netz **nicht** einbauen — dafür ein externes Werkzeug (Mp3tag:
Cover aus Discogs/MusicBrainz mit Vorschau, Einbetten, Massen-Tagging) vor dem
Import.  Für schon importierte Dateien fehlt ein Baustein: ein Knopf in der
Werkzeugleiste, der für die Auswahl die Import-Analyse wiederholt (Tags und
eingebettetes Cover neu aus der Datei lesen, `cc_files` nachziehen).  ~2 h über
die bestehende Analyzer-Pipeline.  Vorsicht: Mp3tag schreibt die Datei neu,
Titel auf Sendung nicht anfassen.  Bestand 2026-10-08: 47 von 60 Musiktiteln
ohne Cover.  Vorbedingung: Operator-Go.

### ❌ „Play Count" auch für Webstreams und Line-Ins (notiert 2026-10-07, verworfen)

**Status:** ❌ **Verworfen durch den Operator 2026-10-07** (Nutzen zu gering für eine Migration).  Ursprüngliche Notiz: Operator-Frage vom 2026-10-07.  Die Bibliotheksspalte
„Play Count" zählt Dateien über `cc_playout_history.file_id`.  Webstream-
und Line-In-Einsätze stehen ebenfalls im Protokoll (`file_id` NULL, erkennbar
nur an `artist_name`/`track_title` in den Metadaten: Webstream-Name bzw.
Quellen-Label) — ein Umbenennen des Webstreams oder zwei Line-Ins mit
gleichem Gerätenamen machen eine Zählung per Name unzuverlässig.  Sauber:
Migration 0065 mit `stream_id`/`linein_id` in `cc_playout_history`,
`HistoryService::insertPlayedItem/insertWebstreamMetadata/insertLineInLog`
setzen sie, einmaliges Nachfüllen alter Zeilen per Namensabgleich, dann
derselbe gruppierte Join je Zweig der Bibliotheksabfrage.  ~1,5 h; Migration
braucht frisches Backup + ruhiges Fenster.  Vorbedingung: Operator-Go.

### ✅ Smart Block „Dauer in Zeit" als Sendezeit statt Titelsumme (notiert 2026-10-06)

**Status:** ✅ **DONE 2026-10-06** (Operator-Go gleichen Abends): Minuten-/
Stunden-Blöcke werden über `Scheduler::pickDynamicBlock()` gegen die
ausgelegte Länge gewählt (Budget = Limit); Probe: StationIDs bei 12:00,0 /
24:06,9 / 36:18,8, Ende −0,02 s.  Ursprünglicher Text: Seit 2026-10-06 (Architektur §23.54)
ist die Restzeit ausgelegt und „verbleibende Zeit"-Blöcke füllen bis auf
etwa eine Sekunde.  Ein Block mit *Dauer in Zeit* (z. B. 12 min) zählt
weiterhin die Summe seiner Titel: vier Musiktitel laufen durch 3 × 3 s
Überlappung etwa 9 s kürzer; in der Standardstunde (3 × 12 min + StationIDs)
rutschen die StationIDs damit um 9/18/27 s nach vorn, das Sendungsende
stimmt trotzdem (der letzte Block fängt es auf).  Falls die StationIDs auf
die Minute sitzen sollen: Auswahl wie `Scheduler::pickRemainingBlock()`
gegen die ausgelegte Länge (Budget = Limit), ~20 Zeilen in
`pickDynamicBlock()`.  Vorbedingung: Operator-Wunsch — ändert das sichtbare
Verhalten aller Dauer-Blöcke (und ihrer Längenanzeige in Playlists).

### 🟡 Line-In-Eingangsverstärkung live nachregeln (notiert 2026-10-02) - Defer (Operator 2026-10-28)
**Operator 2026-10-28:** bleibt im Backlog, kein Go.


**Status:** 💡 Idee, nicht evaluiert.  Entstanden mit der
Line-In-Eingangsverstärkung (2026-10-02, Option A: `amplify` in Liquidsoap,
`var.set linein.gain`; siehe CHANGELOG / Architektur).
**Heute:** Eine Änderung im Line-In-Dialog wirkt ab dem nächsten Slot, der
nach dem nächsten Sendeplan-Einlesen (120 s) beginnt; ein laufender Line-In
behält seinen Wert bis zum Slot-Ende.
**Skizze:** Regler bzw. +/−-Knöpfe (Dashboard oder Line-In-Dialog), die den
Gain eines gerade laufenden Line-Ins sofort setzen — technisch nur ein
`var.set linein.gain` über PLAYOUT; Option A erlaubt das ohne Umbau.
Optional die Übernahme des Werts in `rastatime_linein.input_gain_db`.
**Vorbedingungen:** Bedarf aus dem Betrieb; Weg UI → PLAYOUT festlegen
(HTTP-Endpunkt wie `/source-event`, Liquidsoap-Telnet nie direkt aus dem
UI); Berechtigung (nur Admin oder auch Program Manager?).

### ✅ Show-Grenzen mit eigener Crossfade-Dauer (Operator-Wunsch 2026-09-10) — GEBAUT 2026-09-27

**Status:** ✅ Umgesetzt 2026-09-27 (Operator-Go; Antworten auf die vier
offenen Fragen: (1) alte Sendung blendet aus, neuer Titel sofort voll; (2)
innerhalb der Sendung ein echter Crossfade, 8-s-Regel entfällt — Ersatz ist
das Titel-Attribut „No Fade during Crossover" (Überlapp bleibt, der markierte Titel blendet nicht); (3) ja, der Show-Wert steuert
auch Line-In/Webstream-Wechsel, gleicher Stream in beiden Sendungen bleibt
nahtlos; (4) Startwert 1 s).  Abweichung von der Skizze: nicht
`liq_cross_duration`/`liq_fade_out` je Titel — in Liquidsoap 2.4 setzt der
Override am NEUEN Titel dessen Kopf-Puffer, nicht den Schwanz des alten
(Bench 2026-09-27) —, sondern eine eigene Übergangsfunktion mit
`rt_cross`-Variable und fester Pufferlänge; Titel werden vorab in die Queue
gelegt (Queue-Ahead).  Details CHANGELOG 27.09.  Ursprüngliche Skizze
darunter zur Historie.

**Ursprünglicher Status (2026-09-10):** 💡 Idee, evaluiert 2026-09-10,
Operator: „kein Go, merken wir uns für später".  Ersetzt als Richtung die
Per-Track-Idee (kurze Titel ohne Fade) aus dem Mai.
**Wunsch:** Der heutige Crossfade (Überlapp aus Settings → General „Default
Crossfade Duration", derzeit 1,0 s, keine Ein-/Ausblendung) funktioniert gut,
gilt aber für alle Übergänge.  An Show-Grenzen (Show-Start/-Ende) sollen
andere Werte gelten als innerhalb einer Show; einstellbar ebenfalls unter
Settings → General.
**Skizze (Evaluierung 2026-09-10):**
- Neues Feld „Show Crossfade Duration" neben dem bestehenden; `cc_pref`-
  Schlüssel, kein Schema-Umbau.
- Scheduler kennt die Show-Instanz je Titel (`FileEvent.instance_id` aus
  `schedule.instance`); beim Push bekommt der letzte Titel einer Show die
  Metadaten `liq_cross_duration` + `liq_fade_out` mit dem Show-Wert, alle
  übrigen den Standardwert (Liquidsoaps `cross` liest beide Schlüssel pro
  Titel; `liq_fade_in` optional für den ersten Titel der Folgeshow).
- Werte je Refresh-Zyklus aus `cc_pref` lesen → Änderungen wirken ab dem
  nächsten Titel ohne Neustart; nur der Gate-Fade für Line-In/Webstream
  bleibt im gerenderten Skript (Neustart der Audio-Kette wie heute).
- Show-Ende in Stille / Show-Start aus Stille bleiben harte Schnitte
  (kein Partner-Titel), separat lösbar (`fade.skip`).
**Aufwand:** ~5–6 h inkl. Replikat-Nachweis, Tests, Handbuch ×4.
**Vor einem Go zu klären:** (1) Form des Show-Übergangs: alte Show blendet
über N s aus und der neue Titel startet sofort voll (Vorschlag, weil Shows
oft mit Jingle/ID beginnen) oder echtes Crossfade mit Einblenden; (2) bleibt
es innerhalb der Show beim heutigen Überlapp ohne Fades, und entfällt die
30-s-Regel für kurze Titel; (3) steuert der Show-Wert auch den Gate-Fade
bei Line-In/Webstream-Showwechseln; (4) Startwert des neuen Feldes (1,0 s
= heutiger Standard).

### ✅ Mid-Show Song Requests (echtes Just-in-time) — GO 2026-06-16, Kern geliefert 2026-06-16

**Status:** 🟢 Go (Operator 2026-06-16).  Variante **(a) inkrementell entlang
der Dramaturgie** gewählt.
**Evaluiert:** 2026-06-16.
**Operator-Wert:** Hoch — der Hörer hört seinen Wunsch in DERSELBEN Show
statt erst in der nächsten.

Aktuell füllt sich eine Request-Show **einmal** ~8 Min vor Start (Option
C-onepass, Dead-Air-sicher).  Ein Request *nach* der Befüllung landet erst
in der nächsten Show.

**Gewähltes Design (Variante a):** den Ein-Pass-Fill (`AutoPlaylistManager::
_fillRequestShowByPositions`) auf **inkrementelles Cursor-Fill** umstellen —
pro Poll nur die nächste(n) Dramaturgie-Position(en) bis `now + kleiner
Vorlauf` auflösen, mit den dann **frischen** Requests.  Braucht einen
**persistenten Positions-Cursor pro Instanz** (kleine additive Spalte
`cc_show_instances.autoplaylist_cursor`, Migration 0057 — sonst füllt der
nächste Poll die Dramaturgie doppelt).  Reuse `addAutoloadItemToShow` +
`_consumeScheduledRequests`.  **Kein Playout-Eingriff** — pypo nimmt
Mid-Show-`cc_schedule`-Änderungen auf (deque-replace bei `PushSchedule`,
Push zur Startzeit); `fillRequestShows` erfasst bereits laufende Instanzen.

**Aufwand:** ~150–300 Z. PHP + Migration 0057 + Doku-Umschrift (SONG_REQUESTS
§5/FAQ "late requests" dreht sich um, 4 Sprachen).  ~1–2 Tage.
**Risiko Live-Betrieb:** Niedrig (Frontend, kein Playout-Eingriff).

### ✅ Traffic Alerts (kurzfristige MP3, max. 10 min bis Ausstrahlung) — T1+T2 geliefert 2026-06-16, T4 Doku `b0a117c` 2026-06-16; Deadline-Skip bleibt 🟡

**Status:** 🟢 Kern geliefert 2026-06-16 — T1 Settings-Picker (`96b5f30`) +
T2 inkrementeller Fill (`e0c7873`).  **Design-Pivot** gegenüber der
ursprünglichen Go-Entscheidung (siehe unten).  🟡 **Deadline-Skip deferred**
(Operator wählte 2026-06-16 Dramaturgie-Dichte statt aktivem Skip).
✅ **T4 Doku** geliefert 2026-06-16 (`b0a117c`: Manual-Kapitel 4 Sprachen + i18n +
CHANGELOG + ARCHITECTURE).
**Operator-Wert:** Hoch — hartes Betriebs-Requirement mit klarer 10-min-SLA.

Kurzfristig eintreffende Traffic-MP3s müssen binnen max. 10 min laufen.

**GELIEFERTES Design (Pivot — inkrementeller Fill statt Insert+Shift):** Ein in
Settings definierter **Traffic-Alert-Smart-Block** (Single-Select-Dropdown,
cc_pref `traffic_alert_block_id`).  Eine Show, die diesen Block in ihrer
Autoload-Dramaturgie trägt, wird **inkrementell gefüllt — exakt wie eine
Request-Show** (Reuse der Mid-Show-R1-Engine): jede Traffic-Position wird erst
kurz vor ihrem Slot aufgelöst und zieht dann den neuesten, noch nicht
eingeplanten Alert (FIFO nach `utime`, kein Random-Fallback, keine
Doppel-Ausstrahlung).  Weil künftige Items noch gar nicht aufgelöst sind,
**entfällt das Insert-after-current + Folge-Item-Schieben komplett** —
Operator-Vereinfachung 2026-06-16.  pypo spielt über die normale
`scheduled`-Queue, kein Liquidsoap-Template-Eingriff, erscheint in
History/Kalender.

**SLA-Methode (Operator-Entscheidung B, 2026-06-16):** Die 10-min-Frist wird
über **Dramaturgie-Dichte** gehalten — der Operator platziert Traffic-Slots eng
genug (≤ SLA) und hält Tracks direkt vor einem Slot kurz.  Kein aktiver
Deadline-Skip.

**🟡 Deferred — Deadline-Skip (Vorbedingung zum Wiederaufgreifen):** Falls der
Live-Betrieb zeigt, dass Dramaturgie-Dichte allein die SLA nicht hält (z. B. ein
überlanger laufender Track schiebt einen Alert-Slot über `Import+10min`), dann
schmaler Skip (Option A): wenn das **nächste** eingeplante Item ein Traffic-Alert
ist und seine Frist zu reißen droht, `source.skip` auf den laufenden Track über
die bestehende Liquidsoap-Telnet-Verbindung.  Erkennung des Alert-Items via
`file_id ∈ Traffic-Block-Pool` (kein Schema) oder Marker-Spalte auf
`cc_schedule` (Migration 0058).  ~80–150 Z.  Erst bauen, wenn die Vorbedingung
im Betrieb eintritt.
**Nachgeprüft 2026-11-15 (Operator: so belassen, 🟡 bleibt):** Traffic Alerts sind in Produktion
**aus** (`traffic_alert_block_id` = 0), die Vorbedingung kann also gar nicht eintreten.  Die
Juni-Schätzung ist überholt: der Playout ist zeilen- und zeitbasiert (Übergabe an Liquidsoap erst
kurz vor dem Zeilenstart, seit 11/2026 Schnitt/Hold an Sendungsgrenzen §23.92-23.96, Puffer-Track
§23.107) - ein nackter `source.skip` zöge die Meldung nicht vor, sondern hinterließe vermutlich
Stille bis zur nächsten Zeile.  Ein echter Skip hieße: laufende Zeile mit Fade kürzen, Meldung und
alle Folgezeilen vorziehen, Loch am Sendungsende füllen = das im Juni gestrichene Einfügen mit
Nachrücken, Eingriff in den Live-Playout.  Leichtere Alternative ohne Playout-Eingriff: die
inkrementelle Befüllung wählt vor einem Traffic-Slot nur Titel, die die Frist halten, plus Warnung,
wenn zwei Slots weiter als die Frist auseinanderliegen.
**Vorbedingungen zum Wiederaufgreifen:** (1) Operator will Traffic Alerts einsetzen (z. B. Partner
liefert Meldungen), (2) dann Sieben-Punkte-Evaluierung inkl. Risiko, leichte Alternative zuerst.
**Befund 2026-11-15 (für die Evaluierung):** Die inkrementelle Befüllung legt eine Position bis zu
5 min vor ihrer Sendezeit fest (`_REQUEST_FILL_AHEAD_SECONDS` 300, Poll 120 s).  Eine Meldung, die in
diesem Fenster eintrifft, geht an den übernächsten Slot: schlimmster Fall = Slot-Abstand + 5 min.
Für 10 min Frist dürfen zwei Traffic-Slots also höchstens ~5 min auseinanderliegen (typisch ~7 min);
Manual TRAFFIC_ALERTS §4-§8 x4 korrigiert 2026-11-15 (vorher „nicht weiter als Ihre Frist auseinander“).  Manuell
heute: Smart-Block-Kriterium *Length is less than* `00:04:00` (Format hh:mm:ss, volle Dateilänge) für
die Positionen zwischen zwei Slots.  Bei der Evaluierung: kürzerer Vorlauf nur für Traffic-Slots prüfen.

**Verworfen:** Weg B (Liquidsoap interrupting queue, AzuraCast-Stil) — Playout-
Eingriff + Drift mit pypos zeitbasiertem Modell + nicht in History.  Nur falls
"immer sofort, mitten im Track abbrechen" zwingend würde.

**Wie andere das machen:** AzuraCast = interrupting `request.queue` +
Fallback-Priorität (`track_sensitive`); klassische Automation (Zetta/Rivendell/
mAirList/RadioDJ) = Cart-Wall/Insert-Next oder feste Uhrzeit-Slots + Netz-Trigger.

**Gemeinsame Basis (Operator-Wunsch 4) — eingelöst:** Mid-Show Requests und
Traffic Alerts teilen sich EINE inkrementelle Fill-Engine
(`_fillRequestShowByPositions`); der Unterschied ist nur die Slot-Auflösung
(Request-Draw + Random-Fallback vs. `_appendTrafficAlert` FIFO ohne Fallback).

### ❌ 7-Tage-Catchup Frontend - VERWORFEN 2026-11-23 (Operator)

**Verworfen 2026-11-23 (Operator, Backlog-Durchsicht):** überschneidet sich mit der Archivierung (CBA) und dem Podcast-Feed aus
Sendungsaufnahmen; ein eigener Nachhör-Player wird nicht gebaut.

Web-Player der auf Record-per-Hour-Chunks zugreift. HTTP-Range-
Streaming, einfacher Index, Sprung zu Show-Starts via
Cue-Marker-Sidecars. Folge-Projekt nach Record-per-Hour.

### Outbound Podcast Generator

RSS-Feed-Generator der aus Record-per-Show-Files automatisch einen
Podcast-Feed erzeugt. Erwähnt in `docs/operator/UPGRADE.md` Backlog
und im Manual als "noch nicht implementiert". Komplementär zum
Catchup.

### ❌ Per-Weekday Autoplaylist - VERWORFEN 2026-11-23 (Operator)

**Verworfen 2026-11-23 (Operator, Backlog-Durchsicht):** abgedeckt durch die Autoloading-Playlist je Sendung und je Episode
(§23.85): eine Sendung am Samstagabend und eine am Sonntagmorgen haben je ihre eigene Playlist.

"Rock am Samstagabend, Jazz am Sonntagmorgen". Erwähnt in
ARCHITECTURE §23.20 (Auto DJ) als Out-of-Scope. Aktuell ist
`auto_dj_playlist_id` global.

### ❌ Daypart-aware Auto DJ - VERWORFEN 2026-11-23 (Operator)

**Verworfen 2026-11-23 (Operator, Backlog-Durchsicht):** geht in Idee 3 (Tageskurve) des folgenden Eintrags „Musikplanung nach
Energy und Brightness“ auf; kein eigener Eintrag mehr.

Verschiedene Auto-DJ-Playlists für verschiedene Tageszeiten.
Workaround heute: einzelner Smart Block mit
Time-of-Day-Tags + wöchentlicher Filter-Anpassung.
Seit 2026-11-23 weitergedacht als Idee 3 im folgenden Eintrag: eine
Tageskurve aus Energy- und Brightness-Bereichen statt getrennter Playlists.

### 💡 Musikplanung nach Energy und Brightness (Operator-Frage 2026-11-23) - drei Ideen, nicht evaluiert

**Status:** 💡 notiert 2026-11-23 auf Operator-Wunsch; keine Evaluierung, kein Go.
**Vorbedingungen:** je Idee die Evaluierung (sechs Punkte + Risiko) und ein
Go; vorher ein bis zwei Wochen mit der Variante ohne Code hören (unten).

**Anlass:** die Musik-Playlists sind heute nur nach Genre sortiert; der
Operator will mit den Messwerten Energy und Brightness (§23.115) arbeiten.

**Befund aus dem Bestand (2026-11-23, 24.508 gemessene Titel, nur gelesen):**
- Genre sagt wenig über Energy: innerhalb der großen Genres streut Energy um
  2,2 bis 3,0 Stufen (Mittelwerte Indie 4,3, Rock 5,1, Pop 5,1, World 5,9,
  Electronic 6,7, RnB 7,9).
- Energy und Brightness hängen zusammen (Korrelation 0,60).  Bänder 1-3 /
  4-6 / 7-10: ruhig + dunkel 4.862 Titel, energisch + hell 6.236, dagegen
  ruhig + hell 767 und energisch + dunkel 871.  Brightness taugt als
  Klangfarbe innerhalb eines Energy-Bands, nicht als gleichwertige zweite
  Achse.
- Tempo ist unabhängig von Energy (Korrelation -0,06): BPM ist die zweite
  Achse für Abwechslung.

**Ohne Code heute möglich:** drei Energy-Bänder als Smart-Block-Kriterium
(1-3 rund 7.400 Titel, 4-6 rund 7.400, 7-10 rund 9.700), Genre nur als
Zusatzfilter; Tageskurve über Sendungen mit Autoloading-Playlist (der Auto DJ
kennt nur eine Playlist); Welle in der Stunde als Playlist aus Smart Blocks
mit Limit „1 items“ in wechselnden Energy-Bereichen und „Repeat until full“.
Ungeprüft: das Verhalten dieser Wellen-Playlist am Sendungsende (letzter
Titel, Restlücke) - vorher an einer Testsendung proben.

**Idee 1 - Smart Block: Sortierung nach Energy.**  Neue Sortierungen
aufsteigend, absteigend und „Welle“ neben Zufall, Alter und Abspielzeit
(`SmartBlockCriteria::getSortOptions`, Auswertung in `Block.php`).  Zu
klären: Form der Welle (Start, Hub, Länge) und das Zusammenspiel mit dem
Limit „time remaining in show“.

**Idee 2 - Flussregel bei der Auswahl.**  Der nächste Titel liegt höchstens N
Energy-Stufen vom Vorgänger entfernt, nicht mehr als zwei ruhige Titel
hintereinander; optional passende Tonart (Camelot ±1) oder BPM-Nähe
(§23.116).  Zu klären: wo die Regel greift (der Smart Block liefert eine
Menge nach Kriterien und Sortierung, eine Kette braucht den Vorgänger) und
was geschieht, wenn kein Titel die Regel erfüllt (Regel lockern statt Stille).

**Idee 3 - Tageskurve im Auto DJ.**  Je Stunde oder Tagesabschnitt ein
Energy- und Brightness-Bereich, den der Auto DJ beim Füllen zusätzlich
anlegt, statt getrennter Playlists je Tageszeit (löst „Daypart-aware Auto
DJ“ oben mit den Messwerten ab).  Startwerte aus dem Gespräch: 00-06 Energy
1-4 / Brightness 1-5, 06-09 4-7 / 5-10, 09-16 4-7, 16-19 6-9, 19-22 4-7 /
1-6, 22-24 2-5 / 1-5.  Zu klären: Sendungen über eine Abschnittsgrenze,
Titel ohne Messwert (Track Types ohne „Analyze audio features“),
Zusammenspiel mit Fill-Pass und Buffer-Track (§23.107).

**Reihenfolge (Vorschlag, nicht entschieden):** füllt der Auto DJ den
Großteil der Sendezeit, zuerst Idee 3; Idee 1 ist der kleinste Schritt,
Idee 2 der größte.

### Operator-Confirmation vor Auto-DJ-Show-Erstellung

"5 Lücken erkannt, 1 Show würde erstellt werden — bestätigen?"
statt direkter Materialisierung. Erwähnt in ARCHITECTURE §23.20.

### Auto-DJ-Show eigene Farbgebung

Visuell dimmer als Operator-Shows im Kalender, statt
Default-Farbe.

### Auto-DJ Recording Opt-in

Heute `record = false` hardcodiert für Auto-DJ-Shows. Preference
zum opt-in für Operator die Auto-DJ-Recordings wollen.

### Show-Templates: Cross-Station Export

Aktuell nur via direktem DB-`pg_dump`. UI-basierter Export /
Import (mit ID-Resolution für Playlists + Bilder).

### ❌ Recurring "third Friday of month" Pattern - VERWORFEN 2026-11-23 (Operator; gibt es bereits)

**Verworfen 2026-11-23 (Operator, Backlog-Durchsicht):** der Eintrag war veraltet.  Der Kalender kann das schon: Repeat Type
*monthly* + Repeat By *day of the week* (`REPEAT_MONTHLY_WEEKLY`, `ShowService::getMonthlyWeeklyRepeatInterval`;
Manual CALENDAR) - Wochentag und Woche im Monat (erste bis fünfte) kommen vom Datum der ersten Episode.

Aktuell nicht unterstützt. Workaround: vier monatliche
einmalige Shows. Echte Implementation erfordert RRULE-style
recurrence (iCal-RFC).

### HLS / DASH Output-Stream

Aktuell nur Icecast/Shoutcast. Workaround: externer
`ffmpeg -hls_time 6` Repackager.

### Listener Auth (Subscriber-Only-Stream)

`icecast-auth.php` existiert bereits. Aktivierung pro Mount
in `config/icecast.xml`. Default-Install hat es aus.

### ❌ SSO / OAuth für API - VERWORFEN 2026-11-23 (Operator)

**Verworfen 2026-11-23 (Operator, Backlog-Durchsicht):** doppelt zu „Anmeldung per LDAP / SSO“ (💡, bleibt stehen); die API
läuft hinter Login bzw. Api-Key.

Aktuell nur API-Keys + PHP-Session. Authn-Proxy vor Apache
nötig. Erwähnt in `docs/operator/UPGRADE.md` Backlog.

### RTL-Sprach-Support (Arabisch, Hebräisch)

UI ist LTR-designed. Bräuchte CSS-Rework zusätzlich zur
Translation. Erwähnt in `docs/manual/*/I18N.md`.

### ❌ Show-Builder mid-air editing - VERWORFEN 2026-11-23 (Operator)

**Verworfen 2026-11-23 (Operator, Backlog-Durchsicht):** die laufende Sendung umzusortieren ist im Live-Betrieb riskant, der Nutzen
gering.

Live-Show während sie läuft umsortieren, ohne Cut. Heute:
Sortierung der bereits-gespielten + nächsten Tracks freezable.

---

## 🐞 Known Issues / Bug Backlog

### ✅ Duplicate eines statischen Smart Blocks kopiert keine Titel (notiert 2026-12-03) - GEBAUT 2026-12-06 (Go mit Vorschau, §23.148)

`LibraryController::duplicateBlockAction` kopiert Typ, Beschreibung und Kriterien, aber nicht die festen
Titel (`cc_blockcontents`) eines statischen Blocks - die Kopie wäre leer.  Auf der Referenzmaschine gibt
es derzeit keinen statischen Block (186 dynamische), deshalb ohne Auswirkung.  Behebung bei Bedarf:
Inhalte mit Position, Cue- und Fade-Werten mitkopieren.

**Evaluierung 2026-12-06 - Go des Operators am selben Tag (mit Vorschau), GEBAUT (§23.148):** Stand 222 Smart Blocks, alle dynamisch;
15 davon tragen eine „Generate"-Vorschau (33 Zeilen in `cc_blockcontents`, für die Sendung ohne Belang -
dynamische Blöcke werden beim Einplanen neu gezogen).  Weg: die Zeilen 1:1 per Propel `copy()` übernehmen
(Datei, Position, Cue-In/-Out, Cliplänge, Fades, Track-Offset) wie die Kriterien; `addAudioClips` taugt
nicht, weil es Cue-Werte aus der Datei und Standard-Fades nimmt.  Die Blocklänge (Aggregat-Spalte) folgt
beim Speichern; ganze Kopie in einer Transaktion (heute ohne: ein Fehler hinterlässt eine halbe Kopie).
Aufwand ~25 Zeilen PHP, CLI-Probe in einer zurückgerollten Transaktion, ein Satz im Manual LIBRARY ×4,
1-2 h, keine Migration, kein Neustart (PHP sofort live).  Risiko niedrig: betrifft nur „Duplicate" an
Smart Blocks, schlimmstenfalls scheitert die Kopie, das Original bleibt unberührt.  Empfehlung **Go**
(klein, schließt den bekannten Fehler, bevor jemand einen statischen Block anlegt); Frage: Vorschau-Zeilen
dynamischer Blöcke ebenfalls kopieren (exakte Kopie, empfohlen) oder nur bei statischen.
**Gebaut:** `INSERT … SELECT` der Zeilen für jeden Typ, Länge vom Original, alles in einer Transaktion;
Probe `C:/Temp/optd/block_dup_probe.php` 17/17 (zurückgerollt), Route live (302 ohne Sitzung),
TEST_PLAN A2.24.  Abnahme: Operator dupliziert einen Smart Block in der Library.

### ✅ Line-In-Zombie: Wächter-Schleife start+stop alle 2 s, 404-Flut nach Feeder-Stopp (Befund 2026-11-01) - behoben 2026-11-01 (Operator-Go)

**Befund:** seit 2026-10-29 09:30 `dropped input linein_http_in_N reconnected on its own - reaping (start+stop)` im
2-s-Takt (69.000 Zeilen am 30.10., pausiert nur zwischen Liquidsoap-Neustart 14:16 und nächstem Line-In-Slot 22:00);
nach dem PLAYOUT-Neustart 2026-11-01 10:26 ohne Feeder-Mount 18.000 Icecast-404 in 1,5 h, Liquidsoap 87 MB/h statt
21 MB/h (2.576 MB, harte Grenze 3.072 wäre ~17:30 gefallen).  Operator startete LIQUIDSOAP 12:23 neu (Schleife weg).
**Ursache (Replikat, Liquidsoap 2.4.6 + Mock-Mount + Proben 1-5 in `C:/Temp/optd/linein_zombie/`):**
ein vom `source.dynamic`-Arm getrennter `input.http` schläft und verarbeitet `stop()` nie (Status bleibt `connected`,
Stream läuft weiter); `start()`+`stop()` darauf verbindet nur neu; ein Re-Armieren des Zombies löst eine ffmpeg-
Assertion aus.  **Fix:** `linein_http_stop()` hält den Eingang armiert bis `stopped` (0,5-s-Prüfung, 5 s Deckel,
Gate `linein_live` hält ihn stumm), Start während des Abbaus wird als `linein_http_next` vorgemerkt; Line-In-Reaper
aus dem Wächter entfernt.  §23.68 Nachtrag (0.106), Test angepasst, `liquidsoap --check` grün.  **LIVE 2026-11-01
12:57:24:** PLAYOUT-Neustart durch den Operator, Render mit Drain-Block, planmäßiger Liquidsoap-Neustart an der
Titelgrenze 12:57:20-24 (Standby-Metadaten „back on air soon“ 4 s), Mounts wieder auf dem Hauptprogramm, keine
Line-In-Zeile, kein 404.  **Abnahme offen:** nächster Line-In-Slot ohne `reaping`-Zeilen und ohne 404 nach dem Ende.

### 🟡 Webstream-Reaper: dasselbe Zombie-Muster wie beim Line-In (notiert 2026-11-01)

`webstream_stop()` trennt den Arm ebenfalls sofort und der Reaper macht start+stop auf `connected`-Zombies.  In den
Logs seit 2026-10-27 keine Schleife (Webstream-Eingänge laufen über den Cloud-Wächter mit eigener Reconnect-Logik),
darum nicht mit angefasst.  **Wenn** `webstream_watchdog ... reaping` gehäuft auftaucht: den Abbau wie beim Line-In
(armiert bis `stopped`, dann trennen) übernehmen; Probe-Vorlagen `C:/Temp/optd/linein_zombie/reaper_probe*.liq` + `mock_mount.py` sind die Vorlage.

### ✅ Backup/Janitor eine Stunde zu früh seit der Zeitumstellung (Befund 2026-11-01) - behoben 2026-11-01 (Operator-Go)

**Status:** Erledigt 2026-11-01.  Beide Aufgaben hatten `StartBoundary ...T02:30:00+01:00` bzw. `02:50:00+01:00`
(so legt `New-ScheduledTaskTrigger -At 03:30` sie im September ab); mit Offset hält der Task Scheduler den
UTC-Zeitpunkt, nach dem 2026-10-25 also 02:30/02:50 Wanduhr.  Fix: `StartBoundary` ohne Offset auf
`2026-11-01T03:30:00` / `T03:50:00` gesetzt (`Set-ScheduledTask`), nächster Lauf 2026-11-02 03:30/03:50.
Manual BACKUP (vier Sprachen) und `scripts/log-janitor.ps1` nennen jetzt die drei Zeilen zum Festnageln.
FirewallWatch (Minutentakt) und PhpCgiReaper (Ereignis) sind nicht betroffen.  **Kontrolle:** `backup-auto.log`
und `log-janitor.log` am 2026-11-02 mit 03:30/03:50-Stempel.

### ✅ Upload über die UI ab 128 MiB: Apache 500 vor PHP (Befund Operator 2026-10-29) - behoben 2026-10-29 (`1b4be74e`)

**Status:** Erledigt 2026-10-29 16:46 (Operator-Go, Apache-Neustart durch den
Operator).  Drei `POST /rest/media` einer Datei knapp über 128 MiB (134.225.063
Bytes) bekamen 500; `https-error-*.log`: `mod_fcgid: HTTP request length ...
exceeds MaxRequestLen (134217728)`.  Apache begrenzte den Body also auf 128 MiB,
während PHP (`post_max_size` = `upload_max_filesize` = 512M) und damit die
Upload-Seite (`RASTATIME_PLUPLOAD_MAX_FILE_SIZE` aus `post_max_size`) 512 MB
versprachen; Plupload sendet ohne Chunking, die ganze Datei ist ein Request.
Stufe B war nicht beteiligt (Fehler vor PHP).
**Fix:** `FcgidMaxRequestLen 536870912` (512 MiB) in `C:\Tools\Apache24\conf\httpd.conf`
Zeile 551 und `docs/operator/INSTALL_APACHE.md`; Sicherung
`C:\Temp\optd\httpd.conf.before-maxrequestlen-*`.  **Abnahme:** nach dem Neustart
16:46:35 zwei Uploads 201 (144 MB und 273 MB), Analyzer importierte beide,
`organize/` leer, keine Quarantäne, keine MaxRequestLen-Warnung mehr.
**Lehre:** Upload-Grenzen stehen an drei Stellen (Apache fcgid, php.ini, UI-Anzeige
aus php.ini); bei einer Änderung alle drei abgleichen.  Installer/Doku pinnen
jetzt denselben Wert.

### ✅ REST-Modul ohne Anmeldung: 500 statt 401 (Nebenbefund 2026-10-21, DONE gleichen Tags)

**Status:** Erledigt 2026-10-21 (Operator-Go direkt nach dem Eintrag).
`ErrorController::errorAction` beantwortet eine Ausnahme mit Code 401
als 401 (Text „ERROR: Incorrect API key.", neue `error401Action`) und
403 als 403 (bestehende Seite, betrifft `CORSHelper`), mit einer
INFO-Zeile „Access refused (401): GET /rest/..." (Pfad ohne
Query-String) statt ERR + Stacktrace.  Live: `rest/media`,
`rest/podcast`, `rest/podcast-episodes`, `rest/media/1/download` ohne
Anmeldung 401; mit API-Key und mit Sitzung 200; `feeds/station-rss` mit
fremder Origin 403 (vorher 500); Seiten ohne Sitzung weiter 302.
**Ursprünglicher Status:** 🟡 Defer — notiert auf Operator-Wunsch, nicht dringend: die
Oberfläche greift immer angemeldet zu, der Playout mit API-Key.
**Befund:** Jede Adresse unter `/rest/*` (`rest/podcast`, `rest/media`,
`rest/podcast-episodes` …) antwortet ohne Sitzung und ohne API-Key mit
einer HTML-500-Seite.  `Acl_plugin::preDispatch` setzt für das
REST-Modul zwar Status 401 (`verifyAuth`) und wirft dann
`Zend_Controller_Exception('Incorrect API key', 401)`; der
`ErrorController` mappt aber jede Ausnahme außer „keine Route /
Controller / Action" auf `error500Action` und ignoriert den Code.  Jeder
solche Aufruf schreibt zwei ERR-Zeilen samt Stacktrace in
`C:\rastatime\logs\legacy.log`.  Volumen 2026-10-06 bis 10-21: 14
Ereignisse (davon 6 Testaufrufe am 21.10.) — kein Scanner-Rauschen, auch
nicht seit HTTPS öffentlich ist.
**Fix-Skizze (~10 Zeilen):** im `ErrorController::errorAction` eine
Ausnahme mit Code 401 (bzw. 403) als 401 beantworten — kurzer
JSON-/Text-Body wie `verifyAuth` („ERROR: Incorrect API key."), kein
Stacktrace im Log (höchstens eine INFO-Zeile).  Alternative im Plugin:
statt zu werfen die Antwort 401 senden und den Dispatch beenden.
**Vorbedingungen:** keine; Live-Prüfung mit `curl -i` auf `rest/media`
und `rest/podcast` ohne Sitzung (401), mit Sitzung unverändert 200;
der Playout-Zugriff mit API-Key darf sich nicht ändern.

### ✅ „Local Machine"-Seite in de_DE / fr_FR / es_ES unübersetzt (festgestellt 2026-10-02, DONE 2026-10-03)

**Status:** Erledigt 2026-10-03 (Operator-Go für die ganze Seite).  Beim
Nachtragen stellte sich heraus, dass nicht nur die fünf Strings fehlten,
sondern die ganze Seite: von 94 `_()`-Strings kannte de_DE 13 (die
Soundkarten-/Line-In-Meldungen vom Mai), fr_FR/es_ES nur 5 — Import-Ordner,
FTP-Import, Bibliotheks-Speicherort, 24/7- und Sendungsaufnahme waren nie
in die .po-Dateien aufgenommen worden.  81 / 89 / 89 Einträge ergänzt
(Terminologie aus den Manuals), `.mo` per `frontend/legacy/scripts/po2mo.py
--all` gebaut, alle 94 Strings je Locale über PHPs gettext gegen die
kompilierten Kataloge verifiziert.  Der Test
`tests/unit/test_t20_3_menu_i18n.py` läuft jetzt über alle Strings der
View, damit ein neuer Abschnitt nicht wieder unübersetzt landet; die
beiden `xfail`-Marker sind weg.  Details CHANGELOG 03.10.
**Befund (Original):** keine der drei Legacy-Locales kannte das
Navigations-Label `Local Machine` (seit der Umbenennung von „Soundcard" am
2026-05-16) noch die vier Seiten-Strings der Speichern-/Neustart-Meldungen
(Neustart-Knopf vom 2026-09-03).

### ✅ REST `PUT /rest/media/<id>` mit unbekannter ID: 500 statt 404 (Nebenbefund 2026-09-10, DONE gleichen Tags)

**Status:** Behoben 2026-09-10 (`7993bfe`): Null-Guard im `catch`
von `CcFiles::updateFromArray`, Ausnahme mit ID im Text; live geprüft, PUT und
DELETE auf eine unbekannte ID antworten jetzt 404.  **Befund (Original):** beim CSRF-Live-Beweis (`PUT
/rest/media/999999999`) antwortet das REST-Modul mit einer HTML-500-Seite:
`CcFiles::updateFromArray()` ruft `setDbImportStatus()` auf `null` auf
(`findPk` findet nichts); das ist ein PHP-`Error`, den das `catch (Exception)`
in `MediaController::putAction` nicht fängt (legacy.log 2026-09-10 18:55:42).
**Fix (~5 Zeilen):** in `updateFromArray` bei `!$file` eine
`RastatimeFileNotFoundException` werfen (bestehender 404-Pfad) und/oder in
`putAction` `Throwable` fangen.

### ✅ „Recent Uploads"-Liste aktualisiert sich nicht automatisch nach Upload (DONE 2026-08-30, `8110b47`)

**Status:** Behoben.
**Ursache (nicht fehlender Callback — Callback kam nie zum Zug):**
Dropzone 4 Auto-Discover scannt das DOM auf seinem eigenen
DOMContentLoaded-Hook, die `Dropzone.options.*`-Objekte (mit dem
`success`-Handler, der die Liste nachzieht) werden aber erst in
jQuery 3s asynchronem `$(document).ready` zugewiesen — einen Microtask
später.  Je nach Load-Order initialisierte die Zone **ohne** Optionen
→ Upload lief, `success`-Refresh nie.
**Fix:** `Dropzone.autoDiscover = false` + explizites `new Dropzone(...)`
direkt nach der Options-Zuweisung (`plupload.js` + Dashboard-Zone in
`main_builder.js`); `dropzone.min.js` wird jetzt vor den Options-Files
appended (`PluploadController.php`).
**Rest-Check (offen, klein):** ein realer Upload-Roundtrip im Browser
(Liste zieht nach) — Operator-Sichtprüfung genügt.

### ✅ Statische Asset-Cache-Buster: Clients kleben an alten CSS/JS (DONE 2026-08-31, `0767393`)

**Status:** Behoben (Operator-Go am selben Tag — das Problem biss
allein heute dreimal).  `Assets::url()` leitet den `?<hash>` jetzt
aus **mtime+Größe der echten Datei** ab (12-Hex-md5, per Request
memoisiert) statt aus der build-zeitlichen `assets.json`: jede
Änderung ergibt sofort eine neue URL, Unverändertes bleibt stabil
gecacht.  Fehlende Dateien behalten das Upstream-Verhalten
(Error-Log + time()).  `tools/assets-checksum-update.py` +
`application/assets.json` sind damit obsolet (liegen gelassen,
nichts referenziert sie).  Live bewiesen: Hash stabil über Requests,
ändert sich bei touch, /schedule lädt ohne Asset-Fehler.  Kein
Strg+F5 mehr nötig — ein normaler Reload genügt ab jetzt.
**Ursprünglicher Eintrag:**
**Befund:** Die `?<hash>`-Query an CSS/JS-Links ist **versionsbasiert,
nicht inhaltsbasiert** — sie ändert sich bei Datei-Edits nicht.  Dazu
sendet Apache für statische Assets **weder `Cache-Control` noch
`Expires`** → Browser nutzen Heuristik-Caching (10 % der Zeit seit
Last-Modified; bei monatealten Dateien Tage bis Wochen) und
revalidieren nicht.  Folge: UI-Fixes erreichen bereits benutzte
Browser erst stark verzögert.  So blieb auch der (heute behobene)
Juni-Parse-Bug in `schedule-fc6.css` unsichtbar konsistent.
**Workaround heute:** Operator-Browser wurde per `fetch(cache:
'reload')` aktualisiert; andere Rechner: einmal **Strg+F5** pro Seite.
**Fix-Optionen (bei Umsetzung entscheiden):** (a) mtime-basierter
Buster im Layout-Helper (kleiner PHP-Eingriff, präzise), (b)
`mod_expires`/`Cache-Control: no-cache` für `/css`+`/js` in der
Apache-Conf (2 Zeilen, revalidiert per 304, minimal mehr Requests).
**Aufwand:** ~0.5–2 h je nach Option.

### ✅ CSRF-Token rotiert bei jedem Fehlversuch (DONE 2026-09-10 — die Rotation war wirkungslos)

**Status:** Erledigt 2026-09-10 (Arbeitsreihenfolge Punkt 3, Operator-Go „kleine
Form").  **Korrigierte Diagnose:** die Rotation in `Acl_plugin.php` hat nie
gewirkt — `PageLayoutInitPlugin::_initCsrfNamespace()` schließt die Session in
`routeShutdown` schreibend (`session_write_close()`), der `preDispatch`-Hook
schrieb den neuen Token nur in den Speicher des abgebrochenen Requests.  Live
bewiesen (eingeloggte Brave-Sitzung, `PUT /rest/media/999999999`): zwei falsche
Tokens → 401, echter Token danach → Request erreicht den Controller.  Ein
Fehlschlag kostete also immer nur den einen Request; die „Vergiftung" war ein
Trugschluss aus dem Code-Lesen.  **Gemacht:** tote Rotation entfernt, 401-
Warnung mit Methode/Pfad/Origin/Sec-Fetch-Site/Token-Status;
`SecurityHelper::verifyCSRFToken` mit `hash_equals` und ohne `null == null`-
Durchwinken; `PluploadController::uploadAction` auf dieselbe Prüfung.  Details
CHANGELOG „CSRF-Prüfung gehärtet".  Nicht gemacht (Option B, Operator-
Entscheid): das 5-Minuten-Timeout der Zend-Hash-Formulare (Login, Add User,
Add Track Type) bleibt.

**Ursprüngliche Annahme (2026-06-05, überholt):**
**Status (alt):** Defer — kein Bug, aber raue UX (notiert 2026-06-05 beim Upload-Fix).
**Hintergrund:** `Acl_plugin.php:184` regeneriert den Session-`authtoken` bei
**jedem** fehlgeschlagenen CSRF-Check.  Folge: ein einzelner Fehlschlag macht den
im DOM gerenderten Token der bereits offenen Seite ungültig → alle weiteren
nicht-GET-REST-Aktionen dieser Seite scheitern, bis hart neu geladen wird.
Aggressiver als nötig.
**Option:** nur bei echten Angriffs-Signalen rotieren statt bei jedem Mismatch —
Sicherheits-Verhalten, separat zu entscheiden.
**Verwandt (optional, jetzt unnötig):** Der Dashboard-Dropzone-`sending`-Hook, der
`csrf_token` anhängen würde, feuert auf jQuery 3 nicht rechtzeitig (sein
`$(document).ready`-Setup läuft einen Microtask nach Dropzones Auto-Discover).  Der
Server-Fix (akzeptiert das statische `csrf`-Formularfeld) macht den Client-Pfad
überflüssig; optionales Aufräumen wäre, die `Dropzone.options.content`-Zuweisung aus
`onReady` auf Modul-Init zu ziehen (`main_builder.js`).

### ✅ Playout History: Tabelle + Export-Buttons werden nicht angezeigt (CLOSED 2026-08-30)

**Status:** Geschlossen — reproduziert nicht mehr; live in eingeloggter
Browser-Session verifiziert (2026-08-30, 18:15).
**Entdeckt:** 2026-06-01 beim DataTables-1.13-Test.
**Browser-Befund (alle drei Tabs funktionieren):**
- **Log Sheet:** 5 Spalten + echte Zeilen (heutige 08:07/12:07-
  Sendungen), Export-/Toolbar-Buttons gerendert;
  `localStorage['datatables-historyitem-aoColumns']` korrekt gefüllt.
- **File Summary:** baut beim Tab-Wechsel (6 Spalten, aggregierte
  Track-Zählung).  **Show Summary:** Per-Show-Blöcke inkl.
  CSV/PDF-Export.  Konsole über alles hinweg fehlerfrei.
**Einordnung:** Der Eintrag stammte vom 2026-06-01 — **vor** den
historytable-Fixes vom 2026-06-05 (`faf249d`: `activate`-Tab-Event,
sDom, Accordion-Guard), die die Render-Kette reparierten; der Eintrag
war seither stale.  Diagnose 2026-08-30 hatte das Backend bereits
entlastet (Feed-SQL liefert Zeilen).
**Nebenbei gehärtet (`4522e43`):** SQL-Injection im File-Summary-Sort
(ORDER-BY-Whitelist) + beide `fnSetFilteringDelay(350)`-Aufrufe
entfernt (kein „f" im sDom → Plugin band `$('input', undefined)` =
alle Inputs der Seite neu und riss den Range-Pickern die
Keyup-Listener ab).

### ✅ Lokales Monitoring / Main-Output-Setting (DONE 2026-09-03, `6464b17`)

**Status:** ERLEDIGT — Reihenfolge-Punkt 1.  Das Main-Output-Setting
wirkt jetzt tatsächlich: `engine/portaudio_output.py` löst den
Windows-Endpunkt zu einem PortAudio-Index auf (probiert die Host-APIs
durch, WASAPI → MME → DirectSound → WDM-KS, Hardware-Token-Matching für
die anders benannte WDM-KS-Variante) und rendert ihn als `device_id=`
in die `.liq`.  Kein Kandidat öffnbar → OS-Default + lauter Log-Eintrag.
Anwenden per bewusstem, bestätigtem Knopf „Jetzt anwenden"
(`preference/restart-audio-chain`: PLAYOUT zuerst, dann LIQUIDSOAP) —
bewusst NICHT automatisch beim Speichern (Stream-Abriss ohne Vorwarnung)
und bewusst NICHT an der Django-API (bindet `0.0.0.0` ohne Auth).
**Live verifiziert:** Jabra → PortAudio-Index 4 (MME), `device_id=4` in
der gerenderten `.liq`, `liquidsoap --check` grün, 14 neue Tests,
keine Regression (37 Fehler auch auf Baseline).
**Tascam-Wunsch erfüllt — mit einer Vorbedingung (2026-09-03 13:30):**
Der US-16x08-Ausgang lehnte jede Host-API ab, solange sein Windows-
Mix-Format auf 48 kHz stand (WASAPI shared verlangt exakt die Mix-Rate,
Liquidsoap läuft auf 44,1).  Nach Umstellung auf **44,1 kHz** öffnet
WASAPI blockierend und Liquidsoap treibt den Tascam als Sendeausgang;
Line-In-Aufnahme am selben Interface läuft parallel.  Details im
Eintrag „Tascam als Sende-/Monitor-Ausgang" weiter unten.
**Teures Learning (Sendeausfall 2026-09-03):** Die erste Probe testete
im Callback-Modus, meldete WDM-KS als tauglich → Liquidsoap starb beim
Geräte-Öffnen und riss die Icecast-Ausgänge mit.  `liquidsoap --check`
fängt das NICHT (nur Typprüfung, öffnet nie ein Gerät).  Regel daraus:
**Geräte-Features immer mit einem echten Liquidsoap-Lauf verifizieren**,
und eine Probe muss dieselbe API-Betriebsart nutzen wie der Konsument.
Offen bleibt damit: ein Monitor-Ausgang am Tascam wäre nur über einen
anderen Weg erreichbar (z. B. Hardware-Routing im Tascam-Panel:
„Computer 1/2 → Line-Out", also ohne Windows-Beteiligung).

**(Ursprünglicher Eintrag zur Historie:)**
**Status (alt):** Defer — Operator-Wunsch 2026-09-01 („am liebsten
Tascam-Ausgänge als Output"); Interim: Windows-Default-Ausgabe =
Jabra (entspricht dem konfigurierten Main-Output-Setting).
**Hintergrund (Messung 2026-09-01):** Der Tascam-WDM-Treiber ist
faktisch **Single-Direction**: Hält ein Client den Render-Pfad
(Liquidsoaps `output.portaudio` auf dem Windows-Default), scheitert
JEDER WDM/MME-Capture-Open (INVALPARAM/BADFORMAT) — und ein
Capture-Versuch gegen laufenden Render riss umgekehrt den Output um
(der Monitor-Ausfall vom 2026-08-31, „host error 6").  Vollduplex
kann das Gerät nur über ASIO (für uns No-Go).
**KOEXISTENZ-PROBE GEFAHREN (2026-09-03) — „Vollduplex nur über ASIO"
ist WIDERLEGT.**  Messmatrix (Tascam-Output + gleichzeitig
MME-16ch-Capture, Skripte `coexist_probe.py` / `crosstalk_scaling.py`):

| Output-Host-API | Ergebnis |
|---|---|
| WASAPI | ❌ Open scheitert (`Invalid device`, −9996) |
| MME | ❌ Open scheitert (`Unanticipated host error`, −9999) |
| DirectSound | ❌ Start scheitert (−9999) |
| **WDM-KS** | ✅ **Output + Capture gleichzeitig, echte ADC-Daten** |

Zusatzbefund **Übersprechen Ausgang→Eingang**: real und
pegel-skalierend nachgewiesen (Ton −20 → −8 dBFS, Anstieg auf den
unbeschalteten Kanälen +9…+13 dB = 1:1-Skalierung).  Stärkster Kanal
**Ch9: Isolation ~45 dB** unter Ausgangspegel; andere Kanäle 55–65 dB.
**Schleifenverstärkung 45 dB unter Eins → KEINE Rückkopplungsgefahr**,
aber ein leiser Programm-„Geist" kann in einem Line-In mitlaufen.
Getriebene Eingänge (echte Quelle dran) sind besser als der
gemessene Worst Case an offenen Buchsen.
**Messfalle dokumentiert:** Eine erste Bleed-Messung an Ch3/4 zeigte
scheinbar +23 dB Übersprechen — das war das laufende Programmsignal,
nicht der Ton.  Übersprechen NUR auf unbeschalteten Kanälen messen
und immer über Pegel-Skalierung verifizieren, nie aus einem
Einzelvergleich schließen.
**Konsequenz für die Implementierung:** Der Device-Resolver darf sich
NICHT auf eine Host-API festlegen — er muss Kandidaten durchprobieren,
bis ein Open gelingt (für den Tascam-Ausgang ist das WDM-KS, für
Jabra/Realtek vermutlich WASAPI/MME).  Hinweis: WDM-KS ist ein
kernel-naher, exklusiver Pfad — währenddessen können andere
Windows-Apps den Tascam-Ausgang nicht mitbenutzen (auf einer
dedizierten Sendemaschine unkritisch).

**Zwei Bausteine für die Rückkehr:**
1. ~~**WASAPI-Koexistenz-Probe**~~ — erledigt 2026-09-03, siehe oben;
   WASAPI-Output geht gar nicht, WDM-KS ist der Weg.
2. **`output.portaudio` ans Main-Output-Setting binden:** Liquidsoap
   nimmt heute stur das Windows-Default-Gerät und ignoriert
   `main_output_id` aus Settings → Local Machine (Lücke).  Renderer
   um eine Device-Auswahl erweitern (PortAudio-Device-Match per
   Name), damit Monitoring-Ziel explizit konfiguriert ist statt
   Default-abhängig.
**Betriebswissen (2026-09-01):** Nach Fehlopen-Serien kann der
Tascam-WDM-Stack verklemmen (alle Opens INVALPARAM) und ein
PnP-Restart bei belegtem Gerät hinterlässt Geister-Endpoints —
Heilung: Gerät freigeben (ggf. LIQUIDSOAP kurz stoppen) + **USB
kurz ab-/anstecken**.  Studio-Wechsel am selben Interface
(Back-to-Back-Shows, anderes Paar) kostet ~14 s Übergang
(Mount-Neuaufbau + input.http-Puffer).
**Zweiter Klemm-Modus (Nachmittag 2026-09-01):** Nach dem
Feeder-Crash-Zyklus von 12:15 (3× Open+Sofort-Tod durch den
NameError) fiel der Capture-Pfad in einen **Dither-Zombie-Modus**:
Opens gelingen, aber es kommen keine ADC-Daten mehr — Fingerabdruck:
alle 16 Kanäle uniform −96,7 dBFS Floor, Mount konstant
−91,0/−84,3 dB, während das Tascam-Panel real anliegendes Signal
zeigt (Kanal 3 bestätigt).  Heilung auch hier nur USB-Re-Plug (um
11:02 nachweislich wirksam — Scan 11:04 sah Signal).  Falls die
Verklemmer chronisch werden: **Tascam-Treiber-Update prüfen**
(nachhaltige Kur; eigenes Wartungsfenster, da Treiberwechsel).
**ROOT CAUSE GEFUNDEN (2026-09-02): Windows „Voice Clarity"-APO —
das Tascam war nie defekt.**  Beweisführung:
1. Fremdrechner-Test (Operator): US-16x08 liefert an einem zweiten
   Windows-Rechner via Audacity/MME einwandfrei Signal → Gerät ok.
2. Jabra-Mikrofon auf der Studio-Maschine zeigt via MME denselben
   Fingerabdruck: ~1 s reales Signal, dann Abfall auf exakt
   −90,3/−96,7 dBFS Dauer-Floor (KI-Filter „konvergiert").
3. Kontrollexperiment gleiche Sekunde, gleiches Gerät: WDM-KS
   (treiber-direkt, ohne APO-Kette) liefert dauerhaft Raumsignal;
   MME (Engine + Effekte) unterdrückt nach 1 Block alles → einziger
   Unterschied ist die Effektkette der Windows-Audio-Engine.
Täter: APO-Paket „Voice Clarity" (PnP „VocaEffectPack",
`SWD\DRIVERENUM\{96BEDF2C-18CB-4A15-B821-5E95ED0FEA61}#VOCAEFFECTPACK
&1&1E3C765A&0`, Klasse AudioProcessingObject, Provider Microsoft,
1.0.4.7057, installiert 2026-08-25), per FxProperties an ALLE
Capture-Endpoints geheftet (TEAC-, Class- und Jabra-Endpoint).
KI-Sprachfreistellung klassifiziert Line-Signal (Musik/Ton = „keine
Stimme") als Störgeräusch → Rest = Dither-Teppich.  Das erklärt
rückwirkend ALLE „Zombie"-Phänomene: die „Heilungen" nach Re-Plug
waren nur frische Konvergenz-Fenster (Kurz-Scans erwischten die
erste Sekunde), die Treiber-Odyssee jagte einen Geist.
**Fix:** Voice-Clarity-APO-Gerät im Geräte-Manager deaktivieren
(global, admin, reversibel via Enable-PnpDevice) und/oder pro
Endpoint Einstellungen → System → Sound → Eingabe →
Audioverbesserungen = Aus.  Auf einer Sende-Maschine hat KEIN
Capture-Endpoint KI-Filter zu tragen.  **Betriebs-Lore:** Nach
großen Windows-Updates prüfen, ob der Effekt reaktiviert/neu
angeheftet wurde (Kurztest: MME-Scan eines Line-Signals > 5 s —
bleibt der Pegel, ist alles gut).

**ABNAHME BESTANDEN + Rauschteppich-Ursache = Erdschleife
(2026-09-02).**  Nach dem Deaktivieren von Voice Clarity lief die
Kanalwahl mehrfach sauber on air (Kaltstart-Show 12:36, Feeder ab
+1,5 s, Mount ≡ öffentlicher Stream).  Operator hörte im Webstream
aber einen Rauschteppich.  Systematische Lokalisierung (alle
Messungen mit `analyze_clean.py`/`raw_floor.py`/`spectrum.py` im
Scratchpad, floor(p5) + HF-Proxy + Goertzel-Sweep):
- Feeder-Code ist transparent (`extract_frames` sortiert nur
  int16-Lanes, kein Float/Dither/Gain); ffmpeg-Cmd ohne Gain/Filter.
- **Stille-Messung ADC-direkt vs. Feeder-Ausgang: auf 0,3 dB
  identisch** (rms −58, HF −69,8) → die Software fügt NULL hinzu.
- Spektrum bei Stille: Brummen bei **100/200/300 Hz je −30 dBFS**
  (gerade Vielfache von 50 Hz dominant = Vollweg-Gleichrichter-
  Fingerabdruck), Höhen 3–10 kHz nur −57…−62 dB → kein Hiss.
- **Beweistest Kabel getrennt:** Eingang unbeschaltet fällt der Floor
  auf −84 dBFS, die 100-Hz-Linie auf −100 dB (70 dB weg).  Das
  Brummen kommt also über die Signalleitung → **Erdschleife**
  (Schirm → Tascam → USB → PC → Netz).
**RASTATIME ist vollständig freigesprochen** — Rauschteppich ist
externe Studio-Verkabelung.  **Fix (Operator-Seite, Priorität):**
(1) Mantelstromfilter/Trennübertrager in die Ch-3/4-Leitung, (2)
symmetrisch (XLR/TRS) verbinden, (3) DI-Box mit Ground-Lift, (4)
gemeinsame Steckdosenleiste.  USB-Isolator NICHT nötig (Schleife
läuft übers Audiokabel).  **Betriebs-Lore:** Kanal 3/4 sind
Mic/Line-Combo-Eingänge; unsymmetrische Quellen brauchen galvanische
Trennung.  Software-Abnahme der Kanalwahl = bestanden.
Rest-Housekeeping: die Line-In-Rows tragen noch die alte, vor der
Treiber-Odyssee gespeicherte `device_id`; der Name-Fallback greift
bei jedem Start (Warnung im Log).  Beim nächsten Settings-Besuch die
Sources einmal neu speichern, dann matcht die aktuelle Endpoint-ID.

**FINAL ABGESCHLOSSEN (2026-09-02 abends).**  Housekeeping erledigt:
die 4 Tascam-Rows per API-PATCH von `eb8ab9e3-…` auf die aktuelle
`15982059-3662-4bfb-ab8c-ecb06ad66f71` gesetzt (Mappings erhalten);
seither startet der Feeder ohne Name-Fallback-Warnung (Log der
19:06-Show bestätigt).  **Erdschleife-Gegenprobe live bestanden:**
Operator schloss eine Signalquelle OHNE eigenes Netzteil an (kein
zweiter Erdungspfad) — Stille-Messung auf dem Stream: 100 Hz von
−30 auf **−90 dBFS** (59 dB weg), 200/300 Hz −72/−75, Floor Ch3
−72 dBFS.  Operator bestätigt per Ohr: „Das Brummen ist weg."  Damit
Kanalwahl-Feature **vollständig abgenommen** (Software + Live-Hörtest).
**Klarstellung „zwei Feeder-Prozesse":** kein Bug — der venv-Python
`…\.venv\Scripts\python.exe` ist ein Launcher-Stub, der den
Basis-Python (`C:\Program Files\Python313\python.exe`) als Kind
startet; nur EINER öffnet das MME-Gerät.  Beim Show-Ende werden beide
sauber beendet (Feeder-Count 0 verifiziert).  Restpegel-Hinweis:
Ch4 rauscht ~12 dB mehr als Ch3 (kanalspezifisch, auch bei
getrenntem Eingang so — unkritisch, Nutzsignal lag auf Ch3).

### ✅ Tascam als Sende-/Monitor-Ausgang ohne PortAudio-Blocking (evaluiert 2026-09-03, erledigt 2026-09-03 über Option B)

**Status:** ✅ **ERLEDIGT über Option B (2026-09-03, 13:30)** — Ursache
war das Windows-Mix-Format des Render-Endpunkts (48 kHz/24 bit).
Operator stellte es auf **44,1 kHz** um → WASAPI öffnet blockierend,
Resolver löst `Tascam-Lautsprecher [WASAPI] idx 18` auf, Produktions-
Rendering läuft stabil, hörbarer Testton läuft, **Koexistenz bewiesen**
(Liquidsoap→Tascam + Line-In-Feeder MME-16ch-Capture vom selben Gerät +
ffplay parallel).  Kein Reboot nötig; Option A (unten) bleibt als
dokumentierter Notfallplan, wird NICHT gebaut.  **Ohr-Abnahme nach dem
Reboot (2026-09-03 ~14:10, Operator):** Tascam als aktives Geraet
angezeigt, Test-Show ueber den Tascam-Ausgang kristallklar.  **Betriebs-Lore:** Das
Endpunkt-Format muss 44,1 kHz bleiben (Liquidsoap-Framerate); springt es
(Treiber-Neuinstallation!) auf 48 kHz zurück, fällt der Ausgang auf
OS-Default, der Resolver loggt den Hinweis, der „Aktiv"-Anzeiger zeigt
die Abweichung.  Check-Skript: `C:/Temp/rastatime-postreboot-check.py`.
**(Evaluierung vor der Lösung, zur Historie:)**
**Ausgangslage (gemessen 2026-09-03):** Der Tascam-US-16x08-Ausgang
lässt sich über KEINEN Weg durch die Windows-Audio-Engine öffnen —
PortAudio (MME/DirectSound/WASAPI, blocking + callback, int16/float32,
44,1 + 48 kHz, 2 + 8 Kanäle), libao/wmm (`waveOutOpen FAILED`), und
sogar SDL/ffplay als „normale App" (`WASAPI can't initialize audio
client`).  Registry: aktiver Render-Endpunkt `{97af73f9…}` state=1,
Mix-Format 48000/24bit/stereo, FxProperties LEER.  Vermutlich
Windows-seitig defekter Render-Endpunkt (Operator hörte schon am
2026-09-01 nichts, als der Tascam Windows-Default war) → nach dem
geplanten Reboot 5-Minuten-Recheck.  **Nur WDM-KS (kernel streaming,
exklusiv, NUR Callback-Modus) funktioniert.**  Liquidsoaps
`output.portaudio` nutzt die blockierende API → am Tascam unbrauchbar;
auch bei `settings.frame.audio.samplerate := 48000` („Invalid device").
**Prototyp bewiesen — `output.external` + eigener Output-Feeder
(sounddevice, WDM-KS, Callback; Spiegelbild des linein_feeder):**
- Audio fließt in Echtzeit (455 323 Frames / 10,3 s @ 44,1 kHz).
- Mit 300 ms Vorpuffer + blocksize 2048: 8 Startup-Underruns, danach
  **konstant 0** über 15 s.
- **Feeder abgeschossen:** Liquidsoap überlebt, `output.file`
  (Icecast-Stellvertreter) läuft weiter, Feeder wird per
  `reopen_on_error` automatisch neu gestartet (Supervision liegt in
  Liquidsoap, kein Python-Watchdog nötig).
- **Feeder hängt (liest stdin nicht mehr):** UNGESCHÜTZT steht der
  Icecast-Stellvertreter (0 B in 8 s) — die Pipe blockiert die Clock.
  MIT `buffer(buffer=2.0)` + `clock.assign_new(sync="cpu")` (dasselbe
  Muster wie der PortAudio-Block) läuft er ungestört weiter.  →
  **Isolation ist Pflicht.**
**Optionen:** (A) output.external-Feeder wie oben, ~150 LoC Feeder +
~60 Renderer + ~40 Resolver (Callback-Probe für den Feeder-Pfad,
Blocking-Probe für portaudio — Probe-Modus MUSS zum Konsumenten
passen, Lehre aus dem Ausfall) + Tests + Doku ×4; ~6–8 h, ~1–1,5 Tage
mit Live-Fenster.  Exklusives KS ist für einen Sendeweg ein Vorteil
(bit-transparent, kein Windows-Mixer, keine Fremd-App kann
einspeisen).  Latenz ≈ Vorpuffer + buffer() (heute 2 s am Monitor-
Block; für Sendeweg auf ~0,5 s tunen).  (B) Engine-Pfad heilt nach
Reboot → evtl. plain output.portaudio via MME/DS wie beim Jabra;
unsicher, 5-min-Check nach Reboot.  (C) PortAudio/Liquidsoap neu bauen
→ No-Go (Zuverlässigkeit vor Modernität).
**Mess-Skripte:** Scratchpad `out_feeder*.py`, `ext*.liq`, `hang*.liq`.

### ✅ Boot-Race: LIQUIDSOAP startet parallel zu PLAYOUT und liest die alte .liq (erledigt 2026-09-07, abgehakt 2026-09-09)

**Erledigt (Operator-Bestätigung 2026-09-09):** der Boot-Fenster-Neustart
vom 2026-09-07 (`__main__`: ändert das Rendern die .liq in den ersten
zehn Minuten nach dem Boot, startet PLAYOUT RASTATIME-LIQUIDSOAP selbst
neu; bei Index-Adressierung des Main Output übersprungen) ist der hier
empfohlene „Boot-Fenster-Schutz".

**Status:** Defer — Design-Entscheidung nötig (gefunden 2026-09-03 beim
Tascam-Sendeausgang).  Kein akuter Blocker: der „Jetzt anwenden"-Knopf
löst es jederzeit auf, und der „Aktiv"-Anzeiger macht es sichtbar.
**Befund:** RASTATIME-PLAYOUT und RASTATIME-LIQUIDSOAP sind beide
StartMode=Auto, DelayedAutoStart=False, ohne Dienst-Abhängigkeit.
PLAYOUT rendert rastatime.liq erst Sekunden nach seinem Start (Django,
DB, API); Liquidsoap liest die Datei sofort beim Start → nach einem
Reboot läuft Liquidsoap mit dem VORHERIGEN Skript.  Jede Änderung, die
ein Re-Rendern braucht (Main Output, Stream-Outputs, Harbor, Hourly
Recording), wird durch einen Reboot also NICHT angewendet; PLAYOUT
loggt nur „RESTART the RASTATIME-LIQUIDSOAP NSSM service".
**Optionen (Trade-offs, vor Umsetzung mit Operator klären):**
1. NSSM: LIQUIDSOAP mit DelayedAutoStart oder Abhängigkeit von PLAYOUT
   — billig, aber nur ein Zeitpolster; die Render-Dauer ist nicht
   garantiert (DB-Start).  Kein echtes Handshake.
2. PLAYOUT startet LIQUIDSOAP selbst neu, wenn der Render-Inhalt sich
   beim Start geändert hat (`changed=True`) — deterministisch; Nachteil:
   ein automatischer Liquidsoap-Neustart ist genau die Aktion, die wir
   beim Speichern bewusst NICHT automatisch auslösen (Stream-Abriss).
   Beim Boot ist noch nichts on air → vertretbar, aber es braucht eine
   Schutzlogik (nur innerhalb der ersten Minute nach Boot, nie im
   laufenden Betrieb).
3. Liquidsoap wartet beim Start auf ein „Render fertig"-Signal (Datei-
   Marker/Health-Gate wie bei WORKER/PLAYOUT gegen die API) — sauberste
   Lösung, mehr Aufwand (NSSM-Wrapper-Skript).
**Empfehlung:** Option 2 mit Boot-Fenster-Schutz, ~2–3 h; vorher Go.
**Bis dahin (Betriebsregel):** Nach jedem Reboot Settings → Local Machine
→ „Aktiv"-Zeile prüfen; bei Abweichung einmal „Jetzt anwenden".

**Nachtrag 2026-09-05 (Beweis nach dem Reboot 11:15):** Instanz #1
startete 11:15:15 mit der .liq vom Vorabend (`device_id=18`), PLAYOUT
renderte 11:15:18 neu (`device_id=14`), Instanz #1 starb 11:15:22 an
„Blocking API not supported" (18 war inzwischen ein WDM-KS-Gerät),
NSSM startete Instanz #2 um 11:15:27 — die nun Index 14 = Realtek
öffnete (Endpoints erschienen zwischen Probe und Öffnen; siehe
„PortAudio-Geräteindex instabil").  Ohne den zufälligen Re-Render
wäre es eine Neustart-Schleife gewesen.  Die Empfehlung (Option 2 mit
Boot-Fenster-Schutz) steht; sie muss zusammen mit dem `device_name`-
Eintrag umgesetzt werden, sonst bleibt der Index-Drift.
**Umgesetzt 2026-09-05 (`1dbeb71`):** Option 2 — PLAYOUT ruft
`nssm restart RASTATIME-LIQUIDSOAP` selbst, wenn sein Render die .liq
innerhalb von 10 min nach dem Hochfahren geändert hat
(`liquidsoap_service.py`, `RASTATIME_LIQUIDSOAP_BOOT_RESTART=0`
schaltet ab).  Status damit 🟢.
**Nachtrag 2026-09-06 (`578e950`):** Das Gegenstück — PLAYOUT vor
LIQUIDSOAP — ließ den einmaligen `recording.stop`/Gate-Reset ins
Leere laufen (Sentinel-Datei wuchs).  Jetzt wiederholt der Scheduler
beides bis zu 90 s, bis Telnet antwortet; gilt auch nach dem Boot-
Fenster- und dem nächtlichen Neustart.

### 💡 Line-In: Kanalwahl auch im Library-Schnell-Editor (Option A)

**Status:** Idea — Operator-Entscheid 2026-09-01: „vorerst Option B,
eventuell später Option A".
**Kontext:** Es gibt zwei Line-In-Editoren: (1) den vollen Editor
unter Settings → Local Machine → Line-In Sources (seit `1f60295`;
inkl. Kanal-Picker, Priorität, Verwaltungstabelle) und (2) den
schlanken Library-Seiten-Editor (`linein/linein.phtml`, Name/Gerät/
Standardlänge/Beschreibung).  Option B (umgesetzt): der
Library-Editor zeigt einen Hinweis-Link auf den vollen Editor; neue
Einträge dort starten mit Kanälen 1/2 (`saveAction` lässt
`channel_mapping` bei PATCH unangetastet, defaultet bei POST).
**Option A (bei Umsetzung):** Kanal-Picker (wie in linein.js
`populateChannelSelect`) auch in `linein/linein.phtml` + `saveAction`
um `channel_mapping` erweitern.  ~1–2 h.
**Mitzunehmen:** LINE_IN.md trägt Alt-Drift aus der Frühzeit — §2/§5/
§6 referenzieren eine Seite „Settings → Line-In Library", die es
nicht (mehr) gibt (real: Library-Hauptmenü „Line Inputs" + Settings →
Local Machine); LOCAL_MACHINE.md §3 beschreibt eine
Input-Device-Checkbox-Liste, die die Seite nicht hat.  Bei
Option-A-Umsetzung das Kapitel in einem Zug sanieren (4 Sprachen).

### ✅ Latent: `HistoryService::getSqlTypes()` mappt DATETIME auf ungültigen PG-Cast (DONE 2026-09-10)

**Status:** Behoben 2026-09-10 (Arbeitsreihenfolge Punkt 4, `cdc8f0b`): Cast-String `timestamp`; Typnamen der ganzen Tabelle gegen die
Datenbank geprüft (`date`, `time`, `timestamp`, `text`, `boolean`, `integer`,
`float` gültig, `datetime` nicht).
**Ursprünglicher Befund:** Idea/Latent — heute harmlos, Fund der 2026-08-30er
Playout-History-Diagnose.
**Befund:** `getSqlTypes()` übersetzt `TEMPLATE_DATETIME` in den
Cast-String `'datetime'` — den Typ gibt es in PostgreSQL nicht
(korrekt wäre `timestamp`).  Harmlos, solange kein History-Template
ein eigenes DATETIME-Feld definiert (die Stock-Templates tun es
nicht); sobald eines angelegt wird, wirft der Feed-Query einen
SQL-Fehler.  Einzeiler-Fix, bei nächster Arbeit an
`HistoryService.php` mitnehmen.

### ✅ Smart Block speichern funktioniert nicht (DONE 2026-08-30, `5029a7c`)

**Status:** Behoben — Root Cause empirisch bewiesen (Standalone-Harness).
**Ursache (PHP-8-Klasse, nicht jQuery):** Eine Criteria-Zeile, die noch
auf ihrem „Select criteria"-Platzhalter steht, postet den Key `'0'` —
der nicht in der Criteria-Map liegt.  Auf PHP 7 humpelte der
Missing-Key-Zugriff als null + Notice durch und das Formular zeigte
danach den gewollten Fehler „You must select Criteria and Modifier";
auf PHP 8 knallt derselbe Zugriff in den non-nullable Return-Type von
`BlockCriteria::get()` → TypeError → HTTP 500.  Das Save-`$.post`
hatte keinen `.fail()`-Handler → Editor hing stumm am Spinner =
„Block wird nicht gespeichert".  Traf **jeden** Save mit unberührter
Criteria-Zeile.
**Fix:**
- `Criteria.php`: `BlockCriteria::get()` liefert für unbekannte Keys
  einen neutralen Platzhalter → die freundliche Validierung greift
  wieder statt des 500ers.
- `Block.php`: etc-Feld-Reads in `saveSmartBlockCriteria()`
  null-coalesced — die Methode DELETEt erst alle gespeicherten
  Kriterien und insertet dann neu; ein TypeError mittendrin
  vernichtete die Kriterien des Blocks endgültig (Datenverlust-Guard).
- `spl.js`: Save-`$.post` hat jetzt einen `.fail()`-Handler (meldet
  HTTP-Status statt stumm zu hängen).
**Rest-Check (offen, klein):** ein Save-Roundtrip im eingeloggten
Browser (unberührte Zeile → Validierungsfehler; echte Kriterien →
gespeichert) — Operator-Sichtprüfung genügt.

### ✅ Analytics: Listener Stats + Show Listener Stats sammeln keine Daten (DONE 2026-08-30, `00ce768`)

**Status:** Behoben — gebaut wie unten evaluiert, mit einer Abweichung:
die Poll-Liste kommt aus den live `cc_pref stream_output_N`-Settings
(inkl. Admin-Creds) statt aus icecast.xml — damit folgt der Collector
Stream-Änderungen ohne Neustart.  E2E bewiesen (2 Test-Listener →
exakt 1/1/0 in `cc_listener_count`); Details im ✅-Eintrag
„Listener-Statistik zeigt keine Daten" oben.  Ursprüngliche
Evaluierung darunter als Referenz belassen:
**Evaluiert:** 2026-05-29 (Operator-Wunsch).
**Operator-Priorität:** Low.  Listener Stats wichtiger als Show
Listener Stats.

**Symptom:** Unter ANALYTICS → "Listener Stats" + "Show Listener
Stats" ist nur die Date-Range-Auswahl bedienbar, sonst bleibt alles
leer (kein Chart, keine Tabelle).

**Diagnose (Anzeige-Kette intakt, Daten-Sammlung gebrochen):**
Controller (`ListenerstatController`), Model (`ListenerStat`), Views,
flot-Chart-JS und der API-Endpoint (`ApiController::pushStreamStatsAction`
→ `insertDataPoints`) funktionieren.  `cc_listener_count` hat aber
**0 Zeilen** → leeres JSON → leerer Graph.  Drei Brüche:

1. **StatsCollectorThread läuft nicht.**  Wird nur in der verwaisten
   `backend/playout/rastatime_playout/main.py` gestartet; der aktive
   Entry-Point `__main__.py` (`python -m rastatime_playout`) kennt ihn
   nicht (0 Referenzen).
2. **Output-Quelle leer.**  `StatsCollector.collect()` liest
   `config.stream.outputs.merged` aus rastatime.conf, dort
   `outputs: icecast: []`.  Beim Liquidsoap-Cutover (Phase D) wanderte
   die Output-Config nach cc_pref + rastatime.liq.
3. **Admin-Passwort fehlt.**  Der Collector pollt Icecast
   `/admin/stats.xml` und braucht das Icecast-**Admin**-Passwort
   (nicht das Source-Passwort, das Liquidsoap zum Pushen nutzt) —
   aktuell nirgends für den Collector verdrahtet.

**Was gebaut werden müsste:**
- `StatsCollectorThread` in `__main__.py` starten (~3-5 Zeilen).
- Output-Quelle umstellen: Icecast `/admin/stats.xml` direkt pollen
  mit Admin-Creds aus icecast.xml/config — unabhängig von der leeren
  rastatime.conf-Output-Liste.
- Admin-Passwort-Config-Read.
- Show Listener Stats: baut auf denselben cc_listener_count-Daten
  (JOIN cc_show_instances) — funktioniert fast automatisch sobald
  Listener Stats Daten liefert; nur Tabellen-View prüfen.

**Aufwand:** Listener Stats ~150-250 LoC + Tests (~1 Tag);
Show Listener Stats ~50 LoC zusätzlich (~0.5 Tag).
**Vorbedingungen:** (1) Live-Betrieb aktiv, (2) erste echte Listener
(sonst nicht testbar — ohne Hörer keine Daten), (3) Hardware-Migration
durch (auf stabiler Plattform reparieren).
**Risiko Live-Betrieb:** Sehr niedrig — Collector ist ein Read-Only-
Beobachter neben dem Stream; kein Eingriff in Playout/Recording/Output.

### ✅ Liquidsoap clock.assign_new wrapped alle Outputs in portaudio_clock (DONE 2026-05-28 — C5-Side-Fix)

**Status:** DONE — bus-split via `buffer(buffer=0.5, bus)` als asynchrone
Clock-Bruecke implementiert (Task #108).  Phase-D-Defer hat sich erledigt
weil der C5-Reality-Test 2026-05-28 01:25 zeigte dass die clock.assign_new-
allein-Variante NICHT reicht: PortAudio underflow crashte trotzdem das
ganze Liquidsoap (Output underflowed → Shutdown started, ~5s NSSM-Restart
mitten in einer aktiven Recording).  Der echte Bus-Split via buffer() ist
die canonical Liquidsoap-Loesung, jetzt im Renderer + Test gesichert.
Trade-off: lokales Monitor-Speaker laeuft 500 ms hinter Stream/Recording.

**Festgestellt:** 2026-05-27 (Phase-C4 Reality-Test).
**Behoben:** 2026-05-28 (Phase-C5 Reality-Test, Renderer-Edit in
`liquidsoap_config.py::_render_local_output_block`).

---

### ✅ Liquidsoap Latency-Catchup unter System-Last verliert Recording-Audio (Phase-D) — CLOSED 2026-09-16

**Geschlossen 2026-09-16 (Arbeitsreihenfolge Punkt 9, Bedingung vom
09.09. erfüllt):** Catchups pro Tag aus allen Liquidsoap-Logs seit dem
01.09.: 02.–05.09. 100.000–162.000 (die `sync="cpu"`-Uhr, behoben 05.09.),
06.09. 6, 08.09. 10, 10.09. 4, 11./12.09. je 2, seit 13.09. keine.  Die
24/7-Aufnahme vom 16.09. (erster voller Tag nach dem Storage-Umbau) hat
Stundendateien von 3599,9–3600,1 s (11, 13, 14, 15 Uhr); die durch
Einstellungs-Neustarts geteilten Stunden 12 und 16 summieren sich auf
3599,2 bzw. 3599,0 s (≈ 1 s Neustart-Lücke, kein Catchup-Verlust).  Die
Ursache von Mai/Juni (7 min Verlust bei 96 Catchups/h) war die alte
Hardware plus die Uhr-Konfiguration; beides ist weg.  Wieder öffnen,
wenn eine Stundendatei ohne Neustart unter 3595 s fällt.

**Beobachtung bis 2026-09-15 (Operator-Go 2026-09-09):** die Catchups
(„We must catchup") liefen am 2026-09-04 81.222-mal, am 2026-09-08
fünfmal, am 2026-09-09 gar nicht — der Auslöser ist mit den Änderungen
vom 05.09. weg.  Bleibt es bis 15.09. dabei, wird der Punkt geschlossen.
**Status:** Defer — funktional kein Showstopper, aber Recording-Loss-Risk
unter Spitzenlast.
**Festgestellt:** 2026-05-28 (C5 Burn-In #2).

**Symptom:**
Im 6-Stunden-Burn-In (02:48 - 10:05) waren 5 von 6 Shows mit
99-100 % Recording-Duration korrekt. Eine 60-min-Show (06:00-07:00)
landete bei 88.2 % (3173 von 3600 s = 7 min Audio verloren).

Korrelation: Liquidsoap-Log zeigt `Latency is too high: catchup N.NN s`
Warnungen mit folgender Häufigkeit pro Stunde:
- 04: 28  /  05: 21  /  06: **96**  /  07: 72  /  08: 21

Peak in der Stunde wo die Show 7 Minuten verlor. Zusätzlich
1 Telnet-Timeout (Pypo → Liquidsoap) um 06:11:45 — Liquidsoap war
zu beschäftigt mit Catchup um den `scheduled.push` Befehl
rechtzeitig zu beantworten. Pypo hat sich nach dem Timeout
sauber erholt (kein Folge-Error).

**Realer Datenpunkt (2026-06-06, erster 24/7-Recorder-Live-Test):** Im
11-h-Test (23:00–10:00) waren fast alle Stunden-Dateien exakt 60 min;
einzig die 00:00-Datei verlor ~5 min (55:01), die 23:00-Datei war die
erwartete Teil-Erststunde (57:31).  Operator korreliert den 00:00-Verlust
mit HW-Überlast durch komplexe Schaltungen um Mitternacht (HW-Tausch steht
unmittelbar bevor).  Bestätigt: das Symptom betrifft auch den **24/7-
Recorder** (zweiter `output.file` auf demselben Bus), nicht nur Per-Show —
selbe vermutete Ursache (Catchup unter Last).  Nach HW-Tausch erneut prüfen.

**Hypothesen:**
- System-Last-Quelle: Hintergrund-Disk-I/O (Backup? Indizierung?
  Windows-Update?), oder anderer Process (Bitdefender-Scan?)
- Liquidsoap-Pipeline-Tuning: Frame-Size, Buffer-Größen,
  Threading-Settings könnten Catchup-Latenz reduzieren
- output.file selbst könnte Mit-Verursacher sein (synchroner Disk-
  Write blockt Bus)

**Diagnose-Skript für Phase-D:**
- 24h Burn-In MIT zusätzlicher Last-Probe (perfmon-Logging
  parallel zu burnin2_snapshots: CPU%, Disk-I/O, Memory-Pressure)
- Cross-Reference: korrelieren Catchup-Events mit System-Metriken?
- Falls Disk-I/O der Schuldige: output.file separat per
  clock.assign_new vom Bus isolieren (analog zur PortAudio-Lösung)

**Workaround bis dahin:**
- Nichts. 60-min-Show-Recordings unter Spitzenlast sind potentiell
  unvollständig. 10-min-Show-Recordings sind in der Praxis stabil
  bei 99-100 %.

**Aufwand:** ~4-8 h für Diagnose, danach 1-3 d Fix je nach Root-Cause.

---

### ✅ Per-Track Crossfade-Entscheidung basierend auf Track-Länge — ERSETZT 2026-09-27

**Status:** ✅ Erledigt 2026-09-27 durch das Titel-Attribut „Exclude from
Crossover" (Edit Metadata; Operator-Entscheid: kein Längen-Schwellwert,
sondern eine Markierung je Titel).  Der markierte Titel spielt vollständig,
Nachbarzeilen ohne Crossfade-Versatz.  Historie darunter.

**Ursprünglicher Status:** Defer — Phase-D-Polish.
**Evaluiert:** 2026-05-28 (Phase-D Stück-B Operator-Wunsch).
**Operator-Vision (klare Spezifikation):**

> "Für alle Tracks < 30 s gilt IMMER kein (0.0 s) Crossfade,
> Fade-In oder Fade-Out.  Für alle Tracks ≥ 30 s kann man die
> Einstellung unter SETTINGS → GENERAL vornehmen."

**Aktueller Stand (2026-05-28 nach Phase-D Stück-B):**
- Globaler Default `crossfade(fade_in=0.0, fade_out=0.0)` (commit X)
  = hart-cut für ALLE Tracks. Sicher dass jeder Track zu 100 %
  spielt, aber Music-zu-Music-Übergänge sind abrupt.
- Crossfade-Duration weiterhin via env-var
  `RASTATIME_LIQUIDSOAP_CROSSFADE_SECONDS` (default 1.0).

**Was gebaut werden müsste:**

1. **Per-Track fade-Decision** — über Pypo's `_build_annotate_uri`
   eine Liquidsoap-Metadata-Annotation, die der crossfade-Operator
   pro Track liest:
     - Tracks `(cue_out - cue_in) < 30 s`: `liq_cross_start_duration="0.0"`
       + `liq_cross_end_duration="0.0"`  (separat, NICHT die
       zusammenfassende `liq_cross_duration` — das hat Phase-D
       Stück-B-Iteration 2026-05-28 silenced statt no-fade'd).
     - Tracks `≥ 30 s`: keine Annotation, Liquidsoap nutzt das
       globale fade_in/fade_out (= cc_pref settings, siehe unten).

   Vorbedingung: lokales Liquidsoap-Test-Setup mit echten Files
   (5-s-Jingle + 60-s-Music + per-track Annotations) bauen, um
   zu verifizieren dass `liq_cross_start/end_duration="0.0"` wirklich
   "no fade" macht und nicht "skip track".

2. **Frontend-Settings funktional machen** (siehe separates BACKLOG-Item
   "Frontend-Settings Default Fade In / Out / Crossfade Duration"):
   die GLOBAL fade_in/fade_out Werte für Tracks ≥ 30 s sollen aus
   cc_pref (Settings → General → Default Crossfade Duration / Default
   Fade In / Fade Out) gelesen werden, nicht aus env-var.  Bei
   Settings-Save: re-render rastatime.liq + Pypo signal-restart.

**Aufwand:** ~6-10 h gesamt:
- ~2 h Liquidsoap lokaler Test-Setup + Verify start/end_duration-Semantik
- ~2 h Pypo `_build_annotate_uri` + Tests
- ~3-4 h Frontend-Setting-Wiring (cc_pref-Reader + render-Hook)
- ~1 h Doku-Updates

**Vorbedingungen:**
- Phase E + F idealerweise durch (damit auch Webstreams/Line-Inputs
  per cue_in/cue_out durch den gleichen Mechanismus laufen)
- Phase D Live-Betrieb stabil ohne kritische Bugs

**Workaround heute (2026-05-28):**
Operator akzeptiert globale hard-cuts.  Kurze Jingles spielen zu
100 %; Music-zu-Music ist hart aber click-frei (kein audible
gap, nur kein smooth fade).

---

### ✅ Frontend-Settings "Default Fade In / Out / Crossfade Duration" wieder funktional machen — ERLEDIGT 2026-09-27

**Status:** ✅ Erledigt 2026-09-27: „Default Track Crossfade Duration" und
„Default Show Crossfade Duration" wirken (cc_pref primär, env-Fallback,
Einstellungs-Neustart per Fingerprint); die wirkungslosen Fade-In/Out-Felder
sind ausgeblendet statt reanimiert (Operator-Entscheid).  Historie darunter.

**Ursprünglicher Status:** Defer — Operator-Wunsch 2026-05-28, kein akuter Blocker.
**Evaluiert:** 2026-05-28 (Phase-D Stück-B-Iteration).
**Operator-Wert:** Mittel — bessere UX (Settings statt env-var-Bearbeitung).

**Aktueller Stand:**
- **Default Fade In (s)** und **Default Fade Out (s)** in
  Settings → General Preferences werden vermutlich beim
  Schedule-Build/Play noch nicht verwendet (Upstream-Erbe;
  Liquidsoap-Engine ignoriert sie).
- **Default Crossfade Duration (s)** wird aktuell durch die
  env-var `RASTATIME_LIQUIDSOAP_CROSSFADE_SECONDS` am
  RASTATIME-PLAYOUT NSSM-Service kontrolliert (default 2.0,
  jetzt operator-gesetzt auf 1.0).  Das Frontend-Setting wird
  ignoriert.

**Was gebaut werden müsste:**
1. Pypo: in `__main__.py` oder `liquidsoap_config.py` die env-var
   als Fallback behalten, aber primary-source soll das cc_pref
   sein (analog zu wie stream-outputs aus cc_pref gelesen werden).
2. Bei Settings-Save: Pypo `reload_outputs` oder ähnlicher Mechanismus
   triggert .liq re-render + Liquidsoap-restart (optional;
   einfacher: Operator restartet manuell).
3. Fade-In/Out: in Pypo's Track-push-annotate-string als
   `fade_in="N"` / `fade_out="N"` mit-geben (Liquidsoap kann
   diese annotations).

**Teil-Erledigung 2026-09-04:** Punkt 1 (Crossfade-Setting als
primäre Quelle, Env-Var als Fallback) ist mit Paket 2 umgesetzt
(`eabf798`).  Offen bleiben Punkt 2 (Re-Render-Hook beim Speichern —
heute: „Jetzt anwenden" in Local Machine) und Punkt 3 (Fade-In/Out).

**Aufwand:** ~3-4 h für Crossfade-Setting + Re-Render-Hook;
~1-2 h für Fade-In/Out.

**Vorbedingung:** Frontend-Setting muss Operator-Permission haben
(Admin only — UI ist da, nur Backend-Wiring fehlt).

---

### ✅ Sendung verschieben rundet die Zeilen auf ganze Sekunden (festgestellt 2026-10-01, DONE gleichen Tags)

**Status:** Behoben 2026-10-01 (`c7b5192`, Operator-Go gleichen Tags):
`updateScheduleStartTime()` verschiebt per SQL-Intervall (Mikrosekunden
bleiben), `moveItem()` legt die Quell-Sendung nach `removeGaps()` per
`calculateCrossfades()` neu aus.  Probe an einer temporären 10-min-Instanz
(±600 s): 5/5 Zeilen mit Bruchteilen, 0 Abweichungen, Rückweg byte-gleich
zum Build — Details CHANGELOG 01.10.

**Befund:** Bei der Live-Probe der exakten Autoloading-Befüllung
(`cdc4689`, Instanz 2224 „testautoloading") war der Slot nach dem Build mit
0,0 s Rest ausgelegt.  Nach dem Verschieben der Sendung (10:40 → 10:50 →
11:00, Bearbeiten-Dialog) blieb die Kette intakt, der Rest wuchs aber auf
1,0 s: die Zeilen lagen auf ganzen Sekunden (Outro-Zeile 11:59:40 bis
11:59:59, PLAY 11:59:40,05 / STOP 11:59:59,06).  Hörbar war nichts — das
Outro lief bis zur Sendungsgrenze durch, und `show/old` übergab um
12:00:00,06 an die nächste Sendung.

**Ursache:** `Application_Service_SchedulerService::updateScheduleStartTime()`
(`services/SchedulerService.php:49`) verschiebt die Zeilen über die
Propel-Setter `setDbStarts()/setDbEnds()`, die auf `Y-m-d H:i:s` kürzen.
Beide Verschiebe-Pfade laufen dort durch: der Bearbeiten-Dialog
(`ShowService` → `instanceIdsForScheduleUpdates`) und das Ziehen im
Kalender (`CalendarService::moveShow()`).  `calculateCrossfades()` hat
dasselbe Problem am 2026-09-27 für die Auslegung gelöst (Raw-SQL mit
`DEFAULT_MICROTIME_FORMAT`, `models/Scheduler.php:790`), läuft nach dem
Verschieben aber nicht.

**Fix-Skizze:** Die `foreach`-Schleife durch ein einziges
`UPDATE cc_schedule SET starts = starts + :diff::INTERVAL, ends = ends +
:diff::INTERVAL WHERE instance_id IN (...)` ersetzen — Timestamp-Arithmetik
in PostgreSQL behält die Mikrosekunden, und die Zeilen bleiben exakt so
zueinander, wie der Build sie ausgelegt hat.  Danach prüfen, ob
`removeGaps()` (`models/Scheduler.php:846`) noch über die Setter speichert.
Probe: Test-Sendung bauen, verschieben, `ap_fill_test.php --plan` bzw. die
`cc_schedule`-Zeilen vor/nach dem Verschieben vergleichen (Rest muss 0,0 s
bleiben).

---

### ✅ Speicherzuwachs der Liquidsoap-Hauptinstanz eingrenzen (≈ 8 MB/h im Leerlauf, festgestellt 2026-09-15) — (a) weiche Grenze 2560 MB gesetzt 2026-10-28, (b) Ursachensuche 🟡 Defer

**Stand 2026-10-28 (Auswertung der Playout-Logs 16.–28.10., Operator-Go (a) mit 2560 MB):**
Der Zuwachs hängt am Programm, nicht an der Laufzeit: ruhige Tage mit wenigen Titeln 8–10 MB/h,
volle Musiktage (350–410 abgespielte Titel) 16–19 MB/h, Spitzen in den musiklastigen Stunden.
Startwert nach Neustart ≈ 1000 MB (davon ≈ 900 MB Stereo Tool, seit 2026-10-02).  Die weiche Grenze
1536 MB war damit nach ≈ 30 h erreicht → Speicher-Neustart faktisch jede zweite Nacht um 04:00
(21.10., 27.10.); `RESTART_EVERY_DAYS=7` kam nie zum Zug.  Real belegt: 483 MB Working Set bei
1509 MB Private Bytes, 16 GB RAM (6,6 GB frei).  **(a) umgesetzt:** `RASTATIME_LIQUIDSOAP_RESTART_AT_MB=2560`
per `nssm set AppEnvironmentExtra` am PLAYOUT-Dienst (alle bestehenden Einträge wiederholt), harte
Grenze 3072 unverändert; wirksam seit PLAYOUT-Neustart 17:57 (Umgebung des Prozesses geprüft) → Neustart etwa jede vierte
Nacht.  Folge-Einstellung: Dashboard-Banner `RASTATIME_LIQUIDSOAP_MEMORY_WARN_MB=2816` (Vorgabe 2048 läge unter der neuen
weichen Grenze und stünde den letzten Tag vor jedem Neustart), gesetzt 2026-10-28, wirksam seit PLAYOUT-Neustart 18:02
(Prozess-Umgebung geprüft); erster Grenz-Neustart mit der neuen Grenze voraussichtlich 31.10. 04:00.  Manual LOCAL_MACHINE ×4 ergänzt.  **(b) Defer:** Ursache je Titel (Decoder, Cross-Puffer,
R128-Gain, ICY-Block, Telnet-Kommandos je Titel à 17 Selects) nur im Replikat eingrenzbar (4–6 h,
Ergebnis offen); Vorbedingung: die Replikat-Messung aus dem Upgrade-Item zeigt, dass das Leck auch
mit OCaml 5 bleibt — sonst erledigt sich (b) mit dem Upgrade.

**Status (bis 2026-10-28):** Idee / Untersuchung, kein Handlungsdruck — der geplante Neustart
greift bei 1536 MB im 04:00-Fenster, beim heutigen Zuwachs etwa alle 6 Tage.
**Vorbedingung:** Operator-Go; sinnvoll erst, wenn das Neustart-Intervall über
etwa 6 Tage steigen soll.

**Befund (Speicherwoche, Instanz seit 2026-09-14 10:43):** 103 MB nach dem
Start, 155 MB nach 5,1 h, 301 MB nach 21,3 h, 333 MB nach 24,4 h.  Über Nacht
(2026-09-14 15:50 bis 2026-09-15 08:00: ein Webstream-Slot, keine Titel, keine
DJs, keine Telnet-Verbindungen) +146 MB in 16,2 h, also ≈ 8,5 MB/h im
Leerlauf; dazu ≈ 7–12 MB je Webstream-Slot.  Gemessene Basis am 2026-09-10:
≈ 5 MB/h.  Das Wachstum kommt vermutlich in Stufen (OCaml-Heap), kurze
Messfenster streuen stark.

**Ausgeschlossen:** die Main-Output-Brücke (Replikat 2,8 h auf dem
Realtek-Ausgang: `buffer`, `buffer.adaptative` und `buffer.adaptative(
resample=false)` jeweils flach, die adaptiven Varianten einmalig +38 MB) und
das Telnet-Leck (keine Verbindungen über Nacht).

**Kandidaten:** der Harbor-Accept-Loop (Unix.select-Leck des Windows-Builds),
der `bus.on_frame`-Rückruf des Webstream-Wächters (50 Aufrufe/s), der
ICY-Block (`metadata.map` auf dem Bus), Heap-Wachstum ohne Leck.

**Vorgehen, falls gewünscht:** Replikat mit dem Produktionsskript (Test-Mounts,
eigener Telnet-Port), Blöcke einzeln abschalten, Speicher alle 10 min messen;
`C:/Temp/optd/bridge_mem_compare.py` als Vorlage.
**Umgesetzt 2026-09-15 (Operator-Go „günstige Mitte", `ac20f02`):** der Preflight-Scan loggt alle 15 min den Speicher der
Hauptinstanz mit Zuwachs und Rate seit der ersten Messung (`grep "Liquidsoap
memory" logs/playout-stdout.log`).  Die Ursachensuche selbst bleibt Idee.

### ✅ Liquidsoap stirbt beim Wiederöffnen des Tascam-Ausgangs nach Pufferleerlauf (festgestellt 2026-09-14, DONE 2026-09-14)

**Status:** Erledigt 2026-09-14 (Operator-Go Variante B, `9b0aa3e`):
`output.portaudio(fallible=false, …, mksafe(…))`, Brücke `buffer.adaptative`
mit höchstens 0,1 % Tempoanpassung, abschaltbar per
`RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_ADAPTIVE=false`.  Aktiv seit 2026-09-14 10:43 (Operator-Neustart PLAYOUT und LIQUIDSOAP,
Tascam-Session bestätigt).  Beobachten: nach dem Start kein
`[portaudio_safe:3] Switch to safe_blank.` und kein `Buffer emptied` mehr,
keine Main-Output-Warnung.  3-h-Dauertest beider Brücken auf dem
Realtek-Ausgang (Stille, `C:/Temp/optd/bridge_probe.py soak`): kein Leerlauf,
kein Stopp; dort ist die Drift klein und läuft in die Gegenrichtung (der
Puffer wächst um ≈ 0,2 s in 3 h), `estimated()` blieb konstant bei 2,002 s —
die Driftkorrektur selbst ist damit nicht belegt.  **Nachweis in Produktion
2026-09-15 08:00:** 21 h nach der Aktivierung kein Leerlauf (nur die
Umschaltung beim Start), kein Neustart, keine Gerätefehler, keine
Main-Output-Warnung.  Bisher lief der Puffer spätestens 12 h nach dem Start
leer (gemessen 5–12 h) — die Driftkorrektur wirkt
(`C:/Temp/optd/bridge_night_check.py`).  Nicht durch die
Stream-Metadaten verursacht: das Muster besteht seit 2026-09-07.

**Befund:** Läuft der 2-s-Puffer vor `output.portaudio` leer
(`[buffer.producer] Buffer emptied`, `portaudio_clock` wechselt in den
„non self-sync mode"), stoppt der Ausgang (`fallible=true`) und öffnet das
Gerät beim Wiederanlaufen neu.  PortAudio kennt nur die Geräteliste vom
Prozessstart.  Hat Windows seitdem einen Endpunkt entfernt (vermutlich wie
bei der Nacht-Neustart-Schleife 2026-09-06/07 der Display-Audio-Endpunkt
beim Display-Schlaf), zeigt der per Name aufgelöste Index ins Leere:
`Unanticipated host error 2 in open_device: A device ID has been used that
is out of range for your system` → `Invalid_argument("option is None")` im
Clock-Thread → Prozessende mit Exit-Code 2 → NSSM startet nach 5 s neu.

| Leerlauf | Wiederöffnen | Folge |
|---|---|---|
| 2026-09-07 21:44:12 | Geräte-ID ungültig | Neustart 21:44:20 |
| 2026-09-08 20:22:44 | Geräte-ID ungültig | Neustart 20:22:52 |
| 2026-09-09 16:36:39 | Geräte-ID ungültig | Neustart 16:36:47 |
| 2026-09-10 03:06:42 | ok | — |
| 2026-09-10 21:38:11 | ohne Fehler, falsches Gerät | Main-Output-Warnung bis 12.09. 04:14 |
| 2026-09-12 15:43:06 | ok | — |
| 2026-09-14 03:51:21 | Geräte-ID ungültig | Neustart 03:51:29 |

**Auswirkung 2026-09-14 03:51 (nichts geplant):** die drei Icecast-Mounts
~6 s ohne Quelle (die Standby-Mounts waren verbunden), Tascam ~10 s stumm.
PLAYOUT hat den Neustart erkannt und `recording.stop`, die Gates und die
Stream-Metadaten neu gesetzt; Preflight danach ohne Warnung.  Während einer
Sendung wäre das ein hörbarer Aussetzer, und laut Code setzt PLAYOUT den
laufenden Datei-Titel danach nicht fort (Wiederaufnahme mit Sprung gibt es
nur nach einem DJ-Ende); der Rest fehlt bis zum nächsten Titel-Timer.

**Stiller Fall, belegt:** Nach dem Reboot am 10.09. startete Liquidsoap um
13:28:15 mit einer kurzen Geräteliste (Tascam = PortAudio 3 [MME]).  Beim
Wiederöffnen um 21:38:11 zeigte der veraltete Index auf ein anderes Gerät:
kein Fehler, aber die Preflight-Prüfung meldete ab 21:43 im Dashboard
(Schwere error) „Liquidsoap plays its Main Output to …, not to
'Tascam-Lautsprecher (US-16x08)'" bis zum Nacht-Neustart am 12.09. 04:01 —
rund 30 h ohne Liquidsoap-Ton am Tascam.

**Evaluierung 2026-09-14:**
- *Ursache der Leerläufe:* Drift zwischen Tascam-Takt und Haupt-Uhr.  Der
  2-s-Puffer ist nach 10–12 h leer (≈ 50 ppm); das ergibt etwa zweimal am
  Tag eine Lücke von ~2 s am Tascam, auch ohne Absturz.
- *Listenwechsel:* Tagsüber rendert PLAYOUT den Tascam als PortAudio 7 [MME]
  (Display-Audio des DELL-Monitors vorhanden), nachts als 6, direkt nach dem
  Reboot am 10.09. als 3.  Alle vier Abstürze: Start mit langer Liste,
  Leerlauf bei ausgeschaltetem Bildschirm (Kernel-Power 566, Abschaltung
  nach 15 min).
- *Laufzeitversuche* (`C:/Temp/optd/probe_p1..p4.liq`, Realtek-Gerät, Stille,
  Erzeuger 4 s abgeschaltet): die heutige Form stoppt den Ausgang und startet
  ihn neu (= Wiederöffnen).  Mit `mksafe` und `fallible=false` läuft der
  Ausgang durch, ohne Neustart, und bleibt self-sync.
  `buffer.adaptative(limit=1.001)` läuft auf dem Windows-Build zusammen mit
  `clock.assign_new`, Füllstand stabil bei ~2,0 s.  Ohne `mksafe` lehnt
  Liquidsoap `fallible=false` beim Start ab („That source is fallible");
  `--check` erkennt das nicht.
- *Optionen:* (A) `mksafe` + `fallible=false`: kein Wiederöffnen mehr, die
  Lücke von ~2 s alle ~12 h bleibt.  (B) A + `buffer.adaptative` mit enger
  Geschwindigkeitsgrenze (0,1 %), per Umgebungsvariable abschaltbar: auch
  keine Lücken mehr; die Funktion ist in 2.4.4 als experimentell markiert.
  (C) Display-Audio des DELL-Monitors in Windows deaktivieren (Operator):
  weniger Listenwechsel, deckt Reboot und USB-Geräte nicht ab.  (D) Eine
  Einstellung für nicht tödliche Streaming-Fehler gibt es in 2.4.4 nicht.
  (E) Externer Feeder statt PortAudio: zu groß für das Problem.
- *Empfehlung:* Go für B (enthält A); C optional.  Aufwand ~3–4 h plus
  Beobachtung über mindestens einen Tag; Aktivierung per PLAYOUT- und
  LIQUIDSOAP-Neustart.  Vor `RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS=7`
  umsetzen, weil längere Laufzeiten mehr Leerläufe bedeuten.

**Belege:** `logs/liquidsoap.log` (grep `Buffer emptied|out of range|LOG START`),
`logs/liquidsoap-stderr.log` (`Fatal error: exception Invalid_argument`),
Windows-Anwendungsprotokoll, Quelle `nssm`, Ereignisse 1013/1014 (Exit-Code 2,
Aktion Restart).  PLAYOUT selbst lief durch; Item 11 (NSSM-Resilience)
betrifft PLAYOUT und ist davon nicht berührt.

### ✅ Pypo-NSSM-Service-Resilience untersuchen (Phase-D-Beobachtung) — CLOSED 2026-09-16

**Geschlossen 2026-09-16 (Arbeitsreihenfolge Punkt 11, Bedingung vom
09.09. erfüllt):** `playout-stdout.log` seit dem 09.09.: 20 Zeilen
„RASTATIME-PLAYOUT: running" gegen 20 „shutdown requested", jede
„running"-Zeile folgt auf einen angeforderten Shutdown (alle Neustarts
waren Operator-Neustarts nach Commits); über das ganze Log 55 gegen 54
(die Differenz ist der erste Start des Logs).  `playout-stderr.log` enthält
nur die fünf `NameError`-Tracebacks der Entwicklung vom 10.09. (behoben
in `fec9df9`), nichts Neues.  Die Untersuchungsschritte unten bleiben als
Rezept, falls PLAYOUT je wieder ungeplant fehlt.

**Beobachtung bis 2026-09-15 (Operator-Go 2026-09-09):** im gesamten
`playout-stdout.log` stehen 39 Starts gegen 38 angeforderte Shutdowns,
also höchstens ein ungeplanter Neustart seit Mai und keiner in den
letzten Wochen (die letzten fünf Starts waren Operator-Neustarts am
08./09.09.).  Passiert bis 15.09. nichts, wird der Punkt geschlossen.
**Status:** Defer — bei nächstem Auftreten Logs sammeln, dann analysieren.
**Festgestellt:** 2026-05-28 (Phase-D Stück-B-Start).

**Symptom:**
Operator hat festgestellt dass `RASTATIME-PLAYOUT` (Pypo) als
NSSM-Service nicht lief, obwohl er nicht manuell gestoppt wurde.
Konsequenz: source_switcher pollt nicht → DJ-Source-Connect via
Liquidsoap-Harbor wird zwar von Liquidsoap detected, aber Pypo
meldet keinen Source-Switch an Backend → kein rotes On-Air-Light
im Dashboard, kein Recording-Hook, kein notify-media-item-start-play.

**NSSM-Config-Status (geprüft 2026-05-28):**
- `AppExit Default = Restart` ✓
- `AppRestartDelay = 5000` ms ✓
- Service-Auto-Start: ✓

**Mögliche Ursachen bei nächstem Auftreten zu prüfen:**
- Pypo-Crash mit env-var-Fehler beim Liquidsoap-Engine-Init
  (z. B. Liquidsoap-Telnet nicht erreichbar bei kalt-Boot →
  ConnectionError → Crash)
- Mehrfacher Crash → NSSM-Throttle (Default: nach 5 Restart-
  Versuchen in 60 s pausiert NSSM den Auto-Restart)
- Race beim Boot: Liquidsoap-Service startet später als Pypo,
  Pypo crashed beim ersten Telnet-Versuch, NSSM-Throttle greift

**Untersuchung beim nächsten Auftreten:**
```powershell
# NSSM-Reset, falls Throttle aktiv:
nssm reset RASTATIME-PLAYOUT

# Pypo-stderr für die Crash-Zeit
Get-Content C:\rastatime\logs\playout-stderr.log -Tail 50

# NSSM-Stop-Reason
Get-WinEvent -LogName System -MaxEvents 100 |
    Where-Object { $_.ProviderName -match "Service Control Manager" -and
                   $_.Message -match "RASTATIME-PLAYOUT" } |
    Format-Table TimeCreated, Id, LevelDisplayName, Message -Wrap
```

**Mögliche Fixes:**
- NSSM-Service-Dependency auf RASTATIME-LIQUIDSOAP setzen
  (Pypo startet erst NACH Liquidsoap)
- Pypo-Constructor: ConnectionError beim initial recording.stop
  bereits abgefangen, aber engine-init könnte separat crashen —
  hier defensive try/except prüfen
- Telnet-Retry beim Pypo-Init mit exponential-backoff (5 Versuche
  über 30 s) bevor Crash

**Workaround bis untersucht:** Operator prüft regelmäßig
`Get-Service RASTATIME-PLAYOUT`, startet manuell falls down.

---

### ✅ PowerShell `NativeCommandError`-Noise beim Pypo-Start (DONE 2026-08-30, `88e1071`)

**Status:** Behoben — Root Cause war präziser als unten vermutet:
**kein** `print(file=sys.stderr)` in `soundcard/apps.py`, sondern das
Django-`LOGGING`-Dict in `settings/_internal.py`: der Console-
`StreamHandler` defaultete auf **stderr**, und `propagate: True` ließ
jede Zeile zusätzlich über playouts Root-`basicConfig` laufen →
Doppel-Emission, wovon die stderr-Kopie in PowerShell als roter
`NativeCommandError` erschien.  Fix: Handler auf `ext://sys.stdout`,
`propagate: False`, Formatter mit Timestamp/Level angeglichen.
Live verifiziert: die Soundcard-Zeile erscheint genau einmal,
getimestampt, auf stdout.  Ursprüngliche Analyse darunter als
Referenz belassen:
**Festgestellt:** 2026-05-26 (Phase-C8 Reality-Test).

**Symptom:**
Wenn Pypo manuell aus PowerShell mit `2>&1 | Tee-Object …` gestartet
wird, kommt für die `INFO Soundcard manager registered ...` Zeile ein
roter PowerShell-Stack-Trace:
```
C:\rastatime\.venv\Scripts\python.exe : INFO Soundcard manager registered ...
    + CategoryInfo          : NotSpecified: (...) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError
```

**Root cause:**
`rastatime_api.soundcard.apps.SoundcardAppConfig.ready()` schreibt direkt
auf **stderr** (per `print(..., file=sys.stderr)` oder ähnlichem
Django-internen Mechanismus), **bevor** das Python-Logging-Framework
voll aufgesetzt ist. PowerShell klassifiziert externes Stderr-Output
mit `2>&1`-Merge automatisch als `NativeCommandError`, auch wenn der
Inhalt nur ein INFO ist. Die gleiche Information wird kurz danach
auch sauber vom Python-Logger ausgegeben (mit Timestamp + Logger-Name) —
**keine doppelte Funktionalität, nur doppelter Log-Eintrag.**

**Workaround:**
Operator kann statt `2>&1 | Tee-Object` einfach `*> file` benutzen,
dann landet alles sauber in der Datei + im Terminal:
```powershell
C:\rastatime\.venv\Scripts\python.exe -m rastatime_playout *> C:\rastatime\logs\pypo.log
```

**Echter Fix (für später):**
In `backend/api/rastatime_api/soundcard/apps.py` (oder wo das `print`
herkommt) den stderr-print auf `logger.info(...)` umstellen. Müsste
die Audit-Aktion sein dass alle App-Init-Logs durch Python-Logging
laufen. ~30 min.

**RASTATIME-Bezug:** kein funktionaler Impact, betrifft nur das
Terminal-Erlebnis beim manuellen Pypo-Start für Diagnose-Zwecke.

---

### ✅ Host-Hardware-Instabilität (STUDIO-Maschine, nicht RASTATIME-Code) — obsolet seit dem Maschinenwechsel 2026-08

**Abgehakt 2026-09-09 (Operator-Bestätigung):** betraf die alte
Maschine; seit der Migration auf den neuen Studio-Rechner (2026-08,
192.168.1.164) nicht mehr aufgetreten.

**Status:** Hold — blockiert Live-Betrieb, externe Hardware-Aktion nötig.
**Festgestellt:** 2026-05-25 (Analyse von 5 BSODs der letzten 11 Tage).

**Befund:**
5 unerwartete Host-Reboots (14.05. / 18.05. / 23.05. / 24.05. / 25.05.) mit
**verschiedenen** Bug-Check-Codes (`0x0A`, `0x1E`, `0x13A`, `0x154`, `0x20001`)
in **verschiedenen** Schuld-Domänen (Storage `storahci.sys`, Kernel-Heap,
Intel-PPM/Hyper-V, Bitdefender-AV, Lock-Wait). Muster ist **Hardware-Instabilität**,
nicht ein einzelner Treiber-Bug.

**Top-Verdacht:**
1. **SSD-Defekt** (`WD Blue SA510 2TB`, Consumer-Modell) — 24.05.-Crash war
   `IO_DEVICE_ERROR` im Storage-Stack
2. **RAM-Defekt** — Kernel-Heap-Korruption (23.05.) + Stack-Korruption (25.05.)
3. **Thermal/CPU** — Pre-Boot-Event 25.05.: CPU 7 wurde 71 Sek. firmware-throttled

**RASTATIME-Bezug:** Kein direkter. RASTATIME läuft komplett im User-Mode
(Python, ffmpeg, mpv, Icecast, Apache) und kann diese Kernel-Crashes nicht
auslösen. Korrelation entsteht durch 24/7-Workload, der latente Hardware-Defekte
schneller manifestiert.

**Bereits durchgeführte Mitigationen (Stand 2026-05-26):**
- ✅ SSD-SMART via `Get-StorageReliabilityCounter` + WMI ATAPISmartData
  ausgewertet: keine harten Defekt-Indikatoren (Reallocated=0, Uncorrectable=0,
  CRC=0), aber SSD-Temp 63 °C bei Idle + 977 ms Read-Latency-Peak verdächtig
- ✅ WD Dashboard installiert; Firmware `530500WD` ist laut WD für 2TB-Modell aktuell
  (kein Critical Update verfügbar; das `52046100`-Update betrifft nur 250G/500G/1T-Varianten)
- ✅ Bitdefender aktualisiert + Exclusions gesetzt:
  - Paths: `C:\RASTATIME`, `C:\Tools`, `C:\Program Files\PostgreSQL\17\data`
  - Processes: Python (venv), PHP-CGI, Apache httpd, Icecast, mpv, Liquidsoap,
    NSSM, PostgreSQL
- ✅ Killer Performance Suite UWD (Rivet Networks) deinstalliert; Treiber bleibt
  (ist eh Intel-Unified-Driver für die I225/I226-Hardware mit Killer-Branding)
- ✅ Windows DISM `/RestoreHealth` erfolgreich (Component Store integer);
  Media Feature Pack auf Pro-N installiert (Reboot ausstehend, separates Thema)
- ✅ Übernacht-Monitoring 12.5 h (1150 Samples) mit eigenem PS-Skript:
  - SSD-Temp **runter auf min 42 / avg 45 / max 54 °C** (vorher 63 °C)
  - Disk Busy avg 0.1 %, CPU avg 5 %
  - Bitdefender nur in 1 % der Samples Top-RAM (vorher 42 %)
  - **0 BSODs** in 12.5 h (Crash-Frequenz vorher: alle ~2 Tage → statistisch
    aber zu kurz für harte Aussage; mindestens 1 Woche stabil = signifikant)
  - ⚠️ Caveat: Read/Write-Latenz-Counter `AvgDiskSec*` ist uint32-in-Sekunden,
    rundet alles <1 s auf 0; sub-second Spikes nicht erfasst. Für nächsten Test
    muss `Win32_PerfRawData_*` mit manueller Frequency-Berechnung verwendet werden.

**Noch offen:**
- ❌ Memtest86+ über Nacht — bleibt die wichtigste unabhängige Hardware-Verifikation
- ❌ BIOS-Update prüfen
- ❌ Sub-second Latenz-Messung mit korrektem Counter (sensor-monitor v3)
- ❌ Mittelfristig: Consumer-SSD durch Enterprise-Modell ersetzen (WD Red, Samsung PM, Kioxia CD)

**Trigger für Re-Eskalation:**
- BSOD in den nächsten 7 Tagen → Mitigationen waren nicht ausreichend, Hardware-Test priorisieren
- 7+ Tage BSOD-frei → Bitdefender-AV-Interaktion war wahrscheinlich Haupt-Trigger;
  Mitigationen ausreichend, Memtest weiterhin als routine-Check empfohlen

**Minidumps + cdb-Setup für künftige Analyse:** vorhanden in `C:\Temp\dumps\`,
Symbole gecached in `C:\Temp\symbols\`, WinDbg installiert. Pro Crash:
```
cdbX64.exe -z <dump> -y "srv*C:\Temp\symbols*https://msdl.microsoft.com/download/symbols" -c "!analyze -v;q"
```

**Monitoring-Artefakte aus 2026-05-25/26 Session** (für späteres Re-Analysieren):
- `C:\Temp\dump_analyze.py` — Minidump-Bugcheck + Driver-Liste-Parser
- `C:\Temp\analyze-overnight.py` — CSV-Stats für sensor-log-v2
- `C:\Temp\sensor-monitor-v2.ps1` — Übernacht-Sensor-Logger (mit oben genanntem Bug)
- `C:\Temp\sensor-log-v2.csv` — 12.5 h Übernacht-Daten 25.→26.05.
- `C:\Temp\ssd-smart.ps1` / `.txt` — SMART-Snapshot vom 25.05.

---

## 📊 Wartungs-Metrik

| | Stand 2026-05-22 | Stand 2026-10-23 (Aufräum-Durchgang) |
|---|---|---|
| Aktive Backlog-Items | 3 (Show-Shift, Record-per-Hour, Widgets — Welle 1 erste Hälfte fertig) | 0 mit Go; 5 offene Betriebspunkte in „Stand vor dem Live-Betrieb" |
| Deferred Items | 1 (JS-Modernisierung) | 13 (alle mit Vorbedingungen) |
| Hold Items | 1 (Payware) | 2 (Payware, JS-Build-Pipeline seit 2026-10-28) |
| Future Ideas | 13 | ~26 (12 bewertete 💡 + 14 unbewertete unter „Future Feature Ideas") |
| Known Bugs | 0 (RASTATIME-Code) + 1 Host-Hardware-Issue (Stand 2026-05-26, Mitigationen in Verifikation) | 0 offen (alle Einträge der Bug-Sektion ✅) |

---

## 🔄 Pflege-Hinweis

Dieses Backlog wird über Sessions hinweg gepflegt.  Wenn ein
Feature implementiert wird:
1. Eintrag aus aktiven / deferred items entfernen
2. Im CHANGELOG.md vermerken (Standard-Workflow)
3. Bei Architektur-Relevanz: ARCHITECTURE.md neuer Section + Versions-Bump
4. Manual in allen 4 Sprachen aktualisieren

Wenn ein neues Feature evaluiert wird:
1. Sechs-Punkte-Evaluation (Machbarkeit, Architektur-Eingriff,
   Aufwand, Dauer, Sinn, Empfehlung) durchführen
2. Eintrag hier hinzufügen mit Status-Marker
3. Wenn Hold mit Vorbedingungen: diese explizit auflisten

## Komponenten aktuell halten (Operator-Frage 2026-10-09)

### ✅ Komponenten-Manifest, Klassen, Wartungsfenster, Pruefskript - gebaut 2026-10-09
`docs/operator/COMPONENTS.md` (Inventar mit Version/Quelle/Update-Weg/Rueckfall, Klassen A exponiert / B Audio-Kette /
C Code-Abhaengigkeiten, monatliches Fenster nach Patch Tuesday mit Tag + Backup + TEST_PLAN-Kurzlauf) und
`scripts/update_check.py` (read-only: installierte Versionen gegen endoflife.date, PyPI, GitHub).  Erster Lauf:
Django 4.2 EOL seit 2026-04-07; Patch-Releases offen fuer Apache 2.4.69, PHP 8.3.35, PostgreSQL 17.11, Python 3.13.16,
Liquidsoap 2.4.6, ffmpeg 9.0.2, django-cors-headers 4.9, psycopg2 2.9.13, urllib3 2.8.  Stufe 2 (Preflight-Warnung
components_outdated in der UI) 💡 spaeter.

### ✅ Django 4.2 LTS -> 5.2 LTS (Evaluation 2026-10-09, Go 2026-10-10, installiert 00:20)
4.2 ohne Security-Fixes seit 2026-04-07; 5.2 LTS bis 2028-04.  Trockenlauf in Scratch-venv (Django 5.2.18, DRF 3.16.1,
django-filter 25.2, cors 4.9): `check` sauber, keine neuen Migrationen, API 116/118 (die 2 Fehler sind Branding-Tests,
scheitern auch unter 4.2), Playout 795, Unit 738 (1 bestehender i18n-Fehler) - identisch zur 4.2-Basis; keine
Django-Deprecations.  Code nutzt keine 5.x-Entfernungen (eigener md5-Hasher in core.User, kein pytz/index_together).
Aufwand: Pins in backend/api/requirements.txt, pip install, API+PLAYOUT-Neustart; ~1 h inkl. Doku.  Nebeneffekt:
db_default verfuegbar (Line-In-Gain-Lore).  Installiert 2026-10-10 00:20 (Tag live-2026-10-10, Pins in setup.py +
requirements.txt, pip check sauber, django check prod sauber); API-/PLAYOUT-Neustart durch Operator, danach
Verifikation (Logs, /api/v2/version, UI, Suiten im Prod-venv).

### ✅ Liquidsoap 2.4.4 -> 2.4.6 auf dem Hauptdienst (Go 2026-10-10, live 10:55) - Standby folgt nach einer ruhigen Woche
Offizieller win64-Build (49 MB).  Relevante Fixes fuer uns: `sequence` verliert den ersten Chunk+Metadaten eines
Nachfolgers nicht mehr (unsere kurzen Jingles laufen ueber sequence/cross), `cross` behaelt Metadaten bei wiederholtem
Titel + on_track bei jedem Crossing (ICY), `fade.out` mutet nach Skip nicht den ganzen Folgetitel, `output.file`
reopen_on_error-Delay (24/7-Aufnahme), input.harbor Socket-Cleanup, output.icecast chunked reconnect,
metadata.deduplicate nicht ueber Track-Marke, unbegrenztes Wachstum in Typ-Unifier/Buffern behoben (2.4.5: Leak in
Strings.Mutable, cross-Crash bei source.skip von aussen).  NICHT behoben: Unix.select-Leak (OCaml 4.14 bleibt).
Risiko: Windows-Build-Eigenheiten (Stereo Tool, portaudio, input.http-Haenger) - Bench Pflicht (--check, 40-s-Lauf mit
Stereo Tool, Speicher, Shutdown), Tausch im ruhigen Moment, Rueckfall = Ordner zurueckbenennen.  Aufwand ~2 h.
Durchgefuehrt 2026-10-10: Bench 00:24 (check rc 0 fuer beide Skripte, Stereo Tool ok, 975 MB flach; Shutdown-Rest wie
bei 2.4.4, Bench-Zombie PID 17140 haelt C:/Tools/liquidsoap-2.4.6 bis zum Reboot -> Build unter
C:/Tools/liquidsoap-v2.4.6).  Hauptdienst per nssm set Application/AppDirectory umgestellt, Neustart 10:55:40:
liquidsoap-lang=2.4.6, Stereo Tool aktiv (Lizenz gesetzt), alle Mounts, PLAYOUT hat Gates neu gesetzt.  OFFEN:
Nachmessung erste Sendungen (12:00 BBC), Speicher-Trend, nach ruhiger Woche RASTATIME-STANDBY umstellen und
C:/Tools/liquidsoap (2.4.4) als Rueckfall behalten.

### ✅ Icecast 2.4.4 -> 2.5.0 (Evaluation 2026-10-10: Defer; Operator-Go 2026-10-24, Testinstanz abgenommen, LIVE seit 2026-10-24 14:02)
**Umgeschaltet 2026-10-24 14:02** (Standby zuvor gestoppt, da abhängig): sechs Mounts, Liquidsoap 14:02:06, Statistik ohne 401, öffentlicher Stream meldet 2.5.0, ICY-Titel ab 14:06 bestätigt.  Operator 2026-10-24: Bewährung 5 Tage (Prüfung 2026-10-29) und 30 Tage (2026-11-23); danach ggf. Rückfall (2.4.4-Ordner + icecast.xml.2.4.4-backup) entfernen.  Ungenutzte Installer-Kopie C:/Tools/Icecast/icecast.xml vom Operator gelöscht.
**Rückfall entfernt 2026-11-23 (Go B des Operators):** 30-Tage-Bilanz sauber (Prozess seit 2026-11-02 ohne Neustart, kein EROR im Icecast-Log, keine Liquidsoap-Verbindungsfehler, keine Statistik-401).  `C:\Tools\Icecast` (2.4.4) sowie `config/icecast.xml.2.4.4-backup` und `config/icecast.xml.pre-pkg4-backup` in den Papierkorb (Tag `live-2026-11-23`); dann 2.5.0 von `C:\Tools\Icecast-2.5.0` nach `C:\Tools\Icecast` umbenannt (Standardpfad von INSTALL.md): Standby + Icecast gestoppt, Ordner umbenannt, NSSM Application/AppDirectory (Registry-Werte unter `Services\RASTATIME-ICECAST\Parameters`, `nssm dump/set` hängt in der Agenten-Shell ohne Konsole), `webroot`/`adminroot`/`mime-types` in `config/icecast.xml`, beide gestartet - 4,2 s, Stream 13:04:04-13:04:08 weg, Liquidsoap verband sich nach 3 s selbst, Standby-Mount und Hörer zurück.  Windows-Deinstallationseintrag `Xiph.org-Icecast` (gehört 2.5.0) auf den neuen Ordner gesetzt; das alte 2.4.4-`Uninstall.exe` bewusst nicht gestartet.  Die beiden deaktivierten Firewall-Regeln „icecast“ (Programm `C:\tools\icecast-2.5.0\bin\icecast.exe`) hat der Operator am selben Tag gelöscht; die deaktivierte Port-Regel „RASTATIME Icecast“ (Paket 4) bleibt.
**Stand 2026-10-24:** 2.5.0 (win64, SHA-512 gegen xiph.org geprüft) nach `C:\Tools\Icecast-2.5.0` installiert (Operator).
Testinstanz auf Port 8010 mit Kopie der Live-Konfiguration (`C:/Temp/optd/icecast25/icecast-test.xml`, Rückrufe auf
127.0.0.1:9), Skript `C:/Temp/optd/icecast25/ice25_test.py`: Statusseite, status-json, admin/stats.xml (Struktur wie vom
Playout-Kollektor gelesen), Quellen per PUT, Hörer, Fallback-Kette hin und zurück, Metadaten-Update, killsource - alles
OK; unsere 2.4-Konfiguration lädt ohne Warnung zu unbekannten Elementen.  Liquidsoap mit den drei Produktions-Encodern
(MP3 320, AAC 320, Opus/OGG 128): alle Mounts, ICY-Titel auf MP3 und AAC, OGG wie gehabt ohne ICY.
**Befund + Lösung:** ohne `<charset>UTF-8</charset>` je Mount sendet der Windows-Build von 2.5 leere ICY-Titel
(`StreamTitle=''`, Log `No charset found for "ISO8859-1"`), obwohl stats.xml den Titel zeigt; mit der Charset-Zeile
kommen Titel inkl. Umlaut beim Hörer an.  Dazu `<mime-types>` absolut setzen (2.5 sucht relativ zum cwd).  2.5 antwortet
HTTP/1.1, stats.xml ohne audio_info/channels/samplerate/server_url (nichts liest sie), Log-Rauschen „legacy stream
type audio/mpeg" und „uses safe method GET on /admin" (Liquidsoap) ohne Funktionseinschränkung.  TLS: nur nötig, wenn ein
listen-socket `<tls>` hat - wir haben keinen (Apache terminiert); der Build bringt OpenSSL 1.1.1 mit.
**Umschalten (ruhiges Fenster, ~10 min, ein Hörer-Reconnect):** vorbereitete Live-Konfiguration
`C:/Temp/optd/icecast25/icecast-live-2.5.xml` (= Live + charset x6 + mime-types + webroot/adminroot auf 2.5.0, Port 8000,
Passwörter unverändert); Ablauf: `config/icecast.xml` sichern und ersetzen, `nssm set RASTATIME-ICECAST Application
C:\Tools\Icecast-2.5.0\bin\icecast.exe`, `nssm set RASTATIME-ICECAST AppDirectory C:\Tools\Icecast-2.5.0`,
`Restart-Service RASTATIME-ICECAST`, dann Mounts/Hörerstatistik/ICY-Titel/öffentlicher Stream prüfen.  Rückfall:
beide nssm-Werte auf `C:\Tools\Icecast`, Sicherung zurück (die charset-Zeilen versteht 2.4 ebenfalls), Neustart.
Danach COMPONENTS.md, RESTART_ORDER.md, CHANGELOG; 2.4.4-Ordner bleibt als Rückfall bis zur nächsten Wartung.
Vorbedingungen: Testinstanz mit dem win64-Installer neben 2.4.4 auf anderem Port, Konfig-Abgleich (icecast.xml ist
schon im 2.5-Stil mit <role>/<event>, aber zwei <alias> -> <resource>), Pruefung von admin/stats.xml, admin/killsource
und der Fallback-Kette mit Liquidsoap-Testausgang.  Nutzen: X-Forwarded-For hinter dem Proxy, gepflegte Linie; keine
Sicherheitsfixes in 2.5.0.  Upstream-Doku luecken (ChangeLog/NEWS ohne 2015-2025, 2.5-Doku WIP).
Icecast 2.5.0 ist veroeffentlicht (Tag 2025-12-31, icecast_win64_2.5.0.exe).  Nicht dringend: der oeffentliche Stream
laeuft ueber den Apache-Reverse-Proxy, 2.4.4 ist intern.  Vor einem Wechsel Changelog pruefen (Konfig-Aenderungen,
Fallback-Mounts, Admin-API fuer kick_dj_source, status.xsl-Parsing in der Playout-Statistik).

### ✅ Composer auf der Maschine + `composer audit` fuer die 99 Legacy-Pakete (Go 2026-10-10, Audit gelaufen)
composer.phar (getcomposer.org, ~3 MB) nach C:/Tools/composer; dann `composer audit` im Legacy-Verzeichnis, Ergebnis
in COMPONENTS.md Abschnitt 1; Updates innerhalb der Pins in einem Worktree mit PHP-Lint + TEST_PLAN-UI-Checks.
Audit 2026-10-10 (Composer 2.10.3): 5 Advisories in 2 Paketen - phpseclib/phpseclib 3.0.52 (2x medium: X25519
Private-Key-Recovery, SSRF via X.509 AIA; nur ueber php-amqplib eingebunden, RabbitMQ-Pfad) und symfony/yaml 5.4.45
(3x low: YAML-Parser DoS).  Dry-run: phpseclib -> 3.0.57, symfony/yaml -> 5.4.53, beide innerhalb der Pins, keine
weiteren Abhaengigkeiten.  vendor/ ist nicht im Git (nur composer.lock) -> `composer update` wirkt sofort live;
Vorgehen: composer update der zwei Pakete, `php -l` ueber die geaenderten Dateien, UI-Kurzlauf, composer.lock
committen.  Go 2026-10-10 -> erledigt: phpseclib 3.0.57, symfony/yaml 5.4.53, Audit sauber.  Zwischenfall: beide
vendor-Ordner waren git-Checkouts eines anderen Windows-Benutzers, composer brach den Batch ab ('git show-ref');
KORREKTUR nach Apache-error_log: Legacy-PHP antwortete von 11:52 bis 12:32 (~40 min) mit Fatal/500 - jeder Stats-Push
(alle 2 min) und ein Bot-Scan um 12:17 (84 Treffer) liefen auf; Sendebetrieb nicht betroffen.  Die Composer-Laeufe
selbst dauerten so lange, meine Zwischenpruefung per curl kam zu frueh.  Regeln in COMPONENTS.md: git-Checkouts im
vendor erst entfernen, dann --prefer-dist; nach jeder vendor-Aenderung Apache error_log auf PHP Fatal pruefen.

### ✅ Titelstarts 1,7 s zu spaet: Speicherort-Abruf zaehlt bei jedem Refresh die Bibliothek (gefunden + behoben 2026-10-10)
Phasenmessung (5ce7eec) nach dem PLAYOUT-Neustart 11:48: 'fetch 1.1-1.4 s, icy 0.0 s, root 1.9-2.1 s, lock 0.0,
arm 0.0' -> die Start-Timer werden ~2 s nach der Uhrzeit-Referenz armiert.  Ursache: `_refresh_storage_root` ruft
GET /api/v2/storage/location, dessen Payload `library_size()` per os.walk ueber D:/stor (198.481 Dateien seit dem
Massenimport 2026-10-09) berechnet; Cache 60 s < Refresh 120 s -> jeder Refresh zahlt.  Verlauf der PLAY-Verspaetung:
5.-8.10. 0,1 s, 9.10. 0,4 s, 10.10. 1,7 s (Sendung 11:15 lief +1,9 s).  Fix-Vorschlag (Go offen): (1) Playout nimmt die
Uhrzeit-Referenz unmittelbar vor dem Armieren (Hausarbeit kann Timer nie mehr verschieben); (2) API liefert die
Bibliotheksgroesse aus einem Cache (z.B. 15 min) und rechnet im Hintergrund nach, GET blockiert nie; UI zeigt Alter.
Go 2026-10-10 -> beides gebaut (Playout: Referenz vor der Arm-Schleife, Phasenzeile mit 'bookkeeping' und 'timers
armed X s after the clock reference'; API: library_size Cache 900 s + Hintergrund-Recount, library_size_age_seconds im
Payload, Move-Validierung zaehlt weiter exakt).  Wirksam nach API- und PLAYOUT-Neustart; Nachmessung: Phasenzeile
(armed < 0,1 s) und Titelstart +0,3 s.
Nachmessung 2026-10-10: Neustarts 13:20, Phasenzeilen 'root 0.02-0.13 s, timers armed 0.00 s'; Testshow 13:25-13:35:
alle vier PLAY innerhalb von 7-14 ms nach der Zeilensekunde, auf Sendung +0,50 s (Korrelation 0,99) statt +1,90 s.
Beobachtung: mit Liquidsoap 2.4.6 liegt der Datei-Start bei +0,5 s statt +0,3 s unter 2.4.4 (~0,2 s mehr
Start-Latenz, konstant ueber die Kette; der Fix 'sequence behaelt den ersten Chunk' ist der Verdacht) - Sprung
akzeptabel, im Memory notiert, bei der Standby-Umstellung erneut messen.

### ✅ Statistik-Pushes: push-stream-stats 500 / admin/stats.xml 401 - historisch, geklaert 2026-10-10
Der Stats-Thread des PLAYOUT bekommt alle 2 min HTTP 500 vom Legacy-Endpunkt /api/push-stream-stats und 401 von
http://127.0.0.1:8000/admin/stats.xml (Icecast-Admin-Passwort?).  Nur Hoererstatistik betroffen, kein Sendebetrieb.
Befund: beide Fehler traten NUR am 2026-10-04 auf (500 = Symfony-YAML-ParseException in rastatime.conf, Passwort mit
'!' unquotiert - seither gequotet; 401 = Icecast-Admin-Zugang, 17:08-17:12, danach nie wieder) und heute 11:52-12:32
(Composer-Zwischenfall).  Seit 12:34 keine Fehler, Pushes laufen.  Hinweis: das Apache error_log vom 04.10. enthaelt
das damalige Passwort im Klartext (Parse-Fehlermeldung) -> Operator sollte es rotieren und das error_log bereinigen.

### ✅ Datenbank-Passwort rotieren (Klartext im Apache-error_log vom 2026-10-04) - DONE 2026-10-24 (Runbook `docs/operator/PASSWORD_ROTATION.md`)
**Stand 2026-10-24:** Rolle per `\password` in psql, rastatime.conf Zeile 26, Dienste API/PLAYOUT/LIQUIDSOAP/STANDBY/WORKER/ANALYZER neu gestartet; mit rotiert api_key und internal_listener (ungenutzt).  Die Log-Datei vom 04.10. existierte nicht mehr, auch nicht im Janitor-Archiv.
Das aktive PostgreSQL-Passwort des Benutzers rastatime steht in 61 Zeilen von C:/Tools/Apache24/logs/error_log
(Symfony-YAML-Parse-Fehler vom 04.10., unquotiertes '!').  Risiko begrenzt (PostgreSQL nur localhost, Log nur lokal).
Ablauf im ruhigen Moment: neues Passwort ohne YAML-Sonderzeichen oder in Anfuehrungszeichen; psql ALTER ROLE rastatime
WITH PASSWORD; rastatime.conf database.password; Neustart API, PLAYOUT, ANALYZER, WORKER (Legacy-PHP liest die Datei je
Request, Backup-Task je Lauf); Apache neu starten und error_log bereinigen; danach Logins/UI/Stats-Push pruefen.

## Import-Formate normalisieren (Operator-Frage 2026-10-14)

### ✅ Import-Format-Normalisierung: verlustfrei -> MP3 320, rohes AAC -> M4A, Tags aus jedem Format, '_failed' statt Loeschen - live + abgenommen 2026-10-14 (Go 2026-10-14)
Anlass: Operator-Frage 2026-10-14 "Welche Dateien sind im FLAC- oder WAV-Format in der Bibliothek?" -> Probe nach
Codec (ffprobe, nicht mime): id 603 FLAC, id 604 WAV.  Beim Pruefen des Importpfads gefunden: rohes ADTS-.aac wird
ohne Index ~1,9 s zu lang geschaetzt und traegt keine Tags (mit ID3v2-Kopf scheiterte der Import ganz); WAV-Tags,
RIFF INFO, Vorbis DESCRIPTION und MP4-Freeform-Felder wurden nicht gelesen; der Import-Ordner nahm .oga an,
createAndImport lehnte ab ("Bad file extension.") und der Scan loeschte die Quelle (Datenverlust).
Entscheidungen Operator 2026-10-14: verlustfreie Originale nicht aufbewahren; Standard an; Ziel MP3 320 CBR (M4A
verliert den Expiry-Tag); verlustbehaftetes Audio (MP3/AAC/Vorbis/Opus) nie neu kodieren (ALAC in .m4a gilt als
verlustfrei); Entscheidung nach Codec, nicht nach Endung; ffmpeg mit
BELOW_NORMAL; Rueckfall = Original unveraendert importieren; Podcasts ausser Scope.
Gebaut (Worktree feat/import-format-normalization): Analyzer-Schritt convert_format zwischen analyze_metadata und
analyze_duration (ADTS immer per Stream-Copy -> .m4a; verlustfrei -> MP3 320 mit ID3v2.3, Cover, Expiry als TXXX,
44,1 kHz ausser 32/44,1/48, Downmix > 2 Kanaele, Pruefung + Umbenennung, Original erst geloescht, wenn die
Umwandlung abgelegt ist); ffprobe fuellt
fehlende Tags in jedem Format; Einstellung Settings -> Local Machine -> Import Format (cc_pref
convert_lossless_to_mp3, fehlt = an, je Import-Nachricht options.convert_lossless); cc_files.source_md5 (Migration
0066) fuer die Duplikatpruefung von bulk_import; Befehl convert_lossless fuer Bestandsdateien (Trockenlauf Standard,
6-h-Sendeplan-Schutz, eine Transaktion, id/Cue-In bleiben, R128 an der MP3 neu gemessen); eine Endungsliste fuer Upload, Import-Ordner,
FTP und createAndImport; fehlgeschlagene Uebergabe -> <Import-Ordner>/_failed/<gleicher Pfad>, nie geloescht.
Review-Fixes 2026-10-14 (zwei Reviews): encoder auf 64 Zeichen gekuerzt (Analyzer + validateFileArray; ein langer
TSSE liess den Import scheitern), Original erst nach organise_file geloescht (spaeterer Fehler / Analyzer-Neustart
behalten es), moveFileToStor loescht keine Import-Ordner-Datei mehr, Analyzer-Heartbeat 1800 s + Wiederzustellung
ohne Datei wird still bestaetigt, Migration mit lock_timeout 5 s, convert_lossless setzt name/mtime und verweigert
waehrend eines Bibliotheksumzugs, Titel ohne Tag = neuer Dateiname, Tooltip "verlustbehaftet" statt "M4A".
Tests: Analyzer +65, API +26 (bestehende Fehlschlaege unveraendert), test_migration_baseline auf 0066,
Legacy-Helper 69/69 + Review-Check 10/10, Layout EN/DE/FR/ES.
Doku: CHANGELOG, Architektur §23.57 (0.70), Manual LOCAL_MACHINE + LIBRARY x4.
**Eingespielt 2026-10-14:** `D:\import` vorher geprueft (nur 422 Nicht-Audio-Reste, keine .mp4/.mp2/.mp1/.au);
Tag live-2026-10-14b (live-2026-10-14 bestand schon auf e6c6911), Backup 03:30; Migration 0066 11:31:20 aus dem
Branch (einzige offene Migration, Spalte + Index geprueft), ff-Merge 11:31:57 (c0fc858), curl: /login 200,
/preference/local-machine und POST /preference/import-format-save 302 zum Login, keine Fehler im legacy.log;
Operator startete API, WORKER, ANALYZER, APACHE neu. Probe 11:53 (fuenf Testdateien "RASTATIME Formatprobe" im
Import-Ordner, ids 22272-22276): FLAC mit Cover + DESCRIPTION + EXPIRY -> MP3 320 mit APIC, Kommentar, Expiry
2026-12-31; WAV mit ID3-Chunk -> MP3 320 mit allen Tags; rohes ADTS mit ID3-Kopf -> M4A, 20,04 s, Tags; .oga
unveraendert importiert; FLAC 96 kHz/24 bit -> MP3 44,1 kHz; source_md5 = MD5 des Originals, Originale weg,
organize/ leer, kein _failed. Bestand 12:16 nach der Grenze 12:15: `convert_lossless --ids 603 604 --yes`
(26,8 -> 9,5 MB, 64,2 -> 14,6 MB; Laenge + Cue unveraendert; True Peak 604 1,2 -> 1,8 dBTP neu gemessen);
die Originale liegen bis zum naechsten Spiegellauf (03:30) noch in `D:\backups\media`.
**Abgenommen 2026-10-14:** Operator prueft Settings -> Local Machine -> Import Format im Browser und loescht die
Probe-Tracks 22272-22276 (leere Probe-Ordner in D:\stor entfernt). **Bleibt offen:** `_failed` live nicht provoziert -
eine Uebergabe scheitert nur an Rechten/Speicher/DB/RabbitMQ, eine kaputte Audiodatei wird uebergeben und
scheitert erst im Analyzer (bleibt wie bisher in organize/); abgedeckt durch die Helper-Checks 69/69 + 10/10;
der echte ADTS-Laengenfehler (~1,9 s) trat bei der synthetischen Probe nicht auf.
Nebenbefund: id 14509 ist eine Dublette von 603 (Bilderbuch - Plansch (EOAE Remix), gleiche Laenge, aus dem
Massenimport, nie gespielt).
Nebenbefunde (klein, ohne eigenes Item): nur die neuen ffmpeg/ffprobe-Aufrufe laufen mit BELOW_NORMAL (ReplayGain,
R128, Stille, Abspielbarkeit, Dauer weiter normal); convert_lossless misst die Lautheit
(R128) an der neuen MP3 nach, weil ihr True Peak einige Zehntel dB hoeher liegen kann; eine .au-Datei bekommt bei ausgeschalteter Option keinen
mime-Typ (bei Uploads schon vorher so).

### ✅ Podcast-Downloads umgehen den Analyzer: keine Format-Normalisierung, keine Tag-Fuellung (notiert 2026-10-14) - Lautheitsmessung nachgeruestet 2026-10-24
**Stand 2026-10-24 (Operator-Go):** Codec-Probe ueber alle 134 Episoden: 132 MP3, 2 OGG Vorbis - Normalisierung nicht noetig (Vorbedingung nicht erfuellt, Ansatz bleibt notiert).  Wirklich gefehlt hat die R128-Messung (109/134 ohne Werte): die API schickt jetzt nach dem Download die loudness_only-Nachricht an den Analyzer (podcasts/loudness_queue.py); Backfill ueber Settings -> Streams -> Measure loudness.
Episoden laedt die API selbst und schreibt Datei + Bibliothekszeile direkt (LIBRARY 2.3); convert_format und die
ffprobe-Tags greifen dort nicht.  Feeds liefern praktisch immer MP3 oder M4A - relevant nur fuer einen Feed mit rohem
ADTS (Laenge ~2 s zu lang) oder WAV/FLAC.  Ansatz bei Bedarf: der Download-Pfad nutzt probe_audio /
remux_adts_to_m4a / transcode_to_mp3 des Analyzer-Moduls (wie convert_lossless), oder Episoden laufen ueber die
Analyzer-Queue.  Vorbedingung: ein Feed, der es braucht (vorher per Codec-Probe ueber imported/<Podcast>/ pruefen).

### ✅ Sechs Bibliotheksdateien mit Decoder-Muell (True Peak +10 bis +84 dBTP) - Inhaltspruefung (notiert 2026-10-24, erledigt 2026-10-24)
**Erledigt 2026-10-24:** Operator hat fuenf Dateien geloescht; 22327 „Mit Tanz & Theater durchs Leben" (dancetalk, 83 min) bleibt - Analyse: keine Decoder-Fehler, sondern heiss ausgesteuertes Material (1315 von 4988 Sekunden ueber 0 dBFS, bis +4,8 dBFS; −9 LUFS), das Playout daempft es auf −23 LUFS, die Verzerrung steckt im Material.  Caribou-Titel nach dem Analyzer-Fix a34856f gemessen, keine Datei ohne Werte mehr.
Beim Nachholen der Lautheitsmessung gefunden: 23842 „Long Hard Road" (Nitty Gritty Dirt Band, +10 LUFS / +84 dBTP),
23639 „(Don't Take Her) She's All I Got" (+71 dBTP), 11103 „Babylon Dub" (+41), 1770 „Twins" (Caribou, +14), 10903
„Schoen (Lied fuer David Bowie)" (+11), 22327 „Mit Tanz & Theater durchs Leben" (+10).  ffmpeg dekodiert hier echte
Stoerbursts (auch mit -err_detect / -ec 0 unveraendert), die Dateien sind beschaedigt; das Playout daempft sie
entsprechend ihrer gemessenen Lautheit (23842 um 33 dB).  To do (Operator): reinhoeren, ggf. neu beschaffen oder
loeschen.  Dazu 193 Dateien mit True Peak > +3 dBTP (MP3-Ueberschwinger, meist harmlos).

### ✅ Upload: Dateien ohne Artist-/Album-Tag landen direkt in imported/ (Operator-Frage 2026-10-24) — DONE 2026-10-24
**Erledigt 2026-10-24 (Operator-Go, Ordnername „tagless", §23.71):** organise_file legt Dateien ohne Interpreten-Tag
unter imported/tagless/ ab (6 Testfälle); Umzugslauf `manage.py move_tagless` (Trockenlauf 63 Dateien, `--yes` verschiebt
und zieht cc_files.filepath nach, Dateien mit Sendeplan-Zeile ±2/3 h werden übersprungen).  Analyzer-Neustart nötig.
**Abgenommen 2026-10-25:** Analyzer neu gestartet, getaggter Upload → imported/Example Radio/Weather/, ungetaggter →
imported/tagless/; Umzugslauf mit Go: 63 verschoben, 0 übersprungen, imported/ ohne lose Dateien, 64 tagless-Zeilen alle auf Platte.

Der Analyzer baut den Zielpfad imported/<Artist>/<Album>/<Datei>; fehlen beide Tags, bleibt nur imported/ (63 Dateien,
z. B. „01 -  - Chill Zone 2.mp3", „INOK Sommerfest 20260718.mp3").  Idee: Rueckfall-Ordner imported/_ohne-Tags/ (oder
„Unknown Artist") im organise_file-Schritt, bestehende 63 per Umzugslauf nachziehen (filepath in cc_files anpassen).
~1 h, Analyzer-Neustart.  Vorbedingung: Operator-Go und Entscheidung ueber den Ordnernamen.

### ✅ Upload: gescheiterte Uploads sichtbar machen und aufräumen (Operator 2026-10-28) - (a)-(d) gebaut 2026-10-28 (Operator-Go, §23.75)
**Erledigt 2026-10-28:** (a) Grund: Pipeline legt `{import_status: 2, comments: <Grund>}` in die Queue, der Listener meldet ihn
(Spalte heißt `comments`; upstream schrieb „comment" ins Leere); Upload-Tabelle zeigt ihn.  (b) „Clear" löscht auch das Original
in organize/ (`CcFiles::deleteOrganizeLeftovers`, Präfix `<id>-`), neue Aktion „Download" (`plupload/download-failed/id/N`,
Besitzer/PM/Admin).  (c) Filter „Failed (N)" / „Pending (N)", API `GET /api/v2/storage/imports/failed`, Preflight
`imports_failed` (Fehlschläge > 1 h, organize-Reste > 1 Tag ohne pending-Zeile) mit Banner-Link zur Upload-Seite.
(d) `repair_container`: ID3-Block vor RIFF-Kopf wird abgeschnitten, MP3-Payload per `-c copy` ausgelesen, PCM → WAV; Original
bleibt bis zum Einsortieren.  Tests: Analyzer 9 (+ pipeline_test angepasst), API 3, Playout 5; JS-Syntax.  Offen: Neustarts
ANALYZER/API/PLAYOUT/Apache (Operator) und E2E-Probe (kaputte Datei + RIFF-mit-ID3 über den Import Folder).

**Ursprüngliche Notiz:**
Befund: ein Upload vom 20.10. (WAV mit MP3-Inhalt und vorangestelltem ID3-Block, von ffprobe abgelehnt) blieb als
Original in `D:/stor/organize/` liegen, der Bibliothekseintrag 24975 stand versteckt auf `import_status = 2`; in der
Oberfläche war davon nichts zu sehen, der Operator fand die Datei beim Blick in den Ordner.  Idee: (a) Upload-Dialog /
„Recent Uploads" zeigt gescheiterte Uploads mit Grund (Analyzer-Fehlertext) und bietet „Datei herunterladen" und
„Verwerfen" (löscht Original in organize/ und den versteckten Eintrag); (b) Preflight- oder Dashboard-Hinweis, wenn
organize/ Dateien älter als ein Tag enthält; (c) optional Reparaturversuch für RIFF-mit-ID3-Mischlinge (RIFF-Kopf
suchen, Datenstrom auslesen - so wurde 24975 am 28.10. von Hand gerettet).  ~½ Tag für (a)+(b), Manual x4.
Vorbedingung: Operator-Go.

### 🟡 Upload: gleiche Datei zweimal hochladen wird nicht erkannt (Operator-Frage 2026-10-24) - Defer (Operator 2026-10-28)
**Operator 2026-10-28:** bleibt im Backlog. Begründung: Benutzer können nicht wissen, ob ein anderer Benutzer dieselbe Datei
schon hochgeladen hat; eine Abweisung würde sie nur verwirren. Duplikate bleiben bewusst erlaubt (siehe Memory).

Heute: zweite Datei bekommt im Ziel ein UUID-Suffix (organise_file), eine zweite cc_files-Zeile mit identischem md5
entsteht; nur bulk_import (CLI) prueft md5/source_md5.  Idee: beim Web-Upload (CcFiles::createAndImport) den md5 gegen
cc_files pruefen und den Upload mit Hinweis auf den bestehenden Titel abweisen (oder optional zulassen).  ~2 h inkl.
UI-Meldung + Manual x4.  Vorbedingung: Operator-Go (Memory: Duplikate sind bisher bewusst erlaubt).

### ✅ Covers: zehn Dateien je Track im artwork-Ordner, 183.359 Dateien / 8,5 GB (Operator-Frage 2026-10-24) — DONE 2026-10-24
**Erledigt 2026-10-24 (Operator-Go, §23.71):** FileDataHelper schreibt nur noch die fünf JPGs; getArtworkData baut die
Data-URI aus `<base>-<size>.jpg` (Rückfall: alte Textdatei).  Aufräumlauf `manage.py artwork_prune_datauri` (Trockenlauf:
91.677 Textdateien / 4,35 GB mit JPG-Satz; `--yes` löscht).  Live geprüft: Bibliothekszeilen, Editor 256 px, Now Playing,
`/api/track?return=artwork-*`.
**Aufräumlauf mit Go 2026-10-25:** 91.677 gelöscht, 0 Fehler, 10 s; artwork-Ordner 91.682 Dateien / 4,34 GB (vorher 8,5 GB);
Stichprobe 200 zufällige Cover × 2 Größen = 400 Data-URIs aus JPGs, 0 Rückfälle.  2 verwaiste Textdateien bleiben (Namen ohne
das „ ..."-Suffix ihrer JPGs, keine cc_files-Zeile zeigt darauf, 150 KB).

Je Track mit eingebettetem Cover schreibt FileDataHelper::saveArtworkData das Original als Data-URI (ohne Endung),
fuenf JPG-Groessen (32/64/128/256/512) und vier Data-URI-Kopien davon (-32/-64/-128/-256).  Genutzt werden die
Data-URI-32 im Dashboard, die JPGs in Library/Player/Widgets.  Idee: Data-URI-Kopien bei Bedarf aus dem JPG erzeugen
(renderDataURI kann das), nur JPGs speichern -> etwa die Haelfte der Dateien und ~40 % des Platzes; Aufraeumlauf fuer den
Bestand.  ~3 h.  Vorbedingung: Operator-Go, Backup des artwork-Ordners.

### ✅ Expiry in M4A nur best effort (notiert 2026-10-14) - ALS BEKANNTE EINSCHRÄNKUNG DOKUMENTIERT 2026-11-23 (Operator)
**Erledigt 2026-11-23:** kein Code; Manual LIBRARY ×4, Abschnitt „Dates and country from the tags“, Hinweis
„Known limitation: dates in M4A files“ - Expiry, Enable Date, COUNTRY und MEDIATYPE stehen in M4A-Freeform-Feldern,
die andere Programme nicht immer zeigen oder behalten; betrifft nur M4A-Dateien, die außerhalb bearbeitet und neu
importiert werden (Daten danach im Track-Editor prüfen).  Die Daten in der Datenbank sind nie betroffen.
Ursprünglicher Eintrag:
Beim ADTS -> M4A-Umpacken schreibt convert_format Expiry, ISRC, LABEL und LANGUAGE als
`----:com.apple.iTunes:<Name>`-Freeform-Atome; der Analyzer liest Expiry ueber ffprobe zurueck, andere Programme
zeigen oder erhalten diese Atome nicht zuverlaessig (deshalb ist das Ziel fuer verlustfreie Dateien MP3, nicht M4A).
Pruefen, bevor M4A-Dateien mit Expiry ausserhalb von RASTATIME bearbeitet werden: Rundreise mit Mp3tag (Feld
sichtbar? nach dem Speichern noch da?); ggf. Hinweis im Manual LIBRARY.

### ✅ bulk_import: --allowed-extensions kann die Standardliste nur erweitern (notiert 2026-10-14) - ERLEDIGT 2026-11-21 (Go; ersetzt die Liste, + .mp4/.mp2/.mp1/.au)
`--allowed-extensions` ist `action="append"` mit `default=DEFAULT_ALLOWED_EXTENSIONS`: eigene Angaben haengen an die
Standardliste an, eine Einschraenkung (z.B. nur .mp3) ist nicht moeglich.  Ausserdem fehlen in der Standardliste
.mp4/.mp2/.mp1/.au, die Upload, Import-Ordner und FTP seit 2026-10-14 annehmen.  Ansatz: default=None und erst nach
dem Parsen auf die Standardliste zurueckfallen (kleiner Fix + Test); betrifft nur den Kommandozeilen-Massenimport.

### ✅ MP3-Stream-Ausgang laeuft mit 48 kHz, der Mix mit 44,1 kHz (notiert 2026-10-14) — erledigt 2026-10-25
**Befund 2026-10-25:** Die 48 kHz kamen aus Settings → Streams → Stream 1 → „Sample Rate" (cc_pref stream_output_1,
Feld-Standard 44,1); der Generator übernimmt den Wert je Mount in `%ffmpeg(... samplerate=N)`, Haupt- und Standby-Skript.
AAC stand schon auf 44,1, Opus braucht 48 (Klemme).  **Operator-Go, Umstellung ohne Code:** Wert auf 44,1 kHz gesetzt,
Playout erkannte den Fingerabdruck 12:07:21 (Webstream auf Sendung → gewartet), geplanter Neustart an der Grenze 12:15:00,
5,0 s, Aufhol-Einstieg +5,0 s; Mount `/rastatime` seit 12:15:17 mit 44.100 Hz.  `nssm restart` meldet wie bei jedem
geplanten Neustart Exit 1 (bekannt seit 2026-09-07, Dienst kommt zurück).  Standby-Skript 12:15 neu gerendert →
RASTATIME-STANDBY danach erneut neu starten (der Operator-Neustart 12:06 kam vor dem Rendern).  Manual STREAMS
„Sample Rate" EN/DE/FR/ES berichtigt (Dialog bietet 44,1/48, nicht 22,05/32).
Bei der Abtastraten-Frage der Format-Normalisierung aufgefallen: der Mix (Tascam-Format, siehe Tascam-Item) laeuft
mit 44,1 kHz, der MP3-Stream-Ausgang mit 48 kHz - fuer diesen Ausgang wird resampelt.  Kein Fehler, aber
unnoetige Arbeit und ein zusaetzlicher Resampler im Signalweg.  Vorbedingungen fuer ein Go: eigene Evaluierung (woher
die 48 kHz kommen - Stream-Einstellung oder Encoder-Default; Wirkung auf Hoerer-Clients und Icecast-Fallback-Mounts),
Umstellung nur im ruhigen Fenster mit Hoer-Abnahme, weil ein Encoder-Neustart die Hoerer kurz trennen kann.

### ❌ Backup-Medienspiegel liegt auf derselben Platte D: wie die Bibliothek (notiert 2026-10-14) - entfällt 2026-10-23
**Operator 2026-10-23:** gestrichen.  Seit 2026-10-19 liegen die Backups auf `E:/backups` (1,6 TB frei), der
Medienspiegel ist aus (`local_backup_include_media` = false); den alten Spiegel `D:\backups\media` (Stand 07.10.,
178 GB) löscht der Operator selbst.
Der Nachtlauf 03:30 spiegelt die Bibliothek (D:\stor) nach D:\backups - das schuetzt gegen Loeschen und Fehlbedienung,
nicht gegen einen Ausfall der Platte D:.  Seit 2026-10-14 werden verlustfreie Originale beim Import nicht mehr
aufbewahrt; fuer importierte Titel gibt es damit nur Bibliothek + Spiegel auf derselben Platte.  Vorschlag zur
Evaluierung: zweites Ziel fuer den Spiegel (andere interne Platte, externe Platte oder NAS) oder wenigstens fuer die
DB-ZIPs; Platzbedarf und Laufzeit des Spiegels nach dem Massenimport (~198.000 Dateien) vorher messen.

## Kalender Import/Export (Operator-Wunsch 2026-10-11)

### ✅ Settings -> 'Import/Export': Shows per CSV (+ ZIP mit Logos) importieren und exportieren - gebaut 2026-10-13
Evaluation 2026-10-11: Machbar ueber die bestehende Kette ShowFormService::validateShowForms (inkl.
checkOverlappingShows je Wiederholung) -> ShowService::addUpdateShow mit dem Feld-Array des New-Show-Dialogs; alle 24
gewuenschten Spalten haben ein Formularfeld (Playlisten/DJs per Name aufgeloest, Farben hex, Tage als Liste).
Entscheidungen Operator: eigener Menuepunkt Settings -> Import/Export (Export gleich wichtig); Logos Variante a) = ZIP
mit shows.csv + logos/<datei> (Ablage wie Rest_ShowImageController: <Bibliothek>/imported/show-images/<id>/).
Vorschlag: Vorschau-Schritt (Tabelle je Zeile ok/Ueberlappung/unbekannte Playlist/DJ, nur gruene Zeilen
importieren); custom_password NICHT aus der CSV (Custom Auth nur einschalten + Benutzername, Passwort im Dialog oder
Zufallswert einmalig anzeigen) - Entscheidung offen.
Spalte 'Content' (Inhalte: Tracks, Line-In, Webstream): Stufe 1 = Playlist-Name -> Autoloading-Playlist der Show
(cc_playlistcontents traegt file/block/stream/linein, fuellt jede kuenftige Instanz automatisch, kein neuer Code im
Scheduler); Stufe 2 = explizite Liste 'file:<pfad>;webstream:<name>;linein:<name>;playlist:<name>' je Zeile, Import
legt sie per Application_Model_Scheduler::scheduleAfter in die bestehenden Instanzen (nur bis shows_populated_until;
spaetere Instanzen bleiben leer -> fuer Wiederholungen Stufe 1 empfohlen); Export serialisiert die naechste kuenftige
Instanz.  Aufwand: Basis 1,5 Tage, Content Stufe 1 +0,5 h, Stufe 2 +1 Tag.
Go 2026-10-13 (Vorschau + Export, custom_password nie aus der Datei mit Hinweis, Content Stufe 1, Stufe 2 spaeter) ->
gebaut: ImportexportController + ImportExportService + 5 Typ-Handler, eigene ZIP-Klasse (kein ext-zip), Menuepunkt
Settings -> Import/Export (Admin), 104 Strings DE/FR/ES, Manual IMPORT_EXPORT x4, Architektur-Abschnitt.  CLI-Probe
(C:/Temp/optd/importexport_test.php + ie_cleanup.php): Export/Template/Rundreise/synthetisches Buendel mit allen
Typen inkl. Logo, DJ, Autoloading, Ueberschneidung abgewiesen.  Browser-Abnahme Operator 2026-10-13: Apache
neu gestartet (.mo), Vorlagen-Buendel geladen, Export-ZIP wieder hochgeladen, Vorschau wie erwartet -> abgenommen.

### 💡 Import/Export Stufe 2: explizite Inhaltsliste je Sendung, 'ersetzen' fuer Sendungen, Podcast-Episoden
Content Stufe 2 (file:/webstream:/linein:/playlist: je Zeile per Scheduler in die bestehenden Instanzen), Konflikt-
modus 'ersetzen' auch fuer Sendungen (Instanzen/Inhalte erhalten), Export/Import heruntergeladener Episoden.
Operator 2026-10-13: Stufe 2 eventuell spaeter.

### ✅ Import/Export auch fuer Playlisten, Smart Blocks, Webstreams, Podcast-Abos - gebaut 2026-10-13 (Go 2026-10-13, einzeln und als Buendel)
Alle vier machbar ueber bestehende Modelle: Playlist::addAudioClips (Inhalte file/block/stream/linein per Pfad/Name),
Block::saveSmartBlockCriteria (229 Kriterienzeilen fuer 32 Bloecke: criteria/modifier/value/extra/criteriagroup ->
JSON statt CSV), Webstream::save (name, url, description, length, mime, input_gain_db; analyzeFormData prueft die URL),
PodcastService::createFromFeedUrl + imported_podcast (auto_ingest, auto_expiry, album_override, Track-Typ; Episoden
werden nicht exportiert, der Feed liefert sie).  Gemeinsames Format: ein ZIP-Buendel mit shows.csv, playlists.csv,
blocks.json, webstreams.csv, podcasts.csv, logos/; Import in Abhaengigkeitsreihenfolge Webstreams -> Smart Blocks ->
Playlisten -> Podcasts -> Shows, Export in derselben Reihenfolge; Namen als Schluessel, Konflikt-Regel (ueberspringen /
ersetzen) als Option.  Aufwand zusaetzlich: Webstreams 0,5 d, Playlisten 0,5 d, Smart Blocks 1 d (Kriterien-Mapping +
Validierung), Podcasts 0,5 d (Feed-Abruf beim Import) -> gesamt mit Shows 4 Tage.  Empfehlung: Go in der Reihenfolge
Shows+Webstreams, dann Playlisten, dann Bloecke/Podcasts; eine Seite, ein Buendel.

### ✅ Import/Export Smart Blocks: Gruppen-Semantik + Datumskriterien korrigiert - gebaut 2026-10-14 (Go 2026-10-14: Format A, ohne Offset, Doku-Korrekturen)
Befund 2026-10-14: README/Manual beschrieben die Gruppen verkehrt ("Gruppe UND, Gruppen ODER"); die Abfrage ODERt
Regeln desselben Feldes in einer Gruppe (die "+"-Zeilen des Editors) und UNDet alles andere.  Relative Datumsregeln
(before/after/between) kamen ohne Einheit an -> Zeile scheiterte mit "Undefined variable $datetimeunit" und liess
einen Block ohne Regeln zurueck (= ganze Bibliothek), bei 'ersetzen' waren die Regeln des bestehenden Blocks weg;
absolute Daten wanderten als UTC hinaus und als Ortszeit zurueck.  Gebaut: value + unit/extra_unit (altes "7 day
ago" wird weiter gelesen), absolute Daten in der Benutzer-Zeitzone, Editor-Pruefungen in der Vorschau, eine
Transaktion je Block, Vorlagen-Beispiel korrigiert, Manual IMPORT_EXPORT/LIBRARY/AUTOLOADING_PLAYLISTS x4, 8 Strings
DE/FR/ES.  Architektur §23.56 Nachtrag (0.69.1).

### ✅ Smart-Block-Abfrage: gleiches Feld in mehreren Gruppen mit Alternativen klammert falsch - gebaut 2026-10-14 (Go 2026-10-14, Architektur §23.58)
Erledigt 2026-10-14: Ansatz (b) umgesetzt; (a)/(c) Vorher/Nachher ueber alle 32 Bloecke der Station identisch
(Anzahl + Hash der sortierten Datei-IDs), 7 Muster-Bloecke treffen jetzt den SQL-Sollwert (4 lagen vorher falsch);
Manual-Grenzhinweis entfernt.  Urspruenglicher Eintrag (Defer, gleicher Tag):
Propel haengt addAnd/addOr an die bestehende Bedingung derselben Spalte; kommt ein Feld in mehreren Zeilen vor und
hat eine spaetere Zeile "+"-Alternativen, entsteht ((A oder B) und C) oder D statt (A oder B) und (C oder D).
Gemessen 2026-10-14: (Rock + Indie) / (Electronic + World) -> 2.923 Titel = nur World (erwartet 0).  Betrifft den
Editor genauso; im Manual als Grenze dokumentiert ("Alternativen nur in der ersten Gruppe des Feldes").
Vorbedingungen fuer ein Go: (a) eigene Evaluierung, weil die Korrektur das Ergebnis bestehender Editor-Bloecke
aendern kann - Stand 2026-10-14 hat kein Live-Block das Muster (SQL-Pruefung), vor dem Umbau erneut pruefen;
(b) Ansatz in Block::getListofFilesMeetCriteria: je Feld eine Criterion-Kette aus einem geklammerten Criterion je
Gruppe bauen (getNewCriterion + addOr innerhalb der Gruppe, Criterion::addAnd zwischen den Gruppen) statt
addAnd/addOr auf die Spalte, Sonderfall NOT ILIKE/<> "oder IS NULL" mitnehmen; (c) Vorher/Nachher-Zaehlung aller
Live-Bloecke (identisch erwartet) + Probe-Muster oben (erwartet 0); (d) ruhiges Sendefenster, die Auswertung laeuft
beim Planen und beim Autoloading.

### ✅ Import/Export: Playlist-Ersetzen atomar machen - gebaut 2026-10-14 (Go 2026-10-14, Architektur §23.58)
ImportExportPlaylists::create loescht bei 'ersetzen' mit deleteAllFilesFromPlaylist vor addAudioClips (eigene
Transaktion); scheitert addAudioClips, bleibt die Playlist leer.  Risiko klein (Eintraege werden vorher
aufgeloest), Vorschlag: dieselbe Propel-Transaktion um create() wie bei den Smart Blocks seit 2026-10-14.
Erledigt 2026-10-14: Eine Transaktion allein reichte nicht - deleteAllFilesFromPlaylist endete mit einem nackten
commit() ohne beginTransaction und haette die aeussere Transaktion vorzeitig festgeschrieben (gemessen: Playlist
danach leer).  Die Methode hat jetzt eine eigene, ausgeglichene Transaktion; Playlists und Smart Blocks laufen ueber
ImportExportType::atomically() (Rollback bis zur Ausgangstiefe, auch nach PHP-Error, Propel-Instance-Pools geleert).
Block::deleteAllFilesFromBlock hatte dasselbe nackte commit() (laeuft nur im Editor: "Leeren" und "Generate"
statischer Bloecke, ohne umgebende Transaktion) - auf Operator-Wunsch am selben Tag ebenfalls ausgeglichen
(gemessen: alt 0 von 5 Eintraegen nach dem Rollback des Aufrufers, neu alle 5; Editor-Verhalten unveraendert).

### 🟡 Stream-Metadaten „nicht weitergeben": Jingle soll „Sendername - Sendungsname" zeigen - Defer 2026-10-15 (Operator: Stand reicht so)

Stand: `cc_files.icy_forward` / `cc_track_types.icy_forward` (Migration 0068,
Commit c4daf1e) sind live; ein verstecktes Paket (`icy_hide=true`,
`show_name`) lässt den Vortitel im Stream stehen, alle weiteren Titel
erscheinen normal. Der Versuch, Titel/Interpret als leere Schlüssel
mitzuschicken (83f2f05), zeigte zwar den Jingle-Text, danach erreichte aber
kein Paket mehr den Icecast-Ausgang (Probe 23:44-23:49) - revertiert
(0fa56e0). Operator 2026-10-15: so belassen.

Vorbedingungen für eine Wiederaufnahme:
- Replikat-Probe: warum liefert der Bus nach einem Paket mit leeren Feldern
  keine Pakete mehr (`metadata.map(id="icy_rewrite", update=true,
  strip=false, insert_missing=false)` + `rt_cross`)?
- Alternative prüfen: das Playout schickt den fertigen Text
  „Sendername - Sendungsname" direkt als `title` (kein `icy_hide`-Zweig,
  keine leeren Felder).
- Abnahme mit `C:/Temp/optd/icy_watch.py HH:MM:SS` und
  `liq_cmd.py "output.icecast.metadata"` um zwei aufeinanderfolgende Jingles.

## Operator-Punkte 2026-10-16 (Library-ID, Massenimport-Duplikate, Zeitumstellung)

### ✅ Bibliothek: Spalte „ID" - gebaut 2026-10-16
Operator: Datei-ID nirgends sichtbar.  Spalte vor „File Name", sichtbar, nur bei Dateien (Playlisten/Bloecke/
Webstreams eigene Nummernkreise -> leer), sortierbar, Bereichssuche.  Gespeicherte Spalten-Layouts einmalig
zurueckgesetzt (Spaltenzahl).  Apache-Neustart fuer den uebersetzten String.

### ✅ Massenimport: `--allow-duplicates` - gebaut 2026-10-16
Befund: nur `bulk_import` prueft md5/source_md5, Upload-Seite und Import-Ordner nie.  Schalter importiert
trotzdem (gleiche Audiodaten, andere Tags); sonst unveraendert (Operator 2026-10-16).

### ✅ Sendungen ueber die Zeitumstellung: Ende zur Wanduhrzeit - gebaut 2026-10-16
Befund: Dauer wurde als verstrichene Stunden addiert -> Herbst 1 h Luecke, Fruehling 1 h Ueberlappung bei
Sendungen ueber 02:00-03:00.  Fix `ShowService::wallClockEnd` (Architektur §23.62), Probe mit 10 Faellen.
Operator-Go wegen 24/7-Betrieb.  Kalender 2026-10-16: keine Instanz kreuzt eine Umstellung, daher kein
Korrekturlauf.  Vor der naechsten Umstellung (2026-10-25) Blick in den Kalender genuegt.

### ✅ Zeitumstellungsnacht 24./25.10.2026 (03:00 → 02:00) - geprüft 2026-10-25
Erster Live-Fall von wallClockEnd.  Befund aus DB, Playout-/Liquidsoap-Log und 24/7-Aufnahmen:
- Instanz 25391 „Electronic Evening" 24.10. 22:00 – 25.10. 04:00 UTC = 6 echte Stunden (00:00–05:00 Wanduhr),
  Autoloading füllte 5:59:56,995 (Budget = echte Dauer), 104 Zeilen, alle 104 gespielt, letzte endet 03:59:56 UTC.
- Playout lief durch beide 02:xx-Stunden (Log in Ortszeit: 711 Zeilen in „02" = zwei Stunden), armed-Zähler stetig,
  past=0, kein Fehler, kein Sprung; Liquidsoap ohne Neustart (nur ID3-Hinweise, ein Harbor-ECONNRESET 03:21).
- Folgesendung „BBC Newsday (Live)" 04:00 UTC = 05:00 CET: TOH-Jingle PLAY um 05:00:00,006, 5/5 Zeilen gespielt.
- 24/7-Aufnahmen: Stundenfiles in Ortszeit; die doppelte Stunde liegt als `2026-10-25 02-00.mp3` (CEST) und
  `2026-10-25 02-00.2.mp3` (CET) vor, beide volle 57,6 MB; 03-00 und 04:00-Rotation normal.

### ✅ Cue-Datei der doppelten Stunde vermischt beide Durchgänge (notiert 2026-10-25) - gebaut 2026-10-28 (Operator-Go, §23.34 Addendum)
**Erledigt 2026-10-28:** `cue_writer` schreibt `hour_start_utc` + `utc_offset` in jedes Sidecar; gehört das Sidecar der
Wanduhr-Stunde zu einer anderen UTC-Stunde, gehen die Marken nach `<Stunde>-00.2.cues.json` (`sidecar_part`, `recording`
= `.2.mp3`), `parts` je Sidecar nur die Dateien der eigenen Stunde (Schonfrist 60 s); alte Sidecars ohne UTC-Felder
werden fortgeführt; Neustart in normaler Stunde unverändert.  7 neue Tests (Doppelstunde, Teile-Aufteilung, Neustart,
altes Sidecar, naive Uhr, Offset-Text).  Wirksam nach PLAYOUT-Neustart; erster Live-Fall 2027-10-31 (Memory-Erinnerung).
Die Datei vom 25.10. bleibt unverändert (Aufbewahrung 10 Tage).

**Ursprünglicher Befund:**
`2026-10-25 02-00.cues.json` führt unter `parts` beide MP3s (beide mit start 02:00:00 / offset 0) und unter `marks`
die 39 Marken beider Stunden gemeinsam, `t` relativ zur selben Wanduhr-Stunde (Marken 16741–16760 CEST, 16779–16783 CET,
nicht nach `t` sortiert).  Für Stufe 2 der Sendungswiederholung (Live-Zeilen als Cue-Scheiben, §23.67) wäre die
Zuordnung Marke → Teil nötig (z. B. `part`-Index je Marke oder eigene `02-00.2.cues.json`).  Betrifft nur die
Herbst-Umstellung (nächste 2027-10-31); ~1 h in `recording_hourly`/Cue-Schreiber.  Vorbedingung: Operator-Go.
Betroffen ist nur die 24/7-Stundenaufnahme der doppelten Stunde 02:00–03:00, unabhängig davon, welche Sendung dann läuft.

### 👁 Beobachtung Frühlings-Zeitumstellung Nacht 27./28.03.2027 (02:00 → 03:00) - Operator-Wunsch 2026-10-25
Die Stunde 02:00–03:00 fehlt.  Erwartung (wallClockEnd, §23.62): eine Sendung über die Umstellung endet zur Wanduhrzeit
und ist eine echte Stunde kürzer; Autoloading füllt gegen die echte Dauer; eine Endzeit in der fehlenden Stunde rückt
auf +1 h (PHP).  Checkliste für den 28.03.2027 beim ersten Kontakt (Memory reminder_dst_spring_2027):
1. Kalender/DB: Instanzen über 01:00–03:00 UTC am 28.03. - Dauer = Wanduhr minus 1 h, keine Lücke, keine Überlappung.
2. Autoloading: Befüllung = echte Dauer (nicht Wanduhr-Dauer, sonst 1 h Überhang).
3. Playout-/Liquidsoap-Log 01:30–03:30 Ortszeit: kein Sprung, kein Abbruch; Stunde „02" fehlt im Ortszeit-Log.
4. 24/7-Aufnahmen: keine Datei `02-00`, Datei `03-00` beginnt direkt nach `01-00`; Cue-Dateien plausibel.
5. Folgesendung nach der Umstellung startet pünktlich; Ergebnis in BACKLOG/Memory festhalten.

### Zaehler „X of N tracks" ueberlappt Suchbegriff (Schedule Tracks) - erledigt ohne Eingriff
Operator 2026-10-16: tritt nicht mehr auf.  Nicht weiter verfolgt.

### 🟡 Legacy-PHPUnit wiederbeleben (Defer, Operator 2026-10-16)
`frontend/legacy/tests` stammt aus der PHPUnit-4-/PHP-5-Zeit (`PHPUnit_Framework_TestCase`, eigene Test-DB
`tests/config`), vendor/bin hat kein phpunit.  Legacy-Logik wird mit Bootstrap-Probe-Skripten geprueft
(C:/Temp/optd, Muster importexport_test.php; z. B. dst_wallclock_probe.php).  Wiederbeleben = PHPUnit 10 per
Composer, Tests auf `PHPUnit\Framework\TestCase` + Attribute heben, Test-DB-Setup unter Windows; ca. 1-2 Tage.
Vorbedingung: groesserer Legacy-Umbau steht an (sonst Nutzen zu klein, Legacy weicht langfristig).
Zwischenstand: `scripts/run_tests.ps1` (2026-10-16) buendelt die drei Python-Suiten mit den noetigen Variablen.
**Stand 2026-10-28 (Operator: Defer bestaetigt):** Bestand = 6 Dateien / 32 Tests (26 davon ShowService), ~2.300 Zeilen;
4 Dateien erben von `Zend_Test_PHPUnit_DatabaseTestCase` (DbUnit, seit PHPUnit 9 tot), `AirtimeInstall` legt je Test eine
frische DB an (Linux-gepraegt).  Heute 75 Probe-Skripte in C:/Temp/optd.  Empfehlung fuer den Fall des Vorziehens: nicht
portieren, sondern klein neu — PHPUnit 10/11 als Dev-Abhaengigkeit, eigener Basisfall mit Transaktion/Rollback gegen eine
Test-DB (Installer nur mit Test-Praefix im DB-Namen), Probe-Skripte nach und nach als Tests ins Repo; ~0,5 Tag Geruest +
~1 h je Probe.  Risiko fuer den Sendebetrieb keins, solange die Test-DB einen eigenen Namen traegt.

### ✅ Settings -> Local Machine -> Import Folder: Kontrollkaestchen fuer Massenimport-Duplikate - gebaut 2026-10-16
cc_pref `bulk_import_allow_duplicates` (Standard aus), speichert beim Anklicken (POST preference/bulk-import-save),
`bulk_import` liest es als Vorgabe, `--allow-duplicates` schaltet je Lauf ein.  Manual LOCAL_MACHINE ×4.

## Backup und Teaser (Operator 2026-10-16)

### ❌ Backup: Recordings in den Medienspiegel aufnehmen (Operator 2026-10-16 -> Backlog) - Operator erledigt es manuell 2026-10-28
**Operator 2026-10-28:** kein Umbau; stattdessen ein neues Backup inklusive Medien von Hand, alte Backups werden gelöscht
(sie sind überflüssig).  Kein Code.  Ursprüngliche Notiz:
Befund: Medienspiegel (robocopy, backup.py) umfasst nur die Bibliothekswurzel D:/stor; die 24/7-Aufnahme
(D:/recordings/24-7, ~12 GB, 10 Tage Aufbewahrung) und die Sendungsaufnahmen (C:/Users/studio/Music/Show
Recordings) sind nicht gesichert.  Backup-Ziel stand am 16.10. noch auf D:/backups (gleiche Platte wie
Bibliothek), E: wird gerade formatiert -> Operator stellt um.  Idee: Settings -> Backup Haekchen
"Include recordings", robocopy der beiden Ordner nach <Backup>/recordings, Verifikation wie Medienspiegel;
~2 h mit Doku.  Empfehlung: Recordings auf D: lassen, nie direkt auf die USB-Platte aufnehmen.

### 🟡 Backup: Wiederherstellen per Knopf / Skript (evaluiert 2026-10-24, Operator: kein Go, alle drei Optionen ins Backlog)
**Heute:** Settings → Backup nennt das Wiederherstellen (seit 24.10. als erster Abschnitt) einen bewussten
Offline-Vorgang: Dienste stoppen (Apache, Playout, Analyzer, Worker, API), `db.dump` aus dem ZIP mit
`pg_restore` zurück, Dienste starten (`docs/operator/BACKUP.md` §7, Handbuch Backup §6).  DB ~23 MB → Restore in
Sekunden; Restore-Probe A6.2 am 07.10. in eine Wegwerf-DB bestanden; die Rolle `rastatime` darf Datenbanken
anlegen (kein Superuser nötig).  **Kern-Hürde eines Knopfs:** er lebt in der Weboberfläche, die dafür gestoppt
werden muss → die Arbeit braucht einen eigenständigen Ablauf außerhalb von Apache/API; die UI löst nur aus und
zeigt das Ergebnis nach dem Neustart.
**Optionen:**
- **A - Knopf in der UI:** „Restore…" je Zeile unter „Existing backups", Bestätigung durch Eintippen des
  Sicherungsnamens, nur Admin; ausgeführt von einer einmal registrierten Aufgabe „RASTATIME-Restore" (SYSTEM):
  (1) Sicherheitskopie des aktuellen Stands, (2) Dump in eine **Neben-DB** zurückspielen und prüfen - die
  laufende DB bleibt unberührt, (3) erst dann Dienste stoppen und **umbenennen** (`rastatime` →
  `rastatime_before_<Zeit>`, neu → `rastatime`, Sekunden), (4) Migrationen, Dienste starten, Status schreiben.
  Liquidsoap und Icecast laufen weiter (Standby/Fallback hält die Hörer); Rückfall = zurück umbenennen.
  Aufwand ~1,5-2 Tage (API-Endpunkt, Auslöser, Statusdatei, UI, Tests, Handbuch ×4).
- **B - halbautomatisch:** Knopf „Restore vorbereiten" macht (1)+(2) und meldet „bereit"; den Tausch stößt der
  Operator per Skript an.
- **C - nur Skript:** `rt-restore.ps1` mit demselben sicheren Ablauf (Neben-DB, Umbenennen, Rückfall), aus
  einer Admin-Shell.  Kern von A und B; ~½ Tag mit Probe an einer Wegwerf-DB.
**Abwägung:** Restore ist der seltene Notfall - dann zählt ein sicherer, schneller Weg mit Rückfall (bringt
schon C).  A spart im Notfall die Admin-Shell, legt aber eine DB-ersetzende Aktion in die Weboberfläche, die
von jedem Admin-Login erreichbar ist (öffentlich erreichbare Station).  Empfehlung bei der Evaluierung: C
zuerst, A erst wenn C sich bewährt hat (Knopf = nur Auslöser für dasselbe Skript), B unnötig.
**Vorbedingungen (alle Optionen):** Operator-Go; Probe des Umbenennens in einem ruhigen Sendefenster (~1-2 min
Weboberfläche weg); Restore-Drill A6.2 bleibt die regelmäßige Prüfung der Dumps.

### ✅ Teaser-Automatik Stufe 1 - gebaut 2026-10-16 (Go 2026-10-16, Architektur §23.63)
Jingle -> Sendung + Typ (show/today/tomorrow) an cc_files (Migration 0069), Track-Editor + Mehrfach-Bearbeitung,
Bibliotheksspalte "Teaser"; Smart-Block-Kriterien teaser_show / teaser_type / teaser_fits; Fuellkontext
(Instanz, Sendung, Slot) aus Autoloading (Intro=Start, Outro=Ende, Inhalt=Kettenende) und Scheduler
(Ende der Vorgaengerzeile).  Operator-Regeln: nie die befuellte Sendung, nie eine Sendung, die fuer heute vorbei
ist (today/show), tomorrow nur bei Ausstrahlung am Folgetag.  Erweiterung: "Exclude tracks/artists played
lately" zaehlt geplante Zeilen im Fenster (beide Richtungen).  Trockenprobe in Transaktion bestanden.
Abnahme-Rueckmeldung 2026-10-16: mehrere Sendungen je Jingle -> Verknuepfungstabelle cc_file_teaser (Migration 0070),
Mehrfachauswahl in beiden Editoren; Fixes: Sendungsliste (UNION-ORDER BY), leere Bibliothek nach 0069 (74cd18c).
Migration 0070 gelaufen, Abnahme 2026-10-16 18:15 bestanden (Spalte, Mehrfach-Bearbeitung, Block, Testsendung 18:15:
Intro "morgen"-Jingle, Outro Showteaser, Rotation).  Nachbesserungen aus der Abnahme: Bereitschaftspruefung (dde697c),
Typ zuerst (781d200), Pool-Dropdown-Widget (06491c9), Spaltenzusatz nur bei Tagesteasern.

### ✅ Teaser-Automatik Stufe 2 - gebaut 2026-10-16 (Go 2026-10-16 nach der Abnahme von Stufe 1)
Kalender-Kontextmenue "Teasers" je Sendung (Admin/PM): Jingles mit Typ, weiteren Sendungen, Loesen, Picker zum
Verknuepfen mit Typwahl.  Abnahme Operator 2026-10-16 19:40 bestanden (Fixes: isUserType statt isAdminOrPM, JSON-Kontext,
Skript im Wurzelelement).  Nicht gebaut (bei Bedarf): Anzeige in der Sendungs-Vorschau, Bibliotheksfilter
"Teaser der Sendung X".


### ✅ Windows-Updates Oktober 2026 + Lenovo-Firmware - installiert 2026-10-23 (Operator); Windows 11 26H2 bleibt 🟡 DEFER
**Stand 2026-10-23 (Aufräum-Durchgang, Operator hat installiert und um 18:01 neu gestartet):** Build 26200.9711
(KB5127648 + KB5127690 + KB5127647), BIOS M5OKT41A (1.65) per Lenovo Commercial Vantage.  Neustart geprüft:
Tascam per Name (PortAudio 11 WASAPI / 4 MME), Line-In-Capture bereit, Liquidsoap 18:01:19 mit gültiger
Stereo-Tool-Lizenz und Icecast-Mounts, Aufhol-Start 'To Ramona' bei +165 s, Preflight ohne Warnungen, alle
10 Dienste laufen.  BIOS-Vergleich gegen den Snapshot vom 16.10. (neuer Snapshot
`C:/Temp/optd/bios_settings_M5OKT41A_2026-10-23.txt`): AfterPowerLoss = Last State unverändert; vom Update
umgestellt: SecureBoot Disabled → Enabled, HardDiskPre-delay 12 s → Disabled, OptionKeysDisplay Enabled →
Disabled (+ OptionKeysDisplayStyle entfallen), PhysicalPresenceforClear Disabled → Enabled - Operator
entscheidet, ob etwas zurückgestellt wird (Boot lief mit den neuen Werten).  **Offen:** TPM-Firmware
15.25.19744 (WMI meldet weiterhin 15.24.18954; Windows Update listet sie und das Lenovo-Paket 1.0.0.65 noch),
Dell-Monitor-INF bleibt bewusst aus.
Stand 2026-10-16 (nur gelesen, nichts installiert): Windows 11 Pro 25H2 Build 26200.9457 (KB5129195 vom 15.09.),
BIOS M5OKT3EA (1.62), BitLocker aus, Richtlinie "nur benachrichtigen, nie selbst neu starten" aktiv (WINDOWS_24_7.md).
Empfehlung Go - der Operator installiert im Wartungsfenster nach dem 03:30-Backup (WINDOWS_24_7.md §3, danach
RESTART_ORDER.md), drei getrennte Schritte mit je einem Neustart:
(1) KB5127648 (2026-10 kumulativ, 26200.9711) + KB5127690 (.NET) + KB890830 (MSRT).  Die bekannten Probleme treffen
    hier nicht: USB Audio Class 1.0 (Tascam US-16x08 laeuft ueber den TEAC-Treiber, nur dessen MIDI-Teil ueber
    usbaudio; das Problem kam schon mit dem September-Update, das seit 15.09. ohne Stoerung laeuft), RDP aus,
    kein 802.1X (dot3svc gestoppt).
(2) Lenovo System Firmware 1.0.0.65 = BIOS M5OKT41A (1.65, 2026-08-25): bringt die Sicherheitskorrekturen von
    M5OKT3FA (LEN-213045/-213178/-213835) und M5OKT40A (LEN-217092/-216819).  Danach BIOS-Einstellungen gegen
    C:/Temp/optd/bios_settings_M5OKT3EA_2026-10-16.txt vergleichen (Lenovo: Einstellungen evtl. neu setzen;
    wichtig AfterPowerLoss = Last State).
(3) Lenovo TPM Firmware 15.25.19744 (2026-07-29), nach dem BIOS.
Nicht installieren: Dell U2419HC Monitor-INF (2018, rein kosmetisch, Treiber bleiben per Richtlinie aussen vor).
26H2 DEFER: Freischaltpaket auf derselben Codebasis wie 25H2 (gleiche Fehler, gleiche Korrekturen), kaum Neues;
25H2 Pro wird bis 2027-10-12 versorgt.  Vorbedingungen fuer ein Go: (a) Schritt (1) installiert (Voraussetzung des
Pakets: KB5124010 oder spaeter); (b) einige Wochen ohne neue 26H2-spezifische Known Issues oder Safeguard Holds
(Windows Release Health pruefen); (c) Wartungsfenster wie oben, ein Neustart; spaetestens vor Oktober 2027.

## Wiederholungen automatisieren (Operator 2026-10-18)

### ✅ Wiederholung von Sendung, Stufe 1 - gebaut 2026-10-18 (Go 2026-10-18, Architektur §23.65)

Sendung B wählt Sendung A als Quelle (Edit Show → Autoloading Playlist →
„Repeat of show"); kurz vor dem Start wird der Inhalt der zuletzt
beendeten A-Instanz kopiert (Jingles eingeschlossen - das Track-Typ-Flag
„Copy into Repeats" wurde am selben Tag wieder entfernt, Migration 0072),
das Autoloading füllt die Restzeit; Ketten erlaubt,
Kreise verboten; Löschsperre für noch gebrauchte Titel.  Migration 0071
live 2026-10-18 17:27, Probe bestanden (repeat_e2e_probe.php); Abnahme
2026-10-18 18:36 durch den Operator: „testwhc“ (19:40) wurde 65 min vor dem
Start mit den 5 Zeilen von „testshowc“ (17:40) befüllt, identische Reihenfolge.
Nebenbefund dabei behoben: Quellenliste blendete Sendungen der nächsten zwei
Stunden aus (NOW() ohne UTC, 737f347/0b8838b).

### Dayteaser nach dem BBC-Webstream fehlte - Befund 2026-10-21, Operator-Entscheidung ohne Code

Der zweite Dayteaser-Block (50,05 s, Typ Jingles mit 0 s Crossfade, also ohne Ueberlappung) passte nach dem
304-s-Webstream um 0,1 s nicht in die 7-min-Sendung; die Befuellung liess ihn aus, der Auto DJ fuellte die
49,9 s mit einem kurzen Musiktitel.  Operator 2026-10-21: Webstream auf 303 s kuerzen (kein Code).  Nicht gebaut:
Toleranz von 0,5 s Ueberhang fuer das letzte Element in `AutoPlaylistManager::insertFitting` (waere die
robuste Variante, falls das Muster bei anderen Laengen wiederkehrt).

### ✅ Wiederholung von Sendung, Stufe 2: aufgezeichnete Live-Sendungen - gebaut 2026-10-20 (Go 2026-10-20, Architektur §23.67)

Live-Sendungen (DJ, Line-In) haben keine kopierbaren Sendeplan-Zeilen;
die Wiederholung muss die Show-Aufzeichnung (Record-per-Show, MP3/AAC/
OGG/Opus nach Settings → Local Machine) abspielen.  Vorbedingungen:
1. Stufe 1 eine Woche im Betrieb (Kopie, Löschsperre, Autoloading-Rest).
2. Signal „Aufnahme fertig" vom Playout an Legacy (Pfad + Instanz-Id),
   Import der Datei über den Import-Ordner/Analyzer in einen Track-Typ
   „Recordings", Verknüpfung
   Datei ↔ A-Instanz (`cc_show_instances.file_id` existiert).
3. `fillDue()` wartet bei einer Live-Quelle auf den Import und legt die
   Aufnahme als einzige Zeile in B (Länge = Aufnahmedauer, Rest
   Autoloading).
4. Aufbewahrung: Recording-Retention darf die Datei nicht vor der
   Wiederholung löschen.
Aufwand grob 300-500 Zeilen Playout + Legacy, 1-2 Tage plus Beobachtung
einer echten aufgezeichneten Sendung.
Gebaut 2026-10-20: Vorbedingung 2 kam mit „Copy Show Recordings into Library" (§23.66); Line-In-Zeilen
werden zu Cue-Scheiben der Aufnahme, Original ohne Zeilen = ganze Aufnahme, Warten bis 5 min vor Start,
Löschsperre fuer die Aufnahme, Scheduler uebernimmt explizite Cue-Werte.  Proben repeat2_probe.php +
repeat2_e2e_probe.php bestanden.  OFFEN: Abnahme des Operators mit „Listen Up Test" → „Listen Up WH".

### 🔴 Wiederholung von Sendung: DJ-per-Harbor-Anteile als Cue-Scheiben der Aufnahme - HOLD (Operator: kein Go 2026-10-23)

Offener Rest von Stufe 2: Line-In- und Webstream-Zeilen werden seit 2026-10-20/21
durch Cue-Scheiben der Aufnahme ersetzt, ein per Harbor verbundener DJ aber
nicht.  Der Sendeplan weiss nicht, ob ein DJ verbunden war (Fallback-Playlist
steht als normale Zeilen drin, der Quellen-Umschalter blendet den DJ darueber);
cc_live_log wird seit der Liquidsoap-Umstellung (Mai 2026) nicht mehr
geschrieben, Harbor-Ereignisse stehen nur im Playout-Log.  Folge heute: eine
DJ-Sendung mit Fallback-Playlist wird als Zeilenkopie wiederholt (Playlist
statt DJ); nur ein Original ganz ohne Zeilen bekommt die ganze Aufnahme.

Vorschlag (2026-10-19, kein Go): Playout schreibt jedes Harbor-Ereignis
(Master/Show, an/aus, Zeitstempel) in die DB (cc_live_log existiert, ~80
Zeilen); beim Befuellen gelten Line-In-Zeilen, Webstream-Zeilen und DJ-
Zeitraeume gleichermassen als Live-Bereiche -> Cue-Scheiben, von einem DJ ganz
ueberdeckte Playlist-Zeilen fallen weg, angeschnittene werden gekuerzt; kam
kein DJ, bleibt es die Zeilenkopie.  Nur die Verbindung zaehlt, nicht die
Konfiguration "DJ erlaubt".  Aufwand ~100-150 Zeilen Playout + Legacy.
Operator 2026-10-23: kein Go, in den Backlog.  Wiederaufnahme nur auf
Operator-Wunsch; Vorbedingung dann: Harbor-Ereignisse persistent (Punkt 1 oben).

## Operator-Punkte 2026-10-19 (Kalender, Library-Ordner, Sekundaerfarbe, WebP)

### ✅ Kalender: Wochentag-Vorauswahl bei „Repeats" + Breite nach „Edit Show" - gebaut 2026-10-19

Beides Operator-Meldungen: der angehakte Tag war immer „heute" (`attr("value")`
statt `.val()`), und der Kalender blieb nach dem Schließen des Formulars schmal
(FC6 misst nur beim Fenster-Resize, jetzt `updateSize()` in `windowResize()`).
Commit e3d9aa7.

### ✅ Zeitumstellung: Sendung 00:00-05:00 „im Kalender bis 6:00 sichtbar" - Ursache gefunden und behoben 2026-10-19

Befund: DB (Instanzen der importierten Sendung 683 und der neu angelegten 1230:
alle 00:00-05:00 Ortszeit, 5 h), Event-Feed (`getFullCalendarEvents`, Probe
`C:/Temp/optd/calfeed_probe.php`) und FullCalendar 6 im Browser-Harness
(Tag/Woche/Monat mit den Live-Optionen, Probe im eingebauten Browser) zeigen
alle 00:00-05:00.  Die Zeitumstellung ist in der Nacht 24./25.10. (03:00 →
02:00), nicht am 26.10.  Vorbedingung: Screenshot des Operators mit Ansicht
(Tag/Woche/Monat), Browser und Uhrzeit der Beobachtung; ggf. Browser-Zeitzone
pruefen.
Aufloesung (Screenshots des Operators, Sendung Sonntag 00:00-05:00 ueber die Umstellungsnacht 25.10.):
`ShowFormService::calculateDuration` rechnete in echten Stunden (6 h) und speicherte „06:00" als
Dauer; Fix = Wanduhr-Differenz.  Show 1239 „Electronic Evening" muss neu angelegt werden.

### ✅ Mehrere Library-Ordner -> „Copy Show Recordings into Library" - gebaut 2026-10-19 (Go 2026-10-19: Option A mit Kontrollkaestchen, Architektur §23.66)

Evaluierung 2026-10-19: Eine echte zweite Wurzel ist ein Architektur-Umbau -
alle 21.739 `cc_files.filepath` sind relativ zu EINER Wurzel
(`Application_Common_Storage::root()`, API `storage/root.py`, PLAYOUT-Cache,
Analyzer `import_directory`, Umzugs-Job, Backup-Spiegel); `cc_music_dirs` gibt
es nicht mehr.  Empfehlung: nicht die Wurzel vervielfachen, sondern die
Aufnahmen in die Bibliothek importieren (Kopie nach `D:/stor/imported/...`,
Track-Typ „Recordings", Original bleibt in `D:/recordings/shows`).  Das ist
zugleich Vorbedingung 2 von „Wiederholung von Sendung, Stufe 2".  Optionen:
A) Playout meldet „Aufnahme fertig" → Legacy importiert die Datei sofort
(Metadaten Sendung/Datum, Verknuepfung zur Instanz; ~1 Tag).  B) zweiter
Import-Ordner im Kopiermodus fuer den Scanner (5-min-Takt, MD5-Dedup; ~0,5 Tag,
ohne Instanz-Verknuepfung).  Operator 2026-10-19: Option A mit Kontrollkaestchen
"Copy Show Recordings into Library" (Settings -> Local Machine -> Show Recording).  Gebaut 2026-10-19
(Playout meldet api/recording-finished, Legacy importiert getaggte Kopie als Track-Typ "Recordings",
Verknuepfung cc_show_instances.file_id, Duplikate ueber md5/source_md5).  OFFEN: PLAYOUT-Neustart durch den
Operator, Abnahme mit einer aufgezeichneten Testsendung.

### ✅ Sekundaerfarbe der Oberflaeche einstellbar (Operator-Frage 2026-10-19) - gebaut 2026-10-26 (Operator-Liste 2026-10-26)

**Ergebnis:** Settings → General → Secondary Color (`ui_secondary_color`, Standard `#1adeff`) faerbt
Fortschrittsbalken der Sendung, Markierung des aktiven Eintrags im Dashboard-Menue und in den Untermenues,
den aktuellen Titel in Scheduled Shows und die `.btn-new`-Knoepfe (fuer weisse Schrift nur bis Kontrast 4,5:1
abgedunkelt).  Details CHANGELOG 2026-10-26, Architektur §23.43 Nachtrag.

**Urspruenglicher Befund:**


`#02cef9` kommt in der gesamten Oberflaeche genau einmal vor: Fortschrittsbalken
der laufenden Sendung im Dashboard (`styles.css` `.progressbar .progress-show`
samt PNG-Streifen).  Eine Einstellung wie „Primary Color" (`ui_accent_color`,
`Application_Model_AccentColor`, 2026-09-29) waere technisch ~2 h (zweite
Praeferenz, Palette `--rt-secondary*`, Manual ×4), braucht aber die Liste der
Elemente, die der Operator als „Sekundaerfarbe" wahrnimmt.  Vorbedingung:
Screenshot/Liste der gemeinten Stellen.

### ✅ Show-Logos als WebP (Operator-Frage 2026-10-19) - gebaut 2026-10-25 (Operator-Go 2026-10-25)

**Ergebnis:** WebP an allen Logo-Stellen: Show-Logo (Formular-Validator, REST-Upload mit MIME-Liste,
`common.js`), Stationslogo, Auto-DJ-Logo, Show-Import (Logos im Bündel).  `ImageSize` schreibt WebP
(Qualität 90) und erhält jetzt den Alphakanal von PNG/WebP beim Verkleinern; ein unbekannter Typ endet als
"Bad file extension" statt ErrorException.  Probe: 1200×800-WebP mit Transparenz → 600×400 WebP,
transparente Hälfte bleibt transparent, finfo `image/webp`, Validator OK.  Handbuch AUTO_DJ / SETTINGS /
IMPORT_EXPORT (wo vorhanden ×4).  Upload im Browser durch den Operator ausstehend.

**Ursprünglicher Befund:**

Heute abgelehnt an drei Stellen: `AddShowStyle` (Extension-Validator
jpg,jpeg,png,gif), `Rest_ShowImageController` (MIME-Liste + Erweiterungs-Map),
`common.js validateMimeType`.  GD hat WebP-Unterstuetzung (imagecreatefromwebp/
imagewebp vorhanden), `ImageSize` arbeitet mit `imagecreatefromstring` und
schreibt per `image<ext>`; Auslieferung `api/show-logo` nimmt den MIME-Typ
per `mime_content_type`.  Landing-Hintergrund und Widget-Cover akzeptieren
WebP bereits.  Aufwand ~1 h inkl. Stationslogo (`GeneralPreferences`) und
Manual CALENDAR ×4.

## Metadaten und Audio-Analyse (Evaluierung 2026-10-21)

### ✅ Bibliothek: "Re-read Tags" - gebaut 2026-10-21 (Go 2026-10-21, Architektur §23.69)

In Windows nachbearbeitete Dateien: RASTATIME liest nie von selbst nach (DB = Wahrheit).  Knopf neben
"Cue Points": API `files/reread-tags` mit dem Tag-Leser des Analyzers, Whitelist der Tag-Felder,
RASTATIME-Spalten bleiben, Bestaetigung im Dialog.  Kein automatischer Abgleich (wuerde Editor-Aenderungen
stillschweigend ueberschreiben).  Abnahme 2026-10-21: Knopf im Browser bestaetigt (Operator), Live-Probe des
Endpunkts mit zwei Dateien, deren Tags der DB entsprechen: 2 gelesen, 0 geaendert, Zeilen unveraendert.

### ✅ Metadaten Energy, Tempo, Key, Timbre - Stufe 1 (Energy + Helligkeit) seit 2026-11-14 (§23.115), Stufe 2 (Tempo + Key) seit 2026-11-15 (§23.116/§23.117), Hörprobe bestanden 2026-11-16; Stufe 2b GetSongBPM DEFER

Evaluierung: moeglich (Mood-Detector, MIT, librosa-basiert, ~2 s je Titel, 30 s aus der Mitte; Tempo per
Beat-Tracking, Energy RMS, Key per Chroma, Brightness; Mood per Regeltabelle, nur DJ/Electronic-Kategorien,
Pop/Rock/Jazz fehlen).  Plan in zwei Stufen: 1) objektive Werte Tempo (nur wenn bpm leer), Key, Energy,
Timbre als Spalten + Editor + Bibliothek + Smart-Block-Kriterien + Batch fuer den Bestand (24.900 Titel
x 2 s = ~14 h, niedrige Prioritaet); Tags per mutagen (TBPM/TKEY/TMOO/TXXX) beim Import, bei
Bestandsdateien md5-Nachzug und nie bei geplanten Dateien.  2) Mood-Regeln inkl. Pop/Rock nach Sichtung
der Stufe-1-Zahlen.  Aufwand ~2 Tage.  Vorbehalt des Operators: librosa zieht numpy, scipy, numba,
soundfile nach sich - groesste neue Abhaengigkeit seit Django 5.2, auf Windows/Python 3.13 erst zu benchen.
Vorbedingung fuer ein Go: Bench in einer separaten venv (Installierbarkeit, Laufzeit je Titel,
Speicher), danach Entscheidung.
Bench 2026-10-21 (`C:/Temp/optd/librosa_bench/`, eigene venv, Produktivsystem unberuehrt): librosa 1.0.0
mit numpy 2.5.4, scipy 1.18.1, numba 0.68.0, scikit-learn 1.9.1, soundfile 0.14.0 installiert sich in 58 s,
414 MB; 35 Bibliothekstitel (30 s aus der Mitte, 22,05 kHz): erster Titel 7,6 s (JIT), danach 0,30 s je
Titel (max 0,38 s), RSS-Spitze 301 MB -> Bestand 24.900 Titel ~2 h statt der geschaetzten 14 h.
Qualitaet: Tempo gegen vorhandene TBPM-Tags bei 15 Titeln nur 5 exakt, 6 halb/doppelt (Oktavfehler),
4 daneben -> Tempo nur mit Halb/Doppel-Korrektur und Abgleich gegen vorhandene bpm brauchbar; Energy und
Brightness robust; Key plausibel, aber ohne Referenzdaten unverifiziert.  Entschaerfung des
Abhaengigkeits-Vorbehalts: Analyse als eigener Worker-Prozess in einer getrennten venv (Aufruf per
Subprozess aus dem Analyzer), die Produktiv-venv bleibt unveraendert.  Operator 2026-10-23: bleibt im
Backlog (Defer), Bench-Umgebung C:/Temp/optd/librosa_bench bleibt fuer einen spaeteren Anlauf liegen.  Alternative ohne librosa: Tempo/Key/Energy per ffmpeg-Filtern
(ebur128/astats liefern Energie, kein Tempo/Key) - nur Teilabdeckung.

**Neubewertung 2026-11-14 (Operator will das Thema angehen; Entscheidung offen).**  Neue Fakten:
Bestand 25.020 Titel (24.224 music); `bpm` nur bei 37 Titeln, `mood` bei 24 (fast nur „<Unbekannt>“),
keine Key-Spalte; Stichprobe 1.500 Musikdateien (mutagen, nur lesen): 0 mit Key-Tag, 12 mit BPM-Tag,
11 mit Mood-Tag -> es gibt praktisch keine Referenzdaten, der alte Plan „Tempo nur wenn bpm leer,
Abgleich gegen vorhandene bpm“ ist hinfällig; prüfen lässt sich nur per Hörprobe.  Smart Blocks (142)
filtern heute nach album_title (108) und genre (50).  Bench-venv läuft noch (librosa 1.0.0, Python 3.13.14
wie produktiv; aktuell 1.0.1).  Essentia (bessere Key/Tempo-Erkennung) hat keine Windows-Wheels -> raus.
ffmpeg 9.0.1 des Analyzers kann `aspectralstats`: Spektral-Schwerpunkt (Helligkeit) und Spektral-Fluss
auf 30 s aus der Mitte in 0,1 s je Titel (8 Titel, `C:/Temp/optd/librosa_bench/ffmpeg_spectral_probe.py`),
ohne neue Abhängigkeit, aber ohne Tempo und Key.  Befund: rohe „Energie“ (RMS im Bench, Fluss hier) misst
vor allem die Mastering-Lautheit (Fluss 0,004 bei -25,1 LUFS, 0,07 bei -7,9 LUFS) -> nur pegelbereinigt
sinnvoll (auf -23 LUFS gerechnet; loudness_lufs liegt für jeden Musiktitel vor).
Optionen: A) Analyse im Import-Pfad (Subprozess je Datei: ~8 s JIT je Titel, Massenimport +1 Tag,
librosa-Fehler im Import); B) eigener Merkmal-Worker als Windows-Aufgabe (Muster RecordingCopy,
niedrige Priorität, ein Thread), füllt Musiktitel ohne Werte, Bestand und Neuimporte über denselben Weg,
Import und Playout unberührt; C) nur ffmpeg (Energy + Helligkeit, kein Tempo/Key).
Empfehlung: Stufe 1 = B mit ffmpeg: Energy 1-10 (pegelbereinigt, Fluss + Lautheitsumfang) und
Helligkeit 1-10 (= lesbares Timbre), nur in der DB (keine Tags in Dateien), Worker füllt nur leere Werte,
Hand-Edit gewinnt, Smart-Block-Kriterien (Muster Country/BPM in Criteria.php), Bibliothek + Edit Track;
Bestand ~45 min; Kalibrier-Hörprobe (~20 Titel quer über die Skala) vor der Freigabe der Kriterien.
Aufwand ~1,5 Tage.  Stufe 2 Tempo + Key per librosa in eigener venv im selben Worker: Defer bis Stufe 1
im Einsatz ist (Tempo-Oktavfehler 6/15, keine Referenz); Key ohne tonart-bewusste Reihenfolge der Titel
kaum nutzbar.  Mood-Regeln (nur DJ/Electronic): No-Go.
Frage des Operators 2026-11-14: Tempo (und Key) von Online-Portalen holen, eigene Analyse nur als Rückfall?
Geprüft: songbpm.com verbietet automatischen Zugriff (AGB Abschnitt 3, Daten von der Spotify-API);
Tunebat ohne bekannte API, AGB-Seite für automatische Leser gesperrt; ReccoBeats kostenlos ohne Schlüssel,
aber keine Suche nach Künstler/Titel (nur IDs) und kein Key; Spotify hat audio-features im November 2024
für neue Apps geschlossen.  Einzige saubere Quelle: GetSongBPM-API (kostenlos, API-Schlüssel, 3.000
Anfragen/h, sichtbarer Backlink auf der Sender-Website Pflicht, sonst Sperre ohne Vorwarnung; Seite für
automatische Leser gesperrt, Angaben aus der Websuche).  Bibliothek: 0 Musiktitel mit gültiger ISRC ->
Abgleich nur über Künstler + Titel, 1.376 Titel mit Remix/Edit/Live/Version im Titel (Versions-Risiko).
Portalwerte sind selbst Schätzungen (meist Spotify-Herkunft), keine Wahrheit.  Vorschlag: eigene Analyse
für alle, Portal als Schiedsrichter - Portal-Tempo nur übernehmen, wenn es zum eigenen Wert passt (±3 %
oder halb/doppelt -> Oktave vom Portal), sonst eigener Wert als „unsicher“; vorher 200-Titel-Stichprobe
(Trefferquote, Übereinstimmung).  Vorbedingungen: Konto + Backlink + Schlüssel durch den Operator.
**Operator-Go 2026-11-14: Stufe 1, danach Stufe 2.**  Stufe 1 gebaut 2026-11-14 wie empfohlen (ffmpeg, Option B):
Migration 0085 (`energy`, `brightness`, `audio_features`), `manage.py analyze_audio_features`, Aufgabe
RASTATIME-AudioFeatures (alle 10 min, SYSTEM), Library-Spalten, Edit Track, Kriterien; Hand-Wert gewinnt,
nur DB.  Skala aus 823 Kalibrier-Tracks (`C:/Temp/optd/features_calib/`), nach dem Bestandslauf aus dem
ganzen Bestand nachkalibrieren (`--rescale`).  Abweichung vom Vorschlag: die Kriterien sind sofort nach der
Migration sichtbar (wie Country); die „Freigabe“ ist die Reihenfolge Migration -> Bestandslauf -> Hörprobe ->
Blöcke bauen.  Bulk-Edit für die beiden Felder nicht in Stufe 1.  Migration 0085 + Registrierung der Aufgabe
durch den Operator 2026-11-14 abends, Bestandslauf läuft (je Runde ~1.000 Tracks in ~2 min, 137 Tracks unter
10 s bleiben leer, 5 Aufnahmen/Tracks mit stiller Mitte nicht messbar); Legacy-Probe nach der Migration 16/16.
Bestandslauf fertig 2026-11-15 00:16 (24.873 Tracks); Skala 2 aus den Dezilen aller 24.209 Musiktracks 2026-11-15
(`--rescale`, 7 s, Stufen 2.420 ± 15).  Offen: Hörprobe (Library nach Energy sortieren).  Stufe 2 (Tempo + Key
mit librosa in eigener venv, GetSongBPM als Schiedsrichter sobald Konto/Schlüssel da) folgt.

**Stufe-2-Stichprobe 2026-11-14** (`C:/Temp/optd/librosa_bench/sample2.py`, Bench-venv, nur lesen; 37 Musiktitel
mit bpm-Tag + 200 zufällige): ffmpeg dekodiert denselben 30-s-Ausschnitt wie Stufe 1 -> **0,31 s je Titel**
(Median, max 0,51 s; Oktober-Bench mit librosa.load ~2 s) -> Bestand ~2,2 h.  Tempo: der Beat-Tracker liefert
ein ~5-%-Raster (Hop 512: 117,5/123,0/129,2 ...); Tempo aus der Regression der Beat-Zeiten ist feiner und kostet
nichts extra -> innerhalb 3 % inkl. Oktave 28/37 (76 %), davon nur 11 in derselben Oktave: die Referenz ist
fast nur World/Reggae mit Tags in halber Zeit (59-80), gemessen wird Doppelzeit (120-160).  Die Oktave ist
eine Konvention, keine Messfrage; das Verhältnis halbe/doppelte Tempogramm-Stärke trennt nicht (0,75-1,28 bei
fast allen) -> taugt nicht als „unsicher“-Merkmal.  Key: Verteilung plausibel (C/G/D/A/E-Dur, a/e/d-Moll vorn,
106 Moll / 94 Dur), aber ohne Referenz unverifiziert; Abstand bester/zweitbester Kandidat Median 0,085.
**Operator-Entscheidungen 2026-11-14:** (1) dauerhafte venv ja, (2) Tempo-Oktave wie gemessen (Reggae meist
120-160; die 37 vorhandenen bpm-Tags bleiben als Handwerte), (3) Key als „8A · Am“ (Camelot gespeichert, Kurzform
abgeleitet; die Textsortierung der Camelot-Codes ist eine Drehung des Quintenzirkels).  Teil 1 gebaut
(`c6a32566`): `backend/features/tempo_key.py` (JSON-Zeilen über stdin/stdout, 0,25 s je Titel, misst wie die
Stichprobe), `requirements.txt` gepinnt, `infra/scripts/install-features-venv.ps1`; `.venv-features` installiert
2026-11-14 (415 MB, Selbsttest OK).  Teil 2 offen (nach der Nachkalibrierung von Stufe 1): Migration 0086
(`musical_key`), Aufruf aus `analyze_audio_features` (Ergebnis unter `audio_features->'tk'`, Stufe-1-Schreiben
erhält `tk`), Tempo in `bpm` mit Handwert-Regel, Library-Spalte Key, Edit Track (Key-Auswahl, gemessene Werte im
Hilfe-Symbol), Kriterium Key (ist / ist nicht, nimmt „8A“ und „Am“), Doku x4.
**Teil 2 GEBAUT 2026-11-15** (`8009fd39`, §23.116): wie geplant, dazu Spaltenfilter Key exakt (Code oder
Akkordname), Blockimport nimmt Code/Akkordname, Re-read Tags setzt bei fehlendem BPM-Tag das gemessene Tempo
(ein leeres Feld wäre sonst ein Handwert für immer).  Vorher Skala 2 für Energie/Helligkeit (`cb74e1cf`).
Tests: 22 Audio-Features + Re-read, API 270; echter Worker über TempoKeyWorker 2,6 s bereit, ~0,3 s je Track;
Legacy-Probe vor 0086 `C:/Temp/optd/tempo_key_probe.php` 18/18; Library-Seite ohne Konsolenfehler.
Offen: Migration 0086 (Operator), API-Neustart (Re-read-Fix) + Apache-Neustart (Übersetzungen),
Bestandslauf Tempo/Tonart (~2 h, die Aufgabe holt ihn in ~900er-Runden selbst nach oder einmal von Hand
`--tempo-key-only --limit 0 --max-seconds 0`), Probe nach 0086, Stichproben-Hörtest (BPM-/Key-Spalte
sortieren).  **Stufe 2b (Idee/Defer):** GetSongBPM als Schiedsrichter für Tempo und Tonart -
Vorbedingungen: Konto + Backlink + Schlüssel durch den Operator.
**2026-11-15 nach 0086:** Migration 0086 live (Operator, API + Apache neu ~13:20), Probe 25/25 (Tonart-
Erkennung verschärft `14e50497`), Browser sauber.  **Nur Music (Operator 2026-11-15):** Haken *Analyze audio
features* je Track Type gebaut (`7bf1f8b2`, §23.117, Migration 0087, bis dahin Code `music`), Messwerte von 674
Nicht-Music-Tracks entfernt (keine Handwerte, Sicherung `C:/Temp/optd/clear_unselected_backup_2026-11-15.json`).
Bestandslauf Tempo/Tonart neu gestartet 13:40, nur Music (~0,3 s je Track).
Migration 0087 live 2026-11-15 13:45 + Apache-Neustart 13:45 (Operator); Probe danach 9/9 (Formularfeld, Speichern,
Auswahl folgt dem Haken).  13:46 hat der Operator zusätzlich **Jingles** angehakt (bestätigt: mitmessen) - die Aufgabe
misst sie nach dem Bestandslauf; Skala bleibt die der Musik, Jingles unter 10 s bekommen keine Werte.
**Bestandslauf fertig 2026-11-15 15:24** (13:40-15:24, 22.349 + 1.860 vorher = alle 24.209 Musiktitel, 0 Fehler,
~0,28 s je Track).  Tonarten: D 8,5 %, G 7,7 %, Em 7,1 %, C 7,1 %, A 6,9 %, Am 6,5 %; Dur 54 % / Moll 46 %.  Tempo
Median 121,6 BPM, Mitte 106-136, 10-90 % 94-154.  32 abweichende BPM-Tags/Handwerte blieben stehen: 17 eine Oktave
daneben, 6 innerhalb 3 %, 9 andere.  Jingles (angehakt 13:46): Aufgabenlauf 15:25 hat 334 von 462 gemessen (Energie/Helligkeit + Tempo/Tonart,
0 Fehler); 128 sind kürzer als 10 s oder ohne Lautheitswert und bekommen keine Werte.
**Hörprobe bestanden 2026-11-16** (Operator: Library nach BPM, Key und Energy sortiert, Werte passen) -
Stufe 1 + 2 abgeschlossen.  Offen bleibt nur Stufe 2b (GetSongBPM, DEFER, Vorbedingungen siehe oben).

## Test-Hygiene (2026-10-22)

### ✅ Drei Suiten wieder gruen ueber `scripts/run_tests.ps1` - erledigt 2026-10-22
Bei der Verifikation von 977f2df fielen vier vorbestehende Testprobleme auf, alle ohne Live-Wirkung:
(1) `tests/unit/playout/test_linein_gap.py` ankerte noch auf dem alten `linein_http_raw = input.http(...)` -
seit 685dc17 (§23.68) oeffnet `linein_http_start()` je Slot ein frisches `input.http`; Test angepasst, Werte unveraendert.
(2) `backend/playout/tests/message_handler_test.py` brach die Sammlung ab (kein `kombu` in der venv) -
`pytest.importorskip("kombu")`, siehe naechster Punkt.
(3) `run_tests.ps1` lud mit `-p no:logging` das Logging-Plugin aus und damit auch `caplog` (27 Fehler) -
jetzt `-o log_cli=false` (gleicher Zweck: das `log_cli = true` der pyproject-Dateien stumm schalten);
dazu gewinnt ein vorgesetztes `RASTATIME_CONFIG_FILEPATH` (Worktrees) und `backend\playout` steht im Unit-PYTHONPATH.
(4) API-Suite: `FakeConverter.is_wma` fehlte seit 5179636, zwei Tests erwarteten noch den Stationsnamen
„LibreTime" (seit ad12764 „RASTATIME").  Soll seit 2026-10-22: api 151, playout 819/3 uebersprungen, unit 739/38.

### ✅ Totes Upstream-Playout entfernt: `main.py` + `message_handler.py` (RabbitMQ/kombu) - erledigt 2026-10-22 (Go 2026-10-22)
`rastatime_playout/main.py` (pypo-Einstieg, Console-Script `rastatime-playout` in `setup.py`) und
`message_handler.py` (kombu-Consumer der RabbitMQ-Exchange `playout`) werden in RASTATIME nicht mehr erreicht:
der Dienst startet `python -m rastatime_playout` (`__main__.py`), Sendeplan- und Quellen-Ereignisse kommen ueber
den HTTP-Listener (:8770, §23.70 / Option d).  `kombu` ist weder installiert noch in `setup.py`; `main.py` wuerde
beim Import sofort scheitern.  Vorschlag: beide Module, den Console-Script-Eintrag und `message_handler_test.py`
entfernen (~1 h, kein Dienst betroffen, kein Neustart).  Vorbedingung: Operator-Go (Loeschen von Modulen).
Erledigt 2026-10-22: beide Module, Console-Script `rastatime-playout` und `message_handler_test.py` entfernt,
BASELINE_MODULES/LINUX_INVENTORY markiert.  `PypoFile` hat jetzt keinen Aufrufer mehr ausser seinem Test
(bewusst stehen gelassen, eigener Punkt bei Bedarf).  Playout-Suite 819 / 2 uebersprungen.

## Oberflächen-Punkte 2026-10-23 (Operator)

### ✅ Suchzeilen-Zaehler, Podcast-Track-Type, New-Show-Abschnitte, Now/Future-Sperre - behoben 2026-10-23

Vier Meldungen, siehe CHANGELOG.  Fuenfte Meldung (Podcast-Editor: kein "wird geladen"-Symbol waehrend des
Downloads) ebenfalls behoben 2026-10-23: der Episoden-POST kehrt erst zurueck, wenn die API die Datei
heruntergeladen hat (synchron seit T-PODCAST-1), die Tabelle wurde also zu spaet neu geladen; die Zeile wird
jetzt vor dem POST als "pending" markiert (podcast.js importSelectedEpisodes).

### ✅ Bibliothek: Spalten je Medientyp (Line-In, Webstream, Playlist, Smart Block) - Evaluierung 2026-10-23, gebaut 2026-10-24 (Operator-Go)
**Stand 2026-10-24:** Profil je Medientyp und Tabelle in den Benutzereinstellungen, Vorgaben je Typ, Spalten-Knopf schreibt ins Profil des offenen Reiters; Chrome-Abnahme aller fünf Reiter, Persistenz-Test durch den Operator bestanden 2026-10-24 (Spalte umschalten, Reiterwechsel, F5).

Heute eine Spaltenmenge fuer alle Typen (library.js, Sichtbarkeit je Benutzer in cc_pref ueber
usersettings/get-library-datatable).  Machbar: Sichtbarkeitsprofil je Medientyp speichern und beim Wechsel des
Reiters anwenden (setCurrentTable), Spaltenwahl im Menue schreibt ins Profil des aktiven Typs; sinnvolle
Vorgaben je Typ (Line-In: Name, Geraet, Laenge; Webstream: Name, URL, Laenge; Playlist/Block: Name, Laenge,
Ersteller, Aenderung).  Aufwand ~1 Tag (JS + Einstellungs-Endpunkt + Manual LIBRARY x4), Risiko gering.
Empfehlung: Go bei Bedarf, nach den laufenden Abnahmen.  Operator 2026-10-23: "klingt gut" - explizites Go
steht noch aus.

### ✅ Kalender: "Rueckgaengig" fuer einige Sekunden nach Loeschen - gebaut 2026-10-28 (Variante A, Operator-Go)
**Umgesetzt 2026-10-28 (§23.76):** verzoegertes Loeschen im Browser — `undo-delete.js` blendet die Sendung(en) aus, Toast
mit 10-s-Countdown und „Undo", der unveraenderte Loeschaufruf geht erst danach; Rueckgaengig verwirft ihn; Verlassen der
Seite schickt offene Loeschungen als Beacon (CSRF im Body); Fehlschlag des spaeten Aufrufs blendet wieder ein.  Server
unveraendert, „Cancel Show" bleibt sofort.  Neubewertung gegenueber dem 23.10.: Weg a) ist der sichere (Fehlrichtung =
nicht geloescht), Weg b) der riskante; die Behauptung „Bestaetigungsabfrage bleibt der Schutz" war falsch — das
Kalendermenue loeschte ohne Rueckfrage.  Harness-Abnahme im eingebauten Browser; Operator-Abnahme 2026-10-28 abends bestanden (Toast auf Wunsch oben unter der
Werkzeugleiste `ae1ab6a9`, Undo-Link in Primärfarbe `466c5058`).  Nebenbefund dabei behoben: bearbeitete Instanz einer
wiederkehrenden Sendung bot „Delete Instance and All Following“ an (Upstream-Reihenfolgefehler, `adf052e9`, abgenommen).
**Operator 2026-10-28 (vormittags):** zunaechst Defer; nach genauerer Risiko-Erklaerung Go fuer Variante A.


Loeschen einer Instanz entfernt heute sofort Sendeplanzeilen und markiert die Instanz; das Playout holt den
Plan ca. alle 90 s.  Zwei Wege: a) echtes Verzoegern des Loeschens (Toast 10 s, danach ausfuehren) - riskant,
weil Kalender/Builder zwischendurch inkonsistent sind; b) Snapshot + Wiederherstellen (Instanz + Zeilen
puffern, Toast "Rueckgaengig" 10 s, Wiederherstellung legt alles neu an, Playout-Refresh danach) - sauber,
aber nur fuer Instanz-Loeschung sinnvoll (Serien, Wiederholungs-Verknuepfungen, Aufnahmen machen es
komplex).  Aufwand 1-2 Tage.  Empfehlung: Defer; die Bestaetigungsabfrage vor dem Loeschen bleibt der
Schutz.  Operator 2026-10-23: Defer.  Vorbedingung fuer ein Go: Bedarf aus dem Betrieb (versehentliches
Loeschen trotz Bestaetigung) und ein ruhiges Fenster fuer Weg b).

## Sicherheit und Datenpflege (Operator-Punkte 2026-10-25)

### ✅ DJ-Login: loser Vergleich `==` - behoben 2026-10-25 (Operator: „sofort", `7b6ea96`)

`check-live-stream-auth` verglich Login, Passwort-MD5, Master- und Show-Zugang mit `==` (Magic Hash
„0e…" = „0e…", „1e3" = „1000", `null` = „").  Jetzt `ApiController::credentialEquals()` (`hash_equals`,
leerer Sollwert passt nie); Probe acht Fälle OK, falsche Zugangsdaten live 401.

### ✅ DJ-Passwortprüfung ohne API-Key öffentlich erreichbar (Befund 2026-10-25) - behoben 2026-10-25 (Operator-Go, Option a)

**Ergebnis:** `ApiController::init()` nimmt `check-live-stream-auth`, `update-source-status` und
`icecast-listener-allow` nur noch von Loopback an (127.0.0.0/8, `::1`, `::ffff:127.x`); sonst 403 über den
403-Zweig des ErrorControllers und eine WARN-Zeile „api/<aktion> refused for <ip>: local callers only" im
`legacy.log`.  Vorab geprüft: alle Aufrufe der letzten 16 Tage kamen von 127.0.0.1 (auch die echten
DJ-Logins vom 24.10. aus dem Internet - Harbor → PLAYOUT → PHP), PLAYOUT nutzt `http://127.0.0.1` (keine
Umgebungs-Überschreibung), die URL-Auth der aktiven `config/icecast.xml` (`/main`, `/show`) ruft
`public/icecast-source-auth.php`, nicht diese Aktionen (Korrektur: zuerst die ungenutzte Installer-Kopie
`C:\Tools\Icecast\icecast.xml` gelesen; siehe Rollen-Audit S5); kein `mod_remoteip` vor
Apache.  Probe: lokal (HTTPS und `http://127.0.0.1`) weiter 401 bei falschen Daten, über die LAN-Adresse
192.168.1.64 alle drei 403, `live-info` 200.  Doku: GO_LIVE_HTTPS (`general.internal_url` muss lokal bleiben).
Abnahme 2026-10-25 15:08 bestanden: Master-Login „source" per BUTT von außen (198.51.100.30) - PLAYOUT
„accepted", PHP-Aufruf von 127.0.0.1 mit 200, Umschalten auf Master und zurück, keine WARN „refused".

**Befund (vorher):**

**Befund:** `/api/check-live-stream-auth` steht in der Liste der Aktionen ohne API-Key (`ApiController`
init, Kommentar: Icecast-URL-Auth kann keinen Key mitsenden) und ist über `https://radio.example.org`
aus dem Internet aufrufbar.  Wer die Adresse kennt, kann DJ-, Show- und Master-Zugangsdaten direkt
durchprobieren - **an der Brute-Force-Bremse von PLAYOUT (`dj_auth.py`, nur für Harbor-Logins) vorbei**,
und `rt-firewall-watch.ps1` zählt 401 bewusst nicht (Sitzungs-Abläufe).  Die Antwort verrät zudem den
Grund (`X-Rastatime-Auth-Reason`: no-show / not-host / bad-password), also ob ein Login ein Host der
laufenden Sendung ist.  Aufrufer heute: PLAYOUT über `general.internal_url` (127.0.0.1) und Icecast lokal.
`update-source-status` (No-op) und `icecast-listener-allow` (strikter Vergleich, Admin-Bypass nur mit
von Icecast gesetzter Client-IP 127.0.0.1) stehen in derselben Liste - unkritisch, aber ebenfalls nur lokal
gebraucht.
**Optionen:** (a) in PHP nur Loopback (`REMOTE_ADDR` 127.0.0.1 / ::1) zulassen, sonst 403 - eine
Prüfung am Anfang der drei Aktionen, wirkt sofort; (b) dasselbe in Apache (`<Location /api/check-live-
stream-auth>` `Require local`) - Apache-Neustart nötig; (c) zusätzlich ein gemeinsames Geheimnis
PLAYOUT → PHP (Header).  **Empfehlung:** (a), ~30 min inkl. Probe (lokal 401/200 wie heute, von außen
403) und Doku; vorher prüfen, dass Icecast 2.5.0 (seit 24.10.) die URL-Auth nicht mehr selbst aufruft
bzw. nur lokal.

### ✅ Passwörter als ungesalzenes MD5 (Befund 2026-10-25) - bcrypt seit 2026-10-27 (Operator-Go, §23.73)
**Erledigt 2026-10-27/28:** bcrypt (Kosten 12) auf beiden Seiten - PHP `Application_Model_Password` + Login-Adapter
`Rastatime_Auth_Adaptor_Password` (ersetzt `MD5(?)` in SQL), `User::setPassword/verifyPassword` (DJ-Harbor), Passwort-Reset,
Django `core.User` mit Paket `bcrypt`; alter MD5-Hash wird einmal akzeptiert und beim Login ersetzt; Befehl
`manage.py password_hashes`.  PHP-Probe 14/14 (Adapter, DJ-Pfad, $2b$/$2y$, Rehash), Django-Tests 185 grün, HTTPS-Login
mit MD5-Wegwerfkonto → 302 + Hash $2y$12$.  API-Neustart 2026-10-28 08:33 + Basic-Auth-Probe (bcrypt 200, falsch 403,
MD5-Konto 200 → danach $2b$): Abnahme komplett.  Offen nur noch: Login aller zehn Konten → Umstellung (password_hashes zählt),
alte Backups mit MD5-Werten: Operator löscht sie 2026-10-28 statt die Admin-Passwörter neu zu setzen.

**Ursprünglicher Befund:**

**Befund:** `cc_subjs.pass` enthält `md5(passwort)` ohne Salz (`Application_Model_User::setPassword`,
Web-Login `Auth.php` mit `setCredentialTreatment('MD5(?)')`, DJ-Login `md5($password)`, Django-API mit
eigenem md5-Hasher in `core.User`).  Ein Datenbank- oder Backup-Leck gibt die Passwörter damit praktisch
im Klartext preis (Rainbow-Tables); Backup-ZIPs enthalten die DB.  9 Konten (2 Admin, 1 PM, 4 DJ, 2 Gast).
**Idee:** `password_hash()` (bcrypt/argon2) mit transparentem Neu-Hashen beim nächsten erfolgreichen
Login (alter MD5-Wert erkannt an Länge 32/Hex), Web-Login ohne SQL-`MD5(?)` (Prüfung in PHP), DJ-Login
`password_verify`, Django-Hasher passend (`django.contrib.auth`-kompatibel oder Legacy-Prüfung), Users-
Import hasht Klartext mit dem neuen Verfahren.  Berührt Login, API, DJ-Harbor - Evaluierung (6 Punkte)
und Go nötig; Vorbedingung: Probe aller drei Login-Wege an einem Test-Konto.

### ✅ Autoloading: gelöschte Playlist lässt Sendungen leer (Befund 2026-10-25) - Variante (c) gebaut 2026-10-28 (Operator-Go, §23.74)
**Erledigt 2026-10-28:** (a) Löschdialog der Bibliothek fragt `library/playlist-usage` ab und nennt Sendungen (Autoloading /
Intro / Outro) und Senderstandard; `Playlist::detachFromShows` schaltet beim Löschen `has_autoplaylist` der betroffenen
Sendungen ab und setzt den Senderstandard zurück (Warnzeile im Log).  (b) Preflight-Warnart `autoplaylist_missing`
(Playout-Scan über `/api/v2/show-instances?starts_after/before&modified=false`, neuer Filter) mit Banner-Text.
Proben: PHP 5/5 (Nutzung, Löschen, Häkchen, Standard-Outro), Playout-Tests 5, API-Filtertest 2, JS-Syntax.  Offen:
PLAYOUT-Neustart (Operator), Dialog-Abnahme mit Wegwerf-Playlist „pwprobe-autoload" an Testsendung „tests".

**Ursprünglicher Befund:**

Beim Löschen einer Playlist setzt der Fremdschlüssel `cc_show.autoplaylist_id` auf NULL (`ON DELETE SET
NULL`, ebenso intro/outro); „Add Autoloading Playlist" bleibt angehakt, das Autoloading füllt dann nichts.
25.10.: 34 Sendungen so, 20 mit kommenden Folgen (leer), Ursache Löschungen in der Bibliothek seit 23.10.;
der Operator hat die dringenden zugeordnet.  Ideen: (a) beim Löschen einer Playlist warnen und die
Sendungen auflisten, die sie als Autoloading/Intro/Outro nutzen; (b) Preflight-Warnung im Dashboard
„Sendung X: Autoloading an, keine Playlist" für Folgen in den nächsten 7 Tagen; (c) beides.  Prüf-Skript:
Scratchpad `autoplaylist_null_summary.php` (nur lesend).

### ✅ Löschen eines Titels ohne Artwork: Glob über den Bibliotheks-Hauptordner (Befund 2026-10-25) - behoben 2026-10-25 im Rollen-Audit-Sofortpaket (S7, CcFiles::deletePhysicalFile: Glob nur bei nicht-leerem Artwork-Pfad)

**Korrigierte Ursache (Rollen-Audit S7):** nicht ein leerer `filepath`, sondern ein leeres `artwork`:
`CcFiles::deletePhysicalFile` löscht nach der Audiodatei alles, was `glob("<root>/<artwork>*")` trifft - bei
`artwork = ''` ist das `D:/stor\*`, also **jede Datei direkt im Bibliotheks-Hauptordner**; bei `NULL`
`D:/stor*` (Geschwister wie `D:/stor.zip`).  6.332 Titel haben `artwork = ''`.  Heute liegen in `D:/stor` nur
Ordner, darum nur die Warnung `unlink(D:/stor/\imported): Is a directory` (24./25.10. drei Fälle, abgefangen;
die Audiodatei ist gelöscht, das Artwork-Aufräumen bricht ab).  Behebung im Sofort-Paket des Rollen-Audits
(Glob nur bei nicht-leerem Artwork-Pfad unterhalb der Bibliothek).

### ✅ Rollen-Audit: kleine Folgepunkte (notiert 2026-10-25, Paket 5) - umgesetzt 2026-10-25 (Operator-Go)

Alle drei umgesetzt (Super-Admin-Hinweis, Show Templates für PM + Widgets nur PM+, Kapitel SETTINGS ×4
neu).  Apache-Neustart durch den Operator 2026-10-25 21:16 - die übersetzten Hinweise sind aktiv.  Nebenbefund: die API v2
(Django) kennt die Rolle „S“ nicht (`GROUPS["S"]` fehlt, `is_superuser` nur für „A“) - ein Super Admin
bekäme dort einen Fehler; folgenlos, solange es keinen gibt (auf dieser Station keiner, die Installation
legt `admin` als Admin an).  Ursprüngliche Notiz:

- **Super-Admin-Zeile im Benutzer-Dialog leer:** `user.js` blendet die Details aus und will
  `#user_details_superadmin_message` zeigen - das Element gibt es nicht, der Dialog bleibt leer.  Ein
  Hinweis „Der Super Admin ändert seine Angaben unter Mein Profil" (neuer Text, ×4 übersetzen,
  po2mo + Apache-Neustart).
- **Program Manager und die Seiten Show Templates / Widgets:** PMs speichern Vorlagen im
  Sendungsdialog, die Übersicht *Einstellungen → Show Templates* ist Admin-only; die Seite *Widgets*
  öffnen alle (Speichern nur PM+).  Operator-Entscheidung: Show Templates für PM freigeben wie Auto DJ
  (ACL-Privileg + Menü)?  Widgets-Seite für Gäste/DJs ausblenden?
- **Kapitel SETTINGS (×4) beschreibt erfundene Funktionen:** Untermenü *Tools* (DB-Konsole,
  Log-Viewer, Cache-Reset), Seite *Localisation* u. a. - beim Rollen-Kapitel nur die Rollen-Stellen
  korrigiert; eine Durchsicht des ganzen Kapitels gegen die Oberfläche steht aus.

### ✅ Rolle „Super Admin“ entfernen? - Option B umgesetzt 2026-10-25 (Operator-Go, mit Löschschutz für `admin`)

Migration 0073 live eingespielt (21:30, Backup 02:30 OK, Tag live-2026-10-25): keine S-Konten, Merker
„eingerichtet“ gesetzt, Schema 73.  Benutzerseite: `admin` ohne Löschen-Symbol, Server lehnt ab;
API v2 `DELETE /api/v2/users/<admin>` -> 403 nach API-Neustart (Operator, 21:54 erledigt).
Nebenbefunde der Kontrolle: (1) anonymes `/api/v2/users` gab 500 (`TypeError` in `IsAdminOrOwnUser`) -
behoben (`e83fc00`), live seit dem API-Neustart 22:06 (anonym jetzt 403); (2) ✅ dem Dienst
RASTATIME-API fehlte `PYTHONUTF8=1` - vom Operator am 25.10. gesetzt, aktiv seit 22:06: Fehlermeldungen mit Umlauten (z. B. PostgreSQL „Passwort-Authentifizierung …“) scheitern
beim Protokollieren (`UnicodeEncodeError`) und landen nur zeitstempellos in `api-stderr.log` - die
Datenbank-Fehler dort stammen so aus der Passwort-Rotation am 24.10.  Vorschlag (Operator, mit
API-Neustart): `PYTHONUTF8=1` in die NSSM-Umgebung von RASTATIME-API aufnehmen.  Ursprüngliche Bewertung:

**Befund:** „S“ ist eine Airtime-Altrolle.  Die Installation legt `admin` als Admin an (`data.sql`), die
Oberfläche kann niemanden zum S machen, LDAP/FreeIPA/Header-Anmeldung sind nicht aktiv (`general.auth`
= local); auf der Station gibt es kein S-Konto.  Die API v2 kennt S gar nicht.  21 Legacy-Dateien nennen S,
die meisten nur in Listen „S, A, P“ (harmlos).  Echte Sonderfälle: Löschschutz, Angaben im Benutzer-Dialog
gesperrt (+ Hinweis), Namens-Hack in Mein Profil, Einrichtungsdialog Sprache/Zeitzone **nur für S** (zeigt
sich deshalb hier nie), Import/Export-Sonderregeln, getFirstAdmin bevorzugt S, LDAP/Header-Gruppen-Mapping,
ungenutzter Decorator `SuperAdmin_Only`, ungenutzte Variable in UsabilityHints.
**Optionen:** (A) so lassen; (B) **stilllegen**: Daten-Migration S→A (für alte Airtime-Datenbanken),
externe Gruppen auf Admin mappen, Sonderfälle entfernen, Einrichtungsdialog für Admins, Handbuch ×4,
Konstante/Listen als harmlose Altlast belassen (~2-3 h, kein Dienst-Neustart); (C) komplett entfernen
inkl. Konstante, ACL-Rolle, aller Listen und LDAP-Konfigschlüssel (~4-5 h, mehr Streuung, kaum Mehrwert).
Verlust in B/C: das einzige S-Merkmal, ein unlöschbares Besitzerkonto - optional als Schutz für `admin`
nachbilden.  **Empfehlung:** B (Go), Priorität niedrig - kein Live-Nutzen, aber weniger Sonderfälle und
Legacy/API konsistent.

## ✅ Veröffentlichung auf GitHub, Releases, Update-Weg (Evaluierung 2026-10-25) - Veröffentlichung und Releases ERLEDIGT (Repo öffentlich seit 2026-11-11, Releases bis v1.7.1); Update-Weg (Stufe 2 und 3) 🟡 DEFER (Operator 2026-11-21)

**Operator-Go 2026-10-28** mit diesen Entscheidungen: (1) Historie per `git filter-repo` (alle Commits bleiben, Audio +
icecast.xml raus); (2) Repo zuerst **privat**, öffentlich erst ganz zum Schluss; (3) keine Org, Repo `vibesbuilder/RASTATIME`;
(4) Push mit den Stufe-B-Brücken; (5) Install-Probe auf einer frischen Windows-11-VM auf einer anderen Maschine durch den
Operator; (6) Worktrees geprüft und entfernt.  **Vorgabe:** der Betreiber ist der einzige Contributor; kein Werkzeugname
erscheint im Projekt (Commit-Identität `vibesbuilder <4569147+vibesbuilder@users.noreply.github.com>`, Historie wird
in Phase 3 per Mailmap vereinheitlicht und von Trailer-Zeilen befreit).

**Phasenplan:** 0 Aufräumen (Worktrees, Root, Standort-Reste) · 1 Marke Stufe B mit Brücken (+ 5 Tage Brücke, Operator 2026-10-29) ·
2 Brücken raus, INSTALL/UPGRADE/COMPONENTS aktualisieren, SECURITY.md, Issue-Vorlagen · 3 Historie im Klon unter
C:\Temp bereinigen, Live-Checkout per Tag umhängen · 4 Repo anlegen (Operator), Push, CI grün · 5 Install-Probe (Operator)
· 6 Release v1.0.0.
- ✅ **Phase 0 erledigt 2026-10-28** (`c098c414`): vier verwaiste Worktree-Branches entfernt (alle in master), Planungsdateien
  + `readme.txt` nach `docs/dev/history/`, Runbooks/BACKLOG ohne zweite Rolle, lokale Werkzeugpfade aus der `.gitignore`
  in `.git/info/exclude`, Commit-Identität gesetzt.  Standort-Reste gesichtet: Testwerte (192.168.1.64, D:/stor) und
  Go-Live-Runbooks sind bewusst standortbezogen und bleiben; offen nur die Betreiber-E-Mail in GO_LIVE_HTTPS.
- ✅ **Phase 0 Nachträge 2026-10-29** (Operator-Antworten): Werkzeugnamen auch aus den historischen Planungsdateien und
  dem Architektur-Draft entfernt; `AGENTS.md` in `CONTRIBUTING.md` aufgenommen und aus dem Repo genommen;
  Betreiber-E-Mail im HTTPS-Runbook durch die GitHub-noreply-Adresse ersetzt; Phase 3 bereinigt zusätzlich
  Dateiinhalte alter Versionen (`--replace-text`).
- ✅ **Phase 1 gebaut 2026-10-29** (Marke Stufe B, eigener Abschnitt oben): Repo-Teil committet (`d07b4890`, `20364f4f`), Suiten grün;
  Live-Umschaltung der vier Python-Dienste 2026-10-29 14:16 (Skript brach zweimal ab, Schritte 2a–4 von Hand);
  Brücke instrumentiert, **Phase 2 (Brücke entfernt) 2026-11-01** nach drei Nächten ohne Treffer.
- ✅ **Phase 3 Historie bereinigt 2026-11-01** (Operator installierte `git filter-repo`, Lauf im Spiegel-Klon
  `C:\Temp\rt-clean-work\rt-clean2.git`, 26 s): `scheduler/` + `config/icecast.xml` aus allen Commits, Mailmap auf
  vibesbuilder, Message-Callback (Trailer raus, Werkzeugnamen ersetzt), `--replace-text` über alte Dateiversionen
  (8 Regex-Regeln; eine Passwort-Regel wurde verworfen, weil der alte Wert ein Allerweltswort ist und 178 aktuelle
  Dateien traf).  Verifiziert: HEAD-Tree identisch, 1.191 Commits (Feature/Revert-Paar vom 2026-05-21 leer
  geworden), 37 Tags, 0 Werkzeugnamen in Texten und Blobs, eine Identität, Pack 52 MB.  Live-Checkout per
  `reset --soft` umgehängt, Tags ersetzt; `reflog expire` + `gc --prune=now --aggressive` nach Operator-Ja am
  selben Tag: alte Objekte weg, `.git` 23 MB statt 1,1 GB, Rückfall-Tag gelöscht.  Spiegel-Klon
  `C:\Temp\rt-clean-work\rt-clean2.git` (52 MB) bleibt bis zum Push als Referenz liegen.
  Alte→neue Hashes: `docs/dev/history/commit-map-2026-11-01.txt`.
- ✅ **Phase 2b erledigt 2026-11-01:** INSTALL.md auf Liquidsoap 2.4.6 / Icecast 2.5.0 (Harbor-Auth statt URL-Auth),
  Composer-Voraussetzung + Schritt 4b + Fehlerbild 5.8 + Update-Schritt 3b; README Schritt 3b + Security-Abschnitt;
  Platzhalter-URLs → `vibesbuilder/RASTATIME` (README-Badges, INSTALL, CRASH_RECOVERY, CHANGELOG-Link, constants.php);
  `icecast.xml.example` mit `<charset>UTF-8</charset>`; `SECURITY.md`; `.github/ISSUE_TEMPLATE` (bug/feature/config).
  COMPONENTS.md war bereits aktuell.
- ✅ **Phase 4 erledigt 2026-11-01:** privates Repo `vibesbuilder/RASTATIME` vom Operator angelegt (Name RASTATIME,
  „Studio“ verworfen); Remote `origin`, erster Push `master` ohne `live-*`-Tags (Operator, Credential Manager),
  Remote = lokal, README/Commits geprüft.  Actions musste der Operator erst aktivieren.  CI-Befunde und Fixes:
  Workflows horchten auf `main` → `master`; Geschwisterpakete vor dem Testpaket installieren; ffmpeg auf dem Runner;
  zwei Prozesstabellen-Tests setzen die Plattform selbst; Fixture-Generator `tests/fixtures/generate.sh` aus der
  Historie zurückgeholt (war als „totes Linux-Skript“ gelöscht, Makefile zeigte noch darauf).  **Operator-Entscheidung:**
  Test-Matrix auf `windows-latest` (Produktplattform, Python 3.11 + 3.13), Lint und PHP bleiben auf Ubuntu;
  Analyzer-Job vorübergehend `continue-on-error` (siehe 🟡 unten).  **ruff-Sweep** (`fc269947`, Operator installierte
  ruff 0.17.3 in die venv): 632 Auto-Fixes, 161 Dateien formatiert, Rest von Hand; `.ruff.toml` mit begründeten
  Ausnahmen (UP042 StrEnum, B027, F401 in Re-Export-Modulen/Settings, Migrationen ausgeschlossen); Wächtertest für
  generate.sh umgedreht.  Windows-Runner-Fund: zoneinfo ohne IANA-Datenbank → `tzdata` als Windows-Abhängigkeit
  von `rastatime_shared` (`a319f9ff`).  **Lauf #8 grün:** ruff, shared/api-client/playout auf Windows 3.11 + 3.13,
  php grün; Analyzer rot-nicht-blockierend (47 bekannte Fehler).  Suiten lokal: api 195, playout 845, unit 738,
  shared 36.
- ✅ **Phase 5 vorbereitet 2026-11-01:** Protokoll `docs/operator/INSTALL_PROBE.md`
  (Download-Liste, Zeile je INSTALL-Abschnitt, Abnahme A1.1/A1.3/A1.5 + Upload-Rundlauf + Reboot).  Vorab-Prüfung
  INSTALL gegen Live: NSSM-Installer ohne `PYTHONUTF8` (behoben), 9d ohne Neustart-Variablen (ergänzt), Erst-Login
  fehlte (ergänzt), `stream.internal_listener` tot seit 2026-10-25 (raus), `playout:`-Block im Beispiel.
- ✅ **Phase 5 durchgeführt 2026-11-01/02** (VirtualBox-VM Windows 11, NAT; §2 durch den Operator, INSTALL §4 Schritt 1
  bis §6 durch eine coding assistant-Sitzung in der VM; Branch `probe/vm-2026-11`, Fast-Forward in master 2026-11-02):
  **5 h 10 min** (Operator ≈ 1 h 30, Sitzung 3 h 40 Wanduhr inkl. Stopps, Browser-Teil, Reboot) gegen 2–4 h laut
  INSTALL §1.  Ergebnis: Station sendet auf `/rastatime`, Reboot ohne Hand, A1.1/A1.3/A1.5 ok, Upload-Rundlauf ok
  (Cue-Punkte gemessen, PHP-CA-Bündel wirkt), Sendung auf dem Mount erst nach vier Stopps.  **15 Doku-Fixes**
  (Hashes in INSTALL_PROBE §5): Apache-Kommentar/SRVROOT/ExecCGI/DirectoryIndex, php.ini-Erweiterungen,
  Execution-Policy, `where.exe`, `python -m pip`, 52 Pakete, Geheimnis-Generator, RabbitMQ PATH/Cookie/Loopback,
  PostgreSQL Loopback, `-ApiHost`, `media`-Ordner, `icecast.xml` in 9g, Schritt 9i STANDBY, „Erster Stream-Ausgang“,
  Mount-Prüfung nach Neustarts.  Snapshot `03-installed` auf der VM für die Wiederholung des Stream-Teils.
  **Noch offene Doku-Nachzügler** (gleiche Fehler außerhalb der Probe, klein): UPGRADE.md:131
  `pip install --upgrade pip` → `python -m pip`; `Activate.ps1` ohne Policy-Zeile in UPGRADE.md / CRASH_RECOVERY.md;
  CRASH_RECOVERY.md / RESTART_ORDER.md installieren die API ohne `-ApiHost 127.0.0.1` nach.
- ✅ **Phase 5 Produktbefunde (14) - Operator-Go je Befund 2026-11-02, alle 14 gebaut am selben Tag** (Details
  CHANGELOG 2026-11-02).  **Offen danach:** PLAYOUT-Neustart (Python-Änderungen, neuer Render mit
  `rt_stream_N`-Callbacks) und F5 im Browser; Browser-Abnahme Settings → Streams (leerer Mount → rote Liste,
  Liquidsoap-Meldung im Status-Kasten) und Local Machine → Main Output „Off“ - **erledigt 2026-11-02** (PLAYOUT
  neu gestartet, drei Mounts online, `Stream N: Liquidsoap connected` im Log, rote Liste sichtbar, Off-Option
  da; Nachbefund: die Seite zeigte nach dem verweigerten Speichern leere Felder → Wiederbefüllung gebaut).
  Befund 2 Teil 2 **aus dem VM-Log geklärt**: kein Hänger, sondern die Idempotenz-Abkürzung der Engine nach
  einem Neustart (Zustandsspiegel nicht geleert) → `forget_playback_state()` + sofortiger Refresh gebaut.
  `extension=zip` aktiviert (Operator).  **Noch offen:** Stream-Teil der Abnahme auf dem VM-Snapshot
  `03-installed` wiederholen; Manual-Übersetzungen (.po) für sechs neue UI-Strings; PLAYOUT-Neustart für den
  Engine-Fix.  **Studio-Probe 2026-11-02 12:10** (LIQUIDSOAP-Neustart im Webstream): Erkennung + Catch-up ok,
  Lücke 68 s (Poll) → Reconnect-Auslöser gebaut (`request_refresh_soon`), Übersetzungen erledigt (ca892169).
  **VM-Wiederholung des Stream-Teils 2026-11-02 (frische DB statt Snapshot):** Punkt 3 Save ok, Punkt 4 Meldung
  sichtbar (Text nun ohne OCaml-Positionen, `error.message`), Punkt 5 Neustart im laufenden Titel → Catch-up
  +490 s innerhalb einer Sekunde (Log 13:28:09-10), Punkt 6 Off gesetzt (Abnahme über Marker + Log), Reboot ok.
  Die VM-Sitzung pushte zwei INSTALL-§7-Fixes auf `docs/install-7-standby` mit Attributions-Trailer → auf master
  ohne Trailer übernommen (7041d491, b5568f47), Branch löscht der Operator; Regel steht jetzt in CONTRIBUTING.
- ✅ **ICY-Titel bleibt „Off Air“ nach Webstream → Datei** (Befund Studio 2026-11-02 12:15, Operator-Go + gebaut
  2026-11-02 nachmittags: verzögerte Markierung wie vorgeschlagen; wirksam nach dem nächsten Liquidsoap-Neustart,
  Abnahme = Hörer-ICY nach einem Webstream → Datei-Wechsel zeigt den Titel; ursprünglicher Befund:)
  beim Slot-Wechsel schließt PLAYOUT das Webstream-Gate 50 ms vor dem Push, die Bus-Arm-Transition
  `bus_arm_scheduled` sieht `scheduled_q` noch nicht bereit und setzt `off_air` auf die Transitionsquelle - das
  Paket überholt die Titel-Metadaten der Datei, der Stream zeigt bis zum nächsten Titel „RASTATIME back on air
  soon“ (Hörer-ICY geprüft 12:34, Icecast status-json identisch).  Vorschlag: in `bus_arm_scheduled` die
  Off-Air-Markierung 0,5 s verzögert (`thread.run`) und nur dann, wenn `scheduled_q` dann noch leer ist, auf
  `silence_fallback` statt auf die Transitionsquelle setzen; Probe mit `C:/Temp/optd/run_e2e_icy.py`.  Risiko
  gering (nur Metadaten), Aufwand ~1 h inkl. Replikat.  Unabhängig von den Neustart-Fixes (Reihenfolge Gate →
  Push besteht seit 2026-09-04).
  **Hoch:**
  1. ✅ **Settings → Streams speichert auf frischer Datenbank nicht** — `cc_pref` hat kein `stream_label_format`,
     `preference/stream-setting.phtml` prüft das Radio mit `$i == $value`, unter PHP 8 ist `0 == ''` falsch, kein
     „Stream Label“ vorgewählt, der Browser sendet kein `streamFormat`, `PreferenceController.php:1261` wirft
     `Undefined array key "streamFormat"` → POST 500, der Stream bleibt deaktiviert.  Trifft jede Neuinstallation
     (Studio hat den Schlüssel).  Fix: Default im Formular/Modell (`StreamSetting.php` Radio `streamFormat`) oder
     `$values['streamFormat'] ?? 0`; Workaround steht in INSTALL Schritt 9.
  2. ✅ **Stille Station nach Liquidsoap-Neustart** — kommt Liquidsoap einige Sekunden nach PLAYOUTs Start-Catch-up
     zurück, landet der Catch-up im alten Prozess, der neue fällt auf `silence_fallback`, PLAYOUT verbindet neu,
     schiebt den laufenden Titel aber nicht nach; der nächste Zyklus loggt `Catch-up ... entering at +657.9 s` und
     `Liquidsoap stop (deferred up to 0.5s)`, dann nichts mehr (kein `Liquidsoap play`), Telnet antwortet.  Erst ein
     PLAYOUT-Neustart hilft.  Die dokumentierte Folge PLAYOUT → LIQUIDSOAP ist damit zeitabhängig.  Fix-Richtung:
     nach einem Telnet-Reconnect den laufenden Titel erneut übergeben und den Stop-Pfad gegen Hängen absichern
     (`__main__.py`, Catch-up/Reconnect).  Studio-Relevanz: jeder Einstellungs-/geplante Neustart.
  3. ✅ **Portaudio-Unterlauf tötet die Engine** — `Fatal error: exception Failure("Portaudio error in write_stream:
     Output underflowed")`, Exit 2, zweimal in der VM (VirtualBox HD Audio, `Latency is too high: we must catchup`);
     NSSM startet nach 5 s neu, aber alle Icecast-Ausgänge fallen mit, `status.ps1` meldet weiter Running.  Fix-
     Richtung: Monitor-Ausgang in `output.portaudio` fehlertolerant (`fallible`/`on_error`, eigener Clock oder
     Puffer) oder abschaltbar machen; Preflight-Warnung bei wiederholten Unterläufen.  Studio: Tascam-Kette ist
     stabil (seit 2026-09-14), aber derselbe Pfad.
  **Mittel:**
  4. ✅ `infra/nssm/install-api.ps1` Standard `-ApiHost 0.0.0.0` (Zeile 76) → `127.0.0.1`; CRASH_RECOVERY /
     RESTART_ORDER rufen ohne Parameter.
  5. ✅ `install-icecast.ps1` prüft `icecast.xml` nicht (Icecast hängt stumm in Sitzung 0, kein Port, kein Log, NSSM
     „Running“) und nennt sich `[OPTIONAL]`, obwohl INSTALL Icecast als Teil des Stacks führt → Datei-Prüfung mit
     Abbruch, Banner anpassen.
  6. ✅ Settings → Streams nimmt einen aktivierten Stream mit leerem Mount/Passwort an (gerendert `mount="/"`,
     Liquidsoap `401 Authentication Required` alle 3–4 s); die Statuszeile sagt nur „Start RASTATIME-PLAYOUT and
     schedule content“ → Pflichtfelder validieren, 401 aus `liquidsoap-stdout.log` oder Icecast-Status anzeigen.
  7. ✅ Web-Anwendung legt `storage.path` nicht an (`conf.php:294`, jede Seite antwortet mit dem 66-Byte-Text „does
     not exists!“) → Ordner anlegen oder den Fix in der Meldung nennen, Grammatik.
  8. ✅ `infra/nssm/status.ps1`: kennt RASTATIME-STANDBY nicht; `PropertyNotFoundStrict` bei `$content.Count` auf
     einzeiligen Logs (StrictMode, Zeile 209); stderr-Schwänze ohne Alter (zeigen alte Fehler); Logs als ANSI gelesen
     (`â€¦`); Port 8001 gelistet, auch wenn kein Harbor konfiguriert ist; eine Liquidsoap-Crash-Schleife liest sich als
     Running (NSSM-Neustarts/Uptime anzeigen).
  9. ✅ PLAYOUT versucht dreimal, einen noch nicht installierten Liquidsoap-Dienst neu zu starten (`nssm restart
     RASTATIME-LIQUIDSOAP exited 3: Can't open service!`, drei ERROR-Zeilen bei jeder Neuinstallation zwischen 9d
     und 9h) → Dienst-Existenz vorher prüfen, INFO statt ERROR.
  10. ✅ `bootstrap.ps1` prüft weder `httpd -t` noch die PHP-Erweiterungen (war vor den 2.6-Fixes trotzdem grün) →
      `httpd.exe -t` und `php.exe -m` gegen die Liste aus INSTALL_APACHE §3.
  **Niedrig:**
  11. ✅ PLAYOUT-Warnung „the loaded rastatime.liq has no harbor source events (older render)“ erscheint auch, wenn
      schlicht kein `stream.harbor` konfiguriert ist (`source_switcher.py:847`) → Wortlaut unterscheiden.
  12. ✅ Gerenderte `rastatime.liq`: zwei `lang.deprecated`-Warnungen für `audio_to_stereo` (Line-In-Block,
      `liquidsoap_config.py:1640/1695`), `scheduled.flush_and_skip` doppelt registriert („already registered!
      Previous definition replaced“).
  13. ✅ RASTATIME-WORKER läuft als `dev stub (no real handlers registered)`, `Runner : none`, `idle` alle 5 s
      (`backend/rastatime_worker/__main__.py`) — Pflichtdienst ohne Aufgabe; klären, ob er bleibt.
  14. ✅ `install-worker.ps1` / `install-analyzer.ps1` prüfen den Status zu früh (`[WARN] ... StartPending`, Running
      ≈ 20 s später); `nssm start` meldet `Unexpected status SERVICE_START_PENDING` mit Exit 1 (9d, 9h) — Wartezeit
      oder Running-Poll bis 30 s.
- 💡 **Catch-up nach fehlgeschlagenem Push bleibt liegen** (Befund Studio 2026-11-02 14:23, bei der
  Paket-Neuinstallation): PLAYOUT startete, während Liquidsoap noch 90 s weg war; der Start-Catch-up schlug fehl
  („Liquidsoap play failed … Cannot connect“), die Engine ging auf ERROR, der Scheduler behielt aber `_playing_key`.
  Als Liquidsoap um 14:23:58 kam, löste der Reconnect-Auslöser den Refresh aus, der Titel wurde jedoch nicht neu
  armiert (Schlüssel galt als spielend) - 11 s Stille bis zum nächsten Titel.  Vorschlag: im Refresh einen
  Engine-Zustand ERROR wie „nichts auf Sendung“ behandeln (Schlüssel vergessen → Catch-up).  Klein, kein Live-Risiko;
  tritt nur auf, wenn PLAYOUT vor Liquidsoap läuft.
- ✅ **Phase 6 Release v1.0.0 - 2026-11-02** (Operator-Go nach der VM-Wiederholung des Stream-Teils, Punkte 3-6 +
  Reboot bestanden): Versionen `1.0.0` in den fünf `setup.py` (statt des LibreTime-Erbes 4.5.0) und
  `RASTATIME_VERSION` (statt 0.5); CHANGELOG `[Unreleased]` → `[1.0.0]`, kuratierte englische Release-Notes
  `docs/releases/v1.0.0.md` (der Release-Workflow nimmt diese Datei, sonst den CHANGELOG-Abschnitt, der mit 10.000
  Zeilen zu groß für den GitHub-Body wäre); `release.yml` ohne das nicht paketierte `worker`; CONTRIBUTING
  `master` statt `main`.  Tag `v1.0.0`, Release-Workflow baut fünf Wheels + Frontend-Zip.  Die Studio-Dienste
  melden `1.0.0` erst nach `pip install -e` der Pakete + API-Neustart (nicht eilig).
- ✅ **`bootstrap.ps1` modernisiert 2026-11-01** (Operator-Go vor der Probe): alle §2-Komponenten Pflicht mit
  Versionsausgabe (generische `Test-Tool`-Prüfung: Produktionspfad, sonst PATH), Composer/Git optional, VLC raus;
  INSTALL Schritt 2 und INSTALL_PROBE angepasst.  Studio-Maschine: 10/10 grün.
- ✅ **Analyzer-Testsuite angepasst 2026-11-01** (`686ad377`, Operator-Go): von 47 roten Tests waren 42 ein echter
  Produktionsfehler - der silencedetect-Parser kannte das ffmpeg-Präfix `Parsed_silencedetect_N` nicht, Cue-Punkte
  blieben seit Mai bei 0/Länge (siehe 🟡 unten).  Die übrigen fünf: tagless-Ordner (gewollt seit 2026-10-24),
  Mono-m4a mit aktuellem Encoder mono, Rechte-Test ohne `/sys`.  Suite in `run_tests.ps1` (`analyzer`, `shared`,
  Teil von `all`), Regressionstest `silencedetect_parse_test.py`, `continue-on-error` im Workflow entfernt.
- ✅ **Cue-Punkte der Bestandsbibliothek nachgemessen 2026-11-01 15:58** (Evaluierung + Go, `98062966`): 24.857
  Dateien trugen Cue-In 0 / Cue-Out = Länge (Analyzer-Parser-Fehler seit Mai, `686ad377`).  Messgeschwindigkeit
  4 s je Stunde Audio; Trockenlauf in vier Teilen 40 min → 19.997 Änderungen, 22 Ausreißer; Nebenfund `!`/`%` in
  Pfaden (383 Dateien, `escapeshellarg`, behoben, auch Library-Knopf).  `--apply --skip-flagged`: 19.975 Dateien,
  155 künftige Zeilen, 65 Instanzen neu ausgelegt, 10 s; Nachprüfung: 4.882 Dateien bleiben bei 0/Länge (4.860 ohne
  Stille + 22 markiert), alle künftigen Zeilen = Dateiwerte, PLAYOUT las den Plan 15:58 neu.  Rückfall: `--restore`
  mit den CSV-Berichten (`logs/cue_redetect-*.csv`, Kopie `C:/Temp/optd/cue_reports/`) + Backup 02:30.
- ✅ **22 markierte Titel vom Operator 2026-11-01 erledigt** (Cue-Punkte von Hand gesetzt oder Dateien gelöscht;
  Liste `C:/Temp/optd/cue_reports/flagged_22.txt`).  Ursprünglich: 3× Cue-In > 10 s
  (ids 3081 „35 Minutes“ 30 s, 17253 „Swans Will Save“ 60 s, 22303 „Meine Abschiedssendung“ 11 s), 19× stiller Rest
  > 30 s, meist Hidden Tracks (ids 1125, 1650, 2653, 2779, 4643, 6678 „DMD KIU LIDT“ 367 s, 7567, 8929, 9235, 11793,
  16413, 16889, 17415, 17615, 18581, 18754, 19835, 20877, 24335).  Werkzeug: Library-Knopf „Cue Points“ (übernimmt
  die Messung) oder Track-Editor (Hand).  Operator-Geschmack, kein Fehler.

**Vormerkung aus der Evaluierung 2026-10-25:** „Wir behalten uns dieses Thema im Backlog für später." Vorbedingungen für
einen späteren Start: frische Windows-VM für die Install-Probe, GitHub-Org/Repo durch den Operator, ruhige Woche
für den filter-repo-Lauf (Historie wird neu geschrieben, alle Klone/Worktrees danach neu).

Operator-Frage: RASTATIME auf GitHub veröffentlichen, in unregelmäßigen Abständen Releases anbieten,
Update aus GitHub heraus (eventuell per Knopf in der UI).

**Befund (Ist-Stand 2026-10-25):** AGPL-3.0 (LICENSE, Pflicht als LibreTime-Fork), README mit Fork-Tabelle,
CONTRIBUTING, FORK_NOTES, docs/operator INSTALL (756 Zeilen) + UPGRADE (306 Zeilen, stop → deploy → pip →
migrate → restart) + COMPONENTS, drei GitHub-Workflows (`python.yml` ruff + pytest, `php.yml`, `release.yml`:
Tag `v*.*.*` → Wheels je Backend-Paket + Frontend-Zip + Release aus dem CHANGELOG-Abschnitt).  Kein Remote,
kein `v`-Tag, GitHub-Org „RASTATIME" aus den README-Badges existiert nicht (404).  1.082 Commits seit 2026-04-24.

**Blocker vor dem ersten Push:**
1. Historie 1,07 GiB: Audiodateien `scheduler/*.mp3|wav|flac` (bis 137 MB je Datei) in alten Commits -> GitHub
   lehnt Dateien > 100 MB ab.  Historie mit `git filter-repo` bereinigen (oder frischer Start mit einem Commit).
2. Geheimnisse in der Historie: `config/icecast.xml` 4x committed (3 Passwortzeilen; Werte seit 2026-10-24 rotiert,
   also tot, trotzdem entfernen), LibreTime-Baseline-Beispielschlüssel.  Gleicher filter-repo-Lauf.
3. Frischer Klon läuft nicht: `frontend/legacy/vendor` (211 MB) ist ignoriert, composer.json/lock vorhanden, aber
   kein INSTALL-Schritt „composer install"; INSTALL nennt Liquidsoap 2.4.4 / Icecast 2.4.4 (live 2.4.6 / 2.5.0).
   Niemand hat seit der Baseline eine Neuinstallation nach INSTALL.md gemacht -> Install-Probe auf frischer
   Windows-VM ist der eigentliche Brocken.
4. Standortspezifisches im Code: `exampleradio` 4 Dateien, `D:/stor` 5, `192.168.1.64` 8, `studio` 11 (meist Tests,
   Beispiele, Kommentare) - durchgehen, keine Blocker erwartet.  Root-Aufräumen: BLOCKERS_T0.1, IMPLEMENTATION_PLAN,
   POST_IMPLEMENTATION, CLEANUP_INVENTORY nach docs/dev/history, lokale Zustandsordner nur lokal ignorieren; BACKLOG bleibt.
5. Stereo Tool ist proprietär (nicht im Repo, Lizenz je Betreiber) -> als optional dokumentieren.  SECURITY.md,
   Issue-Vorlagen, Hinweis „Windows 11 only" (CONTRIBUTING hat ihn).

**Stufen:**
- 🟡 **Stufe 0 - Veröffentlichung:** filter-repo (Audio + icecast.xml), Root aufräumen, composer-Schritt + Versionen
  in INSTALL, SECURITY.md, Org/Repo anlegen (Operator), Push, CI grün bekommen.  ~2 Tage + Install-Probe auf
  frischer VM 1-2 Tage (VM stellt der Operator).  **Vorbedingung seit 2026-10-28:** Marke „libretime" → „rastatime"
  Stufe B (Paketnamen, `RASTATIME_*`, Konfigdatei, gettext-Domäne, PHP-Klassen; eigener Abschnitt mit Brücken-
  Vorgehen, ≈ 1 Tag + Beobachtungswoche) vor dem ersten Push, damit fremde Entwickler keine halbe Umbenennung sehen.
- 🟡 **Stufe 1 - Releases:** SemVer ab `v1.0.0`, Versionsnummer ins Produkt (Settings/About + `/api/version`),
  CHANGELOG-Abschnitt je Version (release.yml liest ihn), Tag pushen -> Release.  ~½ Tag.
- 🟡 **Stufe 2 - Update-Skript `rt-update.ps1` - DEFER (Operator 2026-11-21):** UPGRADE.md automatisiert: Backup (Aufgabe RASTATIME-Backup),
  Dienste stoppen, `git fetch` + Checkout des Release-Tags (oder Release-Zip), `composer install`, `pip install -e`,
  Migrationen, Dienste in Reihenfolge starten, Smoke-Test (health, Mounts), Rollback auf den vorigen Tag + DB.
  Erhöhte Rechte nötig (Dienste).  ~1 Tag + Probe.
- 🟡 **Stufe 3 - Knopf in der UI (Defer, bestätigt vom Operator 2026-11-21):** Settings → „Updates": Versionsprüfung gegen die GitHub-Releases-API
  (wie `scripts/update_check.py`), Changelog anzeigen, „Install" startet `rt-update.ps1` als geplante Aufgabe
  mit erhöhten Rechten (Apache/PHP läuft ohne Admin, der Updater stoppt Apache selbst), Wartungsseite + Fortschritt
  aus einer Statusdatei, Abschluss im ruhigen Moment (Standby übernimmt die Hörer wie beim geplanten Neustart).
  ~2-3 Tage.  Vorbedingung: zwei echte Releases sind über Stufe 2 gelaufen.

**Empfehlung (bei Wiederaufnahme):** Stufen 0-2 in dieser Reihenfolge, Stufe 3 danach.  Ohne die Install-Probe auf einer
frischen VM nicht veröffentlichen - sonst scheitert der erste fremde Nutzer an Schritt 1.

## CBA-Anbindung und Veroeffentlichung (Evaluierung 2026-11-01, Operator-Notizen)

### ✅ CBA-Anbindung ("Archiving"): Episoden auf cba.media archivieren - Stufe 1 + 2 + 3 abgenommen 2026-11-03, als erledigt markiert 2026-11-14 (evaluiert 2026-11-01)

Operator-Wunsch: Sendungen werden heute von Hand ueber die CBA-Weboberflaeche
hochgeladen; RASTATIME soll die Aufzeichnung jeder Instanz nach dem Ende
automatisch als CBA-Beitrag veroeffentlichen (spaeter Apple/Spotify ueber den
CBA-Feed).  Recherche: cba.media ist ein WordPress mit offener REST-API
(`wp/v2/posts` mit Taxonomien `language`, `editor`, `tags`, Meta `station_id`;
Inhaltstypen `series` = Podcast, `station`, `channel`; Medien-Upload
`wp/v2/media`; Anmeldung per Anwendungspasswort; undokumentiert
`cba/v1/zipupload`, `media/v1/ingest`).  Die CBA-eigenen Pflichtfelder (Lizenz
kommerziell/Bearbeitung, AKM, Produktionsdatum, Erstausstrahlung, Thema,
Podcast-Zuordnung) sind im Index nicht beschrieben.  AURA (gitlab.servus.at/
aura, AGPL) macht das Gewuenschte mit dem Dienst "battery": CBA-ID je Sendung,
Zugangsdaten je Sendung oder je Benutzer, automatischer Upload nach der
Ausstrahlung ohne ungeplanten Fallback, Lizenz-Zuordnungstabelle,
"Number of people involved" fuer die RTR-Statistik.

Geplanter Schnitt (Empfehlung Go in Stufen, Risiko niedrig fuer den Betrieb):
0. Klaerung mit CBA (office@cba.media) oder AURA-Code: API-Nutzung erlaubt,
   Felder fuer Lizenz/AKM/Produktionsdatum/Podcast-Zuordnung, Testpodcast,
   Rate-Limits.  **Vorbedingung fuer Stufe 2-3.**
1. Autor:innen/Redaktions-Profile (Settings, eigene Tabellen, N:M zu Sendungen),
   Sendungs-Metadaten fuer CBA (Edit Show -> "Veroeffentlichung": CBA-Podcast-ID,
   Automatik, Lizenzvorgaben, Thema, Sprache, Schlagworte, Teaser-Vorlage),
   Teilnehmerzahl je Sendung mit Instanz-Override + Jahresstatistik.  ~2 Tage,
   unabhaengig von CBA.
2. CBA-Upload manuell aus dem Kalender (Kontextmenue der gelaufenen Instanz:
   "Publish to CBA", "Link existing CBA post"), Auftragstabelle + Python-Worker
   (nicht Playout, nicht PHP-Webrequest), Sichtbarkeit waehlbar (Privat/
   Ungelistet/Oeffentlich), Status im Instanz-Dialog.  ~3 Tage.
3. Automatik: nach dem Import der Aufzeichnung (§23.66) Beitrag anlegen und
   veroeffentlichen, Bedingungen: kein ungeplanter Fallback, mindestens ein
   Autor:innen-Profil, Pflichtfelder gesetzt; Wiederholungen (§23.65) nicht
   erneut veroeffentlichen, sondern als Wiederholung verknuepfen.  ~1 Tag.
4. Apple/Spotify: ueber den CBA-Podcast-Feed, einmalige Einreichung, kein Code.
Gesamt ~2.000-2.500 Zeilen, ~8 Arbeitstage plus Wartezeit auf CBA.

**Befund 2026-11-02 aus dem AURA-Code (gitlab.servus.at/aura/battery,
packages/cba_integration + aura_common/apis/cba_api.py):** Der Upload laeuft
ueber EINEN Aufruf `POST https://cba.media/wp-json/cba/v1/zipupload`
(multipart: Feld `meta` = JSON, Feld `file` = ZIP mit `audio.<ext>` und
optional `image.<ext>`), Anmeldung HTTP Basic mit CBA-Benutzername und
Passwort (Anwendungspasswort), optional Query-Parameter `api_key`, Timeout
5 min, Antwort `{success, post_id, attachment_ids}` bzw. `{success:false,
message}`.  `meta`-Felder: `title`, `content`, `teaser`, `languages`
(Sprachcodes, max. 3), `production_date`, `broadcast_date`,
`publication_date`, `category_id` (= Thema, Liste via `wp/v2/categories`),
`series_id` (= Podcast-ID), `status` (private | unlisted | publish | future),
`license` (Schluessel: copyright, cc by-nc-nd, cc by-nd, cc by-nc, cc by-sa,
cc by, cc zero, pd), `tags` (kommagetrennt), `editors` (kommagetrennte
Namen = Redakteur:innen), `contains_copyright` (= AKM-Material),
`remove_copyright_regions`, `regions` (Abschnitte start/end/type music|
spokenword/license/title/author/description aus dem Playlog),
`image_license`, `image_caption`.  AURA verhindert Doppel-Uploads ueber die
gespeicherte Post-ID und sperrt je Episode.  Damit ist Stufe 0 weitgehend
geklaert; bei CBA bleibt zu fragen: Erlaubnis/Testpodcast, Rate-Limits,
ob `api_key` noetig ist.  Operator-Klarstellung 2026-11-02: Automatik =
Upload UND Veroeffentlichung (status publish) einige Minuten nach dem Ende
jeder Instanz, Redaktionsteam an der (wiederholenden) Sendung; manuell =
Kontextmenue einer gelaufenen Instanz im Kalender.  Weiterhin kein Go.
Operator 2026-11-03: zusaetzlich ein **Bild je Episode/Instanz** (optional,
neben dem Bild der Sendung/des Podcasts) - der zipupload traegt es als
`image.<ext>` im ZIP mit `image_license`/`image_caption`; Ablage z.B. im
Instanz-Dialog (Edit Instance) oder beim manuellen Upload waehlbar.

**Entscheidungen 2026-11-03 (Operator):** Go fuer Stufe 1 mit den
Empfehlungen; Anfrage an CBA (Stufe 0) verschickt der Operator selbst.
- E1 Upload laeuft im Worker-Dienst (RASTATIME-WORKER wird vom Platzhalter
  zum Job-Runner), nicht im API-Prozess (der liefert dem Playout den
  Sendeplan) und nicht in PHP.
- E2 CBA-Zugangsdaten unter Settings, Passwortfeld nur setzbar (nicht
  auslesbar), ein Stationskonto; Konten je Sendung erst bei Bedarf.
- E3 Redaktionsteam = eigene Profile (Name, optional mit Benutzer
  verknuepft), N:M zur Sendung.
- E4 Episodenbild optional, JPG/PNG, Ablage wie Sendungsbilder
  (`imported/episode-images/<Instanz>/`), mit Bildlizenz und
  Bildunterschrift; ohne Episodenbild wird KEIN Bild mitgeschickt (CBA
  zeigt das Podcast-Bild - am Testpodcast pruefen).
- E5 Die Automatik laedt immer die Aufzeichnung hoch.  Offen vor Stufe 2:
  beim manuellen Upload wahlweise eine andere Library-Datei?
- Episodendaten liegen in einem eigenen Dialog "Episode..." im
  Kalender-Kontextmenue (auch fuer gelaufene Instanzen; das
  Sendungsformular oeffnet keine vergangenen Instanzen), die
  Sendungs-Vorgaben im Abschnitt "Publishing" des Sendungsformulars.
- Teilnehmerzahl: Wert je Sendung, Override je Episode, Uebersicht unter
  Analytics -> Participants (Jahr waehlbar, je Sendung, Summen, fehlende
  Werte, CSV).
- Stufe 4 (Apple/Spotify ueber den CBA-Feed) gilt fuer oesterreichische
  Stationen; die direkte Anbindung fuer internationale Stationen steht als
  eigene Idee unten.  Die `regions` (Musik/Wort fuer AKM) bleiben Idee.

**Stand 2026-11-03: Stufe 1 gebaut** (Architektur §23.79, Migration 0074,
Handbuch "Publishing"): Settings -> Editorial Team, Abschnitt Publishing im
Sendungsformular, Kalender "Episode..." (auch gelaufene Instanzen, Bild
JPG/PNG <= 10 MB), Analytics -> Participants mit CSV.  Probe
`C:/Temp/optd/publishing_probe.php` gruen.  Browser-Abnahme durch den
Operator bestanden 2026-11-03 (Formular, Dialog mit Bild-Upload, beide
Seiten).  Anfrage an CBA hat der Operator am 2026-11-03 verschickt.  Vor
Stufe 2: Antwort von CBA, Entscheidung "manueller Upload mit anderer
Library-Datei?", Auswahllisten fuer CBA-Podcast/-Thema statt Nummern
(wp/v2/series, wp/v2/categories).

**CBA-Antwort und Spezifikation 2026-11-03** (vom Operator, ZIP-Upload-API):
Anmeldung per HTTP Basic mit CBA-Benutzername + WordPress-Anwendungspasswort
("API-Key", im CBA-Profil anzulegen; kein `api_key`-Parameter), Upload nur
fuer die Rollen admin/author/podcaster/stationmanager/channelmanager.  JEDE
Sendung braucht einen CBA-User, unter dessen Namen sie erscheint.  Pflicht in
`meta`: title, content (nicht leer), languages (max. 3 aus der CBA-Liste),
production_date (YYYY-MM-DD, Vergangenheit), category_id; optional
broadcast_date, publication_date, series_id (leer -> privat), status
(Standard privat), license (copyright, cc by, cc by-nc, cc by-nd,
cc by-nc-nd, cc sampling+, cc zero, pd - kein cc by-sa), tags, editors,
contains_copyright, image_license (frei), image_caption (<= 500), regions.
ZIP: genau eine Audio/Video-Datei (mp3, ogg, opus, webm, mp4) und hoechstens
ein Bild (jpg, gif, png).  Kein Endpunkt zum nachtraeglichen Aendern;
"Kommentare erlauben" ist nicht in der API (CBA-Voreinstellung gilt).

**Entscheidungen 2026-11-03 (Operator), ersetzen E2 und klaeren E5:**
- Zugang: eigene Liste **Settings -> CBA Accounts** (Bezeichnung, Benutzername,
  Anwendungspasswort nur setzbar), nur Admins verwalten sie; jede Sendung
  waehlt ihr Konto im Abschnitt Publishing.
- Lizenz: Auswahlliste mit den CBA-Schluesseln bleibt, je Sendung; die
  Matrix Nennung/kommerziell/Bearbeitung -> Lizenz steht als Hilfe im Tooltip.
- Erstausstrahlung = Beginn der Instanz (Stationszeit); Produktionsdatum =
  Sendetag, im Dialog "Episode..." ueberschreibbar.
- "Instance Description" verschwindet aus Edit Instance; "Episode..." ist die
  einzige Stelle fuer die Beschreibung.
- Automatik (Stufe 3): Schalter je Sendung (aus); keine Uploads bei fehlendem
  Konto/Thema/Sprache/Text, ohne brauchbare Aufzeichnung (< 50 % der
  Sendungslaenge), bei Wiederholungen, bei vorhandener Post-ID, bei
  "Nicht veroeffentlichen" im Episoden-Dialog; nur Episoden, die nach dem
  Einschalten enden (keine Aufarbeitung); Start einstellbare Zeit nach dem
  Import (Vorschlag 30 min), Wiederholen bis 24 h, danach Grund im Dialog.
- Manueller Upload darf statt der Aufzeichnung eine andere Library-Datei
  nehmen (nur Formate, die CBA annimmt).

**Stand 2026-11-03 abends: Stufe 2 gebaut** (Operator-Go, Architektur §23.80,
Migration 0075).  Operator: das Feature heisst **"Archiving"** ("Publish"
gehoert zu My Podcast), Knopf "Archive online..." (DE "Online archivieren...");
Upload nur Admins + PMs, Bremse 4 Mbit/s.  Gebaut: Settings -> CBA Accounts
(Admins, Verbindungstest, Upload-Grenze), Archiving-Abschnitt mit Konto,
Sichtbarkeit, Themenliste, Lizenz-Matrix-Tooltip; Episode-Dialog mit
Produktionsdatum, "nicht automatisch archivieren", Block "Online archive"
(Vorab-Pruefung, Audio-Wahl, Status, Link existing post); RASTATIME-WORKER
als Job-Runner (gebremster Datenstrom, Wiederholen nur bei sicher nicht
angekommen, "unklar" nie automatisch).  Zusaetzlich: Lizenz ist Pflicht
(sonst CC BY bei CBA), Edit Instance verlor Episodendaten (behoben).
Offen: Neustart RASTATIME-WORKER + Apache durch den Operator, erster echter
Upload (Sichtbarkeit privat) in einen Podcast nach Wahl, danach Stufe 3
(Automatik, ~1 Tag).

**Abnahme Stufe 2 am 2026-11-03 bestanden:** drei Testsendungen von Hand
archiviert (privat und oeffentlich, je eigener Beitrag im Testpodcast).
Unterwegs behoben: Meldungen der Konten-Seite gingen verloren, Rolle
`station_manager` (Spec: `stationmanager`) wurde abgelehnt (79c66ccd), das ZIP
im Upload hatte absolute Positionen - HTTP 400 "ZIP file couldn't be opened"
(19be7886).  Offen vor Stufe 3: Erkennung "ungeplanter Fallback" (es gibt
keinen gespeicherten Quellen-Verlauf je Instanz), Ort der Verzoegerung,
Meldung fehlgeschlagener Automatik-Uploads.

**Stufe 3 gebaut 2026-11-03** (Operator-Go mit A (a), B, C wie empfohlen;
Architektur §23.81, Migration 0076 live): Schalter "Archive automatically"
je Sendung, Wartezeit unter Settings -> CBA Accounts (30 min), Worker prueft
alle 5 Minuten, ueberspringt nach 24 h mit Grund, Warnhinweis
`archive_failed` 7 Tage.

**Stufe 3 abgenommen 2026-11-03** (WORKER + Apache 17:01 neu gestartet):
Testsendung mit Schalter, Aufzeichnung und Wartezeit 5 min.  Ab Faelligkeit
wartete die Episode mit Grund ("neither the episode nor the show has a
description", Log + Episode-Dialog); nach dem Nachtragen der Beschreibung
legte der naechste Durchlauf den Auftrag selbst an (Trigger `auto`),
Upload 36 MB in 85 s, Beitrag oeffentlich, Episode verknuepft.  Rest:
Wartezeit wieder auf den gewuenschten Wert stellen (Operator).

Nachtrag 2026-11-03 (Operator, Feinschliff §23.82): Settings "Archiving"
als eine Seite (Teams + CBA-Konten), ein Redaktionsteam je Sendung
(Dropdown), Kalender "Archive Online", ohne Beschreibung geht der
Sendungsname als Text an cba.media.  Offen: Apache- + WORKER-Neustart,
Sichtprobe durch den Operator.

Nachtrag 2026-11-03 (Operator-Go): Hinweis "Sendung ohne Beschreibung"
unter dem Schalter gebaut - das Formular prueft die Beschreibung nicht (sie
kann je Episode kommen), bei der Abnahme wartete die erste Episode genau
darauf.  Nur Hinweis, keine Sperre; neue Texte nach Apache-Neustart.

Nachtrag 2026-11-04 (Operator): "Editorial Teams" heissen in RASTATIME
**Producers** (DE Produzenten) - meist eine Person, manchmal ein Team; an
cba.media weiter als *editor*.  Keine Team-Zahl mehr in Participants, CSV
und Jahresbericht, nur "People involved".  "Link existing post" bleibt wie
es ist (e1964fb7).

Nachtrag 2026-11-04 (Operator-Go): **Archiv-Status-Seite gebaut**
(Analytics -> Archive Status, §23.86): laufend/wartend, was die Automatik
in 7 Tagen vor sich hat, Probleme 30 Tage, Verlauf mit Filter + CSV;
Abbrechen nur fuer wartende Auftraege, Erneut (nach "unklar" mit
Rueckfrage), Beitrag verknuepfen; Link im Warnhinweis.  Apache neu
gestartet, Texte in allen Sprachen sichtbar (Operator 2026-11-04).  Der
Block "Steht an" ist live erst mit einer Sendung mit "Archive
automatically" in den naechsten 7 Tagen zu sehen (geprueft per
Rollback-Probe).

Nachtrag 2026-11-04 (Operator-Kosmetik, Empfehlungen gewählt): Analytics
geteilt in People Involved + Programme Minutes; "Number of involved
people" unter "Own production" (nur sichtbar mit Häkchen, zählt nur für
Eigenproduktionen, Wert bleibt); Archiving in Edit Instance nur lesbar;
Alerts je Kanal ein Häkchen statt Hauptschalter (§23.87).  Apache,
PLAYOUT und API neu gestartet, Sichtprobe bestanden (Operator
2026-11-04); Alerts im Settings-Menü unter Local Machine.

### 💡 Ersatzprogramm statt Live-Sendung erkennen (Archivierung, Operator 2026-11-03: spaeter)

Die Automatik archiviert die Aufzeichnung auch dann, wenn statt einer
Live-Sendung das Ersatzprogramm lief (Moderation kam nicht).  RASTATIME
speichert keinen Verlauf, welche Quelle je Instanz on air war.  Idee: das
Playout meldet je Instanz die Sekunden mit Ersatzprogramm (Quellen-
Umschalter, Option d), die Automatik ueberspringt ab einer Schwelle.
Aufwand ~1-2 Tage, braucht einen PLAYOUT-Neustart.  Vorbedingung: die
Automatik hat sich bewaehrt und der Fall kommt tatsaechlich vor.

### 💡 Apple Podcasts / Spotify direkt fuer internationale Stationen (Operator 2026-11-03: Backlog)

Oesterreichische Stationen erreichen Apple/Spotify ueber den CBA-Podcast-Feed
(CBA-Anbindung Stufe 4, kein Code).  Stationen ausserhalb Oesterreichs haben
keine CBA; fuer sie braeuchte RASTATIME einen eigenen oeffentlichen
Podcast-Feed je Sendung (RSS 2.0 mit iTunes-Namensraum: Episoden aus den
Aufzeichnungen, Episodenbild/-text aus der CBA-Stufe 1, Enclosure-URLs
oeffentlich erreichbar) und die einmalige Einreichung bei Apple/Spotify.
Vorbedingungen: CBA-Anbindung Stufe 1-2 (Episodendaten), Entscheidung ueber
oeffentliches Hosting der Audiodateien (Bandbreite, Speicher, Reverse Proxy;
siehe "Oeffentliche Studio-Instanz").  Die bestehende Station-Podcast-Seite
("My Podcast") waere der naheliegende Ausgangspunkt.

### ✅ CBA: Musik- und Wortabschnitte als `regions` mitschicken (Operator 2026-11-03: Backlog) - GEBAUT 2026-12-06 (Go Option B, §23.149)

Der zipupload nimmt `regions` (start/end/type music|spokenword, Titel,
Interpret, Lizenz) sowie `contains_copyright` und
`remove_copyright_regions`.  Die Abschnitte liessen sich aus dem
Sendeverlauf (cc_playout_history) der Instanz bilden, Line-In/Webstream als
Wort.  Vorbedingung: Antwort von CBA, was mit den Angaben geschieht (wird
AKM-Musik aus der oeffentlichen Fassung entfernt?), und CBA-Stufe 2.
~1 Tag.

**Evaluierung 2026-12-06 zusammen mit „Segmente" (Entscheidung des Operators offen):**
- **Vorfrage beantwortet** durch die CBA-Spezifikation vom 2026-11-03: `regions` sind Kapitel im Beitrag;
  `remove_copyright_regions` schneidet Abschnitte mit Lizenz `copyright` heraus und legt eine zweite Datei
  für Download und RSS an; `contains_copyright` sperrt den Download.  CBA-Stufe 2 und 3 sind gebaut.
- **Archivierung läuft noch nicht für echte Sendungen:** 4 Uploads, alle am 2026-11-03 (Testsendungen);
  5 Sendungen mit CBA-Konto, alle Testsendungen ohne Episoden in den letzten 30 Tagen; alle 5 schicken
  `contains_copyright` = true.
- **Beide Punkte sind ein Feature** („Abschnitte je Episode"): der 7-Tage-Catchup-Player ist seit
  2026-11-23 verworfen, die Segmente hätten nur noch CBA (und optional Podcast-Kapitel) als Abnehmer.
- **Datenlage im Sendeverlauf (30 Tage):** 445 h Musikdateien (überwiegend Auto DJ), 104 h vorproduzierte
  Sendungsdateien (eine Datei je Sendung, innen keine Angaben), 146 h ohne Datei (Live-DJ, Line-In,
  Webstream), ~21 h Jingles/Teaser/News.  Für Sendungen, die man archivieren würde (live oder
  vorproduziert), liefert der Verlauf also kaum Abschnitte; brauchbar nur bei Sendungen aus Einzeltiteln
  (Playlist, Autoloading).
- **Zeitbezug:** archiviert wird die Aufnahme, schon ab 50 % Abdeckung; bei Teil-Aufnahmen stimmen die
  Verlaufszeiten nicht - Regionen nur bei voller Aufnahme.
- **Optionen:** (A) automatisch aus dem Verlauf, ohne Editor: je Musiktitel (Track Type Music) eine Region
  `music`/`copyright` mit Titel und Interpret, Schalter je Sendung, kein `remove_copyright_regions`;
  Worker + ein Feld im Archiving-Abschnitt, ~1 Tag.  (B) A + editierbare Abschnitte je Episode im Dialog
  „Archive Online" (eigene Tabelle, aus dem Verlauf vorbefüllt, Moderierende ergänzen Wort/Titel bei
  Live-Sendungen, Lizenz je Abschnitt), optional „Musik aus Download/RSS entfernen" je Episode mit
  Warnung; ~3 Tage, Migration, Manual ×4.  (C) Defer.
- **Risiko:** für den Sendebetrieb keines (nur Worker/Legacy-UI, kein Playout).  Fachlich: unvollständige
  Regionen + `remove_copyright_regions` -> AKM-Musik im freien Download/RSS, deshalb nie automatisch;
  CBA hat keinen Update-Endpunkt, falsche Regionen lassen sich nur auf cba.media korrigieren.
- **Empfehlung: Defer (C)**, bis eine echte Sendung regelmäßig archiviert wird; dann A als erster
  Schritt, B nur, wenn Moderierende Kapitel tatsächlich pflegen wollen.  `remove_copyright_regions`
  automatisch: No-Go.

**Go des Operators 2026-12-06: Option B**, mit den Antworten: gespeicherte Abschnitte, sonst die des
Sendeverlaufs (Schalter je Sendung, nur volle Aufnahme); Musik + Wortlücken ab 20 s; mit Player der
Aufnahme; auch Hosts dürfen „Remove copyrighted music" ankreuzen.  Zusatzwunsch: **Hosts der Sendung sollen
selbst hochladen können** (bisher nur Admins/PMs).

**Gebaut 2026-12-06 (§23.149, ARCHITECTURE 0.181):** Migration 0091 (`cc_episode_region`, Spalten an
`cc_episode`, `cc_show_archiving`, `cc_cba_upload`); Ableitung `rastatime_api.archiving_regions` (Musik =
Track Type Music mit Titel/Urheber, Überblendung endet am nächsten Titel; Lücken ab 20 s = Wort mit
Sendungslizenz; Live/Line-In/Webstream/Sendungsdateien/Aufnahmen/gelöschte Dateien = **kein** Abschnitt,
damit keine Fremdmusik als eigenes Wort deklariert wird); interne API-Route `log-regions`; Block „Sections"
in Online archivieren mit Player, Zeiten, „Position übernehmen", Art, Lizenz, Titel, Urheber, Beschreibung,
„Fill from the broadcast log", „Forget saved sections"; Kästchen „Remove copyrighted music"; Worker schickt
`regions` nur mit der Aufnahme und `remove_copyright_regions` nur mit Kästchen und mindestens einem
`copyright`-Abschnitt; Hosts starten Uploads (Aufnahme oder eigene Datei) und verknüpfen Beiträge.
Probe `regions_probe.php` 51/51 (zurückgerollt), 187 Worker-/Migrationstests.  Befund Referenzmaschine:
46 von 57 aufgenommenen Episoden der letzten 30 Tage waren durchgehend live/Line-In (der Verlauf liefert
dort nichts, der Editor ist das Werkzeug), 11 automatisierte Musikslots bekamen ihre Titel.

**LIVE seit 2026-12-06 16:27:** Migration 0091 vom Operator eingespielt, API, WORKER und Apache neu
gestartet.  Live-Prüfung: Route `log-regions` 200 (Musikslot mit Titeln, Live-Sendung leer, fehlende Episode
404), Worker-Probe `regions_worker_probe.py` 9/9 (zurückgerollt: Schalter aus/an, gespeichert vor Verlauf,
fremde Datei ohne Abschnitte, Entfernen-Flag nur mit `copyright`-Abschnitt); Dialog vom Operator
angesehen: „sieht gut aus".
**Offen:** Abnahme TEST_PLAN A2.25 beim ersten echten Upload mit Abschnitten (Kapitel auf cba.media
sichtbar? `remove_copyright_regions` nur, wenn jemand das Kästchen ankreuzt).

### ✅ Segmente fuers 7-Days-Back-Archiv: Beschreibungen je Abschnitt einer Sendung (Operator 2026-11-02: vorerst Backlog) - AUFGEGANGEN in den CBA-Abschnitten 2026-12-06 (§23.149)

Operator-Notiz: Medienbeschreibung fuer Cue-Punkt-Abschnitte (oder ueber den
Sendeverlauf editierbar), damit das Catch-up-Archiv Segmente innerhalb einer
Sendung darstellen kann.  Skizze: eigene Tabelle (Instanz, Von, Bis, Titel,
Text), aus cc_playout_history vorbefuellt, im Kalender editierbar, Ausgabe im
Catch-up-Widget und optional als Kapitelmarken im Feed.  ~500 Zeilen, 2 Tage.
**2026-12-06:** mit „CBA: Musik- und Wortabschnitte als `regions`" zusammen evaluiert (dort Option B);
der Catch-up-Player als Abnehmer ist seit 2026-11-23 verworfen.
**Erledigt 2026-12-06:** die Abschnitte je Episode gibt es jetzt als CBA-Abschnitte (Tabelle `cc_episode_region`, im Kalender editierbar, aus dem Verlauf vorbefüllt).  Kapitelmarken im
eigenen Podcast-Feed sind nicht gebaut - bei Bedarf als neuer Punkt.
Siehe auch "Record-per-Hour (Vorstufe fuer 7-Tage-Catchup)" oben.

### ✅ CBA-Beiträge mit Sendezeit in UTC (Befund 2026-12-06) - Fix GEBAUT 2026-12-06 (§23.152, 94dc735d), Test-Beiträge bleiben (Operator 2026-12-06)

Befund: `archive_jobs.station_timezone()` las eine cc_pref-Zeile `timezone`, die es nie gab (die
Stationszeitzone steht in rastatime.conf, `general.timezone`) - jeder Upload schickte `broadcast_date` in
UTC.  Fix: der Worker liest `general.timezone`; wirksam nach dem Neustart von RASTATIME-WORKER.
Betroffen sind nur die vier Beiträge der Abnahme vom 2026-11-03 (Testsendungen; Posts 800633 privat,
800637, 800665, 800684 öffentlich), Sendezeit je eine Stunde zu früh, Sendetag, Titel und
Produktionsdatum stimmen.  Die CBA-API hat keinen Update-Endpunkt: Korrektur nur von Hand auf cba.media.
Evaluierung 2026-12-06: kein Code, Empfehlung No-Go für eine Korrektur per RASTATIME; der Operator
entscheidet, ob er die Sendezeit der vier Test-Beiträge von Hand berichtigt, sie löscht oder sie lässt.
**Entscheidung 2026-12-06 (Operator):** die vier Test-Beiträge bleiben, wie sie sind.  Fix auf master
und gepusht 2026-12-06.
**Offen:** Neustart von RASTATIME-WORKER - der RASTAREWIND-Stand (§23.151) ist committet, der
Neustart nach Migration 0092 lädt beides; beim ersten echten Upload (Abnahme A2.25) die Sendezeit auf
cba.media mit dem Kalender vergleichen.

## Operator-Punkte 2026-11-03 (Jahresbericht, Alarme, Instanz-Autoloading)

### ✅ Jahresbericht: Sendeminuten „Eigenproduktion“ + Teilnehmende - gebaut 2026-11-03 (Go 2026-11-03, Architektur §23.83)

Häkchen „Own production“ je Sendung (einmalig oder wiederholend), Analytics →
Yearly Report mit Jahresauswahl: Minuten der markierten Sendungen (geplante
Dauer der gesendeten Instanzen), Erstausstrahlungen und Wiederholungen
getrennt, Monatstabelle, CSV; Teilnehmenden-Übersicht darunter.  Antwort auf
die Participants-Frage: der Sendungswert gilt je Episode, ein Episodenwert
ersetzt ihn nur für diese Episode in „Participations“; „People involved“
bleibt der Sendungswert.  Migration 0077 live 2026-11-04 08:36; Abnahme 2026-11-04
bestanden (Häkchen gesetzt, Minuten korrekt).  Alle vier Operator-Punkte vom
2026-11-03 sind damit abgenommen.

### ✅ Alarme per SMTP-Mail und Telegram bei Dead Air und Ausfällen - gebaut 2026-11-03 (Go 2026-11-03, nur Stufe 1, Architektur §23.84)

Kanäle: SMTP mit Anmeldung/TLS (PHP mail() ohne Anmeldung reicht nicht) und
Telegram-Bot; Auslöser Stille-Ersatzquelle, Dienste, Preflight-Warnungen,
Archiv-Fehler; Entprellung, Unterdrückung bei geplanten Neustarts, Entwarnung,
Testknopf, Settings → Alerts.  Signal/WhatsApp/SMS abgelehnt bzw. später.
Gebaut 2026-11-03: blank.detect auf dem Bus -> /audio-event, Playout-Monitor
(Dienste, Preflight), API-Wächter für das Playout, Settings → Alerts mit
Tests.  Abnahme 2026-11-04: Dienste neu gestartet, Dead Air erzeugt, E-Mail
angekommen; Telegram-Test nach dem TLS-Fix 67a09305 (certifi) erfolgreich.
Stufe 1 komplett abgenommen.

### 🟡 Alarme Stufe 2: SMS (Gateway oder GSM-Stick für den Uplink-Ausfall), Signal, WhatsApp - DEFER (Operator 2026-11-03: nur Stufe 1)

Internet-Kanäle schweigen bei totem Uplink; ein GSM-Stick (~30 EUR, AT-Befehle)
wäre der einzige Kanal dafür.  Signal nur über signal-cli (Java, eigene
Nummer), WhatsApp nur über Metas Cloud-API (Business-Konto, Vorlagen, Kosten
je Nachricht).  Push-Apps (ntfy, Pushover) als billiger Zusatzkanal möglich.

### ✅ Edit Instance: Autoloading-Playlists je Instanz - gebaut 2026-11-03 (Go 2026-11-03, Regel „nur vor der Befüllung“, Architektur §23.85)

Instanzspalten (Migration 0078, leer = Vorgabe der Sendung), Häkchen im
Instanz-Formular, Befüllung löst Instanz → Sendung auf; nach der Befüllung
nur Hinweis.  Migration 0078 live 2026-11-04 08:36; Abnahme 2026-11-04 an
Route Rock 11:30 bestanden (nach dem Fix c08967ca: Werte auf die neue
Instanzzeile).

### ✅ Archiv-Status-Seite (laufende Uploads, Historie, CSV) - GEBAUT 2026-11-04 (`399360e8`, §23.86), als erledigt markiert 2026-11-14 (Operator 2026-11-03)

Daten in cc_cba_upload vorhanden; Seite mit Fortschritt, Wiederholen/Abbrechen,
Historie und Filtern.  ~300 Zeilen, 1 Tag.

## Verzögerter Start: Sichtbarkeit im Kalender (Befund 2026-11-04)

### 💡 Kalender und Dialoge zeigen den verzögerten Start nicht erkennbar - IDEA (Operator-Befund 2026-11-04)

Fall „Lebendige Stille" 1.11. 20:30 (Inhalt 30:32, Nachfolger mit „Allow
delayed start"): Datenbank, Playout-Log, Playout History und Cue-Datei der
Stundenaufnahme zeigen den Nachfolger ab 21:00:32, der Podcast lief
vollständig.  Der Kalender rundet die Ereigniszeiten aber auf Minuten
(„21:00 - 23:00"), darum sah es nach einem Schnitt aus.  Der Dialog „Show
Content" liefert die Sekunden (Probe `C:/Temp/optd/show_content_probe.php
<instance>`: 21:00:32, 21:05:03, …).  Idee: Kalender-Ereignis mit
Verschiebungs-Marke („+32 s", Tooltip „delayed start, originally 21:00")
und Hinweiszeile im Dialog „Show Content" aus `delayed_start_from`.
~60 Zeilen (eventFeed + Dialog + CSS), 2 h.  Kein Go.

## Sendungsgrenze ohne Delayed Start: Vorgänger hart am Show-Ende schneiden (Operator-Regel 2026-11-06)

### ✅ Strikte Sendungsgrenze - GEBAUT 2026-11-06 (Go 2026-11-06, §23.92; LIVE seit 13:51; Grenzen 14:00 und 14:07 sauber (rt_cut 0.0, Kette -0,05 s), Schnittpfad live noch nicht ausgelöst, per Tests abgedeckt)

Regel des Operators: ein Titel darf nur dann über das Show-Ende laufen,
wenn die Folgeshow „Allow delayed start" hat; sonst Schnitt am Show-Ende.
Ist-Stand (playout_scheduler PLAY, rt_transition „show"): an der Grenze
wird der Vorgänger nur geschnitten, wenn er mehr als Puffer 3 s +
SKIP_TOLERANCE 1,5 s = 4,5 s Rest hat; darunter spielt die Form „show"
seinen gepufferten Schwanz zu Ende (2 s + 1 s Fade) und die Show beginnt
bis zu ~4,5 s zu spät.  „show_skip" fadet 1 s NACH der Grenze.  Geplante
Überläufe fängt das Autoloading (Zeile am Show-Ende gekappt) bzw. der
ShowShift (Delayed Start, 15 min vorher) ab; Laufzeit-Verzug (späte
Starts, Hand-Inhalt) nicht.
Plan: (1) Playout kennt allow_delayed_start der Folgeshow (API Show-Feld
+ Payload); (2) Grenze ohne Flag: Toleranz 0,3 s statt 4,5 s, und beim
Queue-Ahead den erwarteten Überlauf X (Vorgänger-Ende minus Zeilenstart,
0,3..3 s) per `var.set rt_cut = X` melden; (3) Template-Form „show" mit
rt_cut > 0: Schwanz (3 − X − 0,3 s) spielen, 0,3 s ausblenden, Folgetitel
exakt an der Grenze; X > 3 s: show_skip mit 0,3-s-Fade statt 1 s;
(4) Grenze MIT Flag: heutiges Verhalten.  ~90 Zeilen Playout + 15 Zeilen
Template + Tests; 0,5-1 Tag; Liquidsoap-Neustart (Template).  Sinn: TOH
pünktlich zur vollen Stunde.  Risiko: mehr hörbare Schnitte, wenn die
Kette spät ist (gewollt); Fehlerbild = Doppelübergang, Replikat-Probe an
drei Grenzen; Rückfall git revert + Neustart.
Hinweis zur Messung: der Stundenanfang der 24/7-Aufnahme ist bis ~1,5 s
ungenau (Pipe-Neustart) - Pünktlichkeit über Playout-Log „file chain
runs ±x s" oder Zeitstempel im Stream messen, nicht über t=0 der Datei.

## Firewall-Wächter sperrte den Operator aus (Vorfall 2026-11-06 10:47, behoben)

Kalender-Tab mit veraltetem CSRF-Token (Sitzung in anderem Tab erneuert)
pollte event-feed minütlich -> 52 × 403 in 60 min -> Regel
„RASTATIME-Block <WAN-IP>" für 24 h -> VNC + HTTPS von außen tot, LAN ok.
Der Wächter zählt 4xx außer 401.  Fix (Go 2026-11-06): Acl_plugin
antwortet bei vorhandenem-aber-falschem Token 401 + Header
X-RASTATIME-Refused: csrf-stale (fehlendes Token: 403 csrf-missing);
common.js stoppt bei 401 oder 403-mit-Header alle Poll-Timer.  Operator
trug seine Adresse unter Allowed addresses ein.  Entsperren von Hand:
rt-blocks.ps1 -Unblock <ip> (Admin) oder System Status -> Blocked
addresses.  Hinweis: das Entfernen einer Firewall-Regel ist für die
Assistenz-Sitzung gesperrt (Auto-Modus), der Operator macht es selbst.

## ICY-Titel blieb beim Sendungsstart 08:15 stehen (Befund 2026-11-06, Beobachtung läuft)

Operator sah in foobar2000 beim Start der Datei-Show um 08:15 (taglose
75-min-Datei, Titel = Dateiname, kein Interpret) weiter den Titel des
Vorgängertracks.  Geprüft: die Titelmarke kam 08:15:00 auf dem Bus an
(Stunden-Aufnahme cues.json), Label-Format war damals „Artist - Title";
um 11:00 lief ein weiterer Titel ohne Interpret („KVAntike"), Icecast und
ICY-Mitschnitt (C:/Temp/optd/icy_watch.py) zeigten den Titel korrekt,
foobar2000 ebenfalls.  Vermutung „kein Interpret = kein Titel" widerlegt.
Offen: welcher Mount (OGG trägt Titel in-band, nicht per ICY), Einzelfall
oder Show-Crossfade-Eigenheit.  Operator beobachtet weiter; bei
Wiederholung Mount + Uhrzeit, dann icy_watch.py über den Übergang laufen
lassen.

## Vorbefüllte Instanzen blockieren das Autoloading (Befund 2026-11-05, BBC News 14:00)

Hergang: 2026-10-22 13:00:24-34 wurde ein Smart Block auf die damals
verknüpfte Show „BBC News (Live)" (Donnerstag 14:00) gelegt; eine
verknüpfte Show verteilt Inhalt auf alle künftigen Instanzen (19430 bis
19493, je 2-3 Zufallstitel, Zeilen-IDs 15571 ff.).  Später bekam die Show
die Autoloading-Playlist „BBC News 14h" und wurde entknüpft; die
Instanzen der anderen Wochentage entstanden danach (28xxx) und sind
sauber.  Autoloading füllt nur den freien Rest und ersetzt nichts: am
2026-11-05 13:00:51 „auto 0 rows, 3,4 s frei" -> 14:00 liefen drei
Musiktitel statt Jingle + BBC (vermutlich auch 2026-10-29).
Behoben 2026-11-05 14:12 (Operator-Go): C:/Temp/optd/clear_prefilled_bbc.php
--live leerte 60 künftige Donnerstags-Instanzen (136 Zeilen, time_filled
zurück, ein Schedule-Push); 19433 (12.11.) war schon leer.  Autoloading
baut sie nun eine Stunde vor Beginn.
Dead Air 13:45-14:00 am selben Tag: eine Mitschnitt-Show ohne
Autoloading-Playlist) wurde bis 3.11. von Auto-DJ „fill incomplete shows"
gefüllt; seit Auto-DJ aus ist sie leer.  Operator entscheidet: Playlist
zuweisen oder Auto-DJ an.

### 💡 Warnung beim Bau: fremde Zeilen in einer Autoloading-Show - IDEA (2026-11-05)
AutoPlaylistManager::fillInstance: hat die Show eine Autoloading-Playlist
und die Instanz schon Zeilen, obwohl autoplaylist_built=false, dann WARN
im Fill-Log + Preflight-Hinweis (oder Option „vorhandene Zeilen ersetzen").
~40 Zeilen, 2 h.  Dazu: Showbuilder-Drop auf eine verknüpfte Show mit
Autoloading-Playlist bestätigen lassen.

**Dritter Fall 2026-11-08 (Operator-Frage „funktioniert Allow Repeated Tracks nicht?"):**
Sendung 1229 (08:07, nicht verknüpft), Instanz 24103.  Um 02:01:48 wurde die
Autoloading-Playlist 10 (Intro-Datei + Smart Block 357, 8 min, repeat_tracks=0) von Hand
über den Kalender in die noch ungebaute Instanz gelegt (`showbuilder/schedule-add`), um
07:07:33 hängte das Autoloading sie ein zweites Mal an („auto 5 rows") und füllte mit dem
Outro auf → Intro + vier Hinweise doppelt.  Allow Repeated Tracks arbeitet richtig: es gilt
je Block-Auswertung (jede Auswertung lieferte vier verschiedene Titel), nicht gegen Zeilen,
die schon in der Sendung stehen.  „Exclude tracks played lately" zählt geplante Zeilen
(§23.63) und hätte die vier Hinweise beim zweiten Mal ausgeschlossen, die feste Intro-Datei
der Playlist aber nicht.  Zusätzliche Varianten zur Warnung: (c) beim Hinzufügen von Inhalt
in eine ungebaute Autoloading-Episode nachfragen („Autoloading füllt diese Episode um HH:MM -
für diese Episode abschalten?", Edit Instance §23.85); (b) vorhandene Zeilen als Inhalt
werten und Schritt 3 auslassen (Verhaltensänderung: ein bewusst vorab gelegter Einzeltitel
würde dann das Autoloading unterdrücken).
**Vorbedingungen:** Evaluierung auf Operator-Wunsch.

## Öffentliche API und Widgets (Operator-Frage 2026-11-05, Bestandsaufnahme)

Ist-Zustand (curl von außen, 2026-11-05 13:30):
- API v2 (Django, /api/v2/): alles hinter Login/Api-Key (403 ohne), außer
  bewusst offen: version, info (nur Stationsname), now-playing,
  song-requests/search + submit (Wunschfunktion; Suche liefert id, title,
  artist, album, has_artwork).  OpenAPI-Schema (211 KB) und Swagger-UI sind
  OHNE Login lesbar (/api/v2/schema, /schema/swagger-ui).
- Legacy-API v1 (/api/…): mit „Public RASTATIME API" = an (cc_pref
  third_party_api=1, Settings → General) sind live-info, live-info-v2,
  week-info, station-metadata, show-schedules, shows, show-tracks, track,
  track-types, show-logo, stream-m3u öffentlich (nur lesen); der Rest
  verlangt den Api-Key (401 geprüft: version, get-stream-setting,
  list-all-files).  Ein einziger Api-Key (general.api_key) mit Vollzugriff,
  keine Client-Schlüssel.  Keine Drossel auf den Lese-Endpunkten
  (week-info 273 KB je Abruf).
- Widgets (/embed/…): öffentliche iframes, ohne Login per Design; sie
  ziehen aus live-info / track / show-logo / now-playing-data /
  song-requests.  Der Schalter „Public RASTATIME API" ist ihre
  Voraussetzung (steht so in der Beschreibung).  Paket „öffentliche
  Seiten leise" (2026-11-02) ist drauf.
- BEFUND: live-info-v2 liefert für den laufenden Titel die komplette
  cc_files-Zeile: filepath (Serverpfad D:/stor/…), owner_id, md5, comments,
  lyrics, import_status, lptime, …  Upstream-Erbe; öffentlich sichtbar.
- Nebenbefund: /api/v2/now-playing meldete immer is_playing=false (Singleton
  ohne Speisung) - BEHOBEN 2026-11-05 (Go, §23.91): liest jetzt den Sendeplan.

### ✅ Metadaten-Whitelist für die öffentlichen Lese-Endpunkte - GEBAUT 2026-11-05 (Go 2026-11-05, §23.90, live geprüft)
live-info / live-info-v2 / track geben nur noch: title, artist, album,
year, genre, length, starts/ends, artwork/has_artwork, track_type, url
(info_url/buy_this_url).  ~40 Zeilen ApiController + Test, 2 h.  Risiko:
ein externer Nutzer, der heute auf ein anderes Feld zugreift, verliert es
(Widgets geprüft).  Rückfall git revert.

### ✅ Schema und Swagger nur mit Login - GEBAUT 2026-11-05 (Go 2026-11-05, §23.90; wirksam nach API-Neustart)
permission_classes auf den beiden Spectacular-Views, 5 Zeilen, 30 min.
Alternative: bewusst offen lassen, wenn die API Dritten angeboten wird.

### ✅ Manual-Kapitel API (EN/DE/FR/ES) - GESCHRIEBEN 2026-11-05 (docs/manual/API.md ×4, TOC ×4)
Öffentliche Endpunkte (ohne Schlüssel), Api-Key-Endpunkte, Swagger-UI,
Beispiele mit curl, Hinweis „Api-Key nie weitergeben".  ~150 Zeilen je
Sprache, 3 h.

### 💡 Lese-Token je Client für Dritte - IDEA
Heute nur ein Vollzugriffs-Key; wer Dritten mehr als die öffentlichen
Endpunkte geben will, braucht Client-Token mit Leserecht (Tabelle,
Settings-Seite, DRF-Auth-Klasse).  ~250 Zeilen, 1-2 Tage.  Nur bei
konkretem Bedarf.

### 💡 Drossel/Cache für week-info und live-info - IDEA
Apache mod_cache (60 s) oder Zend-Cache; erst bei Lastproblemen.

## Smart Block ohne Treffer bleibt stumm (Befund 2026-11-05, Ausgefedert „Jingle vor BBC")

### 💡 Fill-Warnung und Editor-Hinweis bei Smart Blocks ohne passende Datei - IDEA (2026-11-05)

Befund: die 14 Blöcke „Ausgefedert XX Jingle vor/nach BBC" filtern auf
Album „Ausgefedert XX Jingle vor BBC", die Dateien tragen aber das Album
„Ausgefedert XX Vor BBC" / „Nach BBC" (Block-Name und Album-Name wurden
verwechselt).  Der Block trifft 0 Dateien, die Befüllung übergeht ihn
still: das Fill-Log zählt nur „intro/outro/auto N rows".  Intro- und
Outro-Blöcke derselben Serie passen und laufen.  Kein Code-Fehler, aber
eine Falle ohne Hinweis.  Operator hat Alben und Kriterien am 2026-11-05
angeglichen, Befüllung läuft (Vorschau zeigt bei 0 Treffern "No track match
the search criteria", daneben steht "Duration: 1 items" = Limit, keine
Trefferzahl - leicht zu verwechseln).
Idee: (1) AutoPlaylistManager::expandPlaylist loggt WARN „smart block
<name> matched no file - skipped" und zählt es im Fill-Log mit (empty N);
(2) der Smart-Block-Editor zeigt nach „Speichern" die Trefferzahl der
Kriterien (0 rot).  ~40 Zeilen Legacy, 2 h.  Vorbedingung: Operator-Go.

### 💡 PLAYOUT-Neustart mitten im Webstream verbindet den Stream neu - IDEA (Befund 2026-11-05 17:05)

Befund: Paket-Neuinstallation für v1.2.0, PLAYOUT-Neustart 17:05:45
während eines Webstream-Slots (seit 17:01:05).  Liquidsoap spielte den
Stream in den 7 s ohne PLAYOUT weiter; die neue PLAYOUT-Instanz kennt
aber keinen `_playing_key` und startet den laufenden Stream per Catch-up
neu (`Catch-up: in-progress web stream … (started 288s ago)`, 17:05:52
`stop` + `webstream_start … bridge=3.0s/5.0s`): frische Verbindung,
Brücke füllt neu → vermutlich ein Aussetzer bzw. Sprung von einigen
Sekunden auf Sendung (nicht gemessen; 17 s später übernahm ohnehin die
nächste Datei).  Code: `playout_scheduler.py`, Webstream-Arm-Pfad
(`elif key != self._playing_key:` → `_on_webstream_start`).
Idee: vor dem Webstream-Catch-up die Engine fragen (`webstream.status`
per Telnet, ggf. die laufende URL), wie es die Neustart-Übernahme §23.89
für Dateien tut: läuft dieselbe URL schon, nur den Key binden statt neu
zu verbinden.  Bis dahin Betriebsregel: PLAYOUT nur neu starten, während
eine Datei läuft.  ~1–2 h + Probe an einem Testslot.  Vorbedingungen:
Operator-Go; prüfen, ob Telnet die laufende URL liefert.

## Doppelter Queue-Push nach manuellem Liquidsoap-Neustart (Befund 2026-11-05, 11:00-Testshow)

### ✅ Dateikette 4:27 spät nach zweitem Liquidsoap-Neustart - drei Jingles der bbc-test-Show verloren - GEBAUT 2026-11-05 (Go 2026-11-05, Vorschläge 2+3, §23.89; Abnahme 2026-11-05 12:35 + 13:15 bestanden: Catch-up 5 s bzw. 7 s nach manuellem Neustart, Reconnect-Erkennung 1,3 s, kein Duplikat; Übernahme-Pfad nur per Test abgedeckt)

Hergang (playout-stdout.log, liquidsoap-stdout.log): 10:29:23 PLAYOUT-Neustart
(Operator) rendert rastatime.liq neu (Brücken-Variablen) -> geplanter
Liquidsoap-Neustart 10:29:29-10:29:34, Wiedereinstieg 'Rent I Pay' bei +143 s
korrekt.  10:30:05-10:30:07 ZWEITER Liquidsoap-Neustart (manuell, nicht vom
Playout; "LOG START 10:30:07"): 'Rent I Pay' 13 s früher aus, 2 s Stille, das
Playout erkennt den Neustart erst 10:31:29 (Prozess-Detektor, Poll ~2 min).
Dazwischen (10:30:09) landet der Queue-Ahead 'Transatlantic Love Affair' in
der frischen, leeren Queue und spielt sofort (RID 0, 8 s vor der Zeile).
10:31:29 nimmt der Detektor an, "die frische Instanz spielt nichts"
(_forget_current_after_restart, Fix vom 2026-11-02 für die stille Station)
und setzt denselben Titel als Catch-up bei +75 s erneut ein - per push,
ohne Flush, HINTER das laufende Exemplar (RID 1) -> ab 10:35:59 spielt der
Titel ein zweites Mal, die Kette läuft 4:27 hinter den Zeilen her.  Die
Heuristik "mehr Rest als der Vorgänger haben kann -> die Queue ist auf dem
Nachfolger, kein Skip" (playout_scheduler ~2690) vertraut der Queue und
synchronisiert nie auf die Uhr; jede Zeile hängt ihr Stück hinten an.
11:00:00: 'World News' (Vorshow) läuft weiter, TOH-Jingle / Dayteaser /
Intro landen dahinter in der Queue; das Webstream-Tor (uhrgesteuert) öffnet
11:01:05, der Start leert die Queue -> die drei Jingles sind weg.
Showteaser danach per play frisch -> korrekt.  Playout History zeigt
Zeilen, nicht das Gehörte.  Die 7-Minuten-Verschiebung der AutoDJ-Show hat
damit nichts zu tun.  (Telnet-Reconnect-Wiederholung war der erste
Verdacht, ist aber nicht die Ursache: send_command wiederholt nur bei
gescheitertem Senden, und Liquidsoap hat RID 1 erst 10:31:32 bekommen.)

Evaluierung 2026-11-05 (sieben Punkte, Kurzfassung):
1. Telnet-Push nicht wiederholen - NO-GO: nicht die Ursache, würde bei
   echtem Verbindungsabriss einen Titel verlieren.
2. Neustart-Erkennung + Wiedereinstieg mit Blick auf die Engine - GO-fähig:
   (a) bei jedem Telnet-Reconnect sofort `uptime` prüfen (statt 2-min-Poll);
   (b) vor dem Catch-up `scheduled.remaining`/Queue lesen: spielt die
   frische Instanz schon das erwartete Element -> übernehmen (Zeiger
   setzen), sonst Queue flushen und Catch-up pushen.  ~60-90 Zeilen,
   playout_scheduler + liquidsoap_engine, Tests mit Fake-Engine, 0,5 Tag;
   Risiko gering (nur Neustart-Pfad), Rückfall git revert.
3. Uhr-Sanity im "no skip"-Zweig - GO-fähig: passt der Engine-Rest auch
   nicht zum NACHFOLGER (Rest > Clip des Nachfolgers + Puffer + 2 s) ->
   Skip auf die Zeile und Warnung.  Hätte 10:36:07 (268 s vs 212 s) und
   11:00:00 (265 s vs 9,9 s) gegriffen.  ~30 Zeilen + 2 Tests, 2 h;
   Risiko: ein Fehl-Skip schneidet einen legitimen Titel - abgefangen,
   weil ein Nachfolger, den cross schon gezogen hat, nie mehr Rest hat als
   seinen eigenen Clip.  Rückfall git revert.
Empfehlung: 2 + 3 zusammen bauen (ein Commit), Probe im Replikat mit
manuellem Liquidsoap-Neustart während eines Titels; Punkt 1 verwerfen.

Betriebsregel bis dahin: nach einem PLAYOUT-Neustart LIQUIDSOAP nicht
zusätzlich von Hand neu starten - das Playout tut es selbst an der
Titelgrenze, wenn rastatime.liq sich geändert hat (Log "Planned Liquidsoap
restart").

## Webstream-Puffer je Stream (Evaluierung 2026-11-04, BBC-Einstieg 5 s zu früh)

### ✅ Puffer je Webstream einstellbar (cc_webstream, Playout, Liquidsoap) - GEBAUT 2026-11-05 (Go 2026-11-05 nach der 07:00-Messung, §23.88; Felder Buffer / Buffer max mit Tooltips, Standard für alle Streams; Empfehlung BBC 2/3 + Zeile 5:02; ABGENOMMEN 2026-11-05 11:00 mit 3/5: 8,6 s Verzug, Bulletin +4 s, Ausstieg 0,4 s nach der Pause)

Befund: der BBC-Slot startet den frischen input.http 10 s vor der Zeile
(WEBSTREAM_PREPARE_LEAD_SECONDS), Tor öffnet zur Zeile.  Unsere eigene
Verzögerung ist der Burst des BBC-Servers (3,6 s, sitzt im Generator
von input.http) + Clock-Brücke 5 s; dazu die Latenz der BBC selbst.  Ein
GRÖSSERER Puffer verschiebt den gehörten Inhalt weiter in die
Vergangenheit, also noch mehr Vorlauf vor der Moderation; nur ein
KLEINERER Puffer lässt die Moderation früher erscheinen.  Der präzise
Hebel ist die Einstiegszeit in der Planung (Intro 5 s länger oder 5-s-
Pad-Datei, Webstream-Zeile 5:00).
Bauplan, falls doch: Spalten `bridge_seconds`/`max_buffer_seconds` an
cc_webstream (Migration 0079), Webstream-Dialog, Schedule-Payload
(wie input_gain_db), Playout `webstream_start(uri, gain, bridge, max)`,
Liquidsoap `webstream_start` liest interaktive Variablen vor dem Bau von
input.http/buffer(); ~150 Zeilen, 6 Dateien, 0,5–1 Tag, Liquidsoap-
Neustart.  Risiko: kleinerer Puffer = weniger Reserve bei Aussetzern
(Watchdog meldet Reconnect nach ~4 s nicht-ready), Einstellung wirkt
auf Ein- UND Ausstieg gleichermaßen.
Vorbedingungen: (1) Messung unserer tatsächlichen Zusatzlatenz (Probe:
BBC direkt + eigener Stream gleichzeitig mitschneiden, Kreuzkorrelation,
~1 h); (2) Planungs-Lösung reicht nicht oder Operator will generell
weniger Latenz auf Webstreams.

Operator 2026-11-04 abends: Planungs-Lösung scheidet aus - vor und nach
dem BBC-Webstream läuft je ein 50-s-Dayteaser, ein späterer Einstieg
ließe nach dem Webstream weniger als 50 s übrig.  Tendenz Go, gewünschte
Werte Brücke 3 s (statt 5), Eingangspuffer 5 s (statt 10).  Noch kein Go.

Messung 2026-11-04 22:05-22:16 (Testprozess liquidsoap.exe mit
input.http -> buffer -> output.file, parallel Direktaufnahme der BBC
per urllib; Kreuzkorrelation auf gemeinsamer Wanduhr-Achse;
Werkzeuge C:/Temp/optd/wslat/{rec_stream,xcorr,run_probe}.py,
test_bbc.liq.tmpl, venv C:/Temp/optd/venv-probe mit numpy):
- BBC-Server (openresty, AAC 128 kbit/s, ICY): Burst beim Verbinden
  57.536 B = 3,60 s, stabil über vier Verbindungen.
- Verzug Liquidsoap-Ausgang gegenüber Server-Ausgabe der BBC:
  | Variante | self_sync | max_buffer | Brücke/max | Verzug |
  | A heute  | false     | 10         | 5/10       | 8,81 s |
  | B        | false     | 1          | 5/10       | 9,01 s |
  | D        | false     | 10         | 1/2        | 4,87 s |
  | E Wunsch | false     | 10         | 3/5        | 6,93 s |
  | C        | true      | 10         | 1/2        | 1,64 s |
- max_buffer ist KEIN Hebel: der Generator wirft bei voller Kappe nichts
  weg, er bremst nur das Lesen (A = B).  Verzug = Burst 3,6 s + Brücke
  + ~0,2 s.  Die Brücke ist der einzige Hebel bei self_sync=false.
- self_sync=true (im Bridge-Takt verbraucht der Eingang den Burst so
  schnell wie er ankommt, die Brücke wirft den Überlauf über `max`
  weg) liefert Live-Kante: Verzug ~= Brückenstand.  Neuer Pfad auf dem
  Windows-Build, nur 28 s geprobt; Crossfade-Verträglichkeit bleibt,
  weil buffer() die konsumierbare Quelle ist.
- Grundsatz: Verzug = gepufferter Ton = Reserve bei Aussetzern.  Jede
  Sekunde weniger Verzug ist eine Sekunde weniger Reserve.  Heute 8,6 s
  Reserve (Burst + Brücke); Wächter-Ereignisse (webstream_watchdog) in
  den Liquidsoap-Logs seit 2026-10-30: keine.
- Folgerung für den Slot: Einstieg heute hört 8,8 s alten Inhalt,
  Moderation ~5 s nach Einstieg, Ausstieg nach 304 s passt.  Wird der
  Verzug um D verkürzt, rückt die Moderation um D an den Einstieg und
  die Zeile darf um D kürzer werden (Ausstieg bleibt inhaltlich gleich):
  Brücke 3/5 -> D ~= 1,9 s -> Zeile 5:02, Moderation ~3 s nach Einstieg;
  Brücke 1/2 -> D ~= 3,9 s -> Zeile 5:00, Moderation ~1 s nach Einstieg;
  self_sync=true + Brücke 3/4 -> D ~= 5,4 s -> Zeile 4:59, Moderation
  am Einstieg, Reserve 3 s.
- Produktionsmessung des 07:00-Slots am 2026-11-05 vorbereitet
  (run_probe.py, Start 06:59:35, 450 s, BBC direkt + 127.0.0.1:8000/
  rastatime, Fenster 07:01:30 und 07:04:00, Ausschnitte 07:00:50-07:01:30
  als WAV zum Anhören; Bericht C:/Temp/optd/wslat/report-*.txt).

Produktionsmessung 2026-11-05 07:00-Slot (report-20261105-0700-bg.txt):
- Verzug unseres Icecast-Ausgangs gegenüber der BBC-Server-Ausgabe:
  13,78 s (07:01:30) und 13,76 s (07:04:00), Peaks scharf.  Nicht 8,8 s
  wie im Testprozess: im Betrieb zieht niemand an der Brücke, bevor das
  Tor öffnet, darum füllt sie sich in den 10 s Vorlauf bis `max` = 10 s.
  Verzug am Tor = Burst 3,6 s + min(Brücken-max, Vorlauf) ~= 13,6 s.
  Im Test hielt mksafe den Stand bei `buffer` = 5 s.  Der wirksame
  Hebel ist also Brücken-MAX (Füllstand beim Toröffnen), nicht `buffer`
  und nicht max_buffer.  Icecast-Hörerverzug jenseits des Bursts ~0.
- Gleitfenster: BBC-Inhalt ab Serverzeit 07:00:52 bis 07:05:57,5 auf
  unserem Stream (Tor 07:01:05,86 - 07:06:09,86).  BBC-Bulletin beginnt
  Serverzeit 07:01:00,8 (Lücke 07:00:59,5-07:01:00,5), endet mit Fade
  07:05:59,0-59,5, Stille bis 07:06:01,3, dann Folgeprogramm.
  => Einstieg hört 8,5 s Vorlauf (Ausklang + Lücke) vor dem Bulletin,
     Ausstieg schneidet die letzten ~3 s des Bulletins (Fade) ab.
- Folgen je Brücken-max (Verzug = 3,6 + max; Reserve = Verzug):
  | max | Verzug | Bulletin nach Tor | Zeile für Ausstieg in der Lücke |
  | 10  | 13,6 s | +8,5 s            | (heute 5:04, schneidet 3 s)     |
  | 5   |  8,6 s | +3,5 s            | 5:04 (5:02 schneidet 0,7 s Fade)|
  | 3   |  6,6 s | +1,5 s            | 5:02                            |
  | 2   |  5,6 s | +0,5 s            | 5:01                            |
  `buffer` ~1 s unter `max` halten (max == buffer erzeugt Frame-Drops
  im Betrieb).  Operator-Wunsch 3/5 -> 8,6 s; Empfehlung 2/3 -> 6,6 s
  mit Zeile 5:02.  Eine Messung, BBC-Grenzen können je Stunde um ~1 s
  schwanken.  Je-Webstream-Einstellung sinnvoll: DJ-Streams
  (cloud:3000) sollen ihre 10 s Reserve behalten.
- Hörprobe: C:/Temp/optd/wslat/probe-20261105-0700-bg-ours-entry.wav
  (07:00:50-07:01:30 Icecast-Zeit; Tor bei ~16 s, Bulletin bei 24,8 s).

### ✅ Library-Feed schneller und schlanker (UNION ALL, Teaser-Join, Cover als URL, ein Draw beim Öffnen) - GEBAUT 2026-11-06 (Go 2026-11-06 für alle drei Hebel)

Operator-Frage 2026-11-06: „Das Laden der Library dauert relativ lange. Kann
man dabei noch etwas optimieren?"

Messung vorher 2026-11-06 (Sonden C:/Temp/optd/libperf_probe.php,
libperf_sql_probe.php, Chrome auf der Maschine, 100 Zeilen je Seite):
- Ein Tabellen-Draw 0,25 s (Server 0,18 s), Seitenaufruf 1,26 s; ohne Hash
  in der URL ZWEI Feed-Abrufe (Init-Draw + hashchange-Draw).
- Nutzlast je Feed 330 KB, davon 72 % Cover-Data-URIs (66 von 100 Zeilen,
  je ~3,6 KB).  Die Cover-Spalte ist eingeblendet (nur die Überschrift wurde
  entfernt) - Korrektur des Operators, der Hebel wurde zu „Cover als URL".
- DB Standardseite: Zeilen 178 ms + Zählung 176 ms (`UNION`-Dedupe über
  25.376 Zeilen × 39 Spalten, Teaser als skalare Unterabfrage je Dateizeile).
- Die Spaltenprofile kamen in einer zweiten SYNCHRONEN Anfrage, die hinter
  dem laufenden Feed bis ~1,1 s auf einen freien php-cgi wartete (das war
  der größte Teil der 1,26 s).

Gebaut 2026-11-06 (ARCHITECTURE §23.93):
1. SQL: `UNION ALL`; Teaser als gruppierter `LEFT JOIN` (auf allen 24.962
   Dateien identisch mit der Unterabfrage, 51 Teaser, 0 Abweichungen).
   Standardseite 178 + 176 ms → 46 + 39 ms.  Suche „love" bleibt ~210 ms
   (ILIKE über alle Spalten, nicht der UNION).
2. Cover als cachebare URL `library/artwork?id=&size=&v=` (neue Action, ein
   Jahr `immutable`, 304, No-Cover-Rückfall, Session-Header `Pragma`/
   `Expires` entfernt).  Feed 339 → 92 KB; zweiter Draw: 66 Cover in 19 ms
   aus dem Cache.  `loading="lazy"` probiert und verworfen (sichtbare Cover
   luden im Scroll-Container nicht).
3. Öffnen: `history.replaceState('#tracks')` statt `location.hash` (kein
   zweiter Draw); Spaltenprofile reisen im Layout (`rtColumnProfiles`) statt
   in einer zweiten synchronen Anfrage.  Seitenaufruf 1,26 → 0,70 s, ein Feed.
Nachher gemessen 2026-11-06 19:40 im angemeldeten Chrome: load 697 ms, ein
Feed 182 ms / 92 KB, 100/100 Bilder geladen, Suche + Zurücksetzen OK.

Offen aus derselben Messung:
- Jedes Öffnen eines Playlist-Tabs zieht einen Library-Draw nach (7 Tabs ->
  7 identische Feeds in einer Sekunde) - mit 92 KB je Feed jetzt billiger,
  Ursache nicht untersucht.
- Erster Draw ohne Browser-Cache: 66 Cover-Anfragen auf einmal (h2); kalt
  kommen sie in 1-s-Stufen (siehe nächster Eintrag), warm in 1,4 s.

### ✅ mod_fcgid bedient Schübe paralleler Anfragen in 1-s-Stufen - UMGESETZT 2026-11-06 (Go 2026-11-06: FcgidMinProcessesPerClass 8, FcgidIdleTimeout 300)

Umgesetzt 2026-11-06 20:12: httpd.conf (Sicherung httpd.conf.bak-2026-11-06),
`httpd -t` OK, Dienst RASTATIME-APACHE neu gestartet, Login 200 in 0,1 s.
Prüfung: direkt nach dem Neustart wuchs der Pool je Schub (5 → 7 → 10
parallele Abrufe: 2, 3, 7 sofort), nach 100 s Leerlauf standen 6 Worker
(alt: 3 nach 60 s), je ~42 MB.  Ein Schub über den warmen Pool hinaus
wartet weiter eine Sekunde - das ist mod_fcgid-Mechanik, kein Fehler.
INSTALL_APACHE.md gleichgezogen.  Rückfall: Sicherungsdatei zurück +
Neustart.


Befund 2026-11-06 beim Library-Feed: 5 parallele `get-library-columns` →
zwei in 102 ms, drei in ~1.120 ms; 66 Cover-Anfragen kalt in Wellen
1,3 / 2,2 / 3,3 / 4,3 / 5,3 s, warm (26 php-cgi) in 1,4 s.  Mechanik:
eine Anfrage ohne freien php-cgi-Prozess schläft in mod_fcgid 1 s und
versucht es erneut; ein neuer Prozess braucht ~1 s zum Start;
`FcgidIdleTimeout 60` räumt den Pool nach einer ruhigen Minute auf das
Minimum (Default `FcgidMinProcessesPerClass 3`) zurück.  Betroffen ist
jeder Seitenaufruf mit mehreren parallelen XHR nach einer Pause
(Dashboard: Feed, Timeline-Layout, Builder-Feed, Track-Typen, Cover).

Vorschlag (httpd.conf, Block „mod_fcgid + PHP" in INSTALL_APACHE.md):
- `FcgidMinProcessesPerClass 8` - acht warme Worker bleiben stehen
  (Speicher je Prozess vor dem Go messen; der Rechner hat Reserve).
- `FcgidIdleTimeout 300` - erst nach fünf ruhigen Minuten abräumen.
- `FcgidProcessLifeTime 600` kann bleiben (begrenzt das Alter, nicht den Pool).
Eingriff: zwei Zeilen httpd.conf + `httpd -k restart` (kurze Unterbrechung
der UI, nicht des Sendebetriebs - Liquidsoap/PLAYOUT hängen nicht an
Apache).  Prüfung danach: 5 parallele Abrufe alle ~100 ms.  Risiko gering;
Rückfall: alte Werte.  Ohne Go bleibt es wie es ist - die UI funktioniert,
nur der erste Schub nach einer Pause stuft.

### ✅ Mehrfach-Löschen in der Library: 2 s je Datei durch die Wiederholungs-Prüfung, kein Busy-Hinweis - GEBAUT 2026-11-06 (Go 2026-11-06 für Punkte 1+2; Punkt 3 Blöcke mit Fortschritt DEFER; Index cc_show_instances(show_id, ends) offen)

Operator-Befund 2026-11-06: 50-60 Tracks löschen dauert Minuten, kein
Hinweis, dass im Hintergrund gelöscht wird.

Messung 2026-11-06 (legacy.log, Sonde libperf_probe.php,
repeat_query_probe.php):
- Heute 09:21-09:24: 66 Dateien in 214 s, Takt ~2 s je Datei; der
  Block 09:23:02 (52 Dateien) brauchte 101 s in EINEM POST.
- Je Datei: `RepeatFillService::neededByPendingRepeat` 1,8-2,0 s
  (Seq-Scan über 18.113 cc_show_instances mit korrelierter
  „letzte Instanz"-Unterabfrage; das `OR` auf sch.file_id/a.file_id
  verhindert den Index).  Alles andere zusammen < 30 ms (Zukunftsprüfung
  0,02 ms, DELETE mit allen FK-Kaskaden 2,7 ms, unlink 3 ms).
- Umschreibung gemessen: Datei-Filter als `EXISTS (SELECT 1 FROM
  cc_schedule sch WHERE sch.instance_id = a.id AND sch.file_id = :id)`
  -> 75 Datei-Ids verglichen (19 mit Treffer), Ergebnisse identisch,
  Mittel 1970 ms -> 33 ms (schlimmster Fall 240 ms: cc_show_instances hat
  keinen Index auf show_id; `(show_id, ends)` würde das auf ms bringen).
- Zeitlimits: FcgidIOTimeout 120 s, max_execution_time 300 s.  Ab ~60
  Dateien bekommt der Browser einen Fehler, PHP löscht weiter; ab ~150
  bricht PHP mitten im Stapel ab.  Heute war es mit 101 s knapp.
- UI: nur der Delete-Knopf ist während des POST deaktiviert; das
  DataTables-„Processing"-Overlay existiert (bProcessing), wird beim
  Löschen aber nicht gezeigt.

Vorschlag:
1. Abfrage umschreiben wie gemessen (~10 Zeilen RepeatFillService.php):
   60 Dateien in ~3 s statt 2 min; optional Index
   cc_show_instances(show_id, ends) per Migration.
2. Sichtbarer Busy-Zustand beim Löschen: Processing-Overlay der Tabelle
   + Knopftext „Deleting N tracks…", Cursor wait; bei Fehler/Timeout
   Meldung statt stillem Ende (~15 Zeilen library.js).
3. Optional (Defer, wenn 1 reicht): Löschen in Blöcken à 10 je Anfrage
   mit Fortschritt „n von N" - nimmt das 120-s-Risiko bei Hunderten
   (~40 Zeilen JS + Controller unverändert).
Risiko: Löschen ist irreversibel - Umschreibung ist semantisch gleich
(75 Ids geprüft), trotzdem erst an einer Wegwerf-Datei live prüfen;
Legacy-only, kein Neustart.  Empfehlung: Go 1+2, 3 Defer.

## CodeQL-Befunde nach dem Öffentlich-Stellen (2026-11-11)

### ✅ Echte Fälle behoben - GEBAUT 2026-11-11 (Go 2026-11-11)
Podcast-Episodendialog (Feed-HTML), Editor-Tab-Beschriftung (Tracktitel),
Cue-Editor, Passwort in der Debug-Zeile der Line-In-Aufnahme, zwei tote
`*_orig.js`-Dateien.  Details im CHANGELOG.

### ✅ MD5-Rückfall im Passwort-Check entfernen - GEBAUT 2026-11-11 (Go 2026-11-11, alle 6 Konten bcrypt)
Seit 2026-10-27 bcrypt, alte MD5-Hashes werden beim nächsten Login ersetzt
(Legacy-Adapter, User::verifyPassword, Django check_password).  Am
2026-11-11 hatten noch 5 von 10 Konten MD5 (darunter das Admin-Konto, vier
Konten ohne je eine Anmeldung).  Solange der Rückfall im Code steht, bleibt
der CodeQL-Hinweis py/weak-sensitive-data-hashing offen.
Vorbedingungen:
- Alle Konten haben bcrypt: einmal anmelden, Passwort neu setzen oder
  Konto löschen (Operator).
- Dann Rückfall in Application_Model_Password::verify und
  core/models/user.py::verify_password entfernen (MD5-Werte matchen nie
  mehr), Tests anpassen.

### ✅ Alte JavaScript-Bibliotheken ersetzen - ERLEDIGT 2026-11-11 (Go 2026-11-11: A, B, C1, D1)
serverbrowser + columnFilter gelöscht, BlockUI -> common/block.js,
Timepicker -> natives `<input type="time">` (common/time-input.js),
Flot 0.8.3 -> 4.2.6.  Die `$.browser`-Krücke bleibt: contextMenu,
FixedColumns und FixedHeader lesen sie noch.
Ursprünglicher Eintrag:
BlockUI 2.39 (2011), Flot 0.8.3, jquery.ui.timepicker,
dataTables.columnFilter, serverbrowser.  Zusammen 30 CodeQL-Hinweise
(html-constructed-from-input, unsafe-jquery-plugin, xss-through-dom,
incomplete-sanitization); heute nicht ausnutzbar, weil unser Code dort nur
eigene Texte übergibt.  Teil der langfristigen Modernisierung; je
Bibliothek einzeln und mit Live-Prüfung der betroffenen Seiten.

## Dayteaser soon/now, fester Pegel je Track Type, Record Start (Evaluierung 2026-11-13)

### ✅ Dayteaser-Typen „soon" und „now" - GEBAUT 2026-11-13 (Go 2026-11-13, §23.108)
Zwei weitere Werte für `cc_files.teaser_type` (keine Migration); Regeln in
`Block::teaserFitsSql()` gegen die nächste Episode der angekündigten
Sendung: now = Jingle endet höchstens 15 s vor ihrem Beginn (feste
Outro-Position zählt als Sendungsende), soon = weniger als 15 min oder
genau eine Sendung dazwischen und höchstens 60 min, today nicht mehr in
beiden Fällen.  Beide Grenzen unter Settings → General → Automation.
Probe `C:/Temp/optd/teaser_soon_now_probe.php` (91 Prüfungen, 0
Abweichungen).  Offen: Apache-Neustart für die Übersetzungen (Operator),
„soon"- / „now"-Jingles produzieren und verknüpfen, erste befüllte
Episode ansehen.

### ✅ Fester Pegel je Track Type statt Lautheits-Messung - GEBAUT 2026-11-13 (Go 2026-11-13, §23.110)
Ziel (Operator): die gesprochenen Hinweis-Spots sind Sprache über einem immer
gleichen Soundbett; die Messung je Datei regelte nach der Sprache, das
Bett klang von Spot zu Spot verschieden laut.  Gebaut: je Track Type
„Analyze loudness" (Standard an) und „Fixed Gain (dB)" (-30..30).  Ohne
Haken: kein ReplayGain / R128 beim Import, Playout nimmt den festen
Pegel statt der gemessenen Anpassung (auch für früher gemessene Titel),
„Measure missing files" und der Zähler lassen den Typ aus.  Migration
0083; Leser über `to_jsonb(cc_track_types)`, Reihenfolge von Code,
Migration und Neustarts ist frei.
Offen:
- Migration 0083 (Operator, frisches Backup, außerhalb von
  Sendungsgrenzen), Neustart ANALYZER, API, PLAYOUT; Apache für die
  Übersetzungen.
- Editor im Browser prüfen (Felder erscheinen erst nach der Migration).
- Einmal einpegeln: festen Wert für die Spots aus der 24/7-Aufnahme
  bestimmen (Bett auf gleichem Pegel), ersten Spot auf Sendung prüfen.

### ✅ „Record Start": Versatz für Record per Show - GEBAUT 2026-11-13 (Go 2026-11-13, §23.109)
Ein Wert unter Settings → Local Machine → Show Recording („Record Start
(s)", -60..60, positiv = später): Start UND Ende der Sendungsaufnahme
verschieben sich um denselben Wert, gedacht für den Verzug des Line
Input.  Länge bleibt gleich, zwei Aufzeichnungen hintereinander
übergeben im selben Moment, Dateiname behält die Sendungszeit.
API-Feld `record_start_offset`, Playout verschiebt beide Ereignisse;
das Ende einer offenen Aufnahme übersteht jetzt eine
Sendeplan-Aktualisierung nach dem Sendungsende, Start / Ende zweier
Aufnahmen im selben Moment sind entkoppelt.
Offen:
- Neustart API, dann PLAYOUT (Operator); Apache für die Übersetzungen.
- Line-Input-Verzug einmal messen (24/7-Aufnahme gegen Sendungsbeginn)
  und den Wert setzen.
- Erste aufgezeichnete Line-Input-Sendung prüfen (Anfang und Ende der
  Datei).

## Sendungsaufzeichnungen an die Sendungsmachenden weitergeben (Evaluierung 2026-11-14)

### ✅ Aufzeichnungen auf das Netzlaufwerk der Sendungsmachenden kopieren - GEBAUT 2026-11-14 (Go 2026-11-14, §23.114)
Feld „Copy finished recordings to" unter Settings → Local Machine → Show
Recording (Netzwerkpfad, leer = aus) mit Statuszeile; Windows-Aufgabe
RASTATIME-RecordingCopy alle 2 min unter einem Konto mit Schreibrecht.
Jede fertige Aufnahme genau einmal, alle in einen Ordner, Dateiname
unverändert, zuerst als `.part`, nur ab dem Setzen des Ordners; am Ziel
wird nie gelöscht oder überschrieben (kein /MIR - dort liegen fremde
Dateien).
Offen:
- Aufgabe registrieren (Operator, erhöhte PowerShell, Kennwort):
  `infra/scripts/register-recording-copy.ps1 -User <Konto>`.
- Ordner im Feld eintragen; erste Kopie auf das Netzlaufwerk prüfen
  (Schreibrecht des Kontos dort ist ungetestet).
- Apache-Neustart für die Übersetzungen.
- 💡 Idee: Preflight-Warnung, wenn die Aufgabe länger als 10 min nicht
  gelaufen ist oder das Ziel nicht erreicht (heute nur die Statuszeile).

### 🟡 Download-Link per E-Mail nach Sendungsende + Kalender-Eintrag „Download Recording" - DEFER (evaluiert 2026-11-14; Operator wählt vorerst den Spiegel)
Frage des Operators: Aufzeichnungen gleich nach Sendungsende bereitstellen -
Robocopy-Spiegel des Aufnahmeordners, eigene Integration oder My Podcast
mit einer Woche Laufzeit?
Ist-Stand: die Kopie liegt Sekunden nach Sendungsende in der Library
(Track Type Recordings, mit der Episode verknüpft; letzte 7 Tage 15 von
15) und lässt sich von jedem angemeldeten Konto über Tracks → Download
laden.  Es gibt aber nur 6 Konten, und keine der 18 aufgezeichneten
Sendungen der nächsten 14 Tage hat einen Host zugewiesen.  Das Manual
(RECORD_PER_SHOW 4, „View Recorded File") beschreibt einen Dialog, den
es nicht mehr gibt.
Varianten:
- A Robocopy-Spiegel: kein Produktcode, aber alle sehen alles, kein
  Ablauf, laufende Aufnahmen werden halb kopiert (kein Minuten-Filter),
  Pflege außerhalb von RASTATIME.  Nur als Übergang.
- B My Podcast automatisch, eine Woche: technisch klein (Published until
  existiert), aber EIN Sender-Feed - jede Rohaufnahme wäre öffentlich
  (Musikrechte, ungeprüfte Inhalte, Feed der Hörer geflutet) oder, privat
  gestellt, mit einem gemeinsamen Schlüssel für alle.  No-Go als
  Übergabeweg.
- C Empfehlung: nach dem Import eine E-Mail mit persönlichem,
  signiertem Download-Link (ohne Anmeldung, N Tage gültig) an die
  Adressen der Sendung; SMTP aus den Alarmen ist vorhanden.
- D dazu: Kalender-Eintrag „Download Recording" an der beendeten Episode
  für Hosts der Sendung, PM und Admin; Manual-Abschnitt richtigstellen.
Vorbedingungen / offene Entscheidungen:
- Woher kommen die Adressen: zugewiesene Hosts (Konten) oder ein neues
  Feld je Sendung (Migration)?
- Gültigkeit des Links (Vorschlag 7 Tage) und ob die Library-Kopie
  danach bleibt (heute kein Ablauf, ~5 GB in vier Wochen).
- Gibt es schon eine Ablage (NAS / Cloud), die alle nutzen?  Dann wäre A
  als Übergang vertretbar.
Aufwand C+D ~1,5-2 Tage, ~10 Dateien, Manual x4; Risiko niedrig bis
mittel (neuer öffentlicher Endpunkt: nur signierte, befristete Links auf
Dateien des Typs Recordings).

## 🟢 Line-In-Sendungsstart: 3 s Rückfallstille und „Back on air soon“ im Stream-Titel (Befund 2026-11-16) - GEBAUT 2026-11-16 (Go A 5 s fest + B mit Probe, §23.118); LIVE seit 2026-11-16 11:52, A abgenommen 12:01 (BBC), B offen bis zum nächsten Line-In-Start

Gefunden bei der Logo-Analyse (Stream-Kette) im Titelverlauf des öffentlichen AzuraCast-Relays: um 08:15
(Start einer Line-In-Sendung) steht dort ein eigener Eintrag „ - Back on air soon“ (leerer Interpret).
Liquidsoap-Log: 08:14:56 letzter Titel der Vorsendung zu Ende (`rt_cross`), 08:14:59
`Switch to silence_fallback`, 08:15:02 öffnet ffmpeg `http://127.0.0.1:8000/linein-capture` (MP3 48 kHz),
danach `Switch to stereo.3` / `amplify.1` -> etwa 3 s Rückfallstille an der Sendungsgrenze, in denen das
Off-Air-Paket den Off-Air-Text als ICY-Titel hinausschickt; Hörer-Displays und AzuraCast zeigen ihn kurz.
Zu klären: (1) woher die 3 s kommen (Öffnen des Line-In-Eingangs erst an der Grenze vs. Vorlauf wie beim
Webstream-Queue-Ahead; Abgleich mit der Startlücken-Messung 2026-09-04), (2) ob eine geplante, kurze Lücke
an einer Sendungsgrenze überhaupt den Off-Air-Text senden soll (z. B. erst nach N s oder den Titel stehen
lassen).  Nicht nur beim Line-In: 15./16.11. 17x `Switch to silence_fallback`, meist hh:01:05 = Ende
„Intro BBC News“ -> ~1 s bis der BBC-Webstream übernimmt (16.11. 10:01:05 -> 10:01:06); öffentliche
Titellisten (onlineradiobox.com) zeigen „Back On Air soon“ entsprechend oft.  Vorbedingungen: Operator-Zeitfenster; Messung über mehrere Line-In-Starts (Liquidsoap-Log +
`C:/Temp/optd/icy_watch.py` über den Übergang); Evaluierung mit Risiko-Punkt vor jedem Code.
**Analyse 2026-11-16 (Evaluierung vorgelegt, Go ausstehend):** zwei Ursachen.  (1) Off-Air-Text: der
`scheduled`-Fallback setzt die Off-Air-Marke SOFORT bei jedem Fall in `silence_fallback` (`scheduled_offair`);
nur `bus_arm_scheduled` prüft seit 2026-11-02 0,5 s später nach.  BBC 10:01: PLAYOUT öffnet das Webstream-Tor
genau am Intro-Ende („0.93 s of audio left - the gate opens in 0.93 s“, Tor 10:01:05,986), die Queue lief ein paar
ms vorher leer -> Marke, ICY-Titel und Live Text „Back on air soon“ für ~140 ms (Live Text 10:01:05,978 -> 10:01:06,118).
(2) Line-In-Startlücke: PLAYOUT wärmt 15 s vorher vor (08:14:45 `linein_start_http`, Feeder streamt 08:14:45,8),
Liquidsoap öffnet den Decoder aber erst 1-2 s NACH dem Tor (08:15:00,085 -> 08:15:02; ebenso 13.-16.11. bei allen
sieben Starts): das frische `input.http` im `source.dynamic` wird offenbar erst gezogen, wenn der Switch das Tor
öffnet - der Webstream hat dafür die `buffer()`-Brücke mit eigener Uhr, der Line-In nicht.  Dazu kam um 08:15 ~1 s
Unterfüllung der Vorsendung (Lücken < 5 s füllt der Puffer-Track bewusst nicht).
**Gebaut 2026-11-16 (`c0a899d1`, §23.118):** A `offair_after()` (5 s, Queue leer + Bus auf scheduled, Titel
bricht ab), B `output.dummy(id="linein_http_warm")` auf dem Line-In-Arm.  Replik-Proben bestanden
(`C:/Temp/optd/offair_delay_probe/`, `C:/Temp/optd/linein_warm_probe/`).  Abnahme nach PLAYOUT-Neustart + nächstem
Liquidsoap-Neustart: nächste Line-In-Starts (Decoder-Zeit = Vorwärmzeit, kein `Switch to silence_fallback` am Start)
und BBC-Stunden (kein „Back on air soon“ im Live Text).  Mitbeobachten: heute endet JEDER Line-In mit
„did not stop within 5 s (status stopping)“ (15.11. 00:00/17:00/19:00, 16.11. 10:00; harmlos, kein 404-Pollen) - die
Replik zeigt das nicht; prüfen, ob es mit dem Dummy-Ausgang verschwindet.  Randfall laut Probe: ein verworfener
Vorwärm-Eingang (nie auf Sendung) hinterlässt denselben „stopping“-Zombie, ein Start in diesen 5 s wartet.
**Live 2026-11-16 11:52:** der PLAYOUT-Neustart (Operator) hat Liquidsoap wegen des geänderten Skripts SOFORT
mitgestartet („Planned Liquidsoap restart (quiet moment: rastatime.liq changed at the playout start)“, nssm exit 1
abgefangen) - ~12 s Unterbrechung 11:52:13-11:52:26 statt ~1 s (meine Ansage „lädt erst nachts“ war falsch).
**A abgenommen 12:01 (BBC):** Tor 12:01:05,988, `Switch to amplify` vor dem Fall der Queue in `silence_fallback`
(12:01:06, unter dem Webstream, Marke unterdrückt); Live Text blieb beim Label „Sendername - BBC News (Live)“, kein
„Back on air soon“, öffentlicher Titelverlauf ebenfalls ohne (nur 11:52:28 beim Neustart selbst, gewollt).

## 💡 Senderverzeichnisse nach dem Wechsel auf RASTATIME: Logo fehlt auf manchen Geräten (Analyse 2026-11-16) - Operator-Aufgabe, kein Code

Berichte: Teufel-Radio, VW-Autoradio, TechniSat DigitRadio 371 IR zeigen das Senderlogo nicht mehr.  Befund: der
Stream trägt kein Logo, weder früher (LibreTime) noch jetzt; Hörer-Adresse (eigene Subdomain -> AzuraCast
des Anbieters), Kopfzeilen (aus dem AzuraCast-Profil) und Titelmuster sind unverändert.  Das Logo kommt aus den Verzeichnissen
der Geräte.  Stand 2026-11-16: TuneIn -> öffentliche Hörer-Adresse, Logo da (Bitrate dort noch 256);
radio.net -> öffentliche Hörer-Adresse, Logo da; radio-browser.info: zwei Einträge - die öffentliche Hörer-Adresse
OHNE Logo (favicon leer, 192 kbit/s) und die alte LibreTime-Instanz (`:8443/main?.mp3`) MIT Logo.
Teufel nutzt airable (früher Frontier Nuvola, dazu TuneIn), TechniSat vermutlich airable, VW seit Ende 2022 Audials
statt radio.de; airable und Audials ohne öffentliche Suche.  Der alte LibreTime läuft weiter (eigener Sendeplan,
6 Hörer / Spitze 35 auf :8000/main).  Website: `/favicon.ico` 404, nur kleines PNG-Symbol, kein apple-touch-icon /
og:image.  Bitrate des AzuraCast-Mounts am 2026-11-16 vom Operator auf 320 kbit/s gesetzt.
Offen (Operator): Einträge bei radio-browser, airable und Audials auf die öffentliche Hörer-Adresse + Logo bringen; vor dem
Stilllegen des alten LibreTime den Anbieter bitten, die alten Adressen (:8443/main, :8000/main) eine Zeit lang auf den
neuen Stream umzuleiten, sonst verstummen Geräte mit alten Einträgen.

## 🟡 Line-In: Zombie nach verworfenem Vorwärmen / am Sendungsende (Analyse 2026-11-16) - Defer (Operator 2026-11-16)

`input.http` stoppt zweistufig (Liquidsoap 2.4.6 `ffmpeg_io.ml`): `disconnect` schließt die Verbindung und setzt
„stopping“, erst ein weiterer Lauf der internen Connect-Aufgabe (Duppy) setzt „stopped“.  Ein Zombie hat also keine
Verbindung mehr, pollt nicht und belegt nur ein kleines Objekt bis zum nächsten Liquidsoap-Neustart.  Produktion:
jedes Line-In-Ende hinterlässt einen (15.11. 00:00/17:00/19:00, 16.11. 10:00), Speicherkurve normal (17-18 MB/h).
Verworfenes Vorwärmen: seit 2026-11-10 kein einziges Mal (`Undoing pre-warm` 0).  Sichtbar nur, wenn innerhalb der
5 s Auslaufzeit ein neuer Line-In startet (er wartet).  Möglicher Bau: eigener Auslauf-Platz, damit ein neuer Start
nicht wartet (~30-40 Zeilen, Probe, Risiko mittel: Stop-/Auslauf-Logik mit Vorgeschichte 2026-11-01 / 2026-11-12).
Vorbedingungen: Beobachtung Line-In-Start 2026-11-17 08:15 und -Ende 10:00 mit dem Dummy-Ausgang (§23.118) -
verschwinden die Zombies am Sendungsende, wird das hier voraussichtlich No-Go; sonst Evaluierung neu.

## 🟢 Sendungs-DJ darf sich 5 Minuten vor Sendungsbeginn verbinden (Operator-Idee 2026-11-16) - GEBAUT 2026-11-16 (Go: 5 min fest + Anzeige „wartet bis …“, §23.119); LIVE seit 2026-11-16 13:17 (PLAYOUT-Neustart 13:16 durch den Operator, Liquidsoap mit neuem Skript; Apache 13:54), Abnahme mit Schultest offen

Anlass: Test der DJ-Funktion aus einer Schule 2026-11-16 (Sendung um 10:03 bewusst getauscht).  Der Encoder versuchte
es ab 10:00:52 alle ~2 s (157x „not-host“, nicht gezählt), Annahme 10:07:00 mit Sendungsbeginn, auf Sendung erst
10:07:05 (Harbor-Puffer 5 s), Abbruch 10:07:28 (5 s keine Daten, Seite der Schule).  Idee: Hosts der NÄCHSTEN Sendung
dürfen sich bis 5 min vorher verbinden, bleiben bis zum Beginn vom Sender und sind dann pünktlich (Puffer schon voll).
Befunde für die Bauart: (1) Liquidsoap ruft die Harbor-Anmeldung VOR der Belegt-Prüfung des Mounts auf
(`harbor.ml handle_source_request`: Auth, dann `relay` -> `Mount_taken`) - eine Wartezeit darf deshalb erst im
`on_connect` greifen, sonst nähme ein abgewiesener Früher den laufenden DJ vom Sender.  (2) `input.harbor` ist eine
aktive Quelle und liest auch ungezogen weiter (`output` je Takt) - kein Dummy-Ausgang nötig.  (3) PLAYOUT behandelt
jeden verbundenen Sendungs-DJ als „auf Sendung“ (`_dj_on_air`: Exakt-Zeit-, Vorwärm- und Titelende-Halte entfallen;
Kick bei entfernter Zeile) - ein wartender DJ darf das erst ab Sendungsbeginn auslösen.  Grenze: solange der DJ der
laufenden Sendung verbunden ist, kann sich niemand früh verbinden (ein Mount, eine Quelle).
**Gebaut 2026-11-16:** Legacy `showLoginMatches` + `Show::getShowStartingWithin(300)` + Header
`X-Rastatime-Hold-Until` (nur bei `early=1` von PLAYOUT); PLAYOUT `ok <unix>`, SourceSwitcher-Halt (SCHEDULED bis
zum Beginn, Timer, kein Resume beim Trennen), `from=` im Source-Event, `show_hold_until` in `/source-state`,
Reconciler `var.get show_dj_from`; Liquidsoap `show_dj_hold_pending` (Auth) -> `show_dj_from` (on_connect), Arm
`time() >= show_dj_from()`; Kopfbereich „wartet bis 10:07“ statt „Show Source“.  Proben: Legacy 17/17
(`C:/Temp/optd/early_dj_auth_probe.php`), Replik `C:/Temp/optd/early_show_probe/` (früh pünktlich, belegter Mount
lässt den laufenden DJ, Trennen setzt zurück), Playout 942 grün.  Abnahme: geplanter Schultest 3-5 min vor einer
Sendung (Encoder „verbunden“, Kopfbereich „wartet bis“, auf Sendung exakt zum Beginn).

## 🟢 Show-Typ je Sendung, Programme Minutes zählt Wiederholungen über den Typ (Operator-Wunsch 2026-11-16) - LIVE 2026-11-16 (§23.120, `a4b92aa3`)

Anlass: Programme Minutes zählte Wiederholungen über „Repeat of another show“ (Inhaltskopie).  Im Genre-Feld
standen bisher Sendungstypen (Musik 116, Music 61, News 54, Aufzeichnung 53, Live 25, Wiederholung 25,
Partnershow 22; 497 leer).  Entscheidungen 2026-11-16: Liste zuerst auf der Track-Types-Seite („Track/Show Types“),
am Nachmittag auf Wunsch getrennt: eigener Menüpunkt „Show Types“ unter Track Types; Startliste Musik, Live, Aufzeichnung, Wiederholung (zählt als Wiederholung), News,
Partnershow; Music+Musik -> Musik; Wiederholung nur über den Haken; Genre nach der Übernahme leeren.
Gebaut: Migration 0088, `Application_Model_Showtype`, Settings-Bereich, Dropdown im Sendungsformular, Bericht
(Wiederholung über Typ, Gruppierung Show type), Import/Export `show_type`, `manage.py transfer_genre_to_show_type`.
Vergleich 2026 alt/neu identisch.  Live 2026-11-16: Migration 0088 + Apache-Neustart 13:54 (Operator); Typen
umbenannt, 358 Sendungen übertragen, Genre geleert (Sicherung `C:/Temp/optd/show_genre_backup_2026-11-16.json`,
Tag `live-2026-11-16d`); Programme Minutes 2026 danach 7.407 / 1.766 Minuten (unverändert).  Arbeitsliste für die
echten Genres: 121 Sendungsnamen (236 Datensätze) mit Episoden seit 1.11., `C:/Temp/optd/genre_worklist_2026-11-16.csv`.  Nächster Schritt: echte Genres je
Sendung vorschlagen (Operator prüft, dann Sammel-Eintrag).
Operator 2026-11-16: ja - People Involved und CBA-Archiv (Legacy + Worker) zählen Wiederholungen jetzt auch über den
Show-Typ (§23.120 Nachtrag); vor 0088 bleibt beim Archiv die alte Regel.  Worker-Neustart nötig.
Genre-Vorschläge 2026-11-16 in `C:/Temp/optd/genre_worklist_2026-11-16.csv` (116 Sendungen, 9 offen) - wartet auf
Durchsicht des Operators, dann Sammel-Eintrag.

## 🟡 Echte Genres je Sendung (Vorschläge 2026-11-16) - Defer (Operator 2026-11-16: liegen lassen)

Nach der Übertragung der Show-Typen (§23.120) hat keine Sendung mehr ein Genre.  Vorschläge für die 116 Sendungen mit
Episoden seit 1.11. liegen in `C:/Temp/optd/genre_worklist_2026-11-16.csv` (Vorschlag, Sicherheit 69 hoch / 29 mittel /
9 niedrig / 9 offen, Begründung, vorbefüllte Spalte „Genre (bestätigt)“, show_ids; Wiederholungen wie ihr Original;
Begriffe Pop, Rock, Indie, Elektronik, R&B, Weltmusik, Jazz, Klassik, Country, Reggae, Folk, Swing, Lounge, K-Pop, Mix,
Musikmagazin, Magazin, Talk, Nachrichten, Kultur, Literatur, Gesellschaft, Politik, Umwelt, Wissen & Bildung,
Jugend / Schulradio, Sport, Spiritualität).  Generator im Scratchpad der Sitzung (genre_suggest.py).
Vorbedingungen: Durchsicht des Operators (offene und unsichere zuerst), dann Sammel-Eintrag in cc_show.genre je show_ids
mit Sicherung.

## ✅ Sendungs-DJ am Sendungsende automatisch trennen (Beobachtung 2026-11-16) - ERLEDIGT 2026-11-18 durch §23.121 (die Show Source endet mit der Sendung) (Operator 2026-11-21)

Liquidsoap prüft die Anmeldung nur beim Verbinden; ein Sendungs-DJ bleibt verbunden und auf Sendung, bis er selbst trennt
(Kick nur über die Oberfläche oder wenn die Episode gelöscht wird, `kick_dj_source`).  Der Sendungs-DJ-Arm steht im Bus
über Webstream, Line-In und Sendeplan - streamt eine Schule über das Sendungsende hinaus, überdeckt sie z. B. BBC News.
Idee: am Ende der Episode, deren Host verbunden ist, den Show-Harbor trennen (mit kurzer Nachlaufzeit) bzw. das Tor
`show_dj_from` schließen.  Vorbedingung: Operator-Wunsch, Evaluierung mit Risiko-Punkt.

**Abnahme frühe DJ-Anmeldung + Line-In, geplant 2026-11-17:** 08:15 Line-In-Start (Live-Sendung bis 09:45; Decoder-Zeit
= Vorwärmzeit, kein `Switch to silence_fallback` am Start), 09:45 Line-In-Ende (Zombie-Meldung ja/nein) und Schul-DJ
(Schulsendung 09:45-10:00): im Log `accepted early - waits off air until`, `source-event: show DJ waits off air`,
Liquidsoap `Switch to show_dj` genau 09:45:00.  Vorbedingung: die Sendung hatte am 2026-11-16 KEINEN Host und kein eigenes
Live-Login - ohne Host-Eintrag wird der Schul-Encoder die ganze Sendung über abgewiesen.  Host eingetragen 2026-11-16 (Operator).
Erster Test des frühen Logins 2026-11-16 17:10 (Testkonto, 5 min vor einer Musiksendung): Warten und „wartet bis“ OK,
aber die ON-AIR-Lampe flackerte - der wartende DJ ersetzte im Legacy den laufenden Titel durch „‹Sendung› - Live stream“.
Behoben 2026-11-17 (`_getSource()` zählt die Show-Quelle erst auf Sendung, §23.119 Nachtrag).  Zusätzlich beim Schul-DJ
ab 09:40 prüfen: Lampe leuchtet durchgehend, Kopf und Now-Playing-Widget zeigen bis 09:45 den Line-In-Titel.


## Titel endet vor seinem Cue-Out - 41 s Stille (Befund 2026-11-18 00:58)

### 💡 Beschädigte Dateien erkennen und früh endende Titel auffangen - Import-Prüfung und Bestands-Scan GEBAUT 2026-11-21 (§23.123, §23.127); offen nur der Playout-Teil (früh endender Titel startet den nächsten sofort) - IDEA, kein Go (Befund 2026-11-18, zweiter Fall 2026-11-21)
✅ **Bestands-Scan GEBAUT 2026-11-21 (Go: nur Bericht, §23.127, `rastatime-api scan_damaged_files`).**  Erster Lauf 2026-11-21 (99 min, 25.336 Dateien): 38 abgeschnittene MP3s (4,6 s bis 4,6 min fehlend), keine nicht dekodierbare oder fehlende Datei; der Operator löschte sie am 2026-11-22 (eine lief gerade und folgte danach).  **Evaluierung 2026-11-21:** ein lesendes Werkzeug prüft jede Datei der Bibliothek (25.336 Dateien, 1.962 h; 24.683 MP3, 646 M4A, 7 andere) mit derselben Längenprüfung wie der Import (dekodierte gegen gespeicherte Länge, Toleranz 2 s und 1 %) und schreibt einen Bericht (CSV mit Id, Titel, Pfad, Längen, Fehler) - nichts wird geändert; die Entscheidung je Datei (Disabled, ersetzen, löschen) bleibt beim Operator.  Laufzeit nach der Stichprobe (400 Dateien in 113 s) etwa 2 h, ein Kern, niedrige Priorität, unterbrechbar und fortsetzbar; in einem ruhigen Fenster.  Aufwand ~½ Tag.
**Zweiter Fall 2026-11-21 00:08:33-00:11:51 (198 s Stille, Dead-Air-Alarm 00:09:03):** eine MP3
(192 kbit/s, Länge laut Header 293,4 s) ist abgeschnitten - 2,2 MB statt der nötigen ~7 MB,
dekodierbar 87,9 s, danach „Header missing".  Die übrigen sechs Titel desselben Albums dekodieren
vollständig.  Die Stille war diesmal 198 s lang, weil der nächste Titel erst zu seiner Zeile
(berechnet aus der Header-Länge) kam.  Damit betrifft es nicht nur M4A: der Bestands-Scan müsste
alle Formate dekodieren; ein schneller Vorfilter für MP3 ist Dateigröße gegen Bitrate × Länge.

Eine Musikdatei (M4A, importiert 2026-10-09, zum ersten Mal geplant) hat
laut Container 218,5 s, dekodierbar sind aber nur 165,7 s - ab dort ist
jeder AAC-Frame ungültig.  Liquidsoap meldete „End of track reached at
165.72 before cue-out point at 218.50", die Queue war leer, 40,8 s
digitale Stille bis zum planmäßigen Start des nächsten Titels
(Dead-Air-Alarm nach 30 s).  Der Import bemerkt so etwas nicht: Länge
und Cue-Punkte kommen aus dem Container (ffprobe); die Abspielprobe
(`analyze_playability`) dekodiert zwar die ganze Datei, wertet aber nur
den Exit-Code aus - Dekoderfehler wie „Header missing" gelten als
Warnung, die dekodierte Länge wird nicht verglichen (Korrektur
2026-11-21: vorher stand hier „prüft nur, ob die Datei startet").  Die übrigen Zeilen „before cue-out point" im Log
liegen bei 0,02-0,05 s (Rundung).
Mögliche Schritte (keiner beauftragt):
- Bestand prüfen: jede Datei einmal ganz dekodieren und dekodierbare
  gegen angegebene Länge vergleichen (25.050 Dateien, ~1.870 h Audio,
  etwa 2 h Rechenzeit; die 651 M4A in ~3 min) - lesend, als Bericht.
- Import: dieselbe Prüfung im Analyzer; zu kurze Dateien abweisen oder
  Länge und Cue-Out auf das Dekodierbare setzen.
  ✅ **GEBAUT 2026-11-21 (Go: ablehnen, §23.123; wirksam nach Analyzer-Neustart).**
  **Evaluierung 2026-11-21:**
  die Abspielprobe liefert die dekodierte Länge ohne zweiten Durchlauf
  (`-progress`); fehlen mehr als 2 s und mehr als 1 % der angegebenen
  Länge, wird der Import abgelehnt (Grund in der Failed-Liste, Original
  bleibt) - Variante b: importieren mit gekürzter Länge/Cue-Out und
  Disabled.  Timeout (heute fest 120 s, danach ungeprüft durchgelassen)
  an die Länge koppeln.  Nur Analyzer, etwa 6-8 Dateien, keine
  Migration, ~1 Tag.  Stichprobe 400 Bibliotheksdateien: keine mehr als
  0,5 s kürzer als angegeben (147 mit geschätzter Länge weichen nur nach
  oben ab, bis 0,66 s); 37 erzeugen Dekoder-Meldungen und dekodieren
  trotzdem vollständig - der Exit-Code allein trennt harmlos und kaputt
  nicht, der Längenvergleich schon.  Beide bekannten Fälle wären beim
  Import abgewiesen worden.
- Playout: endet ein Titel deutlich vor seinem Cue-Out, den nächsten
  Titel sofort starten statt bis zu seiner Zeile zu warten.
Vorbedingungen: Go des Operators je Schritt; der Scan in einem ruhigen
Fenster (eine CPU ausgelastet).

## Show Source läuft über das Sendungsende - Beginn der Folgesendung fehlt (Befund 2026-11-17 10:00)

### ✅ Show Source am Sendungsende von RASTATIME aus beenden - GEBAUT 2026-11-18 (Go 2026-11-18, §23.121)
Befund 2026-11-17 10:00: eine DJ-Sendung über die Show Source lief
sauber, blieb aber 6,2 s über die Sendungsgrenze auf Sendung (5 s
Harbor-Puffer + 5 s Timeout); der Stundenjingle der Folgesendung stieg
bei Sekunde 6 von 10 ein.  Ursache: `switch_off` / `kick_out` wurden
erzeugt, aber nie behandelt.
Gebaut: die Anmeldeprüfung nennt das Sendungsende (Kette über direkt
folgende Sendungen mit demselben Login), Liquidsoap schließt den
Show-Arm zu diesem Zeitpunkt, PLAYOUT wechselt 0,5 s vorher ohne Resume
auf den Sendeplan und trennt 1,5 s danach; ein verschobenes Ende wandert
mit; Master Source unberührt.  Nachbildung: Schließen 0,02-0,08 s nach
dem Ende.  Dabei behoben: Gates wurden beim Trennen zurückgesetzt und
ließen den gepufferten Rest auf Sendung.
Erste Abnahme 2026-11-18 10:00 NICHT bestanden: Abschalten und Trennen
des DJs waren sekundengenau, aber statt der ersten Elemente der
Folgesendung lief 66 s lang der Musiktitel weiter, der beim Einstieg des
DJs auf Sendung war.  Ursache: unter einem DJ steht die Warteschlange
(der Bus zieht den Sendeplan-Arm nicht), der Titel blieb samt 3 s
Crossfade-Vorlauf stehen und lief beim Schließen des Show-Arms weiter;
die Folgeelemente wurden ohne Skip dahinter eingereiht.
Nachgebessert 2026-11-18 (§23.121 Nachtrag): eine halbe Sekunde vor dem
Ende ersetzt PLAYOUT die pausierte Warteschlange - durch die erste Datei
der Folgesendung (startet im Frame, in dem der Show-Arm schließt) oder,
ohne Datei am Sendungsende, durch 10 s Stille, die der nächste
Dateistart ersetzt.  Das Resume nach selbst trennendem DJ schneidet den
pausierten Rest ebenfalls.  Nachbildung mit echter Queue-/Crossfade-
Kette und echtem Engine-Code: alle Fälle sauber (alter Titel höchstens
50 ms).
PLAYOUT-Neustart 2026-11-18 11:06 (Liquidsoap lief durch).
Zweite Abnahme 2026-11-18 12:00 gemessen bestanden: Test-DJ mitten im
Titel eingestiegen und über das Ende verbunden geblieben; Ersetzen
11:59:59,8, erstes Element der Folgesendung ab 12:00:00,1 im
24/7-Mitschnitt (Hüllkurve deckt sich mit der Datei), DJ blendet
darunter aus, Trennen 12:00:01,5, erneutes Login abgewiesen, die
Folgeelemente auf ihren Zeilen.  Höreindruck des Operators 2026-11-18:
gut - abgenommen.
Noch nicht live gesehen: der Platzhalter-Weg (Sendungsende ohne Datei
am Beginn der Folgesendung) - nur in der Nachbildung geprüft.
Offen:
- 💡 Idee: erlaubter Überhang in Sekunden (global oder je Sendung).

### ✅ DJ trennt selbst und es gibt nichts fortzusetzen - der pausierte Titel kommt zurück (Befund 2026-11-18) - ERLEDIGT durch „Sendeplan läuft unter dem DJ weiter" Stufe 1 (§23.122; gilt, solange der Probeschalter an ist) (Operator 2026-11-21)
Beim Nachbessern des Show-Source-Endes gefunden, nicht gebaut: Trennt
ein DJ (Show oder Master) von sich aus, während nichts fortzusetzen ist
(die Zeile, in der er einstieg, ist unter ihm zu Ende gegangen, oder ein
Webstream / Line-In ist die laufende Zeile), bleibt der Titel vom
Einstieg in der Warteschlange stehen.  Sobald der Sendeplan-Arm wieder
gezogen wird, läuft er weiter - hörbar in einer Lücke bzw. nach dem
Live-Element, und der nächste Dateistart reiht sich ohne Skip dahinter
ein.  Bisher nicht aufgefallen (selten: der DJ muss mitten in einem
Titel einsteigen und in einer Lücke oder unter einem Live-Element
gehen).
Abhilfe mit dem vorhandenen Baustein: in `_resume_scheduled_locked` in
den Zweigen ohne Datei denselben stillen Platzhalter einsetzen wie am
Sendungsende (`replace_paused` + `_paused_leftover`).  Aufwand klein
(ca. 20 Zeilen + Tests), Risiko: der Weg läuft bei jedem DJ-Ende.
Vorbedingung: zweite Abnahme des Show-Source-Endes bestanden (erfüllt
2026-11-18).  Entfällt, wenn "Sendeplan läuft unter dem DJ weiter"
(Stufe 1) gebaut wird - dann steht kein Titel mehr in der
Warteschlange.

### 🟢 Sendeplan läuft unter dem DJ weiter - Stufe 1 GEBAUT 2026-11-19 (Go 2026-11-19, §23.122); eingeschaltet 2026-11-19 11:58; ABGENOMMEN 2026-11-19 (Sendungsende 14:15, Rückgabe mitten in der Sendung 14:38); Probezeit bestanden (Auswertung 2026-11-29), seit 2026-11-30 Standard (Go des Operators; Variable nur noch Notschalter `=0`); Stufe 2 und 3 🟡 DEFER (Operator 2026-11-21)
Grundsätzlichere Variante: die Sendeplan-Kette auch unter einem DJ
ziehen (stummer zweiter Abnehmer in Liquidsoap), sodass Titel,
Vorab-Einreihen und Übergänge unhörbar im Takt der Zeilen
weiterlaufen.  Dann gäbe es nichts Pausiertes mehr, die Rückgabe an den
Sendeplan wäre an jeder Stelle nahtlos und das Resume mit Versatz
entfiele.  Großer Eingriff: alle Stellen, die heute unter einem DJ die
Engine in Ruhe lassen (Starts, Stops, Vorab-Einreihen, Wartezeiten),
ein zweiter Ausgang im Sendeskript, Liquidsoap-Neustart.  Erst nach
einer Sechs-Punkte-Evaluierung.
Dazu passender Befund 2026-11-18 11:57 (Testsendung): die Verbindung
des DJs stockte; der Harbor-Puffer (5 s) lief leer, bevor der Timeout
(5 s) die Trennung meldete.  In den rund 2,5 s dazwischen lief der
pausierte Titel an seiner alten Stelle (vom Einstieg des DJs), erst
dann sprang das Resume an die richtige Stelle der Zeile.  Mit einem
unter dem DJ weiterlaufenden Sendeplan gäbe es diesen Sprung nicht.

Evaluierung 2026-11-18 (sieben Punkte, Kurzfassung):
- Machbarkeit: ja, in der Nachbildung gemessen (echte Queue-/
  Crossfade-Kette, zweiter stummer Abnehmer nur solange ein DJ-Arm den
  Bus hält): die Restzeit läuft unter dem DJ in Echtzeit weiter, ein
  vorab eingereihter Titel wechselt unhörbar, beim Ende des DJs liegt
  der laufende Titel sofort an der richtigen Stelle an, der Bus
  wiederholt dessen Titelangabe; ein Stocken des DJs zeigt sofort das
  richtige Programm; leere Warteschlange = Stille, der nächste Titel
  startet sofort.  Derselbe Baustein hält seit 2026-11-16 den Line-In
  warm.
- Eingriff: Sendeskript (stummer Abnehmer, gemeinsame Bedingung mit den
  DJ-Armen), Scheduler (Datei-Zeilen unter einem DJ nicht mehr
  zurückhalten: Start, Vorab-Einreihen, Wartezeiten, Stop; Resume und
  Sendungsende-Übergabe prüfen nur noch und greifen als Rückfall).
- Stufen: 1 = nur Dateien (Webstream / Line-In bleiben unter einem DJ
  wie heute: Start beim Ende des DJs); 2 = Line-In unter dem DJ offen
  halten (ist schon vorgewärmt); 3 = Webstream unter dem DJ verbunden
  halten (eigener stummer Abnehmer, Wächter, Latenz) - 2 und 3 je
  eigene Entscheidung.
- Aufwand Stufe 1: ca. 150-250 Zeilen Code, 15-20 Tests, Nachbildung
  mit echtem Engine-Code, Manual x4, ARCHITECTURE; 1,5-2 Tage.
- Sinn: Rückgabe an das Programm an jeder Stelle sofort und an der
  richtigen Position (DJ geht früher, Verbindung stockt, Master
  Source); die Fehlerklasse "pausierter Rest" entfällt (zwei Befunde
  in zwei Tagen).
- Risiko: mittel - der Weg läuft bei jeder Live-Sendung; einmaliger
  Liquidsoap-Neustart (ca. 12 s) beim Einschalten; Fehlerbild im
  schlimmsten Fall wie am 2026-11-18 10:00 (falscher / verspäteter
  Titel nach dem DJ), der DJ selbst ist nicht betroffen; Rückfall per
  Schalter + PLAYOUT-Neustart.
- Empfehlung: Go für Stufe 1 mit Schalter (zuerst aus gebaut, dann in
  einem ruhigen Fenster eingeschaltet und mit einer Testsendung
  abgenommen); Stufe 2 und 3 Defer.
Vorbedingungen: Go des Operators, Entscheidung Schalter (Umgebungs-
variable für die Probezeit oder dauerhafte Einstellung), ruhiges
Fenster für das Einschalten, Testsendung mit Test-DJ.
Werkzeug: `C:/Temp/optd/show_end_probe/under_dj_probe.py`.

Gebaut 2026-11-19 (Go für Stufe 1 mit Umgebungsvariable nur für die
Probezeit): `RASTATIME_SCHEDULE_UNDER_DJ=1` in der Umgebung von
RASTATIME-PLAYOUT; stummer Abnehmer im Sendeskript mit den Bedingungen
der DJ-Arme; Datei-Zeilen laufen unter einem DJ wie ohne DJ; Resume und
Sendungsende-Übergabe prüfen die Restzeit der Warteschlange gegen die
Zeile (1,5 s Toleranz) und greifen nur noch als Rückfall.  Ohne
Schalter Sendeskript byte-gleich, Verhalten unverändert.  Nachbildung
mit echtem Harbor-Eingang und gerendertem Bus-Block
(`under_dj_real_probe.py`): Show-DJ über das Sendungsende, früher
Login, Master-DJ - alle sauber.  42 Tests.
Eingeschaltet 2026-11-19 11:58:42 (PLAYOUT-Neustart durch den Operator):
Sendeskript mit dem stummen Abnehmer gerendert, Liquidsoap 11:58:46 neu
gestartet (Einstieg in die laufende Zeile nach 4,1 s), Stundenwechsel
12:00 und Webstream 12:01 normal.
Offen:
- (erledigt) Einschalten durch den Operator in einem ruhigen Fenster: Variable an
  den vorhandenen Block von `nssm get RASTATIME-PLAYOUT
  AppEnvironmentExtra` anhängen (`nssm set` ersetzt den ganzen Block),
  PLAYOUT neu starten - Liquidsoap startet einmal mit (ca. 12 s).
- Abnahme mit Testsendung und Test-DJ: (1) DJ steigt mitten im Titel
  ein und trennt nach über einer Titellänge - das Programm liegt sofort
  an der richtigen Stelle an, Log `kept running under the DJ`;
  (2) Sendungsende mit verbundenem DJ - Log `the schedule kept running
  under the DJ - nothing paused`, erstes Element der Folgesendung
  pünktlich; (3) 24/7-Mitschnitt an beiden Stellen.
  - **(2) bestanden 2026-11-19 14:15** (Testsendung bis 14:15, Test-DJ
    ab 14:12:35 angenommen, auf Sendung ab 14:12:41, 28 s nach dem
    Start eines Titels): unter dem DJ lief die Kette weiter - der
    Folgetitel wurde 14:14:52 vorab eingereiht, der laufende Titel
    endete 14:14:57 in der unhörbaren Kette an seinem Zeilenende
    (pausiert hätte er noch rund 138 s gehabt); 14:14:59,5 Rückgabe,
    Prüfung `in step` (Warteschlange 0,0 s gegen erwartete 0,0 s), Log
    `Show end: the schedule kept running under the DJ - nothing
    paused`; erstes Element der Folgesendung im Mitschnitt bei
    T+0,1..0,2 s (Formfehler 2,0 dB), kein Pegelloch; Trennung des DJs
    14:15:01,5; sein erneuter Login 14:15:03 korrekt abgewiesen.
    Gegenprobe: 14:13:30 und 14:14:30 passt der Mitschnitt an keiner
    Stelle zur Zeile des Titels - auf Sendung war der DJ.
  - **(1) bestanden 2026-11-19 14:38** (zweite Verbindung in einer
    laufenden Sendung mit Datei-Zeilen): Login 14:36:17 angenommen,
    auf Sendung ab 14:36:22, gut sechs Minuten nach dem Start eines
    Titels; unter dem DJ Folgetitel 14:36:49 vorab eingereiht,
    Titelwechsel 14:36:58 in der unhörbaren Kette (track-Form, 3 s);
    der DJ hörte nach gut zwei Minuten auf zu senden - Liquidsoap
    schaltete 14:38:35 zurück (Harbor-Puffer leer), die Trennung
    meldete der Timeout 14:38:37,3.  Prüfung `in step` (Warteschlange
    125,4 s gegen erwartete 125,2 s), Log `Resume scheduled: ... kept
    running under the DJ - on air at its position, nothing pushed`.
    Mitschnitt: Programm ab 14:38:35 ohne Pegelloch; die 20 s ab
    14:38:38,8 liegen bei Dateiposition 100,7 s des unter dem DJ
    gestarteten Titels, hörbarer Start des Titels 14:36:58,0 ergibt
    100,8 s (Formfehler 2,2 dB; gleichförmige Musik, zweitbeste Stelle
    2,5 dB - für sich allein nicht eindeutig, zusammen mit der
    Restzeit der Engine schon).
  - Damit ist auch der Befund vom 2026-11-18 11:57 (stockende
    DJ-Verbindung) im Betrieb gesehen: in den rund 2 s zwischen leerem
    Puffer und gemeldeter Trennung lief das richtige Programm an der
    laufenden Stelle, nicht mehr der pausierte Rest.
  - Nicht aus dem Log belegbar: die Titelangabe im Stream im Moment
    der Rückgabe (der Bus wiederholt sie laut Nachbildung; der nächste
    Titelwechsel setzt sie in jedem Fall).
  - Nicht geprüft: Master Source im Betrieb (nur in der Nachbildung),
    der Rückfallweg `NOT in step`.
  - Beobachtung dazu: der Metadaten-Wächter (`rt_meta`, §23.102) setzt
    die Titelangabe in die Sendeplan-Kette ein, nicht auf den Bus -
    unter einem DJ erreicht sie den Stream nicht.  Bei einem
    Titelwechsel unter dem DJ ist je eine Zeile `no packet on the bus
    ... re-inserted` zu erwarten (der Bus sieht die Kette nicht); das
    ist dann kein Verlust (so gesehen 14:36:59).  14:15:01 kam so die Titelangabe des ersten
    Elements eine Sekunde nach dem Sendungsende.
- **Auswertung der Probezeit 2026-11-29** (Logs 2026-11-18 bis 2026-11-29 lückenlos): 11 DJ-Sitzungen
  (5 Sendungsenden mit verbundenem DJ, 6 Rückgaben mitten in der Sendung, alle über die Show-Quelle),
  jede Rückgabe `in step` bzw. `idle as expected`, keine Zeile `NOT in step`; größte Abweichung 0,9 s
  (Toleranz 1,5 s).  Bedingungen 1 und 2 erfüllt, offen ist der Höreindruck des Operators (Bedingung 3).
  Einschränkungen: 5 der 6 Rückgaben mitten in der Sendung kamen von Trennungen durch den
  Firewall-Wächter (2026-11-21); die Abendsitzung 2026-11-28 lief unter einer Line-In-Zeile; Master Source
  und der Rückfallweg `NOT in step` liefen nie live.  Die 47-s-Lücke 2026-11-28 22:00 kam nicht von
  dieser Funktion, sondern vom geplanten Neustart (Eintrag „Geplanter Liquidsoap-Neustart an der
  Sendungsgrenze“).
- ✅ **2026-11-30 Standard** (Go des Operators, kein Höreinwand): `schedule_under_dj_enabled()` ist an, außer
  die Variable sagt `0`/`false`/`off`/`no` (Notschalter, altes Verhalten, WARNING im Log).  Rückfallwege
  bleiben.  Gerendertes Skript unverändert (Kommentar im Block nennt bewusst weiter den Probeschalter), der
  PLAYOUT-Neustart startet Liquidsoap nicht neu.  ARCHITECTURE 0.173, Tag `live-2026-11-30b`.
- 🟡 Stufe 2 (Line-In unter dem DJ offen halten) und Stufe 3 (Webstream
  unter dem DJ verbunden halten): Defer (bestätigt vom Operator 2026-11-21), je eigene Evaluierung.
  Vorbedingung: Stufe 1 abgenommen.

### 🟢 24/7-Mitschnitt: Stundendatei beginnt nach einem Neustart kurz vor der vollen Stunde verspätet (Befund 2026-11-19) - GEBAUT 2026-12-17 (§23.171)
**Gebaut 2026-12-17** (Go des Operators „Go für 5 s und die Prüfung der Antwort“, §23.171, dd1ea6bb, ARCHITECTURE
0.202): `reopen_delay={5.}`, Push der Stücklänge zählt nur `Variable … set.`.  Probe bestanden.  **Offen:**
PLAYOUT-Neustart (ruhiges Fenster, am besten mit einem ohnehin nötigen), dann TEST_PLAN A2.42.

Am 2026-11-19 startete Liquidsoap um 11:58:46 neu.  Die Stundendatei
`12-00` beginnt erst um 12:00:49; die ersten 49 s der Stunde liegen in
`11-00.2`, und die Cue-Marken der Stunde 12 (sie zählen ab der vollen
Stunde) sind gegen die Datei um 49 s versetzt.  Ursache: der
Stunden-Ausgang hat `reopen_delay={120.}` - nach dem Öffnen einer Datei
wird 120 s lang nicht gewechselt.  Betrifft nur Neustarts in den letzten
zwei Minuten einer Stunde; es fehlt kein Ton.  Mögliche Abhilfe (erst
evaluieren): die Sperre kürzer als die Restzeit bis zur vollen Stunde
halten, oder der Cue-Sidecar führt den tatsächlichen Dateibeginn.
Vorbedingung: Go.
**Nachtrag 2026-12-17 (§23.170):** mit *Split every* trifft es einen Neustart in den letzten zwei Minuten
jedes Stücks - bei 15 Minuten also 2 von 15 statt 2 von 60 Minuten.  Probe an einer Wegwerf-Instanz: Liquidsoap
prüft die Sperre vor dem Prädikat, der Wechsel geht nicht verloren, kommt aber bis zu 120 s spät; der Name
stimmt (Beginn des Stücks).  Kandidat: `reopen_delay` z. B. auf 5 s senken (das Prädikat liefert nur einmal je
Grenze `true`).  Erst evaluieren; Vorbedingung: Go.
**Evaluierung 2026-12-17 (`reopen_delay` 120 s → 5 s): Empfehlung Go, wartet auf Go.**
- Herkunft: 120 s ist der Liquidsoap-Standard (`liquidsoap -h output.file`: „Prevent re-opening within that
  delay … Only applies to `reopen_when`“), 2026-06-05 übernommen (b3865b35); gedacht für Pegel-Prädikate wie
  `{0m}`, die eine ganze Minute `true` sind.  Unser Prädikat ist flankengesteuert (setzt `rec247_seg` selbst,
  `true` genau einmal je Grenze); die Rotations-Probe vom 2026-06-05 lief bereits mit 5 s.
- Häufigkeit (Liquidsoap-Starts aus den Logs, Öffnen ≈ 3,5 s nach der Versionszeile): seit 2026-10-01 80 Starts
  in 77 Tagen, davon in den letzten 120 s vor einer Grenze bei 60 / 30 / 15 / 10 min: 4 / 6 / 8 / 9 (im Schnitt
  ~68 s zu spät); seit 2026-11-06 28 Starts in 41 Tagen, je Länge 1 Fall.  Mit 5 s: ein Fall (15 min, ≤ 5 s).
- Folge eines Falls heute: bis zu 2 min vom Beginn des Stücks (oft der Sendungsbeginn) liegen am Ende der
  vorigen Datei - im Kopierordner und bei RASTAREWIND, wenn es nicht nach `parts`/`audio_start_offset` fügt.
  Kein Ton fehlt.  Kopie/Export warten ohnehin auf eine ruhende Datei (mtime-Settle, Sperre).
- Risiken: Prädikat-Fehler → schlimmstenfalls eine Datei je 5 s statt je 120 s (heute ausgeschlossen: `floor`
  steigt monoton).  Uhrsprünge (Kernel-General Ereignis 1): 6 in 60 Tagen, alle ≤ 1,03 s, keiner seit
  2026-10-27; ein Rücksprung über eine Grenze liegt so immer in der Sperre nach dem Öffnen.  Die Abhängigkeit
  von der Prüfreihenfolge (Sperre vor Prädikat, Probe 2026-12-17) schrumpft von 120 s auf 5 s.
- Aufwand ~1-1,5 h: ein Wert + Kommentar in `liquidsoap_config`, Test, Probe (Öffnen 3 s vor einer Grenze),
  Handbuch-FAQ ×4, ARCHITECTURE, CHANGELOG.  Wirkt erst mit einem PLAYOUT-Neustart (Liquidsoap startet an
  einer Titelgrenze neu, ~5 s Unterbrechung) - am besten mit dem nächsten ohnehin nötigen Neustart bündeln.

### ✅ Geplanter Liquidsoap-Neustart an der Titelgrenze kennt keinen DJ (Befund 2026-11-19, aus dem Code gelesen) - GEBAUT 2026-11-30 als Teil B (§23.141)
Beim Bau von "Sendeplan läuft unter dem DJ weiter" gesehen, nicht
gebaut, nicht live beobachtet: wartet ein geplanter Neustart auf eine
Datei-zu-Datei-Grenze (`_boundary_restart_pending`, 24/7-Programm oder
geänderte Einstellungen), prüft `_on_file_start_impl` das vor der
DJ-Abfrage.  Startet eine Datei-Zeile, während ein DJ auf Sendung ist,
würde Liquidsoap neu starten und den DJ trennen.  Gilt mit und ohne
Schalter.  Abhilfe: den Grenz-Neustart aufschieben, solange ein DJ auf
Sendung ist (eine Bedingung + Test).  Vorbedingung: Go.
**2026-11-30:** evaluiert als Teil B von „Geplanter Liquidsoap-Neustart an der Sendungsgrenze“ (Go
empfohlen); seit dem Sendeplan unter dem DJ als Standard dringlicher.  **Gebaut 2026-11-30** (Go):
der Neustart wartet, solange ein Master- oder Show-DJ verbunden ist - an der Titelgrenze und im ruhigen
Moment (§23.141).

### ✅ Live-Zeile endet unter einem DJ - ihre Quelle bleibt offen - GEBAUT 2026-11-21 (Go 2026-11-21, §23.126, `3b1088b9`; in v1.8.0) (Befund 2026-11-19, aus dem Code gelesen)
**Erledigt 2026-11-21:** eine Webstream- oder Line-In-Zeile, die unter einem DJ endet, gibt ihre Quelle frei wie ohne DJ (Gate zu, Quelle nach dem Nachlauf gestoppt); Datei-Zeilen, direkte Übergaben und zurückgehaltene Live-Zeilen unverändert.  Die Überschrift stand bis 2026-11-23 noch auf 💡.
**Evaluierung 2026-11-21 (Operator will es angehen, getrennt von Stufe 2/3), Empfehlung Go:** in `_on_stop` gibt eine Webstream- oder Line-In-Zeile unter einem DJ ihre Quelle frei wie ohne DJ (Gate zu, Quelle nach dem Nachlauf stoppen) - unhörbar, der DJ-Arm liegt darüber; eine Bedingung + Tests, nur PLAYOUT (Skript unverändert, kein Liquidsoap-Neustart).  In den Logs seit 2026-11-10 kam der Fall nicht vor (einzige Fundstelle 2026-11-17 09:45 war ein noch wartender früher DJ, korrekt freigegeben).
Ebenfalls nur gelesen, nicht live beobachtet: endet eine Webstream-
oder Line-In-Zeile, während ein DJ auf Sendung ist, räumt `_on_stop`
nur die Buchführung auf; Quelle und Gate bleiben, wie sie sind, bis der
nächste Start sie schließt.  Folgt eine Lücke und geht der DJ, könnte
der Live-Arm (rangiert über dem Sendeplan) wieder auf Sendung gehen,
obwohl seine Zeile vorbei ist.  Mit dem Schalter schließt eine folgende
Datei-Zeile die Quelle auch unter dem DJ; der Fall "Lücke danach"
bleibt.  Vor einer Änderung zuerst in Logs prüfen, ob der Fall je
vorkam (Webstream bis zur vollen Stunde, Live-Sendung ab der vollen
Stunde).  Gehört zu Stufe 2/3.

## 🟢 24/7-Aufnahmen kopieren, Original löschen, Export an RASTAREWIND, Segmente = Sendeverlauf (Evaluierung 2026-12-06) - Go des Operators für P1, P2, P3 B in dieser Reihenfolge; P1 + P2 + P3 B gebaut 2026-12-06, P3 B abgenommen 2026-12-07, P2 (A2.27) abgenommen 2026-12-13

**Stand 2026-12-06:** Go für P1 → P2 → P3 B.  „7 Tage zurück“ = der laufende Tag plus die sieben ganzen Tage davor (Sonntag: der ganze Sonntag der Vorwoche ist noch da).  **P1 gebaut** (§23.150, ARCHITECTURE 0.182): Feld „Copy finished hours to“ samt Statuszeile, „Delete the original after the copy“ für beide Arten (Standard aus), jede Kopie per SHA-256 zurückgelesen; Löschen nur nach geprüfter Kopie, unveränderter Datei, 10 min nach dem Ende und bei Sendungen erst nach dem Library-Import.  Der Halt „erst nach dem RASTAREWIND-Upload“ für 24/7 kommt mit P2.  Abnahme TEST_PLAN A2.26 (Zielordner setzen, zwei Stunden abwarten).

**P2 gebaut 2026-12-06** (§23.151, ARCHITECTURE 0.184, Migration 0092): Wunsch des Operators „Zeitfenster in den Einstellungen, eventuell 30 Tage“ = Feld „Window (days)“ (heute + 1-60 Tage, Standard 7).  Sektion Settings → Local Machine → „Catch-up Export (RASTAREWIND)“, Thread im RASTATIME-WORKER (jede Minute, `sftp.exe`, gepinnter Host-Key, Schlüsselpaar per Knopf in `config\rewind\`), Ledger `cc_rewind_upload`, Halt für das 24/7-Löschen, Vertrag angepasst (Fenster einstellbar, Stunden ohne Cue-Datei = Stunde ohne Wechsel).  Tests mit dem echten `sftp.exe` gegen einen Fake-SFTP-Server.
**Offen P2:** ~~Migration 0092 einspielen, RASTATIME-WORKER und Apache neu starten~~ (erledigt: 0092 am 2026-12-06 19:10, Dienste zuletzt 2026-12-07 10:06, Export-Thread läuft); ~~Schlüsselpaar erzeugen, öffentlichen Schlüssel an die RASTAREWIND-Seite; von dort Host, Port, Benutzer, Eingangsordner, Host-Key-Fingerabdruck~~ (erledigt 2026-12-08: Schlüsselpaar 20:36 nach dem PROGRAMDATA-Fix, Export eingeschaltet, erste Stunden ab 20:44 geliefert); Vertrag von beiden Seiten bestätigen; ~~Abnahme TEST_PLAN A2.27~~ (bestanden 2026-12-13, Operator zusammen mit der RASTAREWIND-Seite: Schlüsseldatei nur SYSTEM + Administratoren laut `icacls`, ohne Vererbung; 300 `delivered <hour>`-Zeilen im Worker-Log = Zähler im Zustand, Ledger 531/531, seit dem Start keine Fehlerzeile; Eingangsordner laut RASTAREWIND ohne `.part`-Reste, Stunden in den Tagesordnern, `rastatime-export.json` oben; falscher Fingerabdruck nur über Code und Tests (`test_ensure_known_hosts_mismatch_and_unreachable`, `test_run_host_key_mismatch_sends_nothing`), live nie vorgekommen, Live-Test vom Operator nicht gewünscht; die Statuszeile nennt die Stunde 3,8-5,7 min nach Stundenende (Median 4,2 über 105 Stunden) statt der dokumentierten zwei - Doku und angezeigte Zeit des Datenauszugs korrigiert in 0bf9f82f, §23.162, RASTATIME-WORKER neu gestartet 2026-12-13 12:07).  Für ein Fenster von 30 Tagen „Delete after (days)“ der 24/7-Aufnahme von 10 auf mindestens 31 stellen (Speicher: ≈ 1,4 GB/Tag im Studio und auf dem VPS ≈ 43 GB).

**P3 B gebaut 2026-12-06** (23c2cc98, §23.153, ARCHITECTURE 0.185, Migration 0093): die Musik-Abschnitte im Dialog „Archive Online“ SIND die Zeilen von `cc_playout_history`; Zeiten (eigene Episode) und Titel/Interpret (nur von Hand erfasste Zeilen, 128 Zeichen) werden in den Sendeverlauf zurückgeschrieben, ein neuer Musik-Abschnitt wird eine neue Verlaufszeile (`by_hand`), ✕ = „kein Kapitel“ (Markierung, die Zeile bleibt - Vorschlag übernommen), „Record Start“ in allen Zeiten.  `cc_episode_region` hält nur noch Wort-Abschnitte und je Verlaufszeile hidden/Lizenz/Beschreibung (`history_id`).  Save prüft gegen den Sendeverlauf des Moments (`orig` je Zeile) und verweigert bei Zwischenänderung.  Teilaufnahme = freie Abschnitte wie §23.149.  Rechte unverändert; nach dem Upload kommt nichts mehr bei cba.media an.  Der Playout-History-Editor markiert neue Zeilen als `by_hand`.
**Offen P3 B:** ~~Migration 0093 einspielen, gleich danach RASTATIME-API, dann RASTATIME-WORKER und Apache~~ (erledigt 2026-12-07: 0093 um 10:05, API 10:05, WORKER und Apache 10:06; Nachprüfung: Spalten da, API liefert `linked: true`, der Dialog-Weg über PHP ebenso, keine neuen Fehler in den Logs); ~~Abnahme TEST_PLAN A2.28~~ (bestanden 2026-12-07, Operator).  Danach P4 (Segmente im Datenauszug) nur auf eigenes Wort des Operators.

**Wünsche des Operators 2026-12-06:**
1. „Copy finished recordings to" auch für die 24/7-Aufnahme.
2. Bei Show- und 24/7-Aufnahme wählbar, ob das Original auf der Maschine bleibt.
3. Export-Job per SFTP auf den VPS des 7-Tage-zurück-Players **RASTAREWIND** (eigenes Projekt des
   Operators auf einer anderen Maschine): Stundendateien + Cue-Dateien.
4. Sendeverlauf und CBA-Abschnitte synchron, egal wo man bearbeitet.
5. Die Segmente später ebenfalls an RASTAREWIND.

**Schnittstelle laut RASTAREWIND-Seite (Operator 2026-12-06, fest für beide Seiten):** Ordner wie im Studio
(`<Datum>/<Datum HH>-00.mp3` + `.cues.json`), erst nach Abschluss der Stunde; Upload als `.part`, dann
umbenennen (RASTAREWIND ignoriert `.part`); je Audiodatei eine Begleitdatei mit Erstell-, Änderungszeit und
Größe (Pflicht); ein Datenauszug als JSON, bei jedem Lauf vollständig ersetzt (Sender mit Name und
Zeitzone, Sendungen, Episoden, Sendeverlauf der letzten Tage, später Segmente; nur öffentlich erlaubte
Felder nach §23.90; mit Versionsnummer); jede Datei einmal hochladen, nie aus der Ferne löschen (Löschen
macht der VPS).  SFTP-Konto auf dem VPS nur mit Sicht auf den Eingangsordner (Sache der VPS-Seite).

**Befunde:**
- 24/7 läuft (MP3 128 kbps ≈ 58 MB/h ≈ 1,4 GB/Tag, Löschen nach 10 Tagen, Tagesordner, `.cues.json` wird
  während der Stunde atomar ersetzt und ist nach Stundenende fertig; zweiter Teil `HH-00.2.mp3` nach
  Neustart oder in der doppelten Herbststunde).
- Show-Kopie = Windows-Task RASTATIME-RecordingCopy (`recording_copy.py`, flach, einmal je Datei,
  Ledger, nie löschen am Ziel).  Aufnahme-Ordner sind **nicht** im Backup.
- Windows-OpenSSH 9.5 ist vorhanden (`sftp.exe`, `ssh-keyscan.exe`); paramiko ist nicht installiert.
- Sendeverlauf: 10.633 Zeilen mit Datei, 376 ohne (Webstream/Line-In mit Namen als Titel) in 30 Tagen;
  von Hand eingetragene Zeilen haben keine Kennung.  Record Start = 0,0 s (die Ableitung der Abschnitte
  rechnet den Versatz noch nicht ein - bei einem Wert ≠ 0 verrutschen sie; kleine Korrektur fällig).

**Pakete (Details in der Antwort an den Operator 2026-12-06):**
- **P1 24/7 kopieren + Original löschen (beide):** RecordingCopy um die 24/7-Quelle erweitern
  (Tagesordner behalten, Audio + Cues, erst nach Stundenende); Kästchen „Original nach dem Kopieren löschen"
  je Art, Standard aus; löschen nur nach geprüfter Kopie (Größe + SHA-256 am Ziel), bei Show-Aufnahmen
  erst nach dem Library-Import, bei 24/7 erst nach dem RASTAREWIND-Upload, falls aktiv.  ~1-1,5 Tage.
- **P2 Export an RASTAREWIND:** neuer Job im RASTATIME-WORKER mit `sftp.exe` (Schlüssel, gepinnter
  Host-Key, kein neues Paket), Ledger-Tabelle, Upload-Limit, Statuszeile; Vertragsdokument
  `docs/integration/RASTAREWIND_EXPORT.md`.  ~2,5-3 Tage.
  **Vertrag als Entwurf geschrieben 2026-12-06** (Version 1, Abschnitt 12 = offene Punkte zur Bestätigung beider
  Seiten; Abweichung von „wie im Studio“: die Cue-Datei geht ohne Webstream-`uri` und ohne Line-In-`name`).
- **P3 Segmente = Sendeverlauf:** Option B (Musik-Abschnitte SIND Verlaufszeilen, Wort-Abschnitte und
  Zusatzangaben in `cc_episode_region` mit `history_id`); A = Hinweis + Abgleich-Knopf; C = zwei Kopien
  synchronisieren (nicht empfohlen).  ~2-3 Tage (B).  **Gebaut 2026-12-06 (B, §23.153).**
- **P4 Segmente im Datenauszug:** nach P2 + P3, ~0,5 Tage.  🟡 wartet auf ein eigenes Go des Operators.

**Vorbedingungen P2:** SFTP-Konto auf dem VPS (Host, Port, Benutzer, Eingangsordner, Host-Key-Fingerabdruck);
Schlüsselpaar auf der Studiomaschine (öffentlicher Teil an die VPS-Seite); Vertragsdokument von beiden
Seiten bestätigt.

**Befund beim Bau von P1 (2026-12-06):** Die Sendungsaufnahme von 2026-12-06 14:07 hat keine Kopie in der
Bibliothek: Beim PLAYOUT-Neustart um 14:55 endete die Datei (letzte Schreibung 14:55:07), und die neue
PLAYOUT-Instanz kannte die vom Vorgänger gestartete Aufnahme nicht (Log 15:00: „no open recording known for
instance … - nothing reported to the library“), also kein „recording finished“ und kein Import.  Mit Löschen bleibt so ein Original stehen („Originals kept for now“).  💡 Offen:
abgeschnittene Aufnahmen nach einem PLAYOUT-Neustart trotzdem importieren (z. B. beim Start nach
verwaisten Aufnahmen der letzten Stunden ohne `file_id` suchen) - eigene Evaluierung.

## 🟢 Add/Edit Show: Pflichtfelder, „Own production“ und „Record this show“ je Show-Typ (Evaluierung 2026-12-16) - GEBAUT 2026-12-16 (§23.166)

**Go des Operators 2026-12-16** für alle drei, Entscheidungen: Einstellung unter Settings → General
(Abschnitt *Add/Edit Show*), „Untitled Show“ ablehnen, Pflicht auch beim Show-Import, Knopf „Apply own
production“ je Typ (nicht für Record).  Gebaut wie unten vorgeschlagen; offen: Migration 0095 + Apache-
Neustart, dann Abnahme TEST_PLAN A2.37.

**Wunsch des Operators 2026-12-16:**
1. In den Einstellungen festlegen, welche Felder in Add/Edit Show Pflicht sind: URL, Genre, Show Type,
   Category, Description (Name ist schon Pflicht).
2. Unter Settings → Show Types je Typ ein Häkchen: bei der Wahl dieses Typs wird „Own production“
   automatisch angehakt.
3. Ebenso für „Record this show“.

**Befunde aus dem Code:**
- Name ist `required`, aber mit „Untitled Show“ vorbelegt - eine Sendung lässt sich ohne echten Namen speichern.
- Show Type und Category erscheinen erst nach ihren Migrationen (0088, 0082); Pflicht nur, wenn das Feld da ist.
- Die Episoden-Bearbeitung validiert den „What“-Teil schreibgeschützt mit - dort darf die Pflicht nicht greifen,
  sonst ließe sich eine Episode nicht mehr speichern, solange der Sendung ein Pflichtwert fehlt.
- Der Show-Import (Settings → Import / Export) läuft durch dieselbe Formularprüfung - die Pflicht gälte dort mit.
- Verschieben/Ziehen im Kalender und Vorlagen laufen nicht durch die Prüfung.
- „Record this show“ ist seit §23.13 jederzeit schaltbar; angehakt nimmt es „Link“ weg und sperrt es
  (eine aufgenommene Sendung kann nicht verknüpft sein).
- Die Farben je Typ (§23.135) füllen schon heute beim Wechsel des Typs von Hand - dasselbe Muster passt für 2 und 3.

**Vorschlag:**
- **1 Pflichtfelder:** eine Einstellung (cc_pref, keine Migration) mit fünf Kästchen; der „What“-Teil setzt die
  Felder danach auf Pflicht, nur beim Anlegen/Bearbeiten der ganzen Sendung und beim Import, nicht bei
  Episoden.  Show Type nur Pflicht, wenn es mindestens einen Typ gibt.  Pflichtfelder mit Sternchen.
  ~150-200 Zeilen in 6-7 Dateien, ~8 Texte × 3 Sprachen, Manual × 4.  ~0,5-1 Tag.
- **2 + 3 je Show-Typ:** zusammen bauen - Migration 0095 (`cc_show_types.auto_own_production`,
  `auto_record`, Standard aus), zwei Häkchen in Settings → Show Types, add-show.js hakt beim Wechsel des Typs
  von Hand an (nie ab; Öffnen von Edit Show und Vorlagen ändern nichts) und zieht die Folgen nach wie ein
  Klick (Personen-Felder, Rebroadcast, „Link“ aus).  ~200 Zeilen in ~7 Dateien, ~6 Texte × 3 Sprachen,
  Manual × 4.  ~1 Tag.

**Offene Entscheidungen (Operator):**
- Ort der Pflichtfeld-Einstellung: Settings → General (Block „Add/Edit Show“, empfohlen) oder oben auf
  Settings → Show Types.
- „Untitled Show“ als Name ablehnen? (empfohlen: ja)
- Pflicht auch beim Show-Import? (empfohlen: ja, die Vorschau nennt das fehlende Feld)
- Knopf „Auf bestehende Sendungen dieses Typs anwenden“ für Own production (wie bei den Farben)?
  Für Record nicht empfohlen (schaltet Aufnahmen kommender Episoden ein).

**Vorbedingungen:** ~~Go des Operators~~ (2026-12-16); für 2 + 3 frisches Backup vor Migration 0095 und
Einspielen außerhalb einer Sendungsgrenze.

## 🟢 Anmeldung überschreibt die Sprache des Kontos (Befund 2026-12-16 11:00) - GEBAUT 2026-12-16 (§23.167)

**Gebaut 2026-12-16:** A + C - erster Eintrag *Account language* (vorgewählt, behält die Sprache des Kontos),
Sprach-Cookie ein Jahr, nach der Anmeldung = Sprache des Kontos; unbekannte Cookie-Werte zählen nicht.
Abnahme TEST_PLAN A2.38.

**Operator 2026-12-16:** Go; kommt als Nächstes nach den Pflichtfeldern / Häkchen je Show-Typ (§23.166).
Umfang: A „Kontosprache“ als Vorgabe im Sprachfeld der Anmeldung + C Sprach-Cookie dauerhaft.

Die Oberfläche eines Kontos sprang mitten in der Arbeit von Deutsch auf Englisch.  Ursache: Die
Anmeldeseite hat ein Sprachfeld; `LoginController::indexAction` schreibt bei jeder Anmeldung dessen Wert als
`user_locale` ins Konto.  Vorbelegt ist es mit dem Sprach-Cookie des Browsers, ohne Cookie mit der
Stationssprache (Englisch).  Meldet sich dasselbe Konto in einem zweiten Browser an, ohne die Sprache zu
wählen, steht das Konto auf Englisch - die schon offene Sitzung zeigt es beim nächsten Seitenaufruf.  Am
2026-12-16 lag eine Anmeldung desselben Kontos aus dem Studionetz zwischen der letzten deutschen und der
ersten englischen Seite; das Konto hatte danach zwei offene Sitzungen.  Kein Browserfehler.  Zusätzlich ist
das Sprach-Cookie nur ein Sitzungs-Cookie (js.cookie ohne Ablauf) - nach jedem Browser-Neustart zeigt die
Anmeldeseite wieder Englisch.

**Möglichkeiten:** A erster Eintrag „Kontosprache“ als Vorgabe im Sprachfeld, das Konto ändert sich nur bei
aktiver Wahl (empfohlen, klein); B Sprachfeld entfernen, Sprache nur im Profil; C Cookie dauerhaft (1 Jahr),
nur zusammen mit A sinnvoll.  Sofort: Sprache im Profil zurückstellen bzw. bei der Anmeldung „Deutsch“
wählen; besser je Person ein eigenes Konto.  Die Stationssprache auf Deutsch zu stellen ist keine Lösung -
ihr folgen auch die öffentlichen Widgets.

## 🟢 „Passwort vergessen“ endet mit HTTP 500 (Befund 2026-12-16 08:53) - GEBAUT 2026-12-16 (§23.168)

**Gebaut 2026-12-16 (Operator: Variante A, über die SMTP-Einstellungen der Alarme):** neue API-Route
`POST /api/v2/auth/password-reset-mail` (nur Api-Key, Adresse aus dem Konto) mit dem Python-Versand der
Alarme statt Zend_Mail (nicht installiert) oder WORKER (asynchron, die Seite wüsste nichts vom Ergebnis);
jeder Ausgang eine Meldung statt 500; Token nicht mehr im Log; eine Mail je Konto alle 10 Minuten.  Braucht
einen Neustart von RASTATIME-API.  Abnahme TEST_PLAN A2.39.  Offen gelassen (nur vermerkt): Die Meldung
„nicht gefunden“ verrät weiterhin, ob eine Adresse zu einem Konto gehört.

**Operator 2026-12-16:** kommt nach den Pflichtfeldern / Häkchen je Show-Typ (§23.166) und der
Kontosprache dran; vorher kurz A oder B mit dem Operator klären (Versandweg).

`Application_Model_Email::send` ruft PHP `mail()` gegen `localhost:25`; dort läuft kein Mailserver, die
Warnung wird zur ErrorException (Legacy-Error-Handler) und die Seite endet mit 500 (zweimal am
2026-12-16 08:53/08:54).  Die Alarme verschicken schon per SMTP mit Anmeldung/TLS (Alarme Stufe 1).
**Möglichkeiten:** A über dieselben SMTP-Einstellungen senden (Zend_Mail_Transport_Smtp oder über den
WORKER); B mindestens den Fehler abfangen und eine verständliche Meldung zeigen.  Eigene Evaluierung.

## 🟢 Show Recordings: Dateiname frei aus Blöcken zusammenstellen - GEBAUT 2026-12-17

**Wunsch Operator 2026-12-17:** Statt des festen Namens `<YYYY-MM-DD HH-MM-SS> - <Sendung>` in den
Einstellungen wählen, wie die Datei heißt: Blöcke Sendungsname, Genre, Category, Show Type, dazu Datum und
Uhrzeit in verschiedenen Schreibweisen hinzufügen/entfernen.

**Befund:** Der Name entsteht im PLAYOUT (`recording_path.build_output_path`) aus Startzeit und
Sendungsname; Genre, Category und Show Type kennt das Record-Ereignis nicht.  Den Namen liest
`recording_copy.library_import_done` (Original erst löschen, wenn die Library-Kopie da ist: Zeitstempel aus
dem Namen -> Episode); ohne Stempel bliebe das Original für immer liegen.  `ShowRecordingService::labels`
nutzt den Namen nur als Rückfall, der Nachhör-Export nur die 24/7-Stunden (nicht betroffen).

**Vorschlag (Variante A):** Vorlage mit Platzhaltern unter Settings → Local Machine → Show Recording, Knöpfe
fügen Blöcke ein, Vorschau; Standard = heutiger Name.  Die API rendert den Namen beim Aufnahmestart
(`/api/v2/recording-folder?instance_id=`), das PLAYOUT fällt bei jedem Fehler auf den heutigen Namen zurück
und hängt bei einer schon vorhandenen Datei „ (2)“ an.  Migration: Pfad der Aufnahme je Episode, damit
„Original löschen“ ohne Zeitstempel im Namen funktioniert.  Tagesordner und 24/7-Aufnahmen bleiben, wie sie
sind.  Variante B (Bausteinliste mit Ziehen und Ablegen) mehr Oberfläche, weniger frei.  Neustarts: API,
PLAYOUT (ruhiges Sendefenster), Apache.

**Go 2026-12-17:** Variante A; Einzelblöcke für jeden Datums- und Zeitteil plus Kurzwahl-Knöpfe für ganze
Schreibweisen (auch `DDMMYYYY`, `MMDDYYYY`, `MM-DD-YYYY`, `MMMM DD, YYYY`, `DD. MMMM YYYY`,
`dddd, DD. MMMM YYYY`); eigene Sprachwahl der Monats-/Wochentagsnamen neben der Vorlage (b); 12-Stunden-Format;
leerer Wert fällt samt Text davor weg; Tagesordner bleibt.

**Umsetzung (§23.169, 05454682):** wie vorgeschlagen, aber **ohne Migration**: „Original löschen“ findet die
Library-Kopie über die MD5 des Originals (`cc_files.md5`/`source_md5`, im Protokoll der Kopieraufgabe
gemerkt), ältere Dateien weiter über die Uhrzeit im Namen.  Gefunden beim Testen: zwei Episoden mit
gleichem Namen direkt hintereinander hätten die offene Datei der ersten wieder geöffnet - jetzt „ (2)“.
`$(` im Namen wird zu `_(` (Liquidsoap-Metadaten-Platzhalter).  **Offen:** Neustart API, Apache und
PLAYOUT (ruhiges Sendefenster), dann Abnahme A2.40.

## 🟢 24/7-Aufnahme: Teilungsintervall 60 / 30 / 15 / 10 Minuten, Export an RASTAREWIND folgt (Evaluierung 2026-12-17) - GEBAUT 2026-12-17 (Go „Takt mit 15 Minuten als Zielwert“, §23.170)

**Gebaut 2026-12-17** (§23.170, 287ed27c, ARCHITECTURE 0.201): Auswahl *Split every*, Plan der Wechsel in cc_pref
`local_247_recording_interval_plan` (Wechsel ab der ersten vollen Stunde ≥ 10 min nach dem Speichern), Push an
Liquidsoap per `var.set` ohne Neustart, Cue-Writer/Kopie/Export je Stück, Meta `segment_start`/`segment_minutes`,
Vertrag Revision g als Vorschlag.  Probe an einer Wegwerf-Instanz bestanden.  ~~Offen: Neustart PLAYOUT
(ruhiges Sendefenster), WORKER, Apache; Bestätigung Revision g durch RASTAREWIND~~ (Neustarts 2026-12-17; 30 Minuten
in Betrieb seit 2026-12-20 16:00; **Revision g von RASTAREWIND bestätigt**, Meldung des Operators 2026-12-22).
**Offen:** Zielwert 15 Minuten einstellen (oder bei 30 bleiben), Abnahme TEST_PLAN A2.41.

**Wunsch Operator 2026-12-17:** Das Intervall der 24/7-Aufnahme (heute jede volle Stunde eine Datei) in den
Einstellungen wählen - 60, 30, 15 oder 10 Minuten; der Catch-up-Export an RASTAREWIND soll automatisch
mitziehen, damit eine Sendung nicht erst bis zu ~65 Minuten nach ihrem Ende im Nachhören steht.

**Befund:** „Stunde“ steckt an fünf Stellen: Rekorder (`liquidsoap_config._render_hourly_recording_block`,
`int(time()/3600)`, Name `<YYYY-MM-DD HH>-00`), Cue-Dateien (`cue_writer`, `hour_start`, Marken relativ zur
Stunde, Herbst-Wiederholungsstunde), Kopie + Original löschen (`recording_copy.HOUR_NAME`/`hour_end`/
`hour_finished`), Export (`rewind_export.HOUR_FILE`/`hour_bounds`/`delivered_until`/`find_hours`) und der
Vertrag `docs/integration/RASTAREWIND_EXPORT.md` (Stunden überall).  Aufräumen löscht ganze Tagesordner
(unberührt).  Gemessen (1.215 Episoden, 30 Tage zurück + 14 voraus): Ende zur vollen Stunde 518, :07 392,
:15 164, :45 69, :30 65.  Wartezeit vom Sendungsende bis zum Ende des Stücks im Schnitt / höchstens:
60 min 25,8 / 59, 30 min 10,4 / 29, 15 min 2,6 / 14, 10 min 1,9 / 9 - dazu je ~3-4 min für Abstand
(90 s), Exportlauf und Übertragung.

**Vorschlag:** Auswahl „Split every“ im Abschnitt 24/7 Recording (Standard 60 = heute, Dateinamen
unverändert); kürzere Stücke heißen `<YYYY-MM-DD HH-MM>` (`14-15`, `14-30` ...).  Ein Wechsel gilt ab der
nächsten vollen Stunde (alle vier Werte teilen die Stunde) - nie ein krummes Stück; Wechselzeitpunkte
gespeichert, damit Kopie und Export die Länge jeder Datei kennen.  Cue-Dateien, Kopie, Löschen und Export
je Stück statt je Stunde; Vertrag Revision g (Stücke, Länge im Meta, `delivered_until` je Stück) - erst
umstellen, wenn RASTAREWIND die Revision bestätigt.  Keine Migration, keine neue Abhängigkeit.  Aufwand
~10 Dateien, 400-600 Zeilen mit Tests, Liquidsoap-Probe an einer Wegwerf-Instanz; ~1,5-2 Tage.  Neustarts:
PLAYOUT (ruhiges Sendefenster), WORKER, Apache.  Verworfen: zusätzlich an Sendungsgrenzen teilen - bei
15 Minuten liegt die Wartezeit schon bei 2,6 min im Schnitt.

**Risiko:** mittel - die 24/7-Aufnahme ist das lückenlose Archiv; 60 bleibt bitgleich, Probe vorher.
RASTAREWIND muss `HH-MM`-Stücke lesen und nahtlos aneinanderfügen (bei 15 min 96 statt 24 Nahtstellen am
Tag).  Mehr Dateien im Kopierordner (96 statt 24 am Tag).

## 💡 CBA-Upload: Größengrenze vor dem Hochladen prüfen (Operator-Frage 2026-12-17) - Idee, wartet auf die Grenze von CBA
Angeblich nimmt cba.media keine Dateien über 500 MB an.  Öffentlich dokumentiert ist keine Grenze (Suche
2026-12-17 ohne Treffer); RASTATIME selbst hat keine (ZIP64, 15 min Wartezeit nach dem letzten Byte).  cba.media
läuft auf nginx; eine Grenze läge dort (`client_max_body_size`) oder in PHP/im CBA-Plugin.  Der Upload ist EIN
Request (ZIP mit Audio + Bild im Multipart), die Audiogrenze liegt also knapp darunter.
- Betroffen: Sendungsaufnahmen in MP3 320 kbps = 2,4 MB/min → 500 MB ≈ 3 h 28 min.  Stand 2026-12-17: 114
  aufgenommene Episoden, 2 über 500 MB (größte 703 MB), 10 über 400 MB.  Bisherige CBA-Uploads: 5, höchstens 55 MB.
- Reaktion heute: lehnt nginx früh ab (413), bricht die Verbindung beim Senden meist ab → Status „Unclear whether
  the post was created“ (kein automatischer neuer Versuch, irreführend: es gibt keinen Beitrag); kommt die 413
  an → „The upload failed“.  Lehnt PHP/das Plugin erst nach dem Empfang ab, wird zuerst die ganze Datei
  hochgeladen (gedrosselt), dann „failed“ mit der CBA-Meldung.  Kein Alarm, nur Archivstatus + Episoden-Dialog;
  kein Einfluss auf den Sendebetrieb.
- Mögliche Abhilfe (erst evaluieren): Grenze als Einstellung je CBA-Konto, vor dem Upload prüfen und mit klarer
  Meldung ablehnen; optional eine verkleinerte Kopie (z. B. 192 kbps: 703 MB → ~420 MB) hochladen.
- Vorbedingung: die tatsächliche Grenze von CBA erfragen; dann Evaluierung + Go.
- **Operator-Wahl 2026-12-17:** erneuter Upload mit einer um zwei Stufen geringeren Bitrate (320 → 192,
  192 → 128, 128 → 64 kbps).  Der Operator fragt die Grenze bei CBA nach (Anfrage gesendet 2026-12-18).
- Eigener Test (vorgeschlagen: 500, 600 … 1000 MB) nur mit ausdrücklicher Freigabe: jeder angenommene Upload
  legt einen Beitrag auf cba.media an, den die API weder ändern noch löschen kann (von Hand löschen), und
  schickt zusammen ~4,5 GB über die Sendeleitung.  Schonender: eine Kopfzeilen-Probe ohne Anmeldung (nur
  `Content-Length`, kein Inhalt, Abbruch nach wenigen Sekunden) zeigt eine nginx-Grenze sofort (413) und
  legt nichts an; eine Grenze in PHP/im Plugin zeigt sie nicht.
- **Kopfzeilen-Probe 2026-12-18 (Freigabe Operator):** 27 Anfragen an den zipupload-Pfad, nur Kopfzeilen mit
  `Expect: 100-continue`, ohne Anmeldung, ohne Inhalt.  nginx antwortet bis genau 6 GiB (6.442.450.944 Byte)
  mit „100 Continue“, darüber sofort 413 → `client_max_body_size 6g`.  Die 500-MB-Grenze liegt also NICHT bei
  nginx.  Falls es sie gibt, liegt sie in PHP (`post_max_size`/`upload_max_filesize`), im CBA-Plugin oder nur
  im Web-Uploader von CBA (nicht in der API).  Das zeigt nur die Auskunft von CBA oder ein echter Upload.  Bei
  einer PHP-/Plugin-Grenze lädt RASTATIME zuerst die ganze Datei hoch (gedrosselt), dann Fehlermeldung:
  4xx → „failed“ mit der CBA-Meldung, 5xx → „unclear“.  Die Zeile „Reaktion heute … nginx früh ab (413)“ oben
  gilt damit erst ab 6 GiB (≈ 44 h bei 320 kbps).

## 🟢 Kalender: Schriftgröße der Show-Slots einstellbar (Evaluierung 2026-12-17) - GEBAUT 2026-12-17 (§23.172), abgenommen 2026-12-18
**Gebaut 2026-12-17** (Go „stationsweite Schriftgröße der Show-Slots“, §23.172, 1b45d5d2, ARCHITECTURE 0.203):
Settings → General → Styling, 85/100/115/130 %, eigene CSS-Variable `--rt-slot-font-size`.  Probe bestanden.
**Abgenommen 2026-12-18** (A2.43): Operator stellte 100 % ein, „Sieht gut aus.“

Operator-Wunsch: unter Settings → General die Schriftgröße der Show-Slots im Kalender ändern können.
- Machbar ohne Eingriff in FullCalendar: FC6 setzt Zeit und Titel aller Slots (Tag/Woche und Monat) über die
  CSS-Variable `--fc-small-font-size` (Standard `.85em` = 85 % der Kalenderschrift).  Ein Wert aus cc_pref,
  über `calendarPref` an `schedule-fc6.js` gegeben, setzt sie am Element `#schedule_calendar`.
- Umfang: Auswahlfeld (z. B. 85 % Standard / 100 / 115 / 130 %) neben den UI-Farben, Preference get/set mit
  Whitelist, ScheduleController, schedule-fc6.js, Texte de/fr/es, Handbuch ×4.  Keine Migration, kein Neustart
  außer Apache (.mo).  ~2-3 h.
- Offen zur Wahl: stationsweit (Settings → General, wie gewünscht) oder je Benutzer (wie das Slot-Intervall
  oben links im Kalender).  Nicht betroffen: PDF-Export und öffentliche Widgets (eigene Styles).
- Risiko gering: Standard unverändert; größere Schrift wird in sehr kurzen Slots stärker abgeschnitten (die
  Zeilenhöhe folgt dem Slot-Intervall, nicht der Schrift).
- Vorbedingung: Go.

## 🟢 Widgets: „auto“ folgt der Website statt dem Browser (Befund 2026-12-18, Brave) - GEBAUT 2026-12-18 (Option B, §23.173)
**Gebaut 2026-12-18** (Go „Option B“, §23.173, a1cfb508, ARCHITECTURE 0.204): `widgets.js` misst die Hintergrundfarbe
hinter jedem Widget (Helligkeit < 0,18 = dunkel) und meldet `scheme`; `autoheight.js` stellt `np-theme-auto`
auf dark/light.  Test im eingebauten Browser bestanden (dunkel, hell, Klassen-Umschalter, oklch, ohne Farbe,
`data-rt-scheme`).  **Offen:** Abnahme TEST_PLAN A2.44 auf der Website (Brave, Chrome, Firefox, Umschalter).

Befund: Das Wochenprogramm-Widget ist in Brave kaum lesbar (dunkle Schrift), in Chrome und Firefox richtig.
- Ursache: Die Website bindet `/embed/weekly-program` ohne `theme` ein, also `auto`.  `auto` folgt der Hell/Dunkel-
  Einstellung des **Browsers** (`prefers-color-scheme`): hell → Schrift #1a1a1a, dunkel → #f0f0f0, Hintergrund
  durchsichtig.  Die Website ist standardmäßig dunkel und hat einen eigenen Hell/Dunkel-Umschalter für die Besucher.
  Meldet ein Browser „hell“ (Brave hat eine eigene Einstellung, Windows auf dem Studio-PC steht auf hell), steht
  dunkle Schrift auf dunkler Seite.  Betrifft jeden Besucher mit heller Einstellung, nicht nur Brave; umgekehrt
  stünde helle Schrift auf der hellen Website-Variante.
- Nebenbefund: Widgets → Weekly Schedule zeigt die Vorschau mit `theme=dark` auf dunklem Grund, der Einbettungs-Code
  darunter hat aber kein `theme` (= `auto`).  Die Vorschau zeigt also nicht, was der Code tut.
- Option A (sofort, ohne Code): auf der Website `?theme=dark` an die iframe-Adresse hängen.  Richtig im dunklen
  Standard, falsch, wenn ein Besucher die Website auf hell stellt (helle Schrift auf hell).  Mit `&bgcolor=%23…`
  bekäme das Widget zusätzlich einen eigenen dunklen Grund und wäre überall lesbar (wirkt als dunkle Karte).
- Option B (RASTATIME): `auto` folgt der **Website**.  `widgets.js` (lädt die Website schon für die Höhe) misst die
  wirksame Hintergrundfarbe hinter jedem iframe (erste nicht durchsichtige Farbe von iframe nach oben, Helligkeit)
  und meldet `dark`/`light` per postMessage; `autoheight.js` (in allen neun Widgets) setzt die Klasse.  Ein
  MutationObserver auf `html`/`body` (class, style, data-*) folgt dem Umschalter der Website sofort, wie es der
  RASTAREWIND-Player mit `data-scheme` tut.  Ohne `widgets.js` oder ohne erkennbare Farbe bleibt es beim Browser
  (wie heute).  Die Einstellungsseiten-Vorschau (dunkler Grund #222, lädt `widgets.js`) zeigt dann, was der Code
  tut.  ~3 h (widgets.js, autoheight.js, CSS der Widgets mit eigenem Farbschema: now-playing-widget.css, Player,
  Song Request), Handbuch ×4.  Risiko gering: Website ohne Skript ändert sich nicht; Hintergrundbild ohne Farbe →
  Rückfall auf den Browser.
- Empfehlung: A sofort als Überbrückung, B als Lösung.  Vorbedingung B: Go.

## 🟢 GEBAUT Next Shows: Wiederholungstermine anzeigen, abschaltbar (§23.174, 2026-12-18)
Operator-Wunsch: Hat eine Sendung Wiederholungen, zeigt das Next/Latest-Shows-Widget auch deren Termine (aktivierbar).
- **Gebaut 2026-12-18** (Go „beide Widget-Funktionen, nur Next“, §23.174, e917e005, ARCHITECTURE 0.205): Schalter
  *Show repeat dates (Next Shows)* (Standard aus) + *Repeat label* unter Widgets → Next/Latest Shows,
  `?repeats=0|1`; rekursiv über „Repeat of show“; Probe `C:/Temp/optd/widget_shows_probe.php` (Rollback) grün.
  **Offen:** Apache-Neustart (.mo), Schalter einschalten, Abnahme TEST_PLAN A2.45.  Die 3 Sendungen, die nur
  per Show-Typ Wiederholung sind, brauchen „Repeat of show“, sonst erscheinen sie nicht.
- Machbar: Die Verknüpfung gibt es („Repeat of“ in Edit Show → Autoloading, `cc_show.repeat_of_show_id`, §23.65).
  Stand 2026-12-18: 34 Wiederholungs-Sendungen zu 30 Originalen, 24 mit künftigen Terminen.  3 Sendungen sind nur
  per Show-Typ („counts as repeat“) Wiederholung, ohne „Repeat of“ - die kann das Widget keinem Original zuordnen
  (dort „Repeat of“ setzen).  Alte Rebroadcast-Instanzen: 0.  Gleichnamige Sendungen fasst `?show=Name` schon heute
  zusammen.
- Umfang: `_fetchShowInstances` nimmt die Sendungen mit `repeat_of_show_id` = Original dazu (Ketten B→A, C→B
  rekursiv; Kreise verbietet schon das Formular), jede Zeile trägt `repeat`; Template + JS zeigen ein Kennzeichen
  (Text einstellbar, Standard „Repeat“, übersetzt).  Schalter unter Widgets → Next/Latest Shows (Standard aus)
  und `?repeats=0|1` je iframe.  Keine Migration (cc_pref).  ~5 Dateien, ~150 Zeilen, Texte de/fr/es,
  Handbuch ×4; ~3 h.
- Offen zur Wahl: nur „Next“ (Empfehlung: vergangene Wiederholungstermine sind derselbe Inhalt noch einmal,
  mit Nachhör-Link doppelt) oder auch „Latest“.
- Risiko gering: Standard aus, bestehende Einbettungen unverändert.  `limit` zählt Original + Wiederholung
  zusammen (bei 4 also ggf. nur 2 Originaltermine) - in der Hilfe erwähnen.
- Empfehlung: Go.  Vorbedingung: Go + Wahl Next/Latest.

## 🟢 GEBAUT Latest Shows: Link zur Episode im RASTAREWIND-Player (§23.175, 2026-12-18)
Operator-Wunsch: Sind Episoden einer Sendung in RASTAREWIND abrufbar, verlinkt das Widget sie im Player auf der
Nachhör-Seite der Website.
- **Gebaut 2026-12-18** (Go „selbes Fenster“, §23.175, e917e005, ARCHITECTURE 0.205): *Catch-up page (RASTAREWIND)* +
  *Catch-up link text* unter Widgets → Next/Latest Shows, Link `<Seite>#e=<id>` mit `target="_top"`, nur
  Episoden, die RASTAREWIND vollständig hat (Fensterbeginn bis `delivered_until`), `?rewind=0`.  Die Adresse
  steht nur in cc_pref.  Nachhör-Seite vom Operator eingetragen 2026-12-18.  **Fund 2026-12-18:** auf der Website
  stand das iframe mit `sandbox=""` → Klick ohne Wirkung; Operator hat die Sandbox entfernt, Link funktioniert
  (Handbuch ×4 Fehlerbehebung ergänzt).  Auch die Next-Shows-Einbettung einer zweiten Sendungsseite trägt
  `sandbox=""` (keine Aktualisierung/Höhe dort).  **Offen:** Rest der Abnahme TEST_PLAN A2.46.
  Sendungsfilter (`#s=<show_id>`) bleibt eine Anfrage an RASTAREWIND.
- Machbar je Episode: Der RASTAREWIND-Player (auch eingebettet per `embed.js`) liest `#e=<Episoden-ID>&t=<Sekunde>`
  aus der Adresse der Seite und wählt die Episode (startet sie, wo der Browser es ohne Klick erlaubt).  Die
  Episoden-ID ist unsere `cc_show_instances.id` (Vertrag Abschnitt 7) → RASTATIME baut den Link selbst:
  `<Nachhör-Seite>#e=<id>`.
- Nicht machbar ohne RASTAREWIND: eine Ansicht „alle Episoden dieser Sendung“ - der Player kennt keinen
  Sendungsfilter.  Bräuchte z. B. `#s=<show_id>` im Player (Vertragsrevision h, Sache von RASTAREWIND).
- Abrufbar = Export aktiv, Episode beginnt im Fenster (heute + N Tage, `rewind_export_window_days`) und endet vor
  `delivered_until` (`rewind_export_state`).  Der JSON-Abruf des Widgets liefert die Links mit, so verschwindet
  ein Link, wenn die Episode aus dem Fenster fällt.
- Umfang: Instanz-ID mitladen, Prüfung je Zeile, Link (Text einstellbar, Standard „Listen again“, übersetzt) in
  Template + JS.  Neue Einstellung „Nachhör-Seite (URL)“ unter Widgets → Next/Latest Shows, Prüfung http/https;
  die Adresse gehört nicht in den Code.  `?rewind=0|1` je iframe.  ~6 Dateien, ~150 Zeilen, Texte de/fr/es,
  Handbuch ×4; ~3-4 h, zusammen mit den Wiederholungsterminen ~6 h (dieselben Dateien).
- Offen zur Wahl: Link öffnet im selben Fenster (`_top`, gleiche Website, Empfehlung) oder in neuem Tab.
- Risiko gering: hält RASTAREWIND kürzer vor als unser Fenster (Vertrag: mindestens so lang), zeigt der Player
  „nicht mehr verfügbar“.  Öffentlich wird nur die Episoden-ID, die in RASTAREWIND-Links ohnehin steht.
- Empfehlung: Go für Episoden-Links; Sendungsfilter als Anfrage an RASTAREWIND.  Vorbedingung: Go + Adresse der
  Nachhör-Seite.

## 🟢 GEBAUT Latest Shows: nur Episoden, die in RASTAREWIND abspielbar sind (§23.176, 2026-12-18)
- **Gebaut 2026-12-18** (Go „mit normaler Liste als Rückfall“, §23.176, ad341bd7, ARCHITECTURE 0.206): Checkbox *Only
  episodes playable in RASTAREWIND (Latest Shows)* + *Text when nothing can be heard again*, `?rewind=only|1|0`.
  Rückfall auf die normale Liste auch, wenn die Meldung des Exports älter als 2 h ist (Störung oder Nachliefern
  nach Vergrößern des Fensters - `delivered_until` springt dann auf die älteste offene Stunde zurück).  Probe
  grün (72 Prüfungen).  **Offen:** Apache-Neustart (.mo), Schalter oder `?rewind=only` setzen, Abnahme A2.47.
Operator-Wunsch: zusätzlich aktivierbar, dass Latest Shows nur vergangene Termine zeigt, die in RASTAREWIND noch
abspielbar sind.
- Machbar: dieselbe Prüfung wie beim Nachhör-Link (§23.175, `RewindExport::deliveredRange()`: Beginn ≥ 00:00
  Stationszeit minus `window_days`, Ende ≤ `delivered_until`), nur als Bedingung in der SQL-Abfrage statt je Zeile -
  `limit` zählt dann nur abspielbare Episoden.  Die laufende Episode fällt von selbst heraus.
- Stand 2026-12-18 (Fenster 7 Tage + heute): eine Wochensendung hat 1-2 abspielbare Episoden; von 404 Sendungen mit
  Episoden in den letzten 90 Tagen haben 111 gerade mindestens eine, 293 keine (seltener als wöchentlich, pausiert
  oder einmalig) - dort zeigt das Widget dann den Leertext.
- Umfang: Einstellung (Checkbox, Standard aus) + je iframe `?rewind=only` (bestehender Parameter: `0` keine Links,
  `1` Links, `only` nur abspielbare); eigener Leertext (Standard übersetzt „Zurzeit nichts zum Nachhören“), weil
  „Keine vergangenen Sendungen“ hier falsch wäre.  Kein JS-Umbau (Leertext kommt vom Server).  ~5 Dateien,
  ~100 Zeilen, Texte de/fr/es, Handbuch ×4, Probe; ~2 h.
- Offen zur Wahl: ohne Nachhör-Seite oder ohne bekannten Lieferstand (Export aus, Störung) → normale Liste
  (Empfehlung: das Widget wird nie wegen einer Export-Störung leer) oder Leertext.
- Risiko gering: Standard aus.  Eine gerade beendete Sendung erscheint erst, wenn ihre letzte Stunde geliefert ist
  (bis ~1 h später, bei 15-min-Teilung ~15 min); im normalen Modus sofort, ohne Link.
- Empfehlung: Go.  Vorbedingung: Go + Wahl Rückfall.

## 💡 Nachhör-Fenster 28 statt 7 Tage (Frage 2026-12-18)
Operator-Frage: Was passiert, wenn RASTAREWIND die letzten 28 Tage abspielbar hält?
- RASTATIME: Settings → Local Machine → Catch-up Export → *Window (days)* erlaubt 1-60.  Vorbedingung:
  24/7-Aufnahme *Delete after (days)* von heute 10 auf mindestens 29, sonst fehlen nach einer Störung Stunden
  (die Seite zeigt den Hinweis).  Platz auf dem Studio-PC bei 192 kbps: etwa 2,07 GB je Tag → ~60 GB statt ~21 GB.
- RASTAREWIND: muss mindestens 28 Tage aufheben (Vertrag: mindestens so lange wie unser Fenster) - ~60 GB statt
  ~17 GB; das entscheidet der RASTAREWIND-Betreiber.  Hebt RASTAREWIND kürzer auf, zeigen ältere Links „nicht
  mehr verfügbar“.  Der Datenauszug wächst mit (Episoden im Fenster heute 206, bei 28 Tagen ~780).
- Beim Umstellen: Nachliefern nur, was der 24/7-Ordner noch hat (bei 10 Tagen Aufbewahrung 3 Tage ≈ 6 GB, beim
  Upload-Limit 5000 kbit/s ≈ 3 h); der Rest füllt sich in drei Wochen von selbst.  Während des Nachlieferns
  meldet der Export `delivered_until` = älteste offene Stunde → Nachhör-Links verschwinden für diese Zeit, der
  Modus „nur abspielbare“ fällt auf die normale Liste zurück (§23.176).
- Wirkung auf die Widgets: Sendungen mit mindestens einer abspielbaren Episode 111 → 211 von 405; eine
  Wochensendung hätte 4-5 statt 1-2.
- Idee für später: Verfügbarkeit je Episode statt eines einzigen `delivered_until` (offene Stunden im Status
  melden), dann verschwinden die Links beim Nachliefern nicht.  Braucht eine Worker-Änderung.
- Vorbedingung: Zusage RASTAREWIND zur Aufbewahrung, Platz auf beiden Seiten, Go.

## 🟢 GEBAUT Next/Latest Shows: eigene Überschrift im Widget (Evaluierung 2026-12-18)
Operator-Wunsch: eine eigene Überschrift im Widget selbst (in Schrift, Größe und Farbe des Widgets), optional
aktivierbar.  Heute geht das nur als HTML-Überschrift auf der Website-Seite (Template-Stil, je Seite von Hand).
- Machbar ohne Umbau: Die Kopfzeile gibt es schon - sie zeigt den Sendungsnamen (Einstellung „Show the show name as
  heading“, Standard an, je iframe `?title=0|1`).  Nur ihr Text wird wählbar.
- Vorschlag: je Widget ein Textfeld unter Settings → Widgets → Next/Latest Shows (Next / Latest, je höchstens 60
  Zeichen), leer = Sendungsname wie bisher.  Platzhalter `{show}` setzt den Sendungsnamen ein (z. B. „Nächste
  Termine - {show}“).  Je iframe `?heading=` (URL-kodiert) überschreibt den Text; `title=0` blendet weiterhin jede
  Kopfzeile aus.  Die Checkbox heißt dann „Show a heading“.
- Wirkt auf alle bestehenden Einbettungen ohne Änderung der Website-Seiten.  Höhe unverändert (die Kopfzeile ist
  standardmäßig schon da); ein zu langer Text folgt `overflow` (Auslassungspunkte oder Laufschrift).
- Umfang: Preference, EmbedController, `shows-list.phtml`, `shows-list-widget.js` (Text bei der Aktualisierung),
  Formular + Einstellungsseite, Texte de/fr/es, Handbuch ×4, Probe; ~150 Zeilen, keine Migration, Apache-Neustart
  nur für die Übersetzungen; ~2-3 h.
- Risiko gering: leer = unverändert; der Text wird auf dem Server und im Skript als reiner Text eingesetzt, Länge
  begrenzt.  Ein Text gilt für alle Sendungsseiten (für Abweichungen `?heading=`).
- Offen zur Wahl: (1) nur Einstellung, (2) nur `?heading=`, (3) beides; Platzhalter `{show}` ja/nein.
- Empfehlung: Go für (3) mit `{show}`.  Vorbedingung: Go + Wahl.
- **Go 2026-12-18 für (3) mit `{show}`, gebaut (§23.177).**  Dazu auf Wunsch am selben Tag die Anzahl der
  Episoden je Widget als Einstellung (1-20, leer = 4 / 3, `?limit=` übersteuert).  Abnahme A2.48.  Hinweis: Auf
  dieser Station ist *Show a heading* aus - ohne den Schalter (oder `?title=1`) erscheint keine Kopfzeile.
