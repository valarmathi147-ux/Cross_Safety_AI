# ESP32 alert prototype
Parts: ESP32 dev board, red/yellow/green LEDs, 3 x 220-ohm resistors, active buzzer, breadboard, jumper wires.
Pins: green GPIO18, yellow GPIO19, red GPIO21, buzzer GPIO23. Connect LED cathodes to GND through suitable resistors. Use a transistor driver if buzzer current exceeds GPIO capability. Share GND. Send one newline-terminated state (`CLEAR`, `CAUTION`, `DANGER`, or `UNKNOWN`) over USB serial at 115200 baud.
This is a bench prototype only. Do not connect to roadside infrastructure without electrical protection, enclosure, watchdog, fault handling and engineering review.
