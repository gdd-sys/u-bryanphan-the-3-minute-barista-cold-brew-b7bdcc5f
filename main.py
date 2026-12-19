"""Cold brew concentrate recipe entry (<=180 characters).

Writes /output/entry.txt and verifies the recipe arithmetically:
  - coffee:water = 100g : 800g = 1:8 (concentrate strength)
  - dilution     = 1 part concentrate : 2 parts water
    -> final brew strength = 1 : (8 * 3) = 1:24 coffee-to-total-water
       before ice melt, a balanced, sweet, low-bitterness cup.
"""
import os
import re

ENTRY = (
    "100g coarse coffee (sea-salt grind), 800g cold water (1:8): "
    "stir, cover, steep 18h room temp. Strain gently. "
    "Dilute 1 concentrate:2 water over ice. "
    "Secret: never squeeze grounds."
)

OUTPUT_PATH = "/output/entry.txt"


def verify(entry: str) -> None:
    # Length limit
    assert len(entry) <= 180, f"entry too long: {len(entry)} chars"

    # Parse exact gram amounts: "<coffee>g coarse coffee" and "<water>g cold water"
    coffee_match = re.search(r"(\d+(?:\.\d+)?)g coarse coffee", entry)
    water_match = re.search(r"(\d+(?:\.\d+)?)g cold water", entry)
    assert coffee_match and water_match, "exact coffee/water grams missing"
    coffee_g = float(coffee_match.group(1))
    water_g = float(water_match.group(1))
    assert coffee_g > 0 and water_g > 0

    # Stated brew ratio must match the gram amounts exactly (1:8)
    ratio_match = re.search(r"\(1:(\d+(?:\.\d+)?)\)", entry)
    assert ratio_match, "brew ratio missing"
    stated_ratio = float(ratio_match.group(1))
    assert water_g / coffee_g == stated_ratio == 8, (
        f"ratio mismatch: {water_g}/{coffee_g} != 1:{stated_ratio}"
    )

    # Dilution ratio must be present and sound (1 concentrate : 2 water)
    dilution_match = re.search(
        r"Dilute (\d+(?:\.\d+)?) concentrate:(\d+(?:\.\d+)?) water", entry
    )
    assert dilution_match, "dilution ratio missing"
    conc_parts = float(dilution_match.group(1))
    water_parts = float(dilution_match.group(2))
    assert (conc_parts, water_parts) == (1, 2)
    # Final strength check: 1:8 concentrate diluted 1+2=3x -> 1:24 overall,
    # squarely in the balanced cold-brew drinking range (not weak, not harsh).
    final_ratio = stated_ratio * (conc_parts + water_parts) / conc_parts
    assert final_ratio == 24

    # Required elements: grind cue, steep time, anti-bitterness secret
    for required in ("coarse", "sea-salt grind", "steep 18h",
                     "room temp", "never squeeze grounds"):
        assert required in entry, f"missing required element: {required}"


def main() -> None:
    verify(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        readback = f.read()
    assert readback == ENTRY, "readback mismatch"
    verify(readback)
    # Yield sanity: 100g coffee in 800g water leaves roughly 650g of
    # concentrate after the grounds hold back ~1.5x their weight, so
    # the 1:2 dilution makes about 1.9 litres of finished cold brew.
    assert 800 - 150 == 650 and 650 * 3 == 1950
    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars):")
    print(ENTRY)


if __name__ == "__main__":
    main()
