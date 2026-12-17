chapter-sha256: 9165a558d9a0d604064fa2937f534b10800a164cd8194913af028a2c1f4dfc4a

# Line hunter: shape, chapter 0004 "Leftovers", version c0004v3

Read: the context.py checker list in order (the benchmark shadow-slave-ch2.md in full, the rulebook with its line checks and tics, "Learned from the author", voice-examples section 2, no-ai-slop and its eval, the outline, mc.md, foster-mother.md, chapters 1-3), my v2 report and the merge log. Sentence ids are line.sentence by `cat -n` line. Lint: only long flowing sentences (allowed by the benchmark).

## My v2 flags

- 13.3 stomach "dragged his eyes back to the hole" (MUST-FIX): FIXED. "...ready to bolt, but nothing moved out there. Then his stomach cramped hard enough to curl him up, and he looked back at the hole." He does the looking; fear first, then the need. "ready to bolt" now appears once (l.13 only).
- 13.5 "anyway" turning on no stated cost: FIXED. "It stank and crawled with flies, and he was drooling anyway." The cost is in the same sentence (rule 10).
- 17.4-17.5 drumroll plus short flat line: FIXED. "The taste came through a second later, salty and rich, and he liked it." One flowing sentence.
- 11.2 "the same... the same": rejected in the merge log on purpose (series); not re-raised.
- 65.4 "the top was as far as he got": FIXED. "In the end he started reading from the top. Next to Name there were two dashes and nothing else, so he waited in case it was still loading..." His gamer word, no turned echo.

## Full re-read of v3 (every sentence judged)

No must-fix. No narrator quips, no ", which was" tags, no "of course", no body part deciding, no composed thought in danger (*Please don't come back yet.* is a plea, not wit), no em dashes, no "he'd" in the narration, no stacked fragments, no emphasis tags. Thoughts: five, each aimed at the thing in front of him (*That's a goat?!*, *Why is this good?!*, *Oh, shit.*, *Please don't come back yet.*, *Where's my name?!*), never two events in a row closing on a thought. Tics: "Still," hinge 1 (l.11; l.29 "Still watching" is not the hinge), "pretty sure" 1, "Suddenly"/"Indeed"/"Usually" 0.

| id | quote | resembles | fix type | concrete replacement | weight |
|---|---|---|---|---|---|
| whole chapter | 12 result clauses built "X, so he/it Y" (l.5, 7, 11, 15, 21, 27, 31, 35 x2, 37, 41, 65 x2) | Robotic rhythm, repeated sentence shape (no-ai-slop "Robotic rhythm"; rulebook tics: a rule applied in every paragraph becomes the metronome). The benchmark uses "So" once. Each line is fine alone; together the reasoning link reads like a formula. | show the action plainly (vary 3 of them; keep l.41 "It didn't come, so he kept going." which is the outline's heart line) | l.5: "Back in the egg, the ache had drained out of his arms on its own, and he had half expected this body to have fixed itself by now." / l.35: "It looked too big to be real, and he reached out and set his front foot inside the mark of one toe." / l.65: "Next to Name there were two dashes and nothing else, and he waited in case it was still loading, but nothing came up after them." | should-fix |
| 45.3 | "While he was checking, the warmth came back up through him, stronger than it had been while he was eating, until..." | Robotic symmetry, "while he was... while he was" in one sentence (no-ai-slop final read) | show the action plainly | "Partway through, the warmth came back up through him, stronger than it had been while he was eating, until he was hot all the way through and shaking with it." | nit |
| 43.3 | "...and that the thing with that foot was going to come back and crunch up the lot, hide and all." | Third "come back" in seven lines (37.2 "so it was coming back", 39 *Please don't come back yet.*), so the grudge sentence echoes the fear beat's wording | show the action plainly | "...and that the thing with that foot was going to turn up again and crunch up the lot, hide and all." | nit |
| 41.3 | "Every few strides he looked back over his shoulder at the slope behind him." | "back... behind" says the direction twice (no-ai-slop: every word earns its place); also one of 17 "back"s | cut | "Every few strides he looked over his shoulder at the slope behind him." | nit |

Checked and kept: 3.1 "worse than the dark, because last night his eyes had at least worked" (his reasoning with attitude, not a joke explained); 7.5 "Nothing alive would let flies do that, so he crept closer." (rule 1 reasoning tied to action); 21.3 "the last meal on this mountain had nearly got him killed by a bird" (his reason for overeating, not a quip); 23.1-23.2 the ribs gap (physical comedy by order of events, rule 10, no wink); 27.5-27.7 gamer reflex once, raw, "pretty sure", the rough question in narration; 31.4 "He wanted them to be cracks..." (rule 9 model); 35.5 "all the warmth from the goat went out of him" (merge-log keep); 37.1 "He was too scared to move." (plain feeling word after its cause, rule 6, then reasoning, not point after point); 37.3-37.4 his read of how bad it is; 41.2 "without waiting for them" (he acts against his legs; the legs don't decide); 45.5 "There were more of them this time, and they stayed." (plain fact, not a landing line; the paragraph's one short closer); 65.1-65.3 two tests then the dizziness theory dropped in his own reasoning (rule 15 retries, rule 1).

sentences judged: 88, flagged: 4 (0 must-fix)

VERDICT: PASS
