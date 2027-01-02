# Versionsgeschichte RC-Multiswitch (C3, S3, ESP32 Basis/TXRX)

Gleiche Firmware für alle Platinen, deshalb gleiche Versionsnummern in den Repos RC-Multiswitch-ESP32-C3, RC-Multiswitch-ESP32-S3 und (ab v5.00) ESP32-Multiswitch-Basis_Ziege-One. Die Version wird bei jeder Änderung erhöht, weil sie als CRSF „Parameter Version Number“ an den Sender geht. Neueste Version oben.

## v5.32 (RC_Common 1.15.2)
- **MKan-Adressen jetzt auch im Lua.** Im Ordner „Global“ gibt es die neuen Felder „MKan1 Adresse“ und „MKan2 Adresse“ (Aus oder 0 bis 20). Sie stellen dasselbe ein wie „MKan Gruppe 1/2 Adresse“ auf der Weboberfläche (Reiter RC-System) und sind wie dort nur bei CRSF zu sehen. Das ELRS-Lua zeigt sie am Ende des Ordners, nach „Platine“.
- Neue Lua-Feldnummern 62 und 63, alle anderen bleiben. Gespeicherte Einstellungen bleiben erhalten.
- Noch nicht auf Hardware getestet.

## v5.31 (RC_Common 1.15.2)
- **Fix: Im Lua stand unter „Ausgang-Quelle“ Kanal_L/Kanal_H oft weiter „Bit Nr“ statt „RC-Kanal Nr“ (und umgekehrt).** Die Funktion war richtig, nur die Beschriftung nicht: Die Firmware hat das Feld je nach Quelle umbenannt, das ELRS-Lua am Sender liest Feldnamen aber nur beim ersten Laden. Jetzt sind es zwei Felder, „Bit Nr“ (1–8, bei Einzelkanal, MKan1, MKan2) und „RC-Kanal Nr“ (1–16, bei Kanal_L, Kanal_H). Es ist immer nur das passende zu sehen, auch direkt nach dem Umstellen der Quelle.
- „Test“ steht dafür jetzt am Ende des Ordners „Ausgänge“. Die übrigen Lua-Feldnummern bleiben, Einstellungen bleiben erhalten.
- Noch nicht auf Hardware getestet.

## v5.30 (RC_Common 1.15.2)
- **Fix: Lua-Menü über Funk lief mit der vorigen Version langsam (RC_Common 1.15.2).** Die neue Sendebremse ließ bei Stau auch Pakete mit Lua-Anfragen aus, der Sender musste dann nachfragen. Pakete mit Lua, Kommandos oder Telemetrie haben jetzt Vorrang (bis 16 statt 6 offene Pakete), nur reine Kanal-Frames werden bei Stau ausgelassen.
- **Funk sendet jetzt mit 6 Mbit/s statt 1 Mbit/s** (wie schon der WM-Modus). Eine Zentrale schickt jedes Paket einzeln an jeden Teilnehmer, bei 4 Teilnehmern 400 Pakete pro Sekunde. Mit 1 Mbit/s war die Luft so voll, dass am D1 Mini rund 40 % davon ausfielen (Verlust-Anzeige beim Teilnehmer). Alle Teile empfangen jede Rate, ältere Firmware bleibt kompatibel. Die Reichweite ist etwas geringer, im Modell spielt das keine Rolle.
- Noch nicht auf Hardware getestet.

## v5.29 (RC_Common 1.15.1)
- **Fix: Funk (ESP-NOW) brach nach 1–2 Minuten dauerhaft ab, alle Sensoren gingen verloren (RC_Common 1.15.1).** Aufgefallen am RC-Modellbauer-Soundmodul (D1 Mini) als Zentrale: Nach einem kurzen Stau im Funkteil startete die Selbstheilung ESP-NOW neu, danach war die Warteschlange sofort wieder voll, und das Modul startete den Funk bis zu 8-mal pro Sekunde neu. Es kam nichts mehr durch, die Teilnehmer gingen in den Failsafe und die WebUI war kaum noch erreichbar.
- Jetzt sind höchstens 6 Pakete gleichzeitig unterwegs. Ist das Funkteil voll, wird ein Paket ausgelassen (das nächste Kanal-Frame kommt wenige ms später), das gilt nicht mehr als Fehler. Neu gestartet wird nur noch, wenn 2 s lang gar keine Quittung kommt oder 50 echte Sendefehler hintereinander auftreten, und höchstens einmal je 10 s.
- Das serielle Protokoll nennt beim ersten Sendefehler und bei jedem Neustart den genauen Fehler, offene Pakete und freien Speicher; `/api/funk` hat dazu `lasterr` und `txbusy`.
- Gleicher Funk-Code in allen Modulen mit Funk, deshalb überall mit dieser Version.
- Noch nicht auf Hardware getestet.

## v5.28 (RC_Common 1.15.0)
- **Fix: PWM-Festwert 200–207 ließ sich nicht einstellen.** Die Firmware merkte sich „MWprop“ als PWM-Wert 200–207. Ein Festwert in diesem Bereich (im Lua oder mit dem Schieber der Weboberfläche, der in 5er-Schritten auf 200 und 205 landet) schaltete den Ausgang deshalb unbemerkt auf MWprop um: Das Lua-Feld „PWM Festwert“ verschwand, der Ausgang blieb dauernd an und folgte MWprop. MWprop liegt jetzt auf 400–407, alle Festwerte 0–255 sind frei.
- Gespeicherte Einstellungen werden beim ersten Start einmal umgerechnet (MWprop bleibt MWprop). Konfigurationsdateien und Flash-Sicherungen älterer Versionen werden beim Import ebenso umgerechnet.
- Noch nicht auf Hardware getestet.

