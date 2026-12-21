# Methods registry (restart 2026-12-21)

The author removed every anti-AI rule and kept the workflow that makes the story interesting. The archived methods (slop, voice-match, the line hunters, thought and reaction audits, the Shadow Slave rulebook and paragraph comparison, the reviewer sections, calibration) are in `archive/ai-rules/`. Don't use them.


Every method we've built to make chapters good. Read this at the start of every chapter run and every planning session, and use every method that applies. When a new test or method is invented, add it here in the same turn (author, 2026-12-17: "save the methods we use... so it's not forgotten").

Each method lists when to use it, what it is, where its instructions are, and whether the gate enforces it.

## Story level (before writing)

| Method | When | What | Where | Enforced |
|---|---|---|---|---|
| Blind-reader predictability test | Before every batch, at the mid-batch check, and after any arc plan change | 3 reader personas see only what a reader has (`tools/context.py NNNN --role reader`: the book page, summaries, the last ~5 chapters) and predict the story; a judge compares their guesses with the plan | `.claude/skills/author-voice/blind-readers.md`, results in `reviews/plot/` | autopilot step 1 |
| Plan check | Any plan, outline batch or process change, before the author sees it | A separate critical reviewer | `.claude/skills/author-voice/plan-check.md` | CLAUDE.md rule |
| Story editor | Together with the blind readers | Checks arc beats and twists against the guesses; finds dead stretches and loops; proposes fixes | Part of blind-readers.md (judge) | autopilot |
| Planners | Every chapter, before drafting | foreshadow, meaning, fun, pace, progression and heart in PLANNER mode | `author-voice/*-check.md` | `tools/workflows/chapter.js` |

## Writing level

| Method | When | What | Where | Enforced |
|---|---|---|---|---|
| Benchmark read and rulebook | Every draft | Read the Shadow Slave reference in full, then apply the 20 rules and line checks | `bible/reference/shadow-slave-ch2.md`, `author-voice/ss-rulebook.md` | chapter.js |
| Per-paragraph Shadow Slave comparison | Every draft | One agent per 3 paragraphs: the closest benchmark passage, what it does better, and a rewrite | chapter.js | chapter.js |
| Pace pass | Every draft | Each paragraph must earn its place; the opening is checked | `author-voice/pace-check.md` | gate step `pace` |
| Single rewriter | After the comparisons | One writer merges everything, so the voice stays whole | chapter.js | chapter.js |

## Check level (the gate, `tools/review_gate.py`)

Story checkers only, each a separate agent: pace, fun, stakes, continuity, pov-secrets, shape, foreshadow, meaning, progression, heart, natural (nothing forced), series (against the previous chapters) and reader-sim (3 simulated readers). Two scripts also run: `numbers` (system lines against the engine) and `paragraphs` (length).

Merge and re-check, at most 3 rounds (`tools/workflows/chapter.js`):
- a role that passed re-checks only the diff, and reader-sim always runs in full;
- after round 3, the open story flags go to the author and the loop stops;
- never undo a fix recorded in the merge log.

## Scale: the same tools at chapter 1000 (author, 2026-12-17)

"All these tools should be able to work even if there are 1000 chapters before this." No method reads every chapter.

| Method | When | What | Where | Enforced |
|---|---|---|---|---|
| Chapter resolver | Whenever a tool or agent needs a chapter, its arc or the chapters before it | Finds chapters in any arc folder, in order with inserts (0154a), previous K across arc boundaries | `tools/chapters.py` (`find`, `prev`, `arc`, `info`, `list`, `next`) | used by chapter.js, the gate, export, series lint, numbers |
| Context loader | Every agent that reads the book: drafter, checkers, planners, readers | CLAUDE.md's budgeted reading list (200k, `--deep` 600k): fixed files, outline entities, last ~10 chapters, thread and returning-character pulls, then L1/L2/arc summaries. READER mode for reader-sim and blind readers | `tools/context.py NNNN --role ...` | chapter.js, plan-batch.js, blind-readers.js |
| Summaries | Every chapter's bookkeeping; every arc end | L1 (~400 words, quotes) and L2 (fact block + 2-3 sentences) per chapter, `_arc.md` per arc; the loader reads older chapters only through these | `tools/make_summaries.py` (`missing`, `check`, `prompt`, `prompt-arc`) | chapter.js bookkeeping; autopilot checks `missing` before a batch |
| Scale test | After changing any of these tools or the engine | A fake 1000-chapter, 10-arc book with a 20k-event log: order, budgets, reader mode, cross-arc series lint, engine speed (< 2 s) | `python3 tools/test_scale.py` | run with the other tests |

## Names

Every new skill, combo, item, place or creature name goes through `author-voice/naming-panel.md`: 3 proposers, then 3 reader judges rank them. Claude picks, not the author (author, 2026-12-17).

## Numbers and the game system

The whole game system (EXP, levels, stats, skills, combos, multipliers, inventory, evolution stages, combat sim) lives in code in `tools/game/` (spec: `bible/system-math.md`; author, 2026-12-17). Every system line in a chapter comes from the engine, every meal, kill, skill use and item goes into `state/arc-NN.json` (the chapter's arc; the engine reads every arc's log in order) before drafting, and the `numbers` gate step checks every system line. Planners check fights with the engine's fight sim (`python3 tools/stats.py fight ...` or `tools/game/cli.py fight`). Never do the arithmetic by hand.

## After the author reacts

- Criticism of any writing: add the lesson to `author-voice/SKILL.md` "Learned from the author", add a lint pattern if it can be caught mechanically (`tools/lint_chapter.py` + `tools/test_lint.py`), add a voice example, and commit, all in the same turn.
- Rule-learning (`reviews/0001/ss-system/`): an 18-agent paragraph comparison produced the rulebook. A rules-only rewrite scored worse in blind judging, so the direct per-paragraph comparison stays in the pipeline.

## Workflow scripts (in the repo, so they survive the session)

- `tools/workflows/chapter.js`: one chapter end to end (args `{num: 'NNNN'}`, plus `arc: 'NN'` for a new arc's first chapter); finds the chapter with `tools/chapters.py` and gives every agent its `tools/context.py` list.
- `tools/workflows/plan-batch.js`: outlines for a batch, provisional numbers, the blind-reader judge, plan check, process review, fixes.
- `tools/workflows/archive/`: one-off Phase 0 runs kept as a record (`build-game-system.js`, `redesign-progression.js`, `heart-natural-pass.js`). They hard-code arc 1 and chapters 1-11; never run them as they are. Copy the method, not the paths.
- `tools/workflows/naming-panel.js`: the naming panel (edit WHAT for the thing being named).
- `tools/workflows/blind-readers.js`: the blind-reader test on the chapters so far (`{upto, outlines}`; readers get `tools/context.py --role reader`).

## Still to calibrate

Run series and reader-sim once on a known chapter and note in `reviews/calibration.md` whether they flag what the author would.
