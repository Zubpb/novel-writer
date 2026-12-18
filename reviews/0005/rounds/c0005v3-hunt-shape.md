chapter-sha256: 2cd74e84f560697e6065caeb6bdb70f05eab9b141d5436f85fc0c6ea679187b9

# hunt-shape, chapter 0005, version c0005v3

Read: role file, shadow-slave-ch2 benchmark, voice-examples sections 2 and 3, bottom half of "Learned from the author", no-ai-slop SKILL.md and eval.md, the c0005v2 report, the merge log, then the whole chapter again. Ids are chapter file line numbers (one paragraph per line), .1/.2 for the sentence inside.

Paragraph check (`tools/paragraph_check.py`): **ok** (101 paragraphs, median 20, 85% at 25 words or fewer, max 35).

## Round 2 flags

| v2 id | status |
|---|---|
| 109 "Whatever the goat had done for his legs, it hadn't made them fast enough for one lizard." | fixed. L103 "He scowled down at his back legs." is a body beat with no verdict; L89's boast no longer has a built echo. |
| 160 "He had nearly bitten his own foot wrestling that beetle, and EXP hadn't twitched for any of it." | fixed. Folded into L150; the rule is now said once (L150 kill vs eat, L152 goat, L154 conclusion, L156 rough sum). "for any of it" tag gone. |
| note 127 "a proper fight, and a proper fight" | fixed (L121). |

Author's question ("When he licked his shoulder, though, the talon cuts were still open and wet and stinging as much as they had that morning"): that sentence is not in 0005 (checked the whole file). The nearest line, L210 "clawed at the dirt still caked down his side from that wall until his torn shoulder pulled", is an action with a body result, not a recap of the wound's state, so it is not the same shape.

## Flags

None must-fix.

## Notes (not must-fix)

| id | quote | resembles | fix type | concrete fix |
|---|---|---|---|---|
| 154.2 | "A beetle was one mouthful." | Short neat line closing a paragraph (Learned: neat verdicts), mild; it sits in a run of one-sentence reasoning paragraphs (150-156). L156 carries the same point with his attitude. | cut | "As far as he could tell, it came down to what he ate and how much of it." then L156 as is. |
| 97 | "That lizard had to be fast even for a lizard." | Faintly the wry past-tense tag family ("That was fine, probably"); here it reads as his face-saving excuse, which the benchmark allows (petty wrong conclusion), and L99 acts on it. | leave | leave |
| 192 | "for a few strides he let himself hope that was the end of them." | "let himself hope" is a stock phrase, mild. | show plainly | "He lost them in the grass, and for a few strides he hoped that was the end of them." |

Everything else is ok against the benchmark: reasoning on the page (L27-29, L87-89, L115, L129, L150-164, L184, L190, L216), the blurts each aimed at a specific thing (L5, L25, L51, L105, L146, L180, L188, L212), the beetle fight told by action, and the ending: L206 states the warm-wall fact plainly and lets the reader make the connection, then body (L208-210), one raw question, and a plain indecision line, no deep closer. No em dashes, no "not X but Y", no emphasis tags, no ", which was [verdict]" tags, no body part deciding (L208 is involuntary).

sentences judged: 117, flagged: 0

VERDICT: PASS
