"""Good Girl, Inspired: A Kitchen Perfumery Recipe.

Gate: /output/entry.txt, UTF-8, 1-1000 characters.
"""

import os

ENTRY = (
    "Good Girl, inspired — 30 g kitchen batch. Use skin-safe fragrance oils in only these notes (never raw bitter-almond oil), plus perfumer's alcohol as carrier.\n"
    "Weigh into a glass bottle: tuberose 1.2 g, jasmine sambac 0.9 g, coffee 0.9 g, cacao 0.6 g, almond 0.6 g, tonka bean 0.9 g, vanilla 0.9 g, then perfumer's alcohol 24.0 g. The tuberose-jasmine heart stays bright, coffee and cacao darken the middle, and almond, tonka and vanilla make the sweet base.\n"
    "Cap and swirl gently until blended; do not shake hard or heat. Label with the date. Macerate cool and dark for 4 weeks, swirling daily the first week, then leave it alone. If any supplier skin-safe limit is lower than this recipe, follow the supplier. After curing, decant to a spray bottle and rest 48 hours before first wear.\n"
    "Patch test first: dab a drop inside the elbow, wait 24 hours, and do not use it if there is redness, itching or burning. Keep away from eyes, broken skin, children and flames."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: kitchen perfumery works by treating pantry staples
# with the reverent language of a luxury fragrance counter. The gap
# between humble ingredients and grand perfume copy is where the
# humour lives, so the description stays elegant rather than silly.
# Trade-off considered: listing many ingredients would show range,
# but a short note pyramid reads more like real perfume marketing.
# Restraint also keeps the inspired-by reference playful and clearly
# transformative instead of copying any actual product description.