## v5.27 (RC_Common 1.15.0)
- **Neustart einheitlich (RC_Common 1.15.0).** Neue Taste „Modul neu starten“ im Reiter WLAN und neues Lua-Feld „Neustart“ (Nein/Jetzt, ID 60, wie beim CRSF-Router). Web, Lua, Firmware-Update und Werkseinstellung starten jetzt gleich neu: erst offene Einstellungen speichern, dann 0,5 s nach der Antwort neu starten.
- **WLAN bleibt nach einem Neustart an.** War das WLAN vor dem Neustart an (auch nur per BOOT-Taste, GPIO13, Lua oder Auto-WLAN), ist es danach sofort wieder an. Vorher war es nach „Jetzt neu starten“ oder einem Update aus, solange ein RC-Signal anlag, und die Seite fand das Modul nicht mehr. Nach Strom aus gilt wie bisher „Dauerhaft an“.
- Die Seite wartet nach einem Neustart oder Update, bis das Modul wieder antwortet, und lädt dann neu (vorher fest 5 bzw. 15 s).
- **WLAN-Jumper GPIO 13 auf „RC-Modellbauer D1“ auch im Betrieb.** Gesteckt (beim Start oder im Betrieb) = WLAN an. Im Betrieb abgezogen = die Einstellungen gelten wieder: bei „Dauerhaft an“ bleibt das WLAN an, sonst geht es aus und der Auto-Failsafe zählt neu. 0,5 s entprellt (RC_Common `WifiJumper`). Auf „Nachbau-TXRX-D1“ hat GPIO 13 keine Funktion mehr (vorher wirkte er dort beim Start).
- **WLAN-Werkseinstellung wie bei allen Modulen:** „Dauerhaft an“ ein, Auto-WLAN ohne RC-Signal aus (bisher ein). Gilt für neue Module und nach einer Werkseinstellung, gespeicherte Einstellungen bleiben.
- Noch nicht auf Hardware getestet.

## v5.26 (RC_Common 1.14.1)
- **Platinenwahl beim klassischen ESP32 neu benannt und ergänzt:** „Basis“ heißt jetzt **„RC-Modellbauer D1“** (ESP32-SBus-Switch von Ziege-One, Ausgänge GPIO 18–27, unverändert). Neu ist **„Nachbau-TXRX-D1“** für den Switch aus Nachbau-ZiegeOne-ESP32D1-Sound-Switch: RX/TX auf der Platine, Ausgang 1–8 = GPIO 33, 26, 18, 19, 23, 5, 25, 27, damit die Ausgänge von der Steckseite gelesen 1–8 von links nach rechts laufen. Die frühere Platine „TXRX“ entfällt; wer sie gespeichert hatte, hat jetzt „Nachbau-TXRX-D1“. Auswahl in der Weboberfläche (RC → Platine) oder im Lua „Platine (Neustart)“, wirkt nach Neustart.
- Noch nicht auf Hardware getestet.

## v5.25 (RC_Common 1.14.1)
- **Schwelle bei „Modul S8050“ ausgeblendet (RC_Common 1.14.1).** Beim roten Modul wirkt die Schwelle nicht (nass ab 0,1 V fest). Die Zeile „Schwelle“ ist dann in der Weboberfläche und im Lua-Menü ausgeblendet, bei den anderen Versorgungen bleibt sie wie bisher.
- Noch nicht auf Hardware getestet.

## v5.24 (RC_Common 1.14.0)
- **Zwei Leckagesensoren getrennt.** Die Rolle Leck geht jetzt an UART B und UART C gleichzeitig. Jeder Fühler hat eigene Einstellungen (Versorgung, Alarm nach, Schwelle, Telemetrie-ID) und meldet einen eigenen Alarm. Vorgabe Telemetrie-ID: UART B 5, UART C 6. Lua: UART B wie bisher Felder 42-47 („Leck B …“), UART C neu 54-59 („Leck C …“). WebUI: Blöcke „Leck UART B“ und „Leck UART C“, Diagnose zeigt beide.
- Die Leck-Aktion der Ausgänge wirkt, sobald einer der beiden Fühler Alarm meldet.
- **Weboberfläche wird gzip-komprimiert gesendet** (webui_gz.h, erzeugt von webui_gz.py im Sketch-Ordner). Das spart rund 55 KB Flash. Ohne diese Änderung passte der C3 mit esp32-Core 3.3.12 (Arduino IDE) nicht mehr in den Speicher. Nach Änderungen an der Seite in webui.h: `python3 webui_gz.py` im Sketch-Ordner ausführen.
- Update von einer Version mit einem Fühler: Die bisherigen Einstellungen bleiben bei dem UART, der Leck hatte. Der andere bekommt eine Kopie mit der nächsten Telemetrie-ID.
- **Neue Versorgung „Modul S8050“** für das rote Wassersensor-Modul (Anschlüsse S/+/−): S an RX, + an TX, − an GND. Trocken liegt S bei 0 V, nass ab 0,1 V meldet der Fühler Leck. Die Schwelle gilt in dieser Betriebsart nicht.
- Noch nicht auf Hardware getestet.

## v5.23 (RC_Common 1.12.2)
- **WLAN war nach dem Start immer sichtbar, auch bei „Dauerhaft an“ = aus.** Beim Start bereitete die Firmware das WLAN im AP-Betrieb vor (seit v2.00, damit der Webserver nicht abstürzt). Dabei startete der ESP32 aber sofort den zuletzt gespeicherten Zugang, obwohl das Modul sein WLAN für aus hielt. Deshalb schaltete es auch nichts wieder ab. Jetzt wird das WLAN beim Start nur im Empfangsbetrieb (STA, sendet nichts) vorbereitet. Der Zugang erscheint erst, wenn das WLAN wirklich eingeschaltet wird („Dauerhaft an“, Lua, BOOT-Taste, GPIO13 bei Basis/TXRX oder Auto-WLAN bei Signalverlust). ESP-NOW und Lua laufen unverändert.
- Nebenwirkung des Fehlers behoben: Beim WM-Master suchte das Modul den Kanal des Masters nie, weil es das WLAN für eingeschaltet hielt. Jetzt sucht es bei ausgeschaltetem WLAN wie in v5.22 beschrieben.
- Noch nicht auf Hardware getestet.

