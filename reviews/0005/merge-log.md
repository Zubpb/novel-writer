# 0005 merge log

## Round 1 merge

c0005v1 -> c0005v2. Must-fix flags (fun, continuity) first, then the optional notes taken.

- **fun (must-fix), "It was a beetle. He was a dragon." narrator contrast:** fixed. Cut both sentences; now "He circled it anyway, low and careful, the way he would a boss with a second phase." ("anyway" rests on the two skids.)
- **continuity 1 (must-fix), two "far ends":** fixed. Morning exit is now "out where it ended, a long way from the roots"; the ending goes "round to the back of the root plate, the side that faced away from the trunk, which he'd never seen". Same fix covers foreshadow 4a and pov-secrets.
- **continuity 2 / foreshadow 4b / reader-sim 3, why he heard nothing all night:** fixed. Near grey light the leaves shift "somewhere out behind the roots, slow and heavy. Wind." and he keeps his eyes on the numbers; then the dirt at his back goes cold (ties to "the goat's heat had gone out of him"). The warm-dirt payoff line at the end is unchanged.
- **continuity 3 / pace / reader-sim 5, "150 of those" reads as 150 x 150:** fixed. "A hundred and fifty beetles to make one goat, and every one of them flipped over first without biting his own feet." ("He worked it out properly." cut.)
- **continuity 4, outline "new details" list is stale:** not a chapter edit; left for bookkeeping (also threads-open quotes, per foreshadow 5).
- **fun optional, "Brilliant. Great design.":** rejected; it is his sarcasm at the screen, and the fun checker allows keeping it.
- **progression should-fix, Speed logic:** fixed. "3.00. The same as last night, and last night had already been after the goat..." then "*Then why did I feel fast?!*"
- **heart 1 / reader-sim 6, the first number that went up gets no look:** fixed with behaviour only: his eyes stay on Toughness "longer than a beetle deserved" and he says the five numbers again with the two new ones in.
- **heart 2, 0004's top-first habit vs flags-first:** fixed, "This time he went down them fast".
- **shape / series / meaning, 0004's "Where's my name?!" answered too late:** fixed. Opening line: he stares at the dashes until they stop looking like anything, then the status screen lands. "He left the dashes after Name alone." kept.
- **natural optional, cause for thinking about himself:** fixed: it first came up while he was checking himself over for holes.
- **stakes 1-3, hunger, thirst, ribs:** fixed. Belly empty at first light; he laps at the seep (which is how his face is down at the tracks); panting catches on his ribs.
- **pov-secrets, he only watched games / "either" muddles the logic:** fixed ("playing games and watching other people play them", "Every game he'd ever played"; "which he hadn't even killed").
- **pace squashes L27 and L129-131:** fixed (cut). Made room for the additions.
- **series B, false-alarm rustle (bird) spends the ending's beat:** fixed by cutting it.
- **series A, teeth skid off the shell a third chapter running:** rejected. Outline beat 4 asks for the teeth slipping twice, and fun names the near-bite of his own toe as the moment readers retell. Kept as is; the turn is that he makes the opening himself.
- **reader-sim 1 (cut night to one waking), 2 (warm dirt telegraphed), 4 (trim Class/Level grumble):** rejected. Heart and natural pass the night beat as the chapter's heart; natural says the goat explanation keeps the warmth from reading as a clue.

Checks: 1953 story words, paragraph_check ok, check_numbers ok.

## Revision: The growth numbers were rebalanced (engine data changed; the event log did not). (1) Replace every system line in this chapter (notices and sheet windows) with the exact current engine output: python3 tools/stats.py log --chapter 0005 for notices and python3 tools/stats.py sheet --after 0005 (with --only for a partial sheet, or the point between events for a mid-chapter sheet) for windows. (2) Fix every prose sentence that quotes or implies one of those numbers (a stat value such as 'Speed stays 3.00', a ratio like 'a hundred and fifty beetles') so it matches the new engine values; never repeat a system number in the narration, show his reaction instead (python3 tools/check_numbers.py must pass). (3) Apply .claude/skills/author-voice/tells-check.md to the lines you touch: no drum-roll fragments. Change nothing else in the story.
