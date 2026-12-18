chapter-sha256: beab842504d5c0b6b7d6eafb5924e023b277238b5f18f13c0b091b2980994760

# hunt-shape, c0004v1

Benchmark read (shadow-slave-ch2), voice-examples s2/s3, author-voice "Learned" (bottom half), no-ai-slop SKILL + eval.
Sentence ids are by text line number (each paragraph here is one or two sentences).

Paragraph check: `python3 tools/paragraph_check.py` -> paragraphs: 87, median 20, mean 19, <=25 words 77%, max 38. **ok.**

## Flags

| id | quote | resembles | fix type |
|---|---|---|---|
| 131 | "It wouldn't even have to chase him." | Paragraph-ending punchlines (cadence): a short neat landing line, and it sits in a run of three tidy conclusion lines (129, 131, 133) right where he is supposed to be too scared to think straight; also "No composed thoughts while he's in danger". | cut; fold into 133: "Next to that footprint he was smaller than the scraps, and it wouldn't even have to chase him; it would swallow him along with them without noticing." (or simply cut 131) |
| 127 | "He was too scared to move." | Spelled-out implication: 137 ("He tried to run, and his legs only shook under him.") already shows it, so the label is said twice. | cut 127, or give his real reaction plainly: "He stood there with his foot still in the toe print." |

## Notes (not must-fix)

- Rhythm: every paragraph is now one sentence (sometimes two). The author's complaint was paragraphs too long next to Shadow Slave, and this fixes that, but Shadow Slave's paragraphs are usually 2-4 sentences with a one-line blurt between them. A full chapter of one-sentence paragraphs starts to read as a list. A few natural joins would sit closer to the benchmark, e.g. 81+83 ("The gap between the ribs had been easy on the way in, but backing out he sucked his stomach in and it still scraped over the bone." ), 89+91, 141+143, 185+187. Keep each under the paragraph_check limit.
- 17 "while that stupid bird sat up there on her two eggs": trailing clause, but it is his grudge in the narration (benchmark allows it). ok. Two eggs matches 0003.
- Thought count is low for the benchmark (5 italic thoughts + one free-indirect question in ~1,700 words). The thoughts role owns this; none of the five is a rejected shape.
- No em dashes, no "it's not X, it's Y", no emphasis tags, no body-part deciders, no ", which was [verdict]" tags found.

sentences judged: 92, flagged: 2

VERDICT: PASS
