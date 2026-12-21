---
name: author-voice
description: The author's story rules for Rebirth of the True Dragon (2026-12-21 restart). Use for every chapter, plan or story idea. It covers what makes the story interesting and true to Luke, not prose policing. The anti-AI rules were removed by the author and are archived in archive/ai-rules/.
---

# Story rules (author, restart 2026-12-21)

The author: "remove all of our AI rules and keep the workflow that makes sure it's interesting." So there are no bans on phrasing and no slop checks. Write naturally and well. Every checker here judges **the story**: is it interesting, true to Luke, consistent, and does it pull the reader forward?

## What the story needs

- **Interesting all the way through.** Every paragraph moves the story, gives needed lore, is a fun or scary beat, or shows his head working. No boring description, no walking around (`pace-check.md`).
- **Fun.** He reacts honestly to big moments, and the funny or cool beats come from his situation (`fun-check.md`).
- **He gets stronger, and it feels earned.** This is the main reason readers read: earned, felt, seen on the sheet, used, with evolution stages (`progression-check.md`, `bible/power-system.md`).
- **Heart.** His real wounds (twenty years sick, Lily, his parents, "Lucky", being nameless and alone) give his growth meaning. Shown through what he does, never a speech (`heart-check.md`).
- **Nothing forced.** Every beat has a cause in the scene. A requested beat that can't happen naturally gets moved or cut (`forced-check.md`).
- **Not predictable.** Twists come from what he lived through (`blind-readers.md`, `series-check.md`).
- **Lore and foreshadowing** fit the bible and stay quiet (`foreshadow-check.md`, `meaning-check.md`).
- **Consistent:** position, time, body, items, numbers and canon (`continuity-check.md`; numbers only from `tools/game/`).
- **Built to run for 1000+ chapters** (`plot/master-plan.md`).

## Luke

- Stay inside his head. He only knows what he lived through: a human family, twenty years in hospital, games and fantasy books. He never knew his dragon mother.
- His reactions match the size of what happens. A huge thing gets a huge reaction. He is scared for his life when he should be.
- Every action has a reason he could give.
- Keep it mysterious. Everything is planned, but the page doesn't explain it.

## Form

- Close third person, past tense, British spelling, 1,500-2,000 story words. System text doesn't count (`tools/wordcount.py`).
- Short paragraphs, like the Shadow Slave reference (`bible/reference/shadow-slave-ch2.md`, a reference for POV and voice only). This is the author's preference, not an AI rule: `tools/paragraph_check.py`.
- System text uses the house format (`bible/system-format.md`), and every number comes from the engine.
- Names (skills, items, creatures) are plain, clear, and sized to his power. Claude picks them with `naming-panel.md`.

## Learned from the author (since the restart)

- **Ch9 ick (2026-12-21):** "Then the other number caught up with him. / The first goat had given him 1.50. This one gave 0.80. Same kind of goat, nearly half." The narration repeated the system's numbers, and used drum-roll fragments to do it. The window carries the number; the narration shows his reaction. One small checker covers this (`tells-check.md`), and `check_numbers.py` fails any system number repeated in the narration.
- **Weak to strong has to be felt (2026-12-21):** after nine chapters he was only about one stat point stronger, against a human at 10, and the author didn't feel the climb. Growth has to show in bigger, visible steps.

- **Short paragraphs bred drum-roll fragments (2026-12-21):** the tells scan flagged chapters 1, 2, 3, 6 and 7 for one-word or one-line paragraphs used for effect ("Nothing.", "Bone.", "He went.", "A head."). Short paragraphs means full sentences of story, not fragments.

## When the author criticises something

Write the lesson here in the same turn, as a story rule, and commit it.
