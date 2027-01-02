# RC-Multiswitch-ESP32-S3 (v0.4, PCB vom C3 uebertragen)
Ein Multiswitch nach CRSF Multiswitch THT v1.1 mit Waveshare ESP32-S3-Zero, TBD62083APG (NEG) bzw. TBD62783APG (POS), 8 Kanaele.

- Last: 5-12V (VLOAD, XT30PW-M an CN2; TVS P6KE18A), max. 500mA je Kanal.
- R9-R16 (THT 1/4W) zwischen Treiber-Ausgang und Stiftleiste J1: kein Wert vorgegeben, der Anwender legt sie je Verbraucher aus, Leistung beachten. Zuordnung: R9 = Ausgang 1 ... R16 = Ausgang 8 (seit 2026-12-04, vorher umgekehrt).
- R1-R8 (Wert vom Anwender, Empfehlung auf der Platine) + LED1-8 (3mm): Kontroll-LED je Kanal, vom Steuersignal Sn gegen GND.
- Keine Pulldowns, keine Widerstaende in den UART-Leitungen. ESP32 wird aus +5V von CN1 versorgt. Adresse per Firmware/Web-UI/Lua.
- UART-Buchsen CN1, J5, J6 als JST PH 4 horizontal (S4B-PH-K, bedrahtet).

## XT30PW-M fuer die Lastversorgung (2027-01-02)
- CN2 ist jetzt ein XT30PW-M liegend (Footprint `Connector_AMASS:AMASS_XT30PW-M_1x02_P2.50mm_Horizontal`, LCSC C431092), gleiche Belegung wie auf der Multiswitch-Sound und der Sound-SD: Pad 1 = GND, Pad 2 = VLOAD. Die Steckseite ragt ca. 1,7 mm ueber den linken Platinenrand.
- Dafuer ist die Platine unten 5,5 mm laenger (S3 und C3 jetzt beide 66,52 x 56,1 mm, Unterkante y = 93,9). D1 (P6KE18A) sitzt direkt rechts neben dem Plus-Pad.
- Bahnen zu CN2 und D1 neu verlegt (VLOAD F.Cu 0,8/0,5 mm, GND B.Cu 0,5 mm, ESP-GND 0,3 mm), alles andere unveraendert. Gerber neu exportieren. Das Gehaeuse (hardware/gehaeuse/) ist angepasst.

## Belegung (nur Header-Pins des S3-Zero, laut Waveshare-Pinout)
Zuordnung so gewaehlt, dass die vorhandenen Leiterbahnen des C3-Layouts moeglichst passen:
- S0..S7 = IO11, IO4, IO5, IO6, IO10, IO9, IO8, IO7
- UART A (Eingang, CN1): TX=IO43, RX=IO44 (UART0; beim Booten kommt das ROM-Log auf IO43)
- UART B (J5): TX=IO13, RX=IO12
- UART C (J6): TX=IO2, RX=IO1
- Frei: IO3 (Strapping), IO14-IO16 (Loetpads), Rueckseitenpads

## PCB (aus dem C3-Layout uebertragen)
- Platine, Bauteilpositionen, Beschriftungen und alle Leiterbahnen ausser am ESP32 unveraendert uebernommen.
- U1 (ESP32-S3-Zero, 2x9) steht an derselben Stelle wie der C3 (Mittelpunkt), Pads neu belegt. Die Leiterbahnen an U1 sind in der PCB-Datei (Stand KiCad-ZIP 2026-10-15) neu verlegt: jeder belegte Pin hat eine Bahn mit passendem Netz. Grobe Pruefung per Skript ohne KiCad (2026-10-18): an U1 fehlt keine Verbindung, keine Kurzschluesse gefunden; offen erscheinen nur 3 Stellen an VLOAD/GND, vermutlich T-Abzweige mitten auf einer Bahn. Massgeblich ist der DRC in KiCad.
- J6 (UART C) ist neu, Platzierung unten rechts nur ein Vorschlag.
- ERC fuer NEG am 30.10.2026 ohne Fehler (nur Bibliotheks-Warnungen). Nach jeder Layout-Aenderung (zuletzt Bestueckungsdruck 10.12.2026) DRC erneut ausfuehren und Gerber neu exportieren. Footprint U1 am echten Board gegenpruefen.

## Symbol/Footprint
- Pad-Nummern: linke Reihe 1..9 von oben (5V, GND, 3V3, IO1..IO6), rechte Reihe 10..18 von oben (TX43, RX44, IO13..IO7), USB oben.
- Footprint `footprints.pretty/ESP32-S3-Zero_THT`: nur 2x9 Header, 2,54 mm Raster, Reihenabstand 15,24 mm (Waveshare-Wiki). Loetpads 14-16 und Rueckseitenpads sind nicht enthalten. Bindung per `fp-lib-table`.
- NEG-Platine am 12.12.2026 aufgebaut und erfolgreich getestet, Footprint passt.

## LED-Vorwiderstaende R1-R8 bei 3,3V (ca. 5mA, mittlere Helligkeit)
| Farbe | Uf typ. | R |
|---|---|---|
| Rot | 1,9V | 270R |
| Gelb | 2,0V | 270R |
| Gruen | 2,1V | 220R |
| Blau | 3,0V | 56R |
| Weiss | 3,0V | 56R |
Blau/Weiss: Uf streut stark, bei Bedarf am echten LED nachmessen. Dieselbe Tabelle steht als Hinweis im Schaltplan und ist als Aufdruck auf der Platine.

## Varianten negativ / positiv schaltend (Stand 2026-10-30)
Im Ordner `hardware` liegen zwei KiCad-Projekte (das fruehere Original-Projekt ist entfernt, es war elektrisch gleich mit NEG):
- `RC-Multiswitch-ESP32-S3-NEG`: negativ schaltend mit TBD62083APG (DMOS-Senkentreiber, Nachfolger des ULN2803A, gleiche Pinbelegung: Pin 9 GND, Pin 10 COM). Ein ULN2803A passt weiterhin in den Sockel. Verbraucher zwischen VLOAD (J1 gerade Pins, "+") und OUTn.
  - Spannungsabfall am Ausgang ca. 0,2-0,4 V statt ca. 1 V beim ULN2803A, dadurch deutlich weniger Waerme. Max. 500 mA je Kanal, Summe aller Kanaele max. ca. 1,5 A.
- `RC-Multiswitch-ESP32-S3-POS`: positiv schaltend mit TBD62783APG (DMOS-Quellentreiber, pinkompatibel zu UDN2981). Verbraucher zwischen OUTn (J1 ungerade Pins, "+") und GND (J1 gerade Pins, "-").
  - U2 Pin 9 = VCC an VLOAD, Pin 10 = GND (genau umgekehrt wie beim TBD62083APG/ULN2803A). NICHT mit ULN2803A oder TBD62083APG bestuecken.
  - Spannungsabfall am Ausgang nur ca. 0,2-0,5 V, daher auch mit VLOAD 5 V brauchbar. Max. 500 mA je Kanal, Summe aller Kanaele max. ca. 1,5 A.
  - Gegenueber NEG geaendert: Netze an U2 Pin 9/10 und an der J1-Schiene, drei Leiterbahnen an U2, Bestueckungsdruck an U2 und J1.
- In NEG sind UART B/C so beschriftet, wie Platine und Firmware sie belegen (UART B: TX=IO13, RX=IO12; UART C: TX=IO2, RX=IO1).
- Werte aus dem Datenblatt-Gedaechtnis, vor der Bestellung in den Datenblaettern von TBD62083APG und TBD62783APG pruefen. Noch nicht hardwaregetestet.
