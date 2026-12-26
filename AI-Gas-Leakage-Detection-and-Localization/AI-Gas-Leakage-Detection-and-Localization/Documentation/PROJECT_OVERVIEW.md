# Project Overview

## Title
AI-Based Multi-Zone Gas Leakage Localization System

## Abstract
This project explores a four-zone gas-sensing prototype that uses sensor-response patterns to estimate the zone closest to a gas event. An ESP32 collects analog readings from four sensor channels and sends them as structured serial data. A Python machine-learning workflow prepares labelled readings, trains a baseline classifier, and predicts a likely source zone. The current repository provides a reproducible software and hardware starting point; real-world performance must be established using calibrated, safely collected experimental data.

## Problem statement
A single gas sensor may indicate the presence of a gas response but cannot provide spatial context. A distributed multi-zone arrangement can compare relative responses to estimate which monitored zone is most affected.

## Objectives
- Collect synchronized readings from four sensing zones.
- Organize labelled readings into a documented dataset.
- Train and evaluate a baseline classification model.
- Estimate the likely source zone from the four-zone response pattern.
- Document limitations and a path toward controlled validation.

## Methodology
1. Sensor acquisition: read four analog channels using ESP32.
2. Data logging: emit timestamped CSV rows.
3. Data preparation: check missing values, labels, and sensor consistency.
4. Model training: Random Forest baseline using four zone readings.
5. Evaluation: held-out testing and class-wise metrics.
6. Localization: predict the zone label for a new four-value reading.

## Limitations
Sensor cross-sensitivity, drift, airflow, temperature, humidity, placement, calibration, and response time can affect results. Four readings do not guarantee exact source localization. The baseline model is not a certified safety system.
