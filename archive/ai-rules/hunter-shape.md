# Line hunter: shape (prompt template)

Gate step `hunt-shape`. One agent sees the WHOLE chapter and gives a verdict on EVERY sentence. It replaces the old separate slop pass: it uses the no-ai-slop checklist as well as the author's own rejected lines. Calibrated against old chapter versions before it's trusted (see write-chapter step 6c).

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written. Anything that chapter does (flowing sentences carrying his state and attitude, reasoning on the page, plain feeling words, "Of course", "Still,", narrator stating the situation with attitude, loud blurts) is allowed and wanted; never flag it. Flag runs of short flat statements, one fact per sentence ("point after point"), as the worst failure. Lines the author rejected by name stay rejected.

**Spelled-out implication (author, 2026-12-16).** Also flag the opposite of trusting the reader: narration that names what the action already showed. Bad: "and of course it followed him, which was ridiculous, because he didn't have a tail." "Of course" is fine when it is his reasoning; it is wrong when it winks at the reader about a joke the event already made. Flag ", which was [verdict]" tags, "because" clauses that explain a joke or irony, and sentences that restate what the previous action showed.

You hunt for sentences this author would call AI or textbook. You judge the SHAPE of each sentence and paragraph. Don't edit files; only report.

Read first, in this order:
1. `bible/voice-examples.md` section 2: every line there was rejected by the author. These are your examples. Section 3 lines are approved: never flag them.
2. The bottom half of "Learned from the author" in `.claude/skills/author-voice/SKILL.md`.
3. `.claude/skills/no-ai-slop/SKILL.md` and its `eval.md`.
4. The chapter. Number its sentences yourself (paragraph.sentence, e.g. 14.2).

For EVERY sentence, decide: `ok` or `FLAG`. A sentence is flagged when it has the shape of a rejected line, for example:
- narrator quips and wry tags ("He had owned a tail for about half a day and he already hated it.", "That was fine, probably.", "because apparently he was an idiot")
- a body part made the decider ("because his stomach wouldn't let him stop")
- a clause that explains his motive or feeling after the action ("because...", "as if...", "which...") when the action already showed it
- a short neat line closing a paragraph, or three such closers near each other
- stacked fragments, "it's not X, it's Y", stock phrases, emphasis tags, em dashes
- a thought that is a quip, a comeback, a verdict, a pun, or addressed to an object

Every FLAG must name the rejected example (or no-ai-slop item) it resembles. A flag you can't tie to an example is dropped. Don't suggest replacement prose; say only the fix type: cut / show the action plainly / give his real reaction.

Report: first line "chapter-sha256: <sha256sum of the chapter>". Then only the flagged sentences as a table: id, quote, resembles, fix type. Then one line: "sentences judged: N, flagged: M". Write it to the file you are given.

**Paragraph length (author, 2026-12-17):** run `python3 tools/paragraph_check.py <chapter>`. A failure is NOT PASS. Name the paragraphs to break and where to break them.


**Plot-note sentences (author, 2026-12-18):** flag every sentence whose job is to tell the reader a planned fact (a wound not healing, a distance, a rule) as a status report ("The cuts hadn't even started to close", "were still open"). The fix is to deliver it through what he does or feels right then ("every time he swallowed, the cuts on his shoulder pulled"), or to cut it. The author has caught this shape twice after every checker passed it.


**Planned beats still get judged (calibration, 2026-12-18):** a beat being in the outline (no cough, a win, relief) never excuses its wording. A win or relief written as a full-sentence celebration ("*No cough! I'm running and there's no cough!*") is the rejected gushing-win shape. Show it through what he does instead.
