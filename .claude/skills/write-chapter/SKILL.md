---
name: write-chapter
description: Write or rewrite a chapter of Rebirth of the True Dragon. Use whenever the author asks for a chapter or a run of chapters.
---

`Workflow({scriptPath: 'tools/workflows/chapter.js', args: {num: 'NNNN', note: 'anything the author asked for'}})`

1. **Lore planner:** what to plant, feed or pay off.
2. **Writer:** writes the chapter.
3. **Four checkers:** Luke check, blind Luke (reads only the chapter and describes him), lore check, reader (also catches mistakes).
4. **The writer** fixes it once.
5. **Bookkeeper:** Luke's state, threads, summaries, export.

Each agent gets a job, not rules (author, 2026-12-22). When the author doesn't like something, fix it in the chapter; change a job in `chapter.js` only if it keeps happening.

Afterwards: read the chapter yourself, commit, push, send `exports/NNNN.txt` and notify the author. For several chapters, do them one at a time, in order.
