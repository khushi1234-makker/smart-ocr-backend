import easyocr
import os

print("Running OCR on Dataset...")

reader = easyocr.Reader(['en'])

dataset_path = r"C:\Users\KritikaMakker\smart_ocr_backend\Dataset"

for root, dirs, files in os.walk(dataset_path):

    for file in files:

        if file.endswith((".png", ".jpg", ".jpeg")):

            image_path = os.path.join(root, file)

            print("\nProcessing Image:", image_path)

            result = reader.readtext(image_path, detail=0)

            extracted_text = " ".join(result)

            print("\nExtracted Text:\n")
            print(extracted_text)