
import os
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

DATA_DIR = os.path.join("dataset", "ASL")
VALID_GESTURES = list("ABCDEFGHI")

X = []
y = []

for gesture in VALID_GESTURES:
    gesture_path = os.path.join(DATA_DIR, gesture)

    if not os.path.isdir(gesture_path):
        print("Missing folder:", gesture)
        continue

    for filename in os.listdir(gesture_path):
        if filename.endswith(".npy"):
            filepath = os.path.join(gesture_path, filename)

            landmarks = np.load(filepath)

            if landmarks.shape == (63,):
                X.append(landmarks)
                y.append(gesture)

X = np.array(X)
y = np.array(y)

if len(X) == 0:
    raise ValueError("No valid A-I samples found.")

classes, counts = np.unique(y, return_counts=True)

print("Samples:", len(X))
print("Classes:", classes)
print("Samples per class:", dict(zip(classes, counts)))

if len(classes) < 2 or np.min(counts) < 2:
    raise ValueError("Need at least 2 samples per class.")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = RandomForestClassifier(
    n_estimators=150,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("\nTest accuracy:", accuracy_score(y_test, predictions))
print("\nClassification report:")
print(classification_report(y_test, predictions, zero_division=0))

os.makedirs("trained_models", exist_ok=True)

joblib.dump(
    model,
    os.path.join("trained_models", "asl_static_model.pkl")
)

print("\nA-I static model saved successfully!")
