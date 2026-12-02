"""Midnight Honey-Chilli Butter Toast.

Writes one short toast recipe to /output/entry.txt.
One slice of bread, four ordinary pantry ingredients, no special
equipment: a toaster (or a dry pan) and a knife.
"""

import os

RECIPE = (
    "Midnight Honey-Chilli Butter Toast\n"
    "\n"
    "Take one thick slice of white bread and toast it until deep "
    "gold, crisp at the edges, soft in the middle. While it is "
    "still hot, spread on 1 tablespoon of salted butter so it melts "
    "deep into the crumb. Drizzle 1 teaspoon of honey over the top "
    "in slow ribbons, pooling in the warm butter. Scatter a pinch "
    "of chilli flakes for a slow burn after the honey, then finish "
    "with a pinch of flaky sea salt. Sweet, salty, buttery, with a "
    "midnight kick that builds as you chew. Two minutes, one knife, "
    "no pan. Eat it over the sink while the butter drips."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
