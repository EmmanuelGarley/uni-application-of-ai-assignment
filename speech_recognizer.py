"""Transcribe microphone recordings through SpeechRecognition."""
import speech_recognition as sr

def transcribe(audio_path: str | None):
    """Read a WAV recording and return transcript and processing status."""
    if not audio_path:
        return "", "Record a sentence first."
    recognizer = sr.Recognizer()
    recognizer.operation_timeout = 20
    try:
        # Gradio converts browser recordings to WAV before this function runs.
        with sr.AudioFile(audio_path) as source:
            audio = recognizer.record(source)
        if not audio.frame_data:
            return "", "The recording is empty."
        # Actual inference is performed by the external Google service.
        result = recognizer.recognize_google(audio, language="en-AU")
        return result, "Transcription completed."
    except sr.UnknownValueError:
        return "", "Speech was not understood. Try speaking clearly."
    except sr.RequestError:
        return "", "Recognition service unavailable. Check internet and retry."
    except (OSError, ValueError, EOFError):
        return "", "Unable to read the recording. Please record again."
