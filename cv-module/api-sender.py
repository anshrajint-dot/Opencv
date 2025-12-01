"""
cv-module/api_sender.py
- send_count(room_id, count): POST to backend API
- publish_mqtt_count(room_id, count): publish to MQTT broker (if configured)
"""

import os
import requests
import json

API_BASE = os.environ.get("API_BASE", "http://localhost:5000/api")
API_TIMEOUT = float(os.environ.get("API_TIMEOUT", 3.0))
MQTT_ENABLED = os.environ.get("MQTT_ENABLED", "0") == "1"

def send_count(room_id: str, count: int):
    url = f"{API_BASE}/status/update"
    payload = {"roomId": room_id, "count": int(count)}
    try:
        r = requests.post(url, json=payload, timeout=API_TIMEOUT)
        if r.status_code == 200:
            print(f"[api_sender] sent {room_id} -> {count}")
        else:
            print(f"[api_sender] failed {r.status_code}: {r.text}")
    except Exception as e:
        print(f"[api_sender] exception sending count: {e}")

def publish_mqtt_count(room_id: str, count: int):
    """
    If MQTT enabled, import local mqtt_client and publish count.
    This keeps cv-module free of direct mqtt dependency at top-level.
    """
    if not MQTT_ENABLED:
        return
    try:
        # local import to avoid dependency if not used
        from mqtt_client import MQTTClient
        client = MQTTClient()
        topic = f"smartqueue/{room_id}/count"
        payload = json.dumps({"roomId": room_id, "count": int(count)})
        client.publish(topic, payload)
        client.disconnect()
        print(f"[api_sender] published mqtt {topic} -> {payload}")
    except Exception as e:
        print(f"[api_sender] mqtt publish failed: {e}")
