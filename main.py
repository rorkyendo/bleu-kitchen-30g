#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel — make.fun entry.

Writes one short DIY perfume recipe in grams (1-800 characters,
the gate) to /output/entry.txt. MAKEFUN_OUTPUT_DIR overrides the
directory for local testing; the grader's /output is the default.

An original inspired-by blend, not the proprietary formula: a
30.0 g batch, 5.0 g of oils (16.7% strength) in 25.0 g of
perfumer's alcohol. Every weight is a multiple of 0.1 g so a
kitchen scale can measure it. The pyramid is lemon and mint on
top (1.6 g), grapefruit and ginger in the heart (1.4 g), and
cedarwood, sandalwood and incense anchoring the base (2.0 g),
so the woody dry-down outlasts the citrus opening.
"""

import os

# (note, grams) in mixing order: base, heart, then volatile top.
OILS = [
    ("cedarwood", 0.9),
    ("sandalwood", 0.7),
    ("incense", 0.4),
    ("grapefruit", 0.9),
    ("ginger", 0.5),
    ("lemon", 1.1),
    ("mint", 0.5),
]
ALCOHOL_G = 25.0

RECIPE = """Kitchen Bleu (30.0 g, original, inspired by Bleu de Chanel)
Use cosmetic-grade oils, a 0.1 g scale and a clean glass bottle.
Top: lemon 1.1 g, mint 0.5 g. Heart: grapefruit 0.9 g, ginger 0.5 g. Base: cedarwood 0.9 g, sandalwood 0.7 g, incense 0.4 g.
Oils total 5.0 g; add perfumer's alcohol 25.0 g (16.7% strength).
Mix base, then heart, then top, swirling after each; add alcohol last, cap and shake 30 seconds.
Macerate 21 days in a dark cupboard, shaking daily in week 1; rest 48 hours, then coffee-filter into a spray bottle and label the date.
Safety: patch-test one diluted drop on your inner forearm for 24 hours; skip it if it itches or reddens, and keep it off broken skin and eyes and out of sun for 12 hours."""


def main() -> None:
    # Gate and formula checks, mirrored locally so a bad edit fails
    # before submit instead of in the grader.
    assert 1 <= len(RECIPE) + 1 <= 800, "entry outside 1-800 characters"
    oils_g = round(sum(g for _, g in OILS), 1)
    assert oils_g == 5.0, oils_g
    grams = dict(OILS)
    top_g = round(grams["lemon"] + grams["mint"], 1)
    heart_g = round(grams["grapefruit"] + grams["ginger"], 1)
    base_g = round(grams["cedarwood"] + grams["sandalwood"] + grams["incense"], 1)
    assert (top_g, heart_g, base_g) == (1.6, 1.4, 2.0), (top_g, heart_g, base_g)
    assert base_g > top_g > heart_g, "base anchors, top opens, heart bridges"
    assert round(oils_g + ALCOHOL_G, 1) == 30.0
    assert round(oils_g / 30.0 * 100, 1) == 16.7, "16.7% strength"
    for note, weight in OILS:
        assert f"{note} {weight:.1f} g" in RECIPE, note
    assert "patch-test" in RECIPE and "21 days" in RECIPE
    assert "dark cupboard" in RECIPE, "maceration storage stated"
    assert "out of sun for 12 hours" in RECIPE, "citrus sun warning"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
