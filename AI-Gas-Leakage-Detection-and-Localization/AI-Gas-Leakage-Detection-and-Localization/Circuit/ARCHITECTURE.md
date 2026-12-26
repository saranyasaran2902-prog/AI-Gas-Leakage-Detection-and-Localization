# System architecture

```mermaid
flowchart LR
  S1[Zone 1 sensor] --> E[ESP32 acquisition]
  S2[Zone 2 sensor] --> E
  S3[Zone 3 sensor] --> E
  S4[Zone 4 sensor] --> E
  E --> D[Timestamped CSV data]
  D --> P[Python preprocessing]
  P --> M[Trained classifier]
  M --> L[Likely source zone]
```

## Example signal connections
- Zone 1 analog output -> GPIO32
- Zone 2 analog output -> GPIO33
- Zone 3 analog output -> GPIO34
- Zone 4 analog output -> GPIO35
- Sensor grounds and ESP32 ground -> common ground

This is an example only. Check the exact ESP32 board, ADC restrictions, sensor module output voltage, power requirements, and datasheets before wiring. Do not power sensor heaters from an unsuitable ESP32 pin.
