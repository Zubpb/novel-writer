# Heart check (gate step "heart", from chapter 0004)

The author, 2026-12-17, after the Overgeared anime: the MC needs money for his family; a girl he had a crush on asks him out as a bet; he cries alone, changes out of his expensive clothes back into his old ones, and realises he's still just him however much money he gets. "It's emotional... I want something like that that really pulls me in... every chapter."

The author's follow-up: "I just need more meaning... something that pulls the reader in so progress feels double as good and meaningful, naturally." So the heart beat's main job is to give his growth meaning. It is not sadness for its own sake, and it must never be forced (see `forced-check.md`).

We take the **principle**, never the plot. The pull comes from his real life, his wound, being hit by something power can't fix, and the reader seeing him take it quietly and alone. It is never stated, and it never sounds deep.

Two modes. **PLANNER** (before drafting): find where this chapter's heart beat is and how it lands. **CHECKER**: score the draft.

---

Read first: `bible/characters/mc.md` (wounds, CURRENT STATE), the chapter outline, the previous chapter (`python3 tools/chapters.py prev NNNN -k 1`), then the chapter.

## His wounds (from `bible/characters/mc.md`; check that file, never invent new ones)

- Twenty years sick: being pitied, fed, washed and talked over, and numbers that only got worse.
- Lily, his little sister, his anchor, who was holding his hand when he died. He thinks of her as alive now, the same age plus however long has passed.
- Mum and Dad, and what his death did to them.
- "Lucky": a joke that turned bitter.
- He has never had a normal life: no friends worth naming, no first anything.
- Now: alone, small, nameless (the blank name line), and nobody in this world knows who he is.

## The scale (every chapter gets at least a small one; the big ones are planned per arc)

- **Small (most chapters):** one honest line or action where the wound shows, then he moves on. Only where the scene really gives one. A chapter can carry its pull through what's at stake for him instead (why this win matters to *him*), and that counts. Never squeeze a memory in. For example, he reaches for a habit from the hospital, or a thing reminds him of Lily, and he does something about it, not a reflection.
- **Big (2-4 per arc, planned in the arc file):** the Overgeared kind. Something that has nothing to do with strength hits the wound, and getting stronger can't fix it. He takes it alone. The aftermath is shown through what he does (what he puts away, where he goes, the plain thing he does next), never through what it means.

## Features scored 0-2 (CHECKER; PLANNER uses them as a checklist)

0. **Growth meaning:** does this beat make his progress mean more (why getting stronger matters to *him*), or does it show what strength can't fix?
1. **Wound:** the beat touches one of his real wounds above, specifically, not "sadness" in general.
2. **Specific detail:** one concrete, ordinary object or habit carries it (the hospital tray, Lily's hand, the wristband), not a summary of feelings.
3. **Power can't fix it:** for a big beat, the contrast with his growth is in the scene, not explained.
4. **Earned:** set up earlier in the chapter or the book, so the reader feels it before he does.
5. **Shown, not stated:** no line names the feeling or its meaning. Delete any "he realised that..." sentence about his life. The author's banned example: "He finally got the body he dreamed about, and it's weak too. That hurts more than dying did."
6. **True to him:** does it fit what he actually lived through and knows (CLAUDE.md "Stay inside the MC's head")? Humour as coping is allowed, and Lily is the one thing he's never sarcastic about.
7. **Aftermath:** he does something afterwards that shows it landed (quiet, alone, small), and the chapter doesn't rush past it into a joke.
8. **Reader pull:** would a reader feel it in the chest and want him to be okay?

Total out of 18. Small beat: needs 9 or more, and items 1, 5 and 6 can't be 0. Big beat: needs 14 or more.

## Ensemble scoring (our "machine learning")

We have no training data, so we use an ensemble. The checker scores the beat three times independently, as three readers:
- a progression fan who came for the power climb,
- a reader who cried at the Overgeared scene,
- a cynic who hates melodrama.

Report the three scores and their mean. NOT PASS if the mean is below the bar, **or** the cynic scores item 5 or 6 at 0 (it reads as fake drama). Calibration: `reviews/calibration.md` (heart section). When the author reacts to a heart beat, log it there and adjust this file.

Write the first line as `chapter-sha256: <hash>` (CHECKER mode only). Quote the beat's lines, score them, give fixes as concrete replacement lines, and end with `VERDICT: PASS` or `VERDICT: NOT PASS`.
