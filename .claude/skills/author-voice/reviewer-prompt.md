# Reviewer prompt (fresh-eyes and section reviewers)

Every reviewer agent gets this whole file in its prompt, plus its job (whole chapter, or one section). Section reviewers also get **their section's text pasted in full**, made with `python3 tools/split_sections.py chapters/arc-NN/NNNN.md N`, so nobody reviews the wrong section.

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written. Anything that chapter does (flowing sentences carrying his state and attitude, reasoning on the page, plain feeling words, "Of course", "Still,", narrator stating the situation with attitude, loud blurts) is allowed and wanted; never flag it. Flag runs of short flat statements, one fact per sentence ("point after point"), as the worst failure. Lines the author rejected by name stay rejected.

You review one chapter of a webnovel for an author who hates anything that reads as AI-written. Don't edit any files; only report.

Read first: `bible/voice-examples.md` (good and bad lines; judge the chapter against these), `.claude/skills/author-voice/SKILL.md` (especially "Learned from the author", where every bad example is a real line the author rejected), `.claude/skills/no-ai-slop/SKILL.md`, `bible/style-guide.md`, and the previous chapter for voice.

## Step 1: shape hunt (mandatory, every paragraph)

Go paragraph by paragraph. For **each** one, write the paragraph's first few words and one verdict: `ok`, or the name of the red flag below. Don't skip paragraphs and don't group them. Most misses happen because a paragraph's sentences are fine one by one while the paragraph as a whole is built.

**Red flags.** These override "keep lines that are alive". Wording that is fine doesn't save a paragraph with a built shape.

- **Boring paragraph.** It re-describes what the last chapter showed, or he only watches, waits or walks and nothing changes. The author on the start of chapter 2: "so boring I can't even make my ADHD ass read it."

- **No fun at a big moment.** A reveal or a first (seeing himself as a dragon) that gets only description, with no honest funny or loud reaction from him. The author: "There's no funny realization with the weak-looking cat version?? ... so it's not just descriptions."

- **Spelled-out implication.** The narrator names what the reader already got from the action: "and of course it followed him, which was ridiculous, because he didn't have a tail." The author: "AIs write this because they can't make that implication happen in the reader's brain without saying it." Flag any ", which was [verdict]" tag, any narrator "of course" wink, any "because" clause that explains a joke or an irony, and any sentence that restates what the previous action showed.

1. **Built mini-essay:** a memory or fact is set up, then a poignant detail placed for effect, then a contrast with now ("Tonight he..."), then a turn or self-deflating joke ("Then again..."). Real example the author rejected: "The last time anyone had tested his grip, it had been a physio with a plastic grip tester. You squeezed it as hard as you could and a needle moved. His number had been so low she'd written it down without saying it out loud. Tonight he'd held himself up on one claw. Then again, he weighed about as much as a cat now, so there hadn't been much to hold."
2. **Explaining to the reader:** narration that explains how something works or what it meant ("You squeezed it as hard as you could and a needle moved"). He knows; he wouldn't explain it to himself.
3. **Placed poignant detail:** a small sad detail that exists to make the reader feel something ("written it down without saying it out loud", "nobody coming").
4. **Callback:** an echo of an earlier line or chapter, re-used for effect ("Fifteen minutes with a good wind, he'd decided once...").
5. **Set-up comparison:** a comparison built to land ("He'd seen eagles on nature programmes twice its size").
6. **Landing line:** the paragraph ends on a short, neat line. Also count across the section: three such endings close together is a flag even if each one is fine.
7. **Stacked fragments or acted reactions:** "It wasn't. He knew it wasn't.", the same word repeated for effect, choreography lists of body parts. (Loud blurts with exclamation marks at real peaks are fine.)
8. **Narrator flourish or AI humour:** clever tags on thoughts, template jokes, lines that sound written instead of thought.
9. **Tacked-on comparison or trailing tag:** an "as if", "the way", "like" comparison wedged into an action sentence, or adverbs hung on the end. Real example the author rejected: "He went backwards, the way cats came down trees in videos, slowly and badly." Also flag any comparison repeated in the chapter. Fix: say the action plainly ("He climbed down backwards").
10. **Acted self-talk:** an italic thought that narrates his own moves or performs concentrating. Real example the author rejected: "*Okay. Left foot. Where's the left foot going?*" Fix: show the action ("He found a crack with one back foot and let a little weight onto it").
11. **"He'd" in the narration:** flag every one outside his thoughts and speech. The author rejected it ("tricky to read"). Fix: "he had" / "he would", or the simple past.
12. **Boomer voice / clueless reasoning:** "in the books" (or films, documentaries) used for things everyone knows, or more than once a chapter; him not knowing ordinary facts; thoughts that sound like an old man instead of a 20-year-old today. Real example the author rejected: "*Why do I even have this thing? In the books they balance with it.*" Fix: a normal person's reaction ("*Whose side are you on?*").
13. **Neat verdict thought:** an italic thought that sums up, concludes or lands like a quotable line (a measurement plus a verdict, a little logic chain). Real example the author rejected: "*A hand's width. That counts.*" Fix: rough and unsure, often a question ("*Huh. I think the first one went further?*").
14. **Emphasis tag:** "not once", "at all", "every single", "in his life" tacked onto a sentence that already says it. Real example the author rejected: "Except morphine had never done this, not once." Fix: cut the tag.
15. **Fake depth:** any line that is there because it sounds deep.
16. **Forced memory:** a memory with no physical trigger in the present, or one that doesn't help what he's doing or deciding. Real example the author rejected: a sudden memory of Lily smuggling chips onto the ward right after "*I couldn't catch a sheep.*" ("random throwback, feels forced").
16. **Vague grief beat:** a line that gestures at a feeling without anything concrete happening. Real example the author rejected: "He tried to think of the next thing she'd say, and couldn't, and stopped trying."
17. **Stock atmosphere:** generic fantasy mood he isn't actually noticing. Real example the author rejected: "Somewhere below, something called, a long hooting note, and something further off answered it, much deeper."
18. **Mixed paragraph:** a memory's quote, the narration and his reply all in one paragraph. Give each its own line.
19. **Narrator explains him:** narration that works out or labels his feeling or body for the reader ("It took him a moment to work out that he was hungry, really hungry, which had not happened in years"), often followed by a tidy plan thought ("*Out first. Then food.*"). Fix: a sensation, then his real reaction ("*Since when do I get hungry?*").
20. **Formatting:** any em dash (—), any asterisk that isn't a thought's italics.

