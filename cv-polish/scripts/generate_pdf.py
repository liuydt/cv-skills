#!/usr/bin/env python3
"""Convert a self-contained HTML CV to a text-based PDF with Playwright.

Requires Python 3.10+ and Playwright >= 1.50 with Chromium installed
(the script uses the tagged=True / outline=True options of page.pdf()).
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def _pdfinfo(pdf_path: Path) -> dict[str, str]:
    """Return selected pdfinfo fields when Poppler is available."""
    if not shutil.which("pdfinfo"):
        return {}
    result = subprocess.run(
        ["pdfinfo", str(pdf_path)],
        check=True,
        capture_output=True,
        text=True,
    )
    fields = {}
    for line in result.stdout.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def _has_extractable_text(pdf_path: Path) -> bool | None:
    """Check for extractable text when pdftotext is available."""
    if not shutil.which("pdftotext"):
        return None
    result = subprocess.run(
        ["pdftotext", str(pdf_path), "-"],
        check=True,
        capture_output=True,
        text=True,
    )
    return bool(result.stdout.strip())


def html_to_pdf(
    html_path: str | Path,
    pdf_path: str | Path | None = None,
    page_size: str = "A4",
) -> Path:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise RuntimeError(
            "Playwright >= 1.50 is required (this script uses the tagged/outline "
            "PDF options). Install it only with the user's permission, then "
            "install Chromium."
        ) from exc

    html_path = Path(html_path).resolve()
    if not html_path.is_file():
        raise FileNotFoundError(f"HTML file not found: {html_path}")
    if html_path.suffix.lower() not in {".html", ".htm"}:
        raise ValueError(f"Expected an HTML file, got: {html_path.name}")

    output_path = (
        html_path.with_suffix(".pdf")
        if pdf_path is None
        else Path(pdf_path).resolve()
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page()
            page.goto(html_path.as_uri(), wait_until="networkidle")
            page.evaluate("document.fonts ? document.fonts.ready : Promise.resolve()")
            page.emulate_media(media="print")
            page.add_style_tag(content=f"@page {{ size: {page_size}; margin: 0; }}")
            page.pdf(
                path=str(output_path),
                format=page_size,
                prefer_css_page_size=True,
                margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
                print_background=True,
                outline=True,
                tagged=True,
            )
        finally:
            browser.close()

    info = _pdfinfo(output_path)
    pages = info.get("Pages", "unknown")
    actual_size = info.get("Page size", "not checked")
    print(f"PDF generated: {output_path}")
    print(f"Pages: {pages}; page size: {actual_size}")

    extractable = _has_extractable_text(output_path)
    if extractable is False:
        raise RuntimeError("Generated PDF contains no extractable text")
    if extractable is None:
        print("Warning: pdftotext is unavailable; text extraction was not verified.")
    else:
        print("Extractable text: verified")
    return output_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html_path", help="Path to the source HTML file")
    parser.add_argument("pdf_output_path", nargs="?", help="Optional output PDF path")
    parser.add_argument(
        "--page-size",
        choices=("A4", "Letter"),
        default="A4",
        help="Use A4 for UK/Australia and Letter for the US (default: A4)",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    try:
        html_to_pdf(args.html_path, args.pdf_output_path, args.page_size)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
