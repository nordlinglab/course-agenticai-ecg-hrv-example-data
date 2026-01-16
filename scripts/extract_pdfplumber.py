#!/usr/bin/env python3
"""Extract text from PDF using pdfplumber."""
import pdfplumber
from pathlib import Path

pdf_path = Path(__file__).parent / "Schmidt2018_WESAD.pdf"
output_path = Path(__file__).parent / "extracted_pdfplumber.txt"

with pdfplumber.open(pdf_path) as pdf:
    text_parts = []
    for i, page in enumerate(pdf.pages, 1):
        text = page.extract_text()
        if text:
            text_parts.append(f"=== PAGE {i} ===\n{text}")

    full_text = "\n\n".join(text_parts)

output_path.write_text(full_text)
print(f"Extracted {len(pdf.pages)} pages to {output_path}")
