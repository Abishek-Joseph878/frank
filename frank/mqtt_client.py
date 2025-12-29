import paho.mqtt.client as mqtt
import json
import requests

BROKER = "localhost"
TOPIC = "forest/sensors"

def on_message(client, userdata, msg):
    payload = json.loads(msg.payload.decode())

    requests.post(
        "http://localhost:8000/sensor-data",
        json=payload
    )

client = mqtt.Client()
client.connect(BROKER, 1883, 60)
client.subscribe(TOPIC)
client.on_message = on_message

print("📡 MQTT listener started")
client.loop_forever()
