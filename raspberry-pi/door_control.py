"""
raspberry-pi/door_control.py
- Polls backend GET /api/status/:roomId
- When count becomes 0 (from >0), triggers open_door()
- Supports relay (GPIO) or servo (PWM)
- Environment variables:
    API_BASE (default http://localhost:5000/api)
    ROOM_ID (default room1)
    POLL_INTERVAL (sec, default 2)
    RELAY_PIN (BCM number, default 18)
    SERVO_PIN (BCM number, optional)
    TRIGGER_MODE = 'relay' or 'servo' (default 'relay')
"""

import os
import time
import requests

# Try to import RPi.GPIO; if not available we run simulation
try:
    import RPi.GPIO as GPIO
    HARDWARE = True
except Exception:
    HARDWARE = False
    GPIO = None

API_BASE = os.environ.get("API_BASE", "http://localhost:5000/api")
ROOM_ID = os.environ.get("ROOM_ID", "room1")
POLL_INTERVAL = float(os.environ.get("POLL_INTERVAL", 2.0))
RELAY_PIN = int(os.environ.get("RELAY_PIN", 18))
SERVO_PIN = int(os.environ.get("SERVO_PIN", 12))  # use if servo mode
TRIGGER_MODE = os.environ.get("TRIGGER_MODE", "relay")  # 'relay' or 'servo'
RELAY_ACTIVE_LOW = os.environ.get("RELAY_ACTIVE_LOW", "1") == "1"  # some modules active low

# GPIO setup
if HARDWARE:
    GPIO.setmode(GPIO.BCM)
    if TRIGGER_MODE == "relay":
        GPIO.setup(RELAY_PIN, GPIO.OUT)
        # set initial state to OFF depending on relay polarity
        if RELAY_ACTIVE_LOW:
            GPIO.output(RELAY_PIN, GPIO.HIGH)
        else:
            GPIO.output(RELAY_PIN, GPIO.LOW)
    elif TRIGGER_MODE == "servo":
        GPIO.setup(SERVO_PIN, GPIO.OUT)
        pwm = GPIO.PWM(SERVO_PIN, 50)  # 50Hz
        pwm.start(0)
else:
    print("RPi.GPIO not available — simulation mode. No hardware will be toggled.")

def get_status():
    url = f"{API_BASE}/status/{ROOM_ID}"
    try:
        r = requests.get(url, timeout=4)
        if r.status_code == 200:
            return r.json()
    except Exception as e:
        print(f"[door_control] error fetching status: {e}")
    return None

def trigger_relay_pulse(duration=1.0):
    print("[door_control] trigger_relay_pulse")
    if HARDWARE:
        # activate depending on active-low/high
        if RELAY_ACTIVE_LOW:
            GPIO.output(RELAY_PIN, GPIO.LOW)
            time.sleep(duration)
            GPIO.output(RELAY_PIN, GPIO.HIGH)
        else:
            GPIO.output(RELAY_PIN, GPIO.HIGH)
            time.sleep(duration)
            GPIO.output(RELAY_PIN, GPIO.LOW)
    else:
        print(f"[SIM] Relay pulse for {duration}s")

def move_servo(angle):
    # Convert angle to duty cycle (approx)
    duty = 2 + (angle / 18.0)
    if HARDWARE:
        pwm.ChangeDutyCycle(duty)
        time.sleep(0.8)
        pwm.ChangeDutyCycle(0)
    else:
        print(f"[SIM] Move servo to angle {angle} (duty {duty})")

def open_door():
    print("[door_control] Opening door")
    if TRIGGER_MODE == "relay":
        trigger_relay_pulse(duration=1.0)
    else:
        # servo to open angle then close
        move_servo(90)   # open position (adjust per hardware)
        time.sleep(1.5)
        move_servo(0)    # close after
    print("[door_control] Door triggered")

def close_cleanup():
    if HARDWARE:
        if TRIGGER_MODE == "servo":
            pwm.ChangeDutyCycle(0)
        GPIO.cleanup()

def main():
    last_count = None
    try:
        while True:
            status = get_status()
            if status:
                count = int(status.get("count", 0))
                print(f"[door_control] {ROOM_ID} count={count}")
                # trigger opening when room became free
                if count == 0 and (last_count is None or last_count > 0):
                    open_door()
                last_count = count
            else:
                print("[door_control] no status; retrying")
            time.sleep(POLL_INTERVAL)
    except KeyboardInterrupt:
        print("Stopped by user")
    finally:
        close_cleanup()

if __name__ == "__main__":
    main()
