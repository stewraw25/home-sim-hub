#!/usr/bin/env python3
"""Audit image alt text, SVG aria-labels and figure captions in docs/.

Exits 0 if every <img> has alt, every role="img" SVG has aria-label,
and every figure.diagram-box has a figcaption. Decorative header logo
SVGs may use aria-hidden="true" instead of role=img.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

IMG_RE = re.compile(r"<img\b[^>]*>", re.I)
SVG_RE = re.compile(r"<svg\b[^>]*>", re.I)
FIGURE_RE = re.compile(r"<figure\b[^>]*class=\"[^\"]*\bdiagram-box\b[^\"]*\"[^>]*>.*?</figure>", re.I | re.S)


def main() -> int:
    errors = []
    img_count = 0
    svg_labelled = 0
    figures = 0
    missing_illustrative = []
    for html in sorted(DOCS.rglob("*.html")):
        text = html.read_text()
        rel = html.relative_to(DOCS)
        for tag in IMG_RE.findall(text):
            img_count += 1
            if not re.search(r"\balt=", tag, re.I):
                errors.append(f"{rel}: <img> missing alt: {tag[:160]}")
        for tag in SVG_RE.findall(text):
            if re.search(r"aria-hidden\s*=\s*[\"']true[\"']", tag, re.I):
                continue
            if re.search(r"role\s*=\s*[\"']img[\"']", tag, re.I):
                svg_labelled += 1
                if not re.search(r"aria-label\s*=", tag, re.I):
                    errors.append(f"{rel}: role=img SVG missing aria-label: {tag[:160]}")
        for fig in FIGURE_RE.findall(text):
            figures += 1
            if "<figcaption" not in fig.lower():
                errors.append(f"{rel}: .diagram-box figure missing figcaption")
            elif not re.search(r"illustrative", fig, re.I):
                missing_illustrative.append(str(rel))
    print(f"Checked {img_count} <img> tags, {svg_labelled} role=img SVGs, {figures} diagram figures")
    if missing_illustrative:
        # Warning only: existing heroes are not figures; diagram figures should say illustrative.
        uniq = sorted(set(missing_illustrative))
        print("Diagram captions without the word 'illustrative':")
        for u in uniq:
            print(" -", u)
    if errors:
        print(f"{len(errors)} ERRORS")
        for e in errors:
            print(e)
        return 1
    print("NO ERRORS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
