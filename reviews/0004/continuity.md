chapter-sha256: 9165a558d9a0d604064fa2937f534b10800a164cd8194913af028a2c1f4dfc4a


# Continuity check, 0004 "Leftovers", version c0004v3

Read: the `tools/context.py 0004 --arc 01 --role checker` list (benchmark in full, rulebook, author-voice SKILL, voice examples, style guide, core, secrets, power-system, system-math, glossary, threads, arc-01, outline 0004, foster-mother, mc CURRENT STATE, chapters 0001-0003), my c0004v2 report and the merge log, plus `bible/system-format.md`, `tools/stats.py log --chapter 0004`, `tools/stats.py sheet --after 0004` and `tools/check_numbers.py` (passes: 12 sheet lines and 1 notice match the engine and the house format).

## Round-2 flags

1. L.45 "in the ribs" reading as his own ribs: FIXED ("stronger than it had been while he was eating").
2. Glossary rows for the system terms: still open (bookkeeping, below).
3. Goat mass in `creatures.json`: still open (bookkeeping, below).

## Round-2 merge changes, checked

- L.7 blood smell tied to his split cheek: matches 0003 (beak split his cheek, he swallows blood).
- L.13 "ready to bolt" now only once; fear, then the cramp, then he looks back: positions unchanged.
- L.15 "shut his nose slits": the slits closing was learned in 0003 (scrunching, then on purpose); not new canon. L.17 holding his breath and gulping through his mouth follows from the shut slits.
- L.31 "cracked it open lengthways", "more like it alongside": same bone as planted at l.13.
- L.35 "where the thing was now": fine.
- L.65 "started reading from the top... waited in case it was still loading": he reads only the Name line, which keeps 0005's read intact.

## Whole chapter, fresh read

Position: down into the cloud, out onto the grass shoulder, the trickle, along it to the goat, round to the opened chest on the far side, in between the ribs, backing out onto the loose leg bone, back to the mud by the head (the trickle runs there), the run along the forest edge, under the fallen tree's roots. Every move is walked. Time: midday of day 2, same day as 0003's morning; "last night" is the ledge night with night vision (0002); "that morning" for the cuts is right. Body: three talon cuts on one shoulder (open and stinging, then itching, then crusted and not bleeding), split cheek, sore ribs, torn front toe (holds in the cloud, three legs in the run), jaw click as in 0003, egg warmth as in 0003, the ache draining in the egg as in 0001. Sheet and notice match the engine exactly. No STATE.md "Proposed by Claude, not yet confirmed" item is used (no skeleton detail, rib lump or fading memory). No secret leaks; the footprint is only a monster.

## Must fix

None.

## For bookkeeping (not the chapter)

1. **Glossary still missing the system terms.** Capitalised in the chapter, absent from `bible/glossary.md`: **EXP** (l.25 notice, l.27 prose, sheet), sheet fields **Name / Race / Class / Level / Storage**, stats **Strength / Toughness / Speed / Endurance / Senses**, skill **Climbing**. Add, e.g.: `| EXP | The system's growth counter. | Notices 【EXP +N】; on his sheet a bare number. |` and `| sheet fields and stats | Name, Race, Class, Level, EXP, Storage; Strength, Toughness, Speed, Endurance, Senses; Skills (e.g. Climbing Lv. 1). | Format in bible/system-format.md. |`
2. **Goat mass.** `tools/game/data/creatures.json` mountain goat `mass: 60` (system-math 2.3, "a 60 kg goat") vs the page's "bigger than a horse". No reader sees it; raise the mass and re-run, or note it as a known approximation.

## New canon in this chapter (for the author to accept or reject)

Unchanged from c0004v2: the egg's warmth faded once his legs stopped shaking, the goat's goes hot, drains at the footprint and comes back stronger; two dead-end ledges in the cloud; a horse-sized goat (flat yellow teeth, two curled horns each thicker than his body) by a trickle on the grass shoulder, one leg bone pulled off and cracked lengthways for the marrow, grooves his snout fits, a hide his teeth can't mark; one four-toed footprint with a heel pad, wide enough for him to lie in, his foot doesn't fill one toe mark, no trail; the cough never comes in the run; hiding place under a fallen tree's roots on the forest edge; the meal makes the cuts itch, doesn't close them; the sheet follows his eyes. New this round: none (the nose slits were 0003's).

VERDICT: PASS