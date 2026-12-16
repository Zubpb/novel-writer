chapter-sha256: 1ecfb5be6892058c3685f1b6ee8c68433070e32d2b276c270f5cf008bb93a06a

# Hunt: sense in the scene, 0001 round 5 (recheck)

Scope: the 3 lines changed in r5.diff (file lines 33, 61, 93) and their neighbours (31-35, 59-63, 91-99). Ids are file line numbers.

Thought situations: no italic thought falls in the changed lines or their neighbours. "*Since when do I get hungry?*" (41) and "*I'm a DRAGON.*" (69) are unchanged and still ok.

## Round-4 flag: status

| r4 id | status |
|---|---|
| 93.1 "Apart from the pool, the pale shapes were the only other things in here." | Fixed. The new line is "Nothing else in the light was food." It only covers what's in the beam, where he can see the pool, the shell and the rock, so it's literally true. It no longer claims anything about the dark, so it doesn't clash with 99 ("no idea what else was back there"). It comes straight after he licks the shell clean, so hunger is what sends him to the pale shapes, which was the fix asked for. The bite on the bone at 95 now follows from it. It's his own quick check, not a feeling stated for him, so it isn't the "He needed food." kind of label. ok. |

## Changed lines

| id | quote | verdict |
|---|---|---|
| 33.2 | "They were hooked, and they grew out of the ends of his fingers where his nails should have been." | ok. Cutting "and hard" removes a repeat, because 31 already has "hard and narrow". It's still touch in the dark and not a verdict. |
| 61.1 | "At the edge of the light was a small pool." | ok. It's the same fact in a different word order, and it's true (the pool sits by the rock at 75 and is in reach from the warm patch). |
| 93.1 | "Nothing else in the light was food." | ok (see above). |
| 93.2 | "He got up and wobbled towards the nearest of the pale shapes." | ok. "pale shapes" ties back to 53, and "wobbled" matches how badly he walks. |

## Neighbours checked

- 31, 35: unchanged and consistent with 33.
- 59, 63: the tail line and the drinking line are unchanged. The pool now comes after the tail scramble without a gap in the logic.
- 91: he licks the shell, then 93 follows. The order (shell eaten, nothing else here to eat, so he goes out) makes sense.
- 95-99: he bites the bone because he hopes it's food, and then the fear comes. ok.

sentences judged: 13, flagged: 0

PASS
