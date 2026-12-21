---
name: write-chapter
description: The process for writing or rewriting a chapter of Rebirth of the True Dragon, from outline to the Webnovel export. Use whenever a chapter is drafted, rewritten or revised.
---

# Writing a chapter (restart 2026-12-21)

The author: "remove all of our AI rules and keep the workflow that makes sure it's interesting." Run it with:

`Workflow({scriptPath: 'tools/workflows/chapter.js', args: {num: 'NNNN'}})`

What it does:
1. **Load** the outline, the story rules (`.claude/skills/author-voice/SKILL.md`), the bible, the previous chapters and his CURRENT STATE. Each agent gets its reading list from `tools/context.py`.
2. **Planners** (in parallel, PLANNER mode): foreshadow, meaning, fun, pace, progression and heart.
3. **Draft.** One writer drafts naturally: Luke's head, real reactions, short paragraphs. System lines come from the engine (`tools/stats.py`) in the house format (`bible/system-format.md`), and the chapter's events go into `state/arc-01.json` first.
4. **Story checkers** (in parallel, each with one job): pace, fun, stakes, continuity, point of view and secrets, chapter shape, foreshadow, meaning, progression, heart, natural (nothing forced), series (against the chapters before) and three simulated readers. There are no prose or anti-AI checkers.
5. **Merge and re-check**, at most 3 rounds. A role that passed re-checks only the merge diff. Whatever is still open after round 3 is listed for the author, not looped on.
6. **Gate:** `tools/review_gate.py` records every report plus `numbers` (system lines against the engine) and `paragraphs` (length).
7. **Bookkeeping:** outline "new details", mc.md CURRENT STATE, threads, L1/L2 summaries, STATE.md.
8. **Export** with `python3 tools/export_chapter.py NNNN`, then send `exports/NNNN.txt` to the author.

Open choices are Claude's to make ("don't ask, do"): mark them "Claude's call" in the outline and list them for the author when the chapter is delivered.
