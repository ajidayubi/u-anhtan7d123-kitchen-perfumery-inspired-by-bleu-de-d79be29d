#!/usr/bin/env python3
"""Write one short DIY perfume recipe inspired by Bleu de Chanel.

The blend is a 10.0 g batch at 15% strength: 1.5 g of fragrance oils
in a lemon-mint top, grapefruit-ginger heart and cedarwood,
sandalwood and incense base, diluted in 8.5 g of perfumer's alcohol.
Every weight is a round tenth of a gram, so a kitchen scale that reads
to 0.1 g can measure the whole recipe. The base is the heaviest part
(0.6 g of the 1.5 g of oils), so the dry woods and incense still show
after the citrus and mint top has flashed off.
"""

import os
from pathlib import Path

# (note, grams) grouped as top, heart and base.
TOP = [("lemon", 0.3), ("mint", 0.1)]
HEART = [("grapefruit", 0.3), ("ginger", 0.2)]
BASE = [("cedarwood", 0.3), ("sandalwood", 0.2), ("incense", 0.1)]
ALCOHOL_G = 8.5

RECIPE = (
    "Blue Kitchen, 10.0 g: Top: lemon oil 0.3 g, mint oil 0.1 g. "
    "Heart: grapefruit oil 0.3 g, ginger oil 0.2 g. "
    "Base: cedarwood oil 0.3 g, sandalwood oil 0.2 g, incense oil 0.1 g. "
    "Oils total 1.5 g; add perfumer's alcohol (190-proof) 8.5 g, "
    "for 10.0 g at 15%. Weigh the base oils into a clean glass bottle, "
    "add the heart, then the top, then the alcohol. Cap and shake "
    "30 seconds. Store cool and dark for 14 days, shaking daily the "
    "first week, then rest 2 days; if cloudy, pour through a coffee "
    "filter. Patch test: dab a little of the diluted perfume on your "
    "inner arm, wait 24 hours out of strong sun, and do not use it if "
    "redness or itching appears."
)


def check(recipe: str) -> None:
    # Gate: UTF-8 text of 1 to 800 characters, not only whitespace.
    assert 1 <= len(recipe) <= 800, len(recipe)
    assert recipe.strip() == recipe and recipe.strip()
    # The pyramid must add up: oils plus alcohol make the 10.0 g batch.
    oils = sum(grams for _, grams in TOP + HEART + BASE)
    assert round(oils, 1) == 1.5
    assert round(oils + ALCOHOL_G, 1) == 10.0
    assert round(oils / (oils + ALCOHOL_G) * 100) == 15
    # Every public note appears with its gram weight, and the recipe
    # ends with the patch-test safety note.
    for note, grams in TOP + HEART + BASE:
        assert f"{note} oil {grams:.1f} g" in recipe, note
    assert "14 days" in recipe
    assert recipe.rsplit(". ", 1)[-1].startswith("Patch test:")


def main() -> None:
    check(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
