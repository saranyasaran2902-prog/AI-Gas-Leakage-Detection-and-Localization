# Real sensor data collection guide

The repository's `synthetic_demo_dataset.csv` is generated sample data for checking that the scripts run. It is not experimental evidence.

For a meaningful dataset:
1. Use a safe, approved calibration/test facility and a qualified supervisor. Never intentionally release flammable or toxic gas in an occupied space.
2. Record baseline readings for all four zones after the sensor warm-up period.
3. Run repeated, controlled tests with a known source zone and approved calibration gas/test equipment.
4. Record timestamp, four readings, source-zone label, sensor IDs, temperature/humidity if available, warm-up time, and test-session ID.
5. Repeat across different sessions and conditions.
6. Split training and test data by session/day, not just random adjacent rows, to estimate generalization.
7. Keep raw data unchanged; document any filtering, normalization, or calibration.

CSV minimum columns: `timestamp,zone_1,zone_2,zone_3,zone_4,label`.
Allowed labels in the starter pipeline: `Z1`, `Z2`, `Z3`, `Z4`, `NO_LEAK`.
