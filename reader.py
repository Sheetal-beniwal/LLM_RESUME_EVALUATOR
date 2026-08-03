import fitz
from docx import Document


def read_pdf(file_path):
   # Reads text from a PDF file.
    text = ""

    pdf = fitz.open(file_path)

    for page in pdf:
        text += page.get_text()

    pdf.close()
    return text


def read_docx(file_path):
    # Reads text from a DOCX file.
    doc = Document(file_path)

    text = ""

    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"

    return text


def read_file(file_path):
    # Determines the file type and reads text accordingly.

    if file_path.lower().endswith(".pdf"):
        return read_pdf(file_path)

    elif file_path.lower().endswith(".docx"):
        return read_docx(file_path)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")