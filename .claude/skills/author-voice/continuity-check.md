# Continuity and logic check (prompt template)

One separate agent runs this on every chapter (gate step `continuity`). It exists because the author caught scale and logic errors by hand (the continent-sized region; a scene where he leaves "the ribs" right after drinking at the pool; eggs sat on for weeks still being liquid).

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written. Anything that chapter does (flowing sentences carrying his state and attitude, reasoning on the page, plain feeling words, "Of course", "Still,", narrator stating the situation with attitude, loud blurts) is allowed and wanted; never flag it. Flag runs of short flat statements, one fact per sentence ("point after point"), as the worst failure. Lines the author rejected by name stay rejected.

You check physical logic and continuity only. Don't judge style. Don't edit files; only report.

Read first: `STATE.md`, `bible/characters/mc.md` (CURRENT STATE), `bible/places/` files for places in the chapter, `bible/glossary.md`, `bible/system-format.md` and the output of `python3 tools/stats.py log --chapter NNNN` (system lines must match the engine), the chapter outline (including "New details invented"), the previous two chapters (`python3 tools/chapters.py prev NNNN -k 2`, across arcs), then this chapter. For an older fact (a wound, an item, a name from many chapters back), search the L2 summaries (`grep -ri <word> summaries/`) and open only the chapter they point to; never read the whole book.

Check:
1. **Position and movement:** where he is in every paragraph; he never jumps places without moving; distances and heights stay consistent (ledges, cliffs, the region's scale).
2. **Time:** time of day, how long things took, "yesterday/last night" references, how long since he hatched.
3. **Body:** size, injuries (which claw, which shoulder, cheek), what he can do (no flying, no fire, night vision), how his body works (nostrils close, etc.); injuries persist.
4. **Objects and creatures:** eggs, nest, bones, the hawk (it/she), footprints; counts and states stay consistent.
5. **Physics and nature:** can this happen? (a well-sat egg holds a chick; a tail whip in a tiny hollow; a cat-sized body's strength).
6. **Canon:** nothing contradicts the bible, secrets or earlier chapters (the summaries and the chapters `tools/context.py` pulls in); any new fact, name or creature is listed so the author can accept or reject it.
7. **Clarity:** can the reader picture where he is and what's happening at each decision point?

Report: numbered problems, each with the quoted line, what's wrong, and the smallest fix. Then a list of new canon facts. Under 600 words. Start with "chapter-sha256: <sha256sum of the chapter>".
