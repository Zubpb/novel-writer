chapter-sha256: 7b24933e84fd49f2750127701ebfc3098626ddc1e4926589f10ef4b59f273342

# hunt-shape, c0003v1

Read: bible/reference/shadow-slave-ch2.md (benchmark), voice-examples.md sections 2-3, author-voice "Learned from the author", no-ai-slop SKILL.md + eval.md, outline 0003.
Line ids are file line numbers (paragraph), .N = sentence within it.

Paragraph check (`tools/paragraph_check.py`): ok (100 paragraphs, median 18 words, max 38).

## Must fix

| id | quote | resembles | fix type | concrete replacement |
|---|---|---|---|---|
| L15 + L21 | "Nothing out there was as high as he was." / "There were forests and cliffs and cloud, and no straight lines." | Paragraph-ending punchlines (cadence): "He'd never been higher than the fourth floor." / "Flying would make all of this easy. He couldn't fly."; two short neat landing paragraphs inside six lines, and the view passage (L9-L23) reads one fact per paragraph ("Stoic point after point", the worst failure per role file) | cut / fold into flowing sentences | L15+L17 become one: "Nothing out there was as high as he was. Wherever he looked the land only went down from him, plateau after plateau, until the furthest were half sunk in the cloud and after them there was only haze." L21+L23 become one: "There were forests and cliffs and cloud, and he went over all of it from one end to the other and then a second time more slowly, and there wasn't a single straight line anywhere." |
| L185-L191 | "When he could breathe again, he went over what hurt. / The shoulder was the worst: three long talon cuts... / His cheek was split open... / His ribs caught on every breath..." | "Stoic point after point (0001 rewrite)": an injury inventory, one fact per paragraph, a report not a person; also no-ai-slop "robotic rhythm" (four same-shaped paragraphs in a row) | show it plainly in one flowing paragraph | "When he could breathe again, he went over what hurt. The shoulder was the worst, three long talon cuts through the scales that burned whenever he moved, but his cheek was split open too, so he kept swallowing his own blood, and his ribs caught on every breath, and under all of it the torn claw was still throbbing." |

## Minor (fix if cheap)

| id | quote | resembles | fix type | concrete replacement |
|---|---|---|---|---|
| L33.2 | "They opened halfway this time, wobbling." | Tacked-on trailing tag ("slowly and badly") | show the action plainly | "They opened halfway this time and wobbled." |
| L23 | "...and a second time more slowly, in case he had missed it." | Clause explaining motive after the action already showed it (spelled-out implication) | cut | "He went over it from one end to the other, and a second time more slowly." (or use the L21+L23 merge above) |
| L181.2 | "She didn't follow, though." | Short neat closer after a short line ("It was a long way. But it wasn't straight down.") | fold in | "If she came down now, he was finished, but she stayed on the edge, and after a while she folded her wings and went back into the crack to sit on her eggs." (replaces L181+L183) |

Checked and kept (not flagged): L111 (author's line), L137 (approved line), L79/L81 (approved fix shape), L205 (approved fix shape), L107 "because he was not losing a drop of this one" (his attitude, not a wink), L195-L197 (reasoning on the page, benchmark-style), L25/L155/L193 blurts (aimed at what is in front of him, sized to the moment), L169 spit beat (event makes the joke, no tag). No em dashes, no banned words, no "it's not X, it's Y", no narrator quips, no body-part deciders found.

sentences judged: 111, flagged: 8 (2 must-fix groups covering 6 sentences, 3 minor)

VERDICT: NOT PASS
