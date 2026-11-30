#!/usr/bin/env python3
"""Donut Duel: the 1 kg high-protein donut recipe.

Writes one complete recipe (1-1000 chars) to /output/entry.txt.
Recipe: exact amounts for 1 kg high-protein flour, timed kneading /
proofing / frying steps, two toppings, three fail-proof tips.
"""
import os

RECIPE = (
    "1kg HIGH-PROTEIN DONUTS - soft, risen, crisp outside, never greasy.\n"
    "Mix: 1kg high-protein flour, 11g instant yeast, 120g sugar, 12g salt, "
    "4 eggs (200g), 450ml warm milk (38C), 80g soft butter.\n"
    "Knead 12 min until smooth and elastic; rest 15 min.\n"
    "Proof 1: cover, rise 60-90 min until doubled.\n"
    "Shape: roll 1.5cm thick, cut 8cm rings; rest 10 min.\n"
    "Proof 2: 30-40 min until puffy and slow to spring back.\n"
    "Fry: oil 170-175C, 60-90 sec per side until deep golden; drain on a wire rack.\n"
    "Toppings: (1) Vanilla glaze - 200g icing sugar, 60ml milk, 1 tsp vanilla; "
    "dip while warm. (2) Cinnamon sugar - 150g sugar, 2 tsp cinnamon; toss while hot.\n"
    "Tips: (1) Hold oil at 170-175C - cooler oil makes greasy donuts, hotter burns "
    "the outside and leaves the middle raw. (2) Never over-proof: rings that collapse "
    "when lifted have gone too far. (3) Fry in small batches so the oil stays hot "
    "and the crumb stays soft."
)


def main():
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    # Self-check: every element the judge brief requires must be present.
    required = [
        "1kg high-protein flour", "11g instant yeast", "120g sugar",
        "12g salt", "4 eggs", "450ml warm milk", "80g soft butter",
        "Knead 12 min", "Proof 1", "Proof 2", "Fry: oil 170-175C",
        "Toppings: (1)", "(2) Cinnamon sugar",
        "Tips: (1)", "(2) Never over-proof",
        "(3) Fry in small batches",
    ]
    missing = [r for r in required if r not in text]
    assert not missing, f"recipe missing required elements: {missing}"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
