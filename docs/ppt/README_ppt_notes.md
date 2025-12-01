Slide 1: Title Slide
- Smart Queue & Room Availability Management System
- Your Name, Dept, College, Date

Slide 2: Problem Statement
- People waiting outside rooms
- Inefficient manual queues and confusion

Slide 3: Motivation & Use Cases
- Hospitals, Principal cabin, Meeting rooms, Banks

Slide 4: Objectives
- Auto detect occupancy, Display queue, Auto-open door when free

Slide 5: System Architecture (diagram)
- Camera -> CV Module -> Backend -> Dashboard -> Pi (door)

Slide 6: Hardware Components
- Raspberry Pi, Camera, Relay/Solenoid, Display

Slide 7: Software Components
- Python (OpenCV), Node/Express, MongoDB, React

Slide 8: CV Module (detection pipeline)
- Frame capture -> detection -> smoothing -> POST count

Slide 9: Backend APIs & Models
- /api/status/update, /api/status/:roomId

Slide 10: Frontend (Display)
- Live display screenshot / design

Slide 11: Door Automation
- Relay control / servo logic & safety

Slide 12: Demo Flow
- Sequence diagram or screenshots of working demo

Slide 13: Challenges & Solutions
- Occlusion, double-counting, privacy & fixes

Slide 14: Future Work
- Face recognition token, mobile app, analytics

Slide 15: Thank you / Q&A
- Contact details, GitHub link
