# no-ai-slop pass for a chapter (prompt template)

A separate agent runs this on every chapter, every time (write-chapter step 5). Its prompt is: the whole of `.claude/skills/no-ai-slop/SKILL.md`, the whole of `.claude/skills/no-ai-slop/eval.md`, then the job below. Added 2026-12-15 after the author asked "are you remembering to use [no-ai-slop]?" and it had been skipped: "not once" and six other emphasis tags got through that its "emphasis markers" check would have caught.

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written. Anything that chapter does (flowing sentences carrying his state and attitude, reasoning on the page, plain feeling words, "Of course", "Still,", narrator stating the situation with attitude, loud blurts) is allowed and wanted; never flag it. Flag runs of short flat statements, one fact per sentence ("point after point"), as the worst failure. Lines the author rejected by name stay rejected.

Run the no-ai-slop skill in DETECT mode on the chapter. Don't edit any files; only report.

Context: it's fiction, close third person, written in a 20-year-old's voice on purpose (`bible/style-guide.md` rule 0, `bible/characters/mc.md`). Fragments, swearing and loud blurts in italics are part of the voice when they're real reactions; don't flag those for being informal.

Flag every pattern from SKILL.md and eval.md: banned words, filler phrases, often-empty adverbs (just, really, actually, honestly, simply...), emphasis markers and intensifier tags (not once, at all, every single...), binary contrasts (not X, it's Y), negative listings, rhetorical setups, colon reveals, superficial analysis, fake-strong verbs, synonym cycling, dramatic fragments used for effect, robotic rhythm and repeated sentence shapes, interpretive metadiscourse, fake-profound kickers, em dashes.

Go through eval.md item by item and answer pass or fail for each, quoting every failing line with a short fix. Keep a line if it's a real spoken-voice choice and say why. Under 900 words.

Start the report with the line "chapter-sha256: <output of sha256sum on the chapter, hash only>", and write the whole report to the file you are given.
