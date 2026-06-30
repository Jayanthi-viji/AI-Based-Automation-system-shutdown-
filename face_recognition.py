import cv2
import os
import numpy as np

# Load Haarcascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

dataset_path = "dataset"

faces = []
labels = []
label_map = {}
label_id = 0

# ---------------- LOAD DATASET ----------------
for person_name in os.listdir(dataset_path):
    person_path = os.path.join(dataset_path, person_name)

    if not os.path.isdir(person_path):
        continue

    label_map[label_id] = person_name

    for img_name in os.listdir(person_path):
        img_path = os.path.join(person_path, img_name)

        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

        if img is None:
            continue

        faces.append(img)
        labels.append(label_id)

    label_id += 1

print("Dataset loaded ✅")

# ---------------- TRAIN MODEL ----------------
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces, np.array(labels))

print("Training completed ✅")

# ---------------- START CAMERA ----------------
cam = cv2.VideoCapture(0)

print("Press ESC to exit")

while True:
    ret, frame = cam.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    detected_faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in detected_faces:
        face = gray[y:y+h, x:x+w]

        label, confidence = recognizer.predict(face)

        name = label_map.get(label, "Unknown")

        # 🔥 STRICT CHECK
        if confidence > 70:
            name = "Unknown"

        # 🎯 COLOR LOGIC
        if name == "Unknown":
            color = (0, 0, 255)   # RED
        else:
            color = (0, 255, 0)   # GREEN

        # Draw rectangle
        cv2.rectangle(frame, (x,y), (x+w,y+h), color, 2)

        # Put text
        cv2.putText(frame, f"{name} ({int(confidence)})",
                    (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, color, 2)

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()