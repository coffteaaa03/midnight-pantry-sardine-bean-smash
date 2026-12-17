"""Midnight Pantry Rescue Recipe Cards entry.

Writes the frozen recipe-card text to /output/entry.txt so the bounty
runner can collect it. The entry wording is final and must not change;
only the surrounding scaffolding may be revised.
"""

import os

# Directory the bounty harness reads the finished entry from.
OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

ENTRY = "Tomas's Sardine-and-Bean Smash (1 serving, 10 min)\nTomas's sister took his last lemon for cocktails; vinegar saves the tin of sardines he cannot afford to replace until payday.\nDrain 1 tin sardines in oil (90g drained) and 120g canned white beans, rinsed. Reserve 1 tbsp sardine oil.\nMash beans roughly with a fork, keeping half whole. Fold in sardines, 2 tsp red-wine vinegar, 1 tsp mustard, 1/4 tsp chilli flakes, black pepper, and 1 tbsp finely chopped pickled onion or capers if open.\nHeat reserved oil in a pan on medium-high; fry the mix in one flat layer 3 min without stirring, until crisp edges form. Flip in chunks, 1 min.\nPile on 2 slices toast or 6 crackers.\nPro tip: fry after mashing, not before; wet beans straight from the tin steam, go gluey, and bury the sardines Tomas paid for."


def write_entry():
    """Create the output directory and write the entry text verbatim."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return output_path


def main():
    """Entry point: emit the recipe card for collection."""
    write_entry()


if __name__ == "__main__":
    main()
