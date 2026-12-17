# system-math

**PROVISIONAL: the full game design (Claude's call, 2026-12-17, after the author's "full-on game system with exp and inventories, saved using code... very factually correct when skills are combined... multipliers"). Every part is a taste call for the author.**

Binding rules this design serves (`power-system.md`): growth is the main pleasure; he can't interact with the system (no menu, no picks, no shop); true dragons start weak and end far above humans; the system reads him badly. Secrets it encodes without saying them: `secrets.md` #1, #2, #4, #9.

**Where the numbers come from.** Every number in this file was printed by code, never worked out by hand:
- his EXP and stats: `tools/stats.py` (the core is unchanged from the last version; only the counter's label changes, see 2.5), curve from `python3 tools/test_stats.py`;
- everything else (worked examples, fight odds, human tables, carry limits): `python3 tools/game/spec_reference.py`, a small reference script written with this spec. The engine in `tools/game/` (built from this spec) must reproduce every number here, and its tests replace the reference script.

---

## 1. Stats

Five stats, kept as they are. Plain words, two decimals on every sheet, human or not.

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

**His stats** rise only from what he eats and kills (section 2) and from his molts (section 3). No level, no class. He starts as a freshly hatched true dragon: Strength 1.5, Toughness 2, Speed 3, Endurance 1.5, Senses 6.

---

## 2. EXP

### 2.1 Where it comes from

EXP is growth taken from what you kill or eat (`power-system.md`). One rule for everyone, humans and him.

For one **eat** or **kill** of a thing with power `P` and growth `G`, by someone whose own power is `M` (the mean of their five stats, read just before the event):

```
EXP = round_half_up( G × share × portion × rel × rep )
  share   = 0.4 for killing it, 0.6 for eating it   (eating your own kill: two events, both count)
  portion = 1 by default; the part eaten (dragon parts, see 2.3) or the part of a kill (a party splits a kill by damage dealt)
  rel     = P / M, clamped to 0.25 .. 2.5           (stronger prey gives more; the same prey gives less as you grow)
  rep     = 1 / (1 + step × n)                      n = times this action was done to this kind before (lifetime)
            step = 0.5 if P < M (weak prey wears out fast), 0.2 if P >= M (strong food wears out slowly)
```
- An **eat** always gives at least 1 (the counter moves on every meal). A **kill** can give 0.
- Eggs, carrion and scraps can only be eaten.
- "Kind" is the data key: `hawk`, `goat scraps`. Humans are keyed by class and level band (`human/hunter/10-14`), so a bandit doesn't wear out "humans" as one food.
- EXP is a whole number by definition: rounding happens once, here. Everything else in the engine is a float until display (section 7.3).

**Worked example (the real log for 0003-0010, from `tools/stats.py`):**

| Ch | Event | M before | rel | rep | EXP | Total |
|---|---|---|---|---|---|---|
| 0003 | eat hawk egg (G 30, P 0.5) | 2.80 | 0.25 (clamped) | 1 | 30×0.6×0.25 = 4.5 → **5** | 5 |
| 0004 | eat goat scraps (G 100, P 25) | 2.82 | 2.5 (clamped) | 1 | **150** | 155 |
| 0005 | kill beetle (G 4, P 0.2) | 3.42 | 0.25 | 1 | 0.4 → **0** | 155 |
| 0005 | eat beetle | 3.42 | 0.25 | 1 | 0.6 → **1** (meal minimum) | 156 |
| 0008 | eat marmot (G 40, P 2) | 3.424 | 0.584 | 1 | **14** | 170 |
| 0009 | eat goat scraps, 2nd time | 3.48 | 2.5 | 1/1.2 | **125** | 295 |
| 0010 | eat hawk egg, 2nd time | 3.98 | 0.25 | 1/1.5 | **3** | 298 |
| 0010 | kill hawk (G 70, P 6) | 3.992 | 1.503 | 1 | **42** → first molt | 340 |
| 0010 | eat hawk | 4.914 (after the molt) | 1.221 | 1 | **51** | 391 |

### 2.2 What a thing is worth (the hidden rule)

`G = trace × P`. The trace is how much growth a kind of thing carries per point of power. **Only the engine knows these**; nobody in the story can see a creature's trace, only what their own counter did.

| Kind | Trace (G per power) | Example |
|---|---|---|
| beasts | 7-20, set per species | lizard 10, hawk 11.7, mountain goat 16, beetle 20 |
| eggs | set per species (a whole animal's growth to come) | hawk egg 60 |
| **humans** | **30** | an untrained adult: P 10, G 300 |
| **beast-line dragons** | **83** | P 60, G 5,000 |
| hollows (fallen humans) | 83 × 0.2-0.5 by family line | the foster mother: 83 × 0.3 |
| true dragon | not in the data | nobody alive has eaten one |

This is `secrets.md` #1 in numbers: humans give about twice what a beast of the same power gives, and dragons the most, because humans are thinned dragons and beast-line dragons are thinned less. The world's wrong explanation (souls, "a reasoning mind is worth more") is story, not engine. Hollows give 30% because a hollow's family line kept less (#9), and on a reread every "bad-luck" dragon was a person.

### 2.3 Dragon parts

A carcass's eat share (0.6 × G) is split into parts: **heart 0.35, bone and marrow 0.25, blood 0.20, meat 0.20**. Parts are items (section 6) that carry their G and P with them, so they can be sold, smuggled and eaten later; `rel` and `rep` use the eater's M on the day they eat it. This is why a whole economy runs on dragon parts.

### 2.4 Levels (humans only)

EXP fills toward `to_next(L) = 100 × (L + 1)²`, then the level goes up and the leftover carries over (several levels in one meal is possible). Human sheets show `EXP: 9,212 of 22,500`.

How it plays out (first time, kill plus eat, from the reference script):

| Human level | Mountain goat | Kill of a level-5 bandit | Solo kill of a beast-line dragon |
|---|---|---|---|
| 0 | 1,000 | 480 | 5,000 |
| 5 | 500 | 240 | 5,000 |
| 10 | 333 | 160 | 4,000 |
| 20 | 200 | 96 | 2,400 |

Beasts stop being enough by level 10-20 (they're weaker, and the same kind wears out for life), which is why everyone strong is a dragon hunter, a dragon-part buyer or a killer of people.

### 2.5 His sheet

The counter's label changes from "Growth" to **EXP** (author's word, twice). The numbers in the outlines don't change, only the label. The idea behind "Growth" stays: on a human sheet EXP fills toward a level (`of 22,500`); on his there's nothing after the number, so it only climbs and never resets.

```
Name:
Race: Unreadable
Class:
Level:
EXP: 155
Storage:

Strength: 2.70
Toughness: 2.94
Speed: 3.00
Endurance: 2.46
Senses: 6.00

Climbing: 1
```

- **Name, Class, Level, Storage** blank; **Race: Unreadable** (T01). Whole-number EXP with commas from 1,000.
- **Skills** go below the stats, one per line, `Name: rank`, in the order he got them (section 4). A skill the system can't name shows as `: 1` (section 4.1).
- **Notices.** Plain lines that appear by themselves, for a moment, and go. Only three kinds: `EXP +150` after an eat or kill that gave at least 1 (nothing for 0: the beetle kill in 0005 is silence); a skill line when it's noticed or ranks up (`Climbing: 2`); nothing at a molt (the stat lines just go blank, 3.2). Humans also get `Level 15`. He can't call up anything but his own sheet; others' notices are invisible to him.
- He can read another person's sheet by looking at them and concentrating (`power-system.md`). Never a creature's: beasts and dragons have no sheet.

---

## 3. Evolution stages (his molts)

When his EXP total reaches a threshold, he molts. The thresholds are **only in the engine**: his sheet has no target, so neither he nor the reader knows how close the next one is. His body tells them (itching, skin too tight).

### 3.1 What a molt does in the engine

- Every stat is multiplied by the stage's multipliers (about ×1.18-1.19 on average, weighted toward what changes).
- From then on each EXP point is worth less (`per point`): a bigger body needs more food.
- New **body traits** switch on. Traits are multipliers in category B (section 4.6). Each trait has a line (bite, grip, armour, fall, ...); a later stage's value **replaces** the earlier value in the same line, it doesn't stack with it.
- One big meal can cross two thresholds: both molts apply in order in the same event.

### 3.2 What the sheet does

From the event that crosses the threshold until the drafter logs `molt_done`, the five stat lines show **blank**, like his name (the system can't read a body that's changing). EXP still shows. At `molt_done` they come back, all higher at once. In fights inside that window he is soft: state ×0.7 on Armour and Power (section 5). The engine refuses a second crossing before the first `molt_done`. `check_numbers.py` accepts blank stat lines only between a crossing and its `molt_done`.

### 3.3 The stages

Stat multipliers (Str / Tou / Spd / End / Sen) are in `tools/stats.py` STAGES. Mass is his weight, for carry limits.

| Stage | At EXP | Per point | Multipliers | Body | New traits (category B) and what they let him do | Arc 1 (sample) |
|---|---|---|---|---|---|---|
| 0 hatchling | 0 | 0.020 | | cat-sized, 2.5 kg, grey baby scales, wings open halfway, milk teeth | bite 1.0 | ch 1 |
| **1 first molt** | **320** | 0.015 | 1.30 / 1.25 / 1.15 / 1.15 / 1.10 | a third longer, 5 kg; baby scales flake off like sunburnt skin, new ones thicker and still colourless; milk teeth out, a sharper set in; the torn claw sheds and a new one grows (the molt replaces, it doesn't heal cuts) | **bite ×1.3**, **grip ×1.2** (every claw works). Bites through goat hide (section 4.7) | **0010**, the hawk kill; finishes in 0011 |
| 2 second molt | 720 | 0.011 | 1.15 / 1.30 / 1.15 / 1.15 / 1.20 | fox-sized, 9 kg; scales harden; first sheen of colour in sunlight (which colour: author) | **armour ×1.25** against teeth, talons, thorns; **tracking**: follows a trail up to a day old | ch ~19 |
| 3 third molt | 1,500 | 0.008 | 1.15 / 1.15 / 1.30 / 1.20 / 1.10 | dog-sized, 22 kg; wings open fully, wider than he is long; still can't lift off | **fall damage ×0.5**, safe drop height ×2 (wings brake); **sprint ×1.1** on movement rolls (not dodge) | ch ~39 |
| 4 fourth molt | 2,600 | 0.006 | 1.20 / 1.20 / 1.15 / 1.20 / 1.15 | wolf-sized, 45 kg; jaw and neck thicken | **bite ×1.6** (replaces 1.3): cracks a goat's leg bone for the marrow, like the bones in 0004; **grip ×1.4** (replaces 1.2): strong enough to cling to her back for days (the crossing, 4.7) | ch ~55, his first own mountain goat |
| 5 (sketch) | 6,000 | ×0.6 per stage | ×1.20 each stat | first flight | | arc 2-3 |
| 6 (sketch) | 15,000 | | ×1.20 | breath | | arc 3+ |
| 7+ (sketch) | ×~2.2 per stage | | ×1.20 | no last stage | | |

**No ceiling (`secrets.md` #4, `power-system.md`).** Human levels give a fixed +2 mean per level while the EXP per level grows with the square of the level, and the `rel` clamp starves strong humans of easy food: humans flatten out. His molts multiply everything he already has, and stage traits sit in the one multiplier category with no cap. Long-run sketch (stages 5-12 at ×1.20, per point ×0.6 per stage; **not tuned**, only to show the shape):

| Stage | At EXP | His mean | A human with the same lifetime EXP |
|---|---|---|---|
| 5 | 6,000 | ~31 | level 5, mean 20 |
| 7 | 35,000 | ~72 | level 9, mean 28 |
| 9 | 180,000 | ~153 | level 17, mean 44 |
| 12 | 2,000,000 | ~370 | level 38, mean 86; the strongest humans (level 80) read 170 |

Equal EXP is not equal food: strong beings get less per meal (`rel`), so this table flatters him early. The real pacing is tuned arc by arc. The promise it must keep: weaker than everyone for a long time, then past the strongest humans, with no end.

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
- At most **3 counted uses per skill per chapter** (no grinding inside a scene).
- **Kill credit:** every skill named on a kill event also gets 0.25 × that kill's EXP as practice. This is how EXP raises skills.
- **Rank r needs 10 × r² practice in total:** rank 1 at 10, 2 at 40, 3 at 90, 4 at 160, 5 at 250, 10 at 1,000. Rank 10 is the top.
- A skill is **noticed** when it reaches rank 1: the line appears (a notice), and it's on his sheet from then on. Practice from before the sheet first appeared counts too (the system was always recording, like the 5 EXP from the egg), so the first sheet can already carry a skill.

**Naming.** The system names a skill from the human skill list: the closest human action. Climbing is Climbing; a bite is Bite. **If no human action fits at all** (a tail strike, bracing with half-open wings, later his breath), the name is blank: `: 1`. Same clue as the blank name (T01), never pointed at. He reads it as more glitch.

**Humans** get skills two ways: (1) their **class grants** skills at levels 1, 3, 5, 10, 15, 20, 25 and every 5 after, each at rank 1, and every level-up adds 10 practice to every class skill; (2) by doing, exactly like him. He gets skills only the second way. The system picks a human's class at level 1 from what they practised most; nobody chooses. No picks for anyone.

### 4.2 Tags

Every skill has tags. Tags decide which rolls a skill affects and which skills can combine.

`strike` (an attack), `hold` (keeping a grip on a foe), `grip` (holding on to terrain), `movement`, `natural` (body weapon), `tail`, `wing`, `weapon:spear` (etc.), `senses`, `carry`, `passive` (always on for its roll).

### 4.3 What a rank does

Each skill adds a fixed bonus per rank to the rolls it affects, in **category K** (additive with other skills, section 4.6). Arc-1 skills and a few human class skills:

| Skill | Tags | Rolls | Per rank | Who |
|---|---|---|---|---|
| Climbing | movement, grip | climb speed, grip, hold (while braced) | +10% | him (sample: noticed in 0003) |
| Bite | strike, natural, hold | bite Power | +10% | him (sample: noticed at the hawk kill, 0010) |
| `: 1` (tail strike) | strike, natural, tail | tail Power | +10% | him, later in arc 1 |
| Swimming | movement | swim speed, Stamina cost −5%/rank | +8% | him, if the fish chapters happen |
| Tracking | senses | following a trail | +10% | Hunter class (level 1); him by doing, after stage 2 |
| Spear | strike, weapon:spear | spear Power, spear hit chance | +10% / +5% | Hunter (level 1) |
| Lunge | strike, movement | attack Power when closing distance | +8% | Hunter (level 3) |
| Snare | grip, senses | trap holds | +12% | Hunter (level 5) |
| Endure | passive | HP | +5% | Warrior, Porter |
| Haul | carry, passive | carry and drag limits | +10% | Porter |

### 4.4 Combinations

Two skills **combine** into a new skill (a combo) when all four are true:
1. The pair is listed in `combos.json`. Only pairs whose tags link can be listed: `strike + grip`, `hold + grip`, `strike + movement`, `weapon + movement`, `senses + strike`, `tail + strike`. The engine never invents a combo; the author names each one.
2. Both skills are at rank 1 or more.
3. Both are named on the same event (one action).
4. The combo's own practice reaches 10. It earns practice only from events naming both skills, at the same rates (hard 1, limit 3, half on a fail, kill credit 0.25 × EXP, 3 counted uses per chapter).

Then it's noticed like a skill (`Hold Fast: 1`, its own line), ranks up the same way (10 × r²), and its rank can never be more than the lower of its two skills' ranks plus one. A combo is not a component: combos never combine further.

**Arc-1 combo (proposed name, author decides):** **Hold Fast** = Bite + Climbing (strike/hold + grip): latch on with the jaws while all four feet are braced. +15% per rank to bite Power **and** to hold strength while braced (category C). The name is a human one (climbers and wrestlers have it); if the author prefers, it can be blank like the tail.

Human example: **Running Thrust** = Spear + Lunge, +15% per rank to spear Power on the charge.

### 4.5 Which bonuses apply to one action

An action (an event, or one roll in a fight) names up to **3 skills**.
- Every named skill whose tags fit the roll adds its K bonus.
- **At most one combo applies per action:** the highest-ranked combo whose two skills are both named (ties: the order in `combos.json`). Two combos never stack, even with three skills named. That closes "name three skills, get three combos".
- Skills not named don't apply, except `passive` skills, which always apply to their roll.

### 4.6 Multiplier categories, stacking and order of operations

```
value = base × K × C × B × I × E × S
  base = the stat (or Strength × W for an attack's Power)
  K  skills       1 + sum of skill bonuses          (additive inside)   cap ×3.0
  C  combo        1 + the one combo's bonus          (additive inside)   cap ×2.0
  B  body         product of his stage traits        (multiplicative)    no cap   (humans: 1)
  I  items        1 + sum of item bonuses            (additive inside)   cap ×2.5 (he has none)
  E  situation    product of terrain, position, cover(multiplicative)    clamped to ×0.25 .. ×2.0
  S  state        exhausted ×0.5, molting ×0.7 on Armour and Power, latched ×0.5 on dodge (multiplicative) no cap
```
- **Additive inside a category, multiplicative across categories.**
- Each category is capped or clamped **on its own, before** the categories are multiplied. Because the categories multiply, the order only matters for the caps, and the caps are per category, so the result is fully defined.
- Rounding only at display (section 7.3).
- The one uncapped channel is B, his body: that's the no-ceiling rule in the maths. Humans' big channel (I, gear) is capped.

**Worked examples** (from `spec_reference.py`):

- **A. His bite after the first molt**, Bite 1, Hold Fast 1 (hypothetical ranks): base 5.33 (Strength after 0010) × W 1.0 → K 1.10 (Bite +0.10) → C 1.15 (Hold Fast +0.15) → B 1.30 (stage-1 teeth) → I 1 → E 1 → S 1 = **8.7652**.
- **A'. His hold strength braced in a crack**, Climbing 2, Hold Fast 1: base 5.33 → K 1.20 → C 1.15 → B 1.20 (stage-1 grip) = **8.8265**.
- **B. A level-14 Hunter's spear thrust** downhill: Spear 4, Lunge 3, Running Thrust 2, hunting spear (W 2.0), barbed head (+0.2 item), downhill (×1.1): base 38.00 × 2.0 = 76 → K 1.64 (0.40 + 0.24) → C 1.30 → B 1 → I 1.20 → E 1.10 = **213.8822**.
- **C. Caps:** base 10 with skill bonuses summing to +2.6 → K capped at 3.00; situation 0.5 × 0.4 = 0.20 → clamped to 0.25: 10 × 3.00 × 0.25 = **7.5000**.
- **D. Exhausted:** base 10, K +0.3, S ×0.5 = **6.5000**.

### 4.7 Getting through things (materials)

A bite or strike gets through a material when its Power (full chain above) **≥ the material's hardness**. Hardness lives in the data. This is the check behind his before-and-after moments:

| Material | Hardness | When it's tested |
|---|---|---|
| marmot skin | 2.5 | 0008: Strength 2.81 → goes through, slowly |
| hawk egg shell | 3.0 | 0003: 1.50, skids; 0010: 3.81, goes through |
| hawk throat (thin feathers) | 3.0 | 0010: 3.81, teeth go in |
| hawk body feathers | 4.0 | 0003: 1.50 and 0010: 3.81, both skid (so he goes for the throat) |
| goat hide | 5.5 | 0004: 2.70 and 0009: 3.81, skid; 0011: 5.33 × 1.3 (new teeth) = 6.93, through |
| goat leg bone | 25 | stage 3 (~13.6 × 1.3) no; stage 4 (~22 × 1.6) yes, marrow like the 0004 bones |
| cling to her back for days (grip) | 30 | stage 4: ~22 × grip 1.4 (+ Climbing) passes; stage 3 doesn't. The crossing needs the fourth molt |

---

## 5. Combat resolution

The sim never decides what happens in the story. It tells planners whether a fight they want is believable with the numbers on the sheet, and which situation (where, how, with what) makes it believable.

### 5.1 One exchange

Both sides act at once; damage lands at the end of the exchange.
- **Accuracy** = (0.6 × Speed + 0.4 × Senses) × chain. **Dodge** = (0.7 × Speed + 0.3 × Senses) × chain.
- **Hit chance** = Accuracy / (Accuracy + Dodge), clamped 5%-95%.
- **Damage on a hit** = Power² / (Power + Armour), Armour = Toughness × chain. (Weak attacks against thick hide do almost nothing; nothing is ever exactly zero.)
- **HP** = 5 × Toughness + 5 × Endurance. **Stamina** = 10 × Endurance; an attack or a hold costs 1, struggling in a hold 1.5. At 0 Stamina: exhausted (S ×0.5 on Accuracy, Dodge and Power).
- **Holds.** An attack with the `hold` tag (his bite) that hits can latch. While latched: his attack hits every exchange at Power ×0.8 against the target's weak point (Armour × the creature's weak-point factor, 0.5 for a throat); his own dodge is ×0.5. Each exchange the target tries to break free: chance = 0.5 × Break / (Break + Hold), Break = (Strength + Speed) / 2 × chain, Hold = Strength × chain (Climbing, Hold Fast and grip traits apply when braced).
- **Fleeing.** A creature with a flee point (a marmot at 30% HP) runs when it drops below it and isn't held. A flight is not a kill.
- Both dead in one exchange counts as a loss. 300 exchanges without an end is a stall.

### 5.2 The deterministic check

Expected damage per exchange = hit chance × damage on a hit, both ways; exchanges to win = HP ÷ that. No holds, no fatigue, no fleeing: a quick read only.

### 5.3 The Monte Carlo sim

The same exchange loop with dice: 10,000 fights, Python's `random.Random(seed)`, default seed 1. Reports win, loss, flee and stall rates and the median exchanges of a win.

**How to read the win chance:**

| Win chance | Reads as |
|---|---|
| 70%+ | he should win; make the cost the story |
| 35-70% | a real fight; good for set pieces |
| 10-35% | an underdog win needs a reason on the page (a place, a trick, luck the reader sees) |
| under 10% | not believable; change the situation or the fight |

**Calibration** (10,000 runs, seed 1; creature stat blocks in section 7; "crack" = the hawk's wings jammed: her Accuracy ×0.6, Dodge ×0.4, Power ×0.7 (can't rake from above), Break ×0.5):

| Fight | Expected: he deals / he takes per exchange | Win | Loss | Flee |
|---|---|---|---|---|
| 0003, open lip, vs the hawk | 0.154 / 2.366 | 0.0% | 100% | |
| 0010 before the molt (after the egg), open lip, vs the hawk | 0.661 / 1.892 | 0.0% | 100% | |
| **0010 before the molt, inside the crack** | 1.128 / 0.930 | **67.7%** | 32.3% | |
| same, braced (hold ×1.10) | 1.128 / 0.930 | 68.1% | 31.9% | |
| after the first molt, open, vs a hawk | 0.957 / 1.901 | 0.8% | 99.2% | |
| 0008 stats vs a live marmot | 1.080 / 0.121 | 34.4% | 0% | 65.6% |
| 0004 stats vs a mountain goat | 0.041 / 40.862 | 0% | 100% | |
| the foster mother vs a mountain goat | 114.4 / 5.0 | 89.9% | 0% | 10.1% |

What this says for the outlines: the hawk fight in 0010 is only possible because of where he fights (the plan he learned by losing in 0003), and even then about one time in three he dies. In the open, even after his first molt, a hawk still beats him: Speed 10 against his 4 is the whole story. A live marmot gets away two times in three (which is why her dead one at the cave mouth is such good bait). For the replanner: the crack and the hold are the levers; the exact mods are situation data and can be tuned against this table, never the core formula.

---

## 6. Items and inventory

### 6.1 Human system storage

- Unlocks at level 1: **2 + level slots** and **5 kg × level** total. One kind of item per slot. Things in storage weigh nothing on the body. The sheet shows `Storage: 9 of 16` (slots used of slots).
- Opening it is an act of will (an interaction), so it's a human perk only.

### 6.2 His storage

`Storage:` is blank on his sheet, always. He can't open it, and there's nothing to open: he has no level for it to grow from. He'll read it as one more broken field (and later, maybe, a gamer's grief about having no inventory). On a reread: the system never gave a dragon body a pocket; a dragon's hoard is physical.

### 6.3 His hoard (physical)

Code tracks every item he takes, carries, stashes or loses (`gain_item`, `lose_item`, `move_item`). Each item has an owner and a place: `carried:jaws`, later `carried:back` (from stage 4), or `stash:<place>`. The pendant is **hers**: an item with owner `foster mother`, never in his hoard.

**Carry limits from Strength:**
- Sustained carry = 2.5 kg × Strength (untrained adult: 25 kg). Drag or static hold = 3 × carry (adult: 75 kg).
- Before stage 4 he has only his jaws: carry × 0.4.
- Over the carry limit: Speed ×0.5 on movement and Stamina cost ×2. Over the drag limit: he can't move it.

| After | Strength | Jaws carry | Drag / hold |
|---|---|---|---|
| 0003 | 1.50 | 1.50 kg | 4.50 kg |
| 0004 | 2.70 | 2.70 kg | 8.10 kg |
| 0008 | 2.81 | 2.81 kg | 8.44 kg |

So the 4 kg marmot in 0007 is more than he can carry and less than he can hold: he can grab it and drag it for the tunnel, and hang on to it all the way down from her teeth, but he can't run with it. That's what the outline already has.

### 6.4 Items (data)

`items.json`: id, name, kg, tags, and for gear W (weapons) or an I bonus (armour, barbed heads, charms). Dragon parts are items carrying their own G and P (2.3). He uses no gear; his hoard is things, not bonuses.

---

## 7. Data layout, event log, determinism

### 7.1 Data files (`tools/game/data/`)

| File | One entry has |
|---|---|
| `creatures.json` | key; five stats (power = their mean); trace (or G); feeds (stat weights summing to 1); attacks [{name, W, tags, hold}]; weak-point factor; flee point; mass kg; eat_only; hollow factor; materials (hide, shell, bone hardness) |
| `skills.json` | key; display name (blank for no human match); tags; rolls; bonus per rank; classes that grant it and at which level |
| `combos.json` | key; the two skill keys; display name; rolls; bonus per rank (category C) |
| `stages.json` | n; at (EXP); per point; stat multipliers; traits [{line, roll, value}]; mass; body text |
| `classes.json` | name; stat weights (sum 1); granted skills by level |
| `items.json` | key; name; kg; tags; W or I bonus; for parts: G, P, source creature |
| `rules.json` | every constant in this file (shares, clamps, steps, caps, practice rates, curves, carry factors), so nothing is hard-coded twice |

Arc-1 creature stat blocks (Str / Tou / Spd / End / Sen): hawk 4 / 3 / 10 / 5 / 8 (talons W 1.2); marmot 2 / 2 / 2.5 / 2 / 1.5 (W 0.6, flees at 30%); mountain goat 35 / 30 / 20 / 25 / 15 (horns W 1.5); the foster mother 90 / 85 / 55 / 70 / 50 (power 70, bite W 2.0, hollow ×0.3). Her numbers are a taste call.

### 7.2 The event log (`state/arc-NN.json`)

A list in chapter order. Every event has `chapter`; `day` (in-story day) is optional for now.

```
{"chapter": "0001", "event": "hatch"}
{"chapter": "0003", "event": "use_skill", "skill": "climbing", "strain": "hard", "result": "success", "count": 3}
{"chapter": "0003", "event": "eat", "thing": "hawk egg"}
{"chapter": "0007", "event": "gain_item", "item": "marmot carcass", "where": "carried:jaws"}
{"chapter": "0008", "event": "lose_item", "item": "marmot carcass", "why": "eaten"}
{"chapter": "0008", "event": "eat", "thing": "marmot"}
{"chapter": "0010", "event": "kill", "thing": "hawk", "with": ["bite", "climbing"], "strain": "limit", "share": 1.0}
{"chapter": "0011", "event": "molt_done"}
{"chapter": "0011", "event": "expect", "what": "stage", "value": 1}
```
Events: `hatch`, `eat` (thing, portion, with, strain), `kill` (thing, share, with, strain), `use_skill` (skill, strain, result, count), `gain_item`, `lose_item`, `move_item` (item, from, to), `molt_done`, `expect` (an assertion: stage, skill rank or EXP; validation fails if it's wrong).
- **Stage changes, skill notices, rank-ups and combos are never typed in by hand.** The engine computes them while replaying and lists them, with the chapter and the event that caused them, in its `log` output. `expect` lets a drafter pin what the chapter shows.
- A fight is logged as its outcome (`kill`, plus `use_skill` for what he did). A long fight can be split into several events in order, so a skill noticed in the first half applies in the second.

### 7.3 Determinism

- Replay is the only source of state: same log and same data → the same sheet, byte for byte.
- Events apply in file order. Within one event: EXP from the stats before it; stat gains; molts in order; then skill practice; then notices.
- Floats inside, unrounded. **Rounding only at display:** stats with Python's `format(x, ".2f")` (what `stats.py` does now), EXP with commas. The one exception is EXP itself, which is whole by rule (2.1, `round_half_up`, once per event).
- The sim uses `random.Random(seed)`, default seed 1, default 10,000 runs; a given seed and setup always print the same odds.
- `validate` rejects: unknown keys, events out of chapter order, events before `hatch`, killing an eat-only thing, a second molt before `molt_done`, a skill over 3 counted uses in a chapter (the extra uses count 0, with a warning), a combo not in `combos.json`, an item lost that he doesn't have, and failed `expect`s.

---

## 8. Arc-1 trajectory

His EXP and stats from `test_stats.py`'s sample arc-1 diet (her portions in the Her stretch, his own hunting in her absences, a mid-arc beast set piece, his first own mountain goat near the end). **Ch 4-10 are the planned events; the rest is a sample, not canon.** "×adult" is his mean against the untrained adult's 10.

| After ch | EXP | Stage | Str | Tou | Spd | End | Sen | Mean | ×adult | Skills (ch 1-10 computed; later a sketch) |
|---|---|---|---|---|---|---|---|---|---|---|
| 0003 | 5 | 0 | 1.5 | 2.0 | 3.0 | 1.6 | 6.0 | 2.82 | 0.28 | Climbing 1 |
| 0004 | 155 | 0 | 2.7 | 2.9 | 3.0 | 2.5 | 6.0 | 3.42 | 0.34 | Climbing 1 |
| 0009 | 295 | 0 | 3.8 | 3.7 | 3.0 | 3.3 | 6.1 | 3.98 | 0.40 | Climbing 1 |
| 0010 | 391 | **1** | 5.3 | 4.7 | 4.1 | 3.9 | 7.3 | 5.07 | 0.51 | Climbing 1, Bite 1 |
| 0015 | 616 | 1 | 6.7 | 5.6 | 4.2 | 4.9 | 7.4 | 5.74 | 0.57 | + tail strike `: 1` |
| 0020 | 785 | **2** | 8.8 | 8.2 | 4.8 | 6.6 | 8.9 | 7.45 | 0.75 | Climbing 2, Bite 2, Hold Fast 1 |
| 0030 | 1,197 | 2 | 10.4 | 9.2 | 6.0 | 6.9 | 9.3 | 8.35 | 0.84 | Tracking 1 |
| 0040 | 1,560 | **3** | 13.6 | 11.7 | 8.9 | 8.7 | 10.5 | 10.70 | 1.07 | Bite 3, Hold Fast 2 |
| 0050 | 1,999 | 3 | 15.0 | 12.7 | 9.8 | 9.0 | 10.5 | 11.40 | 1.14 | Climbing 3 |
| 0060 | 3,046 | **4** | 22.0 | 18.2 | 11.8 | 13.2 | 12.1 | 15.45 | 1.55 | |

- Molts in the sample: ch 10, 19, 39, 55 (about every 10 chapters early, slower later).
- His Strength passes an untrained adult's 10 around ch 30, and his mean around ch 40. Only the reader can know that, and only once human sheets appear.
- 100 lizards killed and eaten: EXP 105, mean 3.22, no molt. Grinding goes nowhere; one goat portion is worth 150.

**Ch 1-10 skill sample** (computed; the replanner sets the real uses): climbing out of the cave and down (0002, limit ×3: 9) and the ledges (0003, hard ×3: 3) notice **Climbing 1 in 0003**, before the system has shown itself, so his very first sheet in 0004 already carries the climb out of the place he was born. Failed bites (0003 hawk, 0004 and 0009 goat hide), the marmot (0008), the egg and the throat hold (0010) plus the hawk's kill credit (0.25 × 42) notice **Bite 1 at the hawk kill**. With these sample uses Hold Fast isn't formed by 0010 (Bite reaches rank 1 only at the kill); a combo in that fight needs more bite practice before it.

### The arc-end sting (the hunters' sheets)

At the region's edge he reads human sheets for the first time. A sample party (levels and classes are a taste call):

| Who | Level | Class | Str | Tou | Spd | End | Sen | Mean | EXP line | Storage |
|---|---|---|---|---|---|---|---|---|---|---|
| porter | 3 | Porter | 17.50 | 16.00 | 13.75 | 19.00 | 13.75 | 16.00 | `… of 1,600` | 5 slots |
| hunter | 9 | Hunter | 28.00 | 25.75 | 30.25 | 25.75 | 30.25 | 28.00 | `… of 10,000` | 11 |
| the heart-eater | 14 → 15 | Hunter | 38.00 | 34.50 | 41.50 | 34.50 | 41.50 | 38.00 | `21,900 of 22,500`, then `Level 15`, `74 of 25,600` | 16 |
| warrior | 17 | Warrior | 52.50 | 52.50 | 39.75 | 44.00 | 31.25 | 44.00 | `… of 32,400` | 19 |
| leader | 22 | Hunter | 54.00 | 48.50 | 59.50 | 48.50 | 59.50 | 54.00 | `… of 52,900` | 24 |

- **Her heart** to the level-14 hunter: a beast-line dragon her size would give 2,248; she's a hollow (×0.3), so it gives **674**. Enough to tip him from 21,900 over 22,500 into level 15, and the party is still angry at the haul. He sees the level go up after the man eats her heart.
- **His sheet beside theirs:** mean 15.45. The leader is three and a half times that. The weakest of them, the porter, is about where he is, and his Strength (22.0) is actually higher than the porter's (17.5): one line where he's ahead, which he can't enjoy. His whole EXP, `3,046`, with nothing after it, is less than what that one hunter needed for a single level. He can't tell whether it's a lot. On a reread it's a lot: no human turns 3,046 EXP into five times what they were born with.

---

## 9. What changes elsewhere when this is accepted

- `tools/stats.py`: counter label "Growth" → "EXP"; add the `Storage:` line and skill lines to his sheet. The EXP and stat numbers don't change.
- `tools/check_numbers.py`: check EXP, skill lines, notices and storage as well as the stats.
- Outlines 0004-0010 say "Growth"; the numbers stay, the label becomes EXP. They will also want skill lines (Climbing on the first sheet in 0004, Bite at the hawk kill) and the 0010 fight odds (section 5.3).
- `power-system.md` already uses "EXP" in its "full game system" section; no change needed.

## 10. Taste calls in this design (recommended first)

1. **Counter label:** (a) EXP (author's word; game-like, the reader gets it instantly) (b) Growth (the in-world word; quieter).
2. **Skill notices:** (a) a plain line, the same as the sheet line (`Climbing: 1`) (b) `New skill: Climbing` (more game, more fanfare) (c) no notices, only the sheet.
3. **Skills the system can't name:** (a) blank name, `: 1` (b) a wrong human name (his tail strike read as "Kick").
4. **His first sheet already has Climbing 1** (the climb out of the cave counted before the system showed itself): (a) yes (b) skills start only from 0004.
5. **Combo name Hold Fast** (Bite + Climbing): (a) Hold Fast (b) blank, like the tail (c) the author's name.
6. **The hunting party's levels** (3 to 22) and the heart-eater levelling up on her heart: as in section 8, or the author's numbers.
7. **Human classes** (Hunter, Warrior, Porter as samples, picked by the system from what a person practised): keep, or the author designs the class list.
