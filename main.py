#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line, entry for make.fun.

Picks one original one-line defense of a strange food pairing from
fourteen hand-written candidates and writes it to /output/entry.txt.

Scoring follows the judge's brief, in the judge's own order:

  1. defends a weird food combination (names the foods it pairs and
     why they belong together)
  2. persuasion (a concrete reason the pairing works: texture,
     temperature, contrast or memory, so a reader wants to try it)
  3. wit (funnier or more delightfully surprising in how it argues)
  4. originality (a combination and an angle the judge has not read
     before)
  5. craft (one tight, vivid sentence, no wasted words, no bare
     ingredient list)

Every candidate carries a 0-5 rating for each of the five points.
The weights are 5, 4, 3, 2, 1, matching the judge's priority order.
The highest weighted total wins; an exact tie goes to the earlier
candidate, so the result is fully deterministic.

Candidates that lean on a combination the brief itself names as its
examples (pickles in a milkshake, ketchup on scrambled eggs, cereal
with orange juice) lose two points of originality each time such a
phrase appears in their own text: an entry built on the brief's own
examples cannot win on a generous hand rating.

Revision note (second pass): the winning line was reworked after the
first draft. The draft said "the salt and umami do exactly what
caramel does, only darker - one spoonful and the whole bowl tastes
like it was seasoned on purpose". The revision tightens the ending
into a contrast ("seasoned on purpose, not sweet by accident"),
which lands the persuasion point harder and gives the sentence a
closing snap instead of trailing off.

No network, no external input, no randomness. The program checks its
own output the way the sealed scorer does (UTF-8, 1-199 characters,
a single line, not only whitespace) before writing the file.
"""

import hashlib
import os
import sys

# Weights for the five judge criteria, in the judge's priority order.
CRITERION_WEIGHTS = (5, 4, 3, 2, 1)

# Combinations the brief itself offers as examples. A candidate leaning
# on one of them is stale.
STALE_COMBOS = (
    "pickles in a milkshake",
    "ketchup on scrambled eggs",
    "cereal with orange juice",
)

# Fourteen original candidates: (text, (defense, persuasion, wit,
# originality, craft)). Ratings are 0-5 per criterion.
CANDIDATES = [
    (
        "Hot fries in a cold milkshake are the deal: the salt makes "
        "the vanilla taste sweeter, the shake turns the fry "
        "crisp-soft, and nobody who tries it once orders them apart "
        "again.",
        (5, 5, 3, 1, 4),
    ),
    (
        "Peanut butter and pickles belong together because the creamy "
        "fat tames the vinegar's bite while the crunch keeps the "
        "sandwich from turning to paste - salty, sour, and stubbornly "
        "perfect.",
        (5, 4, 4, 3, 4),
    ),
    (
        "Soy sauce on vanilla ice cream works because salt and umami "
        "do exactly what caramel does, only darker - one spoonful "
        "and the whole bowl tastes seasoned on purpose, not sweet by "
        "accident.",
        (5, 5, 4, 4, 5),
    ),
    (
        "Watermelon, feta and chilli is a three-way argument that "
        "ends in agreement: cold sweet flesh, salty crumble, then "
        "heat - each bite resets the last one, so you never get bored "
        "of any of them.",
        (5, 4, 3, 3, 3),
    ),
    (
        "Pickle brine in lemonade is just a margarita that skipped "
        "the tequila: the salt sharpens the lemon, the vinegar gives "
        "it backbone, and the ice-cold glass makes the weirdness "
        "vanish by the second sip.",
        (5, 4, 5, 4, 4),
    ),
    (
        "A banana dipped in soy sauce is a joke that stops being "
        "funny the moment you taste it: the salt pulls the fruit's "
        "sweetness forward until it eats like a tiny, cheap piece of "
        "sushi.",
        (5, 4, 4, 4, 4),
    ),
    (
        "Vanilla ice cream with olive oil and flaky salt is dinner-party "
        "rich: the oil turns the cream silkier, the salt makes the "
        "vanilla louder, and the spoon keeps going back on its own.",
        (5, 5, 3, 3, 4),
    ),
    (
        "A slice of American cheese melting into hot ramen is not a "
        "crime, it is a sauce: the broth goes creamy, the noodles go "
        "slick, and the cheese vanishes before you can object.",
        (5, 5, 4, 2, 4),
    ),
    (
        "Crushed hot Cheetos on mac and cheese fix the one thing mac "
        "and cheese lacks: a crunch that fights back and a slow heat "
        "that makes the second spoonful better than the first.",
        (5, 4, 4, 3, 4),
    ),
    (
        "Sharp cheddar on a cold apple slice works because the cheese "
        "is the salt and the apple is the sweet: one crisp bite, and "
        "the two argue so well you wonder why you ever ate either "
        "alone.",
        (5, 4, 3, 2, 4),
    ),
    (
        "Melted chocolate over salted potato chips is a truffle that "
        "grew up in a chip bag: the salt makes the chocolate taste "
        "darker, the crunch keeps it from being boring, and the bowl "
        "empties itself.",
        (5, 4, 3, 2, 4),
    ),
    (
        "Hot honey on cottage cheese toast is breakfast pretending it "
        "is dessert: the honey's heat wakes the mild curds up, the "
        "toast holds the line, and it tastes like a twelve-dollar "
        "cafe special.",
        (5, 4, 4, 4, 4),
    ),
    (
        "Fries dipped in honey are just salted caramel that learned "
        "to be a side dish: the hot salt meets the sticky sweet, and "
        "suddenly the ketchup bottle looks like the boring option.",
        (5, 4, 4, 3, 4),
    ),
    (
        "Balsamic vinegar drizzled over vanilla ice cream sounds "
        "like a dare until the tang cuts the sweet the way lemon cuts "
        "a rich sauce - then it is just the best topping you never "
        "tried.",
        (5, 4, 4, 4, 4),
    ),
]


def weighted_total(text, ratings):
    """Weighted total for one candidate, with the staleness penalty."""
    defense, persuasion, wit, originality, craft = ratings
    lowered = text.lower()
    stale_hits = sum(1 for phrase in STALE_COMBOS if phrase in lowered)
    originality = max(0, originality - 2 * stale_hits)
    adjusted = (defense, persuasion, wit, originality, craft)
    return sum(w * r for w, r in zip(CRITERION_WEIGHTS, adjusted))


def pick_best(candidates):
    """Return (index, text, total) of the best candidate.

    Strictly greater totals replace the leader, so the earliest
    candidate wins any tie.
    """
    best_index, best_text, best_total = -1, "", -1
    for index, (text, ratings) in enumerate(candidates):
        total = weighted_total(text, ratings)
        if total > best_total:
            best_index, best_text, best_total = index, text, total
    return best_index, best_text, best_total


def check_entry(text):
    """Gate the chosen line the way the sealed scorer does."""
    if not text.strip():
        return "entry is blank"
    if text.strip() != text:
        return "entry has surrounding whitespace"
    if not 1 <= len(text) <= 199:
        return "entry is %d characters, outside 1..199" % len(text)
    if "\n" in text or "\r" in text:
        return "entry is not a single line"
    return None


def main():
    index, text, total = pick_best(CANDIDATES)
    problem = check_entry(text)
    if problem is not None:
        print("self-check failed: %s" % problem, file=sys.stderr)
        return 1

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    # stdout carries only the winning line; the audit trail goes to
    # stderr so the program's printed output is exactly the entry.
    print("picked candidate %d of %d, weighted score %d"
          % (index + 1, len(CANDIDATES), total), file=sys.stderr)
    print("sha256: %s" % digest, file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
