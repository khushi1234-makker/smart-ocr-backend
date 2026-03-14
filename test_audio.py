import whisper
import os

print("Loading Whisper model...")
model = whisper.load_model("base")

dataset_path = r"C:\Users\KritikaMakker\smart_ocr_backend\Audio Dataset"

print("Processing Audio Files...")

for root, dirs, files in os.walk(dataset_path):
    for file in files:
        if file.endswith(".flac"):

            audio_path = os.path.join(root, file)

            print("\nProcessing:", audio_path)

            result = model.transcribe(audio_path)

            print("Extracted Text:", result["text"])