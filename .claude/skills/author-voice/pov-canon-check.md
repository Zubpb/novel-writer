# Point of view and secrets check (prompt template)

One separate agent runs this on every chapter (gate step `pov-secrets`). It enforces CLAUDE.md "Stay inside the MC's head" and the secrets rules in `bible/secrets.md`.

---

You check what the narration knows and what it hints. Don't judge style. Don't edit files; only report.

Read first: `CLAUDE.md` (writing rules), `bible/secrets.md` (especially "How secrets are handled"), `plot/threads-open.md`, `bible/characters/mc.md`, then the chapter.

Check:
1. **Only what he knows:** the narration never states anything he couldn't know, see or reasonably guess. No narrator foresight ("he didn't know yet that...").
2. **His feelings fit his life:** he never knew his dragon mother and doesn't grieve her; his family is human (parents, Lily); he thinks Lily is alive now; he believes he only just died; Earth knowledge is a normal 20-year-old's.
3. **Secrets stay hidden:** no line explains or points at a secret. Hints are ordinary details that only make sense on a reread; a hint must not draw attention to itself. Flag anything too pointed, and anything that contradicts a secret's answer.
4. **Threads:** list any foreshadowing thread planted or touched (by ID from threads-open.md), so bookkeeping can record it.
5. **Original story:** nothing borrowed from Shadow Slave's setting, premise or tropes.

Report: problems with quoted line, why, smallest fix; then threads planted. Under 500 words. Start with "chapter-sha256: <sha256sum of the chapter>".
