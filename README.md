# Face Detector

A webcam face detector built with Python and OpenCV. Detected faces are outlined
with green rectangles using a Haar cascade included in this repository.

## Requirements

- Python 3.8 or newer
- A webcam

## Setup

Clone or download this repository, then run these commands from its directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate the environment with:

```sh
source .venv/bin/activate
```

## Run

```sh
python face_detector.py
```

Allow camera access if prompted. Press **Esc** or **q** to close the detector.

The Haar cascade file, `haarcascade_frontalface_default.xml`, must remain next
to `face_detector.py`.
