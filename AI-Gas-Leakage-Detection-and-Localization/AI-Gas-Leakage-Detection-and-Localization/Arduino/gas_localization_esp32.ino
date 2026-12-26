/*
  Four-zone gas sensor data logger - ESP32
  Outputs CSV: millis,zone_1,zone_2,zone_3,zone_4

  IMPORTANT:
  - Confirm your exact ESP32 board ADC pins and input-voltage limits.
  - Never feed a 5 V analog signal directly into an ESP32 ADC.
  - Sensor warm-up/calibration is required. ADC values are NOT ppm.
  - This prototype is not a certified safety alarm.
*/

const int SENSOR_PINS[4] = {32, 33, 34, 35}; // Example ADC1 pins; verify for your board
const unsigned long SAMPLE_INTERVAL_MS = 1000;
unsigned long lastSample = 0;

void setup() {
  Serial.begin(115200);
  analogReadResolution(12); // Typical ESP32 range: 0..4095
  for (int i = 0; i < 4; i++) {
    pinMode(SENSOR_PINS[i], INPUT);
  }
  delay(500);
  Serial.println("timestamp_ms,zone_1,zone_2,zone_3,zone_4");
}

void loop() {
  unsigned long now = millis();
  if (now - lastSample >= SAMPLE_INTERVAL_MS) {
    lastSample = now;

    int readings[4];
    for (int i = 0; i < 4; i++) {
      readings[i] = analogRead(SENSOR_PINS[i]);
    }

    Serial.print(now);
    for (int i = 0; i < 4; i++) {
      Serial.print(",");
      Serial.print(readings[i]);
    }
    Serial.println();
  }
}
