from pathlib import Path

from docx import Document
from pypdf import PdfReader


class FileParser:
    @staticmethod
    def extract_text(file_path: Path) -> str:
        extension = file_path.suffix.lower()

        if extension == ".pdf":
            return FileParser._extract_pdf(file_path)

        if extension == ".docx":
            return FileParser._extract_docx(file_path)

        if extension == ".txt":
            return FileParser._extract_txt(file_path)

        raise ValueError(f"Unsupported file type: {extension}")

    @staticmethod
    def _extract_pdf(file_path: Path) -> str:
        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"

        return text.strip()

    @staticmethod
    def _extract_docx(file_path: Path) -> str:
        document = Document(file_path)

        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        ).strip()

    @staticmethod
    def _extract_txt(file_path: Path) -> str:
        return file_path.read_text(
            encoding="utf-8",
            errors="ignore",
        ).strip()