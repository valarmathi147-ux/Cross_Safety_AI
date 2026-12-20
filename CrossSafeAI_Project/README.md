# CrossSafe AI
**Blind-Spot-Aware Safe Crossing Prediction System**

## Hackathon theme
Protecting Two-Wheeler Riders and Pedestrians.

## Problem
At unsignalized crossings, pedestrians may start crossing when an approaching vehicle is hidden by a parked vehicle, roadside obstruction, bend, or poor visibility. A simple pedestrian-presence detector does not answer the important question: is there enough safe time-gap to cross?

## Proposed proof of concept
CrossSafe AI is an edge-assisted crossing-risk demonstrator. It combines:
1. A camera/video input for pedestrian and vehicle observations (the included demo uses a transparent simulated scene; optional OpenCV video input is supported).
2. Vehicle approach speed and distance estimates supplied by the sensing layer.
3. Time-to-arrival and conservative safe-gap logic.
4. A local dashboard and warning output.
5. ESP32 firmware for LED/buzzer alerts (hardware is optional for the software demo).

**Important:** This repository is a prototype, not a certified road-control device. Do not deploy it on public roads or rely on it to decide when to cross. All values in the included simulation are illustrative. Field calibration, validated sensors, fail-safe engineering and controlled trials are required before any real-world use.

## Run
Python 3.10+
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app/main.py
```
Open http://127.0.0.1:5000

The demo dashboard runs with simulated observations. Press **Next scenario** to cycle through CLEAR, CAUTION and DANGER cases.

## Optional camera input
Install OpenCV (already listed). The current PoC deliberately separates visual detection from risk logic: camera detections are not treated as calibrated distance or speed. Connect a validated detector and calibrated range sensor before using real video for risk decisions.

## Risk logic
For each approaching vehicle:
- `TTA = distance_m / max(speed_mps, minimum_speed)`
- The minimum gap threshold is configurable and includes a conservative crossing-time allowance.
- DANGER: TTA below danger threshold; CAUTION: below caution threshold; otherwise CLEAR.
- A stale/missing sensor reading must produce UNKNOWN/CAUTION, never CLEAR.

## Hardware
See `hardware/README.md` and `hardware/esp32_alert.ino`. Firmware expects a risk state sent by a trusted local controller over serial. The included firmware is illustrative and must be bench-tested with LEDs/buzzer before integration.

## Files
- `app/main.py` – Flask dashboard and simulated risk engine
- `app/risk_engine.py` – testable time-to-arrival rules
- `hardware/esp32_alert.ino` – ESP32 alert output example
- `data/scenarios.json` – transparent demo scenarios
- `docs/validation_plan.md` – validation and limitations
- `docs/pitch_script.md` – suggested pitch narration

## Team
- Valarmathi S (CSE) – Team Leader; integration, product workflow and evaluation
- Varsha V (CSE) – software, risk engine and dashboard
- Nishanthi V (ECE) – sensor/ESP32 interface and alert hardware

## Attribution
Prototype code and demo scenarios created for this submission. Third-party dependencies are listed in requirements.txt. No external model or dataset is claimed. Replace illustrative values with measured, ethically collected and properly licensed data before reporting performance.
