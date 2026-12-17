# Methods registry

Every method we've built to make chapters good. Read this at the start of every chapter run and every planning session, and use every method that applies. When a new test or method is invented, add it here in the same turn (author, 2026-12-17: "save the methods we use... so it's not forgotten").

Each method lists when to use it, what it is, where its instructions are, and whether the gate enforces it.

## Story level (before writing)

| Method | When | What | Where | Enforced |
|---|---|---|---|---|
| Blind-reader predictability test | Before every batch, at the mid-batch check, and after any arc plan change | 3 reader personas see only the chapters and the book page and predict the story; a judge compares their guesses with the plan | `.claude/skills/author-voice/blind-readers.md`, results in `reviews/plot/` | autopilot step 1 |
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

The checkers are slop, pace, fun, voice-match, hunt-shape, hunt-sense, thought-audit, reaction-audit, stakes, continuity, pov-secrets, shape, foreshadow, meaning, fresh-eyes and sections.

Added 2026-12-17, required from chapter 0004:
- **series**: checks the chapter against the 3 chapters before it, for repeated beats, repeated tics, the same-shape loop, nothing changing, and threads that have gone quiet. `author-voice/series-check.md`
- **reader-sim**: 3 simulated readers read the book in order and say whether they'd click "next" and where they got bored. `author-voice/reader-sim.md`
- **slop**: now a gate step (it already ran before).
- **numbers**: `tools/check_numbers.py` (via `review_gate.py numbers`) checks every sheet value against `tools/stats.py`; the chapter's meals and kills go into `state/arc-01.json` before drafting.
- **continuity** also flags names missing from `bible/glossary.md` and unconfirmed proposals used as fact.
- **progression** (author, 2026-12-17: getting stronger is why readers read): every chapter he grows or gets closer, the growth is earned, felt, seen on the sheet and used; evolution beats at thresholds. `author-voice/progression-check.md`, also a PLANNER.
- **heart** (author, 2026-12-17, after Overgeared: "something that really pulls me in... every chapter"): a small emotional beat in every chapter and 2-4 big ones per arc, from his real wounds, shown not stated; scored by an ensemble of 3 reader types on 8 features. `author-voice/heart-check.md`, also a PLANNER.
- **natural** (author, 2026-12-17: "nothing should feel forced just because I said something"): every requested beat (the author's, heart, growth, fun, plants, system lines) must have a cause in the scene, the right timing and size, and no seams; otherwise it gets moved or cut. `author-voice/forced-check.md`
- **series** starts from `tools/series_lint.py` (shared phrases, openers, thoughts, swears across chapters).

Then a merge and re-check loop until every check passes (chapter.js, up to 5 rounds). Two rules for the merge: never undo a fix recorded in the merge log, and when a line keeps flipping, pick a version that satisfies both checkers or cut it.

## Numbers and the game system

The whole game system (EXP, levels, stats, skills, combos, multipliers, inventory, evolution stages, combat sim) lives in code in `tools/game/` (spec: `bible/system-math.md`; author, 2026-12-17). Every system line in a chapter comes from the engine, every meal, kill, skill use and item goes into `state/arc-01.json` before drafting, and the `numbers` gate step checks every system line. Planners check fights with the engine's fight sim (`python3 tools/stats.py fight ...` or `tools/game/cli.py fight`). Never do the arithmetic by hand.

## After the author reacts

- Criticism of any writing: add the lesson to `author-voice/SKILL.md` "Learned from the author", add a lint pattern if it can be caught mechanically (`tools/lint_chapter.py` + `tools/test_lint.py`), add a voice example, and commit, all in the same turn.
- Rule-learning (`reviews/0001/ss-system/`): an 18-agent paragraph comparison produced the rulebook. A rules-only rewrite scored worse in blind judging, so the direct per-paragraph comparison stays in the pipeline.

## Workflow scripts (in the repo, so they survive the session)

- `tools/workflows/chapter.js`: one chapter end to end (args `{num: 'NNNN'}`).
- `tools/workflows/plan-batch.js`: outlines for a batch, provisional numbers, the blind-reader judge, plan check, process review, fixes.
- `tools/workflows/build-game-system.js`: designs, critiques, builds and adversarially tests the game engine, then replans the batch around growth.
- `tools/workflows/heart-natural-pass.js`: plans heart beats into a batch's outlines and checks every outline beat for forced-ness.
- `tools/workflows/blind-readers.js`: the blind-reader test on the chapters so far (`{upto, outlines}`).

## Still to calibrate

Run series and reader-sim once on a known chapter and note in `reviews/calibration.md` whether they flag what the author would.
