chapter-sha256: 38eec1d3d87593438ef1fa445d14e158016c03d9ff8427b7d8fb91c5f33eef64

# hunt-shape, c0003v2

Read: bible/reference/shadow-slave-ch2.md (benchmark, in full), voice-examples.md sections 2-3, author-voice "Learned from the author", no-ai-slop SKILL.md + eval.md, outline 0003, my c0003v1 report, merge log, c0003v2.diff. Then the whole chapter again.
Line ids are file line numbers (paragraph), .N = sentence within it.

Paragraph check (`tools/paragraph_check.py`): ok (96 paragraphs, median 20, 68% at <=25 words, max 45).

## Earlier flags

| v1 flag | status |
|---|---|
| L15 + L21 landing lines in the view | FIXED. L15 is one paragraph (fact, then the land going down). L19 now ends on his own search, "he couldn't find a straight line anywhere", not a neat fact; no emphasis tag. |
| L185-L191 injury inventory, four one-fact paragraphs | FIXED. L183 is one flowing paragraph, no "went over what hurt" announcement; L181 puts fear first. |
| L33.2 "wobbling" trailing tag (minor) | FIXED, L29.2 "and wobbled." |
| L23 "in case he had missed it" (minor) | FIXED, cut. |
| L181.2 "She didn't follow, though." (minor) | FIXED, folded into L179. |

## New text checked

- L63-L67 bird-mess slip: event, cause, pain in order; not choreography, not a composed thought in danger. ok.
- L131.2 "It stayed down." then *Oh. My legs stopped shaking.*: plain one-line beat like the benchmark's "Nothing happened."; answers the wait. ok.
- L137, L147 "wrenched", L179, L181, L197 ending: no tags, no kicker, no quip. ok.

## Must fix

None.

## Minor (fix if cheap)

| id | quote | resembles | fix type | concrete replacement |
|---|---|---|---|---|
| L57 / L61 / L63 | "the torn toe" three times in four paragraphs (L65 "the toe" a fourth) | no-ai-slop robotic rhythm / repeated phrase | cut one | L63: "Halfway along, the rock under his front feet went white and slick with old bird mess, and the bad foot skated on it." |
| L13.2 | "He had always thought pictures of places like this were edited." | Paragraph-ending punchlines (cadence), mild: now a short neat closer after the waterfall | optional; kept by every earlier round as his attitude | leave, or join to the next view paragraph so it doesn't close one |

Checked and kept (not flagged): L75 (approved fix shape), L103 "because he was not losing a drop of this one" (his attitude), L107 (author's line), L133 (approved line), L41 (approved shape), L43-L45 (his sulk at the count, not a built contrast), L165 spit beat (event makes the joke), L187-L195 (reasoning on the page, benchmark-style), blurts L21/L55/L85/L151/L185 (aimed at what is in front of him). No em dashes, no banned words, no "it's not X, it's Y", no narrator quips or ", which was" tags, no body-part deciders, no "he'd".

sentences judged: 113, flagged: 2 (0 must-fix, 2 minor)

VERDICT: PASS
