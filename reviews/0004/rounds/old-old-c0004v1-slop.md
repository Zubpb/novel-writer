chapter-sha256: 100f67873148be575b9e2ade0c5a8dd47f7acba81246847a053a297dd14c7f29

# Slop pass (no-ai-slop DETECT), chapter 0004 "Leftovers", version c0004v1

I read the benchmark (shadow-slave-ch2.md) in full first. The chapter mostly reads the way that chapter does: long flowing sentences that carry his state, reasoning on the page ("Nothing alive would let flies do that, so he crept closer", "In every game he had ever played, EXP was what popped up over a monster when you killed it, and he had not killed anything"), plain feeling words ("He was too scared to move"), "Still," used as a hinge twice, and blurts aimed at the thing in front of him (*That's a goat?!*, *Its teeth are bigger than my face?!*). Nothing below is a must-fix. Line numbers are from `cat -n`.

## eval.md, item by item

**Words to cut**
1. Banned words, filler phrases, empty adverbs: PASS. No banned words or filler phrases. "really did not want to" (17), "just showing him things" (29) and "just gets all of it?" (49) are spoken voice, so they stay. "exactly as much as they had that morning" (5) is a small emphasis tag. Optional fix: "they stung as much as they had that morning".

**Patterns to cut**
1. Binary contrasts, negative listings, rhetorical setups, throat-clearing: PASS. "It had not been in the air or on anything, only there in front of his eyes" (29) has the negative-listing shape, but it tells the reader how the system looks (the outline's beat), and that information is needed. Keep it.
2. Colon reveals, superficial analysis, fake-strong verbs, synonym cycling, dramatic fragments, robotic rhythm: two small FAILs.
   - Synonym cycling (33, 35): "a rut he couldn't see", then "The groove that had caught his foot". Fix: "His back foot slid into a groove he couldn't see" (33).
   - Point-after-point run (39): "He looked round for the next print to see which way it had gone. There wasn't one. The grass everywhere else had sprung back up, so there was no telling where it was now." Fix: "He looked round for the next print to see which way it had gone, but the grass everywhere else had sprung back up, and there was no telling where it was now."
   - Balanced pair (51): "His shoulder was crusted with dirt and itching like mad, but it wasn't bleeding. His ribs were no better, but no worse either." Two "X, but Y" sentences back to back, and the second is a tidy antithesis. Fix: "His shoulder was crusted with dirt and itching like mad, but it wasn't bleeding, and his ribs hurt about the same as before."
3. Puffery and weasel attribution: PASS.
4. Interpretive metadiscourse and emphasis markers: PASS, with a nit on "whole" used as emphasis four times: "shoved his whole face in" (5), "thicker than his whole body" (9), "limped the whole length of the goat" (13), "his whole snout fitted" (35). The one at 35 is the payoff and stays. Fix: "thicker than his body" (9) and "limped along the goat" (13).
5. Fake-profound kickers: PASS. The chapter has no "deep" closer. One placed summary line comes close (19): "After the egg, the hawk and the hide, he had started to think nothing here would." It is a list of three earlier failures, built to land. Optional fix: "He braced his feet on the bone and bit into the heart, and for once something gave under his teeth."
6. Summary-recap ending: PASS. It ends on a concrete new thing: Name shows two dashes and he stares at it.
7. Formatting slop: PASS. The system lines follow the house format.
8. Sentence case after colons: PASS.
9. Em dashes: PASS (0).

**Final read**
1. Robotic symmetry and repeated shapes: one nit on tics across the chapter.
   - About fifteen "so" connectors (5, 9, 13, 15, 17, 23, 29, 35, 39 ×3, 41, 45, 70). Most are his real reasoning, which the benchmark wants. Fix two: "so something had eaten here first" → "Something had eaten here first, and he lifted his head..." (15), and "So whatever did this had been here today." → "Whatever did this had been here today." (39).
   - The concession tag "anyway" appears three times: "drooling anyway" (15), "swallowed it anyway" (23), "scraped over the bone anyway" (25). Fix: "it scraped over the bone all the same" (25), or drop "anyway" from 25.
   - "kept going" appears twice (23, 45). Fix at 23: "so he ate until he couldn't fit in one more bite."
2. Would the author recognise it as the target voice? Yes. Every paragraph carries his attitude ("the stupid hide", "He wanted them to be cracks", "*And that thing just gets all of it?*"). No rejected shape from "Learned from the author" is present: no narrator quips, no ", which was" tags, no body part deciding for him, no gushing win thought, no composed thought in danger (*Please don't come back yet.* is a plea, not wit), and no "he'd".
3. Natural read aloud: yes. Paste-test nit: "He smelled it before he saw anything." (9) is a stock opener. Optional fix: "A raw, coppery smell came down the slope on the wind, like the blood from his split cheek, only so thick that he could taste it."

## Kept on purpose
- *Greedy bird. She's still got two left.* is a petty grudge aimed at something specific, as benchmark rule 12 asks.
- "Neither came." (47) is a plain beat that pays off the cough and the threat together.
- The closing line "stared at the empty line" is the ending the outline asked for, with a concrete new thing on the page.

VERDICT: PASS
