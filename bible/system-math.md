# system-math

**PROVISIONAL: the full game design (Claude's call, 2026-12-17, after the author's "full-on game system with exp and inventories, saved using code... very factually correct when skills are combined... multipliers"). Every part is a taste call for the author. Revision 2 (same day): fixes from a systems critic and a LitRPG reader; what was taken and rejected is in "Review notes" at the end.**

**Growth rebalance (2026-12-21, author, PROVISIONAL).** After reading chapters 1-10 the author said: "9 chapters and he only got like 1 more stat point stronger after 18,000 words read... I just don't feel the satisfying weak to strong." Strength went 0.50 → 4.36 over chapters 1-9 against an untrained adult's 10.00, and he passed the adult around chapter 40. The early curve is rebalanced so the climb is felt; the events (`state/arc-01.json`, the planned log) are unchanged, the same events just give bigger numbers. What changed and why:
- **Smaller hatchling, bigger meals.** He hatches at Strength 0.50, Toughness 0.80, Speed 1.50, Endurance 0.60, Senses 3.50 (was 1.5 / 2 / 3 / 1.5 / 6; mean 1.38, a seventh of an adult) and stage 0's `per_point` doubles to 0.040 (was 0.020). Every real meal or kill moves the stats it feeds about twice as far as before: the first goat takes Strength 0.50 → 2.90 (+2.40, almost six times what he hatched with; was +1.20), the hawk meal adds about +2 to Speed and Senses. Weak prey stays a joke: the beetle is +0.02 Toughness and Endurance, and a lizard is now P 0.5 (G 5; a 100 g lizard against a 2.5 kg hatchling), so 1,000 of them are 4 EXP.
- **The first molt is a big, felt jump:** ×1.35 / 1.45 / 1.50 / 1.45 / 1.35 (mean ×1.42, was ×1.19): his stats go up 41% overnight, mean 4.26 → 6.00 (Strength 5.22 → 7.05). After it (start of ch 11) he is about half an adult (mean 6.00). Stage 1's `per_point` is 0.020 (was 0.015).
- **Later molts stay big:** stage 2 ×1.28 (was ×1.19), stage 3 ×1.23, stage 4 ×1.20; `per_point` 0.012, 0.008, 0.006 for stages 2-4. Stages 3 and 4 come at 1,300 and 2,050 EXP (was 1,500 and 2,600; hidden values) so that, with the stronger him taking a little less per meal (`rel`), the sample molts still land around ch 19, 36 and 55. Stages 5+ and the open-ended rule are unchanged: no ceiling.
- **Where he passes an untrained adult (sample diet, section 8):** his best stat (Strength) in ch 19, his mean in ch 28 (was ch 31 and ch 40). At the arc-1 end (sample ch 60) his mean is 17.90: level with the weakest of the hunting party, the porter (16.00), and still far below the hunter (28.00), the heart-eater (38.00) and the leader (54.00). The sting stays.
- **Kept:** the EXP rule and every hidden-truth rule (humans give more than beasts of the same power, dragons the most), the display (stats two decimals, EXP ÷ 100), the molt starting at the 0010 hawk meal (crossing 320 at the eat, 78% "itching" after 0009) and Bite just short of rank 3 after the kill (39.75 of 40: no third skill line in the fight).
- **Retuned to keep the beats:** a stronger hatchling body would have made the hawk easy, so the hawk is 4 / 4.5 / 9.5 / 5 / 7 (was 4 / 3 / 10 / 5 / 8; power still 6): inside the crack, braced, he wins 45.1% (was 45.1%), his 0003 body and today's body on the open lip still 0%. Hardness keeps every before-and-after: hawk throat 3.75 and feathers 5.0 (was 3.0 and 4.0; the weak-point factor is still 0.75), goat hide 9.0 (was 5.5: still a skid inside the molt window, 7.70, and through after it, 10.99), goat leg bone 45 (was 35) and "cling to her back for days" 40 (was 30), so both still need the fourth molt.
- Numbers in this file, the outlines 0004-0010, the arc plan, STATE.md and mc.md were regenerated from the engine (`python3 tools/game/regen_display.py rebalance --from <the commit before> FILES`, and `regen_display.py tables` for 2.1, 5.3 and 8). Chapters 1-10 are not changed by this; they are regenerated afterwards.

Binding rules this design serves (`power-system.md`): growth is the main pleasure; he can't interact with the system (no menu, no picks, no shop); true dragons start weak and end far above humans; the system reads him badly. Secrets it encodes without saying them: `secrets.md` #1, #2, #4, #9.

**Where the numbers come from.** Every number in this file was printed by code, never worked out by hand: `python3 tools/game/spec_reference.py` (revision 2 implements the revised rules below in full). **The engine is built** (`tools/game/engine.py`, data in `tools/game/data/`, CLI `tools/game/cli.py`; `tools/stats.py` is a thin wrapper around it). Its tests, `python3 tools/game/test_engine.py`, assert every worked example in this file; where the engine and this file disagree, a test fails. **The ch 1-11 numbers in this file (2.1, 5.3, 8) are the planned events of outlines 0004-0010**, replayed from `tools/game/fixtures/planned-ch01-11.json` (test class `PlannedBatch`); when an outline's events change, change that fixture and re-run, and this file's tables with them. (An older sample log, `fixtures/sample-ch01-11.json`, is kept only for engine-mechanics tests; its numbers are not the story's and are not in this file.) The reference script is kept only as a cross-check. **Display strings** (sheet blocks, quoted sheet values, notices) in this file and in outlines 0004-0010 come from the engine too: `python3 tools/game/regen_display.py write <files>` rewrites them, and `regen_display.py check <files>` fails on any old-format quote (two-decimal stats, `[...]` notices, blank fields, "Unreadable"). A second, independent suite, `python3 tools/game/test_adversarial.py`, recomputes the rules by hand from this file (not from the engine's code) and must also pass.

---

## 1. Stats

Five stats, kept as they are. **On every sheet, human or not, a stat shows as the engine value with two decimals** (`fmt_stat`: the engine's 4.36 shows as `4.36`, a level-14 hunter's 38 as `38.00`, an untrained adult as `10.00`; display only, the math never sees it). **EXP shows as the engine's whole EXP ÷ 100 with two decimals** (`fmt_exp`, author 2026-12-21: the goat's 150 shows as `【EXP +1.50】`, his 157 as `EXP: 1.57`, a beetle's 1 as `【EXP +0.01】`). Level, Storage and skill ranks stay whole. In this file, formulas, Power, hardness, means and the trajectory tables use the engine value; anything quoted as a sheet line or labelled "sheet values" is the display. The house format for every system line (bars around sheets, 【】 notices, `--` for an empty field, `???` for his race) is `bible/system-format.md`, checked by `tools/sysfmt.py`.

| Stat | What it drives in the engine |
|---|---|
| Strength | attack Power, hold strength, carry and drag limits, getting through a material |
| Toughness | Armour, half of HP |
| Speed | most of hit chance and dodge, breaking a hold |
| Endurance | half of HP, Stamina, how long he can carry |
| Senses | part of hit chance and dodge, noticing, tracking, seeing in the dark |

Why no sixth stat (no Mana, no Intelligence): nothing in the world uses magic yet, and his mind is a human's (not a number). If the world later gets spells or breath needs its own stat, a sixth stat is added as a data change with a migration (every old sheet gets the anchor value); nothing in this design assumes five.

**The human anchor.** An ordinary untrained adult with no levels reads **10** on every stat. Real people vary from about 7 to 13 by build and work before any level (character data); 10 is the reference everywhere.

**Derived values** (never on a sheet):
- HP = 5 × Toughness + 5 × Endurance (an untrained adult: 100).
- Stamina = 10 × Endurance (an untrained adult: 100).
- Power of an attack = Strength × W, where W is the weapon factor (a fist 0.5, his bite 1.0, a hunting spear 2.0), then the multiplier chain (section 4.6).

**How a human's stats rise.** Only three things raise a human's sheet stats, and all three are on the sheet:
1. **Level:** +1 to every stat per level.
2. **Class:** +5 more points per level, split by the class's weights (Hunter: Strength .20, Toughness .15, Speed .25, Endurance .15, Senses .25). A human gets a class at level 1; level 0 has none.
3. Nothing else. **Skills never change sheet stats** for anyone. They multiply what the stats do in an action (section 4). That keeps every sheet comparable with every other sheet: a 38 is a 38.

So a level-L human's stat = 10 + L + 5 × L × (class weight). Their mean is always 10 + 2L.

| Level | Mean stat | EXP to the next level | Total EXP to reach it | Storage (slots, kg) |
|---|---|---|---|---|
| 0 | 10 | 100 | 0 | none |
| 1 | 12 | 400 | 100 | 3, 5 |
| 3 | 16 | 1,600 | 1,400 | 5, 15 |
| 5 | 20 | 3,600 | 5,500 | 7, 25 |
| 10 | 30 | 12,100 | 38,500 | 12, 50 |
| 14 | 38 | 22,500 | 101,500 | 16, 70 |
| 20 | 50 | 44,100 | 287,000 | 22, 100 |
| 30 | 70 | 96,100 | 945,500 | 32, 150 |
| 50 | 110 | 260,100 | 4,292,500 | 52, 250 |
| 80 | 170 | 656,100 | 17,388,000 | 82, 400 |

