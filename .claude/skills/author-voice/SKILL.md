---
name: author-voice
description: The author's own writing rules for Rebirth of the True Dragon, learned from their feedback. Use on every chapter, scene, synopsis or any prose for this novel, together with no-ai-slop, before anything is shown to the author. Also use whenever the author criticises a piece of writing, to record the lesson here.
---

# Author voice

The author's taste, collected from what they've said. `no-ai-slop` catches general AI patterns; this skill catches what this author in particular hates. Both run on every chapter before it reaches the author.

## Don't overcorrect

The rules below target specific bad lines the author pointed at, not flavour in general. A chapter that avoids every bad pattern but has no energy, no humour and no personality is also a failure ("too basic"). So:
- Fix the line that's wrong; don't sand down the lines around it.
- Keep jokes that come from his real reactions, keep vivid words, keep expressive moments.
- When a reviewer flags something, fix only real problems. If a line is alive and makes sense, it stays.
- Don't add a new rule for every small note. Add one only when the author points at a pattern, and quote the example.

## Shadow Slave rules come first

`bible/style-guide.md` has "How Shadow Slave does it", 13 rules taken from the author's sample chapters. They are the target voice and they beat anything below that seems to conflict. The two biggest: his thoughts run through the whole chapter, and the narration follows his reasoning.

## Craft engine (from research)

From `reports/Reader connection craft guide.md` (full 41 rules there). These are what make the reader feel connected instead of just reading words:

1. **The narration thinks in his words.** Every paragraph carries at least one word or judgment that is his. Don't write "event, then one italic line" as the default; fold his reaction into how the event is told. Italics are for his direct voice (jokes, questions, refusals).
2. **Emotion carries forward.** After every setback: feel it on the page, weigh it, decide. The decision is the next goal. No beat resets to neutral.
3. **Stakes before attempts.** Before he tries something, the reader knows what it means to him, tied to his old life in one line (the ward window, the hills). Small acts matter because of the wound.
4. **No two failures the same.** Each try changes method, raises the cost or reveals more ("yes, but" / "no, and").
5. **Gaps the reader fills.** Give the detail, never the sentence that explains what it means. Name at most one emotion per beat, and only the unexpected one.
6. **Two pulls at once.** Interior passages hold opposite feelings (relief and suspicion of relief, hope and contempt for hoping). One feeling alone reads flat.
7. **His old body is the lens.** New sensations are measured against the sick body: ease feels strange before it feels good. One specific body detail beats a list.
8. **Memory through the senses.** A present sensation pulls in one vivid detail of the past and lets go. No backstory paragraphs.
9. **The joke is the bandage, the reader sees the wound.** Jokes are honest reactions with something he cares about under them. Sometimes a joke dies halfway, or doesn't come at all when it gets close to the illness or his family.
10. **He's always acting.** Even weak, he tests, counts, plans, tries Earth knowledge (often wrong). Proactivity, not pity.
11. **Rhythm.** Mix sentence lengths. Mostly two to five sentence paragraphs; single-line paragraphs only for real impact, never stacked.
12. **Chapter shape.** Each chapter has one small win or new thing learned, and ends on a hook (open question, raised stake, change), not a forced cliffhanger.
13. **Memories need a trigger and a job.** A memory starts from something physical in the present (a sound, a smell, a body feeling), serves what he's doing or deciding right now, and returns to the present. Never set off by a loose thought, never decoration. Few and short in early chapters. (Cron, O'Neal, Writer's Digest; `research_notes/Reader connection craft guide/memory_and_grief_beats.md`)
14. **End chapters on something concrete in the present:** a discovery, a decision in his own words, a new fact, a status change, or danger. Not a poetic callback, not a calm "closed his eyes" ending unless the sleep itself is the event. (First chapters of Re:Zero, Mushoku Tensei, So I'm a Spider, Slime, Lord of the Mysteries, Shadow Slave; `research_notes/Reader connection craft guide/first_chapter_endings.md`)

## How to use it

1. Write the draft.
2. Check it against the craft engine above.
2b. Run the `no-ai-slop` pass (the full checklist in its `eval.md`, not only a banned-word search).
3. Run the check below line by line. Fix every hit.
4. **Fresh-eyes review.** Hand the finished chapter to a separate reviewer agent that hasn't seen the drafts. **Its prompt is the whole of `reviewer-prompt.md` (in this skill's folder), pasted in, not summarised.** That prompt makes it give a verdict on every paragraph's shape (built mini-essays, callbacks, placed poignant details, landing lines) before the line check. Fix everything it finds, then reread the whole chapter once more from the top.
5. **Section review, in parallel.** Then run one reviewer per section (the parts between `---` breaks), all at the same time. List the sections with `python3 tools/split_sections.py <chapter>` and **paste each reviewer's section text in full** (`python3 tools/split_sections.py <chapter> N`), so no reviewer checks the wrong section. Each prompt is the whole of `reviewer-prompt.md` plus its section text; each reviewer reads the whole chapter for context but answers only for its section. Check every report has the paragraph-by-paragraph verdict list; if one is missing or covers the wrong section, run that reviewer again. One merger reads all reports, resolves disagreements against this skill, and applies the fixes; reviewers never edit the file themselves. **A red-flag paragraph gets replaced or cut, never just reworded.** Keep plain lines that are alive. Repeat the whole-chapter review once after the fixes if anything big changed.
6. **Merger's own last pass.** Before export, the merger reads the final chapter once more, only asking per paragraph: "would he think in this shape right now?" Lines from reviewers' replacements count too; they can be built as well.
7. Only then export (`tools/export_chapter.py`) and send it.
8. **When the author criticises anything** (a line, a joke, a style, a choice), add it to "Learned from the author" below in the same turn, with the bad example quoted and what to do instead. Then commit. Never wait to be asked. Also add the bad line and its fix to `bible/voice-examples.md` section 2. If the pattern is new, also add it as a red flag in `reviewer-prompt.md` with the quoted example, so reviewers catch it next time, and if it can be caught mechanically (a word or phrase), add a check to `tools/lint_chapter.py`. Every lesson here must have a matching red flag in `reviewer-prompt.md`.

