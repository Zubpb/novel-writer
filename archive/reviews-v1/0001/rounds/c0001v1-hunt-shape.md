chapter-sha256: 873cabaa14e1a2998c0f5bc983e2afee74f3629394a1579a0094732feb2d15f1

# hunt-shape, chapter 0001, version c0001v1

Read: hunter-shape.md, bible/reference/shadow-slave-ch2.md (full), bible/voice-examples.md, author-voice "Learned from the author", no-ai-slop SKILL.md + eval.md, the chapter, outline, mc.md.
Ids are file line numbers (each paragraph is one line), plus sentence number within the paragraph.

Paragraph length: `python3 tools/paragraph_check.py` -> "paragraphs: ok" (104 paragraphs, median 20 words, max 40). Pass.

## Flags

| id | quote | resembles | fix type | concrete replacement |
|---|---|---|---|---|
| L139.1 + L141.1 (MUST FIX) | "He had scales, claws and a tail, and he had come out of a shell. / The old man in the next bed had told enough stories for Luke to know what that added up to." | Rejected neat syllogism "*Birds live in nests. Nests have eggs.*" (voice-examples s.2, "Neat verdict thoughts"), done in narration; and "Spelling out what the reader already gets" (author: AI "can't make that implication happen in the reader's brain without saying it"). The reflection (L133-135) and the shell look (L137) already make the reader get there; the narrator then tallies the evidence and announces that it "adds up". | cut / show the action plainly | Cut L139. Replace L141 with: "It was the face from the old man's stories." (keeps the T12 plant; the thrash and *I'm a dragon?!* follow unchanged). |
| L77.2 + L79.1 (should fix) | "Usually, that kind of tired pinned him to the bed for days. / This time the ache drained away while he lay there, ..." | Robotic rhythm / repeated sentence shape (no-ai-slop "Robotic rhythm"; author's "metronome", "like a program wrote this using a specific algorithm"). Third use of the same old-illness-expected / "this time" it doesn't happen template (L9-11 "Every morning... This morning", L53-55 "The ache never came... Usually,", L77-79 "Usually... This time"). Each is fine alone; the third one with the same "Usually," / "This time" frame reads as a formula. | show the action plainly | Merge L77-79 into one: "When his arms gave out, he stopped and lay there waiting to be flattened for days, but the ache drained away while he waited, and he flexed his arms in the dark, suspicious of it, before he went back to work." |

Watched but not flagged (benchmark-allowed or tied to no rejected example): L5 "because it always did" (his reasoning), L57 and L165 dream reasoning ("pretty sure" is the benchmark shape), L73.2 "they scraped a lot better than fingernails" (reasoning that drives the next action, not a tag), L147.2 / L157 / L187 short closers (real impacts, spaced out), L175 "because it had hurt the way the bad mornings used to hurt" (needed bridge to L177), L213.3 "He had spent hours kicking and squeaking and laughing right next to that thing" (his fear reasoning, not a wink). No em dashes, no banned words, no "it's not X, it's Y", no body-part deciders, no ", which was [verdict]" tags. L119 matches the author-approved fix.

sentences judged: 134, flagged: 3 (one must-fix pair, one should-fix)

VERDICT: NOT PASS
