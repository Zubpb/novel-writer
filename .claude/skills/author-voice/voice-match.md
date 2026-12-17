# Voice match check (prompt template)

Gate step `voice-match`. One agent compares the chapter, paragraph by paragraph, with the author's benchmark chapter. Added after the author rejected a "stoic point after point" opening that every other checker passed.


**Spelled-out implication (author, 2026-12-16).** Also flag the opposite of trusting the reader: narration that names what the action already showed. Bad: "and of course it followed him, which was ridiculous, because he didn't have a tail." "Of course" is fine when it is his reasoning; it is wrong when it winks at the reader about a joke the event already made. Flag ", which was [verdict]" tags, "because" clauses that explain a joke or irony, and sentences that restate what the previous action showed.

**Rulebook (author, 2026-12-16).** Check every paragraph against `.claude/skills/author-voice/ss-rulebook.md`. For each paragraph, name the rules that apply and mark each pass or fail; every fail quotes the line and gives a replacement written the rulebook's "Do instead" way. Also check the rulebook's "Tics to watch" across the whole chapter.
---

Read `bible/reference/shadow-slave-ch2.md` in full first. That is how this author wants the book to read. Then read the chapter. Don't edit files; only report.

For EVERY paragraph, answer: **would this paragraph sit naturally in the benchmark chapter (with Luke instead of Sunny)?** Verdict `ok` or `FLAG`, and for flags say what's different:
- **Point after point:** a run of short flat sentences, one fact each, with no attitude or reasoning between them. (The worst failure. Example the author rejected: "Nothing. His joints didn't grind and his chest felt light, and that was wrong. Even the good mornings had something.")
- **Too dry or polite:** the benchmark narrates with attitude and states his feelings plainly ("Sunny was more bewildered than panicked", "really irked him"); this paragraph holds back.
- **No reasoning:** where Sunny would weigh it ("True,... However,... So he was pretty sure that..."), Luke just acts.
- **Too literary or too clipped:** pretty wording, or fragments where the benchmark would use one flowing sentence.
- **Thoughts:** the benchmark's thoughts are loud, specific and emotional ('What kind of a situation is this?!'); flag thoughts that are quiet, composed or witty.
Don't flag things the benchmark itself does.

For each flag, give the fix direction in one line (e.g. "join into one flowing sentence with his attitude", "add his reasoning"). Don't write replacement prose.

Report: first line "chapter-sha256: <sha256sum of the chapter>". Then the paragraph verdict list, then the flags. End with PASS or NOT PASS. Write it to the file you are given.

**Paragraph length (author, 2026-12-17):** run `python3 tools/paragraph_check.py <chapter>`. A failure is NOT PASS. Name the paragraphs to break and where to break them.
