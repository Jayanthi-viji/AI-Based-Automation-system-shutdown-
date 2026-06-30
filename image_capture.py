import cv2
import os

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

name = input("Enter person name: ")
dataset_path = f"dataset/{name}"

os.makedirs(dataset_path, exist_ok=True)

cam = cv2.VideoCapture(0)
count = 0
max_images = 50

print("Press 'C' to capture | ESC to exit")

while True:
    ret, frame = cam.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face = frame[y:y+h, x:x+w]

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

        key = cv2.waitKey(1)

        if key == ord('c') or key == ord('C'):
            img_path = f"{dataset_path}/{count}.jpg"
            cv2.imwrite(img_path, face)
            print(f"Saved: {img_path}")
            count += 1

    cv2.putText(frame, f"Images: {count}/50",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0,255,255), 2)

    cv2.imshow("Dataset Creator", frame)

    if cv2.waitKey(1) == 27 or count >= max_images:
        break

cam.release()
cv2.destroyAllWindows()

print("Dataset completed ✅")