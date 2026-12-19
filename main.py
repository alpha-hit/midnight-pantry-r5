#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards - round 5 entry.

Three original candidates were drafted in this session:

A. Instant-ramen carbonara (1 yolk, 30g Parmesan, 60ml noodle water,
   tempered off the heat). Rejected: the field is saturated with
   noodle entries, and tempering yolk is fiddly for a bleary cook;
   one hot second turns gloss into scrambled egg.
B. Tuna-sweetcorn melt on frozen potato waffles (145g tuna, 80g
   sweetcorn, 40g cheddar, 8 min). Rejected: needs frozen waffles
   AND cheddar AND tuna all on hand, so the pantry odds are narrower
   and it reads as a snack, not a rescue dinner.
C. Crispy steam-fried gnocchi in lemon-Parmesan butter (chosen).
   Shelf-stable gnocchi is a true cupboard staple, the no-boil
   steam-then-sear trick is a named hook, and the texture contrast
   (shattering crust, pillowy centre, sweet peas, lemon cutting the
   butter) is instantly craveable familiar comfort. Exact grams,
   one pan, 9 minutes, no shop trip.

Brief fit: 600-950 characters (1000 cap), several lines, ingredients
with exact ratios, step-by-step method with heat and timing, one
non-obvious pro tip.
"""

import os

ENTRY = """Crispy Steam-Fried Gnocchi, Lemon-Parmesan Butter - 9 min, 1 pan, serves 1
You need: 250g shelf-stable potato gnocchi, 25g butter, 1 tbsp olive oil, 80g frozen peas, 2 garlic cloves (or 1/2 tsp garlic powder), 30g grated Parmesan, 2 tsp lemon juice, 1/2 tsp chilli flakes, pepper, salt.
1. No pot, no boiling: oil in a non-stick pan, medium-high. Gnocchi from the packet, one layer, 60ml water, lid on: steam 2 min until plump.
2. Lid off, hands off 2 min: undersides go deep gold and crisp. Shake once, crisp 1 min more.
3. Heat to low. Butter, garlic, peas in; toss 90 sec until peas are bright and butter foams nutty.
4. Off heat: lemon juice, half the Parmesan, chilli, 6 grinds pepper. Toss 20 sec - gloss, not puddles.
Pro tip: steam-then-sear is the trick - pillowy centres, shattering crusts. Salt last; Parmesan brings most of it.
Eat from the pan: crisp, lemony, peas popping through butter, last Parmesan on top."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars) to {out_dir}")


if __name__ == "__main__":
    main()
