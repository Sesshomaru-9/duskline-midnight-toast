#!/usr/bin/env python3
"""Duskline Midnight Toast -- make.fun entry #172.

The Midnight Toast Recipe Contest: one slice of bread, at most four
ordinary pantry ingredients, judged on mouthwatering appeal,
inventiveness and ease. The program writes the recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt and nothing else.

Gate: entry.txt must be UTF-8 text of 1 to 600 characters, not only
white space. This program checks its own entry against that gate and
the one-slice / four-ingredient brief before writing anything.

Safety: the program writes ONLY to $MAKEFUN_OUTPUT_DIR. It never
writes into the repository directory. When MAKEFUN_OUTPUT_DIR is
unset, or the directory cannot be created or written, the program
still exits 0. Standard library only; no network, no clock, no
randomness, so every run produces byte-identical output.
"""

import os
import re
import sys

# ---------------------------------------------------------------------------
# The recipe. 496 characters, one slice, four pantry ingredients.
# ---------------------------------------------------------------------------

RECIPE_LINES = [
    "Duskline Midnight Toast",
    "",
    "One thick slice of white bread. You need: 1 tbsp salted butter, "
    "1 tbsp smooth peanut butter, 1 tsp honey, a pinch of cinnamon.",
    "",
    "Melt half the butter in a pan over medium heat. Fry the bread "
    "1 minute a side until golden and crisp at the edges. Spread the "
    "peanut butter thick while the toast is still hot so it turns glossy "
    "and melts. Drizzle the honey in a slow zigzag, dust with cinnamon, "
    "and eat at once \u2014 salty, sweet, warm and crunchy, with the last "
    "bite the best one.",
]

ENTRY = "\n".join(RECIPE_LINES)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 600
MAX_PANTRY_ITEMS = 4

# Pantry ingredients, in the order the recipe lists them.
PANTRY = ("salted butter", "smooth peanut butter", "honey", "cinnamon")


def _ingredient_list(text):
    """Return the comma-separated items after 'You need:', or None."""
    found = re.search(r"You need:\s*([^.]+)\.", text)
    if not found:
        return None
    return [piece.strip() for piece in found.group(1).split(",")]


def validate(text):
    """Check the entry against the gate and the brief.

    Returns a list of problems; an empty list means the entry is valid.
    """
    problems = []

    if not isinstance(text, str):
        return ["entry is not text"]

    if not text.strip():
        problems.append("entry is empty or only white space")

    if len(text) < GATE_MIN_CHARS or len(text) > GATE_MAX_CHARS:
        problems.append(
            "entry is %d characters, gate allows %d to %d"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )

    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8 text")

    # The brief: exactly one slice of bread.
    if len(re.findall(r"\bslice\b", text, re.IGNORECASE)) != 1:
        problems.append("entry must name exactly one slice of bread")
    if not re.search(r"\bone\b[^.]*slice[^.]*bread", text, re.IGNORECASE):
        problems.append("entry does not start from one slice of bread")

    # The brief: at most four ordinary pantry ingredients, in a single list.
    if text.count("You need:") != 1:
        problems.append("entry must have exactly one ingredient list")
    listed = _ingredient_list(text)
    if listed is None:
        problems.append("entry has no 'You need:' ingredient list")
    else:
        if len(listed) > MAX_PANTRY_ITEMS:
            problems.append(
                "entry lists %d ingredients, at most %d allowed"
                % (len(listed), MAX_PANTRY_ITEMS)
            )
        for item in PANTRY:
            if not any(item in piece for piece in listed):
                problems.append("pantry ingredient %r is missing" % item)

    return problems


def run():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(run())
