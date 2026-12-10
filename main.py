"""Baccarat Rouge 540: Write the Home Recipe — make.fun bounty entry.

Writes an honest inspired-by DIY home recipe (not the original formula)
to entry.txt in $OUTPUT_DIR (default /output). Gate: UTF-8, 1-1000 chars.
"""

import os

ENTRY = """INSPIRED-BY HOME RECIPE (not the original formula) — 30 ml eau de parfum, ~18% oils
Base: 24.6 ml perfumer's alcohol (96%)
Aroma oils (5.4 ml total): ambroxan/amberwood accord 2.2 ml, saffron accord 0.7 ml, jasmine sambac absolute (10% dilution) 0.9 ml, cedarwood Virginia 0.8 ml, fir balsam/resin 0.5 ml, ethyl maltol (10% in alcohol) 0.3 ml for airy sweetness.
Steps: 1) Add ambroxan, cedar, fir to bottle, swirl. 2) Add saffron, jasmine, ethyl maltol. 3) Top with alcohol to 30 ml, cap, shake 30s. If using crystals/powders, pre-dissolve fully; never put undiluted oils on skin.
Macerate: dark, cool place 14-21 days, shake daily in week 1, rest 48h before first spray; scent rounds and saffron softens.
Use/safety: patch-test first, avoid eyes/broken skin, flammable, keep from heat/children, store upright in the dark at 15-25°C. Adjust any single note ±10% to taste; allergen-check all materials."""


def validate(entry: str = ENTRY) -> None:
    """Raise ValueError unless entry is 1-1000 chars and not whitespace-only."""
    if not isinstance(entry, str):
        raise ValueError(f"entry must be str, got {type(entry).__name__}")
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry length {len(entry)} out of 1-1000 range")


def main() -> None:
    validate()
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
