# system-math

**PROVISIONAL (Claude's call, redesigned 2026-12-17 after the author's "make sure he gets stronger and it's satisfying"; taste call for the author).** Everything here can change. Every number comes from `tools/stats.py` (the code is the source of truth; keep this file in step). Test and curve: `python3 tools/test_stats.py`.

What the design does: every meal moves a visible counter; small gains add up to a bigger jump every 2-3 chapters; every ~10 chapters early on (slower later) his body molts and changes for real. Stronger prey is worth far more than grinding, and the same food wears out. He still can't touch the system: no menu, no picks, nothing to press.

## The sheet

Plain lines of text in front of his eyes, no box, no title. Five stats, plain words, two decimals (lab results). One counter, **Growth**.

```
Name:
Race: Unreadable
Class:
Level:
Growth: 155

Strength: 2.70
Toughness: 2.94
Speed: 3.00
Endurance: 2.46
Senses: 6.00
```

**Why "Growth".** The system was built for humans, so the field exists on every sheet: a human's counter fills toward their next level and starts again (`Growth: 340 of 500`). On him Level is blank, so there is nothing after the number: it only ever climbs and never resets. Plain word, no "XP" or "EXP" (game-menu), and it's what the world's lore says XP is (growth taken from what you eat and kill, `power-system.md`). On a reread the missing "of N" is one more thing the system was never built to read (T01). Whole numbers, commas from 1,000.

| | Strength | Toughness | Speed | Endurance | Senses |
|---|---|---|---|---|---|
| Ordinary untrained adult human, level 0 | 10 | 10 | 10 | 10 | 10 |
| Freshly hatched true dragon (cat-sized) | 1.5 | 2 | 3 | 1.5 | 6 |
| Human, per level (**placeholder**, not designed; only for the arc-1 ending sketch) | +2 | +2 | +2 | +2 | +2 |

Fields the system can't read on him: **Name** blank, **Race: Unreadable** (T01), **Class** blank, **Level** blank.

## Growth from eating and killing

For one eat or kill of a creature with base growth `G` and power `P` (its mean stat on the human scale), when his own power is `M` (mean of his five stats):

- `share` = 0.4 for killing it, 0.6 for eating it. Eating your own kill gets both. Eggs, carrion and scraps can only be eaten.
- `rel` = `P / M`, clamped to 0.25-2.5. Stronger prey gives more; the same prey gives less as he grows.
- `rep`: the n-th time he did this to this kind of creature before: weaker than him `1 / (1 + 0.5n)` (grinding wears out fast); at least as strong `1 / (1 + 0.2n)` (the same food slowly stops working, so even her goat portions give less each time).
- **Growth points** = `G × share × rel × rep`, rounded to a whole number. Eating always gives at least 1 (the counter moves on every meal); a kill can give 0.
- Each point adds `per_point` (by stage, below) to his stats, split by the creature's feed weights.

## Stages (molts)

When the Growth total reaches a threshold, he molts: every stat is multiplied (about x1.18-1.19 on average, weighted by what changes), and from then on each point is worth less (a bigger body needs more food). The molt is a set piece over a night or a day, never a menu.

**What the sheet does at a molt (taste call):** while his skin is splitting, the five stat lines come up blank, like his name; when the new skin has set they come back, all higher at once. Growth doesn't reset (a human's does at each level). `check_numbers.py` accepts blank stat lines only in a chapter where he molts.

| Stage | At Growth | per point | Body | What it lets him do | Sample arc 1 lands |
|---|---|---|---|---|---|
| 0 hatchling | 0 | 0.020 | cat-sized, grey baby scales, wings open halfway | | ch 1 |
| 1 first molt | 320 | 0.015 | grey baby scales flake off like sunburnt skin, new ones thicker, still colourless; about a third longer; milk teeth fall out and a sharper set comes in; the torn claw sheds and a new one grows (the molt replaces, it doesn't heal cuts) | bites through feathers and goat hide himself (against 0003's hawk and 0009's chewed meat); all claws grip rock | **0010**, the night after he eats the hawk that beat him |
| 2 second molt | 720 | 0.011 | fox-sized; scales harden (a thorn or talon skids off); first hint of colour, a sheen in the grey in sunlight (which colour: author); nose follows a day-old trail | hunts alone properly in her first absence; survives hits and falls that would have killed him | ch ~19-22 |
| 3 third molt | 1,500 | 0.008 | dog-sized; wings open fully for the first time, wider than he is long; still can't lift off (heavy, weak flight muscles) | runs down fast prey; breaks a fall or a jump off a ledge with his wings | ch ~35-40 |
| 4 fourth molt | 2,600 | 0.006 | wolf-sized; jaw and neck thicken | cracks a goat's leg bone for the marrow, like the bones in 0004; strong enough to cling to her back for the crossing | ch ~50-55, off his first mountain goat kill (the arc's step-up) |
| 5 (sketch) | 6,000 | 0.0045 | first flight | arc 2-3 | |
| 6 (sketch) | 15,000 | 0.0035 | breath | arc 3+ | |

