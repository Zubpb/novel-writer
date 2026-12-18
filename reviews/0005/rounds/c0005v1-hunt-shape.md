chapter-sha256: 2fc0bfed7c8a59bfa955b287c4e94776e8275f1efb766bddf064c1d8c1154c30

# hunt-shape, chapter 0005, version c0005v1

Read: shadow-slave-ch2 benchmark, voice-examples sections 2 and 3, the bottom half of "Learned from the author", no-ai-slop SKILL.md and eval.md, the outline, and the chapter. Ids are chapter file line numbers (each paragraph is one line), with .1/.2 for the sentence inside it.

Paragraph check (`tools/paragraph_check.py`): **ok** (106 paragraphs, median 20 words, max 31).

Most of the chapter sits well next to the benchmark. The reasoning on the page (L33-37, L115, L129, L135, L194), the blurts (L7, L31, L61, L119, L156, L190, L198), the beetle comedy (L125-141) and the creeping-dread run (L180-212) are fine. The flags cluster in the beetle maths (L158-168) and the walk back (L172-174), plus one spelled-out line near the end.

## Flags

| id | quote | resembles | fix type | concrete fix |
|---|---|---|---|---|
| 174 | "Lions in nature videos slept for a day after a big kill, so he figured he had until the afternoon." | The "nature programmes / in videos" tic: rejected "He'd seen eagles on nature programmes twice its size", "the way cats came down trees in videos", and the "in the books" boomer citation. He cites media for an ordinary guess. | give his real reasoning | Fold into L172: "The thing with the four-toed foot would be back for it, but it had eaten its fill yesterday, and anything that ate that much would want to sleep it off. He figured he had until the afternoon." |
| 166 | "The stupid sheet was even fair about it, and somehow that made him angrier than the one point had." | Narrator explaining his feeling with an ironic twist ("somehow that made him angrier"), the built-turn shape of the rejected mini-essays and "Narrator explaining his body". The fairness is also the narrator's verdict, not something he would think. | cut, or give his real reaction | Cut. Or make it a blurt aimed at the sheet: "*So you're keeping score and you're not even cheating?*" |
| 168 | "That was a hundred and fifty beetles for one goat, weeks of wrestling bugs to get what one heart had handed him in an afternoon." | Neat, quotable summing-up verdict: the rejected "*A whole night for seven ledges.*" / "*A hand's width. That counts.*". It closes a six-paragraph run of tidy conclusions. | give his real reaction, rough | Make it his own rough sum: "*A hundred and fifty of these? For one goat?*" Then go straight to L170. |
| 162.2 | "So the work didn't count, and neither did the kill." | A neat closer that restates L158.1 ("the kill had got him nothing"). This is "point after point" plus a closer that repeats the point. | cut | Cut 162.2 and keep 162.1: "He had nearly bitten his own foot wrestling that beetle, and it hadn't made any difference." |
| 220 | "Something that size had come along his trail in the dark, lain down right there and got up again, and he hadn't heard a thing." | Spelled-out implication: it restates what L214-218 already made the reader see (the curve against the dirt wall, his back pressed warm against it). Same family as "...which was ridiculous, because he didn't have a tail." | cut, keep only the new part | Cut it, and join the one new fact to L218: "He had slept all night with his back pressed warm against it, and he hadn't heard a thing." Then L222 follows. |

## Notes (not must-fix)

| id | quote | resembles | fix type |
|---|---|---|---|
| 15-17 | "In the games, you got your screen somewhere safe... He had got his jammed under a tree..." | A set-up contrast (rule, then his worse version), close to the built mini-essay. The benchmark does a similar contrast ("Starting out as a powerless slave..."), so this is borderline. | Leave it, or merge 15 and 17 into one sentence so it reads less like a set-up and payoff. |
| 19 / 55 | "...he wanted to know." / "...he wanted to know which one, and which way." | The same paragraph-closing shape, used twice. | Change one: L55 could be "If any of them moved, he would know." |
| 69 / 79 | "only when ... did he let his breath out" / "Only then did he get round to his shoulder." | The same inversion twice within ten lines. | Change L79 to "After that he looked at his shoulder." |
| 73 | "the next thing he knew it was dark" | Stock phrase, mild. | Optional: "When he woke it was dark". |

sentences judged: 125, flagged: 5

VERDICT: NOT PASS
