import os
import dotenv
from google import genai

dotenv.load_dotenv()

client = genai.Client(api_key=os.getenv("Gemini_API"))
for m in client.models.list():
    if "generateContent" in (m.supported_actions or []):
        print(m.name)