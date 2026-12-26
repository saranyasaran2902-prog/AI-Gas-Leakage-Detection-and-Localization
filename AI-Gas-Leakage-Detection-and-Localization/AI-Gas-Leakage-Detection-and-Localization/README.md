# AI-Based Gas Leakage Localization System

An ESP32-based, four-zone gas-sensing prototype with a Python machine-learning workflow for estimating the zone closest to a detected gas event.

> **Project status:** Starter repository. The Arduino sketch is a configurable hardware template. The included CSV is **synthetic demonstration data**, not measured sensor data. Train and validate with readings from your actual sensors before making any safety or industrial claims.

## Project idea
Four sensor nodes/zones collect gas-sensor readings. A Python model uses the relative sensor response across zones to estimate the likely source zone. The system is intended as a research prototype for industrial monitoring and localization.

## Repository contents
- `Arduino/` — ESP32 sketch for four analog sensor channels and serial CSV output.
- `AI-ML/` — data preparation, model training, and prediction scripts.
- `Dataset/` — clearly labelled synthetic example dataset and collection instructions.
- `Documentation/` — project overview, methodology, limitations, and report outline.
- `Circuit/` — connection notes and a Mermaid architecture diagram.
- `Results/` — placeholder for your real evaluation outputs.

## Hardware (example configuration)
- ESP32 development board
- Four gas-sensor modules with analog outputs (for example, MQ-series modules suitable for the target gas)
- Stable regulated power supply appropriate to each sensor module
- Common ground between ESP32 and sensor signal circuits

**Important:** MQ-series sensors are broad-response, require warm-up and calibration, and are not selective industrial safety instruments. Confirm sensor compatibility, voltage levels, ventilation, enclosure, and electrical safety before connecting hardware. Do not connect a 5 V analog output directly to an ESP32 ADC pin unless the signal is safely scaled to the ESP32's permitted input range.

## Quick start

### 1. Arduino
1. Open `Arduino/gas_localization_esp32.ino` in Arduino IDE.
2. Install/select the ESP32 board support package.
3. Confirm the four ADC pins and sensor interface voltage in the sketch.
4. Upload and open Serial Monitor at **115200 baud**.
5. Allow sensors to warm up and calibrate according to their datasheets. Do not interpret raw ADC counts as ppm.

### 2. Python
```bash
cd AI-ML
python -m pip install -r requirements.txt
python train_model.py --data ../Dataset/synthetic_demo_dataset.csv
python predict.py --readings 900,1600,700,500
```
The example command demonstrates the pipeline only. Its output is not a validated leak location.

### 3. Collect real data
Follow `Dataset/DATA_COLLECTION.md`. Replace or supplement the synthetic dataset with labelled measurements collected safely under a documented test protocol. Keep training and test sessions separate to avoid data leakage.

## CSV format
`timestamp,zone_1,zone_2,zone_3,zone_4,label`

- `zone_1` ... `zone_4`: raw ADC readings or consistently calibrated features.
- `label`: known source zone (`Z1` ... `Z4`) or `NO_LEAK`.
- Record baseline, test conditions, sensor warm-up time, sensor IDs, and environmental conditions separately.

## Safety and limitations
This is an educational/research prototype, **not a certified gas alarm, fire-and-gas system, or substitute for industrial safety equipment**. Do not test by releasing flammable/toxic gas. Use approved test procedures, qualified supervision, and appropriate certified detectors. A four-sensor pattern can suggest a nearest/most responsive zone but does not prove exact source location.

## Next steps
1. Replace demo data with measured, labelled data.
2. Calibrate each sensor and document its response characteristics.
3. Evaluate on held-out test sessions; report confusion matrix, per-class precision/recall, and limitations.
4. Add alarm/notification hardware only after electrical and safety review.
5. Update this README with actual test photos, circuit, measured results, and contributor details.

## License
MIT — see `LICENSE`.
