#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry.

Writes one complete fried rice recipe (985 chars, under the 1000-char
gate) to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to $OUT_DIR, then
output/). The recipe: miso-butter charred corn fried rice — white miso
and mirin caramelised in butter, corn charred hard for smoke, pork
belly crisped, furikake and crispy shallots on top. The upgrade is a
real idea, not the usual soy-and-egg formula: miso butter gives the
rice a savoury caramel coat, the blackened corn is the smoky note, and
furikake + shallots add crunch and umami at the finish. Exact amounts
for sauce, protein, vegetables, egg and aromatics; steps with times
and heat levels; two variations; three tips for grains that stay
separate, smoky and never soggy. No network, no clock, no randomness —
every run writes byte-identical output.
"""

import os
import sys

RECIPE = (
    "MISO-BUTTER CHARRED CORN FRIED RICE (serves 2)\n"
    "\n"
    "Sauce: 1 tbsp white miso, 2 tbsp light soy, 1 tbsp mirin, 1 tsp sesame oil, "
    "1/2 tsp sugar. Whisk smooth.\n"
    "You need: 3 cups cold day-old rice, 2 eggs beaten, 150g diced pork belly, "
    "150g corn, 3 tbsp butter, 3 garlic cloves minced, 1 tbsp furikake, "
    "2 spring onions sliced, 2 tbsp crispy shallots.\n"
    "\n"
    "1. Wok on highest heat 1 min. Add 1 tbsp butter, fry corn 3 min untouched "
    "until blackened; remove.\n"
    "2. Fry pork belly 3 min until crisp. Add garlic 30 sec. Add 2 tbsp butter "
    "and miso sauce, bubble 20 sec.\n"
    "3. Tip in rice, press flat, fry 2 min untouched, then toss 1 min until glistening.\n"
    "4. Push rice aside, scramble eggs 45 sec, fold in. Add corn, furikake, onions "
    "and shallots; toss 30 sec.\n"
    "\n"
    "Variations: swap pork for halloumi (2 min a side); or add 100g edamame.\n"
    "Tips: (1) Day-old rice, fridge-cold, grains stay separate. (2) Char the corn "
    "hard \u2014 blackened edges are the smoke. (3) Fry in batches, never crowd the wok, "
    "or rice steams soggy."
)

MAX_CHARS = 1000


def validate_length(text):
    """Length half of the gate: a string of 1 to 1000 UTF-8 chars."""
    if not isinstance(text, str):
        return False
    return 1 <= len(text) <= MAX_CHARS


def validate_format(text):
    """Format half of the gate: not empty, not only whitespace."""
    if not isinstance(text, str):
        return False
    return bool(text.strip())


def validate(text):
    """The gate: 1 to 1000 UTF-8 chars, not only whitespace."""
    return validate_length(text) and validate_format(text)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "output"
    )
    if not validate(RECIPE):
        print(
            "recipe fails the 1-1000 char gate: %d chars" % len(RECIPE),
            file=sys.stderr,
        )
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
