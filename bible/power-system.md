# Power system

## Decided

- **Humans have a level system:** levels, classes, skills, visible stats. Society is built around it (testing kids, guild ranks, noble bloodlines with good classes).
- **Monsters and dragons don't have it.** They grow the old way: eating, aging, fighting, molting. That growth is slow, but the ceiling is far higher than any human's.
- **The MC can see the system.** He can read other people's stats (levels, classes) and his own.
  - **What he believes:** he sees it because his soul is human.
  - **The truth (secret):** he sees it because he's a dragon. The system was made by dragons, and his body is the one thing it was never built to disguise. See `secrets.md`.
- **He cannot interact with it at all.** No skill picks, no level-up choices, no menu. He just sees numbers.
- **The system reads him badly:** `Name: --`, `Race: ???`, no class, no level (`--`). His stats are real numbers on the human scale, so progress is measurable and comparable with humans. The broken fields are a clue to the system's mystery.
- The official history: humans getting the system is why dragons were nearly wiped out, because humans levelled fast and out-scaled them. **This history is a lie** (see `secrets.md`).
- The author wants **real math**: proper formulas, designed number curves, computed by scripts and never by hand. See `system-math.md`.

## Where XP comes from (decided 2026-12-15)

- **XP is growth taken from what you kill.** Everything that lives and grows carries a trace of growth: a rabbit a tiny bit, a wolf a little more, a dragon a huge amount.
- **Dragon kills give enormous XP, and eating dragons raises your level.** Hearts, blood and bones are worth a fortune. The world economy runs on it: hunters, butchers, merchants, dragon farms. A dragon is a product.
- **Killing people gives XP too.** Laws against it, bandits who level off travellers, wars that make people stronger.
- **Humans give more XP than beasts of the same size or strength,** and ordinary dragons give the most. The world has its own wrong explanation for this. (Truth in `secrets.md` #1, #5.)
- **The MC grows the same way, without numbers.** Dragons always grew by eating and fighting. The system didn't invent it; it only put numbers on it.

## Why his power has to grow slowly (decided with the outside-worlds layer)

A true dragon growing stronger can be noticed from outside the world. The stronger he gets, the more visible he is. Every big step-up moment costs something, because it exposes him. When he steps up, he chose to be seen to save someone.

## Growth is the main pleasure (author, 2026-12-17)

"Make sure he gets stronger and it's satisfying how he gets stronger and stronger... I want it to be important that he gets stronger, which is the main reason the reader reads, and also gives it meaning a bit more, like he evolves."

- Readers come for the climb. He gets measurably stronger often, the gains feel earned (risk, effort, a clever choice), and the reader can track them on the sheet.
- New strength gets **used**: he beats or does something he couldn't before, and the reader sees the before and after.
- **He evolves:** besides the numbers, his body changes in stages (molts and growth spurts: size, scales, claws, wings, senses, later his breath). Each change is a set-piece moment, never a menu choice.
- **Meaning:** for twenty years his numbers only got worse. Now, for the first time, they go up, and growing is the opposite of being helpless (his want). Growth can't be cheap, or it means nothing.
- Still true: he can't interact with the system (no menu, no picks), true dragons start weak, and the growth never feels like shopping.

## A full game system, computed by code (author, 2026-12-17)

"We need a full-on game system with exp and inventories, saved using code... really advanced but very factually correct when skills are combined and such, multipliers, whatever."

- The system is a complete, consistent game: EXP, levels, classes, stats, skills with ranks, skill combinations and multipliers, items and inventories. All of it lives in code (`tools/game/`). Every number in a chapter comes from the engine, and every event (meal, kill, skill use, item gained or lost) is saved to the event log. Nothing is computed by hand.
- **Claude's calls to fit the decided rules (author can overrule):**
  - He still can't interact with it: no picks, no menu, no shop. But the system **records** him. Every meal and kill adds EXP. When he does something real (bites, tail strikes, climbs), the system notices, gives it a skill name and ranks it up with use. Combos and multipliers come from the engine.
  - Level and class stay `--` for him (the mystery). His EXP counts up with nothing to fill toward. Evolution stages happen at EXP thresholds that only the engine knows.
  - The system inventory is a human perk tied to level. On his sheet it shows as `Storage: --`, so he can't use it. He keeps a real hoard of things he carries or stashes, and code tracks that too.

## Avoid

A monster-evolution menu (picking evolutions and skills like *So I'm a Spider* or *Slime*). Growth must not feel like shopping.


## What language the system is in (Claude's call, 2026-12-22; author can overrule)

There are no letters in it. It's inside your head, so everyone sees it in the language they think in. Luke sees English, and that's why real writing in this world will still be unreadable to him.
