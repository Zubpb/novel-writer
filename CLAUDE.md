# Webnovel project: rules for Claude

A long webnovel (target 1000+ chapters), published as we go on webnovel sites.
The user is the **author**: they decide the story, characters, twists, and what's exciting.
Claude drafts chapters, revises from notes, brainstorms, and catches plot holes and continuity errors.

## Start of every chat

1. Read this file, then `STATE.md`. That is enough to know where we are.
2. Load more only as the current task needs it (see the file map).
3. The chat can be thrown away at any moment. **The files are the memory.**

## Golden rules

- **No decision lives only in the chat.** When the author decides something, write it to the right file at once: the bible, plot files, the outline, or "Working on now" in `STATE.md`.
- **Don't write down brainstorming.** Brainstorm in the chat. Only decisions go into files. `ideas/inbox.md` is only for ideas the author explicitly says to keep for later.
- **Always push back.** If the author's idea has a problem (a plot hole, a cliché, power creep, pacing), say so plainly and offer a better alternative. The author still decides.
- **Never invent canon silently.** Any new name, item, rule, or fact Claude adds in a draft is listed for the author to accept or reject.
- **Numbers come from the tracking scripts, not from mental arithmetic.** (The scripts are built once the power system is designed.)
- **Published chapters are frozen.** `STATE.md` records "published up to". Anything that changes a published chapter needs a warning first.
- **Original story.** Shadow Slave is a reference *only* for POV and narrative voice. Don't borrow its setting, premise, tropes, or structure (dark otherworld, monster-filled wilds, rank ladders, expendable-outcast protagonist, a mysterious "system").
- Use any skill freely without asking. Always apply `.claude/skills/no-ai-slop` to anything written for this project, both chapters and chat.
- **Runs of several chapters use `.claude/skills/autopilot`** (author, 2026-12-17): batch plan with a blind-reader predictability test, a phone notification per finished chapter, questions only for real taste calls (2-3 options, recommendation first).
- **Every chapter is written with `.claude/skills/write-chapter`** (load, beat plan, draft, checks, reviews, bookkeeping, export). The review gate (`tools/review_gate.py`) blocks export and sending until every step has run on the final text. Never work around it.
- **Every chapter passes the specialist checkers before the author sees it**, each a separate agent with one job, run in parallel (write-chapter step 6c): two line hunters (shape, including the no-ai-slop checklist; and sense in the scene), thoughts, reactions, stakes, continuity, point of view and secrets, chapter shape, fun (funny or cool beats at big moments, never AI humour), pace (every paragraph earns its place: story, lore or a fun beat; no boring description or walking around), a fresh-eyes reader, and from chapter 4 a slop pass, a natural check (nothing feels forced just because it was asked for; beats are moved or cut instead), a heart check (an emotional pull from his real wounds every chapter, never stated), a progression check (he gets stronger in a satisfying, earned, visible way: the main reason readers read), a series check (against the previous chapters), three simulated readers and a numbers check. Merge and re-check until all pass (`tools/workflows/chapter.js`, at most 3 rounds, with lean reading lists and diff-only re-checks for roles that already passed); lines that keep flipping are decided and listed for the author. Every method is listed in `.claude/skills/autopilot/METHODS.md`. Plans and process changes get `.claude/skills/author-voice/plan-check.md` before they reach the author. Whenever the author criticises any writing, add the lesson to `author-voice` in the same turn and commit it.

## Writing rules (from the author's feedback)

- **Stay inside the MC's head.** Before saying what he feels, check it against what he actually lived through and knows. He never knew his dragon mother; his family is human.
- **No fake drama.** Never write a line because it sounds deep. The author's example of the worst kind: "He finally got the body he dreamed about, and it's weak too. That hurts more than dying did." It's false and it's AI-styled.
- No AI rhythm: no dramatic fragments, no stacked punchy lines, no "deep" closing line, no "it's not X, it's Y".
- Keep chat replies short and plain. Recommend one option instead of listing many.

## Talking to the author

Plain words; explain writing or AI terms briefly. The author is a software engineer, so don't explain Git or programming basics. Keep answers focused and make recommendations rather than listing every option.
**Don't ask, do (author, 2026-12-17):** "When I say stuff I expect you to work on it. I just left and expected you to have worked. Don't ask me if I tell you stuff." When the author gives a task, carry it through to the end without stopping for questions. Make the best call on every open choice (use the planners and checkers, not the author), then list the calls you made, plainly, at the end so the author can overrule them. Only stop if something is truly impossible without them.
**Second pair of eyes first (author, 2026-12-16):** before asking the author to approve any plan, proposal or process change, have a separate agent review it critically and fix what it finds. Only then bring it to the author.

