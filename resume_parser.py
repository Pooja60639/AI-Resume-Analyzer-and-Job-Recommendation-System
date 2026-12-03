from io import BytesIO
from pypdf import PdfReader
from docx import Document

MAX_BYTES = 5 * 1024 * 1024

def extract_resume(filename, data):
    if not data or len(data) > MAX_BYTES:
        raise ValueError('Resume must be nonempty and at most 5 MB.')
    suffix = filename.lower().rsplit('.', 1)[-1]
    if suffix == 'pdf':
        reader = PdfReader(BytesIO(data))
        if reader.is_encrypted:
            raise ValueError('Password-protected PDFs are not supported.')
        text = '\n'.join(page.extract_text() or '' for page in reader.pages)
    elif suffix == 'docx':
        doc = Document(BytesIO(data))
        text = '\n'.join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for row in t.rows for c in row.cells])
    else:
        raise ValueError('Only PDF and DOCX files are supported.')
    if not text.strip():
        raise ValueError('No selectable text found. Scanned PDFs require OCR, which is not included.')
    return text