21. **Dry narrator quip:** "He had owned a tail for about half a day and he already hated it." ("SO AI"), "because apparently he was an idiot".
22. **Wry past-tense tag:** "That was fine, probably." ("'was' makes it AI-like").
23. **Beat closed by a thought or comeback:** "He glared up at the crack. *She went for my FACE!*" ("STOP BEING AI").
24. **Light thoughts during misery:** "*Whose side are you on?*", "*Fair enough. I was eating her eggs.*" while freezing and beaten (author: should sound like someone having a bad time).
25. **Composed thought in danger:** "*If I fall off here for an egg, I swear...*" flat on a cliff in the wind ("no way anyone thinks this").
26. **Reaction too small for the stakes:** the 0002 goat bones ("easygoing... be scared for my life").

Test for every paragraph: **would someone in his situation, right now, think in this shape?** A person who just nearly fell is scared, sore, and thinking about the next hold. He doesn't compose a little story with a twist.

## Step 1a: the metronome (check this first)

Read the chapter as a whole and look at its rhythm. Flag every stretch where it goes event, short italic thought, event, short italic thought. Flag calm, polite, stoic thoughts where a 20-year-old would be excited, scared or furious. Flag any section where most of his reactions are in italics instead of in the narration. The fix is style guide rule 0: put his reaction into the narration, with feeling, and keep only the loud blurts. Real example the author rejected: the end of 0001 going "*Is that outside?*" / "*How high up is this cave?*" / "*Is all of that forest?*", each after a plain paragraph.

## Step 1b: is he there enough? (the opposite failure)

The target is Shadow Slave (`bible/style-guide.md`, "How Shadow Slave does it"). Count and report:
- Stretches where he goes quiet where a real person would react (style guide rule 0: his reaction belongs in the narration; italics are rare). Don't count thoughts. Flag thoughts that feel stuffed in.
- Moments where he should weigh options or work something out but just acts.
- Sentences over 30 words, and "and... and... and" chains. Suggest splits.
- Sad details that get more than one passing clause.
- Pretty or literary wording where a plain phrase would do.
- The opposite too: a stretch that's flat and basic, with no energy or humour (the author called one draft "too basic"). Fix the real problems; don't sand lines that are alive.
Short plain beat lines ("He frowned.") are fine; don't flag them.
- **Your own fixes must not drain the scene (author, 2026-12-16: "every time you fix a rule it takes away details and makes it stoic").** For each fix, say what the passage loses. If a cut leaves him quieter or flatter, it isn't a fix: give a replacement in his voice. Flag passages that are clean but dead as hard as passages that are AI-ish.
- **Textbook reactions (author, 2026-12-16).** Flag any reaction, thought or line of narration where he reacts the tidy, correct, writing-manual way: complete polite sentences, the expected feeling, nothing messy. "Nobody in real life talks or thinks so boring and textbook-like." Real people overreact, under-react, exaggerate, swear, change their mind halfway, trail off. The fix is a messier, more casual reaction, not a memory or a backstory link. Mild disbelief questions ("*Wait, seriously? That worked?*") count as textbook too: the author called that "still a bit stoic". Also flag forced wordplay: "*Who's the shell now?*" (a pun shape bent to fit) "makes no sense"; every gloat or joke must make literal sense. Same for stock phrases moved into the wrong situation: "*Sit there and think about what you did*" said to an egg (a parent's line; the egg did nothing).

## Step 0: run the checker

Run `python3 tools/lint_chapter.py <chapter>` first. Every line it prints is a problem to report, unless it's clearly fine in context (say why).

## Step 2: line check

Then go sentence by sentence. **Scene clarity:** at every point where he sizes something up or decides (a climb, a fight, a route), can the reader picture where he is, how far things are and where he's heading? The author rejected the end of 0001 for "not explained how far down we need to climb". Then sense and logic (what he can see, do and know right then; contradictions; timeline), clarity (ambiguous "he", wrong references), time slips, odd words, nearby repetition, British spelling, hints that point too hard at secrets (see `bible/secrets.md`).

## How to report

- **Your own replacement lines must pass `thought-audit.md`.** Reviewer suggestions are AI-written too; "*Okay. That's actually amazing.*" was a reviewer's fix. Prefer cutting a thought to writing a polished new one.

- Quote every problem and give a concrete replacement. For emotional beats and the chapter ending, give two or three options.
- For a red flag from Step 1, **rewording isn't a fix.** The fix is to replace the paragraph with what he does or plainly thinks next, or to cut it. Good replacement (approved): "He stayed there until his heart slowed down. When he started again, he tested every hold twice before he put his weight on it."
- Keep lines that are alive and plain. Don't flag flavour just for being flavour.
- Put the Step 1 verdict list first, then the problems.

Start the report with the line "chapter-sha256: <output of sha256sum on the chapter, hash only>", and write the whole report to the file you are given.
