chapter-sha256: 100f67873148be575b9e2ade0c5a8dd47f7acba81246847a053a297dd14c7f29

# Progression check (CHECKER), 0004 "Leftovers", version c0004v1

Read: the context.py checker list in order (benchmark in full), progression-check.md, `tools/stats.py log --from 0001 --after 0004`, `tools/stats.py sheet --after 0004` and `--after 0003`, `tools/review_gate.py numbers 0004`.

## 1. Growth this chapter: PASS
The batch's first big jump: EXP 5 to 155, Strength 150 to 270, Toughness 204 to 294, Endurance 156 to 246 (script, before/after 0004). Speed stays 300, which 0005 needs for the lizard.

## 2. Earned: PASS
Paid for twice. His teeth fail on the hide (the jaw click, the ache up to his ear, "didn't even have a mark on it"), so he has to climb inside a fly-covered carcass and eat gagging (paras 13-23). The risk only shows up afterwards: he has been feeding inside something's fresh kill. That makes the gain feel paid for after the fact as well.

## 3. Felt and seen: PASS (one must-fix on the sheet, under 7)
- Felt: the warmth is measured against the egg's ("that one had faded once his legs stopped shaking. This one went hot and kept spreading"). The cuts go from burning to itching, and he waits for it to turn into a cramp, which is the old body talking (para 23). In the run his legs "kept landing under him instead of folding", the cough doesn't come, and his chest gives out "a long way along the slope" (para 45). The warmth peaks under the roots, "hot all the way through and shaking with it" (para 51). This is good, and it's in his body rather than stated.
- Seen: the notice flashes, he doubts it and gives a reason that is right for his gamer brain (EXP is for kills, and he didn't kill anything). The full sheet comes at the peak of the warmth. Big jump, proper moment.

## 4. Used: PASS (set up)
The hide skid has a clear physical picture (para 13), which gives 0011 its "before". The run is the first use of the new body, shown against the stairs and the banister. Speed not moving is set up for 0005. Climbing for 0006 is on the sheet.

## 5. Rhythm: PASS
Chapters 1-3 had small physical gains only, and the egg's +5 stayed off the page. Now the first big jump and the first sheet. Not a menu: one notice, one sheet.

## 6. Meaning: PASS
His reaction to growing comes from his life: he braces for the cough at the top of the stairs, and he waits for the warmth to become a cramp. There's no speech. The sheet reaction stops on `Name: --`, so the "numbers go up for the first time" beat is left to 0005 as planned. That's fine.

## 7. Numbers: FAIL (must fix)
Every value matches the script (EXP 155, Strength 270, Toughness 294, Speed 300, Endurance 246, Senses 600, `【EXP +150】`). The skill group, though, is in the old, banned shape. `review_gate.py numbers 0004` reports: "MISMATCH ... line 67: a skill line is exactly Name Lv. N". The engine prints this:

```
Skills:
Climbing Lv. 1
```

The chapter has this (lines 66-67):

```
(empty line)
Climbing: 1
```

**Fix:** after the empty line that follows `Senses: 600`, replace `Climbing: 1` with the two lines `Skills:` and `Climbing Lv. 1`, copied from `python3 tools/stats.py sheet --after 0004`. Without this the numbers gate blocks export. A reader would also see a skill line in a different shape from the `【Climbing Lv. 2】` notice in 0006, which breaks the "that line went up" link (system-format.md, table at line 289).

## Nits (optional)
- Para 29: "and he had not killed anything" followed by "The goat had been dead, with flies on it, before he ever got here" says the same thing twice. If pace wants a trim, change the second sentence to "So, as dizzy as he was, he was pretty sure his brain was just showing him things." Keep the first sentence, because the reasoning is good and feeds T16 without pointing at it.

VERDICT: NOT PASS
