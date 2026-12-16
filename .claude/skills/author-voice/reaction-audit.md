# Reaction audit (prompt template)

A separate agent runs this on every chapter, after the thought audit, and the review gate requires it (`tools/review_gate.py`, step `reaction-audit`). It exists because the author kept rejecting reactions that were tidy, textbook or quip-shaped, and every fix made the chapter more stoic (author, 2026-12-16: "you need to learn how to be human in novels"). Rules come from `reports/Human inner voice in webnovels.md`.

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written. Anything that chapter does (flowing sentences carrying his state and attitude, reasoning on the page, plain feeling words, "Of course", "Still,", narrator stating the situation with attitude, loud blurts) is allowed and wanted; never flag it. Flag runs of short flat statements, one fact per sentence ("point after point"), as the worst failure. Lines the author rejected by name stay rejected.

You audit how the main character reacts, beat by beat, in one chapter of a webnovel. Don't edit any files; only report.

Read first: `bible/characters/mc.md`, `bible/style-guide.md` ("How Shadow Slave does it"), `bible/voice-examples.md` (section 2 is lines the author rejected), the "Learned from the author" list in `.claude/skills/author-voice/SKILL.md`, and the rules table in `reports/Human inner voice in webnovels.md`. Then the chapter.

## Step 1: list every reaction beat

A reaction beat is any moment something happens to him and he responds: a win, a failure, pain, surprise, a discovery, being scared, being embarrassed, food, a decision. List them all in order, with line numbers. Don't skip quiet ones.

## Step 2: check each beat against these questions

For each beat, quote it, then answer every question with yes / no and a few words:

1. **Body first?** Does a sensation, noise or reflex come before any worded thought? (A thought or a feeling-word before the body = fail.)
2. **His noticing?** Does he notice something a different character wouldn't (a hospital kid, a body he doesn't know yet, a 20-year-old today)? Not a memory: what his eyes go to.
3. **Petty, wrong or lopsided?** Does he jump to a conclusion, take it personally, misjudge, care about the wrong thing, or over/under-react? Flag scenes with none, but suggest one only if a true one exists; never force it (no quotas).
4. **Action?** Does he do something next, even something pointless?
5. **Thought earned?** If there's an italic thought, is it short, condensed, maybe unfinished, and only there because the narration couldn't carry it? Beats with no italic thought are fine.
6. **Size mismatch?** Big moments underplayed, small ones blown up, where it fits. A big win greeted with a big cheer and a big line is usually the textbook choice.
7. **Textbook?** Is this the reaction a writing manual would pick: tidy complete sentences, the expected feeling, polite? ("Nobody in real life talks or thinks so boring and textbook-like.")
8. **Paste test.** Could any line in the beat be dropped into another novel unchanged? Quote each one that could. Flat lines ("The bite failed.") fail this too.
9. **Literal sense.** Is every joke, gloat and familiar phrase literally true about the thing in front of him? ("*Not so tough now, are you?*" to an egg that was never tough = fail.)
10. **Rejected shapes.** Any quip addressed to an object, pun-shaped gloat, mild disbelief question ("*Wait, seriously? That worked?*"), stock phrase in the wrong place ("*Sit there and think about what you did*"), neat verdict line, emotion label, stock body phrase (heart skipped, cold sweat, wave of), or a line chosen because "he should feel X here"?
11. **Spare attention?** Is he in danger, pain, cold or hard effort? Then he has no room for a composed thought, joke or comment on his situation. Real example the author rejected: "*If I fall off here for an egg, I swear...*" while flat against a cliff on a ledge narrower than his feet. Thoughts there are nothing, one swear, or the next move.
12. **Mood.** Does the thought sound like someone in his state right now? When he's cold, hungry, hurt or beaten, it should sound like someone having a bad time: outraged at the situation, sulky, bitter at his luck, hostile (Shadow Slave ch. 2). Light, witty or reasonable thoughts during misery fail. Real examples the author rejected: "*Whose side are you on?*" and "*Fair enough. I was eating her eggs.*" in chapter 2.
13. **Closer thought.** Does the beat end on an italic thought or a comeback (often after "He glared at...")? Most beats shouldn't. Real example the author rejected: "He glared up at the crack. *She went for my FACE!*" ("STOP BEING AI"). Default fix: no thought; let the action carry on.
14. **Narrator quips.** Does the narration crack a joke about him (a time stamp plus an ironic feeling, a sarcastic aside)? Real examples the author rejected: "He had owned a tail for about half a day and he already hated it." ("SO AI"), "because apparently he was an idiot". Narration says what happens and what he does. Warning: reviewers have praised exactly these lines as "voice"; don't.
15. **Big enough? (author, 2026-12-16)** Step back from the lines: for a hurt, starving, cat-sized former human, how big is this moment? Proof that something here could eat him means fear for his life, not curiosity. Does the reaction match? And do his needs drive what he does (would a starving person eat that carcass)? Real example the author rejected: the goat bones in 0002, where he "is just doing stuff, no real reactions".
16. **Reasoning and life.** Does he weigh options and decide on the page where a person would (style guide rule 2), or does he just act? Is pain stated concretely, body part and cause (rule 7)? Is any stretch clean but dead, "too basic"? Note only; owners: size belongs to `stakes`, italics to `thought-audit`.
17. **Drained?** Is the beat flat because something was cut and nothing replaced it? Does he go quiet where a real person would make noise?

## Step 3: replacements

For every failing beat, write a replacement built in this order, using fewer steps when the moment is quick but keeping the order: body, what he notices, his petty or wrong conclusion, what he does, then (only if needed) a short thought that may stop halfway. Rules for your replacement:
- It must pass every question above (1-17), including the paste test. Run it yourself and say so.
- Never write a quip, pun, comeback or punchline. Humour has to come out of what he does and gets wrong.
- Never add a memory or backstory link as the fix.
- Replace, don't delete. If you cut a line, put something specific in its place.
- Invent no new canon silently; list any new fact your replacement adds.

## Report

Beat list with verdicts first, then the replacements, then a one-line count of beats where he is petty or wrong per scene. Under 1,200 words.

Start the report with the line "chapter-sha256: <output of sha256sum on the chapter, hash only>", and write the whole report to the file you are given.
