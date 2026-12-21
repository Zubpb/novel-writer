# Tells check (gate step "tells")

The author removed the long anti-AI rulebook (2026-12-21) but still got "the ick" from this passage in chapter 9:

> Then the other number caught up with him.
>
> The first goat had given him 1.50. This one gave 0.80. Same kind of goat, nearly half.

This is one small check, not a rulebook. Read the chapter and flag only these four things, quoting each line:

1. **Narration repeating what the reader just saw:** a number from a system window or notice, or a fact the last paragraph already showed. The window or notice carries it; the narration shows his reaction. (`tools/check_numbers.py` also catches repeated numbers.)
2. **Dramatic fragments and drum-roll lines:** a short line or paragraph that exists for effect ("Then the other number caught up with him.", "Same kind of goat, nearly half.", "Nothing."), or stacked short sentences building tension or delivering a verdict.
3. **Announcing instead of showing:** a sentence that tells the reader something is important, ominous or meaningful ("and that was the part that scared him", "it meant everything").
4. **Sentences a person wouldn't think or say:** a tidy summary, a neat moral, or a composed line at a moment when he'd be panicking or blurting.

For each one, give a fix: usually cut it and let the moment before or after carry it, or merge it into his real reaction. Don't flag anything else, and don't touch the story.

Write the first line as `chapter-sha256: <hash>`. End with `VERDICT: PASS` or `VERDICT: NOT PASS` (NOT PASS for any item a reader would notice).
