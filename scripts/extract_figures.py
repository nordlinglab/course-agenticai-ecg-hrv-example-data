#!/usr/bin/env python3
# Copyright 2026 Torbjörn E. M. Nordling
# SPDX-License-Identifier: Apache-2.0
"""Extract figures/images from PDF files using PyMuPDF.

Extracts embedded images from a single PDF or all PDFs in a folder,
saving them in their original format with consistent naming.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

__version__ = "1.0.0"


def extract_images(
    pdf_path: Path,
    *,
    min_bytes: int = 5000,
    min_width: int = 100,
    min_height: int = 100,
) -> list[dict]:
    """Extract images from a PDF, filtering by size thresholds.

    Returns a list of dicts with keys: xref, bytes, ext, width, height, page.
    Deduplicates by xref so the same embedded image is only returned once.
    """
    import fitz  # PyMuPDF

    doc = fitz.open(pdf_path)
    seen_xrefs: set[int] = set()
    images: list[dict] = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        for img in page.get_images(full=True):
            xref = img[0]
            if xref in seen_xrefs:
                continue
            seen_xrefs.add(xref)

            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            width = base_image.get("width", 0)
            height = base_image.get("height", 0)

            if len(image_bytes) < min_bytes:
                continue
            if width < min_width or height < min_height:
                continue

            images.append(
                {
                    "xref": xref,
                    "bytes": image_bytes,
                    "ext": base_image["ext"],
                    "width": width,
                    "height": height,
                    "page": page_num + 1,
                }
            )

    doc.close()
    return images


def save_images(
    images: list[dict],
    pdf_path: Path,
    output_dir: Path,
    *,
    quiet: bool = False,
) -> list[Path]:
    """Save extracted images to disk.

    Files are named {pdf_stem}-figure{N}.{ext} where N is 1-based.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    stem = pdf_path.stem
    saved: list[Path] = []

    for i, img in enumerate(images, 1):
        filename = f"{stem}-figure{i}.{img['ext']}"
        filepath = output_dir / filename
        filepath.write_bytes(img["bytes"])
        saved.append(filepath)
        if not quiet:
            print(
                f"  {filename}  (page {img['page']}, "
                f"{img['width']}x{img['height']}, "
                f"{len(img['bytes']):,} bytes)"
            )

    return saved


def process_single_pdf(
    pdf_path: Path,
    output: Path | None,
    *,
    min_bytes: int = 5000,
    min_width: int = 100,
    min_height: int = 100,
    quiet: bool = False,
) -> list[Path]:
    """Extract and save figures from a single PDF."""
    if not quiet:
        print(f"Extracting figures from: {pdf_path.name}")

    images = extract_images(
        pdf_path,
        min_bytes=min_bytes,
        min_width=min_width,
        min_height=min_height,
    )

    if not images:
        if not quiet:
            print("  No figures found.")
        return []

    output_dir = output if output else pdf_path.parent
    saved = save_images(images, pdf_path, output_dir, quiet=quiet)

    if not quiet:
        print(f"  {len(saved)} figure(s) extracted.")

    return saved


def process_folder(
    folder_path: Path,
    output: Path | None,
    *,
    min_bytes: int = 5000,
    min_width: int = 100,
    min_height: int = 100,
    min_figures: int = 1,
    quiet: bool = False,
) -> dict[Path, list[Path]]:
    """Extract figures from all PDFs in a folder."""
    pdfs = sorted(folder_path.glob("*.pdf"))
    if not pdfs:
        if not quiet:
            print(f"No PDF files found in {folder_path}")
        return {}

    if not quiet:
        print(f"Found {len(pdfs)} PDF(s) in {folder_path}\n")

    output_dir = output if output else folder_path
    results: dict[Path, list[Path]] = {}

    for pdf_path in pdfs:
        images = extract_images(
            pdf_path,
            min_bytes=min_bytes,
            min_width=min_width,
            min_height=min_height,
        )

        if len(images) < min_figures:
            if not quiet:
                print(
                    f"Skipping {pdf_path.name}: "
                    f"{len(images)} figure(s) < min_figures={min_figures}"
                )
            continue

        if not quiet:
            print(f"{pdf_path.name}: {len(images)} figure(s)")

        saved = save_images(images, pdf_path, output_dir, quiet=quiet)
        results[pdf_path] = saved
        if not quiet:
            print()

    return results


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Extract figures/images from PDF files using PyMuPDF.",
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
        help="Output folder (default: alongside input)",
    )
    parser.add_argument(
        "--min-bytes",
        type=int,
        default=5000,
        metavar="N",
        help="Min image size in bytes (default: 5000)",
    )
    parser.add_argument(
        "--min-width",
        type=int,
        default=100,
        metavar="N",
        help="Min image width in px (default: 100)",
    )
    parser.add_argument(
        "--min-height",
        type=int,
        default=100,
        metavar="N",
        help="Min image height in px (default: 100)",
    )
    parser.add_argument(
        "--min-figures",
        type=int,
        default=1,
        metavar="N",
        help="Folder mode: skip PDFs with fewer than N figures (default: 1)",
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
        import fitz  # noqa: F401
    except ImportError:
        print(
            "Error: PyMuPDF is required. Install with: pip install PyMuPDF",
            file=sys.stderr,
        )
        sys.exit(1)

    if input_path.is_file():
        saved = process_single_pdf(
            input_path,
            args.output,
            min_bytes=args.min_bytes,
            min_width=args.min_width,
            min_height=args.min_height,
            quiet=args.quiet,
        )
        if not saved:
            sys.exit(1)
    elif input_path.is_dir():
        results = process_folder(
            input_path,
            args.output,
            min_bytes=args.min_bytes,
            min_width=args.min_width,
            min_height=args.min_height,
            min_figures=args.min_figures,
            quiet=args.quiet,
        )
        if not results:
            sys.exit(1)
    else:
        print(f"Error: {input_path} is not a file or directory.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
