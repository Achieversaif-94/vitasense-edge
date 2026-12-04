import json
import random
import sys
import time
from datetime import datetime, timezone
import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC = "vitasense/vitals"
FAST = "--fast" in sys.argv
INTERVAL = 0.5 if FAST else 5

def generate_vitals():
    r = random.random()
    if r < 0.01:
        return {"bpm": 0.0, "spo2": 0.0, "temp": 0.0, "ecg": 0, "timestamp": datetime.now(timezone.utc).isoformat(), "anomaly": True}
    elif r < 0.05:
        return {"bpm": random.randint(140, 180), "spo2": random.uniform(85, 92), "temp": random.uniform(38.5, 40.0), "ecg": random.randint(1800, 2300), "timestamp": datetime.now(timezone.utc).isoformat(), "anomaly": True}
    else:
        return {"bpm": random.randint(65, 95), "spo2": random.uniform(95, 99), "temp": random.uniform(32.5, 34.5), "ecg": random.randint(1950, 2150), "timestamp": datetime.now(timezone.utc).isoformat(), "anomaly": False}

def main():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect(BROKER, PORT, 60)
    client.loop_start()
    print(f"Publishing to '{TOPIC}' every {INTERVAL}s. Ctrl+C to stop.")
    try:
        while True:
            v = generate_vitals()
            client.publish(TOPIC, json.dumps(v))
            tag = "ANOMALY" if v["anomaly"] else "normal "
            print(f"[{tag}] bpm={v['bpm']:>5}  spo2={v['spo2']:>4}  temp={v['temp']:>4}")
            time.sleep(INTERVAL)
    except KeyboardInterrupt:
        print("\nSimulator stopped.")
    finally:
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    main()
