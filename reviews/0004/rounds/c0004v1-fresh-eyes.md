chapter-sha256: 100f67873148be575b9e2ade0c5a8dd47f7acba81246847a053a297dd14c7f29

# Fresh-eyes review: 0004 "Leftovers", version c0004v1

Read the whole chapter cold, after 0001-0003. It reads well: the goat, the climb into the ribs, the gagging, the gamer reasoning at the notice, the snout in the groove, the foot in the toe print, and the run with the cough that doesn't come all work. He is present in almost every paragraph. Two things must change, plus some smaller ones.

## Step 0: lint

`python3 tools/lint_chapter.py` gives 12 long-sentence hits and **1 system-format error (line 67)**. The format error is real (must-fix 1). Most of the long sentences flow well enough. The 47-word one at line 39 is the only one worth splitting (should-fix 3).

## Step 1: paragraph verdicts

1. "By midday the cloud had sunk..." ok (small sense slip, should-fix 4)
2. "Then the grey thinned..." ok (small sense slip, should-fix 5)
3. *Greedy bird. She's still got two left.* ok (petty, aimed at the cuts that just stung)
4. "He smelled it before he saw anything." ok (one awkward phrase, should-fix 6)
5. *That's a goat?!* ok (fun beat at the reveal; earned)
6. "Still, it was dead..." ok
7. "The ribs stood up bare..." ok
8. "Getting at it meant climbing inside..." ok, alive
9. "Inside, the flies came off..." ok
10. *And dragons are supposed to love this stuff?* ok
11. "He gagged on the second mouthful..." ok
12. "The gap between the ribs..." ok
13. 【EXP +150】 ok
14. "Then it was gone..." ok, good reasoning on the page
15. *What was in that heart?!* metronome / series tic (must-fix 2)
16. "Still watching the empty air..." ok (nit: "back... back", should-fix 7)
17. "He looked down, and it was the goat's big leg bone..." ok (clarity, should-fix 8)
18. *Its teeth are bigger than my face?!* ok (keep; this is the real peak)
19. "Underneath the bone, a scrap of skin..." ok (long sentence, should-fix 3)
20. "He was too scared to move." ok, the fear is the right size
21. *Please don't come back yet.* ok
22. "He tried to run..." ok; heart beat lands
23. "He lay there with his chest heaving..." ok
24. *And that thing just gets all of it?* ok
25. "Then he checked himself over..." ok (repetition, should-fix 9)
26. Sheet: format error (must-fix 1)
27. "He started at the top..." ok (optional note 10)

## Step 1a: the metronome

Seven thoughts in about 1,700 words is fine for the count. The trouble is the shape in the middle: from paragraph 14 to 24, every paragraph is followed by a one-line italic, four times running (*What was in that heart?!*, *Its teeth are bigger than my face?!*, *Please don't come back yet.*, *And that thing just gets all of it?*). Three thoughts in this chapter use the same "X?!" question shape. 0003 had three and 0001 had two, so across the book it is starting to read as a template. Cutting the weakest one breaks the run without making him quieter (must-fix 2).

## Step 1b: is he there enough?

Yes. His attitude is in the narration ("the stupid hide", "he really did not want to", "he was drooling anyway", "After the egg, the hawk and the hide, he had started to think nothing here would"). The fear beat is sized to the stakes, which was the author's complaint about the old goat bones. Nothing is textbook-tidy enough to flag.

## Must-fix

**1. The sheet's skill line breaks the house format (line 67). The lint fails, and the gate won't pass it.**
Now:
```
Climbing: 1
```
Replace with the engine output (`python3 tools/stats.py sheet --after 0004`), the heading line, then the skill:
```
Skills:
Climbing Lv. 1
```
The author decided both the `Skills:` heading and the "Lv." form (bible/system-format.md). What the passage loses: nothing.

**2. Line 31, *What was in that heart?!*: the third "?!" question in the chapter, and the start of a four-in-a-row thought run.**
The paragraph before already has him blame his own head ("he was pretty sure his brain was just showing him things"), so this thought mostly says that again in "?!" form. Fold it into that sentence and cut the italic line, so his suspicion of the meat stays:
- Line 29, last sentence, replace with: "So, as dizzy as he was, with a gutful of raw heart in him, he was pretty sure his brain was just showing him things."
- Delete line 31.
What the passage loses: one blurt. It keeps the joke (he blames the heart) inside his reasoning, and the real peak, *Its teeth are bigger than my face?!*, hits harder with nothing of the same shape just before it.

## Should-fix (smaller; a careful reader may stumble)

3. **Line 39, 47 words.** "He backed away from it towards the goat's head, where the trickle had soaked the ground into mud, and that was where he saw the footprint: four toes and a heel pad pressed deep into the mud, so wide that he could have lain down in it."
→ "He backed away from it towards the goat's head, where the trickle had soaked the ground into mud. That was where he saw the footprint: four toes and a heel pad pressed deep into the mud, so wide that he could have lain down in it."

4. **Line 3, "By midday the cloud had sunk to meet him."** At dawn in 0003 the cloud was one ledge below him, and he is the one going down. A cloud that "sinks" moves away from him, so "to meet him" reads backwards.
→ "By midday he had climbed down into the cloud, and he was feeling his way through the thick of it."

5. **Line 5, "It was the first flat ground he had stood on since he hatched."** The cave floor was flat stone, and so were the wide ledges.
→ "It was the first ground he had stood on since the cave that didn't end in a drop, and his legs nearly folded with relief."

6. **Line 9, "froze when something big showed up lying ahead".** "Showed up lying" is awkward.
→ "and froze when he saw something big lying in the grass ahead."

7. **Line 33, "in case the line came back, he took another step back".** Two "back"s close together.
→ "Still watching the empty air in case the line showed up again, he took another step back."

8. **Line 35, "it was the goat's big leg bone under his feet".** On line 13 he bit a leg that still had its hide and walked "past the legs", so a bare, split leg bone lying by the ribs makes the reader stop and count legs.
→ "He looked down, and it was one of the goat's big leg bones, torn off and stripped bare, under his feet."

9. **Line 51, "the warmth from the goat came back up through him, stronger than it had been inside the goat".** "Goat" twice in one clause.
→ "the warmth came back up through him, stronger than it had been in the ribs, until he was hot all the way through and shaking with it."

## Optional (taste; no change needed)

10. **Ending (line 70).** It ends on a stare, which the outline asked for, and it works as a hook. If the author wants a touch more of him at the sheet's arrival (Shadow Slave's runes get a loud reaction), here are three options. The first is my recommendation.
   - (a) Keep as is.
   - (b) Change only the last clause: "...so he lay under the roots with his heart still going and stared at the empty line where his name should have been." (This drops the earlier "where Luke should have been" so the idea isn't said twice.)
   - (c) Add one plain line after it: "He had filled that line in on every form of his life."
   Option (c) brushes against the "placed poignant detail" flag, so use it only if the heart checker wants more.

11. **Line 7, *Greedy bird.*** He took her egg, so calling her greedy is petty and wrong, and that fits him (mc.md: petty and kind at once). Keep it.

VERDICT: NOT PASS
