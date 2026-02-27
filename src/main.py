import cv2
from detector import detect_objects
from violation_logic import check_violation
from database import log_violation
from config import CAMERA_SOURCE

cap = cv2.VideoCapture(CAMERA_SOURCE)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    detections = detect_objects(frame)
    violation, cropped_plate = check_violation(frame, detections)

    if violation:
        log_violation(violation)

    cv2.imshow("Traffic Monitor", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()