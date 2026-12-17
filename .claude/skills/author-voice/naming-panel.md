# Naming panel (skills, combos, items, places, creatures)

The author, 2026-12-17: "I don't want to choose skill names, you just need to use better AI to review and choose. Use your brain." Every new name the system or the story gives something goes through this panel, never one agent's first idea.

1. **Proposers (3 agents in parallel).** Each one reads what the thing does in the engine data (`tools/game/data/`), the scene where it first appears, `bible/glossary.md`, `bible/system-format.md`, and the existing names. Each proposes 5 names. The rules for a name:
   - plain and clear first: a stranger can guess what it does from the name alone; sized to his power right now (modest, like Bite and Climbing), never hyped;
   - short (1-3 words), specific to what it does;
   - who names it: skills and combos are named by the system, so they sound the way human users of the system would name them;
   - no bland idiom, no pun, no anime-attack shouting;
   - never a name already in the glossary, nothing borrowed from a famous series, and it reads well in `【Name Lv. 1】`.
2. **Clarity test (author, 2026-12-17: "Lockjaw... I have no idea what it is").** Give 3 fresh agents ONLY the candidate names, never what they do, plus one line of context ("a skill a weak, cat-sized dragon hatchling just got from a game-like system"). For each name they write what they think it does. Drop every name that 2 of the 3 get wrong. Also drop any name that sounds stronger than he is right now (system names are plain, like Bite and Climbing), and any medical, obscure or slang word.
3. **Judges (3 reader agents in parallel):** a heavy progression/LitRPG reader, a casual phone reader, and a cynic who mocks cringe names. Each ranks the pooled list best to worst and says why the top and bottom ones work or don't.
4. **Pick:** the best summed rank wins. On a tie, the one the cynic ranks higher wins. Write it into the data file, `bible/glossary.md`, and the outline's "Claude's calls" list (one line, for the record; the author doesn't need to approve names).

For a single name in an emergency (say, mid-merge), one agent may run the same steps in its head. Note in the merge log that the full panel didn't run, and run it before the chapter is final.
