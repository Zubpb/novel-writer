# Blind-reader predictability test (batch and arc level)

First run 2026-12-17 (`reviews/plot/`). Use it before every autopilot batch, at the mid-batch check, and whenever an arc plan changes. It's the best test we have for "is the plot predictable?".

## Readers (three separate agents, run in parallel)

Each agent gets one persona:
1. A heavy reader of reincarnated-as-a-monster and dragon progression webnovels on Webnovel and Royal Road. Has read hundreds.
2. A casual light-novel and anime fan who reads a chapter on the bus and drops a story the moment it feels samey.
3. A cynical reviewer who writes "I called it" posts and is proud of guessing twists early.

Prompt: *You just read the first N chapters of a new webnovel. Read ONLY the files `python3 tools/context.py NNNN --role reader` lists, in its order: `plot/synopsis.md` (the part after `---`), summaries of the older chapters, and the last ~5 chapters in full (early on, every chapter in full). Do NOT open any other project file (no plot, bible, outlines, ideas, STATE or reviews); that would ruin the test. Write specific predictions: (1) the next 5-10 chapters, in order; (2) how the first big stretch goes and ends; (3) the tropes you expect and when; (4) the twists you suspect about who or what he is and about the world; (5) your confidence in each guess, and what would make you keep reading or drop the book. Under 600 words. Save to `reviews/plot/blind-reader-<n>-chNNNN.md`.*

## Judge (one agent, after the readers)

Reads `bible/core.md`, `bible/secrets.md`, `plot/master-plan.md`, the arc file (including its rejected lists) and the outlines being tested, plus the three predictions. Writes `reviews/plot/judge-chNNNN.md`:
1. Every planned beat and twist marked as guessed by 2-3 readers, by 1, or by none.
2. The risks in the next 10 chapters: any stretch without something pulling the reader forward, any loop, any thread the readers think is owed.
3. Up to three fixes, each a short story idea that fits the bible and grows out of what Luke has lived through. Nothing from the rejected list. Mark any fix that needs the author's taste.

## Using the result

- A beat guessed by two or more readers gets changed, or lands differently. If it's a fixed beat in the arc file, it becomes a taste call for the author.
- A beat readers *want* can stay if the surprise is in how it happens. Write down why.
- A guess the readers get wrong and are confident about can be used on purpose: set it up, then break it (the rib lump as a "power core" that turns out to be junk).
