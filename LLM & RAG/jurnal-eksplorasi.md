# 🧭 Jurnal Eksplorasi AI Engineering — Desember 2026

> **Tujuan:** Bulan *"Tasting" (Coba-Rasa)* untuk merasakan langsung ritme kerja, siklus rekayasa, dan tantangan sehari-hari seorang **AI Engineer** sebelum mengunci satu jalur fokus utama karier di tahun 2027.  
> **Proyek Utama:** *Smart Study / Research Notes Assistant* (berevolusi dari CLI $\rightarrow$ RAG API $\rightarrow$ Evaluated & Traced System $\rightarrow$ Deployed Mini-App).

---

## 📜 Aturan Main "Mentor Harian" agar Tidak Tersesat

1. **Jangan maraton video:** Maksimal tonton **1 modul pendek per minggu** (~1–2 jam), sisanya **80% waktu** gunakan untuk ngoding, membaca dokumentasi resmi, dan menguji sistem.
2. **Gunakan AI sebagai *Reviewer*, bukan *Generator* penuh:** Biasakan menulis alur logika atau kerangka fungsi sendiri terlebih dahulu, baru minta AI mengecek titik lemahnya (*"Di skenario input seperti apa kode RAG ini bisa gagal atau halusinasi?"*).
3. **Catat setiap "gesekan" teknis:** Gunakan bagian log di bawah ini untuk mencatat setiap *bug*, perubahan sintaks *library*, kendala *token/latency*, atau hasil uji yang meleset.

---

## 🗺️ Ringkasan Milestone Mingguan

- [ ] **Minggu 1 (1–7 Des):** API, Context Engineering (`context.md`), & Structured Output (Pydantic CLI)
- [ ] **Minggu 2 (8–14 Des):** RAG Pipeline (*Chunking*, *Embeddings*, *Vector Store*) & FastAPI Backend
- [ ] **Minggu 3 (15–21 Des):** Observability (*Langfuse*), *Golden Dataset Eval* (25–30 soal), Guardrails, & *Model Routing*
- [ ] **Minggu 4 (22–31 Des):** Dockerization, *Cloud Deployment* ringan, UI Mini, & Evaluasi Diri

---

## 📝 Log Gesekan Teknis & Eksperimen

*Catat setiap kali menemui error, halusinasi model, perubahan SDK, atau temuan menarik selama ngoding.*

### Minggu 1 — API, Context & Structured Output

#### Day 1 — Environment Setup & Keamanan API Key
- **Tanggal:** 28 Nov 2026
- **Apa yang dicoba:** Setup lokal dengan `git sparse-checkout`, konfigurasi `.env` + `.gitignore`, dan instalasi `google-genai` di `venv`.
- **Gesekan / Bug yang muncul:** Hampir ter-commit `.env` lewat web GitHub (terblokir *Secret Scanning*), serta error `invalid path` NTFS Windows saat *checkout* folder repo lama.
- **Akar masalah & solusi:** Regenerate API key baru, menyimpan `.env` hanya secara lokal di VS Code, dan mengaktifkan `git config core.protectNTFS false`.

#### Day 2 — Eksplorasi `google-genai` SDK, `temperature`, & Mekanisme Fallback
- **Tanggal:** 1 Des 2026
- **Apa yang dicoba:** Menulis skrip uji perbandingan `temperature=0.0` vs `0.9` serta membangun fungsi `generate_with_retry_and_fallback`.
- **Gesekan / Bug yang muncul:**
  1. `gemini-2.5-flash` mengembalikan `404 NOT_FOUND` (deprecated untuk user baru).
  2. `gemini-3.8-flash` mengalami `503 UNAVAILABLE` (*high demand*), serta sempat terjadi bug indentasi yang membuat loop berhenti sebelum pindah ke model cadangan.
- **Akar masalah & solusi:**
  - Memperbaiki indentasi `raise RuntimeError` ke luar loop `MODELS` dan menambah fallback ke **`gemma-4-26b-a4b-it`** sehingga program tetap sukses tanpa *crash* (dengan *trade-off* tambahan *latency* ~3–4 detik saat terjadi *retry*).
  - **Hasil uji `temperature`:** `0.0` menghasilkan diksi lugas dan deterministik (cocok untuk Q&A/ringkasan RAG), sedangkan `0.9` menghasilkan diksi lebih metaforis dan variatif (cocok untuk *brainstorming* ide/kuis).