## v5.22 (RC_Common 1.12.2)
- **Funk ließ sich nach dem WM-Master nicht mehr sauber zurückstellen.** Die Bindephrase für den WM-Master galt nach dem Zurückstellen auch im eigenen Funk (Zentrale/Teilnehmer). Dann zählte statt der Kennung die UID aus der Phrase, und das Modul fand Zentrale oder CRSF-Link ohne Phrase nicht mehr. Jetzt sind beide Phrasen getrennt: Die Phrase im Modus WM-Master gilt nur dort, die optionale Phrase für Zentrale/Teilnehmer wird extra gespeichert. Das Feld „ELRS-Bindephrase“ und „Bindungs-UID“ im WebUI zeigen jeweils die Phrase der gewählten Betriebsart. Eine bisher gespeicherte Phrase bleibt die WM-Phrase; wer im eigenen Funk eine Phrase nutzte, trägt sie dort neu ein.
- **WM-Master: WLAN sprang mit der Kanalsuche mit.** Solange das Modul den WM-Master suchte, wechselte es alle 0,25 s den Funkkanal, und der WLAN-Zugang sprang mit (Handy/Laptop verloren die Verbindung, Einstellungen kamen nicht an). Jetzt sucht es nur bei ausgeschaltetem WLAN. Ist das WLAN an, bleibt es auf dem Startkanal, der dann zum Master passen muss (Vorgabe Kanal 1).
- **WM-Master ohne Bindephrase startet keinen Funk mehr.** Vorher liefen WLAN-Client und ESP-NOW trotzdem an (rund 47 KB Speicher) und CRSF über das Kabel war gesperrt. Jetzt nimmt das Modul CRSF über das Kabel, Lua und WebUI bleiben erreichbar (wie Sound-Basis v7.52).
- Noch nicht auf Hardware getestet.

## v5.21 (RC_Common 1.12.0)
- **RC-System „HoTT (SBUS)“ entfernt.** Im Einkanal-Modus „Normal“ fehlte bei HoTT die Umrechnung des Kanalwerts, die Ausgänge schalteten dadurch falsch (bei Knüppelmitte Ausgänge 6 bis 8 an). Da niemand HoTT nutzt und der genaue HoTT-Wertebereich nicht bekannt ist, fällt die Auswahl weg. FrSky, FlySky und ELRS (SBUS) sowie CRSF bleiben.
- War HoTT gespeichert, startet das Modul mit FrSky (SBUS). Die Nummern der anderen RC-Systeme bleiben gleich.
- Noch nicht auf Hardware getestet.

## v5.20 (RC_Common 1.12.0)
- **Eigener Funk optional mit Bindephrase (RC_Common 1.12.0):** Bei Zentrale und Teilnehmer kann jetzt statt der Fahrzeug-Kennung eine Bindephrase gelten (WebUI Funk, Feld „ELRS-Bindephrase“, „Löschen“ = wieder Kennung). Das Modul rechnet daraus die 6-Byte-UID (MD5 wie ELRS, dieselbe wie für den WM-Master) und sendet Paketkopf Version 2; es spricht dann nur mit Teilen mit derselben Phrase. Ohne Phrase bleibt alles wie bisher. Alle Teile eines Fahrzeugs gleich einstellen, auch den CRSF-Link (ab v0.6.0). Im Lua heißt die Kennung dann „Kennung (Phrase gilt)“. Host-Test `test_hdr_v2`.
- **WM-Master: auch Protokoll v6 (RC_Common 1.11.1):** Wilhelm Meier hat seinen ESP-NOW-Master am 25.12.2026 auf Protokoll v6 umgestellt (nicht kompatibel mit v5). Das Modul versteht jetzt v5 und v6 und antwortet in der Version des Masters, alte HR8E-Builds (v5) laufen weiter. Bei v6 hat der Master 3 Plätze für Module (0xD0 bis 0xD2), Platz 4 ist für seine PC-Bridge reserviert; Suchen „nur Steuer-Slaves“ und Abfragen an diesen Platz ignoriert das Modul. Host-Test `test_v6`, noch nicht mit einem v6-Master auf Hardware getestet.

## v5.19 (RC_Common 1.11.0)
- **Neu: Teilnehmer am ESP-NOW-Master von Wilhelm Meier (RC_Common 1.11.0):** RC-System 7 „CRSF aus WM-Master“ (Lua: Funk, Betrieb „Funk (WM-Master)“). Ein ELRS-Empfänger mit Wilhelms ELRS-Fork (`-DWMESPNOW`, Protokoll v5) ist selbst der Master und schickt Kanäle, Lua und Schaltbefehle per ESP-NOW direkt an das Modul, ohne Kabel und ohne CRSF-Link. Bis zu 4 Module je Master.
  - Im WebUI (Reiter RC-System, Karte Funk) die **ELRS-Bindephrase** wie beim Empfänger eintragen. Das Modul rechnet daraus die Bindungs-UID (MD5 wie ELRS) und speichert nur die UID.
  - Den WLAN-Kanal des Masters sucht das Modul selbst (Kanal 1 bis 13, Start mit dem eingestellten Kanal, Vorgabe beim Master ist Kanal 1). Solange jemand am WLAN des Moduls hängt, wird nicht gesucht.
  - Abfrage und Antwort laufen in einer eigenen Task: die Antwort geht 200 µs nach jeder Abfrage (alle 10 ms) raus. Meldet der Master „ELRS-Link weg“ oder kommt 100 ms nichts, gibt das Modul keine Kanäle mehr aus und geht in seinen Failsafe. Bleibt die Sende-Quittung 100 ms aus, startet ESP-NOW neu.
  - Reiter Funk zeigt Master, Platz (Alias 0xD0 bis 0xD3), Abfragen pro Sekunde, RSSI, ELRS-Link und UID. Lua „Verbindung“: „suche Master, K…“ bzw. „Platz 1 K1 ok“.
  - Rückkanal (Lua-Menü, Telemetrie) wie beim Teilnehmer abschaltbar. Frames an den Empfänger (0xEC) und die Platz-Aliase sind für Wilhelms eigene Slaves und werden verworfen; das Lua-Menü des Moduls erscheint unter seiner eigenen Adresse.
