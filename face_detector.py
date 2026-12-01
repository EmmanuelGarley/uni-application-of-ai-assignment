"""Face localisation using a pretrained Viola-Jones-style Haar cascade."""
import cv2
import numpy as np

# OpenCV distributes the learned classifier as an XML resource.
CLASSIFIER_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"

def detect_faces(image: np.ndarray | None):
    """Return an annotated RGB image and a human-readable detection count."""
    if image is None:
        return None, "Capture a webcam image first."
    if image.ndim != 3 or image.shape[2] != 3:
        return None, "Expected a three-channel RGB image."

    # Use a separate classifier per call to avoid shared concurrent state.
    classifier = cv2.CascadeClassifier(CLASSIFIER_PATH)
    if classifier.empty():
        raise RuntimeError("Could not load the pretrained face classifier.")

    # Haar features depend on intensity differences, not colour.
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    faces = classifier.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
    )
    # Draw on a copy so the original input remains unchanged.
    output = image.copy()
    for x, y, w, h in faces:
        cv2.rectangle(output, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(output, "Face", (x, max(15, y - 8)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    return output, f"{len(faces)} face(s) detected."
