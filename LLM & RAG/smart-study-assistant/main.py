import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY tidak ditemuka. Pastikan sudah tersimpan di file .env")

client = genai.Client(api_key=api_key)

prompt = (
    "Beri 3 judul esai singkat tentang bagaimana mahasiswa menggunakan AI"
    "untuk belajar tanpa kehilangan kemampuan berpikir kritis."
)

# Urutan model: model utama dulu, lalu cadangan (fallback)
MODELS = ["gemini-3.8-flash", "gemma-4-26b-a4b-it", "gemini-2.5-pro"]
MAX_RETRIES_PER_MODEL = 2

def generate_with_retry_and_fallback(prompt_text: str, temp: float):
    last_error = None

    for model_name in MODELS:
        for attempt in range(1, MAX_RETRIES_PER_MODEL + 1):
            try:
                response = response = client.models.generate_content(
                    model=model_name,
                    contents=prompt_text,
                    config=types.GenerateContentConfig(
                        temperature=temp,
                    ),
                )
                return response.text, model_name
            except APIError as e:
                last_error = e
                # 404 = nama model tdk tersedia -> langsung pindah ke fallback
                if e.code == 404:
                    print(f"[Fallback] Model '{model_name}' tidak tersedia (404), pindah model...")
                    break

                # error sementara (mis. 429 rate limit atau 5xx server sibuk) -> retry
                if attempt < MAX_RETRIES_PER_MODEL:
                    wait_seconds = attempt * 1.5
                    print(
                        f"[Restry] '{model_name}' gagal (kode{e.code}, )"
                        f"coba lagi {wait_seconds}s (percobaan {attempt}/{MAX_RETRIES_PER_MODEL})..."
                    )
                    time.sleep(wait_seconds)
                else:
                    print(f"[Fallback] '{model_name}' gagal setelah {MAX_RETRIES_PER_MODEL}x coba.")
    raise RuntimeError(f"Semua model gagal merespons. Error terakhir: {last_error}")

temperatures = [0.0 , 0.9]

for temp in temperatures:
    print("=" * 60)
    print(f"TEMPERATURE: {temp}")
    print("=" * 60)

    result_text, used_model = generate_with_retry_and_fallback(prompt, temp)
    print(f"(Model yang berhasil: {used_model})\n")
    print(result_text)
    print()