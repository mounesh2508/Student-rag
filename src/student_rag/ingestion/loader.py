from pathlib import Path

import pymupdf
from docx import Document


def extract_pdf(file_path: str) -> list[str]:
    pages = []

    with pymupdf.open(file_path) as document:
        for page in document:
            pages.append(page.get_text())

    return pages


def extract_txt(file_path: str) -> list[str]:
    text = Path(file_path).read_text(
        encoding="utf-8",
        errors="replace"
    )

    return [text]


def extract_docx(file_path: str) -> list[str]:
    document = Document(file_path)

    text = "\n".join(
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    )

    return [text]


def load_document(file_path: str) -> list[str]:
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return extract_pdf(file_path)

    elif extension == ".txt":
        return extract_txt(file_path)

    elif extension == ".docx":
        return extract_docx(file_path)

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )