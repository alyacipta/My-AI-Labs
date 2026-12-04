# Smart Study Assistant (CLI)

Asisten catatan belajar dan riset berbasis CLI yang meringkas teks catatan (`.txt` / `.md`), mengekstrak konsep kunci, dan menyusun pertanyaan latihan pemahaman dengan keluaran terstruktur (*structured output*).

## Struktur Proyek

```text
smart-study-assistant/
├── context.md          # System instruction & aturan strict grounding
├── schemas.py          # Definisi skema Pydantic (StudyNoteOutput)
├── main.py             # Entrypoint CLI (argparse), retry/fallback, & parsing output
├── cek_model.py        # Skrip bantu pengecekan daftar model API yang tersedia
├── samples/            # Contoh catatan uji & edge cases (.txt / .md)
├── requirements.txt    # Daftar dependensi Python
└── .env                # API key lokal (tidak di-commit ke Git)
```

## Cara Menjalankan

1. **Aktifkan virtual environment** (dari dalam folder `smart-study-assistant`):
   ```powershell
   .\venv\Scripts\activate
   ```

2. **Pasang dependensi** (jika belum terpasang):
   ```powershell
   pip install -r requirements.txt
   ```

3. **Siapkan file `.env`** di dalam folder `smart-study-assistant/` berisi API key Gemini:
   ```env
   GEMINI_API_KEY=api_key_kamu_di_sini
   ```

4. **Jalankan CLI** dengan mengarahkan ke file catatan `.txt` atau `.md`:
   ```powershell
   python main.py samples/01_pendek.txt
   ```

## Fitur Utama (Milestone Minggu 1)

- **Strict Grounding via `context.md`:** Membatasi ringkasan dan soal kuis agar tetap berpatokan pada teks input.
- **Structured Output (`StudyNoteOutput`):** Menggunakan `pydantic.BaseModel` dan `response_schema` untuk menghasilkan objek Python terstruktur (`summary`, `key_concepts`, `quiz_questions`).
- **Retry & Model Fallback:** Otomatis berpindah ke model cadangan saat terjadi kendala kapasitas (`503`) atau model yang sudah tidak tersedia (`404`).
