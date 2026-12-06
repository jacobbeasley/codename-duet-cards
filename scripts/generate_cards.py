#!/usr/bin/env python3
"""Generate printable black-and-white HTML cards for Codenames Duet (pure Python stdlib)."""

from __future__ import annotations

import argparse
import html
import math
import random
import sys
from pathlib import Path

from validate_words import CARDS_PER_PAGE, discover_sets, load_words

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Printable Codenames Duet Cards</title>
<style>
  @page {{
    size: letter portrait;
    margin: 0.4in;
  }}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}

  body {{
    font-family: "Segoe UI", Arial, Helvetica, sans-serif;
    background: #f3f4f6;
    color: #000;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  .toolbar {{
    max-width: 8.5in;
    margin: 16px auto;
    padding: 14px 18px;
    background: #fff;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }}

  .toolbar h1 {{
    font-size: 16px;
    font-weight: 700;
  }}

  .toolbar p {{
    font-size: 13px;
    color: #374151;
    margin-top: 2px;
  }}

  .toolbar-actions {{
    display: flex;
    gap: 8px;
    align-items: center;
  }}

  .toolbar button {{
    background: #111827;
    color: #fff;
    border: none;
    border-radius: 6px;
    padding: 9px 16px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
  }}

  .toolbar button:hover {{
    background: #374151;
  }}

  .toolbar button.btn-secondary {{
    background: #fff;
    color: #111827;
    border: 1px solid #d1d5db;
  }}

  .toolbar button.btn-secondary:hover {{
    background: #f3f4f6;
  }}

  .sheet {{
    width: 7.7in;
    height: 10.2in;
    margin: 16px auto;
    background: #fff;
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    grid-template-rows: repeat(5, 1fr);
    border-top: 1px dashed #9ca3af;
    border-left: 1px dashed #9ca3af;
    break-after: page;
    page-break-after: always;
  }}

  .sheet:last-of-type {{
    break-after: auto;
    page-break-after: auto;
  }}

  .card {{
    border-right: 1px dashed #9ca3af;
    border-bottom: 1px dashed #9ca3af;
    padding: 0.1in;
    display: flex;
    align-items: stretch;
    justify-content: stretch;
  }}

  .card-inner {{
    position: relative;
    width: 100%;
    height: 100%;
    border: 1.5px solid #000;
    border-radius: 8px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 8px 10px;
  }}

  .deck-corner {{
    position: absolute;
    bottom: 4px;
    right: 7px;
    font-size: 7px;
    font-weight: 600;
    color: #9ca3af;
    letter-spacing: 0.03em;
  }}

  .word-slot {{
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    font-weight: 800;
    letter-spacing: 0.04em;
    line-height: 1.1;
    text-transform: uppercase;
    word-break: break-word;
  }}

  .word-top {{
    transform: rotate(180deg);
  }}

  .word-md {{
    font-size: 18px;
  }}

  .word-sm {{
    font-size: 15px;
  }}

  .word-xs {{
    font-size: 12.5px;
  }}

  .divider {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    margin: 2px 0;
  }}

  .divider::before,
  .divider::after {{
    content: "";
    flex: 1;
    height: 1px;
    background: #9ca3af;
  }}

  .tag {{
    font-size: 8px;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: #4b5563;
    text-transform: uppercase;
  }}

  @media print {{
    body {{
      background: #fff;
    }}
    .no-print {{
      display: none !important;
    }}
    .sheet {{
      margin: 0;
      width: 100%;
      height: 10.2in;
    }}
  }}
</style>
</head>
<body>
  <div class="toolbar no-print">
    <div>
      <h1>{title}</h1>
      <p>{word_count} words &bull; {page_count} US Letter page(s) (25 cards/page) &bull; Print at <strong>100% scale</strong>, Portrait, Black &amp; White</p>
    </div>
    <div class="toolbar-actions">
      <button type="button" class="btn-secondary no-print" onclick="shuffleCards()">Shuffle</button>
      <button type="button" onclick="window.print()">Print Cards</button>
    </div>
  </div>
{pages_html}
<script>
  function shuffleCards() {{
    const sheets = Array.from(document.querySelectorAll('.sheet'));
    if (!sheets.length) return;
    const perPage = sheets[0].children.length || 25;
    const cards = Array.from(document.querySelectorAll('.card:not(.card-blank)'));
    const blanks = Array.from(document.querySelectorAll('.card.card-blank'));
    for (let i = cards.length - 1; i > 0; i--) {{
      const j = Math.floor(Math.random() * (i + 1));
      [cards[i], cards[j]] = [cards[j], cards[i]];
    }}
    const all = cards.concat(blanks);
    sheets.forEach((sheet, idx) => {{
      const chunk = all.slice(idx * perPage, (idx + 1) * perPage);
      sheet.replaceChildren(...chunk);
    }});
  }}
</script>
</body>
</html>
"""


def size_class(word: str) -> str:
    """Choose a CSS font-size class based on word length."""
    length = len(word)
    if length <= 10:
        return "word-md"
    if length <= 14:
        return "word-sm"
    return "word-xs"


def render_card(word: str, tag: str | None, deck_name: str | None = None) -> str:
    """Render a single dual-facing card."""
    escaped = html.escape(word.upper())
    cls = size_class(word)
    tag_html = f'<span class="tag">{html.escape(tag)}</span>' if tag else ""
    corner_html = f'\n        <span class="deck-corner">{html.escape(deck_name)}</span>' if deck_name else ""
    return (
        '    <div class="card">\n'
        '      <div class="card-inner">\n'
        f'        <div class="word-slot word-top {cls}">{escaped}</div>\n'
        f'        <div class="divider">{tag_html}</div>\n'
        f'        <div class="word-slot word-bottom {cls}">{escaped}</div>{corner_html}\n'
        "      </div>\n"
        "    </div>"
    )


def build_html(title: str, words: list[str], tag: str | None = None, deck_name: str | None = None) -> str:
    """Build the complete printable HTML document."""
    page_count = max(1, math.ceil(len(words) / CARDS_PER_PAGE))
    pages: list[str] = []

    for page_idx in range(page_count):
        chunk = words[page_idx * CARDS_PER_PAGE : (page_idx + 1) * CARDS_PER_PAGE]
        cards_html = "\n".join(render_card(w, tag, deck_name=deck_name) for w in chunk)
        pages.append(f'  <section class="sheet">\n{cards_html}\n  </section>')

    return HTML_TEMPLATE.format(
        title=html.escape(title),
        word_count=len(words),
        page_count=page_count,
        pages_html="\n".join(pages),
    )


def generate_for_target(
    target: Path,
    output: Path | None = None,
    theme_tag: str | None = None,
    no_theme_tag: bool = False,
    shuffle: bool = False,
) -> Path:
    """Load a word set and write its printable HTML cards."""
    meta, words = load_words(target)
    if shuffle:
        words = list(words)
        random.shuffle(words)

    title = str(meta.get("title") or target.stem)
    deck_name = str(meta.get("slug") or (target.name if target.is_dir() else target.parent.name))
    resolved_tag = None if no_theme_tag else (theme_tag if theme_tag is not None else meta.get("tag"))

    if output is None:
        if target.is_dir():
            output = target / "cards.html"
        else:
            output = target.with_name("cards.html")

    output.parent.mkdir(parents=True, exist_ok=True)
    html_content = build_html(title=title, words=words, tag=resolved_tag, deck_name=deck_name)
    output.write_text(html_content, encoding="utf-8")
    return output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate printable B&W Codenames Duet HTML cards.")
    parser.add_argument("target", nargs="?", help="Set directory (e.g. sets/kid-friendly-duet) or .json/.txt file.")
    parser.add_argument("--all", action="store_true", help="Generate cards.html for all sets under sets/.")
    parser.add_argument("-o", "--output", help="Override output HTML path (single-target mode only).")
    parser.add_argument("--theme-tag", help="Override subtle deck tag printed in each card's center divider.")
    parser.add_argument("--no-theme-tag", action="store_true", help="Omit the deck tag from cards.")
    parser.add_argument("--shuffle", action="store_true", help="Shuffle word order before laying out pages.")
    args = parser.parse_args(argv)

    if args.all:
        targets = discover_sets(Path.cwd())
        if not targets:
            print("No sets found under sets/.", file=sys.stderr)
            return 1
        for t in targets:
            out = generate_for_target(
                t,
                theme_tag=args.theme_tag,
                no_theme_tag=args.no_theme_tag,
                shuffle=args.shuffle,
            )
            print(f"Generated {out}")
        return 0

    if not args.target:
        parser.error("Provide a target path or --all.")

    out = generate_for_target(
        Path(args.target),
        output=Path(args.output) if args.output else None,
        theme_tag=args.theme_tag,
        no_theme_tag=args.no_theme_tag,
        shuffle=args.shuffle,
    )
    print(f"Generated {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
