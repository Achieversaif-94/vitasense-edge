# VitaSense Edge Gateway

**Real-Time Biomedical IoT & Edge Gateway Anomaly Detection**

VitaSense is an end-to-end biomedical pipeline. It ingests derived vital signs (BPM, SpO2, Temperature) over MQTT, processes them through a Dockerized time-series database, and runs on-device ONNX inference at the **Edge Gateway** level (Laptop/Raspberry Pi) for real-time anomaly detection.

![Grafana Dashboard](docs/images/grafana-dashboard.png)

## 🏗️ Architecture

    [ ESP32 Sensors (or Simulator) ]  --(MQTT)-->  [ Mosquitto Broker ] 
                                                          |
                                                          v
                                              [ Python Edge Gateway ]  <-- ONNX Inference
                                                          |
                                                          v
                                               [ InfluxDB ] --> [ Grafana ]

*(Note: Standard ONNX Runtime is too large for an ESP32. The ESP32 acts as a telemetry forwarder, while the Edge Gateway runs the ML inference.)*

## ✨ Features

- **Data Ingestion:** Ingests telemetry (BPM, SpO2, Surface Temp) over MQTT. Streams derived features rather than raw 250Hz ECG waveforms (which would violate Nyquist limits at 5s intervals).
- **Edge Gateway Inference:** Scikit-learn `IsolationForest` exported to ONNX for low-latency inference on the gateway node.
- **Sensor Dropout Handling:** The model is trained to recognize realistic real-world faults (e.g., sensor dropout, skin temp vs core temp).
- **Live Visualization:** Grafana dashboard displaying real-time vitals and ONNX anomaly scores.

## 🛠️ Tech Stack
- **IoT:** MQTT, Eclipse Mosquitto
- **Data:** Python 3, InfluxDB 2.7, Docker
- **ML:** Scikit-learn, ONNX Runtime
- **UI:** Grafana 10.4

## 🚀 Quick Start

**1. Start Infrastructure**
```bash
docker compose up -d
```

**2. Install Dependencies**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**3. Run Pipeline (2 terminals)**
```powershell
# Terminal A
python consumer\mqtt_to_influx.py

# Terminal B
python simulator\publish_fake_vitals.py
```

**4. View Dashboard**
Navigate to `http://localhost:3001`. 
*(Note: Default Grafana credentials in `.env` are for LOCAL DEVELOPMENT ONLY. Do not use in production.)*
