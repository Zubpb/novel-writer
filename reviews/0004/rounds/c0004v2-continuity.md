chapter-sha256: 63617e0c53c375ca5e98fd614116798e472574427d71f32b7a7224efe1d5628b

# Continuity check, 0004 "Leftovers", version c0004v2

Read: the full `tools/context.py 0004 --arc 01 --role checker` list (benchmark in full, rulebook, author-voice SKILL, voice examples, style guide, core, secrets, power-system, system-math, glossary, threads, arc-01, outline 0004, foster-mother, mc CURRENT STATE, chapters 0001-0003), the round-1 continuity report and the merge log, plus `tools/stats.py sheet --after 0004` and `tools/stats.py log --chapter 0004`.

## Round-1 flags

1. Sheet skill line: FIXED. Lines 47-63 match `tools/stats.py sheet --after 0004` exactly (`Skills:` / `Climbing Lv. 1`, EXP 155, all five stats). The notice `【EXP +150】` (l.25) matches the log.
2. "overnight": FIXED ("fixed itself by now", l.5; "stinging as much as they had that morning" keeps the day right).
3. Cloud physics: FIXED (l.3, he climbs down into it).
4. "first flat ground" on a slope: FIXED ("didn't drop away at the edge").
5. Wet skin under the bone: FIXED (marrow wet inside the split, l.35).
6. Which leg bone: FIXED (planted at l.13, "pulled right off", found again at l.31).
7-8. Glossary rows and goat mass: left for bookkeeping per the merge log; still open (see below).

## Whole chapter, fresh read

Position: cloud, grass shoulder, trickle, along the trickle to the goat, along the legs and belly to the opened chest, inside the ribs, backing out onto the loose leg bone beside them, back to the mud by the head, the run along the forest edge, the fallen tree. Every move is walked. Time: midday of day 2, same day as the hawk (0003), "last night" is the ledge night with working night vision (0002). Body: three talon cuts on one shoulder (open, then itching, then crusted and not bleeding), split cheek (blood smell, tongue on it at l.45), sore ribs, torn front toe (catching in the cloud, three legs in the run), skid and jaw click as in 0003, egg warmth and legs as in 0003, the ache draining inside the egg as in 0001. Nothing contradicts the bible, secrets or earlier chapters. No STATE.md "Proposed by Claude, not yet confirmed" item is used (no skeleton, rib lump or fading memory). No secret leaks; the footprint is only a monster.

## Must fix

None.

## Smaller (fix if touched)

1. **L.45, "the ribs" now reads as his own ribs.** "...and his ribs hurt about the same as before. While he was checking, the warmth came back up through him, stronger than it had been in the ribs, until..." The sentence before uses "his ribs" for his own body, so "in the ribs" points there first; the reader has to back up to see it means inside the goat. **Replace:** "stronger than it had been inside the goat, until he was hot all the way through and shaking with it." (Merge log swapped "goat" out to avoid a repeat; the nearest "goat" is now 2 sentences back at l.43, so one more is fine. If not, "stronger than it had been while he was eating".)

## For bookkeeping (not the chapter)

2. **Glossary still missing the system terms.** Capitalised in the chapter and absent from `bible/glossary.md`: **EXP** (prose l.27 and the notice), sheet fields **Name / Race / Class / Level / Storage**, stats **Strength / Toughness / Speed / Endurance / Senses**, skill **Climbing**. Add, e.g.: `| EXP | The system's growth counter. | Notices 【EXP +N】; on his sheet a bare number. |` and `| sheet fields and stats | Name, Race, Class, Level, EXP, Storage; Strength, Toughness, Speed, Endurance, Senses; Skills (e.g. Climbing Lv. 1). | Format in bible/system-format.md. |`
3. **Goat mass.** Engine data (`system-math.md` 2.3, creature block: 60 kg) vs the page and outline ("bigger than a horse"). No reader sees it; either raise the mass in `creatures.json` and re-run, or note it as a known approximation.

## New canon in this chapter (for the author to accept or reject)
- The egg's warmth in 0003 faded once his legs stopped shaking; the goat's warmth goes hot, spreads, drains away at the footprint, and comes back stronger at the end.
- In the cloud he twice climbed down onto a dead-end ledge and had to climb back up.
- A horse-sized mountain goat, flat yellow teeth, two curled horns each thicker than his body, lying by a trickle on the grassy shoulder; one leg bone pulled off and cracked end to end for the marrow, with bite grooves his snout fits into; the hide holds against his teeth.
- One footprint in the mud by the goat's head: four toes and a heel pad, wide enough for him to lie in, his front foot doesn't fill one toe mark. Grass elsewhere shows no trail.
- Running, the old cough never comes; his chest gives out far along the slope. Hiding place: under the roots of a fallen tree along the forest edge.
- The meal makes the cuts itch and stop burning but doesn't close them.
- The sheet follows his eyes when he turns his head; he reads only the Name line.

VERDICT: PASS