- Pilot 2 (nach dem ersten Test: Master gefunden, Anmeldung kam nie an): Funk sendet wie Wilhelms Master und Slaves mit 6 Mbit/s. Mit der Standardrate 1 Mbit/s war die Anmeldung zu lang für das 1,6-ms-Fenster des Masters. Reiter Funk zeigt beim Anmelden die Zahl der gesendeten Anmeldungen und verpassten Sendefenster.
- Verlust beim WM-Master aus den Folgenummern der Abfragen gezählt (vorher 100 minus Abfragen pro Sekunde; Wilhelms Master fragt aber etwas seltener als 100-mal ab, die Anzeige war zu hoch). Hardware-Test: bei 20 cm Abstand stabil und ohne Verzögerung, bei 1,5 m nur −81 dBm (WLAN-Antenne des Empfängers).
- Unser eigener Funk (Zentrale/Teilnehmer) bleibt unverändert. Host-Tests mit Paketen wie in Wilhelms `EspNowProtocol.cpp`. **Pilot, noch nicht auf Hardware getestet.**

## v5.18 (RC_Common 1.10.2)
- **WLAN bleibt am Windows-Laptop verbunden (RC_Common 1.10.2):** Das Modul meldet sich beim Verbinden nicht mehr als Router (DHCP ohne Gateway und DNS). Vorher trug Windows 10/11 das Modul als Weg ins Internet ein und trennte nach einigen Minuten, erst Neuverbinden half.
- **Kein langer Hänger mehr, wenn ein Gerät aus dem WLAN fällt:** Die Hauptseite wird mit 3 s Zeitlimit gesendet (vorher bis zu 17 s Stillstand, `errno 11` im Log).
- Gleicher Fix wie Sound-Basis v7.46, dort auf Hardware getestet. In diesem Modul noch nicht auf Hardware getestet.

## v5.17 (RC_Common 1.10.1)
- **Aufgeräumt (RC_Common 1.10.1), keine neue Funktion:** In der CRSF-Bibliothek rund 300 Zeilen ungenutzter Code und auskommentierte Debug-Ausgaben entfernt. Die S.Port-Datei heißt jetzt `sport_bus` statt `sport_lipo`, weil sie seit 1.9.0 den ganzen Bus abfragt.
- Hilfetext zu „LiPo Sensor 1/2“ und „LiPo Quelle“: die zwei Felder legen nur Pack 1 und Pack 2 fest, weitere FLVSS findet das Modul selbst (Pack 3 bis 6).
- Noch nicht auf Hardware getestet.

## v5.16 (RC_Common 1.10.0)
- **Funk schneller und robuster (RC_Common 1.10.0, Ideen aus Wilhelm Meiers ESP-NOW-Protokoll v5):**
  - **Bündel:** Mehrere CRSF-Frames (Kanäle, Telemetrie, Lua) fahren in einem Funkpaket. Ein Kanal-Frame schickt sofort, sonst nach spätestens 3 ms. Ältere Gegenstellen (vor RC_Common 1.10.0 bzw. CRSF-Link vor v0.5.0) bekommen weiter ein Paket je Frame, alles bleibt kompatibel.
  - **ELRS-Link-Status:** Als Zentrale wertet das Modul die Link-Statistik des Empfängers aus und schickt mit, ob der ELRS-Link steht. Als Teilnehmer gibt es bei „ELRS-Link weg“ keine Kanäle mehr aus und geht sofort in seinen Failsafe. Ohne Link-Statistik (kein ELRS) bleibt alles wie bisher.
  - **Selbstheilung:** 200 ms ohne Sende-Quittung oder 50 Sendefehler hintereinander = ESP-NOW-Neustart.
  - `/api/funk` zeigt `elrs` (0 unbekannt, 1 steht, 2 weg), `restarts`, Bündel raus/rein und je Gegenstelle `bundle`.
- Ohne Funk-Rolle ändert sich nichts. Noch nicht auf Hardware getestet.

## v5.15 (RC_Common 1.9.3)
- **S.Port wie bei FrSky (aus der Sound-Basis v7.40–v7.43):** Das Modul pollt jede ID, die am S.Port-Bus antwortet, nicht mehr nur die zwei LiPo-IDs. Mehrere Sensoren an einer Leitung funktionieren wie an einem FrSky-Empfänger.
- **Bis zu 6 LiPo-Sensoren:** „LiPo Sensor 1/2“ bleiben Pack 1/2, jeder weitere FLVSS mit eigener ID bekommt einen eigenen Pack mit eigener Zellen-Quelle (Basis + Pack-Nummer).
- **Weitere Sensoren:** S.Port-GPS (Position, Höhe, Geschwindigkeit, Kurs, Satelliten; Vorrang vor einem NMEA-GPS), Vario, FAS (Spannung, Strom, Tank), Drehzahl, Temperatur T1/T2 (Quelle 10), Fahrtmesser. Telemetrie reihum, höchstens 2 Frames je 100 ms.
- **Fix Lua-Menü (CRSF_ESP32 1.2.3):** Ordner werden in Chunks gesendet. Ein großer Ordner passte nicht ins 64-Byte-Paket und führte in der Sound-Basis zur Neustart-Schleife beim Laden des Lua.
- Debug-Seite: LiPo-Packs mit ID, weitere S.Port-Werte und Bus-Scan unter UART B/C.
- In der Sound-Basis auf Hardware getestet (2 FLVSS + GPS-Koordinator an einer Leitung). Im Multiswitch noch nicht auf Hardware getestet.