#### Day 3–5 — Context Engineering (`context.md`), Structured Output (`StudyNoteOutput`), & CLI Edge Cases
- **Tanggal:** 2–4 Des 2026
- **Apa yang dicoba:** Memisahkan aturan peran dan *strict grounding* ke `context.md`, membuat skema `StudyNoteOutput` dengan Pydantic di `schemas.py`, mengubah `main.py` menjadi CLI berbasis `argparse` untuk file `.txt`/`.md`, serta menguji berbagai *edge cases* (teks pendek 1 kalimat, teks teknis/kode, catatan berantakan, dan esai panjang).
- **Gesekan / Bug yang muncul:**
  1. **Stabilitas API & Free Tier:** `gemini-3.8-flash` sering terkena `503 UNAVAILABLE` (*high demand*) dan sempat membuat proses terminal *hang*, sementara `gemini-2.5-pro` mengembalikan `404 NOT_FOUND` untuk pengguna baru.
  2. **Perilaku Structured Output (`StudyNoteOutput`):** Pada teks pendek 1 kalimat, model sempat menyelipkan elemen kosong `''` di dalam `list[str]` dan memunculkan typo token (`"gallement?"`), sedangkan pada teks esai panjang (*privacy vs boundaries*) ringkasan, konsep kunci, dan soal latihannya jauh lebih tajam dan tetap patuh pada isi teks (*strict grounding*).
  3. **Minor bug pada output:** Sesekali muncul pengulangan kata kecil (seperti `"yang yang"` pada pertanyaan kuis) yang tetap perlu dicek manusia.
- **Akar masalah & solusi:**
  - Menghapus `gemini-2.5-pro` dari daftar `MODELS`, memindahkan `gemma-4-26b-a4b-it` ke urutan pertama, serta menurunkan `MAX_RETRIES_PER_MODEL = 1` sehingga waktu respons menjadi jauh lebih cepat tanpa membuang percobaan pada model yang sedang sibuk.
  - Menyaring string kosong saat menampilkan/menyimpan hasil dari `list[str]` dan mencatat perlunya verifikasi manusia untuk kualitas teks akhir.

### Minggu 2 — RAG Pipeline & Backend API
- **Tanggal:** 
- **Apa yang dicoba:** 
- **Gesekan / Bug / Halusinasi yang muncul:** 
- **Akar masalah & solusi:** 

### Minggu 3 — Observability, Eval & Model Routing
- **Tanggal:** 
- **Apa yang dicoba:** 
- **Hasil Uji (Akurasi / Latency / Token Cost):** 
- **Gesekan / Bug / Halusinasi yang muncul:** 
- **Akar masalah & solusi:** 

### Minggu 4 — Deployment & UI Mini
- **Tanggal:** 
- **Apa yang dicoba:** 
- **Gesekan / Bug saat Containerize / Deploy:** 
- **Akar masalah & solusi:** 

---

## 🎯 Checklist Evaluasi Akhir Bulan (31 Desember 2026)

*Di hari terakhir Desember, baca kembali seluruh catatan gesekan teknis di atas dan jawab 3 pertanyaan ini secara jujur sebagai penentu arah karier:*

- [ ] **1. Sensasi Debugging:**  
  *Saat jawaban RAG/LLM meleset dari 30 soal uji di Minggu 3, apakah aku merasa tertantang membedah pipeline-nya (retrieval vs generation) atau justru cepat bosan?*
  > **Refleksiku:** *(Tulis jawaban jujurmu di sini...)*

- [ ] **2. Fokus Sistem vs Model:**  
  *Apakah aku lebih menikmati merakit alur produk (API, data, evaluasi, deployment) dibanding melatih/mengutak-atik arsitektur model seperti di proyek Computer Vision?*
  > **Refleksiku:** *(Tulis jawaban jujurmu di sini...)*

- [ ] **3. Kecepatan Perubahan:**  
  *Apakah ritme membaca dokumentasi baru dan menyesuaikan SDK yang cepat berubah terasa seru sebagai energi utama karierku ke depan?*
  > **Refleksiku:** *(Tulis jawaban jujurmu di sini...)*

---

### 📌 Keputusan Akhir Arah Fokus 2027
- **Pilihan Jalur Utama:** `[ ] AI Engineering` | `[ ] ML / Computer Vision` | `[ ] Software / Backend Engineering` | `[ ] Lainnya: ...`
- **Alasan Utama:** *(Ringkas dalam 2–3 kalimat berdasarkan pengalaman 30 hari ini)*
