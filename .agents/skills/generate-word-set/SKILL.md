---
name: generate-word-set
description: >-
  Generate and validate a new themed Codenames Duet word set under sets/<slug>/words.json.
  Use when the user asks to create, brainstorm, or expand a word list for Codenames Duet.
---

# Generate Word Set

Follow this workflow whenever creating a new Codenames Duet word set.

## Steps

1. **Confirm Parameters:**
   - **Theme** (e.g., general kid-friendly, space, animals, Minecraft, fantasy).
   - **Target Age** (e.g., `10+`, family, adult).
   - **Word Count** (default: `150` words = 10 full US Letter pages of 15 cards).
   - **Slug & Tag:** Choose a lowercase hyphenated `<slug>` (e.g., `kid-friendly-duet`) and a short uppercase `tag` (e.g., `KIDS`).

2. **Review Quality Rubric:**
   - Read [word-quality-rubric.md](./references/word-quality-rubric.md) for category-balancing and bridge-word guidance.

3. **Draft & Balance Words:**
   - Plan 8–10 sub-categories within the theme plus ~25–30% cross-category "bridge" words (words with multiple meanings or associations).
   - Keep all words `UPPERCASE`, concise (`<= 18` chars), and free of duplicates or near-duplicates (`SNOW`/`SNOWMAN`, `STAR`/`STARS`).

4. **Write `sets/<slug>/words.json`:**
   - Save the JSON following the schema in `AGENTS.md`.

5. **Validate:**
   - Run:
     ```powershell
     python scripts/validate_words.py sets/<slug>
     ```
   - Fix any errors or near-duplicate warnings and re-run until clean.

6. **Next Step:**
   - Proceed to the `print-word-set` skill to render `sets/<slug>/cards.html` and prepare it for printing.
