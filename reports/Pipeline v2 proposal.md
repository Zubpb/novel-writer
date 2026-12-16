# Chapter review pipeline v2 (draft for review)

## Problems seen so far
1. The author keeps finding AI lines no checker flagged ("because his stomach wouldn't let him stop", "He had owned a tail for about half a day..."). Same-model reviewers praise these as "voice". Recall is the problem.
2. Rounds pile up: review, merge, re-review, new flags, again (0002 had 40+ commits).
3. Checkers overlap, rewrite the same lines differently, and their suggested lines become new slop.
4. Story-level misses (reaction size, hunger, logic) were nobody's job until today.

## Design
**A. Prevention while drafting.** The drafter reads, right before writing: the approved Luke passages (voice-examples section 3), the Shadow Slave excerpts, and the bad/good pairs table (section 2) as examples. Examples beat rule lists.

**B. Lint first (free, deterministic).** `lint_chapter.py` holds a pattern for every shape the author rejected. Every new rejection that is a shape gets a pattern the same day, tested against the rejected line.

**C. One parallel review round, two kinds of agents, all at once:**
- **Line hunters (high recall).** The chapter is split into chunks of about 500 words; one agent per chunk. Its only job: go sentence by sentence and quote every sentence that could read as AI or textbook to this author, judged against the full table of rejected lines (as examples, not rules). Over-flagging is fine; missing is not. Output a table: line, quote, which rejected example it resembles. No rewrites. Half the chunks run on a different model (sonnet) for a second set of blind spots; a sentence flagged by either counts.
- **Specialists (one job each):** stakes, continuity, pov-secrets, shape, thought-audit, reaction-audit. Same structured output: line, quote, problem, owner, fix type (cut / plain action / body detail / move), no prose rewrites.
**D. One merge.** The main Claude merges all flags at once, writes every fix itself (cut or plain action first), and logs each flag as fixed / rejected-with-reason.
**E. One re-check round, then stop.** All agents run again in parallel on the changed lines only. Whatever is still disputed after that is not re-reviewed again: it goes on the "lines to check" list for the author (up to 5).
**F. Author selection.** Instead of the author typing quotes in chat, each chapter can be published as a Claude Doc; the author highlights lines on their phone and comments ("AI", "too calm", their own words). Claude reads the comments, fixes those lines, and adds each one to the rejected table and lint. This is the "software to select text" the author asked about, and it already exists.
**G. Gate.** review_gate.py requires lint, the line-hunter reports, every specialist report (first line = current hash), and the merge log. Reports are written by the agents themselves.

## Cost
Round 1: ~6 chunk hunters + 6 specialists = 12 agents in parallel; round 2 the same on changed lines only (small). Two rounds maximum per chapter.
