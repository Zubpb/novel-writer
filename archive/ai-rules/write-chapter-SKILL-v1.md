---
name: write-chapter
description: The fixed process for writing or rewriting a chapter of Rebirth of the True Dragon, from outline to the export the author pastes into Webnovel. Use whenever a chapter is drafted, rewritten or heavily revised.
---

# Writing a chapter

Follow these steps in order. Don't skip the reviews, and don't show the author anything before step 8.

**This is enforced (author, 2026-12-15: "how can you write chapters without going through the process? You shouldn't be able to").** `tools/review_gate.py` keeps every step's report in `reviews/NNNN/`, stamped with a fingerprint of the chapter text. `tools/export_chapter.py` refuses to export, and a hook in `.claude/settings.json` blocks sending an export to the author, unless:
- a `fresh-eyes` report exists, and
- every other step in `tools/review_gate.py` (`STEPS`, plus `FROM_CHAPTER` steps from 0004: `slop`, `series`, `reader-sim`, `numbers`) was run on the exact final text. Any edit after them means running them again.

**The standard way to run all of this is `Workflow({scriptPath: 'tools/workflows/chapter.js', args: {num: 'NNNN'}})`** (author, 2026-12-17): planners, draft, per-paragraph Shadow Slave + pace pass, rewrite, all checkers, merge and re-check until all pass (at most 5 rounds; a line that flips twice is decided and listed for the author), bookkeeping, and recording the gate. The steps below describe what it does.

Record each step as it's done: `python3 tools/review_gate.py record <chapter> <step> <report-file>` (save the agent's report to a file first), and `python3 tools/review_gate.py lint <chapter>` for the checker. `python3 tools/review_gate.py check <chapter>` shows what's missing. Never write a report by hand to get past the gate.

## 1. Load

**Read what `python3 tools/context.py NNNN --role drafter` lists, in its order** (`--role checker` for checkers, `--role planner` for planners, `--role reader` for simulated readers; `--deep` for finales, reveals and retcons). It is CLAUDE.md's budgeted reading list and works the same at chapter 1000: the fixed files below, the outline's characters and places, the last ~10 chapters in full, the chapters that planted the threads the outline names and each returning character's last appearance, then summaries. Never read "every chapter". Find chapters with `tools/chapters.py` (`find`, `prev NNNN -k 3`, `arc`, `info`), never by guessing an arc folder. The first chapter of a new arc gets an `Arc: NN` line in its outline.

What the list holds:
- `CLAUDE.md`, `STATE.md`, the chapter's `outlines/NNNN.md`.
- `bible/style-guide.md` (especially "How Shadow Slave does it") and **`bible/voice-examples.md`**. Read the examples right before drafting, not at the start of a long session.
- `bible/core.md`, `bible/secrets.md`, `plot/threads-open.md` (what may be planted), and the files for any character or place in the outline.
- The previous chapters in full (the last ~10; the series check uses the three before it, `tools/chapters.py prev NNNN -k 3`, across arc boundaries), and older chapters as summaries.
- `.claude/skills/autopilot/METHODS.md`: every method we use; use each one that applies.

## 2. Settle open questions yourself

