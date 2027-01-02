# RC-Multiswitch-ESP32-S3

RC-Multiswitch mit 8 Schaltkanaelen auf einem Waveshare ESP32-S3-Zero.

Frueher `CRSF-Multiswitch-ESP32-S3`. Der neue Name ist neutral, weil der Multiswitch neben CRSF auch SBUS (UART A) als Eingang versteht.

Gleiche Funktion wie die C3-Variante, aber mit dem ESP32-S3-Zero und einem dritten UART. Das PCB wurde vom C3-Layout uebernommen, die Leitungen am ESP32 sind neu verlegt. Fertige Firmware: [PiperPilot Web-Flasher](https://mnorden81.github.io/PiperPilot-Web-Flasher/) (Modul „RC-Multiswitch“).

Dokumente:
- [docs/Projektbeschreibung.docx](docs/Projektbeschreibung.docx): Projektbeschreibung
- [docs/Hardware-Beschreibung_C3_S3.docx](docs/Hardware-Beschreibung_C3_S3.docx): Hardware-Beschreibung C3 und S3 (Stecker, Kanalzuordnung, Stueckliste, Dimensionierung)
- [docs/Abnahmepruefung.md](docs/Abnahmepruefung.md): Abnahmepruefung (Pruefliste fuer ein fertig gebautes Modul)
- [docs/Firmware-Spezifikation.md](docs/Firmware-Spezifikation.md) (auch als DOCX): Firmware-Spezifikation (Basis V3, Router fuer Modulketten, BOOT-Taster, Status-LED)

## Projektvideo

[![Projektvideo: CRSF-Ökosystem für RC-Modelle (zum Abspielen anklicken)](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/raw/main/docs/video/projektvideo-vorschau.jpg)](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/blob/main/docs/video/CRSF-Oekosystem_Projektvorstellung.mp4)

Rund zwei Minuten Überblick über das ganze CRSF-Ökosystem: CRSF-Router, Multiswitch, Soundmodule, der ESP-NOW-CRSF-Link mit Funk in den Modulen und die Prüfstände für WebUI und Lua-Menü. Bild anklicken, dann startet das Video auf GitHub. Das Video liegt im Repo [RC-CRSF-Router-ESP32-S3](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/tree/main/docs/video), weil es alle Module gemeinsam zeigt.

## Firmware-Video

[![Firmware-Video Teil 1: RC-Multiswitch (zum Abspielen anklicken)](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/raw/main/docs/video/firmware/vorschau-teil1.jpg)](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/blob/main/docs/video/firmware/PiperPilot_Firmware_Teil1_RC-Multiswitch.mp4)

Teil 1 zeigt Weboberfläche und Lua-Menü des RC-Multiswitch mit Sprecher (ca. 2 Minuten): Ausgänge, Failsafe, RC-System, UART B/C, Funk und Lua. Alle sechs Teile der Reihe „PiperPilot Firmware im Überblick“ liegen im Repo [RC-CRSF-Router-ESP32-S3](https://github.com/mnorden81/RC-CRSF-Router-ESP32-S3/tree/main/docs/video/firmware).

## Testaufbau

[![Testaufbau: ELRS-Empfänger mit CRSF-Link, dazu vier Module drahtlos per ESP-NOW, alle im ELRS-Lua des Senders sichtbar](https://github.com/mnorden81/ESP32_ESP-NOW_CRSF-Link/raw/main/docs/testaufbau-funk.jpg)](https://github.com/mnorden81/ESP32_ESP-NOW_CRSF-Link#testaufbau)

Das ganze System auf dem Tisch: Am ELRS-Empfänger hängt ein [ESP32_ESP-NOW_CRSF-Link](https://github.com/mnorden81/ESP32_ESP-NOW_CRSF-Link) per Kabel. Zwei Multiswitch, ein Sound Mini und ein Multiswitch-Sound S3 empfangen per ESP-NOW-Funk, und alle fünf Geräte erscheinen im ELRS-Lua des Senders. Getestet am 01.12.2026.

## Funk mit Wilhelm Meiers ESP-NOW-Master (ab v5.19, Pilot)

Statt eines eigenen CRSF-Links kann das Modul direkt am **ESP-NOW-Master im ELRS-Empfänger** von Wilhelm Meier (wimalopaan) hängen. Der Empfänger läuft dann mit Wilhelms ELRS-Fork ([github.com/wimalopaan/ExpressLRS](https://github.com/wimalopaan/ExpressLRS), Zweig `wmextensions`, Build-Schalter `-DWMESPNOW`, Protokoll v5 oder v6) und schickt Kanäle, Lua-Menü und Schaltbefehle per ESP-NOW an bis zu 4 Module (v6: 3). Ab v5.20 versteht das Modul auch Protokoll v6 (Wilhelms Stand ab 25.12.2026) und antwortet in der Version des Masters; ein v6-Master hat 3 Plätze für Empfänger-Slaves (0xD0 bis 0xD2), der vierte ist für Wilhelms PC-Bridge reserviert. Kein Kabel zum Empfänger, kein zusätzlicher Link.

```
Sender (ELRS 4) ~~ ELRS ~~> Empfänger mit WM-Master ~~ ESP-NOW ~~> dieses Modul (Platz 1-4)
```

So einstellen:
1. RC-System „CRSF aus WM-Master (ESP-NOW v5/v6)“ wählen (WebUI Reiter RC-System, oder Lua: Funk → Betrieb „Funk (WM-Master)“).
2. Im WebUI die **ELRS-Bindephrase** eintragen, dieselbe wie bei Sender und Empfänger, und „Übernehmen“ drücken. Das Modul rechnet daraus die Bindungs-UID (wie ELRS) und speichert nur die UID.
3. Neu starten. Den WLAN-Kanal des Masters sucht das Modul selbst (Vorgabe beim Master: Kanal 1). Solange ein Handy oder PC am WLAN des Moduls hängt, wird nicht gesucht.

Der Reiter „Funk“ zeigt Platz (Alias 0xD0 bis 0xD3), Abfragen pro Sekunde, Verlust, RSSI und ob der Master einen ELRS-Link hat. Im Lua steht unter Funk → Verbindung zum Beispiel „Platz 1 K1 ok“. Meldet der Master „ELRS-Link weg“ oder kommt 100 ms nichts, geht das Modul in seinen Failsafe.

Hinweise aus dem Test am 24.12.2026 (HelloRadio HR8E als Master, Multiswitch S3): bei 20 cm Abstand stabil und ohne Verzögerung (RSSI −49 dBm, längste Lücke 24 ms). Bei 1,5 m nur −81 dBm, weil die WLAN-Antenne kleiner Empfänger schwach ist: Modul nah an den Empfänger legen oder die ESP-NOW-Leistung im ELRS-Lua erhöhen. Für das Menü „ESP-NOW“ im ELRS-Lua das `elrs.lua` aus Wilhelms Fork verwenden.

Auch der eigene Funk (Zentrale/Teilnehmer mit CRSF-Link) kann ab v5.20 statt der Fahrzeug-Kennung eine **Bindephrase** nutzen, zum Beispiel dieselbe wie bei ELRS. Dann bei allen Teilen dieselbe Phrase eintragen; „Löschen“ schaltet zurück auf die Kennung.

## Merkmale
- 8 Schaltkanaele ueber TBD62083APG (negativ) oder TBD62783APG (positiv), Kontroll-LED je Kanal
- UART A (Eingang), UART B und UART C mit waehlbarer Rolle: Modulkette (CRSF), S.Port-LiPo-Sensoren, GPS oder Raw, je mit eigener Baudrate. Bis zu zwei FLVSS je Modul, Physical ID und Zellen-Quelle per Lua und Web-UI einstellbar (ab v5.06)
- Versorgung des ESP32 aus +5 V des Empfaengers, Last getrennt mit 5-12 V
- Eigener THT-Footprint fuer den S3-Zero (nur 2x9 Header)

## Hardware (v0.4 (PCB vom C3 uebertragen))
Board: Waveshare ESP32-S3-Zero

- Lastspannung 5-12 V (VLOAD) an CN2 (XT30PW-M liegend), TVS-Diode P6KE18A als Schutz.
- Treiber TBD62083APG (DMOS, Nachfolger des ULN2803A, gleiche Pinbelegung; ein ULN2803A passt weiterhin in den Sockel), 8 Kanaele, max. 500 mA je Kanal, Summe aller Kanaele ca. 1,5 A. Spannungsabfall am Ausgang nur ca. 0,2-0,4 V statt ca. 1 V beim ULN2803A. Positiv schaltende Variante mit TBD62783APG siehe [hardware/README-hardware.md](hardware/README-hardware.md).
- R9-R16 (THT 1/4 W) zwischen Treiber-Ausgang und Stiftleiste J1: kein Wert vorgegeben, der Anwender legt sie passend zu Verbraucher und Lastspannung aus.
- R1-R8 und LED1-LED8 (3 mm) als Kontroll-LED je Kanal, vom Steuersignal Sn gegen GND. Werte legt der Anwender fest, eine Empfehlung ist auf der Platine aufgedruckt.
- Keine Pulldowns und keine Widerstaende in den UART-Leitungen. Der ESP32 wird aus +5 V von CN1 (BEC/Empfaenger) versorgt.

### Belegung
| Funktion | GPIO |
|---|---|
| S0..S7 | IO11, IO4, IO5, IO6, IO10, IO9, IO8, IO7 |
| UART A (CN1, Eingang) | TX IO43, RX IO44 (UART0) |
| UART B (J5) | TX IO13, RX IO12 |
| UART C (J6) | TX IO2, RX IO1 |
| Frei | IO3 (Strapping), IO14-IO16 (Loetpads) |

### Anschluesse
- CN1, J5, J6: UART A/B/C als JST PH 4 horizontal (S4B-PH-K, bedrahtet)
- CN2 Last 5-12 V (XT30PW-M liegend, XT30-Stecker wie am Akku)
- J1 Ausgaenge S0..S7

**Anleitung S.Port-Kabel (LiPo-Sensor FLVSS):** Pinbild, Kabel mit Diode 1N4148 und 10 kΩ nach GND, Einstellung in Lua und WebUI: [Anleitung öffnen](https://raw.githack.com/mnorden81/RC-Multiswitch-ESP32-S3/main/docs/sport-kabel.html) (Datei [`docs/sport-kabel.html`](docs/sport-kabel.html)).

### Hinweise
- UART A liegt auf UART0: beim Booten gibt das ROM ein Log auf IO43 aus.
- Empfehlung LED-Vorwiderstaende R1-R8 bei 3,3 V (ca. 5 mA, auch auf der Platine aufgedruckt): Rot/Gelb 270 R, Gruen 220 R, Blau/Weiss 56 R.
- Footprint ESP32-S3-Zero_THT: 2x9, 2,54 mm, Reihenabstand 15,24 mm. Vor dem Layout 1:1 am echten Board pruefen.

## Firmware (v5.12)
- Arduino-Sketch `firmware/RC_Multiswitch`, gleicher Quellcode fuer C3, S3 und den klassischen ESP32 (Platinen Basis/TXRX aus ESP32-Multiswitch-Basis_Ziege-One). Der Chip wird automatisch erkannt, Basis oder TXRX waehlt man in der Web-UI (Karte „Platine“) oder im Lua. Basis: MultiSwitch_ESP32_V3 v3.12.
- CRSF auf UART A (Werkseinstellung ab v4.07), wahlweise SBUS. UART B und UART C per Lua oder Web-UI auf Aus, CRSF (Modulkette), S.Port, GPS oder Raw einstellbar, mit eigener Baudrate je UART. Beim GPS sucht die Baudrate „Auto“ (Vorgabe) die Rate selbst und stellt das GPS auf 115200 Baud und 10 Hz um, wie bei Betaflight. In der Modulkette ist jedes Modul mit eigener Adresse ueber Lua einzeln einstellbar. Lua-Menü ab v5.05: ein Ordner „Ausgaenge“, oben „Ausgang Nr“ (1–8) wählen, darunter die Einstellungen dieses Ausgangs; Felder ohne Wirkung werden ausgeblendet.
- Funk ab v5.01 (ESP-NOW): RC-System „CRSF + Funk senden (Zentrale)“ am Modul, das am Empfänger hängt, und „CRSF aus Funk (Teilnehmer)“ an Modulen ohne Kabel zum Empfänger. Kanäle, Lua-Menü und Telemetrie laufen über Funk. Fahrzeug-Kennung und Funkkanal müssen überall gleich sein. Die Funk-Brücke (eigenes Repo ESP32_ESP-NOW_CRSF-Link) passt an jede Seite. Reiter „Funk“ in der Web-UI zeigt die Verbindungsqualität.
- Gemeinsame Basis aller ESP32-Module seit v4.05: `firmware/RC_Multiswitch/src/RC_Common/` (siehe deren README).
- BOOT-Taster 2–5 s halten und loslassen: WLAN-AP ein/aus. 10–15 s halten (LED rot) und loslassen: Werkseinstellung (ab v5.07). Status-LED nur beim S3, ab v4.10 mit denselben Farben wie alle Module (grün langsam = OK, rot schnell = Failsafe, rot Aufblitzen = kein Signal, blau Doppelblitz = Adresskonflikt, violett = WLAN an).
- Failsafe und Leck-Aktion je Ausgang (ab v5.12): bei Signalverlust Aus, Halten, An oder Blinken (langsam, schnell, Blitz) mit eigenem PWM-Wert. Mit Leckagesensor an UART B und/oder C (ab v5.24 zwei getrennte Fühler, auch rotes Modul S8050) kann jeder Ausgang bei Leck-Alarm z. B. die Lenzpumpe einschalten oder ein Warnlicht blinken lassen, auch ohne Signal und mit Nachlauf. PWM-Quelle wahlweise Festwert, MWprop (Widget) oder RC-Kanal 1–16 (Poti/Schieber).
- Tipp: Alle Module haben im WLAN dieselbe Adresse 192.168.1.1. Fehlen nach einem Update oder Modulwechsel Einstellungen in der Weboberfläche (z. B. die Leck-Zeilen), hat der Browser noch eine alte Datei zwischengespeichert: Seite mit **Strg+F5** neu laden.
- Werkseinstellung (ab v5.07): Web-UI Reiter WiFi, Lua-Ordner „Werkseinstellung“ oder BOOT-Taster 10–15 s. Löscht alle Einstellungen, Platine und Flash-Backups bleiben. Vorher entsteht eine Rückhol-Kopie, „Letzten Reset rückgängig“ holt sie zurück.
- Details und Bauanleitung: [firmware/README.md](firmware/README.md). Alle Versionen: [CHANGELOG.md](CHANGELOG.md).

## Firmware flashen

Es gibt vier Wege. Ein neues Modul wird einmal per USB geflasht (am einfachsten mit Weg 1), danach geht jedes Update bequem per WLAN (Weg 3).

| Weg | Braucht | Einstellungen im Modul |
|---|---|---|
| 1. PiperPilot Web-Flasher | nur Chrome oder Edge | bleiben erhalten (beim Installieren „nicht löschen“ wählen) |
| 2. Arduino IDE | Arduino IDE 2.x | bleiben erhalten |
| 3. Update per WLAN | Handy oder PC mit WLAN | bleiben erhalten |
| 4. Datei aus GitHub Actions + esptool-js | Chrome oder Edge, GitHub-Konto | werden **gelöscht** |

Der Sketch ist für C3, S3 und ESP32 (Basis/TXRX) derselbe, das Board wird automatisch erkannt. Für dieses Repo (Waveshare ESP32-S3-Zero) gilt das Artefakt `RC_Multiswitch-S3` und die Einstellungen unten.

### Weg 1: PiperPilot Web-Flasher (am einfachsten)

1. Modul mit einem USB-**Datenkabel** an den PC stecken (kein reines Ladekabel).
2. In **Chrome** oder **Edge** den [PiperPilot Web-Flasher](https://mnorden81.github.io/PiperPilot-Web-Flasher/) öffnen (Firefox geht nicht).
3. Bei **RC-Multiswitch** das Board **ESP32-S3** wählen, **Installieren** klicken und den COM-Port des Moduls wählen.
4. Fragt der Flasher, ob das Modul gelöscht werden soll („Erase device“), **nicht löschen** wählen: Einstellungen bleiben erhalten. Löschen setzt alles auf Werkseinstellung (bei einem neuen Modul egal).
5. Warten, bis die Installation fertig gemeldet wird. Fertig.

Der Web-Flasher bietet immer das [neueste freigegebene Release](https://github.com/mnorden81/RC-Multiswitch-ESP32-S3/releases/latest) an. Der Knopf **Vorschau** daneben zeigt Weboberfläche und Lua-Menü dieser Version im Browser. Findet der Flasher das Modul nicht: Modul mit der BOOT-Taste in den Flash-Modus bringen (siehe Weg 2, „Wenn das Hochladen nicht klappt“).

### Weg 2: Arduino IDE

**Einmalig einrichten**

1. Arduino IDE 2.x installieren (https://www.arduino.cc/en/software).
2. **Datei → Einstellungen → Zusätzliche Boardverwalter-URLs**: `https://espressif.github.io/arduino-esp32/package_esp32_index.json` eintragen.
3. **Werkzeuge → Board → Boardverwalter**: „esp32“ suchen, **esp32 von Espressif Systems** in Version **3.0.7** installieren.
4. **Werkzeuge → Bibliotheken verwalten**: **Bolder Flight Systems SBUS 8.1.4**, **TinyGPSPlus 1.0.3** suchen und in genau dieser Version installieren.
   Alles andere (z. B. `src/RC_Common/`) liegt schon im Sketch-Ordner.

**Flashen**

1. Repo herunterladen: oben auf GitHub **Code → Download ZIP**, entpacken (oder den vorhandenen Ordner nehmen).
2. In der Arduino IDE **Datei → Öffnen** und `firmware/RC_Multiswitch/RC_Multiswitch.ino` wählen.
3. Unter **Werkzeuge** einstellen:

   | Einstellung | Wert |
   |---|---|
   | Board | **ESP32S3 Dev Module** |
   | USB CDC On Boot | **Enabled** (Pflicht, sonst Abbruch mit Meldung) |
   | Flash Size | 4MB (32Mb) |
   | Partition Scheme | **Default 4MB with spiffs (1.2MB APP/1.5MB SPIFFS)** |
   | PSRAM | Disabled |
   | Erase All Flash Before Sketch Upload | **Disabled** (sonst sind die Einstellungen weg) |

4. ESP32-S3-Zero mit einem USB-C-**Datenkabel** an den PC stecken (kein reines Ladekabel). Ein Treiber ist unter Windows 10/11 nicht nötig. Dann unter **Werkzeuge → Port** den neuen COM-Port wählen.
5. Auf den Pfeil **Hochladen** klicken. Am Ende steht „Hard resetting via RTS pin…“.
6. Das Modul startet von selbst neu. Wenn nicht: USB-Kabel kurz abziehen und wieder einstecken.

**Wenn das Hochladen nicht klappt** („Failed to connect“ oder „No serial data received“): USB abziehen, die Taste **BOOT** gedrückt halten, USB wieder einstecken, BOOT loslassen. Das Modul ist jetzt im Flash-Modus. Unter **Werkzeuge → Port** ggf. den neuen COM-Port wählen und noch einmal **Hochladen**. Danach das USB-Kabel einmal abziehen und wieder einstecken.

### Weg 3: Update per WLAN (OTA)

1. Die Datei `RC_Multiswitch.ino.bin` besorgen: aus dem [neuesten Release](https://github.com/mnorden81/RC-Multiswitch-ESP32-S3/releases/latest) (Datei `esp32s3-app.bin`), aus Weg 4 (Schritte 1–4) oder in der Arduino IDE mit **Sketch → Kompilierte Binärdatei exportieren** (liegt dann im Sketch-Ordner unter `build/`). Nicht die `.merged.bin` nehmen.
2. WLAN des Moduls einschalten: BOOT-Taste 2–5 s halten und loslassen (oder Lua „WLAN“ bzw. automatisch nach 60 s ohne RC-Signal). Name **MultiSwitch**, Passwort `123456789` (falls nicht geändert).
3. Mit Handy oder PC in dieses WLAN gehen und im Browser http://192.168.1.1 öffnen.
4. Reiter **WiFi**, Karte **Firmware-Update (OTA)**: die `.bin`-Datei auswählen und hochladen. Das Modul startet danach neu, die Einstellungen bleiben erhalten.

Schlägt das Update fehl, läuft die alte Firmware einfach weiter. Das Modul beim Update am besten über den Empfänger/BEC versorgen, nicht nur über einen schwachen USB-Anschluss.

### Weg 4: Datei aus GitHub Actions (nur falls der Web-Flasher nicht geht)

GitHub baut die Firmware bei jeder Änderung automatisch (Workflow „Firmware bauen“).

1. Auf GitHub angemeldet sein (sonst gibt es keinen Download-Knopf).
2. In diesem Repo oben auf **Actions** klicken, links den Workflow **Firmware bauen** wählen.
3. Den obersten Lauf mit grünem Haken öffnen (Branch `main`).
4. Ganz unten unter **Artifacts** **RC_Multiswitch-S3** herunterladen und die ZIP-Datei entpacken. Darin liegen u. a. `RC_Multiswitch.ino.merged.bin` (Komplett-Image für USB) und `RC_Multiswitch.ino.bin` (nur für Weg 3).
   Steht dort nichts (Artefakte werden nach 90 Tagen gelöscht): rechts oben **Run workflow** → **Run workflow** klicken, nach ca. 3 Minuten ist ein neuer Lauf fertig.
5. ESP32-S3-Zero mit einem USB-C-**Datenkabel** an den PC stecken (kein reines Ladekabel). Ein Treiber ist unter Windows 10/11 nicht nötig.
6. In **Chrome** oder **Edge** die Seite https://espressif.github.io/esptool-js/ öffnen (Espressif-Web-Flasher, Firefox geht nicht).
7. **Connect** klicken und den COM-Port des Moduls wählen. Klappt das nicht: Baudrate oben auf `115200` stellen und das Modul mit der BOOT-Taste in den Flash-Modus bringen (siehe Weg 2, „Wenn das Hochladen nicht klappt“).
8. Unter **Flash Address** `0x0` eintragen, mit **Datei auswählen** die `.merged.bin` wählen, dann **Program** klicken.
9. Wenn unten „Leaving…“ steht, das USB-Kabel kurz abziehen und wieder einstecken. Fertig.

> **Achtung:** Das Komplett-Image überschreibt den ganzen Flash (4 MB). Alle Einstellungen und die Sicherungen im Flash sind danach weg. Vorher in der Weboberfläche die Einstellungen als Datei sichern (Karte **Konfiguration sichern/wiederherstellen** → „Als Datei exportieren“) und hinterher dort wieder importieren. Wer die Einstellungen behalten will, nimmt Weg 1, 2 oder 3.

## Ordner
- `hardware/`: KiCad-Projekt (Schaltplan, PCB, PDF, eigene Footprints, fp-lib-table). Entwurfsnotizen in [hardware/README-hardware.md](hardware/README-hardware.md). 3D-druckbares Gehaeuse in [hardware/gehaeuse/](hardware/gehaeuse/README.md).
- `firmware/`: Firmware v5.07 (Arduino-Sketch).
- `docs/`: Projektbeschreibung, Hardware-Beschreibung und Firmware-Spezifikation.

## Stand
- **Platine NEG (negativ schaltend) am 12.12.2026 aufgebaut und erfolgreich getestet.** Die POS-Variante ist noch nicht gebaut.
- Hardware: zwei KiCad-Projekte, NEG v0.4 (TBD62083APG, negativ schaltend) und POS v0.1 (TBD62783APG, positiv schaltend). ERC fuer NEG ohne Fehler (30.10.2026), Bestueckungsdruck am 10.12.2026 ueberarbeitet. Vor einer Bestellung die Gerber-Dateien neu exportieren.
- Firmware: v5.07 (Werkseinstellung, RC_Common 1.7.0), baut fuer C3, S3 und ESP32 (Basis/TXRX). v5.05 am 30.11.2026 auf dem S3 getestet, Funk-Teilnehmer am 19.11.2026. Platine NEG am 12.12.2026 erfolgreich getestet. Jede neue Version oben in der CHANGELOG.md wird beim Merge automatisch als Release fuer den Web-Flasher freigegeben.

## Offene Punkte
- DRC fuer NEG und POS in KiCad noch einmal nach dem neuen Bestueckungsdruck ausfuehren, Gerber neu exportieren
- Kette mit 2-3 Modulen testen (Abnahmepruefung), POS-Variante aufbauen und testen

## Prüfstand (WebUI und Lua im Browser)

In [`pruefstand/`](pruefstand/) liegt eine Seite, die die echte Weboberfläche und das Lua-Menü dieser Firmware im Browser zeigt (alle Varianten, Modul simuliert): [Prüfstand öffnen](https://raw.githack.com/mnorden81/RC-Multiswitch-ESP32-S3/main/pruefstand/pruefstand.html). Sie wird bei jeder Firmware-Änderung neu gebaut, die GitHub-Prüfung „Prüfstand" achtet darauf.
