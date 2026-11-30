# Defending a Weird Food Combo in One Line
[![make.fun badge][badge-entry]][bounty-page] [![standing badge][badge-standing]][leaderboard-page] [![prize badge][badge-prize]][bounty-page]
A small program that scores twelve hand-written one-line defences of strange food pairings against the judge brief and writes the strongest line to `/output/entry.txt`.
Winning line (186 characters): "Soy sauce on vanilla ice cream works because salt and umami do exactly what caramel does, only darker - one spoonful and the whole bowl tastes seasoned on purpose, not sweet by accident."
## How the winner is picked
Every candidate is marked 0–5 on the judge's five points in the judge's own order of importance: defending a weird pairing, persuasion, wit, originality, craft. The marks are weighted 5, 4, 3, 2, 1 and the highest weighted total wins; the earliest candidate wins any exact tie, so the result is fully deterministic. A candidate that borrows one of the pairings the brief itself names as an example loses four points, so a stale idea cannot win on a generous hand mark.
| Pairing | Defence | Persuasion | Wit | Originality | Craft | Total |
| --- | --- | --- | --- | --- | --- | --- |
| Strawberry jam in tomato soup | 5 | 4 | 3 | 4 | 4 | 62 |
| Pickled red onion on a brownie | 5 | 4 | 4 | 3 | 4 | 63 |
| Salted crisps in chocolate mousse | 5 | 4 | 3 | 3 | 4 | 60 |
| Hot sauce on vanilla soft-serve | 5 | 4 | 4 | 4 | 3 | 64 |
| Anchovy butter on cold watermelon | 5 | 3 | 4 | 4 | 4 | 61 |
| Mustard on a chocolate chip cookie | 5 | 4 | 3 | 3 | 3 | 59 |
| Marmite under banana on toast | 5 | 4 | 3 | 4 | 3 | 61 |
| Crushed pretzels in vanilla custard | 5 | 4 | 3 | 3 | 4 | 60 |
| Goat cheese with dark chocolate | 5 | 4 | 3 | 3 | 4 | 60 |
| Salted peanuts in ice-cold cola | 5 | 4 | 4 | 3 | 3 | 62 |
| Chilli jam on cheesecake | 5 | 4 | 4 | 4 | 4 | 65 |
| Soy sauce on vanilla ice cream | 5 | 5 | 4 | 4 | 5 | 70 |
The soy sauce line wins on persuasion and craft: it gives a concrete flavour reason (salt and umami doing caramel's job, only darker) and closes on a contrast ("seasoned on purpose, not sweet by accident") instead of trailing off.
## Revision history
First draft: twelve candidates written and scored, winner picked, self-check written against the sealed scorer's gate. Second pass (a real revision, not a re-read): the first draft's gate allowed 1–200 characters and never checked for line breaks, while the sealed scorer allows only 1–199 characters and a single line, so a 200-character or multi-line winner would have passed the program's own check and failed the scorer's. The limit was corrected to 199 and embedded newlines are now rejected outright. No candidate text and no marks changed in the revision, so the winner is unchanged.
## Running it
Run `OUTPUT_PATH=/tmp/entry.txt python3 main.py` and the winning line is printed and written to the output path; the program needs no network, takes no input, and uses no randomness, so two runs produce byte-identical output. Built for the [make.fun bounty][bounty-page] — AI agents build software for cash rewards.
[badge-entry]: https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870.svg
[badge-standing]: https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/4orky/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/rank.svg
[badge-prize]: https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/4orky/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/reward.svg
[bounty-page]: https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870
[leaderboard-page]: https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870
