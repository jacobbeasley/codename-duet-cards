# AGENTS.md — Codenames Duet Word & Card Workspace

This repository holds custom **Codenames Duet** word sets and pure-Python tools to validate them and render printable black-and-white HTML cards.

## Repository Layout

- `sets/<slug>/words.json` — Word list and metadata for a themed deck.
- `sets/<slug>/cards.html` — Generated printable HTML/CSS cards for that deck.
- `scripts/validate_words.py` — Pure-Python validator (no third-party dependencies).
- `scripts/generate_cards.py` — Pure-Python printable card generator (no third-party dependencies).
- `.agents/skills/generate-word-set/` — Skill for generating and validating themed word sets.
- `.agents/skills/print-word-set/` — Skill for rendering, previewing, and printing/exporting cards.

## Word Set Schema (`sets/<slug>/words.json`)

```json
{
  "title": "Kid-Friendly Codenames Duet",
  "slug": "kid-friendly-duet",
  "theme": "General / Everyday",
  "tag": "KIDS",
  "target_age": "10+",
  "description": "150 familiar, high-association words for playing Codenames Duet with a 10-year-old.",
  "words": ["APPLE", "ASTRONAUT", "..."]
}
```

- `tag` (optional, short uppercase string like `"KIDS"`, `"SPACE"`, `"MINECRAFT"`): printed subtly in each card's center divider so physical decks can be sorted apart if mixed.

## Codenames Duet Word-Design Rules

1. **Concrete & High-Association:** Prioritize concrete nouns and multi-meaning "bridge" words (e.g., `BAT`, `SPRING`, `WAVE`, `RING`, `STAR`, `ROCK`, `CROWN`, `TRACK`) so clue-givers can link 2–3 cards creatively.
2. **Age-Appropriate Clarity:** Every word must be immediately recognizable to the target age group. Avoid obscure adult idioms, archaic words, or niche trivia unless explicitly requested.
3. **No Near-Duplicates:** Never include exact duplicates, singular/plural pairs (`STAR`/`STARS`), or obvious compound overlaps (`SNOW`/`SNOWMAN`) in the same deck.
4. **Card-Friendly Length:** Prefer single words; max 2 short words and `<= 18` characters. Store words in `UPPERCASE`.
5. **Full-Page Multiples:** Default to multiples of **15** (e.g., `120`, `150`, `180`) so US Letter sheets (3 × 5 = 15 cards/page) print full without blank trailing slots.

## Standard Commands

- Validate one set: `python scripts/validate_words.py sets/<slug>`
- Validate all sets: `python scripts/validate_words.py --all`
- Generate cards for one set: `python scripts/generate_cards.py sets/<slug>`
- Generate cards for all sets: `python scripts/generate_cards.py --all`
- Run unit tests: `python -m unittest discover -s tests -v`
