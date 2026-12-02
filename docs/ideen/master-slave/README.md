# Idee: Master/Slave zwischen Schaltmodulen

**Stand:** Idee, nicht umgesetzt (02.12.2026). Die Firmware enthält nichts davon.

Vorbild ist die Master/Slave-Funktion im Schaltmodul von Wilhelm Meier
(wimalopaan/wmucpp, Kommando `InterModuleSlaveSet` 0x13). Ein Master meldet
den Ein/Aus-Zustand seiner 8 Ausgänge als CRSF-Rundruf, ein Slave übernimmt ihn
für ausgewählte Ausgänge, auch Blinken, Morse und Lauflicht.

## Seiten

- [Analyse mit Vor- und Nachteilen und Umsetzungsvorschlag](https://raw.githack.com/mnorden81/RC-Multiswitch-ESP32-S3/main/docs/ideen/master-slave/analyse.html)
- [Vorschau WebUI und Lua-Menü](https://raw.githack.com/mnorden81/RC-Multiswitch-ESP32-S3/main/docs/ideen/master-slave/vorschau-lua-web.html) (Prüfstand v5.05 mit den vorgeschlagenen Feldern, simuliert)

## Kurzfassung des Vorschlags

1. **RC_Common 1.6.0:** Router gibt Modul-Rundrufe (`0x32`, Ziel `0x00`, Bereich `0xA1`, Kommando `0x10`–`0x13`) an alle anderen Ports weiter, auch B ↔ C und Funk. Nicht nach oben zum Empfänger (Telemetrie bleibt frei).
2. **Multiswitch v5.10:** Lua-Ordner Global + 3 Felder (Master senden, Folgt Master, Master-Status), Ausgang-Quelle „Master“ (Ausgang_Kanal 100–107), Auffrischung jede Sekunde, Slave-Failsafe nach 3 s.
3. **Funk/CRSF-Link:** Zentrale reicht Rundrufe zwischen Teilnehmern weiter.
4. **Optional:** Multiswitch-Sound, Soundmodule als Slave.

Gleiches Paketformat wie bei Wilhelm, damit seine G030- und ESP32-Module mitspielen.
Lua lädt mit 37 statt 34 Feldern etwa 9 % länger, im Betrieb kein Unterschied.

`vorschau-aenderungen.py` sind die Probe-Änderungen, mit denen die Vorschau aus
v5.05 erzeugt wurde (nur als Ausgangspunkt, kein fertiger Code).

Offene Entscheidungen stehen am Ende der Analyse.
