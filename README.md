---
title: Multimodal AI Lab
emoji: 🧠
sdk: gradio
sdk_version: 5.49.1
app_file: app.py
python_version: "3.11"
---

# Multimodal AI Lab — AAI202 Assessment 3

Educational demonstration of webcam face detection and microphone speech recognition. No identity recognition or database.

## Run locally
Use Python 3.11:
```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
On Windows activate with `.venv\Scripts\activate`. Open the local URL printed in the terminal and grant camera/microphone permissions.

## Architecture
Browser webcam → RGB NumPy array → grayscale → pretrained OpenCV Haar cascade → bounding boxes and face count.
Browser microphone → WAV recording → SpeechRecognition → Google recognition service → transcription.

The Google recognition endpoint is a demonstration dependency, requires internet, and may be unavailable or rate limited. Audio is sent to Google; only use non-sensitive speech. Gradio temporarily caches inputs/outputs on the server; periodic cache cleanup is enabled. No permanent application-level storage is implemented.

## Deployment
Netlify static hosting cannot run this persistent Python/Gradio server. Use a Python web service instead. For Render, connect this repository as a Blueprint using render.yaml, or create a Python Web Service with build command `pip install -r requirements.txt`, start command `python app.py`, and environment variable `GRADIO_SERVER_NAME=0.0.0.0`. Render assigns PORT automatically. The free service may sleep when idle.

Create a Gradio Space at https://huggingface.co/new-space and copy these repository files to its Git repository. The README metadata selects the runtime. No API key is configured. Use the HTTPS Space URL and allow browser device permissions. GitHub alone does not execute Python.

## Assessment testing
Capture three webcam images of different consenting participants. Record at least three sentences of 4–9 words. Compare actual results against expected results, note lighting/noise conditions, and collect screenshots privately. See TESTING.md. Do not commit personal recordings or photos to this public repository.

## References
- https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html
- https://github.com/Uberi/speech_recognition
- https://www.gradio.app/docs/gradio/image
- https://www.gradio.app/docs/gradio/audio

Review and understand the code, conduct your own tests, and disclose AI assistance as required by university policy.

## Standard HTML interface
Netlify publishes frontend/ only. The original Gradio demonstration remains available, but the new HTML interface calls the Python FastAPI adapter in api.py. Run locally with `uvicorn api:app --port 7860`. Render runs the same interface and API from one origin. To connect the Netlify frontend, deploy the Render Blueprint first, then set the Netlify build environment variable PUBLIC_AI_API_URL to the actual HTTPS Render origin and redeploy. Until configured, the page explicitly reports that the Python service is disconnected. No browser-only substitute is used.
