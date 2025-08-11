# services/parser.py
import fitz  # PyMuPDF
import docx

def extract_text(file_path: str) -> str:
    if file_path.lower().endswith(".pdf"):
        return parse_pdf(file_path)
    elif file_path.lower().endswith(".docx"):
        return parse_docx(file_path)
    else:
        return "Unsupported file format"

def parse_pdf(file_path: str) -> str:
    text = ""
    pdf_doc = fitz.open(file_path)
    for page in pdf_doc:
        text += page.get_text()
    return clean_text(text)

def parse_docx(file_path: str) -> str:
    doc = docx.Document(file_path)
    text = "\n".join([para.text for para in doc.paragraphs])
    return clean_text(text)

def clean_text(text: str) -> str:
    # Basic cleanup
    text = text.replace("\n", " ").replace("\r", " ")
    return " ".join(text.split())
