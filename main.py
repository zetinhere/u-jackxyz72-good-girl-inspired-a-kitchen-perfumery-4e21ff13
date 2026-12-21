#!/usr/bin/env python3
"""Velvet Stiletto: an inspired-by kitchen perfumery recipe.

Writes one short recipe (at most 1000 characters) to /output/entry.txt.
Only the public notes named in the brief are used: almond, coffee,
tuberose, jasmine sambac, tonka bean, cacao and vanilla, carried in
perfumer's alcohol. Weights are grams for a 40.0 g batch at 15% scent
oils, a strength a beginner can weigh on a 0.1 g kitchen scale.
"""

import os

# (layer, ingredient, grams) -- floral heart leads, gourmand base anchors,
# almond/coffee top stays bright but brief, tonka kept modest.
INGREDIENTS = [
    ("Top", "almond fragrance oil", 0.8),
    ("Top", "coffee absolute", 0.5),
    ("Heart", "tuberose absolute", 1.2),
    ("Heart", "jasmine sambac absolute", 1.0),
    ("Base", "tonka bean absolute", 0.5),
    ("Base", "cacao absolute", 0.7),
    ("Base", "vanilla absolute", 1.3),
]
CARRIER_GRAMS = 34.0


def layer_line(layer):
    parts = [f"{name} {grams:.1f} g" for lay, name, grams in INGREDIENTS if lay == layer]
    return f"{layer}: " + ", ".join(parts) + "."


def build_recipe():
    scent = round(sum(grams for _, _, grams in INGREDIENTS), 1)
    total = round(scent + CARRIER_GRAMS, 1)
    lines = [
        "Velvet Stiletto (inspired-by, not original): "
        f"{total:.1f} g batch, 15% scent oils.",
        "Bright almond-coffee, white-floral heart, sweet gourmand base.",
        "Weigh (0.1 g scale, tare between oils) into a clean dry "
        "glass bottle:",
        layer_line("Top"),
        layer_line("Heart"),
        layer_line("Base"),
        f"Carrier: perfumer's alcohol 95% {CARRIER_GRAMS:.1f} g; "
        f"total {total:.1f} g, scent oils {scent:.1f} g. "
        "Cosmetic-grade oils only.",
        "Steps: 1) Add base, heart, then top; swirl 30 seconds.",
        "2) Add alcohol slowly, cap, shake gently 1 minute.",
        "3) Macerate 21 days cool and dark; shake 10 seconds daily "
        "week one, then rest.",
        "4) Rest 2 days, paper-filter if cloudy into a spray bottle; "
        "cure 7 more days, label date.",
        "Safety: flammable; work ventilated, keep from flames, heat "
        "and children, do not ingest. Patch-test one spray on inner "
        "elbow, wait 24 hours; stop and wash if red, itchy or "
        "burning. Avoid eyes/broken skin.",
    ]
    return "\n".join(lines) + "\n"


def main():
    recipe = build_recipe()
    assert 1 <= len(recipe) <= 1000, len(recipe)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe)


if __name__ == "__main__":
    main()