**Human sheets** (anyone but him) are character data, not replayed: the planner sets a person's level, class, EXP into the level and skill ranks; the engine computes their stats from level and class and checks the rest is legal (skill ranks 0-10, class-granted skills at least rank 1 from the level they're granted, combos only from listed pairs within the rank limit, EXP below the level's `to_next`). People off the page don't have event logs.

**His stats** rise only from what he eats and kills (section 2) and from his molts (section 3). No level, no class. He starts as a freshly hatched true dragon: Strength 0.5, Toughness 0.8, Speed 1.5, Endurance 0.6, Senses 3.5 (mean 1.38; rebalance 2026-12-21, was 1.5 / 2 / 3 / 1.5 / 6).

---

## 2. EXP

### 2.1 Where it comes from

EXP is growth taken from what you kill or eat (`power-system.md`). One rule for everyone, humans and him.

For one **eat** or **kill** of a thing with power `P` and growth `G`, by someone whose own power is `M` (the mean of their five stats, read just before the event):

```
EXP = round_half_up( G × share × portion × party_share × rel × rep )
  share       = 0.4 for killing it, 0.6 for eating it    (eating your own kill: two events, both count)
  portion     = the part of the carcass's growth in what was eaten (2.3); 1 for a kill
  party_share = 1 alone; a party splits a kill by damage dealt
  rel         = P / M, clamped to 0.25 .. 2.5             (stronger prey gives more; the same prey gives less as you grow)
  rep         = 1 / (1 + step × n)
                n    = carcasses of this kind eaten before this one (for eat), or kills of this kind before (for kill); lifetime
                step = 0.5 if P < M (weak prey wears out fast), 0.2 if P >= M (strong food wears out slowly)
```
- **No minimum.** An eat or a kill can give 0. Weak food stops paying after a few meals (a lizard at his hatchling M: eats give 1, 1, 1, then 0; kills 1, then 0). That's the grinding guard.
- **One carcass, one n.** All the eat events from one carcass (several parts, several days, her leftovers or his own kill) share one `n`: the log gives each carcass an id (`carcass`), and only the first eat of a new carcass adds 1. Eggs are one carcass each.
- **Kinds** are data keys (`hawk`, `mountain goat`). Her leftovers are `eat mountain goat` with a portion, never a separate kind. Humans are keyed by class and level band (`human/hunter/10-14`), so a bandit doesn't wear out "humans" as one food.
- Eggs and carrion can only be eaten.
- **Rounding.** EXP is whole by rule. The product is first rounded to 9 decimals (with `Decimal`, which removes float noise such as 2.4999999999), then rounded half up to a whole number. This is the only rounding before display. Everything in this file counts EXP in these whole engine units; the page shows it ÷ 100 with two decimals (`fmt_exp`: 150 → `1.50`).

**How EXP turns into stats** (his only; humans grow by level):
```
gain to stat s = EXP (the rounded number) × per_point(stage held before the event) × feeds[s]
```
- `feeds` are the prey's stat weights (they sum to 1). A kill feeds the prey's weights too: killing a hawk grows what eating one grows.
- If the event crosses a stage threshold, the whole event uses the old stage's `per_point`; the molt applies after the gain (3.1).

**Stomach.** He can eat at most **0.3 × his body mass in kg per in-story day** (body mass of the stage he held at the start of that day: 0.75 kg as a hatchling). The engine checks every eat's kg against what's left of the day. A big animal is eaten over several days, and the meal that wins is the one with the growth-rich parts (2.3).

**Worked example: the planned ch 3-10 (outlines 0004-0010, real days; `python3 tools/stats.py log` once the events are logged, or replay `tools/game/fixtures/planned-ch01-11.json`):**

| Ch | Day | Event | M before | rel | n | Portion (kg) | EXP | Total |
|---|---|---|---|---|---|---|---|---|
| 0003 | 2 | eat hawk egg (G 30, P 0.5) | 1.380 | 0.362 | 0 | 1 (0.06) | 6.52 → **7** | 7 |
| 0004 | 2 | eat mountain goat, her leftovers (G 400, P 25) | 1.436 | 2.5 (clamped) | 0 | 0.25 (0.214, mostly heart) | **150** | 157 |
| 0005 | 3 | kill beetle (G 4, P 0.2) | 2.636 | 0.25 (clamped) | 0 | | 0.4 → **0** | 157 |
| 0005 | 3 | eat beetle | 2.636 | 0.25 | 0 | 1 (0.005) | 0.6 → **1** | 158 |
| 0008 | 5 | eat marmot (G 40, P 2) | 2.644 | 0.756 | 0 | 0.579 (0.7495, stomach full) | **11** | 169 |
| 0009 | 6 | eat mountain goat, her chewed lump (part of the heart) | 2.732 | 2.5 (clamped) | 1 | 0.16 (0.1372) | **80** | 249 |
| 0010 | 7 | eat hawk egg, the second egg (logged; left off the page) | 3.372 | 0.25 | 1 | 1 (0.06) | **3** | 252 |
| 0010 | 7 | kill hawk (G 70, P 6) | 3.396 | 1.767 | 0 | | **49** | 301 |
| 0010 | 7 | eat hawk | 3.788 | 1.584 | 0 | 0.8903 (0.6899, stomach full; about 0.5 kg of her left, mostly wings and feathers) | **59** → first molt (crosses 320) | 360 |

Sheet values (as shown): after 0004 Strength 2.90, Toughness 2.71, Speed 1.50, Endurance 2.57, Senses 3.50 (from 0.50 / 0.91 / 1.50 / 0.77 / 3.50 after the 0003 egg); after 0005 Toughness 2.73, Endurance 2.59; after 0008 Strength 3.08, Endurance 2.76, Senses 3.59; after 0009 Strength 4.36, Toughness 3.69, Speed 1.50, Endurance 3.72, Senses 3.59 (EXP 2.49 of a hidden 3.20: 78%, the "itching" band); after 0010 the stat lines show `--` (molt window); after the molt (shown in 0011) Strength 7.05, Toughness 5.42, Speed 4.84, Endurance 5.50, Senses 7.18 (mean 6.00, 41% above the 4.26 he had just before the molt).

### 2.2 What a thing is worth (the hidden rule)

The data stores each kind's **G** (a whole number). The design rule behind it is `G ≈ trace × P`, rounded once when the data is written; the engine never multiplies trace by P (a hawk's trace 11.7 × 6 is 70.2, but its G is 70). **Only the engine knows these**; nobody in the story can see a creature's G, only what their own counter did.

