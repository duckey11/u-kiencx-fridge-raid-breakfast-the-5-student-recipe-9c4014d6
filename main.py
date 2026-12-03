#!/usr/bin/env python3
"""Fridge Raid Breakfast entry generator.

Writes one complete 10-minute, high-protein student breakfast recipe
to /output/entry.txt. Python 3.13 standard library only; deterministic,
no network, no reading of other files.
"""

import os

ENTRY = """Sleepy Student Power Scramble

A 10-minute, one-pan breakfast that turns fridge basics into a warm, cheesy plate before class.

Ingredients (1 serving):
- 2 large eggs
- 1 handful frozen spinach (about 40 g)
- 2 tbsp Greek yogurt
- 1 slice bread
- 1 small handful grated cheese (about 20 g)
- 1 tsp butter or oil
- Salt, pepper and a pinch of chilli flakes

Steps:
1. Melt the butter in a pan over medium heat and tip in the frozen spinach. Cook 2 minutes until soft and most of the water is gone.
2. Crack the eggs into a mug, add the yogurt, salt and pepper, and beat smooth.
3. Pour the eggs into the pan, sprinkle in the cheese, and stir gently for 2-3 minutes until just set and creamy.
4. Push the scramble to one side and toast the bread in the same pan for 1 minute a side.
5. Slide the eggs onto the toast, scatter the chilli flakes, and eat straight away.

Protein: about 26 g per serving (rough estimate: eggs ~12 g, yogurt ~4 g, cheese ~5 g, bread ~4 g, spinach ~1 g).
"""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR, mode=0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as out_file:
        out_file.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
