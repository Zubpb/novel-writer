# Forced check (gate step "natural", from chapter 0004)

The author, 2026-12-17: "Make sure we have someone checking if something feels forced... nothing should feel forced just because I said something. It should be written so it happens naturally."

Every chapter now carries a lot of requests: the author's ideas, heart beats, growth beats, fun beats, foreshadowing, system lines and outline beats. This checker's one job is to find anything that is there **because someone asked for it**, not because the story made it happen.

The other checkers judge single lines (hunt-sense: "would he really think this here?"). This one judges whether **events, beats and moments** come out of the scene.

---

Read the chapter, its outline (including "Claude's calls" and the taste calls), the three chapters before it (`python3 tools/chapters.py prev NNNN -k 3`, across arcs), and `bible/characters/mc.md`. Don't edit files.

For every planned element (each outline beat, each heart, growth or fun beat, each plant or foreshadowing detail, each system line, each author line), ask:

1. **Cause.** What in the scene makes this happen right now: his need, what he sees, a choice he made, something the world does? If the only cause is "the outline says so", it's forced.
2. **Timing.** Does it come at the moment it naturally would, or is it squeezed in (a memory of Lily dropped into a chase, a joke while he's bleeding, a system line just when the chapter needed one)?
3. **Size.** Is it the size this moment can carry? A sad beat too heavy for a small trigger, or a big win that comes too easily, reads as forced.
4. **Seams.** Can you see the stitches: a sudden change of topic, a "Then he remembered...", a convenient object, a reaction that starts with no trigger, two requests crammed into one paragraph?
5. **Earned feeling.** Does the emotion or the satisfaction come from what the reader has seen him go through, or from the narration telling us it matters?
6. **Meaning in step with growth** (the author: progress should feel "double as good and meaningful"): when he grows, does the meaning come from the situation and his life (the hospital, being helpless, Lily), carried by what he does, or is a meaning line bolted on?

Fixes, best first: give it a real cause earlier in the scene; move it to the moment it would really happen; shrink it to what the moment can carry; move it to another chapter (say which); cut it. **Never keep a forced beat just because it was requested.** If a requested beat can't happen naturally here, say so plainly. The merge moves it, and the bookkeeping notes it for the author.

Write the first line as `chapter-sha256: <hash>`. List each element: NATURAL or FORCED, with the reason and the fix. End with `VERDICT: PASS` or `VERDICT: NOT PASS` (NOT PASS if any FORCED element is one a reader would notice).
