#!/usr/bin/env python3
"""
Apple App Store Metadata Validator

Validates App Store Connect metadata against Apple's per-field character limits.
Two modes:
  - Flag mode: pass --app-name, --subtitle, etc. Non-interactive. Returns
    exit code 0 if all fields pass, 1 otherwise.
  - Interactive mode: no flags, prompts for each field on stdin.

Also enforces ASO-specific rules:
  - Keywords field must not contain spaces after commas (each space wastes a char).
"""

import argparse
import sys
from typing import Dict, Tuple

LIMITS = {
    "app_name": 30,
    "subtitle": 30,
    "keywords": 100,
    "promotional_text": 170,
    "description": 4000,
    "whats_new": 4000,
}

LABELS = {
    "app_name": "App Name",
    "subtitle": "Subtitle",
    "keywords": "Keywords",
    "promotional_text": "Promotional Text",
    "description": "Description",
    "whats_new": "What's New",
}


def validate_field(text: str, limit: int) -> Tuple[bool, int, int]:
    count = len(text)
    return count <= limit, count, limit - count


def keywords_has_spaces(text: str) -> bool:
    return ", " in text or " ," in text


def format_result(field: str, text: str) -> Tuple[str, bool]:
    limit = LIMITS[field]
    ok, count, remaining = validate_field(text, limit)
    icon = "OK " if ok else "FAIL"
    line = f"[{icon}] {LABELS[field]}: {count}/{limit}"
    line += f" ({remaining} left)" if ok else f" (over by {-remaining})"

    warnings = []
    if field == "keywords" and ok and keywords_has_spaces(text):
        warnings.append("contains spaces after commas — each space wastes a character")
        ok = False
        line += "  [WARN] " + warnings[0]

    return line, ok


def print_report(metadata: Dict[str, str]) -> bool:
    print("\n" + "=" * 60)
    print("Apple App Store Metadata Validation")
    print("=" * 60)

    all_ok = True
    for field, text in metadata.items():
        if field not in LIMITS:
            continue
        line, ok = format_result(field, text)
        print(line)
        all_ok = all_ok and ok

    print("=" * 60)
    print("PASS" if all_ok else "FAIL — revise the flagged fields above")
    print("=" * 60 + "\n")
    return all_ok


def interactive() -> Dict[str, str]:
    print("Apple App Store Metadata Validator (interactive)")
    print("Press Ctrl+D (Unix) or Ctrl+Z then Enter (Windows) to end multi-line input.\n")

    metadata: Dict[str, str] = {}
    for field, label in LABELS.items():
        print(f"\n{label} (max {LIMITS[field]} chars):")
        try:
            if field in ("description", "whats_new"):
                print("(multi-line — finish with Ctrl+D / Ctrl+Z)")
                lines = []
                try:
                    while True:
                        lines.append(input())
                except EOFError:
                    pass
                metadata[field] = "\n".join(lines)
            else:
                metadata[field] = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nInterrupted.")
            sys.exit(130)
    return metadata


def main() -> int:
    p = argparse.ArgumentParser(
        description="Validate Apple App Store metadata against character limits."
    )
    p.add_argument("--app-name")
    p.add_argument("--subtitle")
    p.add_argument("--keywords")
    p.add_argument("--promotional-text", dest="promotional_text")
    p.add_argument("--description")
    p.add_argument("--whats-new", dest="whats_new")
    args = p.parse_args()

    flag_fields = {
        "app_name": args.app_name,
        "subtitle": args.subtitle,
        "keywords": args.keywords,
        "promotional_text": args.promotional_text,
        "description": args.description,
        "whats_new": args.whats_new,
    }
    provided = {k: v for k, v in flag_fields.items() if v is not None}

    metadata = provided if provided else interactive()
    return 0 if print_report(metadata) else 1


if __name__ == "__main__":
    sys.exit(main())