## The check

For every paragraph, ask:

1. **Is this AI humor?** A polished one-liner, a punchline built like a joke from a template, a clever comparison that sounds written rather than thought. Cut it. Jokes come only from honest reactions.
2. **Would a real person think this right now?** If Luke wouldn't actually think it in that moment, cut it.
3. **Are his thoughts carrying the scene?** His inner reaction should matter as much as, or more than, the place and the action. If a paragraph is only description, shorten it or give it his reaction.
4. **Is this description needed?** Keep only what he notices. No long lists of details.
5. **Is it too plain?** Simple words are fine, flat isn't. Reactions should have energy.
6. **Does it explain a secret or point at a hint?** Hints are plain details or memories that never draw attention to themselves (see `bible/secrets.md`).
7. **Is it awkwardly phrased?** Read it aloud. If it stumbles, rewrite it simpler.
8. **Fake drama or a "deep" closing line?** Cut it.
9. **Does it make sense?** Could he see, hear, do and know this right now? Does it contradict anything earlier in the chapter or in the bible?
10. **Is every "he" clear?** With two men in a sentence (Luke and the old man), use names.

## Learned from the author

Add new entries at the bottom. Quote the bad example.

- **AI humor, cut on sight.** Bad: "the slow throb behind his eyes that the nurses called a headache and he called Tuesday." Bad: "*Of course. Twenty years waiting for a better body, and I get the discount version.*" Bad (same family): "Darkness in a hospital was a polite suggestion", "hunger had been a theory", "The hunger was back, and it had brought friends", "He was building quite a pile of things to set aside", "He was getting very good at deciding not to think about things", "He had not missed it."
- **React like a person.** Waking up as a dragon should get real surprise: disbelief, "is this a dream?", testing it, excitement, panic. Not a calm sarcastic remark. Good: *Nope. No. That's not mine. I don't have a tail. Humans don't have tails, that's like, the first thing about humans.*
- **Thoughts first.** Light novel readers (and the author) find long explanations of details boring. His inner thoughts and connection to the reader come first.
- **Not too basic.** A draft with short plain sentences and no flavour was "too basic". Keep energy and some vivid wording, without purple prose.
- **Keep it mysterious.** Even though everything is planned, don't explain it on the page.
- **Awkward phrasing.** Bad: "faded, washed-out grey, like ash or old paper, nothing like the gleaming red and gold dragons on the covers of the books he used to read three at a time." Too long and stacked. Say one thing simply.
- **Confusing mixed paragraphs.** Bad: a memory's quote, narration and his reply mixed in one paragraph. Give the memory, the quote and his reply their own lines.
- **No fake drama.** Bad (from the author's notes): "He finally got the body he dreamed about, and it's weak too. That hurts more than dying did." Never write a line because it sounds deep.
- **No em dashes.**
- **Formatting for Webnovel.** The app drops italics. Thoughts go out in single quotes through `tools/export_chapter.py`. Never send text with asterisks.
- **No fake "TikTok acting" reactions.** Bad: "*Wait.* / *Wait, wait, wait.* / *Am I in a coffin?*", "*No way. No way, no way, no way.*", "*I'm out. I'm out.*", "*No, no. That is not mine… People don't have tails!*", lines ending in exclamation marks to show panic. Repeating words and stacking little lines is a performance of a feeling. Real people think one clear thought, often a quiet or cold one. Be expressive through what he thinks and does, not through repetition and exclamation marks. Good: "A thought came to him, very calm and very clear, and he hated it immediately. *This is a coffin.*"
- **No narrator flourishes.** Bad: "*In the books they were always huge,* he thought, and it came out smaller than he meant it to." (a thought can't come out smaller; it's a writer showing off). Same family: "A thought came to him, very calm and very clear, and he hated it immediately", "a colder thought slid in underneath that one", "A memory surfaced, uninvited", "He looked at them for a second too long", "something so unfamiliar that it took him a while to recognise it", "like a room after the television has been switched off", "Now that it was true, he had no idea what to do with it". Say what he thinks or does, plainly. No clever tags on thoughts, no poetic set-ups before a feeling.
- **Stage-direction lists and time slips.** Bad: "His legs walked him over to the skull, steadier than they'd been all day. His head pressed against the old jawbone and rubbed along it. He climbed in between two of the ribs, turned around twice, and curled up with his back against the bone." ("All day" when he hatched hours ago; a run of body parts doing moves one by one reads like choreography.) Give the action in one or two natural sentences and keep the time references true.
- **Forced memory throwbacks.** Bad: right after "*I couldn't catch a sheep.*": "The last thing he'd really enjoyed eating was a bag of chips Lily had smuggled onto the ward in her coat..." The author: "random throwback to Lily feels forced". A memory needs a real trigger in the present and has to serve what he's doing or deciding, not decorate the scene.
- **Vague grief beats.** Bad: "He tried to think of the next thing she'd say, and couldn't, and stopped trying." The author: "weird and random and not needed". A beat that gestures at a feeling without anything concrete happening reads as random.
- **Poetic callback endings.** Bad: ending on "He curled up tighter between the ribs and closed his eyes. / *Fifteen minutes, with a good wind.*" The author doesn't like these "weird cliffhanger endings". See the research on how real light novel first chapters end.
- **Stock atmosphere tropes.** Bad: "Somewhere below, something called, a long hooting note, and something further off answered it, much deeper." The author: "so AI like". Distant calls answered in the dark, wind that whispers, shadows that move at the edge of sight: generic fantasy mood that he isn't actually noticing. Only describe what he notices and cares about right now.
- **Paragraph-ending punchlines (cadence).** Bad ending: "He'd never been higher than the fourth floor." / "It was a long way. But it wasn't straight down." / "Flying would make all of this easy. He couldn't fly." / "*Then I climb.*" Every paragraph closing on a short, neat landing line is the strongest AI tell, even when each line is fine on its own. Let most paragraphs end mid-thought or on an action; save a short closing line for a real impact, rarely. Reviewers must check rhythm across paragraphs, not only single lines. Good (approved by the author): "Then he turned round and started lowering himself towards it tail first, because that seemed like the least stupid way to do it."
- **Built mini-essays (memory, payoff, twist).** Bad: "The last time anyone had tested his grip, it had been a physio with a plastic grip tester. You squeezed it as hard as you could and a needle moved. His number had been so low she'd written it down without saying it out loud. Tonight he'd held himself up on one claw. Then again, he weighed about as much as a cat now, so there hadn't been much to hold." The author: "it just feels AI". It's a planned shape: a memory set up for the reader (even explaining how the device works), a poignant detail placed for effect, a "tonight" contrast, then a "then again" self-deflating joke. Nobody who just nearly fell off a mountain thinks in a neat little arc. Same family: callbacks to earlier lines ("Fifteen minutes with a good wind, he'd decided once...") and comparisons set up to land ("He'd seen eagles on nature programmes twice its size"). Instead, write what he does or thinks next, plainly: "He stayed there until his heart slowed down. When he started again, he tested every hold twice before he put his weight on it."
- **Tacked-on comparisons and trailing tags.** Bad: "He went backwards, the way cats came down trees in videos, slowly and badly." The author: "just bad formulating, it's weird to read". A comparison wedged mid-sentence plus adverbs hung on the end makes the sentence wobble. Same family: "his heart going as if he'd climbed a building", "his tail kept swinging out over the drop as if it wanted to go first", "a hip like a broken chair", "as if they weren't there" (used twice). Say the action plainly: "He climbed down backwards." Use a comparison only when it's the clearest way to say what he sees, and almost never more than one per scene.
- **Acted self-talk.** Bad: "*Okay. Left foot. Where's the left foot going?*" The author: "written so weird". It's a performance of concentrating, chopped into fragments, and nobody thinks "where's the left foot going" about their own foot. If he's concentrating, show what he does: "He found a crack with one back foot and let a little weight onto it." Italic thoughts are for real reactions (a joke, a question he actually has, a refusal), not narrating his own moves.
- **Not enough of him (the chapter 2 draft).** Bad: a 2,300-word chapter with only three italic thoughts, long sentences chained with "and", 43-word paragraphs, and him only doing things while the narration watches. Compared with Shadow Slave, the author's target, it had almost no voice. Fix: see "How Shadow Slave does it" in the style guide.
- **Don't report stats to the author.** Bad: "10.3 thoughts per 1,000 words, sentences averaging 10 words, none over 30." The author found this absurd. Counts are an internal alarm for reviewers only; tell the author what changed in the writing, in plain words.
- **"He'd" everywhere.** Bad: "He'd be able to see the holds", "the edge he'd climbed over", "He'd been starving... and he'd climbed all night". The author: "why do you keep doing he'd? Shadow Slave doesn't, it makes it tricky to read." "He'd" can mean "he had" or "he would". In the narration, write it out or use the simple past: "In daylight he would at least see the holds", "the edge he climbed over last night". Contractions stay fine in his thoughts and speech.
- **"In the books" tic and clueless reasoning.** Bad: "*Why do I even have this thing? In the books they balance with it.*" The author: "nobody would say 'in the books', I can't relate at all, the character feels like a boomer... all animals use the tail to balance." He's a normal 20-year-old: he knows ordinary things, and he doesn't cite books for them. Good: "*Whose side are you on?*" (to his own swinging tail). Keep "in the books" to dragon-only fantasy ideas, at most once a chapter.
- **Neat verdict thoughts.** Bad: "*A hand's width. That counts.*" The author: "a bit AI like... normal would be like 'uhh I think I got further' or something normal. Stuff like this ruins my [reading]." Same family: "*A whole night for seven ledges.*", "*Birds live in nests. Nests have eggs.*", "*Hyenas crack bones. Hyenas aren't this big, though.*" A thought that sums up or concludes like a quotable line is written, not thought. Real thoughts are rough and unsure, often questions: "*Huh. I think the first one went further?*", "*Seven? That's it?*", "*Wait. Is there a nest up there?*"
- **Narrator explaining his body, then a tidy plan.** Bad: "His stomach hurt, too. It took him a moment to work out that he was hungry, really hungry, which had not happened in years. / *Out first. Then food.*" The author: "typical AI thinking, Luke feels AI, not a real dude with actual thoughts." Don't narrate him working out a feeling; let him react to it like a person: "His stomach growled, so loud it echoed in the box. / *Since when do I get hungry?* / He scraped faster." Use the Shadow Slave passages in `voice-examples.md` section 1b as the model.
- **AI thoughts slipped in through reviewer fixes.** Bad: "*Okay. That's actually amazing.*" (a reviewer's suggested fix, merged unchecked). The author: "fucking AI thought... can you not make a better analysis of chapters, especially on thoughts". Same family found in the audit: "actually" in five thoughts, "Okay" opening five, "*This is so embarrassing.*", "*Oh. Okay. That's way better.*", "*Great. A dark forest.*", "*That was the easy one.*", "*Not this again.*". Fix: every thought, including reviewer lines, goes through `thought-audit.md` as the last step. Good replacements are specific: "*Is all of that forest?*", "*Oh. My legs stopped shaking.*", "*Glad nobody's watching this.*", "*If I fall off here for an egg...*"
