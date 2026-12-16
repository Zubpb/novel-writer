chapter-sha256: d7d86ff199fd8e05bab0e1448b0f02585eaea6b6d30c7cc18c87f37e06a6cfec

# Shape check, chapter 0001, v14 (full fresh read)

**Word count:** 1,932 (`wc -w`), under the 2,000 cap.

**Round-13 flags:** I had no must-fix flags. My one should-fix (L5 "because it always did") is still in the chapter, and I'm repeating it below. The v12-to-v14 diff (L49, L77, L87, L93) doesn't touch the shape: the L77 tag is gone, and L87 "even after it let go, he didn't get up" carries the mood change as an action.

1. **Length: PASS.** 1,932 words, inside 1,500-2,000.
2. **Ending: PASS.** "He backed into the patch of light one step at a time. Then he crouched there, making himself as small as he could, and stared at the darkness behind the skull." It ends on a concrete action in the present, with a live danger. There's no callback and no deep line.
3. **Payoff: PASS.** He hatches (a win), learns he's a dragon (a fact), the wings catch air for half a second (a win), and the bite proves he died (a change).
4. **Hook: PASS.** A skeleton that size curled round his egg, "if there had been one, there could be more", and he can't walk straight yet.
5. **Opening: PASS.** This is chapter 1, and "Nothing hurt." starts the pain check cleanly. Note for the 0002 rewrite: the current 0002 still opens on the climb, but the merge log says it must now pick up from the crouch in the light.
6. **Pacing: PASS.** Coffin panic, dream, scraping, hatch, tail, pool, fly test, cramp, bite, grief, food, bones. Nothing drags, and the grief beat gets its room.

**Spelled-out implication hunt (whole chapter, shape area):**
- Should-fix, not blocking. L5: "Luke lay very still and waited for that to change, because it always did. For as long as he could remember, the pain had woken up before he did." The "because" clause says what the next sentence already shows. Replace with: "Luke lay very still and waited for that to change. For as long as he could remember, the pain had woken up before he did." The paragraph still flows, and it saves 4 words.
- Checked and fine, all benchmark-register reasoning, not winks: "That made no sense, though, because morphine had never done this for him" (his reasoning), "Of course, this was a dream" (his conclusion, as in Sunny's "Of course"), "Well, it was a dream, and dreams were allowed to be weird", "If this was a dream, then he could probably fly", and "So he really had died" (the turn: the bite only shows it isn't a dream, and he has to take the step to "dead"). "Something that big had lived in here, right next to his egg, and if there had been one, there could be more" is the threat reasoning the hook needs, not a restatement of the skull. L69, the bite test ("the beam of light stayed on the floor and the cave stayed where it was"), and "He turned his head to tell Lily, and found only the dark" all let the reader get there alone, which is the model for the rest.
- Flatness guard: none of the cuts since v11 left a point-after-point run. The paragraphs still flow in the benchmark register.

No must-fix flags.

VERDICT: PASS
