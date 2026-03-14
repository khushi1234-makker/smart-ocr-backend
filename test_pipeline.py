import easyocr
import os
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Load OCR
reader = easyocr.Reader(['en'])

# Load model
model_name = "google/flan-t5-small"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

dataset_path = r"C:\Users\KritikaMakker\smart_ocr_backend\Dataset"

for root, dirs, files in os.walk(dataset_path):
    for file in files:

        if file.endswith((".png", ".jpg", ".jpeg")):

            image_path = os.path.join(root, file)

            print("\nProcessing:", image_path)

            # OCR
            result = reader.readtext(image_path, detail=0)
            extracted_text = " ".join(result)

            print("Extracted Text:", extracted_text)

            # Prepare summarization prompt
            prompt = "Summarize this document: " + extracted_text

            inputs = tokenizer(prompt, return_tensors="pt", max_length=512, truncation=True)

            output = model.generate(**inputs, max_new_tokens=60)

            summary = tokenizer.decode(output[0], skip_special_tokens=True)

            print("Summary:", summary)