chapter-sha256: 8bab848e20922a7284b8823d4ac41087809ad55942487e4fd59f256993f5d015

# hunt-shape, c0002v2

Read first: bible/reference/shadow-slave-ch2.md, bible/voice-examples.md section 2 and 3, author-voice SKILL.md "Learned from the author", no-ai-slop SKILL.md and eval.md, the round 1 report and merge log, c0002v2.diff.
Numbering: paragraph.sentence, body paragraphs only (title and `---` not counted). Approved passages (cave mouth, "Then he turned round...", "He squeezed into a dip...") not judged.

## Round 1 flags

| round 1 flag | status |
|---|---|
| "That scared him more than the skull had." (fake-drama closer) | fixed: replaced with a concrete fear, "He lay rigid and listened past the ribs for anything that might have heard it, and he didn't dare swallow." No longer a neat closer. |
| "*Shut up. Shut up!*" (stacked TikTok repeat) | fixed: "*Shut up!*" |
| "...because touching it hurt worse than the cold." (explaining because-clause) | fixed: cut; the cramp line replaces it. |
| "It had almost certainly laid it, and he was glad it was dead." (verdict closer with no cause) | fixed: the gladness now has its cause ("With teeth like those, though...") and ends on an action ("and he kept well back from its head"). |
| minor: "where there was grass there were usually things eating it" | fixed |
| minor: "for a second he thought this might not be so bad" | fixed |

## Must fix

None.

## Minor (not blocking)

| id | quote | resembles | fix type | replacement |
|---|---|---|---|---|
| 99.1 | "...waited for the damn sun to come up, so he could go down and find whatever was grazing on that grass." | Callback ending (rejected "Poetic callback endings": it echoes 63.1 "grazing on it") plus a tidy-plan tail ("*Out first. Then food.*" family); it blunts the approved-style landing on "the damn sun" by spelling out a want the reader already has | cut | "How long were nights up here, anyway? He kept his eyes on the cloud and waited for the damn sun to come up." (or keep the goal but without the echo: "...so he could go down and look for something to eat.") |
| 14.1 | "With teeth like those, though, he was glad it was dead, and he kept well back from its head." | Repeats "teeth" from 12.1 two lines up (synonym/echo; point-after-point run 11-14 of one-line paragraphs) | show plainly | "He was glad it was dead, though, and he kept well back from its head." |
| 97.1 / 98.1 | "so he lay there shaking." / "...curled tighter until it let go." | 97.1 restates 96.2 "He shivered so hard his teeth clicked" (spelled-out rule: restating what the previous line showed); "until it let go" repeats 54.1 word for word | cut / reword | "He couldn't sleep, and he didn't have the strength to move." / "Every so often the cramp came round again, and he curled tighter and waited it out." |
| 70.1 / 71.1 | "...before he made himself look for the next one." / "The next ledge was further down..." | Word echo across the paragraph break | reword | "...before he made himself look for the next one." / "It was further down, and the rock between them bulged out..." |

Not flagged on purpose: "His own were useless little things next to those." (his attitude, passed rounds 10-12); "No wonder he was frozen." (benchmark reasoning); "for a second he forgot the cold and grinned" (a plain, true reaction, then the cold returns); "and he was not putting his head over that edge again" (attitude in narration, benchmark shape); "*Moss? I can't keep down moss?!*", "*Shit!*", "*Holy shit.*" (loud blurts at real peaks); "It was as cold as the rest of him." (plain fact after a test, passed earlier rounds). No em dashes, no banned words, no ", which was" tags, no body part deciding.

Paragraph check (`tools/paragraph_check.py`): 99 paragraphs, median 19, 78% at 25 words or fewer, max 66: ok.

sentences judged: 118, flagged: 6 (0 must-fix, 6 minor)

VERDICT: PASS
