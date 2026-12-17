# system-math

**PROVISIONAL (Claude's call, 2026-12-17; taste call for the author).** The smallest version chapters 4-10 need. The author designs the real math later; everything here can change. Every number comes from `tools/stats.py` (the code is the source of truth; keep this file in step). Test and curve: `python3 tools/test_stats.py`.

## The sheet

Five stats, plain words: **Strength, Toughness, Speed, Endurance, Senses.** Shown with two decimals, like lab results (fits the plot critic's "the sheet reads like his hospital chart"). No borders, no menu, nothing he can press.

| | Strength | Toughness | Speed | Endurance | Senses |
|---|---|---|---|---|---|
| Ordinary untrained adult human, level 0 | 10 | 10 | 10 | 10 | 10 |
| Freshly hatched true dragon (cat-sized) | 1.5 | 2 | 3 | 1.5 | 6 |

Fields the system can't read on him: **Name** blank, **Race: Unreadable** (wording from thread T01), **Class** blank, **Level** blank. A human's sheet shows their name, "Human", their class and level.

How human levels add to stats is **not designed yet** (not needed in arc 1: he meets no humans until its end).

## Growth from eating and killing

For one eat or kill of a creature with growth `G` and power `P` (its mean stat on the human scale), when his own power is `M` (mean of his five stats):

- `share` = 0.5 for killing it, 0.5 for eating it. Eating your own kill gets both. Eggs, carrion and scraps can only be eaten.
- `rel` = `P / M`, clamped to 0.25-2.0. Stronger prey gives more; weak prey gives less as he grows.
- `rep` = 1 for prey at least as strong as him. For weaker prey: `1 / (1 + 0.5 × n)`, where `n` = how many times he already did this to this kind of creature. Grinding weak food wears out.
- **gain** = `G × share × rel × rep`, split over the stats the creature feeds (table weights, which sum to 1).

No cap. Aging and molting (the other ways dragons grow, `power-system.md`) are not modelled yet.

## Prey table

| Thing | Power | Growth | Feeds | Notes |
|---|---|---|---|---|
| beetle | 0.2 | 0.05 | Toughness .5, Endurance .5 | |
| hawk egg | 0.5 | 0.4 | Endurance .6, Toughness .4 | eat only |
| lizard | 1 | 0.3 | Speed .5, Toughness .5 | |
| fish | 1.5 | 0.5 | Endurance .5, Speed .5 | |
| marmot | 2 | 0.8 | Strength .4, Endurance .4, Senses .2 | |
| goat scraps | 25 | 3 | Strength .4, Toughness .3, Endurance .3 | eat only: leftovers from the big goats |
| hawk | 4 | 2 | Speed .4, Senses .4, Strength .2 | |
| mountain goat | 25 | 12 | Strength .4, Toughness .3, Endurance .3 | |
| human | 10 | 8 | all .2 | reference for later arcs |
| dragon | 60 | 200 | all .2 | reference for later arcs |

New creatures are added to `PREY` in `tools/stats.py` (and here) before a chapter uses them.

## What the curve does (from `test_stats.py`)

- Living on lizards alone, his mean stat creeps from 2.8 to about 3.0 over 100 lizards: grinding goes nowhere.
- Add a hawk every tenth kill and he reaches about 4.9. Hunting up is the only real way to grow.
- One meal of goat scraps gives more than 50 lizards (+3.0 total; Strength 1.50 → 2.70 from the hatchling sheet).
- He stays far below an untrained adult (10) through arc 1 unless the author wants otherwise.

## Event log

`state/arc-01.json`: `{"chapter": "NNNN", "event": "hatch" | "eat" | "kill", "thing": "<prey key>"}`, in chapter order. Add a line for every meal or kill in a chapter during bookkeeping. `python3 tools/stats.py sheet --after NNNN` prints the sheet; `preview eat|kill THING` shows what a planned meal would give without writing anything.
