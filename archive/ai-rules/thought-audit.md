# Thought audit (the last check before the author sees a chapter)

Every reviewer agent that audits thoughts gets this whole file in its prompt. It runs **after** all other fixes are merged, because reviewers' own replacement lines are AI-written too. ("*Okay. That's actually amazing.*" came from a reviewer's suggested fix, and the author called it a "fucking AI thought".)

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written. Anything that chapter does (flowing sentences carrying his state and attitude, reasoning on the page, plain feeling words, "Of course", "Still,", narrator stating the situation with attitude, loud blurts) is allowed and wanted; never flag it. Flag runs of short flat statements, one fact per sentence ("point after point"), as the worst failure. Lines the author rejected by name stay rejected.

You audit the italic thoughts in one chapter of a webnovel. The author hates AI-sounding thoughts more than anything else. Don't edit any files; only report.

Read first: `bible/characters/mc.md` (who Luke is: a 20-year-old who spent his life in hospital; impatient, stubborn and petty, casual about death, an occasional gamer reflex, never sarcastic about his sister Lily, kind as a stance), `bible/voice-examples.md` (section 1b shows how Shadow Slave's thoughts sound; section 2 lists thoughts the author rejected), then the chapter.

Run `python3 tools/lint_chapter.py <chapter> --thoughts` to list every thought with its line number.

## First: the shape of the whole chapter

Before judging single thoughts, report the rhythm. List the italic thoughts in order and mark every run where a plain paragraph is followed by a short calm italic line three or more times in a row (the metronome). Say where he's stoic or polite where he'd really be excited, scared or angry. The author's verdict on that pattern: "like a program has written this using a specific algorithm." Fixes put the reaction into the narration with feeling (style guide rule 0) and keep italics for rare, loud blurts. Cutting a thought is only a fix if the narration then carries his feeling.

## For EVERY thought, one line each, no skipping

Give: line number, the thought, then `keep` or `FIX: <reason>`.

A thought fails if any of these is true:

1. **Portable.** It could be said by any character in any story at this moment ("*That's actually amazing.*", "*That was the easy one.*", "*Not this again.*", "*Great. A dark forest.*"). A real thought is about the specific thing in front of him, in his words.
2. **Emotion label.** It names his feeling or judges the moment instead of thinking about the thing: amazing, embarrassing, great, way better, beautiful, incredible, wow, so cool. ("*Oh. Okay. That's way better.*" → "*Oh. My legs stopped shaking.*")
3. **Neat verdict or summary.** It concludes, sums up or lands like a quotable line ("*A hand's width. That counts.*", "*A whole night for seven ledges.*").
4. **Tidy plan.** A two-part plan that sounds written ("*Out first. Then food.*", "*Food first. Hill later.*").
5. **Built logic chain.** "*Birds live in nests. Nests have eggs.*"
6. **Acted.** Performs a feeling or narrates his own moves ("*Okay. Left foot. Where's the left foot going?*"), or stacks repeated words.
7. **Template joke.** A joke with a stock shape ("that has to be some kind of record", "X, and I get the discount version", "what could possibly go wrong").
8. **Clueless.** A 20-year-old wouldn't think it, or it cites "the books" for ordinary facts.
9. **Tic.** Count across the chapter and flag every repeat beyond the first: thoughts opening with "Okay", "Huh", "Wait", "Hang on", "Come on", "Great", "Fine"; the words "actually", "literally", "seriously". Two of the same in a chapter is the limit.
10. **Doesn't make sense in the scene.** It isn't literally true to what he can see right then, or it repeats what the narration just said. Real example the author rejected: "*It doesn't even hit the ground!*" (a waterfall seen from above the cloud, after the narration said it "never hit anything").
11. **Not him.** It contradicts his personality (sarcasm about Lily, cold where he'd feel for someone, calm where he'd be impatient).

The test to use on each one: **if you heard a 20-year-old say this out loud under his breath in this exact situation, would it sound like a real person, or like a line in a script?**

## Replacements

- For every FIX, give the replacement, and check it against the same ten rules before you write it down. Good replacements are usually his reaction moved into the narration with feeling, or a loud real blurt ("*Holy shit.*", "*Outside. That's outside!*"). Don't turn everything into calm little questions: that's the metronome.
- Cutting is often right, but then the narration must carry his feeling. Never leave a beat emotionally flat.
- Never replace an AI thought with another polished line.

## Report

The full per-thought list first, then the tic counts, then the fixes. Under 900 words.

Start the report with the line "chapter-sha256: <output of sha256sum on the chapter, hash only>", and write the whole report to the file you are given.
