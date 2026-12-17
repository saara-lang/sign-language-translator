Sign Language Translator 🤟

A real-time Sign Language Translator built using Python, Flask, OpenCV, and Machine Learning. The application detects hand gestures through a camera and predicts corresponding American Sign Language (ASL) letters.

✨ Features
Real-time hand detection.
ASL letter recognition using a trained machine learning model.
Live camera feed.
Prediction display with confidence-based filtering.
Web-based interface using HTML, CSS, and JavaScript.
Dedicated Home, Translator, and About pages.
🛠️ Technologies Used

Backend

Python
Flask
OpenCV
NumPy
Joblib

Frontend

HTML
CSS
JavaScript

Machine Learning

Trained ASL classification model
Hand landmark detection
📁 Project Structure
text
signtranslator/
│
├── backend/
│   ├── dataset/
│   ├── model/
│   │   └── gesture_detection.py
│   ├── trained_models/
│   │   └── asl_static_model.pkl
│   ├── app.py
│   ├── camera_test.py
│   └── requirements.txt
│
├── frontend/
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   │
│   └── templates/
│       ├── index.html
│       ├── translator.html
│       └── about.html
│
├── .gitignore
└── README.md

⚙️ Installation and Setup
1. Clone the repository
bash
git clone https://github.com/YOUR_USERNAME/sign-language-translator.git

2. Navigate to the backend folder
bash
cd sign-language-translator/backend

3. Create a virtual environment
bash
python -m venv venv

4. Activate the virtual environment

Windows PowerShell:

powershell
.\venv\Scripts\Activate.ps1

5. Install dependencies
bash
pip install -r requirments.txt

6. Run the application
bash
python app.py


Open your browser and visit:

text
http://127.0.0.1:5000/

🌐 Application Routes
Route	Description
/	Home page
/translator	Sign language translator
/about	About the project
/video_feed	Camera video stream
/prediction	Latest ASL prediction
🤖 Trained Model

The application loads its trained ASL classification model from:

text
backend/trained_models/asl_static_model.pkl


The model processes hand landmark coordinates to predict ASL letters.

📷 Camera Requirements

The current implementation uses OpenCV to access the camera connected to the computer running the Python application.

A working webcam and appropriate camera permissions are required.

🚀 Future Improvements
Support for additional ASL gestures.
Word and sentence formation.
Improved prediction accuracy.
Browser-based webcam access.
Online deployment for public access.
👩‍💻 Project

Sign Language Translator

Developed as a machine learning and computer vision project focused on making communication more accessible.

📄 License

A license has not yet been selected for this project.E` file before presenting the repository as open source.
