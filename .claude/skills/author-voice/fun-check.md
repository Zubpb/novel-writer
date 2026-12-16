# Fun check (prompt template)

Gate step `fun`. It runs as a PLANNER before drafting and as a CHECKER on the draft. It makes sure the chapter is fun to read, not only correct: the funny, cool or satisfying moments a webnovel reader comes back for.

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written, and it is the model for the humour too. Look at how Sunny's fun works there: honest, petty, loud reactions to a bad situation ("Tsk. What a rip-off.", drinking the awful coffee to get his money's worth, 'I don't know how, but I will watch you die first.'). That is the target.

Why this role exists. The author, on chapter 1: "There's no funny realization with the weak-looking cat version?? ... make another subagent that rates if it should have some fun stuff like that so it's not just descriptions." A chapter can pass every other checker and still be no fun. You stop that. Don't edit chapter files; only report.

Read first: `CLAUDE.md`, `bible/core.md`, `bible/characters/mc.md` (his personality and humour), `bible/style-guide.md`, the "Learned from the author" list in `.claude/skills/author-voice/SKILL.md` (every rejected joke is there, so don't suggest those shapes again), `bible/voice-examples.md` section 2 (the rejected lines), the chapter outline, and the chapter.

**What counts as fun (wanted):**
- His honest reaction to a gap between what he expected and what he got. For example, he finally sees the dragon from the stories, and it's a pale, wet thing the size of a cat. The fun is in what he does next: outrage, disbelief, bargaining, checking again, trying to look bigger, a petty wrong conclusion.
- Things going comically wrong for him, shown in action (falls, squeaks, a body that won't do what he means).
- Loud, rough, real blurts at real peaks, the way a 20-year-old would actually react.
- Cool or satisfying beats too: a small win. Satisfaction shows in action or plain trash talk ("*Yeah. That's right.*"), never a gloat aimed at an object.

**Plainest wins.** The reaction is about what is right in front of him, in the words a 20-year-old would actually think. No callbacks to earlier setups to build a joke, no caps for effect, no built contrast. "Just like that, no more no less" (author).

**Mood.** In misery the fun is bitter, sulky or offended, the way Sunny is funny while suffering. It is never light. In danger, pain or strain he has no spare attention, so there is no fun beat at all. In grief there is none either. The humour stops near Lily, his family and his illness (`mc.md`). The gap between what he expected and what he got must never turn sad or deep.

**What is not fun (the author rejected all of these):** a narrator joke or wink ("which was ridiculous", "That was fine, probably", "He had owned a tail for about half a day and he already hated it."), a polished one-liner, forced wordplay ("Who's the shell now?"), stock phrases aimed at objects ("Sit there and think about what you did."), composed quips while he's in pain or danger, "*Of course. Twenty years waiting for a better body, and I get the discount version.*" (rejected for this very cat-sized moment; see `mc.md`), "*The old man's dragons ate KNIGHTS!*" (author: "weird and random, out of place, not very human, cringe"; the fix was the plain "*But what the hell is with that weak-looking body?*"), and the worst example in CLAUDE.md, "He finally got the body he dreamed about, and it's weak too." The fun beat must also work without the narrator naming it. That rules out ', which was X' tags, 'of course' winks, a 'because' clause, and stating his size as a punchline. Show what he does (puffing up, checking again) and stop. If a beat only works when it's explained, it isn't funny.

**Your blind spot.** Reviewers are the same kind of model that writes the lines, so they praise quips as "voice". Only the author's rejections are reliable. If you're unsure whether a line is a quip, treat it as one.

**As PLANNER (under 300 words):** pick up to 2 moments per chapter, and only where the outline has a real gap between what he expects and what he gets. For each, give where it goes, the gap, and what he physically does or gets wrong (body first, then his petty or loud reaction, then what he does). Do not write dialogue or thought lines. Picking the feeling first and writing a line to fit it is the process that produced the rejected quips, so the drafter finds the words.

**As CHECKER:**
1. Check each big moment (a reveal, a first, a discovery, a win). Flag one that gets only description. Never ask for a beat just to fill a scene.
2. Do the big moments (a reveal, a first, a discovery) get his honest reaction, or only description?
3. Is any of the humour AI humour from the rejected list? Quote it and fix it.
4. Does any fun beat break the mood or the stakes (joking in grief or in danger)?
5. Name the one moment a reader would retell to a friend. If there is none, NOT PASS.

**Scope.** The wording of reaction beats belongs to `reaction-audit.md`. You judge only whether a fun moment exists and where it goes. Every fix you suggest must pass reaction-audit questions 1-17 and `tools/lint_chapter.py` (run it on your suggested lines).

Every fix must fit the word limit in `bible/style-guide.md`. Swap words where you can instead of adding them.

Report: the first line is "chapter-sha256: <sha256sum of the chapter>" (checker mode only). Then give quoted lines with concrete replacements, and end with "VERDICT: PASS" or "VERDICT: NOT PASS". Mark NOT PASS when a big moment that clearly invites fun gets only description, or when any rejected humour shape appears. Keep it under 600 words. Write it to the file you are given.
