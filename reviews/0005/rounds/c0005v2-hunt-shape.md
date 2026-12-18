chapter-sha256: 3c37c94cbe259bc3d375d7d74b9e975d1a71d3ce04fb8c395e01cd1aea6b1174

# hunt-shape, chapter 0005, version c0005v2

Read: shadow-slave-ch2 benchmark in full, voice-examples sections 2 and 3, the bottom half of "Learned from the author", no-ai-slop SKILL.md and eval.md, the round 1 report, the merge log and the v2 diff, then the whole chapter again. Ids are chapter file line numbers (one paragraph per line), .1/.2 for the sentence inside.

Paragraph check (`tools/paragraph_check.py`): **ok** (105 paragraphs, median 18, 87% at 25 words or fewer, max 34).

## Round 1 flags

| v1 id | status |
|---|---|
| 174 "Lions in nature videos..." | fixed (L170: no media citation, keeps his everyday logic) |
| 166 "The stupid sheet was even fair about it..." | fixed (cut; L154 action instead) |
| 168 "That was a hundred and fifty beetles for one goat..." | fixed (L164 is narration of his rough sum, not a quotable verdict) |
| 162.2 "So the work didn't count, and neither did the kill." | sentence cut, but the same restatement has moved to L160 (see flag below) |
| 220 recap at the peak | fixed (L216-218 body beats) |
| notes 19/55, 69/79, 73 | fixed |

## Flags

| id | quote | resembles | fix type | concrete fix |
|---|---|---|---|---|
| 109 | "Whatever the goat had done for his legs, it hadn't made them fast enough for one lizard." | Spelled-out implication: the escaped lizard (L99-101) and "It said 300, the same as all night" (L107) already made the point, and this line names it. It also echoes L95's "easily fast enough for one lizard" as a built callback closer (the "which was ridiculous, because he didn't have a tail" family; "short neat line closing a paragraph"). | cut | Cut L109 so *Then why did I feel fast?!* follows L107 directly. If the speed logic still needs a hinge (natural/continuity's point), put it in L107 without the echo: "It said 300, the same as all night." stays as is, and L105 already carries his wrong expectation. |
| 160 | "He had nearly bitten his own foot wrestling that beetle, and EXP hadn't twitched for any of it." | The round 1 flag 162.2 relocated: L156.1 already says "The kill had got him nothing", and the kill was the wrestling. Same point twice in a five-paragraph reasoning run is the "point after point" shape plus a restatement. | cut, merge the one new detail | Cut L160 and make L156: "He had nearly bitten his own foot killing that beetle and EXP hadn't twitched, but eating it had got him a point." Then L158, L162, L164 as they are. |

## Notes (not must-fix)

| id | quote | resembles | fix type |
|---|---|---|---|
| 127 | "That had been a proper fight, and a proper fight had to be worth something." | The repeated "a proper fight" is a built rhetorical turn, mildly. The v1 "so it had to be worth something" read plainer. | "That had been a proper fight, so it had to be worth something." |
| 9 | "In those games you got your screen somewhere safe, not jammed under a tree..." | Rule-then-his-worse-version contrast, now one sentence. Benchmark-shaped ("Starting out as a powerless slave..."), so leave it. | leave |
| 37 | "Hitting that number was the best part of any game." | Neat generalising closer, mild; benchmark "Usually..." reasoning covers it. | leave |

Everything else is ok against the benchmark: the reasoning on the page (L27-29, L41, L95, L121, L162-172, L192, L198), the blurts, the beetle fight, and the dread run from L180 to the end, which now ends on his body and a plain indecision line, not a deep closer. No em dashes, no "not X but Y", no emphasis tags, no body part deciding (L216 is involuntary, allowed).

sentences judged: 118, flagged: 2

VERDICT: NOT PASS
