import cv2
import time

# Load pre-trained MobileNetSSD
net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt", "MobileNetSSD_deploy.caffemodel")

# Open camera (for demo: 1 webcam for all floors)
cap = cv2.VideoCapture(0)

def is_person_detected(frame):
    blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)), 0.007843, (300, 300), 127.5)
    net.setInput(blob)
    detections = net.forward()

    for i in range(detections.shape[2]):
        confidence = detections[0, 0, i, 2]
        class_id = int(detections[0, 0, i, 1])
        if confidence > 0.5 and class_id == 15:  # Class 15 = person
            return True
    return False

# Set current floor and target
current_floor = 1
target_floor = 6

# Decide direction
step = 1 if target_floor > current_floor else -1

# Elevator movement
for floor in range(current_floor + step, target_floor + step, step):
    print(f"\n🚪 Elevator moving to Floor {floor}...")
    time.sleep(2)  # Simulate travel delay

    ret, frame = cap.read()
    if not ret:
        print("Camera Error!")
        continue

    if is_person_detected(frame):
        print(f"✅ Person detected at Floor {floor} → STOP and Open Door")
        time.sleep(3)  # Door open time
    else:
        print(f"❌ No one at Floor {floor} → Keep going")

print(f"\n🎯 Reached Target Floor {target_floor} 🚀")
cap.release()
cv2.destroyAllWindows()
