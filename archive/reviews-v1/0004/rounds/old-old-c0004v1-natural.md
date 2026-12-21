chapter-sha256: 100f67873148be575b9e2ade0c5a8dd47f7acba81246847a053a297dd14c7f29

# Natural (forced-check), chapter 0004, version c0004v1

Read: the chapter, outlines/0004.md (with Claude's calls and the taste calls), chapters 0001-0003, bible/characters/mc.md, and the rest of the checker reading list from `tools/context.py 0004 --arc 01 --role checker`.

## Element by element

1. **Down through the cloud (beat 1), para 3.** NATURAL. The cloud sinking is the world acting on him, and the comparison with last night ("his eyes had at least worked") comes out of chapter 2. It is short, so the pace holds.

2. **Grass, thirst, drink, para 5.** NATURAL. He has had nothing to drink since the cave pool, so the thirst has a cause.

3. **"Wounds don't heal overnight" (meant to break the blind readers' guess), para 5. FORCED (timing and sense).** The line reads: "so he had half expected this body to have fixed itself overnight. When he licked his shoulder, though, the talon cuts were still open..." But no night has passed since the cuts. The hawk cut him this morning (0003), and it is now midday on the same day. Only the torn claw (0002) has had a night. So the line is there to beat the readers' guess, not because of anything he could reason, and a careful reader will catch the slip.
   - Fix (the smallest change): "...so he had half expected this body to have fixed itself by now. When he licked his shoulder, though, the talon cuts were still open and wet, and they stung exactly as much as they had that morning."
   - Or tie it to the claw that did have a night: "...so he had half expected the torn claw to have grown back overnight. It was still hanging off at the root, and when he licked his shoulder, the talon cuts were still open and wet, and they stung exactly as much as they had that morning."

4. ***Greedy bird. She's still got two left.*, para 7.** NATURAL. The stinging cuts trigger it, and it is a petty grudge (mc.md trait 2). One small doubt, outside my role: mc.md trait 6 says he thinks the mother bird is in the right. Leave it to hunt-sense or pov.

5. **The smell, then the goat and *That's a goat?!*, paras 9 and 11.** NATURAL. Each step has a cause: the smell, the flies on an open eye, so it's dead, so he goes closer. The blurt is aimed at the exact thing in front of him (horns thicker than his body).

6. **The hide skid, a callback to the egg, para 13.** NATURAL. It is the same body sensation (the click low in his jaw) and comes from the same failure, not a callback line. It gives 0011 a clear "before" picture, as planned.

7. **Climbing in between the ribs, and the heart, paras 15-19.** NATURAL. Need drives it (his teeth can't get through the outside), he really doesn't want to, and he goes in anyway. "Something had eaten here first" plus the look up at the empty slope plants the dread early and in the right place. The heart is left without pointing at it (taste call 11 holds).

8. **Eating until full, and the warmth, para 23.** NATURAL. The reason for overeating is his own (the last meal nearly got him killed by a bird, no idea when the next one is). The warmth is measured against the egg's, and "waited for it to turn into a cramp" is his sick-body lens, carried by an action. The growth is felt, not stated.

9. **`【EXP +150】` (the first system line, beat 3), paras 27-31.** NATURAL. It shows straight after the meal that causes it. His reaction has his own reasons (EXP is what you get for a kill, and he didn't kill anything, so his brain must be showing him things), and the gamer reflex comes once, raw. *What was in that heart?!* follows from his hallucination theory.

10. **The foot sliding into the groove in the leg bone (the cut to beat 4), paras 33-35. FORCED (a convenient object, minor).** "It was the goat's big leg bone under his feet" brings in a bone the page has never shown. He walked the whole goat, studied the hole and looked round the slope at that exact spot, and there was no split bone. The "the" also assumes the reader has already seen it. It reads as a bone put there so the outline's foot-slide can happen.
    - Fix: plant it in para 15, where he looks the hole over, and let his hunger skip past it: "The ribs stood up bare out of the hole with the meat stripped off them, and one of the big leg bones lay in the grass under them, split open, so something had eaten here first, and he lifted his head and checked the empty slope before he looked back in."
    - Then para 35 can keep "He looked down, and it was that split leg bone under his feet."

11. **The wet skin, the footprint and the toe test, para 39.** NATURAL. Each step comes from the last: the wet skin means it was here today, mud means a print, and "too big to be real" makes him test it with his foot. "He looked round for the next print... There wasn't one" is his own reasoning, and it keeps the threat open.

12. **The fear at full size (the author's beat), paras 41-43.** NATURAL. The size fits (smaller than the scraps), it is his own reasoning to a certainty, and *Please don't come back yet.* is a raw plea with no wit in it.

13. **The heart beat in the run (the cough that doesn't come), para 45. FORCED (seam).** The line is: "After about a flight of stairs' worth of running, he braced for the cough that used to bend him double over the banister at the top of every staircase." A cat-sized thing fleeing for its life doesn't measure the run in flights of stairs. That unit is a bridge built to land the banister picture, and the outline said "one action, no comment, no memory". The banister and staircase are new, placed detail (chapter 1 set up the coughing fit after a deep breath, not stairs), so it reads as the planned heart beat being stitched into the chase. The beat itself is right and belongs here. Only the stitching shows.
    - Fix: "Soon his breath was coming hard and fast, and he braced for the cough, the one that always came when he pushed his chest this far. It didn't come, so he kept going."
    - Or tighter: "When his breath started coming hard, he braced for the cough. It didn't come, so he kept going."

14. **"His legs kept landing under him instead of folding", and the hiding place under the roots, para 45.** NATURAL. Growth is felt in what his body does, with no meaning line bolted on. The fallen tree is a hiding place any fleeing animal would use.

15. **Waiting for the cough to catch up, and the grudge about the goat, paras 47-49.** NATURAL. "Waiting for the cough to catch up with him" carries the heart beat forward in action. *And that thing just gets all of it?* is his pettiness and refusal to lose, and it sets up 0005's greed without saying so. One borderline point: he has just eaten until he couldn't fit another bite, so the grudge is pure pettiness, not hunger. That fits him, so keep it.

16. **The sheet (beat 6), paras 51-70.** NATURAL in cause and timing. Checking the cuts after the run has a reason he could give, the warmth coming back gives the sheet a cause in his body, and "they stayed, even though he wasn't dizzy any more" knocks down his hallucination theory. The ending is concrete (an empty name line, him staring), not a poetic callback. "Where Luke should have been" is one plain clause.

## Outside my role, but a reader will see it

- **The sheet's skill line is in the old, failing format** (paras 67-68). The chapter has "Climbing: 1" and no "Skills:" line. `python3 tools/stats.py sheet --after 0004` prints the two lines below, and `bible/system-format.md` says the "Climbing: 2" shape fails. Replace the line with the engine's two lines:
  ```
  Skills:
  Climbing Lv. 1
  ```
  The numbers gate should catch this too.

## Summary

There are three FORCED items. Two are ones a reader would notice: the "overnight" healing expectation when no night has passed since the cuts, and the stair-count bridge to the banister memory in the run. The third is minor: the leg bone appears without being planted. Everything else comes out of the scene.

VERDICT: NOT PASS
