"""Single-page multimodal AI demonstration for AAI202."""
import os
import gradio as gr
from face_detector import detect_faces
from speech_recognizer import transcribe

CSS = """
.gradio-container {max-width: 1120px !important; margin: auto !important;}
.hero {padding: 12px 0 16px;}
.hero h1 {font-size: 2.2rem; letter-spacing: -0.04em;}
.eyebrow {color: #64748b; font-size: .8rem; letter-spacing: .12em; font-weight: 700;}
.panel {border: 1px solid var(--border-color-primary); border-radius: 14px; padding: 18px;}
"""

def build_app():
    """Create the browser interface and connect inputs to Python functions."""
    with gr.Blocks(title="Multimodal AI Lab", theme=gr.themes.Soft(),
                   css=CSS, delete_cache=(3600, 3600)) as demo:
        gr.HTML('<div class="hero"><div class="eyebrow">AAI202 / ASSESSMENT 3</div>'
                '<h1>Multimodal AI Lab</h1><p>Explore how machines see and listen. '
                'Capture an image or record a short sentence to test the two AI pipelines.</p></div>')
        gr.Markdown("**Privacy:** Use consenting participants and non-sensitive speech. "
                    "Images are processed on the host; recordings are sent to Google for transcription. "
                    "Temporary files may be cached for up to approximately two hours.")
        with gr.Row(equal_height=False):
            with gr.Column(elem_classes=["panel"]):
                gr.Markdown("### 01 · Face detection\nCapture a frontal face using your webcam.")
                camera = gr.Image(sources=["webcam"], type="numpy",
                                  image_mode="RGB", label="Camera input")
                detect = gr.Button("Detect faces", variant="primary")
                result = gr.Image(label="Detection result", interactive=False)
                count = gr.Textbox(label="Status", interactive=False)
                clear_face = gr.ClearButton([camera, result, count], value="Clear face test")
                gr.Markdown("**Method:** Grayscale → Haar cascade → bounding boxes. "
                            "This detects faces, not identities.")
                detect.click(detect_faces, inputs=camera, outputs=[result, count])
            with gr.Column(elem_classes=["panel"]):
                gr.Markdown("### 02 · Speech recognition\nRecord a sentence of four to nine words.")
                microphone = gr.Audio(sources=["microphone"], type="filepath",
                                      format="wav", label="Microphone input")
                recognize = gr.Button("Transcribe speech", variant="primary")
                transcript = gr.Textbox(label="Recognised text", lines=5, interactive=False)
                status = gr.Textbox(label="Status", interactive=False)
                clear_audio = gr.ClearButton([microphone, transcript, status], value="Clear speech test")
                gr.Markdown("**Method:** Recorded audio → SpeechRecognition → Google speech service → text.")
                recognize.click(transcribe, inputs=microphone, outputs=[transcript, status])
        with gr.Accordion("How the AI works", open=False):
            gr.Markdown("**Computer vision:** A pretrained classifier scans grayscale image regions "
                        "at multiple scales and rejects regions that do not match learned facial features.\n\n"
                        "**Speech recognition:** The library reads the recorded audio and sends it to "
                        "an external recognition engine, which returns a text prediction.\n\n"
                        "**Limitations:** Lighting, face angle, noise, pronunciation and network availability "
                        "can affect results.")
        gr.Markdown("[View source code](https://github.com/EmmanuelGarley/uni-application-of-ai-assignment) · Python / OpenCV / Gradio")
    return demo

if __name__ == "__main__":
    build_app().launch(server_name=os.getenv("GRADIO_SERVER_NAME", "127.0.0.1"),
                       server_port=int(os.getenv("PORT", "7860")),
                       show_error=False)
