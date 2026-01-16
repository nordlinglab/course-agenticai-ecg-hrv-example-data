#!/usr/bin/env python3
"""Extract text from PDF using PyPDF2."""
from PyPDF2 import PdfReader
from pathlib import Path

pdf_path = Path(__file__).parent / "Schmidt2018_WESAD.pdf"
output_path = Path(__file__).parent / "extracted_pypdf2.txt"

reader = PdfReader(pdf_path)
text_parts = []

for i, page in enumerate(reader.pages, 1):
    text = page.extract_text()
    if text:
        text_parts.append(f"=== PAGE {i} ===\n{text}")

full_text = "\n\n".join(text_parts)
output_path.write_text(full_text)
print(f"Extracted {len(reader.pages)} pages to {output_path}")
