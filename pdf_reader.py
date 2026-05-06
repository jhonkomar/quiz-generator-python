from pypdf import PdfReader
import io
import re

def extract_text(file):
    reader = PdfReader(io.BytesIO(file.read()))
    teks = ""
    for page in reader.pages:
        teks += page.extract_text()
    return clean_text(teks)  # langsung clean sebelum di-return

def clean_text(teks):
    teks = teks.replace('\f', ' ')
    teks = re.sub(r'\n{3,}', '\n\n', teks)
    teks = re.sub(r' {2,}', ' ', teks)
    teks = teks.strip()
    return teks