"""Defend a weird food combination in a single line, for make.fun.
The script holds twelve hand-written one-line defences, marks each one
against the judge brief in the brief's own order of importance, and
writes the strongest line to the output file. The judge weighs, most
important first: the line defends a weird pairing and names both foods
with a reason they belong together; persuasion through a concrete
reason such as texture, temperature or contrast; wit; originality of
the pairing and the angle; and craft, one tight vivid sentence with
no wasted words. Marks run 0 to 5 per point and are weighted 5, 4, 3,
2, 1 in that order, so the brief's ranking decides the winner. A
candidate that leans on one of the pairings the brief itself offers
as an example loses four points for borrowing a stale idea. The
program needs no network, takes no input, and uses no randomness; it
re-checks its chosen line against the sealed scorer's gate before
writing it out. Second-pass revision: the first draft checked the
length against 1..200 and never checked for line breaks, but the
sealed gate allows only 1..199 characters and a single line, so a
200-character or multi-line winner would have passed the program's
own check and failed the scorer's; the limit is now 199 and embedded
newlines are rejected outright. The revision changed no candidate
text and no marks, so the winner is unchanged."""
from dataclasses import dataclass
from pathlib import Path
JUDGE_ORDER = ("defence", "persuasion", "wit", "originality", "craft")
PRIORITY = {"defence": 5, "persuasion": 4, "wit": 3, "originality": 2, "craft": 1}
BRIEF_EXAMPLES = "pickles in a milkshake|ketchup on scrambled eggs|cereal with orange juice"
STALE_PENALTY = 4
@dataclass
class Entry:
    line: str
    defence: int
    persuasion: int
    wit: int
    originality: int
    craft: int
    def total(self):
        marks = (self.defence, self.persuasion, self.wit, self.originality, self.craft)
        raw = sum(mark * PRIORITY[name] for mark, name in zip(marks, JUDGE_ORDER))
        borrowed = sum(1 for sample in BRIEF_EXAMPLES.split("|") if sample in self.line.lower())
        return raw - STALE_PENALTY * borrowed
ENTRIES = [
    Entry("A spoonful of strawberry jam in tomato soup is the recipe finishing itself: the fruit lifts the acid, the soup turns rounder, and the bowl tastes like it always knew.", 5, 4, 3, 4, 4),
    Entry("Pickled red onion on a warm brownie works because the sharp bite slices the richness in half, so every mouthful tastes like the first one again.", 5, 4, 4, 3, 4),
    Entry("Crushed salted crisps folded into chocolate mousse give the spoon something to argue with: the crunch keeps the silk from going soft and the salt makes the chocolate taste darker.", 5, 4, 3, 3, 4),
    Entry("Hot sauce on vanilla soft-serve is a dare that pays off: the cold cream swallows the heat, the chilli wakes the vanilla up, and the cone ends before the burn does.", 5, 4, 4, 4, 3),
    Entry("Anchovy butter on cold watermelon sounds like a dare until the salt finds the sweetness hiding inside the fruit and the two of them refuse to apologise.", 5, 3, 4, 4, 4),
    Entry("A smear of mustard on a warm chocolate chip cookie works because the vinegar cuts the butter like lemon cuts cream, and the cookie stops tasting like every other cookie.", 5, 4, 3, 3, 3),
    Entry("Marmite under sliced banana on toast is a truce: the yeast-dark saltiness steadies the fruit's sugar, and the toast carries both without picking a side.", 5, 4, 3, 4, 3),
    Entry("Crushed pretzels in vanilla custard give a soft pudding a spine: the salt snaps the sweetness awake and the crunch makes every spoonful feel like a first bite.", 5, 4, 3, 3, 4),
    Entry("Goat cheese with dark chocolate is a farmhouse truffle: the tang lifts the cocoa, the cocoa calms the tang, and the square vanishes before you can explain it.", 5, 4, 3, 3, 4),
    Entry("Salted peanuts dropped in an ice-cold cola fizz like a science fair and taste like a county fair: the salt sharpens the bubbles and the cola turns the nuts sweet.", 5, 4, 4, 3, 3),
    Entry("Chilli jam on cheesecake is a plot twist in one bite: the heat arrives a second after the cream, and the slice tastes like it was hiding something delicious all along.", 5, 4, 4, 4, 4),
    Entry("Soy sauce on vanilla ice cream works because salt and umami do exactly what caramel does, only darker - one spoonful and the whole bowl tastes seasoned on purpose, not sweet by accident.", 5, 5, 4, 4, 5),]
def strongest(entries):
    leader = entries[0]
    for challenger in entries[1:]:
        if challenger.total() > leader.total():
            leader = challenger
    return leader
def gate_problem(line):
    stripped = line.strip()
    if not stripped:
        return "the entry is blank"
    if stripped != line:
        return "the entry has surrounding whitespace"
    if not 1 <= len(line) <= 199:
        return "the entry is %d characters, outside 1..199" % len(line)
    if "\n" in line or "\r" in line:
        return "the entry spans more than one line"
    return ""
def run():
    winner = strongest(ENTRIES)
    problem = gate_problem(winner.line)
    if problem:
        raise SystemExit("self-check failed: " + problem)
    import os
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(winner.line, encoding="utf-8")
    print("picked entry %d of %d, score %d, %d characters" % (ENTRIES.index(winner) + 1, len(ENTRIES), winner.total(), len(winner.line)))
    print(winner.line)
__name__ == "__main__" and run()
