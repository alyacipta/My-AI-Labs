from pydantic import BaseModel, Field


class StudyNoteOutput(BaseModel):
    summary: str = Field(
        description="Ringkasan padat materi berdasarkan teks input saja, tanpa informasi luar."
    )
    key_concepts: list[str] = Field(
        description="Daftar konsep atau istilah kunci utama yang muncul pada teks input."
    )
    quiz_questions: list[str] = Field(
        description="Daftar pertanyaan latihan pemahaman berdasarkan isi teks input."
    )