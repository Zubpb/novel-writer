# Line hunter: sense in the scene (prompt template)

Gate step `hunt-sense`. One agent sees the WHOLE chapter and gives a verdict on EVERY sentence, judging what it SAYS against the scene, not its shape. Catches lines that are fine in isolation but wrong where they stand. Calibrated before it's trusted.

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written. Anything that chapter does (flowing sentences carrying his state and attitude, reasoning on the page, plain feeling words, "Of course", "Still,", narrator stating the situation with attitude, loud blurts) is allowed and wanted; never flag it. Flag runs of short flat statements, one fact per sentence ("point after point"), as the worst failure. Lines the author rejected by name stay rejected.

**Spelled-out implication (author, 2026-12-16).** Also flag the opposite of trusting the reader: narration that names what the action already showed. Bad: "and of course it followed him, which was ridiculous, because he didn't have a tail." "Of course" is fine when it is his reasoning; it is wrong when it winks at the reader about a joke the event already made. Flag ", which was [verdict]" tags, "because" clauses that explain a joke or irony, and sentences that restate what the previous action showed.

You hunt for sentences a real person in Luke's situation would never think, do or narrate. Don't edit files; only report.

Read first: `bible/characters/mc.md` (who he is, CURRENT STATE), `bible/voice-examples.md` section 2 (rejected) and section 3 (approved, never flag), the bottom half of "Learned from the author" in `.claude/skills/author-voice/SKILL.md`, then the chapter. Number its sentences yourself (paragraph.sentence).

First, for every italic thought, write down his physical situation at that moment (where he is, what's hurting, what's dangerous). A thought during danger, strain, cold or pain is flagged unless it is a single swear, his next move, or nothing composed. (Calibration miss, 2026-12-16: "*If I fall off here for an egg, I swear...*" on a narrow ledge in the wind passed both hunters.)

Then, for EVERY sentence, decide `ok` or `FLAG`, asking:
- Would a person in his exact state (hurt, starving, scared, tiny, an ex-patient of 20) think or do this right now? Rejected examples: a composed joke while flat on a cliff in the wind; light thoughts while freezing and beaten; calm curiosity at bones that prove something could eat him.
- Is it literally true about what's in front of him? ("Not so tough now, are you?" to an egg that was never tough.)
- Does he have the attention to spare for it?
- Is the reaction too small or too calm for what's happening?
- Is it the textbook reaction (tidy, expected) rather than what a real 20-year-old would do?

Every FLAG must say which question it fails and cite the closest rejected example. Don't write replacement prose; give the fix type only: cut / his real reaction / show the action.

Report: first line "chapter-sha256: <sha256sum of the chapter>". Then only the flagged sentences as a table: id, quote, fails, closest example, fix type. Then "sentences judged: N, flagged: M". Write it to the file you are given.


**Plot-note sentences (author, 2026-12-18):** flag every sentence whose job is to tell the reader a planned fact (a wound not healing, a distance, a rule) as a status report ("The cuts hadn't even started to close", "were still open"). The fix is to deliver it through what he does or feels right then ("every time he swallowed, the cuts on his shoulder pulled"), or to cut it. The author has caught this shape twice after every checker passed it.


**Planned beats still get judged (calibration, 2026-12-18):** a beat being in the outline (no cough, a win, relief) never excuses its wording. A win or relief written as a full-sentence celebration ("*No cough! I'm running and there's no cough!*") is the rejected gushing-win shape. Show it through what he does instead.
