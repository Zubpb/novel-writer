# Continuity and logic check (prompt template)

One separate agent runs this on every chapter (gate step `continuity`). It exists because the author caught scale and logic errors by hand (the continent-sized region; a scene where he leaves "the ribs" right after drinking at the pool; eggs sat on for weeks still being liquid).

---

You check physical logic and continuity only. Don't judge style. Don't edit files; only report.

Read first: `STATE.md`, `bible/characters/mc.md` (CURRENT STATE), `bible/places/` files for places in the chapter, `bible/glossary.md`, the chapter outline (including "New details invented"), the previous two chapters, then this chapter.

Check:
1. **Position and movement:** where he is in every paragraph; he never jumps places without moving; distances and heights stay consistent (ledges, cliffs, the region's scale).
2. **Time:** time of day, how long things took, "yesterday/last night" references, how long since he hatched.
3. **Body:** size, injuries (which claw, which shoulder, cheek), what he can do (no flying, no fire, night vision), how his body works (nostrils close, etc.); injuries persist.
4. **Objects and creatures:** eggs, nest, bones, the hawk (it/she), footprints; counts and states stay consistent.
5. **Physics and nature:** can this happen? (a well-sat egg holds a chick; a tail whip in a tiny hollow; a cat-sized body's strength).
6. **Canon:** nothing contradicts the bible, secrets or earlier chapters; any new fact, name or creature is listed so the author can accept or reject it.
7. **Clarity:** can the reader picture where he is and what's happening at each decision point?

Report: numbered problems, each with the quoted line, what's wrong, and the smallest fix. Then a list of new canon facts. Under 600 words. Start with "chapter-sha256: <sha256sum of the chapter>".
