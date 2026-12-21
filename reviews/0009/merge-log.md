# 0009 merge log

## Round 1 merge

Input: c0009v1 reports. NOT PASS: fun, stakes, continuity. Output: c0009v2 (1,997 story words; paragraph_check and check_numbers pass).

Must-fix:
- fun 1, "*Oh, I see. Pre-chewed. So the larder fattens up faster.*" three lines after the spoon beat: FIXED, cut. Heart wanted it kept but only asked that nothing more be added there; cutting satisfies both (refusal stays all action, the spoon beat isn't rushed past). Do not restore it.
- stakes 1, the opened goat lying five steps away all day while he starves: FIXED. In the evening scene the goat is gone: she ate it in the afternoon while he lay on his slab, horns and all; a dark patch and cracked bones left. "Her food, the only food going" now holds. No new bite (log unchanged).
- continuity 1, "Yesterday those had been 2.76, 2.95 and 2.53. He knew them by heart.": FIXED as "Last night, after the marmot, Strength had been 2.76. The other two had jumped as far." Only the number the reader saw is quoted; also clears series' "by heart" repeat. 0008 untouched.

Should-fix and optional:
- stakes 2 / continuity 2, torn toe missing in the holds: FIXED. Hold 2 "Good claw hooked under, and the heel of the bad foot"; the scouting line says "a claw"; hold 3 "claws in to the toe, the torn one too. It burned. He kept it there."
- continuity 3, bank geography: FIXED. Bank set once as "the earth bank beside the overhang"; the third root dives "into the foot of the bank"; the hole in the bank matches.
- Physics seam (merger's own catch, with natural's note on the deep root): she "shoved the ground behind him" yet the slab slid backwards into the hollow. FIXED: she pushes her snout into the earth under his chest, between him and the bank, and heaves; "Somewhere inside it the root gave with a crack."
- stakes 3, no fear at the end: FIXED, one body beat: "The three cuts in his shoulder throbbed when he thought of her."
- stakes 4 (thirst at dawn) + reader-sim 2 (how he finds the hawk): FIXED in the last line: "Water first. Then up, to where the cloud sat on the mountain."
- natural 8, why "the strongest thing": FIXED: "The goat on the grass had paid more than everything else put together. Bigger things paid more."
- fun should-fix, "It was petty. He knew it was petty." vs meaning (keep) and the outline beat ("petty and he knows it"): resolved by moving it into his head: "*It's petty. I know it's petty.*" Owned by him, not the narrator.
- natural 3 / pov 2, "For twenty years someone else had held the spoon": FIXED to "For years".
- reader-sim 3 / pace P73 / meaning / foreshadow, "She had never once hurt him..." double with "He noticed that, and didn't think about it.": FIXED by cutting the never-hurt sentences (wrong next to the torn shoulder anyway) and the slab line "He sat on his slab of dirt and looked at her..."; kept "He noticed that" so the job is done once. Foreshadow's optional cut of "He noticed that" REJECTED for that reason.
- heart 1, quiet aftermath after eating: FIXED, "He stayed facing the rock for a while after it was gone."
- pace P88 / shape, "He looked at it again. Still 3.40.": FIXED, cut. Also trimmed for length: "He stared at it." before "It steamed at him.", the fork sentence, the 0.80 rumination, "Branches creaked."
- reader-sim 1, shorten the second root hold: REJECTED. Series, shape and natural all pass the three holds as an escalating contest; the second hold is the "like a fish" beat.
- series: shoulder cuts torn a fourth chapter running: kept here (cost of hold 3); note for 0010 to hurt him somewhere new or let the molt deal with them.
- reader-sim 4, stale 0004 summary (150 vs 1.50): not a chapter fix; flag for bookkeeping.

## Round 2 merge

Input: c0009v2 reports. NOT PASS: continuity only. Output: c0009v3 (1,992 story words; paragraph_check and check_numbers pass). No round 1 fix undone.

Must-fix:
- continuity 1, where the lump is (on the fork of the branch, yet "in the middle of the hollow, next to the lump"): FIXED. After hold 1 "She set him down at the foot of the branch, under the lump."; after hold 2 "put them both down under the lump's branch." The lump never leaves the branch, so the evening "climbed up to it" stands.

Should-fix and small:
- continuity 2, a root "as thick as his body" that he bites across: FIXED, "as thick as his neck". It still dives deep at a slant, which is what makes it the better hold.
- continuity 3, "Last night, after the marmot": FIXED to "Yesterday" (he ate it in daylight). Round 1's fix (quote only the 2.76 the reader saw) is kept.
- continuity 4 / meaning / pov / progression / series / reader-sim 2, "The other two had jumped as far" (+0.48 vs +0.64): FIXED, "nearly as far". Kept the 2.70 first-sight line (shape and progression pass it as the long-run comparison), so reader-sim's suggestion to drop one comparison is REJECTED.
- continuity 5, hole "the shape of him" after a doormat slab: FIXED, "a raw square hole in the bank".
- stakes 1 (should fix), why he ignores the open goat all morning: FIXED with one clause, "his belly still tight with marmot", where she opens it. The evening "The goat was gone" now lands as the cost. Paid for by cutting "Dark and knobbly and old." and "nice and slow,".
- stakes 2 (optional), a body beat testing the shoulder at the end: REJECTED, word budget at the top, and series already flags the shoulder as over-mentioned (cuts throb once at the end; leave it).
- fun optional, cut "like a statue being delivered": REJECTED, it is the comic payoff of the contest and fun itself left it to the author.
- reader-sim 1 (shorten hold 2): REJECTED again, same reason as round 1.
- reader-sim 3, her leaving at dawn reads convenient: REJECTED for this chapter; "Her head came round and looked at him for a long moment" already gives the beat, and adding why would invent her motive outside his head.
- reader-sim 4 (0004 summary scale): bookkeeping, not a chapter fix; still open.

## Revision: Two fixes. (A) The growth numbers were rebalanced: replace every system line with the exact current engine output (python3 tools/stats.py log --chapter 0009 for notices; python3 tools/stats.py sheet --after 0009 with --only for a partial sheet, or the right point between events), and fix every prose sentence that quotes or implies a number or ratio so it matches. Never repeat a system number in the narration (python3 tools/check_numbers.py must pass). (B) The author got the ick from: 'Then the other number caught up with him. / The first goat had given him 1.50. This one gave 0.80. Same kind of goat, nearly half.' Cut those lines and give the comparison through his reaction only, never by restating the numbers. Then apply .claude/skills/author-voice/tells-check.md to the whole chapter: no drum-roll fragments, stacked one-liners, announced feelings or recaps. Before editing, copy the chapter to reviews/0009/rounds/old/pre-revise.md; afterwards write diff -u reviews/0009/rounds/old/pre-revise.md chapters/arc-01/0009.md > reviews/0009/rounds/c0009v1.diff. Change nothing else in the story.
