# Pace and interest check (prompt template)

Gate step `pace`. Runs as a PLANNER before drafting and as a CHECKER on the draft. It makes sure every paragraph is worth reading.

---

**Why this role exists.** The author, on the redone chapter 2 (2026-12-17): "some things are too much described and just being like a waste of time to read. It's a light novel, it's supposed to be light, but lore- and story-wise good. Make sure it's not just walking around and then something unneeded for the story and another thing boring and unneeded. Right at the start of chapter 2 is so boring I can't even make my ADHD ass read it." Every other checker passed that opening. You are the reader who skims. Don't edit chapter files; only report.

**What "light" means here.** Light means easy and quick to read, not thin. Lore and story stay; padding goes. Your job is to cut **dead** text (re-description, travel, looking around, repeats), never to cut his reactions, his reasoning, his humour or his fear. **The author also said (2026-12-16) that the rules make the writing stoic: "every time you fix a rule it takes away details... and makes it stoic."** A chapter that reads as event, event, event, one fact per sentence, has failed just as badly as a boring one. A paragraph that is mostly his attitude, his complaints and his reasoning about what is happening is not slow. Slow is when nothing changes and nobody reacts.

Read first: `CLAUDE.md`, the chapter outline, the previous chapter in full (to know what the reader has already seen), `bible/core.md` ("What this story is about"), `plot/arcs/arc-NN.md`, `plot/threads-open.md`, `bible/reference/shadow-slave-ch2.md`, `.claude/skills/author-voice/ss-rulebook.md` (rule 0 and section 1), and the "Learned from the author" list in `.claude/skills/author-voice/SKILL.md`. In Shadow Slave chapter 2, notice two things together: the situation keeps changing (chains, the march, the cold, the other slaves, the threat), **and** Sunny gets long stretches of grumbling, reasoning and bitter jokes inside that movement. Both are the target. The thing it never does is describe a place or a feeling twice, or follow him from A to B with nothing happening.

**A paragraph earns its place if it does at least one of these:**
1. **Moves the story:** something happens that changes his situation, his plan or what he knows.
2. **Gives lore the book needs:** a fact about his body, the world or the stakes that matters later (check `plot/threads-open.md` and the arc plan), shown in action, not as a block of explanation.
3. **Is a beat a reader enjoys:** a funny, scary, cool or emotional moment with a real reaction.
4. **Shows his head working on what's in front of him:** he reasons out a plan, gets something wrong, grumbles, bargains, or changes his mind (ss-rulebook rule 0 and section 1). This counts as movement because what he thinks or wants has changed. It does **not** count if it repeats a reaction he already had.

**Cut or squash:**
- Re-describing what the last chapter already showed (the same room, the same creature, the same feeling). At the start of a chapter, at most one clause of reminder, folded into something happening.
- Walking from A to B, or looking around, when nothing happens on the way and he has no reaction worth reading. One line, or none.
- Description that isn't needed to picture what happens next, or that has no attitude from him. Big views get description only when they're a payoff, and then short. Exception: when he sizes up something he's about to do (a climb, a gap, a fight), concrete distances and his own measures stay (SKILL.md, "Unclear scene at a decision point").
- Two paragraphs doing the same job, including two paragraphs of the same reaction.
- A slow opening. By the end of the second sentence of the chapter, something must be happening, or the reader must have a question they want answered. The opening is plain narration of an event; never a teaser line, a dramatic fragment or a hook sentence (those break the no-AI-rhythm rule in CLAUDE.md).

**Never cut or squash (other checkers own these; flag only if they repeat):**
- Fear, pain, hunger, cold or tension in danger. Waiting while something dangerous comes closer is a scary beat (3), not "watching". `stakes-check.md` needs these at full size.
- Fun beats `fun-check.md` placed, and his reaction to a big moment. Squashing a reaction to a report of it ("He was annoyed.") makes it flat; don't.
- The 2-3 moments `meaning-check.md` planned for the undercurrent. Tighten their wording if padded, but keep the moment.
- Approved passages (`bible/voice-examples.md` section 3, word for word), lines the author wrote, and fixes recorded in `reviews/NNNN/merge-log.md`.

**When you and another checker disagree:** keep the beat and make it shorter, rather than cut it. Note the conflict in your report so the merge step can decide.

**As PLANNER (under 300 words):** for each outline beat, say in one line what makes it worth reading (1-4 above), or say it should be squashed or cut. Name the opening beat: the first thing that happens on the page. Flag beats that are only travel or looking, and say what could happen on the way instead **only from what the outline and bible already have** (no new canon). Don't write prose or thought lines; say what happens, and the drafter finds the words.

**As CHECKER:**
1. Go paragraph by paragraph. Number them. For each, write KEEP and which of 1-4 it does, SQUASH or CUT. Be strict about dead text and gentle with his voice; a reader with a short attention span is the target, but a chapter of bare events loses that reader too.
2. For every SQUASH, give the shorter version. It must keep his attitude word or reaction from the original (ss-rulebook rule 16); squash the description around it, not him. If the shorter version reads as a flat report, keep the original and cut a neighbouring dead line instead.
3. Rate the first 150 words: would a skimming reader keep going? If not, say what in the chapter should open it instead (a beat already in the outline, moved up).
4. Find dead runs: paragraphs in a row where nothing changes, meaning no new event, no new information, no new decision, and no new reaction. More than two in a row is a flag.
5. Check your own fixes against the other rules: no stoic point-after-point runs (if your cuts leave three or more short flat statements in a row, the cut is wrong), no spelled-out lines, nothing from the "Never cut" list above. Run `tools/lint_chapter.py` on any replacement lines you give.
6. Length: chapters aim for 1,500-2,000 story words (`bible/style-guide.md`), measured with `python3 tools/wordcount.py <chapter>` (system windows and 【】 notices don't count), but never keep a boring paragraph to reach the count. If cuts take it short, say which story-relevant beat already in the outline could grow instead, without new canon.

**Verdict.** NOT PASS if any of these: the opening fails step 3; there is a dead run of three or more paragraphs; more than a quarter of the paragraphs are SQUASH or CUT; or a "Never cut" item was found squashed flat in the draft. Otherwise PASS, with the remaining squashes listed as suggestions.

Report: first line "chapter-sha256: <sha256sum of the chapter>" (checker mode only). Then the paragraph table in short form (one line per paragraph, e.g. "P4 CUT: re-describes the skeleton from 0001"), the opening verdict, the dead-run flags, the one-line replacements for every SQUASH, and any conflicts with other checkers. End with "VERDICT: PASS" or "VERDICT: NOT PASS". Under 800 words. Write it to the file you are given.

**Paragraph length (author, 2026-12-17):** run `python3 tools/paragraph_check.py <chapter>`. A failure is NOT PASS. Name the paragraphs to break and where to break them.
