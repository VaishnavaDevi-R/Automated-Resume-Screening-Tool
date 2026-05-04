from docx import Document
import pdfplumber

def extract_text(file):
    # Handle TXT properly
    if file.name.endswith(".txt"):
        return file.read().decode("utf-8")

    # PDF
    elif file.name.endswith(".pdf"):
        with pdfplumber.open(file) as pdf:
            return " ".join([p.extract_text() or "" for p in pdf.pages])

    # DOCX
    elif file.name.endswith(".docx"):
        doc = Document(file)
        return " ".join([p.text for p in doc.paragraphs])

    return ""
def clean_text(text):
    return text.lower()