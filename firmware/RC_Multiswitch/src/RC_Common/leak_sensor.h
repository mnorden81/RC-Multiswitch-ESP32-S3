// leak_sensor.h - RC_Common: Leckagesensor an einem Zusatz-UART (seit 1.8.0)
//
// Rolle "Leck" (UROLE_LECK): der UART bleibt aus, seine Pins arbeiten als
// GPIO. Fuehler (z. B. Seeed Grove Water Sensor, Kammfuehler aus
// Streifenraster) an RX und GND, der +5V-Pin des Ports bleibt frei.
//   Versorgung 0 "Ohne VCC": interner Pull-up an RX (ca. 45 kOhm) nur
//                während der Messung, Fuehler-VCC frei.
//   Versorgung 1 "TX als VCC": Fuehler-VCC an TX, TX liefert 3,3 V nur
//                während der Messung (Grove: 1 MOhm Pull-up auf der Platine).
// Einmal pro Sekunde messen (50 ms bzw. 250 ms), danach liegen beide Pins
// auf LOW: der Fuehler ist spannungslos und korrodiert kaum. Entscheidung
// digital (LOW = nass), die Spannung wird nur auf ADC1-Pins zur Info gelesen.
// Alarm nach alarmSec nassen Messungen in Folge, Ende nach ebenso vielen
// trockenen. Telemetrie: CRSF-Temperatur-Frame (0x0D), Quelle teleId,
// Wert 1 = Alarm (0 / 100), Wert 2 = Fuehler gerade nass (0 / 100).
#ifndef RC_LEAK_SENSOR_H
#define RC_LEAK_SENSOR_H

#include <stdint.h>

struct LeakConfig {
    uint8_t mode;       // 0 ohne VCC, 1 TX als VCC
    uint8_t alarmSec;   // 1..30
    uint8_t teleId;     // 0..31, Quelle des Temperatur-Frames
};
static constexpr LeakConfig LEAK_DEFAULT = {0, 3, 5};
static constexpr const char* LEAK_MODE_OPTIONS = "Ohne VCC;TX als VCC";
void leakSanitize(LeakConfig& c);

#ifdef ARDUINO
class CRSF;
// Projekt: Einstellungen (live gelesen) vor uartPortsBegin() setzen
void     leakUseConfig(const LeakConfig* cfg);
// von uart_ports
void     leakInit(uint8_t rx, uint8_t tx);
void     leakUpdate();
void     leakTelemetry(CRSF& crsf);

bool     leakIsActive();
bool     leakWet();          // letzte Messung nass
bool     leakAlarm();        // Alarm (oder Test) aktiv
bool     leakTestActive();
int32_t  leakMilliVolts();   // -1 = kein ADC1-Pin
uint32_t leakAlarmCount();
uint8_t  leakWetCount();
void     leakTest(uint32_t ms);   // Test-Alarm fuer ms (0 = aus)
const char* leakStateText(); // "trocken", "nass", "LECK-ALARM", "TEST-ALARM", "aus"
#endif

#endif
