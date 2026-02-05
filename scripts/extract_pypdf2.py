#!/usr/bin/env python3
# Copyright 2026 Torbjörn E. M. Nordling
# SPDX-License-Identifier: Apache-2.0
"""Extract text from PDF files as Markdown with figure references using PyPDF2.

Produces a Markdown file per PDF with text content and image links
that match the naming convention of extract_figures.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

__version__ = "1.0.0"

# Patterns that identify figure captions in extracted text
_FIGURE_PATTERNS = [
    re.compile(r"(Figure\s+(\d+)[.:]\s*(.*))", re.IGNORECASE),
    re.compile(r"(Fig\.\s*(\d+)[.:]\s*(.*))", re.IGNORECASE),
    re.compile(r"(Fig\s+(\d+)[.:]\s*(.*))", re.IGNORECASE),
]


def _find_figure_captions(text: str) -> list[dict]:
    """Find figure caption lines in a block of text.

    Returns a list of dicts with keys: number, caption, full_match.
    """
    captions: list[dict] = []
    seen: set[int] = set()
    for pattern in _FIGURE_PATTERNS:
        for m in pattern.finditer(text):
            fig_num = int(m.group(2))
            if fig_num in seen:
                continue
            seen.add(fig_num)
            caption = m.group(3).strip().rstrip(".")
            captions.append(
                {
                    "number": fig_num,
                    "caption": caption,
                    "full_match": m.group(1),
                }
            )
    captions.sort(key=lambda c: c["number"])
    return captions


def _count_images_on_page(page) -> int:
    """Count XObject images on a PyPDF2 page."""
    count = 0
    try:
        resources = page.get("/Resources")
        if resources is None:
            return 0
        xobjects = resources.get("/XObject")
        if xobjects is None:
            return 0
        try:
            xobjects = xobjects.get_object()
        except Exception:
            return 0
        for obj_name in xobjects:
            try:
                obj = xobjects[obj_name]
                if obj.get("/Subtype") == "/Image":
                    count += 1
            except Exception:
                continue
    except Exception:
        pass
    return count


def extract_text_with_figures(
    pdf_path: Path,
    *,
    quiet: bool = False,
) -> str:
    """Extract text from a PDF and return Markdown with figure links.

    Figure image links use the naming convention from extract_figures.py:
    {pdf_stem}-figure{N}.png
    """
    from PyPDF2 import PdfReader

    stem = pdf_path.stem
    reader = PdfReader(pdf_path)
    md_parts: list[str] = []
    seen_figures: set[int] = set()

    for page_num, page in enumerate(reader.pages, 1):
        text = page.extract_text() or ""

        # Find figure captions in the text
        captions = _find_figure_captions(text)

        # Insert Markdown image links at caption locations
        for cap in captions:
            fig_num = cap["number"]
            if fig_num in seen_figures:
                continue
            seen_figures.add(fig_num)
            caption_text = cap["caption"] if cap["caption"] else f"Figure {fig_num}"
            img_link = f"![Figure {fig_num}: {caption_text}]({stem}-figure{fig_num}.png)"
            text = text.replace(
                cap["full_match"],
                f"{img_link}\n\n*{cap['full_match']}*",
            )

        md_parts.append(f"## Page {page_num}\n\n{text}")

    markdown = f"# {stem}\n\n" + "\n\n---\n\n".join(md_parts) + "\n"
    return markdown


def process_single_pdf(
    pdf_path: Path,
    output: Path | None,
    *,
    quiet: bool = False,
) -> Path:
    """Extract text from a single PDF and write a Markdown file."""
    if not quiet:
        print(f"Extracting text from: {pdf_path.name}")

    markdown = extract_text_with_figures(pdf_path, quiet=quiet)

    if output and output.suffix == ".md":
        out_path = output
    elif output:
        output.mkdir(parents=True, exist_ok=True)
        out_path = output / f"{pdf_path.stem}.md"
    else:
        out_path = pdf_path.with_suffix(".md")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(markdown, encoding="utf-8")

    if not quiet:
        print(f"  Written: {out_path}")

    return out_path


def process_folder(
    folder_path: Path,
    output: Path | None,
    *,
    quiet: bool = False,
) -> dict[Path, Path]:
    """Extract text from all PDFs in a folder."""
    pdfs = sorted(folder_path.glob("*.pdf"))
    if not pdfs:
        if not quiet:
            print(f"No PDF files found in {folder_path}")
        return {}

    if not quiet:
        print(f"Found {len(pdfs)} PDF(s) in {folder_path}\n")

    output_dir = output if output else folder_path
    results: dict[Path, Path] = {}

    for pdf_path in pdfs:
        out_path = process_single_pdf(pdf_path, output_dir, quiet=quiet)
        results[pdf_path] = out_path

    return results


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Extract text from PDF files as Markdown with figure references "
            "using PyPDF2."
        ),
    )
    parser.add_argument(
        "input",
        type=Path,
        help="PDF file or folder of PDFs",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Output .md file or folder (default: {stem}.md alongside input)",
    )
    parser.add_argument(
        "-q",
        "--quiet",
        action="store_true",
        help="Suppress progress output",
    )
    parser.add_argument(
        "-V",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    input_path: Path = args.input.resolve()

    if not input_path.exists():
        print(f"Error: {input_path} does not exist.", file=sys.stderr)
        sys.exit(1)

    try:
        from PyPDF2 import PdfReader  # noqa: F401
    except ImportError:
        print(
            "Error: PyPDF2 is required. Install with: pip install PyPDF2",
            file=sys.stderr,
        )
        sys.exit(1)

    if input_path.is_file():
        process_single_pdf(input_path, args.output, quiet=args.quiet)
    elif input_path.is_dir():
        results = process_folder(input_path, args.output, quiet=args.quiet)
        if not results:
            sys.exit(1)
    else:
        print(f"Error: {input_path} is not a file or directory.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
