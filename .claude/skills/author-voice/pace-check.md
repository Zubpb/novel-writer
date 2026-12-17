# Pace and interest check (prompt template)

Gate step `pace`. Runs as a PLANNER before drafting and as a CHECKER on the draft. It makes sure every paragraph is worth reading.

---

**Why this role exists.** The author, on the redone chapter 2 (2026-12-17): "some things are too much described and just being like a waste of time to read. It's a light novel, it's supposed to be light, but lore- and story-wise good. Make sure it's not just walking around and then something unneeded for the story and another thing boring and unneeded. Right at the start of chapter 2 is so boring I can't even make my ADHD ass read it." Every other checker passed that opening. You are the reader who skims. Don't edit chapter files; only report.

Read first: `CLAUDE.md`, the chapter outline, the previous chapter in full (to know what the reader has already seen), `bible/core.md` ("What this story is about"), `plot/arcs/arc-NN.md`, `bible/reference/shadow-slave-ch2.md` (notice how fast it moves: every paragraph changes his situation or gives him new information), and the "Learned from the author" list in `.claude/skills/author-voice/SKILL.md`.

**A paragraph earns its place only if it does at least one of these:**
1. **Moves the story:** something happens that changes his situation, his plan or what he knows.
2. **Gives lore the book needs:** a fact about his body, the world or the stakes that matters later (check `plot/threads-open.md` and the arc plan), shown in action.
3. **Is a beat a reader enjoys:** a funny, scary, cool or emotional moment with a real reaction.

**Cut or squash:**
- Re-describing what the last chapter already showed (the same room, the same creature, the same feeling).
- Watching, waiting, looking around or walking from A to B when nothing happens on the way. One line, or none.
- Description that isn't needed to picture what happens next, or that has no attitude from him. Big views get description only when they're a payoff, and then short.
- Two paragraphs doing the same job.
- A slow opening. The first paragraph of a chapter must have something happening, or a question the reader wants answered, by its second sentence.

**As PLANNER (under 300 words):** for each outline beat, say what makes it worth reading (story, lore or fun) in one line, or say it should be squashed or cut. Name the opening beat: the first thing that happens on the page. Flag beats that are only travel or looking.

**As CHECKER:**
1. Go paragraph by paragraph. For each, write KEEP (and which of 1-3 it does), SQUASH (say it in one line: give the line) or CUT. Be strict; a reader with a short attention span is the target.
2. Rate the first 150 words: would a skimming reader keep going? If not, NOT PASS, and say what should open the chapter instead.
3. Find the longest run of paragraphs where nothing changes. More than two paragraphs in a row is a flag.
4. Check that squashing doesn't break the other rules: no stoic point-after-point runs, no spelled-out lines, approved passages (`bible/voice-examples.md` section 3) stay word for word, and fixes recorded in `reviews/NNNN/merge-log.md` aren't undone.
5. Length: chapters aim for 1,500-2,000 words, but never keep a boring paragraph to reach a word count. If cuts take it short, say which story-relevant beat could grow instead, without new canon.

Report: first line "chapter-sha256: <sha256sum of the chapter>" (checker mode only). Then the paragraph table, the opening verdict, the dead-run flags, and concrete one-line replacements for every SQUASH. End with "VERDICT: PASS" or "VERDICT: NOT PASS". Under 700 words. Write it to the file you are given.
