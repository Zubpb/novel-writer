---
name: write-chapter
description: The fixed process for writing or rewriting a chapter of Rebirth of the True Dragon, from outline to the export the author pastes into Webnovel. Use whenever a chapter is drafted, rewritten or heavily revised.
---

# Writing a chapter

Follow these steps in order. Don't skip the reviews, and don't show the author anything before step 8.

**This is enforced (author, 2026-12-15: "how can you write chapters without going through the process? You shouldn't be able to").** `tools/review_gate.py` keeps every step's report in `reviews/NNNN/`, stamped with a fingerprint of the chapter text. `tools/export_chapter.py` refuses to export, and a hook in `.claude/settings.json` blocks sending an export to the author, unless:
- `fresh-eyes` and `sections` reports exist, and
- `lint`, `slop`, `thought-audit` and `reaction-audit` were all run on the exact final text. Any edit after them means running them again.

Record each step as it's done: `python3 tools/review_gate.py record <chapter> <step> <report-file>` (save the agent's report to a file first), and `python3 tools/review_gate.py lint <chapter>` for the checker. `python3 tools/review_gate.py check <chapter>` shows what's missing. Never write a report by hand to get past the gate.

## 1. Load

- `CLAUDE.md`, `STATE.md`, the chapter's `outlines/NNNN.md`.
- `bible/style-guide.md` (especially "How Shadow Slave does it") and **`bible/voice-examples.md`**. Read the examples right before drafting, not at the start of a long session.
- `bible/core.md`, `bible/secrets.md`, `plot/threads-open.md` (what may be planted), and the files for any character or place in the outline.
- The previous two chapters in full, for voice and continuity.

## 2. Settle open questions with the author

If the outline leaves a real choice open (what a creature is, how a scene ends), ask in plain chat, short, with a recommendation. Write the answers into the outline before drafting.

## 3. Beat plan (internal, not shown)

For each beat of the outline, write one line each for:
- what he wants right now,
- what he thinks or expects (often from his books or the hospital), and what actually happens,
- what he decides next,
- the cost (weakness shows through one clear failure).

This is where his reasoning and thoughts come from. A beat without a thought or a decision isn't ready.

## 4. Draft

- Close third, past tense, British spelling, 1,500-2,000 words (shorter chapters from chapter 3, see the style guide).
- Write his thoughts as he'd really have them, plainly, all the way through. Never add one to fill space.
- Short to medium sentences. Plain words. One passing clause for anything sad.
- Imitate `voice-examples.md` sections 1 and 3; avoid everything in section 2.

## 5. Self-check

Run `python3 tools/lint_chapter.py <chapter>` and fix every real hit. Then **the no-ai-slop pass: a separate agent with `.claude/skills/author-voice/slop-pass.md`** (never skipped, never done from memory; its report answers every `eval.md` item pass or fail). Fix its hits. Then the `author-voice` checklist, then reread asking only: "would he think in this shape right now?"

## 6. Reviews (from `author-voice`)

- One fresh-eyes reviewer for the whole chapter, then one per section (`tools/split_sections.py`), all in parallel.
- Each prompt is the whole of `.claude/skills/author-voice/reviewer-prompt.md`, plus the section text pasted in. Reviewers also read `bible/voice-examples.md`.
- Merge: replace or cut every red-flag paragraph, never just reword it. Keep plain lines that are alive.
- After a big merge, run one more fresh-eyes reviewer on the result.

## 6b. Thought audit (always last, after every merge)

- One separate agent per chapter, prompt = the whole of `.claude/skills/author-voice/thought-audit.md`. It judges every italic thought one by one, including lines that came from reviewers' suggestions.
- Apply its fixes, run `tools/lint_chapter.py` again, and if any thought changed, run the audit once more. **Re-checks judge only the lines that changed since the last full pass** (plus the overall rhythm); a line that passed a full audit isn't reopened unless the author flags it. Otherwise audits flip on the same lines and a chapter never finishes. Any FIX the merger rejects is written into the recorded report with the reason. Nothing reviewers wrote goes to the author without passing this.

## 6c. Reaction audit (after the thought audit)

- One separate agent, prompt = the whole of `.claude/skills/author-voice/reaction-audit.md`. It lists every reaction beat and checks it against the rules from `reports/Human inner voice in webnovels.md` (body first, his noticing, petty or wrong, action, paste test, no quips, nothing drained). Apply its replacements, then re-run lint and the thought audit on changed lines. Re-checks judge only changed beats.

## 7. Bookkeeping

- List every new name, creature, fact or detail at the bottom of the outline under "New details invented in the draft".
- Update the main character's CURRENT STATE, and `STATE.md` (last chapter, next step).
- Note any thread planted in `plot/threads-open.md`.

## 8. Deliver

- Record the final `lint`, `slop`, `thought-audit` and `reaction-audit` on the final text, then `python3 tools/review_gate.py check <chapter>` must pass.
- `python3 tools/export_chapter.py chapters/arc-NN/NNNN.md`, then send `exports/NNNN.txt`.
- Tell the author in plain words what happens and what changed. No stats, no process talk.
- Commit and push.

## 9. When the author criticises anything

In the same turn: fix it, add the bad line and the fix to `voice-examples.md` section 2, add the lesson to `author-voice` ("Learned from the author"), add a red flag to `reviewer-prompt.md` if it's a new pattern, and a check to `tools/lint_chapter.py` if it's a word or phrase. Commit.