| Kind | Trace (design only) | Stored G (examples) |
|---|---|---|
| beasts | 7-20, set per species | lizard 5, hawk 70, mountain goat 400, beetle 4 |
| eggs | set per species (a whole animal's growth to come) | hawk egg 30 |
| **humans** | **30** | an untrained adult: P 10, G 300 |
| **beast-line dragons** | **83** | P 60, G 5,000 |
| hollows (fallen humans) | 83 × 0.2-0.5 by family line, applied when the data is written | the foster mother: P 70, G 1,743 (5,810 × 0.3) |
| true dragon | not in the data | nobody alive has eaten one |

This is `secrets.md` #1 in numbers: humans give about twice what a beast of the same power gives, and dragons the most, because humans are thinned dragons and beast-line dragons are thinned less. **Eggs are outside that comparison**: an egg can't fight, so its P is only what it would put up against teeth (`rel`), and its growth is the animal it would have become. The rule in `power-system.md` compares creatures of the same strength; no egg is one. The world's wrong explanation (souls, "a reasoning mind is worth more") is story, not engine. Hollows give 30% because a hollow's family line kept less (#9), and on a reread every "bad-luck" dragon was a person.

### 2.3 Where a carcass keeps its growth (parts)

Growth isn't spread evenly through a body. For every creature over 0.5 kg:

| Part | Share of the growth | Share of the body's mass |
|---|---|---|
| heart | 0.35 | 0.005 |
| blood | 0.20 | 0.07 |
| bone and marrow | 0.25 | 0.15 (only if his bite gets through the creature's bone, 4.7) |
| meat (everything else) | 0.20 | 0.775 |

- `portion` = the sum over parts of (part's growth share × how much of that part was eaten). The log records `portion` and `kg`; the engine checks that the kg is at least what the richest parts would need for that portion (you can't get a quarter of a goat's growth from 50 g of meat) and that it fits his stomach that day.
- Things under 0.5 kg (eggs, beetles, lizards) are eaten whole; their growth is even by mass.
- This is why predators eat the heart first, and why a hatchling can take 150 EXP from a goat: a quarter of a 60 kg goat's growth sits in 0.214 kg if it's mostly the heart. By plain meat it would be 58 kg.
- For dragons the same split makes the parts trade (hearts, blood, bones): parts are items (section 6) that carry their G, P and growth share, so they can be sold, smuggled and eaten later; `rel` and `rep` use the eater's M on the day they eat it. This is why a whole economy runs on dragon parts.

### 2.4 Levels (humans only)

EXP fills toward `to_next(L) = 100 × (L + 1)²`, then the level goes up and the leftover carries over (several levels in one meal is possible). Human sheets show the same numbers ÷ 100: `EXP: 92.12 of 225.00`.

How it plays out (first time, alone, from the reference script). The level is held for both events, so this is a yardstick, not a replay: at level 0 the kill (400) already takes a person to level 1, the eat then reads M 12 and gives 500, and the pair is 900, not 1,000 (the engine does it that way; `test_adversarial.py`).

| Human level | Mountain goat, kill + eat | Level-5 bandit, kill only | Beast-line dragon, solo kill only |
|---|---|---|---|
| 0 | 1,000 | 480 | 5,000 |
| 5 | 500 | 240 | 5,000 |
| 10 | 333 | 160 | 4,000 |
| 20 | 200 | 96 | 2,400 |

Eating the dragon as well adds its parts (2.3) on top, part by part. Beasts stop being enough by level 10-20 (they're weaker, and the same kind wears out for life), which is why everyone strong is a dragon hunter, a dragon-part buyer or a killer of people.

### 2.5 His sheet and the notices

The counter's label is **EXP** (author's word, twice). On a human sheet EXP fills toward a level (`of 225.00`); on his there's nothing after the number, so it only climbs and never resets.

```
━━━━━━━━━━━━━━
Name: --
Race: ???
Class: --
Level: --
EXP: 1.57
Storage: --

Strength: 2.90
Toughness: 2.71
Speed: 1.50
Endurance: 2.57
Senses: 3.50

Skills:
Climbing Lv. 1
━━━━━━━━━━━━━━
```

- The sheet sits between two bars of 14 `━` (the half-window, `bible/system-format.md`). **Name, Class, Level, Storage** show `--`; **Race: ???** (T01). Stats and EXP with two decimals (EXP ÷ 100), commas from 1,000; Level and Storage whole.
- **Skills** go below the stats under the heading `Skills:`, one per line, `Name Lv. N`, in the order he got them (section 4). A skill the system can't name shows as `??? Lv. 1` (section 4.1), the same `???` as his Race.
- **Notices** appear by themselves, for a moment, and go. On the page they're in lenticular brackets on their own line (Webnovel drops italics; readers of translated novels know 【】): `【EXP +1.50】`, `【Climbing Lv. 2】`, `【??? Lv. 1】`, and for humans `【Level 15】`. Only these kinds: EXP after an eat or kill that gave at least 1 engine EXP, `【EXP +0.01】` (nothing for 0, never `【EXP +0.00】`: the beetle kill in 0005 is silence); a skill or combo line when it's noticed or ranks up; nothing at a molt (the stat lines just show `--`, 3.2).
- **On the page:** each notice gets its own line, then one beat of his reaction before the next; never more than three in a row. The full sheet at most every 2-3 chapters, plus every molt, and only when something changed that the reader can feel. Hidden values (G, trace, rel, thresholds, hit odds) never appear in a chapter.
- **A visible tick every chapter** (planner rule, from the LitRPG reader): each chapter has at least one of an EXP notice, a rank-up, a material he now gets through, or a body change. A chapter with none needs the reason the progression check asks for.
- **What counts as interacting.** Interaction means changing the system's state: choices, picks, storage, anything that makes the system do something other than show. Looking is perception. He can call up his own sheet and read another person's by looking at them and concentrating (`power-system.md`); he can't open storage or choose anything. Never a creature's sheet: beasts and dragons have none. Others' notices are invisible to him.

---

## 3. Evolution stages (his molts)

When his EXP total reaches a threshold, he molts. The thresholds are **only in the engine**: his sheet has no target, so neither he nor the reader knows how close the next one is. His body tells them.

### 3.1 What a molt does in the engine

- A **crossing** is the event that takes EXP past the next threshold. The molt starts at the crossing: every stat is multiplied by the stage's multipliers (on average ×1.42 for the first molt, then ×1.28, ×1.23 and ×1.20 for stages 2-4, weighted toward what changes; rebalance 2026-12-21), and the new stage's `per_point` applies from the next event on (2.1).
- New **body traits** switch on. Traits are multipliers in category B (section 4.6). Each trait has a line (bite, grip, armour, fall, ...); a later stage's value **replaces** the earlier value in the same line, it doesn't stack with it.
- **The molt window** lasts the stage's molt days, counted in in-story days: it starts on the crossing's day and ends automatically at the start of day (crossing day + molt days). The engine logs `molt_done`; nobody types it.
- **A second crossing inside the window is queued, not refused.** The queued molt starts when the first one ends: its multipliers apply then, its own window follows, and the stat lines show `--` through both. One huge meal can queue several. Food eaten during the window counts normally (the hawk in 0010 is eaten inside the first window, at stage 1's rate).

### 3.2 What the sheet does

Inside a molt window the five stat lines show **`--`**, like his name (the system can't read a body that's changing). EXP and skills still show. When the window ends they come back, all higher at once. In fights inside the window he is soft: state ×0.7 on Armour and Power (section 4.6, category S). `check_numbers.py` accepts `--` stat lines only inside a window.

**Before a molt (planner rule).** `stats.py next` (planners only) prints how close he is as a band: under 75% of the way from the last threshold, nothing; 75-90%, **itching**; 90% and up, **close**. Body signals escalate over at least two chapters before every molt: itching, then flaking and tight skin, then not being able to sleep. After 0009 (planned) he's at 249 of 320 (78%): itching, which is the itch and the sleepless night in the 0009 outline; 0010's meal crosses it.

**Aging.** Time alone gives him nothing: growth that comes from waiting would be cheap growth (`power-system.md`, "Growth can't be cheap"). Aging works through the molts: each takes days, and a body only changes when it has eaten enough. For other creatures, age is in the data (a hawk chick and an adult hawk are different stat blocks).

### 3.3 The stages

Stat multipliers (Str / Tou / Spd / End / Sen) for stages 1-4 are in `tools/stats.py` STAGES. Mass is his weight, for the stomach and carry limits. `per_point` falls with every stage (0.040, 0.020, 0.012, 0.008, 0.006 for stages 0-4 since the 2026-12-21 rebalance, then ×0.75 per stage: 0.0045, 0.003375, ...); `stages.json` stores each listed value, and past stage 12 the open-ended rule below generates them.

| Stage | At EXP | Per point | Multipliers | Molt days | Body | New traits (category B) and what they let him do | Arc 1 (sample) |
|---|---|---|---|---|---|---|---|
| 0 hatchling | 0 | 0.040 | | | cat-sized, 2.5 kg, grey baby scales, wings open halfway, milk teeth | bite 1.0, grip 1.0 | ch 1 |
| **1 first molt** | **320** | 0.020 | 1.35 / 1.45 / 1.50 / 1.45 / 1.35 | 1 (overnight) | a third longer, 5 kg; baby scales flake off like sunburnt skin, new ones thicker and still colourless; milk teeth out, a sharper set in; the torn claw sheds and a new one grows (the molt replaces, it doesn't heal cuts) | **bite ×1.3**, **grip ×1.2** (every claw works). Bites through goat hide once the window is over (4.7) | **0010**, the hawk kill; done by the morning of 0011 |
| 2 second molt | 720 | 0.012 | 1.25 / 1.35 / 1.25 / 1.25 / 1.30 | 2 | fox-sized, 9 kg; scales harden; first sheen of colour in sunlight (which colour: author) | **armour ×1.25** against attacks tagged `natural` (teeth, talons, horns, claws); **tracking**: follows a trail up to a day old | ch ~19 |
| 3 third molt | 1,300 | 0.008 | 1.20 / 1.20 / 1.30 / 1.25 / 1.20 | 3 | dog-sized, 22 kg; wings open fully, wider than he is long; still can't lift off | **fall damage ×0.5**, safe drop height ×2 (wings brake); **sprint ×1.1** on movement rolls (not dodge) | ch ~36 |
| 4 fourth molt | 2,050 | 0.006 | 1.25 / 1.25 / 1.15 / 1.20 / 1.15 | 4 | wolf-sized, 45 kg; jaw and neck thicken | **bite ×1.6** (replaces 1.3): cracks a goat's leg bone for the marrow, like the bones in 0004; **grip ×1.4** (replaces 1.2): strong enough to cling to her back for days (the crossing, 4.7) | ch ~55, his first own mountain goat |
| 5 (sketch) | 6,000 | 0.0045 | ×1.20 each stat | | first flight | bite ×2.0 (sketch) | arc 2-3 |
| 6 (sketch) | 15,000 | 0.003375 | ×1.20 | | breath | bite ×2.4 (sketch) | arc 3+ |
| 7-12 (sketch) | 35,000 to 2,000,000, listed in `stages.json` | ×0.75 per stage | ×1.20 | 7-12 | | the bite line +0.4 per stage (sketch) | |
| **13+ (generated)** | the rule below, forever | ×0.75 per stage | ×1.20 | +1 every 2 stages | ×1.5 per stage | the bite line +0.4 per stage | |

**Open-ended evolution: the rule past the listed stages (2026-12-17).** There is no last stage. Past stage 12 every stage is generated by the engine (`engine.generate_stage`, rule in `stages.json` "beyond"), deterministically, so a log can run to chapter 1,000 and past it without anyone typing a stage in: threshold ×2.2 per stage (rounded to 2 significant figures), `per_point` ×0.75, every stat ×1.2 at the molt, mass ×1.5, one more molt day every 2 stages, and the bite line +0.4. Because the gap between thresholds grows ×2.2 while `per_point` falls only ×0.75, the stat points one stage's worth of EXP buys grow ×1.65 a stage, and every molt is still a flat 20% on numbers that keep growing: on the sheet a late molt moves each stat by tens or hundreds at once (`Strength: 1,234.50`). `validate` refuses a rule that would let gains shrink. Bodies and traits past stage 12 are the author's to design when the story gets there; the generated ones are placeholders that keep the numbers honest. Printed by the engine (`python3 -c` over `Data().stage(n)`; asserted in `test_engine.py` Stages):

| Stage | At EXP | Per point | Stat points the stage's EXP buys (one stat, all EXP into it) | Molt days | Mass kg | Bite line |
|---|---|---|---|---|---|---|
| 12 (listed) | 2,000,000 | 0.000601 | 1,442 (sheet `+144,163`) | 12 | 11,520 | 4.8 |
| 13 | 4,400,000 | 0.000451 | 2,388 (sheet `+238,769`) | 13 | 17,280 | 5.2 |
| 14 | 9,700,000 | 0.000338 | 3,818 (sheet `+381,806`) | 13 | 25,920 | 5.6 |
| 15 | 21,000,000 | 0.000253 | 6,335 (sheet `+633,527`) | 14 | 38,880 | 6 |
| 20 | 1,100,000,000 | 6.01e-05 | 78,176 (sheet `+7,817,625`) | 16 | 295,245 | 8 |
| 25 | 57,000,000,000 | 1.43e-05 | 1,041,743 (sheet `+104,174,312`) | 19 | 2,242,017 | 10 |
| 30 | 3,100,000,000,000 | 3.39e-06 | 12,529,849 (sheet `+1,252,984,857`) | 21 | 17,025,314 | 12 |
| 40 | 8,100,000,000,000,000 | 1.91e-07 | 1,887,956,254 (sheet `+188,795,625,361`) | 26 | 981,765,423 | 16 |
| 50 | 21,000,000,000,000,000,000 | 1.07e-08 | 268,478,414,794 (sheet `+26,847,841,479,394`) | 31 | 56,613,541,483 | 20 |

**No ceiling (`secrets.md` #4, `power-system.md`).** Human levels give a fixed +2 mean per level while the EXP per level grows with the square of the level, and the `rel` clamp starves strong humans of easy food: humans flatten out. His molts multiply everything he already has, and stage traits sit in the one multiplier category with no cap.

**"End far above humans", checked.** A human's best chain is capped: K 3 × C 2 × I 2.5 = ×15. His is K 3 × C 2 × B, with no items. So to beat a human on one action he needs his stat × B > 2.5 × theirs. Long-run sketch (stages 5-12 at ×1.20, per point ×0.75 per stage; **not tuned**, only to show the shape; printed by `spec_reference.py` before the 2026-12-21 rebalance, which starts him from a higher arc-1 end, mean 17.90 instead of 14.57, so the real curve runs a little ahead of this sketch), against the strongest humans (level 80, mean 170, fully geared: 170 × 15 = 2,550):

| Stage | At EXP | His mean | A human with the same lifetime EXP | B his main attack line needs to pass a capped level-80 | Sketch B on the bite line |
|---|---|---|---|---|---|
| 5 | 6,000 | ~31 | level 5, mean 20 | 13.9 | 2.0 |
| 7 | 35,000 | ~83 | level 9, mean 28 | 5.1 | 2.8 |
| 8 | 80,000 | ~138 | level 12, mean 34 | 3.1 | 3.2 (passes) |
| 9 | 180,000 | ~228 | level 17, mean 44 | 1.9 | 3.6 |
| 10 | 400,000 | ~380 | level 22, mean 54 | 1.1 | 4.0 |
| 12 | 2,000,000 | ~759 | level 38, mean 86 | 0.6 | 4.8 |

With the sketch trait line (+0.4 per stage from stage 5) he passes the strongest geared human on his bite at stage 8; on bare stats alone (B 1) by stage 11. Equal EXP is not equal food: strong beings get less per meal (`rel`), so this table flatters him early. The real pacing is tuned arc by arc. The promise it must keep: weaker than everyone for a long time, then past the strongest humans, with no end.

He never flies in arc 1.

---

## 4. Skills

### 4.1 How the system notices a real action and names it

Every real action he does under strain counts as **practice** for that skill. Easy repeats count for nothing: walking isn't practice, climbing a cliff with a torn claw is.

| Strain (logged on the event) | Practice per use |
|---|---|
| easy | 0 |
| hard (real effort, real chance of failing) | 1 |
| limit (at the edge of what his body can do, real danger) | 3 |

- A failed attempt gives half.
- At most **3 counted uses per skill per in-story day** (no grinding inside a scene). Extra uses count 0, with a warning.
- **Kill credit:** a kill event that names skills counts as **one use** of each, worth its strain practice plus 0.25 × that kill's EXP. It takes one of the day's 3 uses (no uses left, no credit), and **one event raises a skill by at most one rank** (practice past the next rank's threshold is lost). This is how EXP raises skills without a big kill jumping a skill to rank 10.
- **Rank r needs 5 × (r² − r + 2) practice in total:** rank 1 at 10, 2 at 20, 3 at 40, 4 at 70, 5 at 110, 6 at 160, 7 at 220, 8 at 290, 9 at 370, 10 at 460. Rank 10 is the top. Ranks 1-3 come every few chapters of real use; the gaps grow by 10 each rank, so the later ranks are slow.
- A skill is **noticed** when it reaches rank 1: the line appears (a notice), and it's on his sheet from then on. Practice from before the sheet first appeared counts too (the system was always recording, like the 5 EXP from the egg), so the first sheet can already carry a skill.

**Naming.** The system names a skill from the human skill list: the closest human action. Climbing is Climbing; a bite is Bite. **If no human action fits at all** (a tail strike, bracing with half-open wings, later his breath), the system can't name it: `??? Lv. 1`, the same `???` it shows for his Race. Same clue as the blank name (T01), never pointed at. He reads it as more glitch.

**Humans** get skills two ways: (1) their **class grants** skills at levels 1, 3, 5, 10, 15, 20, 25 and every 5 after, each at rank 1, and every level-up adds 10 practice to every class skill; (2) by doing, exactly like him. He gets skills only the second way. The system picks a human's class at level 1 from what they practised most; nobody chooses. No picks for anyone.

### 4.2 Tags (combos only)

Every skill has tags. **Tags decide only which skills can combine** (4.4). Which rolls a skill improves is its `rolls` list (4.3), nothing else.

Skill tags: `strike` (an attack), `hold` (keeping a grip on a foe), `grip` (holding on to terrain), `movement`, `natural` (body weapon), `tail`, `wing`, `weapon:spear` (etc.), `senses`, `carry`, `passive` (always on for its rolls).

**Attacks** carry tags too (in `creatures.json` and `items.json`): `natural` plus one of `tooth`, `talon`, `horn`, `claw` for body weapons; `point`, `edge` or `blunt` for weapons. Traits and items that work "against" something name attack tags (the stage-2 armour: `natural`).

### 4.3 What a rank does

Each skill adds a fixed bonus per rank to the rolls in its **`rolls` list**, in **category K** (additive with other skills, section 4.6). Arc-1 skills and a few human class skills:

| Skill | Tags | Rolls | Per rank | Who |
|---|---|---|---|---|
| Climbing | movement, grip | climb speed, grip, hold (only while braced) | +10% | him (planned: rank 1 in 0003, unseen; rank 2 in 0006) |
| Bite | strike, natural, hold | bite Power | +10% | him (planned: rank 1 in 0007 at the lump, rank 2 at the first hawk latch, 0010) |
| `??? Lv. 1` (tail strike) | strike, natural, tail | tail Power | +10% | him, later in arc 1 |
| Swimming | movement | swim speed; Stamina cost −5%/rank | +8% | him, if the fish chapters happen |
| Tracking | senses | following a trail | +10% | Hunter class (level 1); him by doing, after stage 2 |
| Spear | strike, weapon:spear | spear Power, spear hit chance | +10% / +5% | Hunter (level 1) |
| Lunge | strike, movement | attack Power when closing distance | +8% | Hunter (level 3) |
| Snare | grip, senses | trap holds | +12% | Hunter (level 5) |
| Endure | passive | HP | +5% | Warrior, Porter |
| Haul | carry, passive | carry and drag limits | +10% | Porter |

### 4.4 Combinations

Two skills **combine** into a new skill (a combo) when all four are true:
1. The pair is listed in `combos.json`. Only pairs whose tags link can be listed: `strike + grip`, `hold + grip`, `strike + movement`, `weapon + movement`, `senses + strike`, `tail + strike`. The engine never invents a combo; the author names each one.
2. Both skills are at rank 1 or more after the event's own practice is added (so a skill noticed in an event can form a combo in that same event).
3. Both are named on the same event (one action).
4. The combo's own practice reaches 10. It earns practice only from events naming both skills, at the same rates (hard 1, limit 3, half on a fail, kill credit, 3 counted uses per day, one rank per event).

Then it's noticed like a skill (`【Clinging Bite Lv. 1】`, its own line), ranks up on the same curve, and its rank can never be more than the lower of its two skills' ranks plus one. A combo is not a component: combos never combine further. Combos are not passive.

**Arc-1 combo (name: Claude's call, 2026-12-17; the author rejected "Hold Fast" and leaves skill names to Claude):** **Clinging Bite** = Bite + Climbing (strike/hold + grip): latch on with the jaws while all four feet are braced. **Rolls: hold strength, only while braced.** +15% per rank (category C). It never adds to bite Power; it keeps the bite in. The name is a human one (a jaw that locks shut and won't let go), which fits the rule that the system names a skill after the closest human action.

Human example: **Running Thrust** = Spear + Lunge, +15% per rank to spear Power on the charge.

### 4.5 Which bonuses apply to one action

An action (an event, or one roll in a fight) names up to **3 skills**. `passive` skills don't count toward the 3.
- Every named skill whose `rolls` list has this roll adds its K bonus. A condition in the list ("only while braced") must hold.
- **At most one combo applies per action:** the highest-ranked combo whose two skills are both named and whose `rolls` has this roll (ties: the order in `combos.json`). Two combos never stack, even with three skills named.
- Skills not named don't apply, except `passive` skills, which always apply to their rolls.

### 4.6 Multiplier categories, stacking and order of operations

```
value = base × K × C × B × I × E × S
  base = the stat (or Strength × W for an attack's Power)
  K  skills       1 + sum of skill bonuses          (additive inside)   cap ×3.0
  C  combo        1 + the one combo's bonus          (additive inside)   cap ×2.0
  B  body         product of his stage traits        (multiplicative)    no cap   (humans: 1)
  I  items        1 + sum of item bonuses            (additive inside)   cap ×2.5 (he has none)
  E  situation    product of terrain, position, cover (multiplicative)   clamped to ×0.25 .. ×2.0
  S  state        exhausted ×0.5 (Accuracy, Dodge, Power); molting ×0.7 (Armour, Power);
                  latched ×0.8 (his Power on the held target) and ×0.5 (his Dodge)   (multiplicative) no cap
```
- **Additive inside a category, multiplicative across categories.**
- Each category is capped or clamped **on its own, before** the categories are multiplied. Because the categories multiply, the order only matters for the caps, and the caps are per category, so the result is fully defined.
- Being **braced** is a condition, not a multiplier: it's what lets Climbing and Clinging Bite apply to hold strength. (The "braced ×1.10" in the first calibration was Climbing 1's K bonus, not a situation modifier.)
- Rounding only at display (section 7.3).
- The one uncapped channel is B, his body: that's the no-ceiling rule in the maths. Humans' big channel (I, gear) is capped.

**Worked examples** (from `spec_reference.py`; A and A' are formula examples on an older sample's base of 7.49, not the plan. The plan's numbers: after the first molt his bite is 7.05 × K 1.20 (Bite 2) × B 1.30 = **10.99**, and his braced hold 7.05 × K 1.20 × C 1.15 × B 1.20 = **11.67**; see 4.7):

- **A. A stage-1 bite**, Bite 1: base 7.4946 × W 1.0 → K 1.10 (Bite +0.10) → C 1 (Clinging Bite never adds to Power) → B 1.30 (stage-1 teeth) → I 1 → E 1 → S 1 = **10.7173**.
- **A'. A stage-1 hold, braced in a crack**, Climbing 2, Clinging Bite 1: base 7.4946 → K 1.20 → C 1.15 → B 1.20 (stage-1 grip) = **12.4111**.
- **B. A level-14 Hunter's spear thrust** downhill: Spear 4, Lunge 3, Running Thrust 2, hunting spear (W 2.0), barbed head (+0.2 item), downhill (×1.1): base 38.00 × 2.0 = 76 → K 1.64 (0.40 + 0.24) → C 1.30 → B 1 → I 1.20 → E 1.10 = **213.8822**.
- **C. Caps:** base 10 with skill bonuses summing to +2.6 → K capped at 3.00; situation 0.5 × 0.4 = 0.20 → clamped to 0.25: 10 × 3.00 × 0.25 = **7.5000**.
- **D. Exhausted:** base 10, K +0.3, S ×0.5 = **6.5000**.

### 4.7 Getting through things (materials)

A bite or strike gets through a material when its Power, **the full chain in 4.6** (skills, body traits, state), is **≥ the material's hardness**. Hardness lives in the data. The check uses his stats just before the bite (a bite that opens a meal comes before the meal's gain). This is the check behind his before-and-after moments; write them as callbacks: same object, same motion, different result.

| Material | Hardness | When it's tested (planned events; asserted in `PlannedBatch.test_through`) |
|---|---|---|
| marmot skin | 2.5 | 0008: 2.90 × K 1.10 (Bite 1) = 3.19 → goes through, the first skin he opens |
| hawk egg shell | 3.0 | 0003: 0.50, skids; 0010: 4.36 × K 1.10 = 4.79, goes through |
| hawk throat (thin feathers) | 3.75 | 0003: 0.50, no; 0010: 4.79, teeth go in (first latch) |
| hawk body feathers | 5.0 | 0003: 0.50 and 0010 at Bite 1: 4.79, both stop him; at Bite 2 (the first latch makes it): 4.36 × K 1.20 = 5.23, through (the neck bite in the turn) |
| goat hide | 9.0 | 0004: 0.50, skids (he doesn't try it in 0009: 4.79); 0011 after the molt window: 7.05 × K 1.20 (Bite 2) × B 1.3 = 10.99, through. Inside the window it would be ×0.7 = 7.70, a skid: the bite has to come after the molt is done |
| goat leg bone | **45** | stage 3 (18.3 × Bite 3 K 1.3 × B 1.3 = 30.93) no, and still no at Bite 6 (38.06); only Bite 10 would pass (47.58). Stage 4 (25.7 × Bite 2 K 1.2 × B 1.6 = 49.34) yes: marrow like the 0004 bones |
| cling to her back for days (grip) | 40 | stage 3: 18.3 × Climbing 3 K 1.3 × grip 1.2 = 28.55, no (Climbing 5: 32.94, no); stage 4: 25.7 × 1.3 × grip 1.4 = 46.77, passes. The crossing needs the fourth molt |

(Stage 3 and 4 Strengths are the sample diet's, section 8: 18.3 at ch 40, 25.7 at the fourth molt.)

Bone hardness also decides whether he can reach marrow when he eats (2.3): a marmot's bones (4.0) are shut to him in 0008 (3.19), so a whole marmot is at most 0.75 of its growth to him until his bite beats 4.0.

---

## 5. Combat resolution

The sim never decides what happens in the story. It tells planners whether a fight they want is believable with the numbers on the sheet, and which situation (where, how, with what) makes it believable.

### 5.1 One exchange

Both sides act at once; damage lands at the end of the exchange.
- **Accuracy** = (0.6 × Speed + 0.4 × Senses) × chain. **Dodge** = (0.7 × Speed + 0.3 × Senses) × chain.
- **Hit chance** = Accuracy / (Accuracy + Dodge), clamped 5%-95%.
- **Damage on a hit** = Power² / (Power + Armour), Armour = Toughness × chain. (Weak attacks against thick hide do almost nothing; nothing is ever exactly zero.)
- **HP** = 5 × Toughness + 5 × Endurance. **Stamina** = 10 × Endurance; an attack or a hold costs 1, struggling in a hold 1.5. At 0 Stamina: exhausted (S ×0.5 on Accuracy, Dodge and Power).
- **Holds.** An attack with the `hold` tag (his bite) that hits can latch. While latched (category S): his attack hits every exchange at Power ×0.8 against the target's weak point; his own dodge is ×0.5. The **weak-point factor** = the weak spot's hardness ÷ the body's hardness from the materials table (a hawk: throat 3.75 ÷ feathers 5.0 = 0.75); a creature with no listed weak spot has 1.0. Each exchange the target tries to break free: chance = 0.5 × Break / (Break + Hold), Break = (Strength + Speed) / 2 × chain, Hold = Strength × chain (Climbing, Clinging Bite and grip traits apply only when braced).
- **Fleeing.** A creature with a flee point (a marmot at 30% HP) runs when it drops below it and isn't held. A flight is not a kill.
- Both dead in one exchange counts as a loss. 300 exchanges without an end is a stall.
- **Not modelled yet:** a flyer in open air (striking from above and leaving, a hold that can't be kept on a bird in flight). Until the engine has an `airborne` situation, "open" fights below mean on the ground or a ledge.

### 5.2 The deterministic check

Expected damage per exchange = hit chance × damage on a hit, both ways; exchanges to win = HP ÷ that. No holds, no fatigue, no fleeing: a quick read only.

### 5.3 The Monte Carlo sim

The same exchange loop with dice: 10,000 fights, Python's `random.Random(seed)`, default seed 1. Reports win, loss, flee and stall rates.

**How to read the win chance:**

| Win chance | Reads as |
|---|---|
| 70%+ | he should win; make the cost the story |
| 35-70% | a real fight; good for set pieces |
| 10-35% | an underdog win needs a reason on the page (a place, a trick, luck the reader sees) |
| under 10% | not believable; change the situation or the fight |

**Calibration on the planned log** (10,000 runs, seed 1; creature stat blocks in section 7; "crack" = the hawk's wings jammed: her Accuracy ×0.6, Dodge ×0.4, Power ×0.7 (can't rake from above), Break ×0.5; "braced" = `--a-cond braced --a-skills bite,climbing`; every row asserted by `PlannedBatch.test_calibration_table`):

| Fight | Expected: he deals / he takes per exchange | Win | Loss | Flee |
|---|---|---|---|---|
| 0003 stats (after the egg), open lip, vs the hawk | 0.010 / 3.235 | 0.0% | 100% | |
| **0003 stats, inside the crack** (where the 0003 fight began) | 0.020 / 1.872 | **0.0%** | 100% | |
| 0010 before the fight (after the egg; Bite 1, Climbing 2), open lip | 0.521 / 2.158 | 0.0% | 100% | |
| 0010, inside the crack | 0.989 / 1.122 | 40.4% | 59.6% | |
| **0010, inside the crack, braced (his plan)** | 0.989 / 1.122 | **45.1%** | 54.9% | |
| 0010 after the turn (Bite 2, Clinging Bite 1), braced, as if fresh | 1.124 / 1.122 | 75.1% | 24.9% | |
| after the first molt (0011 sheet), on a ledge (no flight modelled) | 3.102 / 1.364 | 100.0% | 0.0% | |
| same, braced (Climbing 2, Clinging Bite 1) | 3.102 / 1.364 | 100.0% | 0.0% | |
| 0008 stats vs a live marmot | 1.095 / 0.182 | 40.3% | 0% | 59.7% |
| 0005 stats vs a mountain goat | 0.028 / 44.689 | 0% | 100% | |
| the foster mother vs a mountain goat | 114.4 / 5.0 | 89.9% | 0% | 10.1% |

What this says for the outlines: the hawk fight in 0010 needs both his growth and his plan. His 0003 body has no chance even inside the crack; today's body has none on the open lip; today's body inside the crack, braced, is close to a coin flip (45.1%, "a real fight"). So the reader's story is "same crack, same hawk, five days stronger", and the plan is what lets the new strength count. The sim starts him fresh, so for a tired start (0010 comes after a sleepless night) the odds are a best case; the page shows the tiredness and wins by the hold. The damage medians the CLI prints are over all fights, losses included, so they don't describe his wins. After the first molt a hawk that has to fight him on a ledge has no chance against him (100%); a hawk in open sky is not modelled, so don't use that row for a fight against something that can fly away. A live marmot gets away more often than not (59.7%; which is why her dead one at the cave mouth is such good bait). For the replanner: the crack and the hold are the levers; the exact mods are situation data and can be tuned against this table, never the core formula.

---

## 6. Items and inventory

### 6.1 Human system storage

- Unlocks at level 1: **2 + level slots** and **5 kg × level** total. One kind of item per slot. Things in storage weigh nothing on the body. The sheet shows `Storage: 9 of 16` (slots used of slots).
- Opening it changes the system's state, so it's an interaction (2.5): a human perk only.

### 6.2 His storage

`Storage: --` on his sheet, always. He can't open it, and there's nothing to open: he has no level for it to grow from. He'll read it as one more broken field (and later, maybe, a gamer's grief about having no inventory). On a reread: the system never gave a dragon body a pocket; a dragon's hoard is physical.

### 6.3 His hoard (physical)

Code tracks every item he takes, carries, stashes or loses (`gain_item`, `lose_item`, `move_item`). Each item has an owner and a place: `carried:jaws`, later `carried:back` (from stage 4), or `stash:<place>`. The pendant is **hers**: an item with owner `foster mother`, never in his hoard. A carcass he's part-way through is an item with its `carcass` id and how much of its growth is gone.

**Carry limits from Strength:**
- Sustained carry = 2.5 kg × Strength (untrained adult: 25 kg). Drag or static hold = 3 × carry (adult: 75 kg).
- Before stage 4 he has only his jaws: carry × 0.4.
- Over the carry limit: Speed ×0.5 on movement and Stamina cost ×2. Over the drag limit: he can't move it.

| After | Strength (engine value; the sheet shows it with two decimals) | Jaws carry | Drag / hold |
|---|---|---|---|
| 0003 | 0.50 | 0.50 kg | 1.50 kg |
| 0004 | 2.90 | 2.90 kg | 8.70 kg |

So the 4 kg marmot in 0007 is more than he can carry and less than he can hold: he can grab it and drag it for the tunnel, and hang on to it all the way down from her teeth, but he can't run with it. That's what the outline already has. (He eats it in 0008, so 0007's limits are the 0005 ones: Strength 2.90.)

### 6.4 Items (data)

`items.json`: id, name, kg, tags, and for gear W (weapons, with attack tags) or an I bonus (armour, barbed heads, charms). Dragon parts are items carrying their own G, P and growth share (2.3). He uses no gear; his hoard is things, not bonuses.

---

## 7. Data layout, event log, determinism

### 7.1 Data files (`tools/game/data/`)

| File | One entry has |
|---|---|
| `creatures.json` | key; five stats (power = their mean); **G** (stored, whole); feeds (stat weights summing to 1); mass kg; attacks [{name, W, tags, hold}]; materials (hide, shell, bone, weak spot hardness); flee point; eat_only; age band |
| `skills.json` | key; display name (blank for no human match); tags; rolls (with conditions such as "only while braced"); bonus per rank; classes that grant it and at which level |
| `combos.json` | key; the two skill keys; display name; rolls; bonus per rank (category C) |
| `stages.json` | n; at (EXP); per_point (each value stored); stat multipliers; molt days; traits [{line, roll, value, against tags}]; mass; body text |
| `classes.json` | name; stat weights (sum 1); granted skills by level |
| `items.json` | key; name; kg; tags; W or I bonus; for parts: G, P, growth share, source creature |
| `rules.json` | every constant in this file (shares, clamps, steps, caps, part split, stomach factor, practice rates, rank curve, uses per day, kill credit, carry factors, proximity bands), so nothing is hard-coded twice |

Arc-1 creature stat blocks (Str / Tou / Spd / End / Sen; mass): hawk 4 / 4.5 / 9.5 / 5 / 7, 1.2 kg (talons W 1.2, tags natural, talon; feathers 5.0, throat 3.75, bone 2.0; rebalance 2026-12-21, was 4 / 3 / 10 / 5 / 8 with feathers 4.0 and throat 3.0); marmot 2 / 2 / 2.5 / 2 / 1.5, 4 kg (W 0.6, flees at 30%; skin 2.5, bone 4.0); mountain goat 35 / 30 / 20 / 25 / 15, 60 kg (horns W 1.5; hide 9.0, leg bone 45); the foster mother 90 / 85 / 55 / 70 / 50 (power 70, bite W 2.0, stored G 1,743). Her numbers are a taste call. Masses are Claude's call (a goshawk-sized hawk, an alpine marmot, a mountain goat).

### 7.2 The event log (`state/arc-NN.json`)

A list in chapter order. Every event has `chapter` and **`day`** (in-story day, required: it runs the stomach, the molt window and the skill uses).

```
{"chapter": "0001", "day": 1, "event": "hatch"}
{"chapter": "0003", "day": 2, "event": "use_skill", "skill": "climbing", "strain": "hard", "result": "success", "count": 3}
{"chapter": "0003", "day": 2, "event": "eat", "thing": "hawk egg", "carcass": "egg-1", "portion": 1, "kg": 0.06}
{"chapter": "0004", "day": 2, "event": "eat", "thing": "mountain goat", "carcass": "goat-0004", "portion": 0.25, "kg": 0.214}
{"chapter": "0007", "day": 4, "event": "gain_item", "item": "marmot carcass", "where": "carried:jaws"}
{"chapter": "0008", "day": 4, "event": "eat", "thing": "marmot", "carcass": "marmot-0007", "portion": 0.579, "kg": 0.75}
{"chapter": "0010", "day": 6, "event": "kill", "thing": "hawk", "with": ["bite", "climbing"], "strain": "limit", "party_share": 1.0}
{"chapter": "0011", "day": 7, "event": "expect", "what": "stage", "value": 1}
```
Events: `hatch`, `eat` (thing, carcass, portion, kg, with, strain), `kill` (thing, party_share, with, strain), `use_skill` (skill, strain, result, count), `gain_item`, `lose_item`, `move_item` (item, from, to), `expect` (an assertion: stage, skill rank, EXP or a stat; validation fails if it's wrong).
- **Stage changes, molt ends, skill notices, rank-ups and combos are never typed in by hand.** The engine computes them while replaying and lists them, with the chapter, the day and the event that caused them, in its `log` output. `expect` lets a drafter pin what the chapter shows.
- A fight is logged as its outcome (`kill`, plus `use_skill` for what he did). A long fight can be split into several events in order, so a skill noticed in the first half applies in the second.

### 7.3 Determinism

- Replay is the only source of state: same log and same data → the same sheet, byte for byte.
- Events apply in file order. At the first event of a new day: molt windows that end that day close (and a queued molt starts), and the stomach refills. Within one event: EXP from the stats before it; stat gains at the old stage's rate; a crossing starts or queues a molt; then skill practice (component skills, then combos); then notices.
- Floats inside, unrounded. **Rounding only at display**, with one shared function: the value is rounded to 9 decimals with `Decimal`, then half up to 2 decimals for stats, shown with two decimals and commas (`fmt_stat`; 2.675 shows as `2.68`, where Python's `format(x, ".2f")` would give 2.67; 38 shows as `38.00`). The sheet and `check_numbers.py` both call `fmt_stat`; `check_numbers.py` compares strings and never re-rounds. EXP: the same two-step rounding to a whole number, once per event (2.1); on display ÷ 100 with two decimals and commas (`fmt_exp`).
- The sim uses `random.Random(seed)`, default seed 1, default 10,000 runs; a given seed and setup always print the same odds.
- `validate` rejects: unknown keys, events out of chapter or day order, a missing `day`, events before `hatch`, killing an eat-only thing, an eat over the day's stomach room or with too few kg for its portion, a portion that takes a carcass past 1 (or marrow behind a bone he can't bite through), a combo not in `combos.json`, an item lost that he doesn't have, and failed `expect`s. A skill over 3 counted uses in a day is a warning (the extra uses count 0).

---

## 8. Arc-1 trajectory

His EXP and stats from the engine (`tools/game/samples.py` arc1_world, asserted in `test_engine.py`). **Ch 1-10 are the planned events of outlines 0004-0010; ch 11-60 are a sample diet played on top of them (her portions in the Her stretch, his own hunting in her absences, a mid-arc beast set piece, his first own mountain goat near the end), not canon.** The ch 11-60 sample treats each chapter as enough days to eat what it lists (no stomach cap), takes only what he can reach (no marrow until his bite beats the bone), and logs no skill use (its skill column is a sketch). "×adult" is his mean against the untrained adult's 10. The stat columns are engine values to one decimal (planner view); his sheet shows each with two decimals (5.0 is about `5.00`, exactly as `cli.py sheet` prints it). The EXP column is engine EXP; the sheet shows it ÷ 100 (360 is `EXP: 3.60`).

| After ch | EXP | Stage | Str | Tou | Spd | End | Sen | Mean | ×adult | Skills (ch 1-11 computed; later a sketch) |
|---|---|---|---|---|---|---|---|---|---|---|
| 0003 | 7 | 0 | 0.5 | 0.9 | 1.5 | 0.8 | 3.5 | 1.44 | 0.14 | Climbing 1 (unseen) |
| 0004 | 157 | 0 | 2.9 | 2.7 | 1.5 | 2.6 | 3.5 | 2.64 | 0.26 | Climbing 1 |
| 0006 | 158 | 0 | | | | | | 2.64 | 0.26 | **Climbing 2** (the chase up the cliff) |
| 0007 | 158 | 0 | | | | | | 2.64 | 0.26 | **Bite 1** (the lump) |
| 0009 | 249 | 0 | 4.4 | 3.7 | 1.5 | 3.7 | 3.6 | 3.37 | 0.34 | Climbing 2, Bite 1 |
| 0010 | 360 | **1** | 7.0 | 5.4 | 4.8 | 5.5 | 7.2 | 6.00 | 0.60 | **Bite 2, Clinging Bite 1** in the fight; stat lines `--` until 0011 |
| 0015 | 581 | 1 | 8.8 | 6.6 | 4.9 | 6.9 | 7.2 | 6.88 | 0.69 | + tail strike `??? Lv. 1` |
| 0020 | 749 | **2** | 12.6 | 10.2 | 6.2 | 9.9 | 9.4 | 9.66 | 0.97 | Climbing 3 |
| 0025 | 809 | 2 | 12.8 | 10.2 | 6.4 | 9.9 | 9.7 | 9.81 | 0.98 | |
| 0030 | 1,091 | 2 | 14.1 | 11.2 | 7.2 | 10.2 | 9.8 | 10.48 | 1.05 | Tracking 1 |
| 0040 | 1,389 | **3** | 18.3 | 14.4 | 10.3 | 13.2 | 12.0 | 13.62 | 1.36 | Bite 3, Clinging Bite 2 |
| 0050 | 1,646 | 3 | 19.1 | 15.0 | 10.7 | 13.3 | 12.0 | 14.03 | 1.40 | Climbing 4 |
| 0060 | 2,144 | **4** | 25.9 | 20.2 | 12.6 | 17.1 | 13.8 | 17.90 | 1.79 | |

- Molts in the sample: ch 10, 19, 36, 55 (about every 10 chapters early, slower later). Each one is a big jump on the sheet: the first +41% on his mean, the second +33% (mean 7.25 → 9.66 between ch 18 and 19, with the meal that sets it off), the third +27%, the fourth +26%.
- His best stat, Strength, reaches an untrained adult's 10 in ch 19 (the second molt), and his mean passes 10 in ch 28 (rebalance 2026-12-21; was ch 31 and ch 40). Only the reader can know that, and only once human sheets appear.
- **Grinding goes nowhere:** 1,000 lizards killed and eaten (seven a day, all his stomach holds, 143 days) give **4 EXP** in total, mean 1.41, no molt. One goat portion is worth 150.

**Ch 1-10 skills, planned** (computed from the planned log; practice in brackets): the climb out of the cave and down (0002, day 1, limit ×3: 9) and the ledges (0003, day 2, hard ×3: 12) notice **Climbing 1 in 0003**, before the system has shown itself, so his very first sheet in 0004 already carries the climb out of the place he was born. The chase up the cliff (0006, limit ×3: 21) makes **`【Climbing Lv. 2】`**, the visible tick in a chapter with no meal. Bite: the failed egg and hawk bites (0003: 2.0), the goat hide (0004: 2.5), the beetle fight and kill (0005: 4.5), then the lump in 0007 (two failed goes at limit, 1.5 each, and the third at limit, 3: 10.5) makes **`【Bite Lv. 1】`** as the lump breaks off. The flight is hard practice (11.5, no notice), her toe and the marmot's skin (0008: 14), and the three root holds in 0009, Bite and Climbing named together at limit, failed (18.5), which also give the combo its first 4.5. The first hawk latch (0010, limit: Bite 21.5) makes **`【Bite Lv. 2】`**; the second (combo 10.5) makes **`【Clinging Bite Lv. 1】`**. The kill names Bite only (kill credit 3 + 0.25 × 49 = 15.25, Bite 39.75, just short of rank 3). In the order the notices come on the page: `【Bite Lv. 2】`, `【Clinging Bite Lv. 1】`, `【EXP +0.49】`, then a beat, then `【EXP +0.59】` when he eats (the egg's `【EXP +0.03】` comes first and is left off the page).

### The arc-end sting (the hunters' sheets)

At the region's edge he reads human sheets for the first time. A sample party (levels and classes are a taste call):

| Who | Level | Class | Str | Tou | Spd | End | Sen (as the sheet shows them) | Mean (engine) | EXP line | Storage |
|---|---|---|---|---|---|---|---|---|---|---|
| porter | 3 | Porter | 17.50 | 16.00 | 13.75 | 19.00 | 13.75 | 16.00 | `… of 16.00` | 5 slots |
| hunter | 9 | Hunter | 28.00 | 25.75 | 30.25 | 25.75 | 30.25 | 28.00 | `… of 100.00` | 11 |
| the heart-eater | 14 → 15 | Hunter | 38.00 | 34.50 | 41.50 | 34.50 | 41.50 | 38.00 | `219.00 of 225.00`; after her heart he reads him again: `Level: 15`, `EXP: 0.74 of 256.00` (he never sees another person's notices) | 16 |
| warrior | 17 | Warrior | 5,250 | 5,250 | 3,975 | 4,400 | 3,125 | 44.00 | `… of 32,400` | 19 |
| leader | 22 | Hunter | 5,400 | 4,850 | 5,950 | 4,850 | 5,950 | 54.00 | `… of 52,900` | 24 |

- **Her heart** to the level-14 hunter: her stored G is 1,743 (a beast-line dragon her size would be 5,810; she's a hollow, ×0.3). The heart is 0.35 of the eat share: **674** EXP. Enough to tip him from 21,900 over 22,500 into level 15, and the party is still angry at the haul. He sees the level go up after the man eats her heart.
- **His sheet beside theirs** (sample): mean 17.90. The leader is three times that, the heart-eater twice. The weakest of them, the porter, is about where he is (mean 16.00), and his Strength (`25.85` on the sheet) is well above the porter's (`17.50`) and close to the hunter's (`28.00`): one line where he's nearly there, which he can't enjoy, because every other line of the hunter's is far above his. His whole EXP, `21.44`, with nothing after it, is less than what that one hunter needed for a single level. He can't tell whether it's a lot. On a reread it's a lot: no human turns 21.44 EXP into thirteen times what they were born with.

---

## 9. What changes elsewhere when this is accepted

- **Done 2026-12-17 (engine build):** `tools/stats.py`, `tools/test_stats.py` and `tools/check_numbers.py` below now run on the engine. Still to do: the outline numbers and details further down.
- `tools/game/spec_reference.py` (the old cross-check script) predates the 2026-12-21 rebalance and still prints revision 2's numbers; the engine, its data and the two test suites are the source.
- `tools/stats.py`: counter label "Growth" → "EXP"; the `Storage:` line and skill lines on his sheet; then the revised rule from `spec_reference.py`: remove `EAT_MIN`; `goat scraps` becomes `eat mountain goat` with `portion` 0.25 and a `carcass` id; `n` counted per carcass; `day`, `kg` and the stomach; queued molts with automatic ends; `fmt_stat` and the Decimal EXP rounding; stage 5-6 `per_point` 0.0045 and 0.003375 and multipliers ×1.20 (it has 0.0035 and ×1.25 now; no arc-1 effect).
- `tools/test_stats.py`: the grinding test becomes 1,000 lizards with the stomach cap (12 EXP); the "eating anything moves the counter" check goes (it's no longer true: a worn-out food gives 0).
- `tools/check_numbers.py`: compare with `fmt_stat` strings, never `format(.2f)`; accept `--` stat lines only inside a molt window; check EXP, skill lines, 【】 notices and storage as well as the stats, and the house format strictly (`tools/sysfmt.py`).
- **Outline numbers: done** (2026-12-17, growth rework 2 and the second plan check). The outlines 0004-0010 carry the planned events; their numbers are the 2.1 table, 5.3 and section 8 above, and `PlannedBatch` asserts them. Details the numbers need, all in the outlines (proposals for the author, not canon): in 0004 he eats mostly the goat's heart and blood (a quarter of its growth in 0.214 kg; on a reread, she left him the heart); in 0009 her chewed lump is part of the heart (portion 0.16); in 0008 most of the marmot is left over (she eats it in the night); in 0010 about 0.5 kg of the hawk is left, mostly wings and feathers; in 0011 the goat-hide bite comes after the molt is done (inside the window it skids, 7.70 against 9.0; after it, 10.99); `【Climbing Lv. 2】` in 0006 and `【Bite Lv. 1】` in 0007 (the lump) are those chapters' ticks; `【Bite Lv. 2】` and `【Clinging Bite Lv. 1】` come at the two hawk latches in 0010.
- `power-system.md` already uses "EXP" in its "full game system" section; no change needed.
- **Done 2026-12-17 (house format, `bible/system-format.md`):** the engine prints sheets between two bars of 14 `━`, notices in 【】, `--` for an empty field, `???` for his race, stats with two decimals and EXP ÷ 100 with two decimals (author, 2026-12-21; before that ×100 whole numbers), commas from 1,000 (display only: `fmt_stat`, `fmt_exp`; every formula, rounding step and hardness check is unchanged). `tools/sysfmt.py` is the one definition of a system line, used by the engine, `check_numbers.py` (strict format plus values), `lint_chapter.py` (system lines exempt from prose rules, format errors fail), `export_chapter.py` (every system line on its own line, gaps inside a window kept) and `wordcount.py` (system text not counted). Stages past 12 come from the open-ended rule (3.3). The display values in this file and in outlines 0004-0010 were regenerated by `tools/game/regen_display.py`.

## 10. Taste calls in this design (recommended first)

1. **Counter label:** (a) EXP (author's word; game-like, the reader gets it instantly) (b) Growth (the in-world word; quieter).
2. **Skill notices:** (a) a plain bracketed line, the same as the sheet line (`【Climbing Lv. 1】`) (b) `[New skill: Climbing]` (more game, more fanfare) (c) no notices, only the sheet.
3. **Skills the system can't name:** (a) no name, `【??? Lv. 1】` (b) a wrong human name (his tail strike read as "Kick").
4. **His first sheet already has Climbing 1** (the climb out of the cave counted before the system showed itself): (a) yes (b) skills start only from 0004.
5. **Combo name** (Bite + Climbing): Clinging Bite (2026-12-17: the author called "Hold Fast" mid and leaves skill names to Claude). Other option: no name, like the tail.
6. **The hunting party's levels** (3 to 22) and the heart-eater levelling up on her heart: as in section 8, or the author's numbers.
7. **Human classes** (Hunter, Warrior, Porter as samples, picked by the system from what a person practised): keep, or the author designs the class list.
8. **The first notice** (LitRPG reader): (a) one line, `【EXP +0.07】`, in chapter 3 right after he eats the egg, which he takes for a hallucination; the full sheet still waits for 0004 (b) nothing before 0004 (as written). Recommended (a): readers from the LitRPG tag want a number by chapter 3. It changes the finished chapter 3 (not published), so it's the author's call.
9. **The molt reveal:** (a) the system shows only the new sheet; the old numbers are in his head (he remembers 4.36 and reads 7.05) (b) the system prints `Strength: 4.36 → 7.05`. Recommended (a): the system never compares and never cheers him on; the reader still gets the before and after.
10. **A human level-10 sheet before ch 30** (LitRPG reader: a yardstick for his climb): needs people on the page before the arc-end, which `plot/arcs/arc-01.md` doesn't have. A plot call for the author; nothing in the maths needs it.
11. **She leaves him the heart** (0004 and 0009, from 2.3): (a) yes, quietly (b) his 150 comes from somewhere else, and the portion changes.

---

## Review notes

Revision 2 (2026-12-17). Two reviews: a systems critic (12 problems plus four hard-rule checks) and a LitRPG reader. Fixes taken unless listed under "Rejected or changed".

**Taken (systems critic):** 1 meal minimum removed, stomach cap 0.3 × mass per day (2.1); 2 every hardness check uses the full chain, bone hardness raised to 35 **and** Clinging Bite made hold-only (4.4, 4.7); 3 crossings in a molt window are queued, molt ends automatic after the stage's molt days (3.1); 4 table 2.4 relabelled; 5 EXP-to-stats written into 2.1 (rounded EXP, the stage held before the event, a kill feeds the prey's weights); 6 per_point is ×0.75 per stage everywhere (the old "×0.6" was the outlier; stages 0-5 already followed ×0.75), stage 5-8 multipliers ×1.20, long-run table re-run; 7 Clinging Bite applies only while braced; 8 kill credit capped at one rank per skill per event and counts as one of the day's uses; 9 uses counted per in-story day, `day` required, human sheets are character data checked against the level and class rules; 10 `rolls` decide rolls and tags decide combos, passives don't count toward the 3, latch ×0.8 named as category S, attacks have tags, thorns removed (a hazard isn't an attack; hazards come later if needed); 11 scraps are `eat mountain goat` with a portion, one n per carcass, `share` renamed `party_share`; 12 Decimal rounding for EXP and display, one `fmt_stat` shared with `check_numbers.py`, G stored instead of trace. Hard rules: interaction defined as changing system state (viewing is perception); aging works only through molts (recorded in 3.2); eggs exempt from the humans-vs-beasts comparison (2.2); "end far above humans" checked against the capped human chain (3.3: with a modest bite line he passes the strongest geared human at stage 8, on bare stats by stage 11).

**Taken (LitRPG reader):** bracketed notices, one per line, at most three in a row, a reaction beat after each (2.5); a visible tick every chapter and the full sheet only every 2-3 chapters plus molts (2.5); faster early ranks, `5 × (r² − r + 2)`: rank 2 at 20, rank 3 at 40 (4.1), which also puts `【Climbing Lv. 2】` in 0006; body signals that escalate over two chapters, with proximity bands in `next` for planners (3.2); before-and-after callbacks written as the same object and motion (4.7); hidden values never printed (2.5). The first combo now forms at the hawk kill, the fight he'd lose anywhere else (8).

**Rejected or changed, and why:**
- **Portion = kg eaten ÷ the creature's mass** (critic, fix 1). Rejected: with the stomach cap, a 2.5 kg hatchling could take only 0.75 kg of a 60 kg goat, about 1% of it, so the 0004 jump would fall from 150 to about 8 and "growth is the main pleasure" would break in the first sheet. It's also not how this world prices growth: the dragon-parts economy already says growth sits in hearts, blood and bone. Kept instead: portion by parts (2.3), which keeps 150 inside the stomach cap if he eats mostly the heart, and still uses kg and the cap.
- **"Braced ×1.10" as a category-E modifier** (critic, fix 10). Rejected: the calibration's ×1.10 was Climbing 1's K bonus on hold, not a situation. Bracing is now the condition that lets Climbing and Clinging Bite apply (4.6), so adding it to E would count it twice.
- **Rank 2 at 25, or 5 × r² up to rank 3** (LitRPG reader). Changed to one smooth curve, `5 × (r² − r + 2)` (10, 20, 40, 70, ...): the same speed early without a cliff where two formulas meet, and rank 10 at 460.
- **The first notice in chapter 3, a human level-10 sheet before ch 30, and the `3.81 → 5.33` delta line** (LitRPG reader): not maths. Chapter 3 is finished, people on the page early is a plot change, and a delta line would make the system compare for him. All three are taste calls 8-10 for the author.
- **Not from the reviews, found while re-running the numbers:** the old reference script gave the hawk no weak point when he latched (the factor was set on him, not on her), and its "after the first molt" fight used his pre-molt stats. That's where the old "a hawk still beats him after his molt, 0.8%" came from. Fixed: the weak-point factor comes from the materials table (throat 3.0 ÷ feathers 4.0 then), and the crack fight is now 81.8%, not 67.7% (both on the older sample log; on the planned log it was 44.4%, braced 47.3%, before the 2026-12-21 rebalance; now section 5.3). A flyer in open air isn't modelled yet (5.1), so nothing here says how a hawk does in open sky. In 0004 the hide check used his after-meal Strength (2.90); he bites before he eats, so it's 1.50.
- **Engine build (2026-12-17), found while turning the spec into tests:** the reference script gave him hold ×1.2 (the stage-1 grip trait) in the "after the first molt, on a ledge" fight, but 5.1 says grip traits, Climbing and Clinging Bite apply to a hold only while braced. The engine follows 5.1: unbraced 95.8% (was 96.1%), braced 96.9% (older sample; planned: 94.0% and 95.5% before the 2026-12-21 rebalance; now section 5.3). No outline depends on the difference. Also made explicit: the one-rank cap applies to kill credit (as 4.1 says), not to plain practice, which is what puts `【Climbing Lv. 2】` in 0006; a level-0 person in `people.json` may name the class the system will give them at level 1 (shown blank until then).
- **Adversarial test (2026-12-17), `tools/game/test_adversarial.py`:** 57 hand-computed checks written from this file alone (combo stacking and ties, every cap and clamp, Decimal rounding at display only, repeat penalties including the P = M boundary, `rel` clamps, one-crossing and three-crossing meals with queued molt windows and the stomach by the stage held at the start of the day, rank curve, daily use cap, kill credit capped at one rank, combo formation, human levels and class grants, storage slots and kg, his carry and drag limits, the 0003 expected-damage row by hand, the sim's determinism, 23 kinds of invalid log). The engine matched the spec on every rule. Found and fixed: (1) code: an `expect` on a skill key that doesn't exist (a combo not in `combos.json`, a typo) passed silently as rank 0; it's now rejected. (2) code: `"day": true` passed the day check (Python counts a bool as an int); now rejected. (3) spec: table 2.4's level-0 "1,000" holds the level fixed across the kill and the eat; by the rule (M read just before each event) the kill levels a level-0 person up first and the pair is 900. The table is now labelled as a yardstick; no story number depends on it. (4) spec: the 1,000-lizard grind takes 143 days at seven a day, not 144 (the 12 EXP and mean 2.85 are right).
