#!/usr/bin/env python
"""Extract basic paper text and metadata from a PDF for paper-share-builder."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="Path to the input PDF")
    parser.add_argument("--out", type=Path, help="Optional JSON output path")
    parser.add_argument("--max-pages", type=int, default=6, help="Pages to include in text preview")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        import fitz  # PyMuPDF
    except Exception as exc:  # pragma: no cover - environment message
        raise SystemExit(f"PyMuPDF/fitz is required: {exc}")

    doc = fitz.open(args.pdf)
    pages = []
    for index in range(min(args.max_pages, doc.page_count)):
        text = doc.load_page(index).get_text("text")
        pages.append({"page": index + 1, "text": text})

    result = {
        "pdf": str(args.pdf.resolve()),
        "page_count": doc.page_count,
        "metadata": doc.metadata,
        "preview_pages": pages,
    }

    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