He never flies in arc 1. Stages 5+ are not tuned.

## Prey table

| Thing | Power | Growth | Feeds | Notes |
|---|---|---|---|---|
| beetle | 0.2 | 4 | Toughness .5, Endurance .5 | |
| hawk egg | 0.5 | 30 | Endurance .6, Toughness .4 | eat only |
| lizard | 1 | 10 | Speed .5, Toughness .5 | |
| fish | 1.5 | 15 | Endurance .5, Speed .5 | |
| marmot | 2 | 40 | Strength .4, Endurance .4, Senses .2 | |
| hawk | 6 | 70 | Speed .4, Senses .4, Strength .2 | power raised from 4 so the hatchling losing to it is plausible |
| mid beast | 12 | 160 | Strength .4, Speed .3, Toughness .3 | **placeholder tier** for planning; name it (author) before a chapter uses it |
| goat scraps | 25 | 100 | Strength .4, Toughness .3, Endurance .3 | eat only: a portion of a goat someone else killed |
| mountain goat | 25 | 400 | Strength .4, Toughness .3, Endurance .3 | his own kill |
| human | 10 | 300 | all .2 | reference for later arcs |
| dragon | 60 | 5000 | all .2 | reference for later arcs |

## The curve (sample arc-1 diet in `test_stats.py`; not canon)

| After ch | Growth | Stage | Str | Tou | Spd | End | Sen | Mean |
|---|---|---|---|---|---|---|---|---|
| 0003 | 5 | 0 | 1.5 | 2.0 | 3.0 | 1.6 | 6.0 | 2.82 |
| 0004 | 155 | 0 | 2.7 | 2.9 | 3.0 | 2.5 | 6.0 | 3.42 |
| 0009 | 281 | 0 | 3.7 | 3.7 | 3.0 | 3.2 | 6.0 | 3.92 |
| 0010 | 348 | 1 | 5.1 | 4.6 | 4.0 | 3.7 | 7.2 | 4.94 |
| 0020 | 748 | 2 | 8.6 | 8.1 | 4.7 | 6.4 | 8.7 | 7.32 |
| 0030 | 1,180 | 2 | 10.3 | 9.2 | 6.0 | 6.7 | 9.2 | 8.27 |
| 0040 | 1,548 | 3 | 13.5 | 11.7 | 8.9 | 8.6 | 10.4 | 10.62 |
| 0050 | 1,990 | 3 | 14.9 | 12.7 | 9.7 | 8.8 | 10.4 | 11.32 |
| 0060 (arc end) | 3,043 | 4 | 21.9 | 18.2 | 11.7 | 13.0 | 12.0 | 15.37 |

- 100 lizards killed and eaten: Growth 105, mean 3.22, no molt. One goat portion: 150.
- His Strength passes an untrained adult's 10 around ch 30 (he has no human to compare with, so only the reader can know, and only once human sheets appear).
- **The arc-1 ending:** over 5x where he hatched, but the hunters' sheets (placeholder: level 10 reads 30, level 20 reads 50) are two to three times his best stat, and the weakest of them is about where he is. Their counters say things like `Growth: 1,450 of 2,100`; his says `3,043` with nothing after it, and he can't tell whether that is a lot.

## Event log and tools

`state/arc-01.json`: `{"chapter": "NNNN", "event": "hatch" | "eat" | "kill", "thing": "<prey key>"}`, in chapter order. Add a line for every meal or kill during bookkeeping.

- `python3 tools/stats.py sheet --after NNNN`: the sheet as he sees it.
- `python3 tools/stats.py log`: every event, its Growth, and every molt.
- `python3 tools/stats.py next --after NNNN`: **planners only**, how far to the next molt (never shown to him; the sheet has no target).
- `python3 tools/stats.py preview eat|kill THING --after NNNN`: what a planned meal would give, molts included.
- `python3 tools/check_numbers.py chapters/arc-01/NNNN.md`: checks every sheet value in a chapter, Growth included.
