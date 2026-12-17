
import cv2
import time

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera not opened")
else:
    print("Camera opened successfully")

    time.sleep(2)

    for i in range(20):
        ret, frame = cap.read()

    if ret:
        cv2.imwrite("camera_test.jpg", frame)
        print("Image saved successfully")
        print("Brightness:", frame.mean())
    else:
        print("Frame capture failed")

cap.release()
