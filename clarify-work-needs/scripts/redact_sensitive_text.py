#!/usr/bin/env python3
"""Redact common sensitive strings from text.

Usage:
  python redact_sensitive_text.py input.txt output.txt
  python redact_sensitive_text.py input.txt --stdout
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

PATTERNS: list[tuple[str, str]] = [
    (r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", "[email]"),
    (r"(?<!\d)(?:\+?\d[\d .()\-]{7,}\d)(?!\d)", "[phone]"),
    (r"\b\d{3}-\d{2}-\d{4}\b", "[government-id]"),
    (r"\b(?:sk|pk|rk|api|key|token|secret)[-_]?[A-Za-z0-9]{16,}\b", "[token]"),
    (r"\b[A-Za-z0-9_=-]{32,}\b", "[long-secret]"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", "[private-key]"),
    (r"\b(?:password|passwd|pwd|api[_-]?key|secret|token)\s*[:=]\s*\S+", "[credential]"),
]


def redact(text: str) -> str:
    for pattern, replacement in PATTERNS:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE | re.DOTALL)
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description="Redact common sensitive strings from text.")
    parser.add_argument("input", help="Input text file")
    parser.add_argument("output", nargs="?", help="Output text file")
    parser.add_argument("--stdout", action="store_true", help="Print redacted text instead of writing a file")
    args = parser.parse_args()

    source = Path(args.input)
    text = source.read_text(encoding="utf-8")
    redacted = redact(text)

    if args.stdout:
        print(redacted, end="")
        return 0
    if not args.output:
        parser.error("output is required unless --stdout is used")
    Path(args.output).write_text(redacted, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
