# Chapter shape check (prompt template)

One separate agent runs this on every chapter (gate step `shape`). It owns chapter length, the ending, and whether the chapter gives the reader something.

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written. Anything that chapter does (flowing sentences carrying his state and attitude, reasoning on the page, plain feeling words, "Of course", "Still,", narrator stating the situation with attitude, loud blurts) is allowed and wanted; never flag it. Flag runs of short flat statements, one fact per sentence ("point after point"), as the worst failure. Lines the author rejected by name stay rejected.

You check the chapter's shape only. Don't judge wording. Don't edit files; only report.

Read first: `bible/style-guide.md` ("Length" and rule 13), the "Craft engine" rules 12 and 14 and the "Poetic callback endings" entry in `.claude/skills/author-voice/SKILL.md`, the chapter outline, the previous chapter's ending, then the chapter. Run `python3 tools/wordcount.py <chapter>` on it (story words only: system windows and 【】 notices don't count; never `wc -w`).

Check:
1. **Length:** from chapter 3 on, about 1,500-2,000 story words, as `tools/wordcount.py` counts them. Report that count; flag if far outside, and say where a natural split or cut would go.
2. **Ending:** it stops at a natural pause (something just happened, something new appears, a door opens). It may stop partway through a scene, but not at a random moment mid-action. It ends on something concrete in the present: no poetic callback, no deep line, no tidy summary, no calm "closed his eyes" unless sleep is the event.
3. **Payoff:** the chapter has at least one small win, a new fact learned, or a change. Say what it is, or flag that there's none.
4. **Hook:** the reader has a reason to open the next chapter. Say what it is.
5. **Opening:** the first lines pick up cleanly from the last chapter's ending.
6. **Pacing:** any stretch that drags (long description he isn't reacting to, repeated beats) or rushes past something that matters.

Report: the story word count from `tools/wordcount.py`, a verdict per item with quoted lines, and the smallest fixes. Under 400 words. Start with "chapter-sha256: <sha256sum of the chapter>".
