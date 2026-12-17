import json
import fitz  # pymupdf
from docx import Document

def extract_text_from_pdf(file) -> str:
    doc = fitz.open(stream=file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text.strip()

def extract_text_from_docx(file) -> str:
    doc = Document(file)
    text = "\n".join([para.text for para in doc.paragraphs if para.text.strip()])
    return text.strip()

class UnsupportedDocumentError(ValueError):
    """Berkas unggahan tidak didukung, rusak, atau tidak berisi teks."""


def extract_cv_text(file) -> str:
    filename = (file.filename or "").lower()
    try:
        if filename.endswith(".pdf"):
            text = extract_text_from_pdf(file)
        elif filename.endswith(".docx"):
            text = extract_text_from_docx(file)
        else:
            raise UnsupportedDocumentError("Format berkas tidak didukung. Unggah berkas PDF atau DOCX.")
    except UnsupportedDocumentError:
        raise
    except Exception:
        raise UnsupportedDocumentError("Berkas tidak dapat dibaca. Pastikan berkas PDF atau DOCX tidak rusak.")
    if not text:
        raise UnsupportedDocumentError("Teks tidak ditemukan pada berkas. Unggah dokumen yang berisi teks.")
    return text


