# Smart Queue & Room Availability Management System

## Overview
Camera-based system to detect occupancy of a room and display status. Optionally automatically opens the door when the room becomes free.

## Repo Structure

smart-queue-system/
├── backend/ # Node/Express + MongoDB
├── frontend/ # React display
├── cv-module/ # Python OpenCV detector
├── raspberry-pi/ # Pi door control + MQTT helpers
├── docs/
└── README.md




## Quick Start (local/dev)
1. Start MongoDB (local)
2. Backend
   ```bash
   cd backend
   npm install
   # create .env with PORT and MONGO_URI
   node server.js
Frontend (display)

bash
Copy code
cd frontend
npm install
npm start
CV Module (camera machine)

bash
Copy code
cd cv-module
pip install -r requirements.txt
export API_BASE=http://<backend-ip>:5000/api
export ROOM_ID=room1
python detect.py
Raspberry Pi (door controller)

bash
Copy code
cd raspberry-pi
export API_BASE=http://<backend-ip>:5000/api
export ROOM_ID=room1
python door_control.py
Environment variables
API_BASE e.g. http://192.168.1.10:5000/api

ROOM_ID e.g. room1

POLL_INTERVAL seconds

MQTT_ENABLED=1 to use MQTT publishes from cv-module

For Pi:

TRIGGER_MODE => relay or servo

RELAY_PIN, SERVO_PIN, RELAY_ACTIVE_LOW

Wiring notes (relay)
Relay IN pin -> Raspberry Pi GPIO pin (e.g. BCM 18)

Relay VCC -> 5V

Relay GND -> GND

Relay COM/NO -> Solenoid/lock inline with power supply (follow solenoid datasheet)

Safety: If using 12V solenoid, use separate power supply and common grounds. Never drive solenoids directly from Pi 5V.

Tips & Improvements
Use object tracking (SORT/DeepSORT) for robust counts and direction detection.

Use MQTT or Socket.IO for real-time updates to frontend + Pi.

Keep camera processing local to respect privacy (do not store video).

Add a small debounce window: only open door after count==0 consistently for X seconds.

Credits & Libraries
OpenCV, cvlib, TensorFlow, React, Node/Express, MongoDB

License
MIT (change as needed)

markdown
Copy code

---

## Final notes & next actions
- Paste these files into the proper folders.
- Ensure `API_BASE` points to your backend (if backend on different machine use the machine IP).
- On Raspberry Pi, install `python3-pip`, `python3-opencv` (or use `pip`), and `RPi.GPIO`.
- If you want, I can now:
  - A) Add **object tracking (DeepSORT)** code to `cv-module` for robust entry/exit counting.  
  - B) Provide a **Socket.IO** upgrade (real-time pushes to frontend & Pi).  
  - C) Produce full **PPT** content as a `.pptx` file and the full **IEEE-style report** (I can create the text; you can paste into Word and export to PDF).  

Which of A, B, or C do you want next? (You can also ask for wiring diagrams or a sample `.env` file and I’ll provide them.)
::contentReference[oaicite:0]{index=0}