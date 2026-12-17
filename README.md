# Sign Language Translator

A Python-based sign language translation project. The backend folder currently contains the application entry point (`app.py`), model-related code, trained-model storage, and dataset files.

> **Project status:** Update this README as the implementation is finalized. The exact model architecture, supported signs, framework, and frontend/API details have not yet been confirmed.

## Project structure

```text
signtranslator/
└── backend/
    ├── app.py
    ├── camera_test.py
    ├── camera_test.jpg
    ├── dataset/
    ├── model/
    ├── trained_models/
    ├── venv/                 # Local virtual environment (not committed)
    └── requirments.txt       # Consider renaming to requirements.txt
```

## Requirements

- Python 3
- A webcam, if using live camera-based recognition
- The Python packages listed in the dependency file

## Setup

Open a terminal in the `backend` directory.

1. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. Install dependencies.

   The file shown in the current project folder is named `requirments.txt` (misspelled). Either rename it to `requirements.txt` and run:

   ```powershell
   pip install -r requirements.txt
   ```

   or keep its current name and run:

   ```powershell
   pip install -r requirments.txt
   ```

3. Start the backend:

   ```powershell
   python app.py
   ```

   Follow the address and instructions printed in the terminal. If `app.py` is not configured as a server entry point, use the run command documented in that file instead.

## Camera test

To run the camera test, if the script is configured for your webcam:

```powershell
python camera_test.py
```

Allow camera access if Windows asks for permission.

## Models and dataset

- Place the required training or inference data in the expected `dataset/` location.
- Keep required model files in the expected `model/` or `trained_models/` location.
- Large datasets and model weights may be better stored using Git LFS or a release/download link rather than ordinary Git commits.
- The `.gitignore` in this starter setup excludes `dataset/`. If your project needs the dataset in GitHub, remove that ignore rule deliberately and check file size and privacy first.
- If a trained model is essential for running the app, make sure you provide it through Git LFS, a release, or documented download instructions.

## Before pushing to GitHub

- [ ] Confirm the project name and add a short description of what it recognizes/translates.
- [ ] Rename `requirments.txt` to `requirements.txt` (recommended).
- [ ] Check that no passwords, API keys, personal data, or private dataset files are included.
- [ ] Decide how the dataset and trained model files will be shared.
- [ ] Add screenshots or a short demo GIF once the application works.
- [ ] Add the actual frontend/API usage instructions, supported signs, and model details.

## License

No license has been selected yet. Add a `LICENSE` file before presenting the repository as open source.
