#!/usr/bin/env python3
"""Site-wide lint for filler, AI-sounding phrases, and some US spellings.

Official quotations can be ignored by passing --allow-quoted (default on).
Exit 1 if any hit remains in our own prose.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"

PHRASES = [
    r"\bdelve(?:s|d|ing)?\b",
    r"in today's world",
    r"in todays world",
    r"game[- ]changer",
    r"\btapestry\b",
    r"unlock your",
    r"elevate your",
    r"\bleverage\b",
    r"\bnestled\b",
    r"\brealm\b",
    r"\bgroundbreaking\b",
    r"\bfurthermore\b",
    r"\bmoreover\b",
    r"it(?:'s| is) important to note",
    r"when it comes to",
    r"at the end of the day",
    r"dive into",
    r"comprehensive guide",
    r"\bultimately\b",
    r"cutting-edge",
    r"state-of-the-art",
    r"\bempower(?:s|ed|ing)?\b",
    r"\bembark(?:s|ed|ing)?\b",
    r"shed light",
    r"\bnoteworthy\b",
    r"in conclusion",
    r"needless to say",
    r"as we navigate",
    r"ever-evolving",
    r"first and foremost",
    r"look no further",
    r"whether you're a",
    r"whether you are a",
    r"let's explore",
    r"in the world of",
    r"a myriad of",
    r"\bplethora\b",
    r"\btransformative\b",
    r"\bunparalleled\b",
]

US_SPELLINGS = [
    r"\bcolors?\b",
    r"\bfavor(?:s|ed|ite)?\b",
    r"\bbehaviors?\b",
    r"\bhonors?\b",
    r"\butilize(?:s|d|ing)?\b",
]

PATTERN = re.compile("|".join(f"({p})" for p in PHRASES + US_SPELLINGS), re.I)


def strip_quoted(text: str) -> str:
    """Blank out double-quoted official wording and source URL lines so quotes can stand."""
    text = re.sub(r'“[^”]*”', ' ', text)
    text = re.sub(r'"[^"]*"', ' ', text)
    text = re.sub(r"https?://\S+", " ", text)
    return text


def lint_text(name: str, text: str, allow_quoted: bool) -> list[tuple[int, str, str]]:
    if allow_quoted:
        # Keep line numbers from the original by linting line by line after stripping quotes.
        hits = []
        for i, line in enumerate(text.splitlines(), 1):
            probe = strip_quoted(line)
            for m in PATTERN.finditer(probe):
                hits.append((i, m.group(0), line.strip()[:160]))
        return hits
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for m in PATTERN.finditer(line):
            hits.append((i, m.group(0), line.strip()[:160]))
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-quoted", action="store_true", default=True)
    parser.add_argument("--no-allow-quoted", action="store_true")
    args = parser.parse_args()
    allow = not args.no_allow_quoted
    all_hits = []
    for path in sorted(CONTENT.glob("*.py")):
        text = path.read_text()
        hits = lint_text(path.name, text, allow)
        for item in hits:
            all_hits.append((path.name, *item))
    if not all_hits:
        print("phrase_lint: no hits")
        return 0
    print(f"phrase_lint: {len(all_hits)} hit(s)")
    for name, line, word, ctx in all_hits:
        print(f"{name}:{line}: [{word}] {ctx}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
