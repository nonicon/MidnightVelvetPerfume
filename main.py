#!/usr/bin/env python3
"""Midnight Velvet: a kitchen-perfumery recipe inspired by Good Girl.

Emits a single recipe, capped at 1000 characters, as entry.txt in the output
directory (OUTPUT_DIR if set, otherwise /output). Standard library only.
"""

import os
import shutil

RECIPE = """Midnight Velvet (inspired by Good Girl) - 30.0 g eau de parfum

Use skin-safe fragrance oils/absolutes, never food extracts; if a supplier's
skin limit is lower than a weight here, use less. Weigh on a 0.1 g scale into
a clean, dry glass bottle:
Top: almond 0.5 g, coffee 1.0 g
Heart: tuberose 1.2 g, jasmine sambac 1.0 g
Base: cacao 0.7 g, tonka bean 0.8 g, vanilla 0.8 g
Perfumer's alcohol 24.0 g
Total 30.0 g (20% fragrance): almond and coffee open it, white flowers carry
the heart, cacao, tonka and vanilla warm the dry-down.

Method: 1) Add base notes, then heart, then top, taring between each.
2) Add the alcohol, cap, swirl one minute until clear, label with the date.
3) Macerate 4 weeks in a cool, dark cupboard: shake briefly daily in week 1,
then weekly. Rest 2 days after the last shake before spraying.

Safety: flammable; keep from flames, eyes, broken skin and children, and do
not drink. Patch-test one spray inside the elbow, wait 24-48 hours, and stop
if it itches or reddens.
"""


def main() -> None:
    """Write the recipe, clearing only the output directory's contents."""
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
