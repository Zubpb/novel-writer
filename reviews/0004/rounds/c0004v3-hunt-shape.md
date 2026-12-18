chapter-sha256: e8fc7b74ca8a9931b911cdf16ccab2b4ef2eeb05bbf73aac9cbd4528340f849e

# hunt-shape, c0004v3

Read: role file, benchmark (shadow-slave-ch2) in full, voice-examples s2/s3, author-voice "Learned" (bottom half), no-ai-slop SKILL + eval, the chapter, outline, merge log, my c0004v1 report (no c0004v2-hunt-shape was written; the merge log says the agent crashed).
Sentence ids are by text line number (almost every paragraph is one sentence).

Paragraph check: `python3 tools/paragraph_check.py` -> paragraphs: 88, median 19.5, mean 19, <=25 words 75%, max 34. **ok.**

## Earlier flags (c0004v1)

- 131 "It wouldn't even have to chase him." as a landing line: FIXED, folded into l.133 as one reasoning sentence.
- 127 "He was too scared to move." label: FIXED, now "He didn't climb out of the toe mark." (l.129), an action.
- v1 rhythm note (joins 81+83 etc.): taken where the merge log says; paragraph_check still passes.

## Flags

None must-fix.

## Nits (optional)

| id | quote | resembles | fix |
|---|---|---|---|
| 119-129 | six paragraphs in a row open "He had / He was / He had / He was / He looked / He didn't" | no-ai-slop robotic rhythm (repeated sentence shapes) | vary one opener mid-run, e.g. l.127: "When he looked round for the next print, the grass everywhere else had sprung back up, and there was no telling where the thing was now." |
| 145 | "It didn't come, and he was too scared to stop and wonder why." | spelled-out implication / interpretive metadiscourse: the clause points the reader at the significance; the outline's heart beat asks for "one action, no comment" | "It didn't come, so he kept going." (round 1's line) |

## Checked and ok

- 3 "because last night his eyes had at least worked", 101 "So... he was pretty sure", 35 "Still,": benchmark-style reasoning with attitude.
- 19 the bird grudge, 39 "the stupid hide", 55 "he really did not want to", 155 "It bugged him": his attitude in the narration, as the benchmark does.
- 117 ", which meant whatever did this had been here today": his deduction, not a verdict tag.
- 125 "all the warmth from the goat went out of him": decided keep in rounds 1-2; not reflagged.
- 147 "his legs kept landing under him instead of folding": legs are subject but don't decide; decided keep.
- 85 rubbing the shoulder on the rib "before he remembered what was on it": implication left to the reader, not spelled out.
- No em dashes, no "it's not X, it's Y", no emphasis tags, no body-part deciders, no ", which was [verdict]" tags, no stacked fragments, no quip thoughts. Five italic thoughts, all raw reactions aimed at what is in front of him; none of a rejected shape. Short paragraph closers (45, 129, 165) are spread out, not three together.

sentences judged: 93, flagged: 0 (2 nits)

VERDICT: PASS
