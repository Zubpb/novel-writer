# Naming panel (skills, combos, items, places, creatures)

The author, 2026-12-17: "I don't want to choose skill names, you just need to use better AI to review and choose. Use your brain." Every new name the system or the story gives something goes through this panel, never one agent's first idea.

1. **Proposers (3 agents in parallel).** Each one reads what the thing does in the engine data (`tools/game/data/`), the scene where it first appears, `bible/glossary.md`, `bible/system-format.md`, and the existing names. Each proposes 5 names. The rules for a name:
   - short (1-2 words), punchy, specific to what it does;
   - who names it: skills and combos are named by the system, so they sound the way human users of the system would name them;
   - no bland idiom, no pun, no anime-attack shouting;
   - never a name already in the glossary, nothing borrowed from a famous series, and it reads well in `【Name Lv. 1】`.
2. **Judges (3 reader agents in parallel):** a heavy progression/LitRPG reader, a casual phone reader, and a cynic who mocks cringe names. Each ranks the pooled list best to worst and says why the top and bottom ones work or don't.
3. **Pick:** the best summed rank wins. On a tie, the one the cynic ranks higher wins. Write it into the data file, `bible/glossary.md`, and the outline's "Claude's calls" list (one line, for the record; the author doesn't need to approve names).

For a single name in an emergency (say, mid-merge), one agent may run the same steps in its head. Note in the merge log that the full panel didn't run, and run it before the chapter is final.
