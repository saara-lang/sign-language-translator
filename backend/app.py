
from flask import Flask, render_template, Response, jsonify
import cv2
import numpy as np
import joblib
import os
import time
from collections import deque, Counter

from model.gesture_detection import detector

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

# Load trained ASL model
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "trained_models",
    "asl_static_model.pkl"
)

asl_model = None

try:
    asl_model = joblib.load(MODEL_PATH)
    print("ASL model loaded successfully!")
except Exception as error:
    print("Could not load ASL model:", error)

camera = None
latest_prediction = "Show your hand"
prediction_history = deque(maxlen=5)


def generate_frames():
    global camera, latest_prediction, prediction_history

    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    if not camera.isOpened():
        latest_prediction = "Camera not available"
        return

    time.sleep(2)

    try:
        while True:
            success, frame = camera.read()

            if not success:
                latest_prediction = "Frame capture failed"
                continue

            frame = cv2.flip(frame, 1)

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = detector.hands.process(rgb)

            current_prediction = "No hand detected"

            if results.multi_hand_landmarks:
                hand_landmarks = results.multi_hand_landmarks[0]

                detector.draw_landmarks(frame, hand_landmarks)

                if asl_model is not None:
                    features = np.array([
                        [lm.x, lm.y, lm.z]
                        for lm in hand_landmarks.landmark
                    ], dtype=np.float32).flatten()

                    probabilities = asl_model.predict_proba(
                        features.reshape(1, -1)
                    )[0]

                    best_index = np.argmax(probabilities)
                    confidence = probabilities[best_index]
                    predicted_letter = asl_model.classes_[best_index]

                    if confidence >= 0.55:
                        prediction_history.append(predicted_letter)

                        if prediction_history:
                            current_prediction = Counter(
                                prediction_history
                            ).most_common(1)[0][0]
                    else:
                        prediction_history.clear()
                        current_prediction = "Uncertain"

                else:
                    current_prediction = "Model not loaded"

            else:
                prediction_history.clear()

            latest_prediction = current_prediction

            cv2.putText(
                frame,
                f"ASL: {current_prediction}",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            ret, buffer = cv2.imencode(".jpg", frame)

            if not ret:
                continue

            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n"
                + buffer.tobytes()
                + b"\r\n"
            )

    finally:
        camera.release()
        camera = None


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/translator")
def translator():
    return render_template("translator.html")


@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


@app.route("/prediction")
def get_prediction():
    return jsonify({"prediction": latest_prediction})


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=False, threaded=True)
