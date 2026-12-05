#!/usr/bin/env python3
"""Validate Codenames Duet word sets (pure Python stdlib, zero dependencies)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

CARDS_PER_PAGE = 25


def load_words(target: Path) -> tuple[dict, list[str]]:
    """Load metadata and words from a set directory, .json file, or .txt file."""
    path = target / "words.json" if target.is_dir() else target
    if not path.exists():
        raise FileNotFoundError(f"Word list not found: {path}")

    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("words"), list):
            raise ValueError(f"{path}: JSON must be an object with a 'words' list.")
        return data, [str(w) for w in data["words"]]

    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return {"title": path.stem, "slug": path.stem}, lines


def validate_word_list(words: list[str]) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for a list of Codenames Duet words."""
    errors: list[str] = []
    warnings: list[str] = []

    if not words:
        errors.append("Word list is empty.")
        return errors, warnings

    seen: dict[str, int] = {}
    normalized: list[str] = []

    for idx, raw in enumerate(words, start=1):
        word = raw.strip()
        if not word:
            errors.append(f"Entry #{idx} is blank.")
            continue
        if any(ord(ch) < 32 for ch in word):
            errors.append(f"Entry #{idx} ({word!r}) contains control characters.")

        key = word.upper()
        if key in seen:
            errors.append(f"Duplicate word '{key}' (entries #{seen[key]} and #{idx}).")
        else:
            seen[key] = idx
            normalized.append(key)

        if len(word) > 16:
            warnings.append(f"Long word ({len(word)} chars): '{word}' may shrink on card.")
        if len(word.split()) > 2:
            warnings.append(f"Multi-word phrase (>2 words): '{word}'.")

    # Check simple plural pairs and compound overlaps
    word_set = set(normalized)
    for w in sorted(word_set):
        if len(w) > 3 and w.endswith("S") and w[:-1] in word_set:
            warnings.append(f"Possible plural pair: '{w[:-1]}' and '{w}'.")
        if len(w) >= 4:
            for other in word_set:
                if other != w and len(other) > len(w) + 2 and w in other and " " not in other:
                    # Only flag clear prefix/suffix compound overlaps
                    if other.startswith(w) or other.endswith(w):
                        warnings.append(f"Possible compound overlap: '{w}' and '{other}'.")

    remainder = len(words) % CARDS_PER_PAGE
    if remainder != 0:
        needed = CARDS_PER_PAGE - remainder
        warnings.append(
            f"Word count ({len(words)}) is not a multiple of {CARDS_PER_PAGE} "
            f"({needed} blank slot(s) on the last page)."
        )

    return errors, warnings


def discover_sets(root: Path) -> list[Path]:
    """Find all set directories containing words.json under sets/."""
    sets_dir = root / "sets"
    if not sets_dir.is_dir():
        return []
    return sorted(p for p in sets_dir.iterdir() if p.is_dir() and (p / "words.json").is_file())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Codenames Duet word sets.")
    parser.add_argument("target", nargs="?", help="Set directory (e.g. sets/kid-friendly-duet) or .json/.txt file.")
    parser.add_argument("--all", action="store_true", help="Validate all sets under sets/.")
    args = parser.parse_args(argv)

    targets: list[Path] = []
    if args.all:
        targets = discover_sets(Path.cwd())
        if not targets:
            print("No sets found under sets/.", file=sys.stderr)
            return 1
    elif args.target:
        targets = [Path(args.target)]
    else:
        parser.error("Provide a target path or --all.")

    has_errors = False
    for target in targets:
        try:
            meta, words = load_words(target)
        except Exception as exc:
            print(f"[ERROR] {target}: {exc}", file=sys.stderr)
            has_errors = True
            continue

        errors, warnings = validate_word_list(words)
        title = meta.get("title", target.name)
        print(f"=== {title} ({len(words)} words) ===")
        for w in warnings:
            print(f"  [WARN]  {w}")
        for e in errors:
            print(f"  [ERROR] {e}")
        if not errors and not warnings:
            print("  [OK]    All checks passed with 0 warnings.")
        elif not errors:
            print(f"  [OK]    Passed with {len(warnings)} warning(s).")
        else:
            has_errors = True

    return 1 if has_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
