chapter-sha256: 9165a558d9a0d604064fa2937f534b10800a164cd8194913af028a2c1f4dfc4a

# Slop pass (no-ai-slop DETECT), chapter 0004 "Leftovers", version c0004v3

Read the benchmark (shadow-slave-ch2.md) in full first, then the checker reading list from tools/context.py, the v2 slop report and the merge log. Line numbers from `cat -n`. The long sentences lint flags (3, 5, 7, 11, 13, 15, 35, 37, 41 x2, 43, 45) are flowing, reasoning sentences of the benchmark kind, not slop.

## My v2 flags
- "ready to bolt" twice (7, 13): cut at 7, kept at 13 where the fear is. Fixed.
- "held his breath" at 15 and 17: 15 is now "he shut his nose slits" (uses what he learned in 0003). Fixed.
- Nit, "the top was as far as he got" (65): replaced with "In the end he started reading from the top. Next to Name there were two dashes..." Fixed.
- Nit, "stupid" x2 (5, 11): still two, no third. Fine.

## eval.md, item by item

**Words to cut**
1. Banned words, filler phrases, empty adverbs: PASS. 0 banned words, 0 "he'd", 0 "actually". "really did not want to" (15) and "just showing him things" (27) are his spoken voice. "hung exactly where they had been" (65) carries a fact (the lines did not move).

**Patterns to cut**
1. Binary contrasts, negative listings, rhetorical setups, throat-clearing: PASS. "It had not been in the air or on anything, only there in front of his eyes" (27) gives information, kept as in earlier rounds.
2. Colon reveals, superficial analysis, fake-strong verbs, synonym cycling, dramatic fragments, robotic rhythm: PASS, with three small repeats (should-fix, not must-fix):
   - "nothing" twice in one sentence (65): "Next to Name there were two dashes and nothing else, so he waited in case it was still loading, but nothing came up after them." Fix: "Next to Name there were two dashes, so he waited in case it was still loading, but nothing came up after them." (The two dashes already say the field is empty.)
   - "while" twice in one sentence (45): "While he was checking, the warmth came back up through him, stronger than it had been while he was eating, until..." Fix: "While he was checking, the warmth came back up through him, stronger than the first time, until he was hot all the way through and shaking with it."
   - Pronoun knot (35): "It didn't fill it, and all the warmth from the goat went out of him at once." Fix: "His foot didn't fill it, and all the warmth from the goat went out of him at once."
3. Puffery and weasel attribution: PASS.
4. Interpretive metadiscourse and emphasis markers: PASS. No "not once", "at all", "every single". "In every game he had ever played" (27) is his normal speech, the one allowed.
5. Fake-profound kickers: PASS. Paragraph ends are mostly actions or reasons; "There were more of them this time, and they stayed." (45) is a plain fact and the scene's one short closer.
6. Summary-recap ending: PASS. Ends on the empty Name line and the blurt *Where's my name?!*.
7. Formatting slop: PASS. The sheet and notice follow the house format.
8. Sentence case after colons: PASS.
9. Em dashes: PASS (0).

**Final read**
1. Robotic symmetry and repeated shapes: PASS. Five thoughts (9, 19, 33, 39, 67), spaced unevenly, no metronome. "nothing" shows up 7 times in the chapter (3, 7, 13, 15, 27, 65 x2); taking the 65 fix above brings it down to 6, spread out, which is fine. The two "he X, and the lines Y" sentences at 65 are a test and a retry with different methods (rule 15), not a stacked shape.
2. Would the author recognise the voice? Yes. Attitude in charged words ("that stupid bird", "the stupid hide", "It bugged him", "crunch up the lot, hide and all"), reasoning on the page ("Nothing alive would let flies do that, so he crept closer"; "His stomach was already tight, but the last meal on this mountain had nearly got him killed by a bird"), fear sized to the threat (37), the need named once before the action (13). No rejected shape from "Learned from the author": no narrator quip, no ", which was" tag, no body part deciding (13's cramp is now followed by "he looked back"), no gushing win thought, no callback blurt, no composed thought in danger (*Please don't come back yet.* is a raw plea), no "he'd".
3. Natural read aloud: yes.

## Note only
- "his brain was just showing him things" (27) sits near the benchmark's "maybe just seeing things". It is a different phrase and his own words, so it can stay; don't move it any closer.

No must-fix items.

VERDICT: PASS
