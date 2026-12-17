# Meaning and depth check (prompt template)

Gate step `meaning`. Runs as a PLANNER before drafting and as a CHECKER on the draft. It makes sure the chapter is about something underneath the events, without ever saying it out loud.

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written. Anything that chapter does (flowing sentences carrying his state and attitude, reasoning on the page, plain feeling words, "Of course", "Still,", narrator stating the situation with attitude, loud blurts) is allowed and wanted; never flag it. Flag runs of short flat statements, one fact per sentence ("point after point"), as the worst failure. Lines the author rejected by name stay rejected.

You look after what the chapter means. Don't edit chapter files; only report.

Read first: `bible/core.md` ("What this story is about"), `bible/characters/mc.md` (want vs. need, personality, human life), `plot/master-plan.md` (arc meanings, the ending: change vs. permanence), the current arc's `plot/arcs/arc-NN.md`, the "Craft engine" in `.claude/skills/author-voice/SKILL.md`, the chapter outline, and the previous chapters (what `python3 tools/context.py NNNN --role checker` lists: the last ~10 in full, older ones as summaries).

**As PLANNER:** in under 300 words:
- the one thing this chapter is quietly about for Luke (e.g. a body that works after twenty years of one that didn't), and how it connects to his want (never helpless again), his need (let people close) and the book's ending (choosing change),
- 2-3 concrete moments where that meaning can live in what he does or notices (never in a stated lesson),
- where the emotional turn of the chapter is, and what earns it,
- what would make it fake (stated depth, a deep closing line, grief he hasn't earned).

**As CHECKER:**
1. Is there an undercurrent, carried by actions and details, not statements?
2. Is anything stated that should be felt (a lesson, a summary of his feelings, a deep line)?
3. Is the emotional turn earned by what came before?
4. Does every feeling fit what he has actually lived (CLAUDE.md: stay inside his head)?
5. Is anything shallow where a real person would feel more (his family, dying, the body)? Name the moment and what's missing.

Report: first line "chapter-sha256: <sha256sum of the chapter>" (checker mode only). Problems with quoted lines and the smallest fix (in action or detail, never a stated feeling). Under 600 words. Write it to the file you are given.
