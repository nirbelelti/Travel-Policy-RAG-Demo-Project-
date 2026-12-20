"""Show how policy PDFs are read: title, headings, sub-headings and text, plus the chunks they become.

    python scripts/convert_policies.py [PDF ...] [--json]

With no arguments it reads every PDF in data/uploads/pdf. It uses the same reader and chunker as the app,
so what you see here is exactly what gets indexed. --json prints the raw blocks for other tools.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from travel_rag.chunking import chunk_blocks  # noqa: E402
from travel_rag.pdf import read_blocks  # noqa: E402

DEFAULT_DIR = ROOT / "data" / "uploads" / "pdf"


def outline(blocks: list[tuple[str, str]]) -> list[str]:
    lines, depth = [], 0
    for kind, text in blocks:
        if kind == "title":
            depth = 0
        elif kind != "paragraph":
            depth = int(kind[1:])
        shown = text if len(text) <= 90 else text[:89] + "…"
        indent = depth + 1 if kind == "paragraph" else depth
        lines.append(f"  {'  ' * indent}{shown}  [{'text' if kind == 'paragraph' else kind}]")
    return lines


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pdfs", nargs="*", type=Path, help=f"default: every PDF in {DEFAULT_DIR.relative_to(ROOT)}")
    ap.add_argument("--json", action="store_true", help="print the raw (kind, text) blocks as JSON")
    args = ap.parse_args()

    paths = args.pdfs or sorted(DEFAULT_DIR.glob("*.pdf"))
    if not paths:
        sys.exit(f"No PDFs found in {DEFAULT_DIR}")
    failed, report = 0, {}
    for path in paths:
        try:
            blocks = read_blocks(path, path.stem)
        except ValueError as err:  # e.g. a scanned PDF with no text layer
            print(f"ERROR {err}", file=sys.stderr)
            failed += 1
            continue
        report[path.name] = blocks
        if not args.json:
            print(path.name)
            print("\n".join(outline(blocks)))
            print(f"  -> {len(chunk_blocks(blocks, path.stem))} chunks\n")
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