## v5.14 (RC_Common 1.8.1)
- **Alte Reste entfernt:** Kartentitel ohne alte Versionshinweise („WLAN dauerhaft aktiv (empfohlen, NEU v2.02)“, „WLAN jetzt (NEU v2.00)“, „Firmware-Update (OTA, NEU v2.00)“, „CRSF-Diagnose (NEU v2.00)“, Text „v4.06:“ bei der Flash-Sicherung). Leere JavaScript-Funktion `saveRc()` und der alte IP-Alias `AP_IP_STR` entfernt.
- Funktion, API und Lua-Menü unverändert. Noch nicht auf Hardware getestet.

## v5.13 (RC_Common 1.8.1)
- **Fix Lua-Menü (RC_Common 1.8.1):** Die Auswahlfelder „LiPo Sensor 1/2“ (28 Physical IDs) ergeben eine 320 Byte lange Antwort, der Puffer in CRSF_ESP32 hatte nur 256 Byte. Bei jedem Laden des Lua-Menüs schrieb die Firmware über das Pufferende und zerstörte Speicher, auch wenn die Felder ausgeblendet waren (seit RC_Common 1.6.0). Folgen z. B. beim CRSF-Router: „WLAN jetzt“ zeigte „ID 2 (A1)“ statt Ein/Aus, WLAN ging nicht an. Puffer jetzt 512 Byte mit Längenprüfung, INFO-Felder auf 64 Byte begrenzt, Host-Test mit den echten LiPo-Optionen.
- Auf Hardware getestet (13.12.2026).

## v5.12 (RC_Common 1.8.0)
- Failsafe je Ausgang: bei Signalverlust Aus (Werkseinstellung, wie bisher), Halten (letzter Zustand mit Blinken und PWM), An, Blinken langsam (500/500 ms), Blinken schnell (100/100 ms) oder Blitz (100/900 ms), jeweils mit eigenem PWM-Wert. Gilt für alle Platinen (C3, S3, Basis, TXRX). Idee aus ESP32-SBus-Switch V0.81 von Der RC-Modellbauer, hier zusätzlich mit Blinken.
- Leck-Aktion je Ausgang (wenn ein UART die Rolle Leck hat): Keine Wirkung (Werkseinstellung), An (z. B. Lenzpumpe), Blinken langsam/schnell, Blitz (z. B. Warnlicht) oder Aus (z. B. Motor-Relais), mit eigenem PWM-Wert. Wirkt immer, auch ohne Signal, und hat Vorrang vor dem Failsafe. Nach dem Trocknen läuft sie den Nachlauf weiter (alle Ausgänge, 0–250 s, Werkseinstellung 30 s). Der 10-s-Testalarm löst sie ebenfalls aus. Reihenfolge: Test-Schalter > Leck > Failsafe > Normalbetrieb.
- PWM-Quelle „RC-Kanal 1–16“ in Web-UI (alle drei Konfigurationen) und Lua (PWM Modus „RC-Kanal“ + Feld „PWM Kanal“) wählbar: Helligkeit folgt einem Poti/Schieber, ein- und ausgeschaltet wird weiter über die Kanal-Quelle. Der Wert wird jetzt auf 0–255 begrenzt (vorher ergab das CRSF-Minimum 172 fast volle Helligkeit).
- SBUS: ohne Frames gilt das Signal jetzt nach 1 s als weg (vorher 10 s). Das Failsafe-Bit wirkt wie bisher sofort, CRSF bleibt bei 2 s.
- Lua neu: 48 „PWM Kanal“, 49 „Failsafe“, 50 „Failsafe PWM“, 51 „Bei Leck“, 52 „Leck PWM“ (Ordner Ausgaenge), 53 „Leck Nachlauf“ (Ordner UART B/C). Nicht passende Felder werden ausgeblendet. NVS `fsm0-7`, `fsv0-7`, `lkm0-7`, `lkv0-7`, `lknl`; Export/Import der Konfiguration nimmt sie mit.
- Auf Hardware getestet (13.12.2026).

## v5.11 (RC_Common 1.8.0)
- Leckagesensor und Firmware-Update gemeinsam in RC_Common 1.8.0 zusammengefasst, damit alle Module (Multiswitch, Multiswitch-Sound, Sound Mini, Sound-Basis, CRSF-Router S3) gleich arbeiten: NVS, Lua-Felder 42–47, Web-Einstellungen und Status kommen aus `leak_sensor.*`, die Zeilen der Web-UI aus `/rc_common.js`. Bedienung und Feldnummern wie v5.10.
- Die Sperre „Firmware-Update läuft“ mit Erfolgsmeldung steckt jetzt im gemeinsamen OTA-Upload (`rcOtaUpload`), die Größe des App-Bereichs meldet das Modul selbst.
- Hardwaretest v5.09/v5.10 (S3, UART C, Grove Water Sensor, Sprudelwasser): trocken ca. 3,1 V, nass 0,7–1,9 V, Alarm erkannt.

## v5.10 (RC_Common 1.8.0)
- Leckagesensor: neue Einstellung „Leck Schwelle“ (Digital, 1,0 / 1,5 / 2,0 / 2,5 / 3,0 V, Werkseinstellung 2,5 V). Auf Pins mit ADC (S3: UART C, RX = GPIO1) gilt der Fühler als nass, sobald die Spannung unter der Schwelle liegt. Grund: Hardwaretest mit Grove Water Sensor ohne VCC zeigte im Wasser 1,85 V, digital noch „trocken“ (trocken 3,15 V). Auf Pins ohne ADC und bei „Digital“ entscheidet wie bisher der Logikpegel.
- Lua Feld 47 „Leck Schwelle“, Web-UI Karte „UART B/C“, NVS `lkthr`.
- Web-UI Firmware-Update (OTA) wie im Multiswitch-Sound: Während des Uploads sperrt ein Hinweis „Firmware-Update läuft“ die ganze Seite, Statusabfragen ruhen. Danach „Update erfolgreich“, die Seite lädt nach 15 s neu. Ein Komplett-Image (merged.bin) wird vorher abgewiesen.
- Testversion. Hardwaretest v5.09 (S3, UART C, Grove, Sprudelwasser): Alarm mit „TX als VCC“ (692 mV) und „Ohne VCC“ (1070 mV) erkannt.

