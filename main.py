#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue recipe card to /output/entry.txt."""
import os

ENTRY = """Midnight Peanut-Soy Noodles (12 min, serves 2)
Ingredients: 170g spaghetti; 3 tbsp peanut butter; 1.5 tbsp soy sauce; 1 tbsp rice vinegar or lime juice; 1 tsp sugar; 0.5 tsp garlic powder; 0.25 tsp chilli flakes; 80ml hot pasta water; 1 tsp sesame seeds if you have them.
Method:
1. Boil spaghetti in well-salted water 9 min, until just tender. Save 80ml cooking water, then drain.
2. In the warm empty pot, whisk peanut butter, soy, vinegar, sugar, garlic and chilli with the pasta water until glossy.
3. Return noodles; toss off the heat 1 min until every strand is coated. Scatter sesame seeds.
Pro tip: Toss off the heat. Boiling peanut sauce splits into oil; residual warmth keeps it silky."""


def main():
    # Deterministic output: the same card on every run, no trailing newline,
    # so the character count stays exactly as judged.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
