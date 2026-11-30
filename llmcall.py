import os
from pprint import pprint
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("Gemini_API")

print("[DEBUG] API key loaded:", bool(api_key))

client = genai.Client(api_key=api_key)
print("[DEBUG] Gemini client created")

model = "gemini-3.5-flash"
contents = [
    {
        "role": "user",
        "parts": [
            {"text": "Write a poem about waste management."}
        ],
    }
]
config = types.GenerateContentConfig(
    system_instruction=(
        "You are a helpful assistant that writes a 8-line poem (two stanza) in Shakespearean style. Keep it under 80 words."
    ),
    temperature=0.7,
)

print("[DEBUG] Model:", model)
print("[DEBUG] Contents:")
pprint(contents)
print("[DEBUG] Config:")
pprint(config)

print("[DEBUG] Sending request...")
response = client.models.generate_content(
    model=model,
    contents=contents,
    config=config,
)
print("[DEBUG] Response received")
print("[DEBUG] Usage:")
pprint(getattr(response, "usage_metadata", None))
print("[DEBUG] Candidates:")
pprint(getattr(response, "candidates", None))
print("[DEBUG] Response text:")
print(response.text)