If the outline leaves a real choice open (what a creature is, how a scene ends), don't ask the author (author, 2026-12-17: "don't ask me shit if I tell you stuff"). Pick the best option with the planners' help, write it into the outline marked "(Claude's call, author can overrule)", and list it for the author when the chapter is delivered.

## 2b. Planners (before the beat plan, in parallel)

Run `foreshadow-check.md`, `meaning-check.md`, `fun-check.md`, `pace-check.md`, `progression-check.md` and `heart-check.md` in PLANNER mode as six separate agents. Their suggestions feed the beat plan; the author's outline and decisions still win.

## 3. Beat plan (internal, not shown)

For each beat of the outline, write one line each for:
- what he wants right now,
- what he thinks or expects (often from his books or the hospital), and what actually happens,
- what he decides next,
- the cost (weakness shows through one clear failure).

This is where his reasoning and thoughts come from. A beat without a thought or a decision isn't ready.

## 4. Draft

- Close third, past tense, British spelling, 1,500-2,000 story words (shorter chapters from chapter 3, see the style guide). Measure with `python3 tools/wordcount.py <chapter>` only: it leaves out system text (windows and 【】 notices), which doesn't count (author, 2026-12-17). Never `wc -w`.
- System text exactly as `bible/system-format.md` and the engine print it: copy sheets from `python3 tools/stats.py sheet --after NNNN` (`--only Strength,Toughness` for a partial one; the bars come with it) and notices from `tools/stats.py log --chapter NNNN`. Never type a system line by hand.
- Write his thoughts as he'd really have them, plainly, all the way through. Never add one to fill space.
- Short to medium sentences. Plain words. One passing clause for anything sad.
- Right before drafting, read the whole benchmark chapter `bible/reference/shadow-slave-ch2.md` and write in its way (author, 2026-12-16: "always"). Then apply `.claude/skills/author-voice/ss-rulebook.md` paragraph by paragraph while drafting: it holds the rules learned by comparing every paragraph of chapter 1 with the benchmark, so drafts don't need a fresh comparison each time. Then `voice-examples.md` sections 1, 1b and 3 (what to sound like) and the section 2 pairs (what never to write). Examples beat rules.

## 5. Self-check

Run `python3 tools/lint_chapter.py <chapter>` and fix every real hit. Then **the no-ai-slop pass: a separate agent with `.claude/skills/author-voice/slop-pass.md`** (never skipped, never done from memory; its report answers every `eval.md` item pass or fail). Fix its hits. Then the `author-voice` checklist, then reread asking only: "would he think in this shape right now?"

## 6. Reviews (from `author-voice`)

- One fresh-eyes reviewer for the whole chapter, then one per section (`tools/split_sections.py`), all in parallel.
- Each prompt is the whole of `.claude/skills/author-voice/reviewer-prompt.md`, plus the section text pasted in. Reviewers also read `bible/voice-examples.md`.
- Merge: replace or cut every red-flag paragraph, never just reword it. Keep plain lines that are alive.
- After a big merge, run one more fresh-eyes reviewer on the result.

## 6b. Thought audit (runs with the other checkers in 6c; after merging, it runs once more, alone, on the changed lines)

- One separate agent per chapter, prompt = the whole of `.claude/skills/author-voice/thought-audit.md`. It judges every italic thought one by one, including lines that came from reviewers' suggestions.
- Apply its fixes, run `tools/lint_chapter.py` again, and if any thought changed, run the audit once more. **Re-checks judge only the lines that changed since the last full pass** (plus the overall rhythm); a line that passed a full audit isn't reopened unless the author flags it. Otherwise audits flip on the same lines and a chapter never finishes. Any FIX the merger rejects is written into the recorded report with the reason. Nothing reviewers wrote goes to the author without passing this.

## 6c. Review: one parallel round, merge once, one re-check round (pipeline v2, 2026-12-16)

The author asked for separate agents each checking their own thing, run in parallel, used efficiently. Plan reviewed by a separate agent (`reports/Pipeline v2 proposal.md`).

**Before trusting the hunters (once, and again whenever a hunter prompt changes): calibration.** Run both hunters on old chapter versions from git that still contain rejected lines (e.g. `git show 53033b4:chapters/arc-01/0002.md`, `git show 7d3878c:chapters/arc-01/0002.md`) and on the approved lines in `voice-examples.md` section 3. Record catch rate and false flags in `reviews/calibration.md`. Target: most rejected lines caught, almost no approved lines flagged. If not, fix the prompt, not the rules. Also run `python3 tools/test_lint.py`: lint must flag every lint-tagged rejected line.

**Round 1: all agents in parallel, in one message.** Each is a separate agent with one job, prompt = the whole of its file in `.claude/skills/author-voice/`; each writes its own report to a file (first line `chapter-sha256: <hash>`), recorded with `review_gate.py record`. Never write or stitch a report by hand.

| Gate step | Prompt file | Owns |
|---|---|---|
| `hunt-shape` | `hunter-shape.md` | every sentence: AI/textbook shapes (includes the no-ai-slop checklist) |
| `hunt-sense` | `hunter-sense.md` | every sentence: would he really think/do this here? |
| `thought-audit` | `thought-audit.md` | italic thoughts |
| `reaction-audit` | `reaction-audit.md` | reaction beats: order, naturalness, closers, mood |
| `stakes` | `stakes-check.md` | reaction size, needs drive actions, the world feels hard, carry-over |
| `continuity` | `continuity-check.md` | position, time, body, objects, physics, canon, clarity |
| `pov-secrets` | `pov-canon-check.md` | only what he knows; secrets hidden; threads |
| `shape` | `shape-check.md` | length, ending at a natural pause, payoff, hook, pacing |
| `voice-match` | `voice-match.md` | every paragraph against `ss-rulebook.md` and the Shadow Slave benchmark chapter: no point-after-point, attitude and reasoning like the benchmark |
| `foreshadow` | `foreshadow-check.md` | lore and the future plan: plants, hints too pointed, contradictions, threads |
| `meaning` | `meaning-check.md` | what the chapter is quietly about; depth carried by action, nothing stated |
| `fun` | `fun-check.md` | fun beats: his honest funny or cool reactions at big moments, no AI humour, not just description |
| `pace` | `pace-check.md` | every paragraph earns its place (story, lore or a fun/scary beat); no re-description, no walking around, a fast opening |
| `fresh-eyes` | `reviewer-prompt.md` | a reader's whole-chapter view |
| `sections` | `reviewer-prompt.md` + one section's text (`tools/split_sections.py`) | one agent per section, all in parallel; recorded together as one report |
| `slop` (from 0004) | `slop-pass.md` | the no-ai-slop eval, item by item |
| `series` (from 0004) | `series-check.md` + `tools/series_lint.py` | against the 3 previous chapters (across arcs): repeated beats and tics, same-shape loops, no movement, quiet threads |
| `reader-sim` (from 0004) | `reader-sim.md` | 3 simulated readers read the book so far (`tools/context.py NNNN --role reader`: summaries, then the last ~5 chapters in full): would they click next, where did they get bored |
| `progression` (from 0004) | `progression-check.md` | he grows or gets closer; the growth is earned, felt, seen and used; evolution beats; numbers fit the script |
| `heart` (from 0004) | `heart-check.md` | an emotional pull in every chapter (his real wounds; big ones planned per arc); an ensemble score of 3 readers |
| `natural` (from 0004) | `forced-check.md` | nothing feels forced: every requested beat has a cause in the scene, the right timing and size, and no seams; it gets moved or cut rather than forced |
| `numbers` (from 0004) | `tools/check_numbers.py` via `review_gate.py numbers` | every system line is in the house format (`bible/system-format.md`, checked by `tools/sysfmt.py`: bars, 【】, `--`, `???`, whole numbers) and matches the engine (`tools/game/`, via `tools/stats.py`) at some point of the chapter's logged events |

Agents flag; they don't write replacement prose. Each problem has one owner (table above); others may note it but not rewrite it.

**Merge once.** The main Claude merges every report in one go and writes `reviews/NNNN/merge-log.md`: each flag as fixed or rejected with a reason. Fixes replace a line with what he would actually do or think; a plain cut only when nothing goes flat (note "lost life?" for every cut). Approved lines (section 3) are never changed unless the author asks.

**Round 2+: re-check.** All agents again in parallel, on the changed lines only. Repeat until every role reports no real problems (author, 2026-12-16: "until all roles say it's good"). If two rounds in a row flip the same line back and forth, stop on that line and list it for the author instead.

**Author.** Send `exports/NNNN.txt` plus `exports/NNNN.numbered.txt` (`python3 tools/number_paragraphs.py NNNN`), so the author can answer "P14: AI". Every line the author flags goes the same day into voice-examples section 2, `tests/rejected_lines.txt`, a lint pattern if it has a shape, and the hunters' examples.

## 7. Bookkeeping

- List every new name, creature, fact or detail at the bottom of the outline under "New details invented in the draft".
- Update the main character's CURRENT STATE, and `STATE.md` (last chapter, next step).
- Note any thread planted in `plot/threads-open.md`.
- **Summaries (required; the context loader reads older chapters only through them):** follow `python3 tools/make_summaries.py prompt NNNN` to write `summaries/arc-NN/NNNN.md` (L1) and `NNNN.short.md` (L2), then `python3 tools/make_summaries.py check NNNN`. At an arc's end, also `_arc.md` (`make_summaries.py prompt-arc NN`), and tag `end-arc-NN`. `python3 tools/make_summaries.py missing` must print nothing before a batch starts.

## 8. Deliver

- Record the final reports of every step in the table above on the final text, then `python3 tools/review_gate.py check <chapter>` must pass.
- `python3 tools/export_chapter.py NNNN` (a number or the path; any arc), then send `exports/NNNN.txt`.
- Tell the author in plain words what happens and what changed. No stats, no process talk.
- Commit and push.

## 9. When the author criticises anything

In the same turn: fix it, add the bad line and the fix to `voice-examples.md` section 2, add the lesson to `author-voice` ("Learned from the author"), add a red flag to `reviewer-prompt.md` if it's a new pattern, and a check to `tools/lint_chapter.py` if it's a word or phrase. Commit.
