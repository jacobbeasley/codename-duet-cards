# Codenames Duet — Custom Word Sets & Printable Cards

![Codenames Duet Printable Cards](assets/promo.jpg)

A zero-dependency Python toolkit for creating, validating, and printing custom **Codenames Duet** word decks. It turns themed JSON word lists into **black-and-white, dual-facing, print-and-cut HTML cards** formatted for US Letter (`8.5" × 11"`, 15 cards per page).

## Features

- **Zero dependencies:** Pure Python standard library (`python 3.8+`)—no `pip install` required.
- **Print-ready B&W cards:** Dual-facing (180° rotated) layout so players sitting across from each other can both read every card, with subtle deck tags in the center divider so mixed decks are easy to sort.
- **Built-in validator:** Checks word count, character length, uppercase formatting, exact duplicates, singular/plural pairs, and compound overlaps.
- **8 ready-to-print decks:** 150 words (10 pages) per set, validated with zero warnings.
- **AI-assisted set creation:** Includes `AGENTS.md` and `.agents/skills/` so coding agents can brainstorm, validate, and render new themed decks following Codenames Duet word-design rules.

## Included Word Sets

| Set | Slug | Words | Pages | Printable Cards |
| --- | --- | --- | --- | --- |
| Bible | `sets/bible` | 150 | 10 | [Open & Print](https://htmlpreview.github.io/?https://github.com/jacobbeasley/codename-duet-cards/blob/main/sets/bible/cards.html) · [Raw HTML](https://raw.githubusercontent.com/jacobbeasley/codename-duet-cards/main/sets/bible/cards.html) |
| Christmas | `sets/christmas` | 150 | 10 | [Open & Print](https://htmlpreview.github.io/?https://github.com/jacobbeasley/codename-duet-cards/blob/main/sets/christmas/cards.html) · [Raw HTML](https://raw.githubusercontent.com/jacobbeasley/codename-duet-cards/main/sets/christmas/cards.html) |
| Geography | `sets/geography` | 150 | 10 | [Open & Print](https://htmlpreview.github.io/?https://github.com/jacobbeasley/codename-duet-cards/blob/main/sets/geography/cards.html) · [Raw HTML](https://raw.githubusercontent.com/jacobbeasley/codename-duet-cards/main/sets/geography/cards.html) |
| Harry Potter | `sets/harry-potter` | 150 | 10 | [Open & Print](https://htmlpreview.github.io/?https://github.com/jacobbeasley/codename-duet-cards/blob/main/sets/harry-potter/cards.html) · [Raw HTML](https://raw.githubusercontent.com/jacobbeasley/codename-duet-cards/main/sets/harry-potter/cards.html) |
| Kid-Friendly (10+) | `sets/kid-friendly-duet` | 150 | 10 | [Open & Print](https://htmlpreview.github.io/?https://github.com/jacobbeasley/codename-duet-cards/blob/main/sets/kid-friendly-duet/cards.html) · [Raw HTML](https://raw.githubusercontent.com/jacobbeasley/codename-duet-cards/main/sets/kid-friendly-duet/cards.html) |
| Lord of the Rings | `sets/lord-of-the-rings` | 150 | 10 | [Open & Print](https://htmlpreview.github.io/?https://github.com/jacobbeasley/codename-duet-cards/blob/main/sets/lord-of-the-rings/cards.html) · [Raw HTML](https://raw.githubusercontent.com/jacobbeasley/codename-duet-cards/main/sets/lord-of-the-rings/cards.html) |
| Red Rising | `sets/red-rising` | 150 | 10 | [Open & Print](https://htmlpreview.github.io/?https://github.com/jacobbeasley/codename-duet-cards/blob/main/sets/red-rising/cards.html) · [Raw HTML](https://raw.githubusercontent.com/jacobbeasley/codename-duet-cards/main/sets/red-rising/cards.html) |
| Star Wars | `sets/star-wars` | 150 | 10 | [Open & Print](https://htmlpreview.github.io/?https://github.com/jacobbeasley/codename-duet-cards/blob/main/sets/star-wars/cards.html) · [Raw HTML](https://raw.githubusercontent.com/jacobbeasley/codename-duet-cards/main/sets/star-wars/cards.html) |

## Quick Start

1. **Validate a word set:**
   ```powershell
   python scripts/validate_words.py sets/kid-friendly-duet
   ```
2. **Generate printable HTML cards:**
   ```powershell
   python scripts/generate_cards.py sets/kid-friendly-duet
   ```
3. **Print:** Open `sets/kid-friendly-duet/cards.html` in your browser, click **Print Cards** (or press `Ctrl+P` / `Cmd+P`), and use:
   - **Paper:** US Letter (`8.5" × 11"`)
   - **Orientation:** Portrait
   - **Scale:** `100%` (Actual Size)
   - **Color:** Black & White

You can also validate or rebuild all sets at once:

```powershell
python scripts/validate_words.py --all
python scripts/generate_cards.py --all
```

## Creating Custom Word Sets

### Option 1: With an AI Assistant

Open this repository in your coding agent (such as Antigravity, Claude Code, Codex, or Cursor) and use a prompt like one of these:

- **Create a brand-new themed set:**
  > *"Generate a 150-word Minecraft Codenames Duet word set for ages 10+, validate it, and render the printable HTML cards."*
- **Create a set for a specific audience or occasion:**
  > *"Create a 120-word Family Road Trip Codenames Duet deck with a `TRIP` tag, make sure there are no duplicates or near-duplicates, and build `cards.html`."*
- **Expand or refine an existing set:**
  > *"Review `sets/geography/words.json`, replace any obscure words with more recognizable ones, re-validate, and regenerate its printable cards."*

Your agent will automatically follow `AGENTS.md` and `.agents/skills/generate-word-set/` to create `sets/<slug>/words.json`, run `validate_words.py`, and render `sets/<slug>/cards.html`.

### Option 2: Manually

Create `sets/<slug>/words.json` following this schema:

```json
{
  "title": "My Custom Codenames Duet",
  "slug": "my-custom-duet",
  "theme": "General",
  "tag": "CUSTOM",
  "target_age": "10+",
  "description": "150 concrete, high-association words.",
  "words": ["APPLE", "ASTRONAUT"]
}
```

- `words`: Store in `UPPERCASE`, `<= 18` characters each, ideally a multiple of **15** so every printed sheet is full.
- `tag` *(optional)*: Short uppercase label printed subtly in each card's center divider.

Then run `validate_words.py` and `generate_cards.py` on `sets/<slug>`.

## Repository Structure

```text
codename duet/
├── AGENTS.md                        # AI word-design rules & workspace conventions
├── LICENSE                          # MIT License
├── README.md                        # This file
├── .gitignore                       # Python & OS ignores
├── .agents/skills/
│   ├── generate-word-set/           # Skill for creating & validating themed word lists
│   └── print-word-set/              # Skill for rendering & printing/exporting cards
├── scripts/
│   ├── validate_words.py            # Pure-Python word list validator
│   └── generate_cards.py            # Pure-Python HTML/CSS printable card generator
├── sets/
│   └── <slug>/
│       ├── words.json               # Word list and metadata
│       └── cards.html               # Printable B&W cards (3 × 5 per US Letter page)
└── tests/
    └── test_cards_and_validation.py # Unit tests
```

## Development & Testing

Run the unit test suite and validate all sets:

```powershell
python -m unittest discover -s tests -v
python scripts/validate_words.py --all
```

## Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request with new themed word sets, bug fixes, or layout improvements. Please make sure `validate_words.py --all` and the unit tests pass before submitting.

## License

This project is licensed under the [MIT License](LICENSE).

*Disclaimer: This is an unofficial fan-made toolkit for creating custom word cards and is not affiliated with or endorsed by Czech Games Edition (CGE).*
