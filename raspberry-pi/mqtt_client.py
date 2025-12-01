"""
raspberry-pi/mqtt_client.py
- Lightweight MQTT wrapper
- Settings via env:
    MQTT_BROKER, MQTT_PORT, MQTT_USER, MQTT_PASS
"""

import os
import json
import time
import paho.mqtt.client as mqtt

MQTT_BROKER = os.environ.get("MQTT_BROKER", "localhost")
MQTT_PORT = int(os.environ.get("MQTT_PORT", 1883))
MQTT_USER = os.environ.get("MQTT_USER", "")
MQTT_PASS = os.environ.get("MQTT_PASS", "")
MQTT_KEEPALIVE = 60

class MQTTClient:
    def __init__(self, client_id=None):
        self.client = mqtt.Client(client_id or f"smartqueue_{int(time.time())}")
        if MQTT_USER:
            self.client.username_pw_set(MQTT_USER, MQTT_PASS)
        self.client.connect(MQTT_BROKER, MQTT_PORT, MQTT_KEEPALIVE)

    def publish(self, topic, payload, qos=0, retain=False):
        if isinstance(payload, dict):
            payload = json.dumps(payload)
        self.client.publish(topic, payload, qos=qos, retain=retain)

    def subscribe(self, topic, on_message):
        def _on_message(client, userdata, msg):
            try:
                payload = msg.payload.decode("utf-8")
                on_message(msg.topic, payload)
            except Exception as e:
                print("[mqtt] message handling error:", e)
        self.client.on_message = _on_message
        self.client.subscribe(topic)
        self.client.loop_start()

    def loop_forever(self):
        self.client.loop_forever()

    def disconnect(self):
        try:
            self.client.loop_stop()
            self.client.disconnect()
        except Exception:
            pass
