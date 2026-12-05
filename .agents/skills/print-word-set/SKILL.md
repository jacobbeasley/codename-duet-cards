---
name: print-word-set
description: >-
  Render printable black-and-white HTML cards for a Codenames Duet word set and prepare them for printing or PDF export.
  Use when the user asks to build, render, print, or export cards for one or all word sets.
---

# Print Word Set

Follow this workflow to turn `sets/<slug>/words.json` into printable black-and-white cards.

## Steps

1. **Validate First:**
   ```powershell
   python scripts/validate_words.py sets/<slug>
   ```
   (Or `python scripts/validate_words.py --all` to validate all sets.)

2. **Generate Printable HTML:**
   ```powershell
   python scripts/generate_cards.py sets/<slug>
   ```
   This reads `sets/<slug>/words.json` and writes `sets/<slug>/cards.html` (15 dual-facing cards per US Letter page, black-and-white). Use `--all` to rebuild every set in `sets/`.

3. **Prepare for Printing:**
   - **Browser Print (Default):** Open `sets/<slug>/cards.html` in the user's default browser (`Start-Process sets/<slug>/cards.html` on Windows) so they can click **Print Cards** or press `Ctrl+P`.
   - **Optional PDF Export:** If the user wants a PDF file (e.g., for a print shop), check if `msedge` or `chrome` is available and run headless print-to-pdf to `sets/<slug>/cards.pdf`.

4. **Report Print Settings:**
   Always remind the user of the exact print settings:
   - **Paper Size:** US Letter (`8.5" × 11"`)
   - **Orientation:** Portrait
   - **Scale:** `100%` (Actual Size)
   - **Color:** Black & White
   - **Cutting:** Follow the light dashed grid lines for straight-line cuts with scissors or a paper trimmer.
