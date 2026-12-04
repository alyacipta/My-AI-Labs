import argparse
import os
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError
from schemas import StudyNoteOutput

BASE_DIR = Path(__file__).parent
system_context = (BASE_DIR / "context.md").read_text(encoding="utf-8")

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY tidak ditemukan. Pastikan sudah tersimpan di file .env")

client = genai.Client(api_key=api_key)

# Urutan model: taruh yang paling lancar di depan
MODELS = ["gemma-4-26b-a4b-it", "gemma-4-31b-it", "gemini-3.8-flash"]
MAX_RETRIES_PER_MODEL = 1
ALLOWED_EXTENSIONS = {".txt", ".md"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Smart Study Assistant CLI — ringkas catatan kuliah/riset (.txt atau .md) ke StudyNoteOutput."
    )
    parser.add_argument(
        "file_path",
        type=str,
        help="Path ke file catatan (.txt atau .md), misalnya: samples/01_pendek.txt",
    )
    return parser.parse_args()


def load_note_file(raw_path: str) -> tuple[Path, str]:
    target = Path(raw_path)
    if not target.is_absolute():
        # Cek relatif terhadap folder proyek dulu, lalu relatif terhadap direktori kerja saat ini
        candidate = BASE_DIR / target
        target = candidate if candidate.exists() else Path.cwd() / target

    if not target.exists() or not target.is_file():
        raise FileNotFoundError(f"File tidak ditemukan: {raw_path}")

    ext = target.suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError(
            f"Format file '{ext}' belum didukung. Gunakan file dengan ekstensi: {', '.join(sorted(ALLOWED_EXTENSIONS))}"
        )

    content = target.read_text(encoding="utf-8").strip()
    if not content:
        raise ValueError(f"File '{target.name}' kosong.")

    return target, content


def generate_with_retry_and_fallback(
    prompt_text: str,
    temp: float,
    config: types.GenerateContentConfig | None = None,
):
    last_error = None
    active_config = (
        config
        if config is not None
        else types.GenerateContentConfig(temperature=temp)
    )

    for model_name in MODELS:
        for attempt in range(1, MAX_RETRIES_PER_MODEL + 1):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt_text,
                    config=active_config,
                )
                return response, model_name
            except APIError as e:
                last_error = e
                if e.code == 404:
                    print(f"[Fallback] Model '{model_name}' tidak tersedia (404), pindah model...")
                    break

                if attempt < MAX_RETRIES_PER_MODEL:
                    wait_seconds = attempt * 1.5
                    print(
                        f"[Retry] '{model_name}' gagal (kode {e.code}), "
                        f"coba lagi {wait_seconds}s (percobaan {attempt}/{MAX_RETRIES_PER_MODEL})..."
                    )
                    time.sleep(wait_seconds)
                else:
                    print(f"[Fallback] '{model_name}' gagal (kode {e.code}), pindah model...")

    raise RuntimeError(f"Semua model gagal merespons. Error terakhir: {last_error}")


def main() -> None:
    args = parse_args()
    file_path, note_content = load_note_file(args.file_path)

    structured_config = types.GenerateContentConfig(
        system_instruction=system_context,
        temperature=0.2,
        response_mime_type="application/json",
        response_schema=StudyNoteOutput,
    )

    prompt_text = (
        f"Nama file: {file_path.name}\n"
        f"Ringkas dan buatkan catatan belajar berdasarkan isi teks berikut saja:\n\n{note_content}"
    )

    response, used_model = generate_with_retry_and_fallback(
        prompt_text=prompt_text,
        temp=0.2,
        config=structured_config,
    )

    note: StudyNoteOutput = response.parsed
    print("=" * 60)
    print(f"FILE: {file_path.name} | MODEL: {used_model}")
    print("=" * 60)
    print("\n[SUMMARY]")
    print(note.summary)

    print("\n[KEY CONCEPTS]")
    for concept in note.key_concepts:
        if concept.strip():
            print(f"- {concept}")

    print("\n[QUIZ QUESTIONS]")
    for idx, question in enumerate(note.quiz_questions, start=1):
        if question.strip():
            print(f"{idx}. {question}")


if __name__ == "__main__":
    main()