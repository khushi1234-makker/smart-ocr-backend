import os

dataset_path = r"C:\Users\KritikaMakker\smart_ocr_backend\Dataset"

print("Checking dataset files...\n")

for root, dirs, files in os.walk(dataset_path):
    for file in files:
        print(os.path.join(root, file))

print("\nDone!")