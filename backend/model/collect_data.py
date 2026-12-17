import cv2
import mediapipe as mp
import numpy as np
import os
import time

# ---------------- SETTINGS ----------------

DATA_DIR = "dataset"
STATIC_TARGET = 10
SEQUENCE_TARGET = 10
SEQUENCE_FRAMES = 30

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils


def main():
    print("\n===== SIGN LANGUAGE DATA COLLECTOR =====")

    language = input("Choose language (ASL/ISL): ").strip().upper()

    if language not in ["ASL", "ISL"]:
        print("Invalid language.")
        return

    gesture = input("Enter gesture label: ").strip().upper()

    if not gesture:
        print("Gesture label cannot be empty.")
        return

    mode = input("Choose mode (STATIC/DYNAMIC): ").strip().upper()

    if mode not in ["STATIC", "DYNAMIC"]:
        print("Invalid mode.")
        return

    if mode == "STATIC":
        target = STATIC_TARGET
        folder = os.path.join(DATA_DIR, language, gesture)
    else:
        target = SEQUENCE_TARGET
        folder = os.path.join(
            DATA_DIR, language, "sequences", gesture
        )

    os.makedirs(folder, exist_ok=True)

    existing = [
        name for name in os.listdir(folder)
        if name.endswith(".npy")
    ]

    count = len(existing)

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Camera could not be opened.")
        return

    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.7
    )

    print("\nCamera starting. Please wait...")
    time.sleep(2)

    print("Press SPACE to record.")
    print("Press Q to quit.")

    try:
        while cap.isOpened() and count < target:

            ret, frame = cap.read()

            if not ret:
                print("Frame capture failed.")
                continue

            frame = cv2.flip(frame, 1)

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(rgb)

            detected = False
            landmarks = None

            if results.multi_hand_landmarks:
                hand = results.multi_hand_landmarks[0]

                mp_draw.draw_landmarks(
                    frame,
                    hand,
                    mp_hands.HAND_CONNECTIONS
                )

                landmarks = np.array([
                    [lm.x, lm.y, lm.z]
                    for lm in hand.landmark
                ], dtype=np.float32)

                detected = True

            cv2.putText(
                frame,
                f"{language} {gesture} {mode}: {count}/{target}",
                (10, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (0, 255, 0),
                2
            )

            status = (
                "Hand detected - SPACE to record"
                if detected else "Show your hand"
            )

            cv2.putText(
                frame,
                status,
                (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0) if detected else (0, 0, 255),
                2
            )

            cv2.imshow("Sign Data Collector", frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord('q'):
                break

            if key == 32 and detected:

                if mode == "STATIC":
                    filename = os.path.join(
                        folder, f"{count}.npy"
                    )
                    np.save(filename, landmarks)
                    count += 1

                else:
                    sequence = []

                    print("Recording movement...")

                    for _ in range(SEQUENCE_FRAMES):
                        ret, seq_frame = cap.read()

                        if not ret:
                            break

                        seq_frame = cv2.flip(seq_frame, 1)
                        seq_rgb = cv2.cvtColor(
                            seq_frame, cv2.COLOR_BGR2RGB
                        )

                        seq_results = hands.process(seq_rgb)

                        if seq_results.multi_hand_landmarks:
                            seq_hand = (
                                seq_results.multi_hand_landmarks[0]
                            )

                            points = np.array([
                                [lm.x, lm.y, lm.z]
                                for lm in seq_hand.landmark
                            ], dtype=np.float32)

                            sequence.append(points)

                        else:
                            sequence.append(
                                np.zeros((21, 3), dtype=np.float32)
                            )

                        cv2.imshow(
                            "Sign Data Collector", seq_frame
                        )
                        cv2.waitKey(1)

                    if len(sequence) == SEQUENCE_FRAMES:
                        filename = os.path.join(
                            folder, f"{count}.npy"
                        )

                        np.save(
                            filename,
                            np.array(sequence, dtype=np.float32)
                        )

                        count += 1
                        print("Sequence saved:", count)

                    else:
                        print("Sequence recording incomplete.")

    finally:
        cap.release()
        hands.close()
        cv2.destroyAllWindows()

    print(f"\nSaved {count} samples for {language} - {gesture} - {mode}")


if __name__ == "__main__":
    main()
