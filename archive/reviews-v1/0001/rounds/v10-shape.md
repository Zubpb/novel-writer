chapter-sha256: 5ebefc5a537ab9f64d1419470b135fde5158904787fac8e06cd4a25a0b08c88d

# Hunt: shape, chapters/arc-01/0001.md (round 9, text v10)

Read first: CLAUDE.md, bible/reference/shadow-slave-ch2.md, author-voice "Learned from the author", voice-examples.md section 2, no-ai-slop SKILL.md/eval.md, reviews/0001/merge-log.md, my round-8 report (v9-shape.md), r10.diff. Whole chapter re-read once.
Lines kept on purpose (merge log) not reopened: "Knees, wrists, chest.", "The doctors had said it would be soon.", "Humans didn't have tails...", the blurts, "Mum and Dad would know by now", "It never came."

## Round-8 flags

- L93 grief (MUST): FIXED. "Lily had still been holding his hand when the monitor stopped, and Mum and Dad would know by now. He thought about them getting that phone call, and his throat closed up." Each thing said once; "holding his hand" now used twice in the chapter (L17, L93).
- L39 "There was a shallow dip in the wall." (MUST): FIXED. Folded into the action ("scraped properly until he had worn a shallow dip into the wall").
- L107 skeleton fear (should): FIXED. "as he understood what he was looking at" gone; one flowing sentence carries the fear and the reason.
- L7 "either" chain (minor): FIXED.
- L99 "in case" (minor): FIXED, but the trim added a new flat closer (see below).

## Flags in v10

| id | line | quote | resembles | fix (replacement in the benchmark register) |
|---|---|---|---|---|
| 46.2 (MUST) | 99 | "Around him there was only stone and water." | New in r10. The exact shape I flagged as MUST at L39 last round: a short flat fact closing the paragraph ("Paragraph-ending punchlines (cadence)"; the "stoic point after point" rejection). It is also narrator report with nobody looking: he is licking a shell, he hasn't looked round, and it isn't even true, because the pale thing he walks to next is right there. | Fold it into his reasoning: "...and this time he licked it clean without gagging, then kept licking the bare shell long after the taste was gone, because when he finally lifted his head and looked round, there was nothing else in here to eat, only stone and water and something pale at the edge of the dark." Then L101: "He got up and wobbled towards it. Out there everything went dim..." (cuts "something pale he could just make out past the edge of the light", so no words are added overall). |
| 27.2 (MUST) | 55 | "...and a cracked little squeak of a laugh came out of him, until the cold made him stop." | New in r10. Stumbles aloud (no-ai-slop eval 11 / "Awkward phrasing: read it aloud"): a laugh "came out" once, then "until... made him stop" has nothing he was doing. Round 8 had this right. | "Luke lay there shaking and gulping down the cold air, and a cracked little squeak of a laugh kept coming out of him until he was shivering too hard to laugh." |
| 39.1 (should) | 81 | "...and for a second the grin slid right off his face." | New in r10. Stock phrase ("smile slid off his face"), the family the merge log already cleared ("Horror grabbed him", "racing heart"); also no grin was set up after the DRAGON blurt. | Give his real reaction in what he knows: "He turned his head to tell Lily, and found only the dark past the light, and for a second he missed her so much that he forgot to be happy about anything. Then he remembered it was a dream..." |
| 7.3 (minor) | 15 | "He tried to sit up and banged his head, and, more confused than scared, pushed out with his elbows..." | "and, ... ," comma sandwich trips when read aloud (eval 11). The state itself is right (benchmark: "more bewildered than panicked"). | "He tried to sit up and banged his head. More confused than scared, he pushed out with his elbows and knees and found walls on every side..." |
| 47.2 (minor) | 101 | "...past the edge of the light. Out there everything went dim, and with his eyes still dazzled from the light..." | "light" twice in two clauses (plus "patch of light" two paragraphs on). Read-aloud repetition. | If the L99 fix above is taken this goes away; otherwise "dazzled from the sunbeam". |

Checked and ok: every other changed line (L7, L39, L49, L59, L71, L93, L107). No em dashes, no not-X-but-Y, no body-part deciders, no quips, no new stacked short sentences. P3 and P15 now flow. Note for continuity (not a shape flag): L39 now completes the dip before L41 "It was slow work", a small backward step in time; reads fine. Word count 1,998.

sentences judged: 125, flagged: 5 (2 must-fix)

VERDICT: NOT PASS