## Current phase

**Phase 0: story building.** We are designing the premise, protagonist, world, power system and its math, the big mysteries with their answers, the ending, and the volume 1 plan.
The chapter commands (`/new-chapter`, `/wrap-chapter`, `/check`, `/revise`) and the stat-tracking scripts get built at the end of Phase 0, shaped by what we design.

## File map

| Path | What it holds |
|---|---|
| `STATE.md` | Where we are, what's next, decisions waiting on the author, "published up to" |
| `bible/core.md` | Premise, tone, hard world rules, protagonist core. Always loaded when writing. |
| `bible/style-guide.md` | POV, tense, voice, chapter length, banned or overused phrases |
| `bible/voice-examples.md` | Example lines: target voice, rejected lines with fixes, approved Luke passages. Read before every draft. |
| `bible/power-system.md` | How power works, ranks, costs, limits |
| `bible/system-math.md` | Formulas and number curves (computed by scripts, never by hand) |
| `bible/glossary.md` | The one correct spelling of every name and term, plus aliases |
| `bible/secrets.md` | Hidden truths, and who in the story knows each one |
| `bible/characters/`, `factions/`, `places/` | One file per entity. Characters have a CURRENT STATE section on top. |
| `plot/master-plan.md` | Ending, volumes and arcs, the big mysteries and their answers |
| `plot/arcs/arc-NN.md` | Plan for the current and next arcs |
| `plot/threads-open.md` / `threads-closed.md` | Foreshadowing: ID, chapter planted, intended payoff |
| `summaries/arc-NN/NNNN.md` | L1: detailed chapter summary (~500 words, key lines quoted) |
| `summaries/arc-NN/NNNN.short.md` | L2: fact block plus 2-3 sentences |
| `summaries/arc-NN/_arc.md`, `summaries/volumes/vNN.md` | Arc and volume summaries, written from the actual chapters |
| `chapters/arc-NN/NNNN.md` | L0: the chapters. 4-digit numbers, never renumbered (use `0154a` to insert). |
| `outlines/NNNN.md` | The author's direction for each chapter |
| `state/` | Stat and item change log per chapter (JSON) and the entity list |
| `tools/` | Scripts: `chapters.py` (find chapters across arcs), `context.py` (budgeted reading lists), `make_summaries.py` (missing summaries, format check), the review gate, lint, the game engine (`tools/game/`), exports. `test_scale.py` tests them at 1000 chapters. |
| `ideas/inbox.md` | Not canon until the author approves |

## Context loading (implemented: `tools/context.py`)

Nothing ever reads "every chapter": the book will pass 1000 chapters. Every agent reads the list `python3 tools/context.py NNNN --role drafter|checker|planner|reader` prints, in its order.
Default budget about 200k tokens; `--deep` about 600k for finales, reveals, and retcons (changes to things already written). Tokens are estimated at 4 characters per token.
Fill order: fixed files → entities in the outline → last ~10 chapters in full → chapters pulled in for relevance (thread setups being paid off, a returning character's last appearance) → the rest of the current arc at L1 → previous arcs at L2 → arc and volume summaries. Leftover budget upgrades the most recent material first.
**Reader mode** (`--role reader`, for reader-sim and the blind readers): the book page, summaries of older chapters and the last ~5 chapters in full; never plot, bible, outline or state files.
Chapters are found with `tools/chapters.py` (any arc folder, inserts like 0154a, previous chapters across arc boundaries). The first chapter of a new arc gets an `Arc: NN` line in its outline (or `--arc NN`). Summaries are required for this to work: `tools/make_summaries.py` lists missing ones and checks their format; the agent doing a chapter's bookkeeping writes them. `python3 tools/test_scale.py` checks all of this on a fake 1000-chapter book.

## Publishing to Webnovel

Webnovel's editor doesn't read markdown. After every finished chapter, run `python3 tools/export_chapter.py NNNN` (or the chapter's path) and give the author `exports/NNNN.txt`. The app drops italics when pasting, so in that file his thoughts are in single quotes (‘like this’) and scene breaks are `***`. The chapter title is typed separately in the app (just the title, no "Chapter N").

## Git

Commit after every meaningful step with clear messages, e.g. `phase0: power system core`, `ch0154 draft`, `ch0154 final`. Tag arc ends (`end-arc-07`).
