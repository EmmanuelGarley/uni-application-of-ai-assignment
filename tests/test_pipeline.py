"""Automated smoke tests; no personal media or external service calls."""
import unittest
from unittest.mock import patch
import numpy as np
from face_detector import detect_faces
from speech_recognizer import transcribe

class PipelineTests(unittest.TestCase):
    def test_missing_image(self):
        self.assertIsNone(detect_faces(None)[0])

    def test_blank_image(self):
        image = np.zeros((240, 320, 3), dtype=np.uint8)
        output, status = detect_faces(image)
        self.assertEqual(status, "0 face(s) detected.")
        np.testing.assert_array_equal(output, image)

    def test_missing_audio(self):
        self.assertEqual(transcribe(None)[0], "")

    def test_unreadable_audio(self):
        self.assertEqual(transcribe("nonexistent.wav")[0], "")

if __name__ == "__main__":
    unittest.main()
