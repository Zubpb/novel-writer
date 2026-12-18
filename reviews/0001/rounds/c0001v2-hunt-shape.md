chapter-sha256: 052080b9a5bba4784e583be0a6ac1a59bc8a04bed7119e053e005c416c281200

# hunt-shape, chapter 0001, version c0001v2

Read: hunter-shape.md, bible/reference/shadow-slave-ch2.md (full), bible/voice-examples.md, author-voice "Learned from the author" (bottom half), no-ai-slop SKILL.md + eval.md, the chapter, the c0001v1 hunt-shape report, merge log, c0001v2.diff.
Ids are file line numbers (each paragraph is one line), plus sentence number within the paragraph.

Paragraph length: `python3 tools/paragraph_check.py` -> "paragraphs: 101, median 20, mean 20, <=25 words 77%, max 44 / paragraphs: ok". Pass.

## Earlier flags (c0001v1)

- L139.1 + L141.1 dragon tally (must-fix): FIXED. Both narrator lines cut; L137 now runs straight from the shell look into the thrash, and *I'm a dragon?!* is his own conclusion. The old man's stories moved to L143 as his reason for expecting wings (his reasoning, benchmark shape, not a blurt).
- L77.2 + L79.1 third "Usually / This time" frame (should-fix): FIXED. "That much work used to pin him to the bed for days." / "Instead, the ache drained away..." "Usually" now appears once (L55).

## Flags (c0001v2)

No must-fix flags.

| id | quote | resembles | fix type | concrete replacement (optional) |
|---|---|---|---|---|
| L85.2 (nit, optional) | "That bothered him more than the claws had." | Mild built contrast closing a beat ("Paragraph-ending punchlines" family); it sits mid-paragraph with an action after it, and a plain feeling word with its cause is benchmark-allowed ("really irked him"), so not a fail. | show the action plainly | "He had slept and woken up again, and he was still in here, and that bothered him a lot more than the claws. He wiped his face on his arm and gagged." (joins the two so it is his reasoning, not a stand-alone verdict) |

Checked new v2 lines and judged ok: L95.2 "A noise came out of him that wasn't even a word" (plain involuntary reaction); L105.1 "a cave, of all places" (his attitude on the situation, benchmark "However you judged it, things were really bad" shape, not a wink at a joke the action made); L137 (one flowing sentence, no tally); L143 (reasoning that drives the action); L165.2 (cost before the laugh, no closer); L175, L181, L185 (plain actions); L205.2 (reveal of what he misread, concrete, no verdict tag).

Rechecked: no em dashes, no banned words, no "it's not X, it's Y", no body-part deciders, no ", which was [verdict]" tags, no stacked fragments, no clustered short closers (L151 and L177 are real impacts, spaced). Recorded lines (L39 coffin blurt, L157 author's line, L207.3 skull fear) untouched and not flagged.

sentences judged: 136, flagged: 1 (optional nit)

VERDICT: PASS
