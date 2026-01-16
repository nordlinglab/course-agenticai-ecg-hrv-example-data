#!/usr/bin/env python3
"""
Extract figures from Schmidt2018_WESAD.pdf

This script tries multiple methods to extract figures from the PDF:
1. PyMuPDF (fitz) - Best for extracting embedded images in original format
2. pdfplumber - Alternative image extraction
3. PyPDF2 - Basic image metadata extraction

Based on the WESAD paper, there are 2 figures:
- Figure 1: Placement of RespiBAN and sensors (page 4)
- Figure 2: Study protocol diagram (page 5)

Usage:
    python extract_figures.py

Output:
    figures/Schmidt2018_WESAD_Fig1_RespiBAN_sensor_placement.png
    figures/Schmidt2018_WESAD_Fig2_study_protocol_versions.png
"""

import sys
from pathlib import Path

# Setup paths
script_dir = Path(__file__).parent
data_group_dir = script_dir.parent  # data-group/
pdf_path = data_group_dir / "docs" / "Schmidt2018_WESAD.pdf"
output_dir = data_group_dir / "figures"
output_dir.mkdir(exist_ok=True)

# Figure naming based on WESAD paper content
FIGURE_INFO = {
    # (page_number, figure_number, description)
    # Based on manual review of the paper
}

print("=" * 60)
print("PDF FIGURE EXTRACTION - Schmidt2018_WESAD.pdf")
print("=" * 60)
print(f"\nPDF path: {pdf_path}")
print(f"Output dir: {output_dir}")
print(f"PDF exists: {pdf_path.exists()}")

if not pdf_path.exists():
    print("\nERROR: PDF file not found!")
    sys.exit(1)

extracted_images = []

# =============================================================================
# Method 1: PyMuPDF (fitz) - Best for embedded image extraction
# =============================================================================
def extract_with_pymupdf():
    """Extract images using PyMuPDF (best quality, preserves original format)."""
    try:
        import fitz  # PyMuPDF
        print("\n" + "-" * 60)
        print("Method 1: PyMuPDF (fitz)")
        print("-" * 60)

        doc = fitz.open(pdf_path)
        images = []

        for page_num in range(len(doc)):
            page = doc[page_num]
            image_list = page.get_images(full=True)

            print(f"Page {page_num + 1}: {len(image_list)} embedded images")

            for img_idx, img in enumerate(image_list):
                xref = img[0]  # Image reference number
                base_image = doc.extract_image(xref)

                image_bytes = base_image["image"]
                image_ext = base_image["ext"]
                width = base_image.get("width", 0)
                height = base_image.get("height", 0)
                colorspace = base_image.get("colorspace", "unknown")

                images.append({
                    'page': page_num + 1,
                    'index': img_idx + 1,
                    'xref': xref,
                    'bytes': image_bytes,
                    'ext': image_ext,
                    'width': width,
                    'height': height,
                    'colorspace': colorspace,
                    'size': len(image_bytes)
                })

                print(f"  Image {img_idx + 1}: {width}x{height} {image_ext} "
                      f"({len(image_bytes):,} bytes) - {colorspace}")

        doc.close()
        return images

    except ImportError:
        print("PyMuPDF (fitz) not installed. Install with: pip install PyMuPDF")
        return None
    except Exception as e:
        print(f"PyMuPDF error: {e}")
        return None


# =============================================================================
# Method 2: pdfplumber - Alternative extraction
# =============================================================================
def extract_with_pdfplumber():
    """Extract images using pdfplumber."""
    try:
        import pdfplumber
        from PIL import Image
        import io

        print("\n" + "-" * 60)
        print("Method 2: pdfplumber")
        print("-" * 60)

        images = []

        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, 1):
                page_images = page.images

                print(f"Page {page_num}: {len(page_images)} images detected")

                for i, img_info in enumerate(page_images):
                    # pdfplumber provides bounding box info
                    x0, y0, x1, y1 = img_info.get('x0', 0), img_info.get('top', 0), \
                                     img_info.get('x1', 0), img_info.get('bottom', 0)
                    width = x1 - x0
                    height = y1 - y0

                    print(f"  Image {i + 1}: bbox ({x0:.0f}, {y0:.0f}) - "
                          f"({x1:.0f}, {y1:.0f}), size: {width:.0f}x{height:.0f}")

                    images.append({
                        'page': page_num,
                        'index': i + 1,
                        'x0': x0, 'y0': y0, 'x1': x1, 'y1': y1,
                        'width': width,
                        'height': height
                    })

        return images

    except ImportError:
        print("pdfplumber not installed. Install with: pip install pdfplumber")
        return None
    except Exception as e:
        print(f"pdfplumber error: {e}")
        return None