## v5.09 (RC_Common 1.8.0, Test)
- Web-UI: „Leck Status“ im Reiter RC-System aktualisiert sich jetzt jede Sekunde (vorher nur, solange der Reiter Debug offen war). Ist die Rolle Leck gewählt, aber noch nicht aktiv, steht dort „aus - Neustart noetig“.
- Testversion, noch nicht auf Hardware getestet.

## v5.08 (RC_Common 1.8.0)
- UART B/C: neue Rolle „Leck“ für einen Leckagesensor (Wasserfühler, z. B. Seeed Grove Water Sensor). Fühler-Signal an RX, GND an GND, der +5V-Pin des Ports bleibt frei. Versorgung „Ohne VCC“ (interner Pull-up, Fühler-VCC frei) oder „TX als VCC“ (Fühler-VCC an TX, empfindlicher). Messung 1× pro Sekunde, danach ist der Fühler spannungslos.
- Alarm nach einstellbaren 1–30 s nass (Werkseinstellung 3 s), Ende nach ebenso langer Trockenheit. Telemetrie als CRSF-Temperatur-Frame, Quelle „Leck Telemetrie ID“ (Werkseinstellung 5): Wert 1 = Alarm (0/100), Wert 2 = gerade nass (0/100).
- Lua: Ordner „UART B/C“, Felder 42–46 (Versorgung, Alarm nach, Telemetrie ID, Status, Test), nur sichtbar bei Rolle Leck. Web-UI: Karte „UART B/C“ und Diagnose. NVS `lkmode lksec lktid`.
- Testversion, noch nicht auf Hardware getestet.

## v5.07 (RC_Common 1.7.0)
- Werkseinstellung neu, gleich in allen Modulen: Der Reset löscht alle Einstellungen (Ausgänge, Adressen, Gruppen, UART B/C, WLAN, Gerätename, Funk-Kopplung, LED-Farbfolge) und startet das Modul neu. Die Platine (C3/S3/Basis/TXRX) und die Flash-Backups bleiben erhalten.
- Vorher legt das Modul eine Rückhol-Kopie der Einstellungen an. „Letzten Reset rückgängig“ (Web) bzw. Lua „Reset rueckgaengig“ spielt sie zurück.
- Web-UI: Reiter WiFi, Karte „Werkseinstellungen“ mit Rückfrage im Fenster (`/api/factory`, `/api/factory/reset`, `/api/factory/undo`). Der alte Aufruf `/api/reset` entfällt.
- Lua: neuer Ordner „Werkseinstellung“ (Felder 38–41). „Zuruecksetzen“ erst auf „Sicher?“ stellen, dann innerhalb von 10 s auf „JA, jetzt“.
- BOOT-Taster (C3/S3) zählt jetzt beim Loslassen: 2–5 s = WLAN an/aus (wie bisher, aber erst beim Loslassen), 10–15 s = Werkseinstellung, über 15 s = nichts. Die LED zeigt beim Halten blau (WLAN), rot blinkend (weiter halten), rot (jetzt loslassen). Basis/TXRX hat keinen BOOT-Taster, dort Web und Lua.
- Noch nicht auf Hardware getestet.

## v5.06 (RC_Common 1.6.0)
- LiPo-Sensoren (FrSky FLVSS/MLVSS an UART B/C mit Rolle S.Port) einstellbar: „LiPo Sensor 1“ und „LiPo Sensor 2“ wählen die Physical ID (ID 1–28, Werkseinstellung ID 2 = A1 und ID 3 = 22), „LiPo Quelle“ die Nummer der Zellspannungen im Sender (1+2 bis 15+16, Werkseinstellung 1+2). Haben mehrere Module LiPo-Sensoren, bekommt jedes Modul eine eigene Quelle, sonst überschreiben sich die Werte im Sender. Vorher waren die IDs fest A1/22 und jedes Modul sendete als Quelle 1 und 2.
- Lua: Ordner „UART B/C“, Felder 35–37, nur sichtbar, wenn ein Port S.Port ist. Web-UI: Reiter RC-System, Karte „UART B/C“. Wirkt sofort, ohne Neustart. NVS `spid0 spid1 spsrc`, auch im Export/Import.
- Noch nicht auf Hardware getestet.

## v5.05 (RC_Common 1.5.2)
- Lua-Menü kürzer: statt acht Ordnern „Ausgang 1“ bis „Ausgang 8“ mit je 9 Feldern gibt es einen Ordner „Ausgaenge“. Oben wählt „Ausgang Nr“ (1–8) den Ausgang, darunter stehen Name, Quelle, Nr, Blink, AN, AUS, PWM Modus, Festwert und Test für diesen Ausgang. Gleiches Prinzip wie der Ordner „Sounds“ in den Soundmodulen. 34 statt 95 Lua-Felder, das Menü lädt deutlich schneller.
- Neue Feldnummern: Ausgaenge 5–15, WLAN 16–19, UART B/C 20–24, LED Farbfolge 25, Platine 26, Funk 27–34. Gespeicherte Einstellungen bleiben erhalten (NVS unverändert); der Sender lädt das Menü nach dem Update neu.
- Web-UI unverändert.

## v5.04 (RC_Common 1.5.2)
- Hardware-Test 19.11.2026 bestanden: Multiswitch S3 als Funk-Teilnehmer mit ESP32_ESP-NOW_CRSF-Link v0.2.1 am Empfänger. Kanäle, Lua-Menü und WM-Widget bei jeder Modul-Adresse laufen über Funk.
- Diagnose WM-Adresse: Reiter „Debug“ zeigt „WM-Befehle empfangen“ und den letzten Befehl (Ziel, Quelle, Code, Befehl, Adresse im Befehl, eigene Adresse, übernommen ja/nein). Damit ist sichtbar, welche Adresse das Widget wirklich schickt. Schaltverhalten unverändert.

