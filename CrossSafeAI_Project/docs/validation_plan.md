# Validation plan and limitations
## Current status
Software proof-of-concept with simulated sensor values. No real-road trial, trained model, calibrated ranging sensor or measured accuracy is claimed.

## Validation stages
1. Bench test: verify LEDs/buzzer for all four states and power-loss behavior.
2. Recorded-data test: annotate pedestrian/vehicle tracks on consented, privacy-protected footage; compare estimated arrival time with measured ground truth.
3. Controlled closed-course test: use a trained safety supervisor, barriers and a test vehicle at low speed; never test among public traffic.
4. Robustness: test night, rain, glare, occlusion, mixed traffic and sensor dropouts.
5. Human factors: measure alert comprehension, false alarms, missed warnings and response time.

## Metrics
Time-to-arrival mean absolute error; danger-event recall; false-warning rate per hour; sensor uptime; alert latency; percentage of stale-data events safely marked UNKNOWN.

## Limitations
Camera-only distance/speed estimation is not reliable without calibration. A single roadside sensor may have occlusion and weather failures. The prototype does not control traffic signals and cannot guarantee a safe gap. The displayed CLEAR state is only a simulation output and never means a road is safe to cross.
