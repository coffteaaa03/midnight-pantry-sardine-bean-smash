import os
ENTRY = "Tomas's Sardine-and-Bean Smash (1 serving, 10 min)\nTomas's sister took his last lemon for cocktails; vinegar saves the tin of sardines he cannot afford to replace until payday.\nDrain 1 tin sardines in oil (90g drained) and 120g canned white beans, rinsed. Reserve 1 tbsp sardine oil.\nMash beans roughly with a fork, keeping half whole. Fold in sardines, 2 tsp red-wine vinegar, 1 tsp mustard, 1/4 tsp chilli flakes, black pepper, and 1 tbsp finely chopped pickled onion or capers if open.\nHeat reserved oil in a pan on medium-high; fry the mix in one flat layer 3 min without stirring, until crisp edges form. Flip in chunks, 1 min.\nPile on 2 slices toast or 6 crackers.\nPro tip: fry after mashing, not before; wet beans straight from the tin steam, go gluey, and bury the sardines Tomas paid for."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