## v5.03 (RC_Common 1.5.2)
- Fix: WM-Befehle vom Widget schalten wieder bei jeder Modul-Adresse. Seit v4.00 wurden CRSF-Kommandos nur angenommen, wenn sie an die eigene CRSF-Adresse (0xC0 + Modul-Adresse) gingen; das Widget schickt an eine feste Zieladresse, deshalb ging nur Adresse 0. Jetzt wie in der Ziege-One-Firmware: jedes Kommando wird angenommen, gefiltert nach WM-Code und Modul-Adresse im Befehl.
- Hardware-Test Funk-Teilnehmer mit ESP32_ESP-NOW_CRSF-Link am Empfänger: Kanäle, WM und Lua-Antworten laufen über Funk (fehlendes Lua lag an einem Wackelkontakt der Link-Ader zum Empfänger).

## v5.02 (RC_Common 1.5.1)
- Fehlersuche Funk-Teilnehmer: Lua-Menü erscheint nicht, obwohl Pings ankommen. Reiter „Funk“ zeigt jetzt Gesamtzähler (Antworten in den Funk, gesendet, geschriebene Bytes, verworfen ohne Gegenstelle / Rückkanal aus / Rahmenfehler), Reiter „Debug“ zusätzlich „DEVICE_INFO gesendet“.
- Fix: Eine in der Web-UI geänderte Modul-Adresse gilt sofort auch als CRSF-Geräteadresse (Lua, WM-Befehle an 0xC0 + Adresse) und im Funk-Ping. Vorher erst nach einem Neustart, über Lua ging es schon sofort.

## v5.01 (RC_Common 1.5.0)
- Neu: **Funk** (ESP-NOW, aus der Funk-Brücke v0.1.9). Module ohne Kabel zum Empfänger bekommen CRSF per Funk. RC-System 5 = „CRSF + Funk senden (Zentrale)“: das Modul am Empfänger funkt alles vom Kabel weiter. RC-System 6 = „CRSF aus Funk (Teilnehmer)“: Kanäle, Lua und Telemetrie laufen über Funk, UART A bleibt frei. Pro Fahrzeug eine Zentrale und bis zu 8 Teilnehmer, eine Funk-Brücke kann an jeder Seite stehen. Noch nicht auf Hardware getestet.
- Einstellungen: Fahrzeug-Kennung (1–255), Funkkanal (1–13), Sendeleistung (2–20 dBm, Vorgabe 20), bei der Zentrale „Kanäle alle“ (Vorgabe 10 ms), beim Teilnehmer „Rückkanal“ (Lua/Telemetrie, Vorgabe an). Web-UI Reiter RC-System, Karte „Funk“, oder Lua-Ordner „Funk“ (Felder 88–95). Wirken nach Neustart. NVS `fkid fkch fkpwr fkrate fkback`.
- Web-UI: neuer Reiter „Funk“ mit Ampel, Gegenstellen (Rolle, CRSF-Adresse, Pakete/s, Verlust, RSSI, Aussetzer) und Zählern, Zeile in der Übersicht. `/api/funk`, `/api/funk/reset`.
- Failsafe wie bei abgezogenem Kabel: ohne Funk-Daten nach 2 s alle Ausgänge aus.
- Zweite Zentrale mit derselben Kennung: gelber Doppelblitz. Gegenstelle mit derselben CRSF-Adresse: blauer Doppelblitz.
- Mit Funk läuft das WLAN auf dem Funkkanal (ein Funkteil für beides).

## v5.00
- Eine Firmware für alle vier Platinen: C3, S3 und neu der klassische ESP32 mit den Platinen **Basis** (ESP32 D1 Mini) und **TXRX** aus ESP32-Multiswitch-Basis_Ziege-One. Ersetzt dort MultiSwitch_ESP32_V3 und MultiSwitch_ESP32_TXRX (v3.17); V2 bleibt unverändert.
- Der Chip wird beim Kompilieren erkannt (Board „ESP32 Dev Module“ für Basis/TXRX). Basis oder TXRX wählt man zur Laufzeit: Web-UI Reiter RC-System, Karte „Platine“, oder Lua Global > „Platine (Neustart)“ (Feld 87, NVS `board`, Vorgabe Basis). Die Ausgangspins wechseln nach einem Neustart. Werkseinstellungen lassen die Platine unverändert.
- Basis/TXRX wie bis v3.17: CRSF/SBUS auf GPIO16/17 (UART2), Status-LED GPIO2, GPIO13 beim Start auf GND = WLAN an. Kein BOOT-Taster (der D1 Mini hat nur Reset), WLAN wie bisher über GPIO13, Web-UI oder Lua. Neu dazu: Lua-Menü mit Ordneransicht, Einstellungs-Backup im Flash. UART B/C sind auf diesen Platinen nicht herausgeführt und werden ausgeblendet.
- Version in Web-UI und Lua mit Platine, z. B. „v5.00 TXRX“. Karte „Platine“ zeigt Pins, LED und WLAN-Start der aktiven Platine.
- Gespeicherte Einstellungen aus v3.17 bleiben erhalten (gleicher NVS-Bereich `msw`). CI baut zusätzlich das ESP32-Image.

## v4.11
- Baut mit esp32-Core 3.3.x (Arduino IDE): `BOOT_PIN` heißt jetzt `BOOT_BTN_PIN`, weil der neue Core `BOOT_PIN` selbst definiert. CI baut zusätzlich mit 3.3.12.

