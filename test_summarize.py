from transformers import pipeline

# Load model
generator = pipeline("text-generation", model="google/flan-t5-small")

text = """
Artificial Intelligence is transforming the world. It helps automate tasks,
analyze large amounts of data, and improve decision-making across industries.
"""

prompt = "Summarize the following text:\n" + text

result = generator(prompt, max_length=100)

print("\nSUMMARY:\n")
print(result[0]['generated_text'])