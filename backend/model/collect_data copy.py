
import cv2
import mediapipe as mp
import numpy as np
import os
import time

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

DATA_DIR = "dataset"
os.makedirs(DATA_DIR, exist_ok=True)

language = input("Choose language (ISL/ASL): ").upper()
gesture = input("Enter gesture label (example: HELLO): ").upper()

if language not in ["ISL", "ASL"]:
    print("Invalid language")
    exit()

folder = os.path.join(DATA_DIR, language, gesture)
os.makedirs(folder, exist_ok=True)

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

count = 0
target = 10

print("Press SPACE to capture a sample.")
print("Press Q to quit.")

while cap.isOpened() and count < target:
    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    cv2.putText(
        frame, f"{language} - {gesture}: {count}/{target}",
        (10, 35), cv2.FONT_HERSHEY_SIMPLEX,
        0.7, (0, 255, 0), 2
    )

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(
            frame, hand, mp_hands.HAND_CONNECTIONS
        )

        landmarks = np.array([
            [lm.x, lm.y, lm.z] for lm in hand.landmark
        ]).flatten()

        cv2.putText(
            frame, "Hand detected - Press SPACE",
            (10, 70), cv2.FONT_HERSHEY_SIMPLEX,
            0.6, (0, 255, 0), 2
        )

        key = cv2.waitKey(1) & 0xFF

        if key == 32:
            filename = os.path.join(folder, f"{count}.npy")
            np.save(filename, landmarks)
            count += 1
            time.sleep(0.1)

    else:
        key = cv2.waitKey(1) & 0xFF

    cv2.imshow("Sign Data Collection", frame)

    if key == ord('q'):
        break

cap.release()
hands.close()
cv2.destroyAllWindows()

print(f"Saved {count} samples for {language} - {gesture}")