## v4.10 (RC_Common 1.4.0)
- Status-LED (S3) mit demselben Farbschema wie alle Module: grün langsam = OK, rot schnell = Failsafe / kein RC-Link, rot Aufblitzen = kein Signal (vorher aus), blau Doppelblitz = doppelte Moduladresse, violett statt grün/rot = WLAN an.
- Neu: Lua Global > „LED Farbfolge“ (Feld 86, NVS `ledrgb`), RGB (S3-Zero, Vorgabe) oder GRB. Beim C3 ausgeblendet.
- BOOT-Taster 2 s halten (vorher 3 s) schaltet das WLAN.

## v4.09 (RC_Common 1.3.0)
- Fix: lange Lua-Auswahlfelder (Ausgang-Quelle, UART-Baudrate) kommen Chunk für Chunk, das ELRS-Lua zeigt sie jetzt vollständig.
- Ordnernamen zeigen den aktuellen Wert, z. B. „Ausgang 1 (Kanal_L 5)“.
- Felder ohne Wirkung werden ausgeblendet (Feld-IDs bleiben).

## v4.08
- Lua: „PWM Festwert“ bleibt bei MWprop ein gesperrtes Zahlenfeld statt Info-Feld (sonst erst nach Verlassen des Menüs einstellbar).

## v4.07
- Werkseinstellung RC-System jetzt 4 = CRSF (vorher FrSky SBUS). Gespeicherte Einstellungen bleiben.
- Fix: Lua-Feld „Version“ zeigte fest „v4.05“.

## v4.06 (RC_Common 1.2.0)
- Neu: Einstellungs-Backup im Flash (Tab WLAN, „Konfiguration sichern“), die letzten 5 Backups bleiben.
- Automatisches Backup vor jedem Import und Firmware-Update (die letzten 3 bleiben).
- Braucht ein Partitionsschema mit SPIFFS („Default 4MB with spiffs“).

## v4.05 (RC_Common 1.1.0)
- Gemeinsamer Code aller ESP32-Module in `src/RC_Common/` (CRSF-Bibliothek 1.1.0 mit Router, UART-Rollen, S.Port, GPS, Lua-Menü als Tabelle, NVS, WLAN-Failsafe, Status-LED, OTA). Eigene Kopien `crsf_esp32.*`, `sport_lipo.*`, `gps_speed.*` entfallen.
- Fix: Command-CRC (0xBA) laut Spezifikation.
- UART B/C: neue Rolle „Raw“ und Baudrate je UART (Lua-Felder 84/85, Feld 84 war „GPS Baud“). Rollennummern 0 Aus, 1 CRSF, 2 S.Port, 3 GPS, 4 Raw.
- Neu: Baudrate „Auto“ für GPS (sucht 9600–115200, stellt das GPS auf 115200 Baud / 10 Hz).
- NVS: gemeinsame Schlüssel (`wip`, `madr`, `wfauto`, `wftmo`, `wfalways`, `u1role`, `u1baud`, `u2role`, `u2baud`), alte Werte werden einmalig übernommen.

## v4.04
- Neu: Rolle von UART B (C3/S3) und UART C (S3) wählbar: Aus, CRSF (Modulkette), S.Port (FLVSS/MLVSS) oder GPS. Lua-Ordner „UART B/C“ und Web-UI.
- Bei CRSF gehen Zellspannungen und GPS alle 100 ms als Telemetrie an den Empfänger.
- Neue Bibliothek TinyGPSPlus, neue NVS-Schlüssel `pbrole`, `pcrole`, `gpsbaud`.

## v4.03
- Fix: SBUS-Zeitlimit. Kommen 10 s keine SBUS-Frames, gilt das Signal als weg und die Ausgänge gehen aus.

## v4.02
- Fix: CRSF-Link-Statistik (Frame 0x14) war um ein Byte verschoben, die LED zeigte bei Empfängern mit einer Antenne fälschlich „kein RC-Link“.

## v4.01
- Neu: BOOT-Taster lang drücken schaltet den WLAN-AP um.
- Neu: CRSF-Router für Modulketten über UART B/C (A → B/C alles außer Extended-Frames an die eigene Adresse, B/C → A alles, nie B ↔ C). Jedes Modul ist über Lua einzeln erreichbar („Name@Adresse“).
- Neu: doppelte Moduladresse wird erkannt (Doppelblitz, Warnung im Debug-Tab).
- Fix: CRSF-Parser verlor Frames, die über zwei Loop-Durchläufe verteilt ankamen.

## v4.00
- Neue Platinen ESP32-C3 SuperMini und ESP32-S3-Zero, `board_config.h` erkennt den Chip.
- CRSF und SBUS beide auf UART A (CN1), Debug über USB-CDC.
- WifiPin GPIO13 entfällt. C3: Ausgang 7/8 nur digital (6 LEDC-Kanäle).
- Status-LED: S3 WS2812, C3 ohne LED.

## Vorgeschichte (ESP32-MultiSwitch V3, Repo ESP32-Multiswitch-Basis_Ziege-One)

RC-Multiswitch v4.00 ist von ESP32-MultiSwitch V3 v3.12 abgezweigt. Die wichtigsten Schritte davor:

- **v3.12:** CRSF „Parameter Version Number“ im DEVICE_INFO enthält die Firmware-Version (vorher fest 0).
- **v3.10:** bis zu 3 Konfigurationen je Ausgang (Priorität 1 > 2 > 3), Konfig 2/3 nur in der Web-UI.
- **v3.00:** MKan-Gruppen: 2 zusätzliche 8-Bit-Kanalquellen (MKan1/MKan2, Ausgang_Kanal 80–95).
- **v2.00:** CRSF-Diagnosezähler, Konfiguration als JSON exportieren/importieren, WLAN-Auto-Failsafe, Firmware-Update per WLAN (OTA).
- **v0.14:** MWprop aus ESP32-RC-Sound übernommen, CRSF-Einkanal-Timeout 2000 ms.

Ausführliche Liste der V2/V3-Versionen: CHANGELOG.md im Repo ESP32-Multiswitch-Basis_Ziege-One.
