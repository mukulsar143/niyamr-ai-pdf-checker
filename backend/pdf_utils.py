import PyPDF2
from io import BytesIO

def extract_pdf_text(file_bytes) -> str:
    # PyPDF2 accepts a file-like object
    reader = PyPDF2.PdfReader(BytesIO(file_bytes))
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text
