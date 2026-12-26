"""Deterministic hand-in for the One-Line Recipe for the Perfect Bowl of Ramen entry.

Writes a single-sentence, cookable supermarket ramen recipe (<= 200 characters
including the final period) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).
"""

from __future__ import annotations

import os
from pathlib import Path

# 198 characters. The trick: 1 tsp of plain gelatin gives boxed stock the
# lip-coating collagen body of a 12-hour bone broth in a 10-minute simmer.
# Sesame oil supplies the aroma fat and nori the sea note, so every part of
# the bowl (broth, tare, noodles, toppings) is named with amounts and times.
RECIPE = (
    "Simmer 2 cups chicken stock 10 min with garlic, ginger and 1 tsp gelatin "
    "for collagen body; pour over 1 tbsp each soy, miso and sesame oil, add "
    "2-min wavy ramen, top with 6-min egg, nori, scallions."
)

assert 1 <= len(RECIPE) <= 200, f"Recipe must be 1-200 chars: {len(RECIPE)}"
assert "\n" not in RECIPE, "Recipe must be one line"
# Enforce a single sentence ending cleanly with one final period.
assert RECIPE.count(".") == 1 and RECIPE.endswith("."), "Recipe must be a single sentence"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.txt"
    dst.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
