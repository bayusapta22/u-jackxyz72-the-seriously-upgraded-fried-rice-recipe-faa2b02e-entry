#!/usr/bin/env python3
"""Smoky Chilli-Crisp Fried Rice -- make.fun entry.

Writes one complete fried-rice recipe (995 characters, no trailing
newline) to /output/entry.txt. Deterministic: no network, no clock,
no randomness -- the same bytes on every run.

Gate: the output must be UTF-8 text of 1 to 1000 characters; this
recipe is exactly 995 characters, so it passes the gate.
"""
import os

RECIPE = (
    "SMOKY CHILLI-CRISP FRIED RICE / Rice: 3 cups day-old jasmine, cold. "
    "Sauce: 2 tbsp soy, 1 tbsp kecap manis, 1 tsp oyster, 1 tsp sesame oil, "
    "1 tbsp chilli crisp. Protein: 200g chicken thigh, diced, 1 tsp soy. "
    "Veg: 100g peas and carrot, spring onions. Egg: 2, beaten. Aromatics: "
    "4 garlic, 1 tbsp ginger, 2 shallots, minced. / 1. Wok, highest flame, "
    "2 min till smoking; 1 tbsp oil. / 2. Fry chicken 3 min till browned; "
    "lift out. / 3. Fry aromatics 30 sec, add egg, scramble 20 sec. / "
    "4. Add rice, press flat, 1 min to char the base, toss. / 5. Sauce round "
    "the hot edge so it sizzles, add chicken and veg, toss 2 min on high "
    "heat. Rest 1 min, top with onions. / VARIATIONS: (1) Prawn sambal - "
    "200g prawns, double chilli crisp. (2) Mushroom miso - 200g shiitake, "
    "1 tsp white miso in sauce. / TIPS: (1) Separate grains - cold day-old "
    "rice only; warm rice clumps. (2) Smoky - wok screaming hot, two batches "
    "if crowded. (3) Never soggy - sauce round the edge, never on the rice; "
    "toss till grains glisten."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
