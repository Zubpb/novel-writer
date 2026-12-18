chapter-sha256: 100f67873148be575b9e2ade0c5a8dd47f7acba81246847a053a297dd14c7f29

# Continuity check, 0004 "Leftovers", version c0004v1

Read: the full context.py checker list (benchmark in full, rulebook, author-voice SKILL, voice examples, style guide, core, secrets, power-system, system-math, glossary, threads, arc-01, outline 0004, foster-mother, mc CURRENT STATE, chapters 0001-0003), plus `tools/stats.py sheet --after 0004` and the skill-line rule in `bible/system-format.md`.

Position, time and body track well. Midday, under the cloud, the grass shoulder, the trickle, the goat, the ribs, the bone, the footprint, the run along the forest edge, and the fallen tree all follow on, and every step has movement. The injuries carry over from 0003: three talon cuts on the shoulder, split cheek, sore ribs, the torn front toe held up, three legs. The two eggs left, the skid and click in the jaw, the egg warmth that stopped his legs shaking, the ache that drained in the egg (0001) and night vision (0002) all match. No unconfirmed STATE.md proposals are used. No secret leaks.

## Must fix

1. **Sheet skill line in the wrong format (lines 67-68).** The chapter has
   ```
   Climbing: 1
   ```
   with no `Skills:` heading. The engine (`python3 tools/stats.py sheet --after 0004`), the outline and `bible/system-format.md` (author, 2026-12-17: "it makes more sense with lvl") all say `Climbing Lv. 1` under a `Skills:` heading, and say the old `Climbing: 2` shape fails. A reader who sees `【Climbing Lv. 2】` in 0006 will not match it to this line.
   **Replace lines 66-68** (the empty line, `Climbing: 1`, then the bar) with:
   ```

   Skills:
   Climbing Lv. 1
   ━━━━━━━━━━━━━━
   ```
   (Paste it from `tools/stats.py sheet --after 0004`, not by hand.)

2. **"Overnight" when no night has passed (line 5).** "so he had half expected this body to have fixed itself overnight. When he licked his shoulder, though, the talon cuts were still open..." The hawk gave him the cuts this morning (0003), and it is now midday on the same day, so "overnight" makes no sense for them.
   **Replace:** "so he had half expected this body to have fixed itself by now."

## Smaller (fix if touched)

3. **Line 3, cloud physics.** "By midday the cloud had sunk to meet him". At dawn in 0003 the cloud was below him. A cloud that sinks moves away from a climber going down, so it can't "sink to meet him". **Replace:** "By midday he had climbed down into the cloud, and Luke was feeling his way through the thick of it."
4. **Line 5, "first flat ground" on a slope.** "a wide, sloping shoulder... It was the first flat ground he had stood on since he hatched". That's sloping and flat at once, and the cave floor was flat. **Replace:** "It was the first grass he had stood on since he hatched".
5. **Line 39, the wet skin under the bone.** "Underneath the bone, a scrap of skin was still wet, and his foot came away from it shiny." He is standing on the bone, so his foot can't touch what's under it unless the bone moves. Also, he has just eaten from a pool of blood, so "wet" alone doesn't prove "today". **Replace:** "When he stepped off the bone, it rolled, and the scrap of skin under it was still wet and shiny with fresh marrow grease. So whatever did this had been here today."
6. **Line 35, which leg bone.** "it was the goat's big leg bone under his feet." He walked past the legs (line 13) and they still had their hide on, so the reader needs to know this one is loose. **Replace:** "it was one of the goat's big leg bones, torn off and lying in the grass by the ribs."

## For bookkeeping (not the chapter)

7. **Glossary.** These capitalised terms are not in `bible/glossary.md`: **EXP**, the sheet fields **Name / Race / Class / Level / Storage**, the stats **Strength / Toughness / Speed / Endurance / Senses**, and the skill **Climbing**. Add rows for them, e.g. `| EXP | The system's growth counter (author's word). | Notices 【EXP +N】; on his sheet a number with nothing after it. |`, plus one row for the sheet fields and stats, pointing to `bible/system-format.md`.
8. **Engine data against the page.** `system-math.md` 2.3 and 7 treat the mountain goat as about 60 kg (a 0.3 kg heart, so 0.214 kg is "mostly the heart"). The page and the outline say it's "bigger than a horse" (hundreds of kg, a heart around 2 kg). No reader sees it, but the portion and kg in the log rest on it. Either change the goat's mass in `creatures.json` and re-run the batch, or note it as a known approximation.

## New canon in this chapter (for the author to accept or reject)
- The cough used to "bend him double over the banister at the top of every staircase" (his old life had stairs he climbed, at home or in hospital).
- A horse-sized mountain goat with flat yellow teeth and horns thicker than his body. Something cracked its leg bone end to end for the marrow, with bite grooves his snout fits into.
- The footprint: four toes and a heel pad, he could lie down in it, and a front foot doesn't fill one toe mark. Only one print, by the trickle.
- His hiding place: under the roots of a fallen tree along the forest edge, some way along the slope.
- The meal makes the cuts itch and stop burning but doesn't close them. The warmth comes back stronger later.
- The first notice shows by itself as he backs out; the sheet stays once it appears.

VERDICT: NOT PASS
