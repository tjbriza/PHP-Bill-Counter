import cv2
from ultralytics import YOLO

# Initialize the model
model = YOLO("best.pt")

#Classes in the model
bill_values = {
    "20": 20,
    "50": 50,
    "100": 100,
    "200": 200,
    "500": 500,
    "1000": 1000
}

cap = cv2.VideoCapture(0)

# Set resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

while True:
    success, frame = cap.read()
    if not success:
        print("Failed to grab frame from webcam.")
        break

    results = model(frame, stream=True)
    total_money = 0

    for r in results:
        boxes = r.boxes
        for box in boxes:
            cls_id = int(box.cls[0])
            class_name = model.names[cls_id]

            if class_name in bill_values:
                total_money += bill_values[class_name]

            # Convert coordinates to integers
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            
            # Draw rectangle and label
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 255), 3)
            cv2.putText(frame, class_name, (x1, y1 - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)

    
    cv2.putText(frame, f"Total: {total_money} PHP", (30, 60), 
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

    # Show the video in a normal window
    cv2.imshow("Philippine Peso Counter", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()