from ultralytics import YOLO
import cv2
import requests

# Load YOLO model
model = YOLO("yolov8n.pt")  

# Backend API endpoint
BACKEND_URL = "http://localhost:5000/update-count"   # Change only if needed

# Open webcam (0 = default)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run detection
    results = model(frame, stream=True)

    person_count = 0

    for r in results:
        for box in r.boxes:
            cls = int(box.cls)
            if cls == 0:  # 0 = person
                person_count += 1

                # Draw bounding box
                x1, y1, x2, y2 = box.xyxy[0]
                cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)

    # Show count on video
    cv2.putText(frame, f"People: {person_count}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 3)

    cv2.imshow("People Counter - YOLOv8", frame)

    # Send count to backend
    try:
        requests.post(BACKEND_URL, json={"count": person_count})
    except Exception as e:
        print("Backend error:", e)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