# =============================================================================
# Method 3: PyPDF2 - Basic extraction
# =============================================================================
def extract_with_pypdf2():
    """Extract images using PyPDF2."""
    try:
        from PyPDF2 import PdfReader

        print("\n" + "-" * 60)
        print("Method 3: PyPDF2")
        print("-" * 60)

        reader = PdfReader(pdf_path)
        images = []

        for page_num, page in enumerate(reader.pages, 1):
            resources = page.get('/Resources', {})
            if resources is None:
                continue

            xobjects = resources.get('/XObject', {})
            if xobjects is None:
                continue

            try:
                xobjects = xobjects.get_object()
            except:
                continue

            img_count = 0
            for obj_name in xobjects:
                try:
                    obj = xobjects[obj_name]
                    if obj.get('/Subtype') == '/Image':
                        img_count += 1
                        width = obj.get('/Width', 0)
                        height = obj.get('/Height', 0)
                        filter_type = obj.get('/Filter', 'unknown')
                        color_space = obj.get('/ColorSpace', 'unknown')

                        # Try to get raw image data
                        try:
                            data = obj.get_data()
                            size = len(data) if data else 0
                        except:
                            size = 0

                        images.append({
                            'page': page_num,
                            'name': str(obj_name),
                            'width': width,
                            'height': height,
                            'filter': str(filter_type),
                            'colorspace': str(color_space),
                            'size': size
                        })

                        print(f"Page {page_num}: {obj_name} - {width}x{height}, "
                              f"Filter: {filter_type}")
                except Exception as e:
                    continue

        return images

    except ImportError:
        print("PyPDF2 not installed. Install with: pip install PyPDF2")
        return None
    except Exception as e:
        print(f"PyPDF2 error: {e}")
        return None


# =============================================================================
# Save extracted images with proper naming
# =============================================================================
def save_images(images, method_name):
    """Save extracted images with descriptive names."""
    if not images:
        return []

    saved_files = []

    # Filter to only significant images (>1000 bytes, reasonable dimensions)
    significant_images = []
    for img in images:
        if 'bytes' in img:  # PyMuPDF format
            # Filter out tiny images (icons, etc.)
            if img['size'] > 5000 and img['width'] > 100 and img['height'] > 100:
                significant_images.append(img)

    print(f"\nFiltering: {len(images)} total → {len(significant_images)} significant images")

    # Name images based on order (figures appear in paper order)
    figure_names = {
        1: "Fig1_RespiBAN_sensor_placement",
        2: "Fig2_study_protocol_versions",
    }

    for i, img in enumerate(significant_images, 1):
        if 'bytes' in img:
            fig_name = figure_names.get(i, f"image_{i:02d}")
            filename = f"Schmidt2018_WESAD_{fig_name}.{img['ext']}"
            filepath = output_dir / filename

            with open(filepath, 'wb') as f:
                f.write(img['bytes'])

            saved_files.append(filepath)
            print(f"Saved: {filename} ({img['width']}x{img['height']}, "
                  f"{img['size']:,} bytes)")

    return saved_files


# =============================================================================
# Main execution
# =============================================================================
if __name__ == "__main__":
    # Try PyMuPDF first (best quality)
    images = extract_with_pymupdf()

    if images:
        saved = save_images(images, "PyMuPDF")
        if saved:
            print(f"\n{'=' * 60}")
            print(f"SUCCESS: Extracted {len(saved)} figures using PyMuPDF")
            print(f"{'=' * 60}")
            print(f"\nOutput directory: {output_dir}")
            for f in saved:
                print(f"  - {f.name}")
            sys.exit(0)

    # Fallback to pdfplumber
    pdfplumber_images = extract_with_pdfplumber()

    # Fallback to PyPDF2
    pypdf2_images = extract_with_pypdf2()

    print(f"\n{'=' * 60}")
    print("SUMMARY")
    print(f"{'=' * 60}")
    print("\nRecommended approach if automatic extraction failed:")
    print("1. Install PyMuPDF: pip install PyMuPDF")
    print("2. Re-run this script")
    print("\nAlternative: Use command-line tools:")
    print("  brew install poppler  # macOS")
    print("  pdfimages -all Schmidt2018_WESAD.pdf figures/img")
    print("\nManual approach:")
    print("  Open PDF in Preview/Acrobat, select figure, copy, paste to image editor")
