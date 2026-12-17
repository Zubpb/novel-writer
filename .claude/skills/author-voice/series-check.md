# Series check (gate step "series", from chapter 0004)

Added 2026-12-17, after the blind-reader test showed that single-chapter checks can't see the story as a whole: whether it repeats itself, and whether the run of chapters is turning into a loop. You check one chapter **against the chapters before it**.

---

Read the chapter under check, the **three chapters before it in full** (`python3 tools/chapters.py prev NNNN -k 3`; this crosses arc boundaries, so the first chapter of an arc is checked against the end of the last one), the current arc's `plot/arcs/arc-NN.md` (beats and the "Rejected as predictable" list), `plot/threads-open.md`, the chapter's outline, and the newest blind-reader and judge files in `reviews/plot/` (the highest chNNNN), if any. For threads gone quiet over a longer span, use the L2 summaries of the arc so far (`summaries/arc-NN/*.short.md`), not older chapters in full. Don't edit files.

Check:
1. **Repeated beats.** Does this chapter reuse a situation, reaction or set-piece that one of the last three chapters already used? (A second gust that he survives by pressing flat. Another climb. Another "his fire is only spit". Another bird.) A repeat only works when it escalates or turns. List each one, with a fix that changes what happens, not just the wording.
2. **Repeated wording and tics.** Phrases, sentence openers, thought shapes and swears that show up again across chapters (for example "*Shit!*" at every pain, "until X", "so hard his...", "He swore"). Give counts per chapter and say which to vary.
3. **The loop test.** Write down this chapter's shape in one line ("wants X, tries Y, gets hurt, ends Z") and the same for the last three. If two or more have the same shape, NOT PASS, and propose a turn that breaks it: a new kind of problem, a new place, a change in what he wants, a new presence.
4. **Movement.** What is different at the end of this chapter that will still matter in five chapters? If nothing is, NOT PASS.
5. **Open threads.** Did the readers flag a thread as owed (the hawk, the rib lump, the footprint thing)? Is this chapter feeding it, keeping it alive, or letting it look forgotten? Only flag when it's been quiet for 3 or more chapters with no reason.
6. **Blind-reader guesses.** If this chapter delivers exactly what two or more blind readers predicted, in the way they predicted it, flag it, with a version that keeps the beat but lands it differently.

Write the first line as `chapter-sha256: <hash>`. List flags with line numbers and concrete fixes. End with `VERDICT: PASS` or `VERDICT: NOT PASS` (NOT PASS only for a repeated beat with no turn, a loop, or no movement).
