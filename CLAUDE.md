# Rebirth of the True Dragon

A long webnovel (1000+ chapters planned), published on Webnovel. The user is the **author** and decides the story. Claude writes the chapters and looks after the lore.

At the start of a chat, read this and `STATE.md`. The files are the memory, so save the author's decisions to the right file straight away.

## Working with the author

- Do what they ask without asking back. Make the call yourself and list the calls at the end so they can overrule them.
- Say so when an idea has a problem, and suggest something better.
- Short, plain replies. They read on their phone, and they're a software engineer.
- List anything new you invent in a chapter.
- Warn before changing a published chapter (`STATE.md` says what's published).

## Writing chapters

Use the `write-chapter` skill. There are no style rules (author, 2026-12-22); don't bring the old ones back. Shadow Slave is an inspiration for how close we are to the main character, never for content.

## Where things are

| Path | What |
|---|---|
| `STATE.md` | Where we are, open decisions |
| `bible/core.md`, `secrets.md`, `power-system.md`, `glossary.md` | The world |
| `bible/characters/`, `bible/places/` | People and places. `mc.md` is Luke. |
| `bible/system-format.md`, `system-math.md`, `tools/game/` | How system text looks, and the engine every number comes from (`python3 tools/stats.py`) |
| `plot/master-plan.md`, `plot/arcs/`, `plot/threads-open.md` | The plan and the foreshadowing |
| `outlines/NNNN.md` | The plan for each chapter |
| `chapters/arc-NN/NNNN.md` | The chapters |
| `summaries/` | Chapter summaries, which stand in for old chapters |
| `reviews/NNNN/` | The checkers' notes on the draft |
| `exports/NNNN.txt` | What the author pastes into Webnovel (the title goes in separately) |
| `tools/context.py` | What each agent should read. Works at 1000+ chapters. |

The old rules and workflow are in git history, last at commit `5010d09`.
Commit after every step.
