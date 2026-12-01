import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

for model in client.models.list():
    # Filter hanya model yang bisa dipakai untuk generate teks/chat
    if "generateContent" in (model.supported_actions or []):
        print(f"- {model.name} ({model.display_name})")