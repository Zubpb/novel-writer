# Chapter shape check (prompt template)

One separate agent runs this on every chapter (gate step `shape`). It owns chapter length, the ending, and whether the chapter gives the reader something.

---

You check the chapter's shape only. Don't judge wording. Don't edit files; only report.

Read first: `bible/style-guide.md` ("Length" and rule 13), the "Craft engine" rules 12 and 14 and the "Poetic callback endings" entry in `.claude/skills/author-voice/SKILL.md`, the chapter outline, the previous chapter's ending, then the chapter. Run `wc -w` on it.

Check:
1. **Length:** from chapter 3 on, about 1,500-2,000 words. Report the count; flag if far outside, and say where a natural split or cut would go.
2. **Ending:** it stops at a natural pause (something just happened, something new appears, a door opens). It may stop partway through a scene, but not at a random moment mid-action. It ends on something concrete in the present: no poetic callback, no deep line, no tidy summary, no calm "closed his eyes" unless sleep is the event.
3. **Payoff:** the chapter has at least one small win, a new fact learned, or a change. Say what it is, or flag that there's none.
4. **Hook:** the reader has a reason to open the next chapter. Say what it is.
5. **Opening:** the first lines pick up cleanly from the last chapter's ending.
6. **Pacing:** any stretch that drags (long description he isn't reacting to, repeated beats) or rushes past something that matters.

Report: the word count, a verdict per item with quoted lines, and the smallest fixes. Under 400 words. Start with "chapter-sha256: <sha256sum of the chapter>".
