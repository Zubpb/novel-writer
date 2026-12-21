# 0010 merge log

## Round 1 merge

Input: c0010v1 reports. NOT PASS: stakes, continuity. All others PASS with optional notes. Output: c0010v2 (1,934 story words; paragraph, number checks pass). No earlier merges, so nothing was flipped back.

Must-fix:
- stakes 1 (the win lands flat): FIXED. After it sinks in that she isn't getting up, he tries to lift his head to tell her, his belly cut drops him flat, and he tells her lying down: "*I won. You threw me off a cliff, and I won.*", then a soundless wheezing laugh that the cut stops. "Killing pays now?" now comes after the feeling (also covers meaning's should-fix on the same point). "Looks like he lost" kept, now seen by him (heart optional note 2).
- continuity 1 (where the last egg is): FIXED. The eggs sit in a scrape against the wall by the entrance (said when he goes in); after the fight the last egg is "in its scrape against the wall, a tail's length from his nose... She had backed right past it and never touched it"; the foster mother's eye goes "over the egg by the wall". One position, from both sides, and it survives the fight. Egg bite now "crept forward" / "backed up to the far wall again" to match.
- continuity 2 ("The light went" before he sees her): FIXED. Now "A shadow slid across the cloud." then he sees her coming; the light goes only as she hits the lip.

Should-fix / minor:
- stakes 2 (climb resets wounds): FIXED. Shoulder pulls at every reach, cut pad stings, torn claw held up; legs still never shake.
- stakes 3 (night resets wounds): FIXED. Belly cut stuck to the branches, pulling with each breath, before the burning.
- continuity 3 ("bitten it five days ago"): FIXED, "the way he'd bitten the first one five days ago".
- continuity 4 (tail): FIXED, "Last time you nearly cost me my tail!"
- continuity 5 (claw torn higher up): FIXED, "this cliff had cost him a claw, and these last ledges had taken every bit of strength left in his legs".
- continuity 6: no change needed.
- series (guarding food from her, third replay) + reader-sim 1 (spite-eating): FIXED in a way that keeps the outline beat (growl, she doesn't reach in, she waits): he drops flat over the hawk and growls, then stops, because he killed this one himself and won't hide it like the marmot, and eats sitting up facing her. Cut the bolt-and-choke paragraph and "one mouthful after that, out of spite". Rejected the series option of her pulling her head out: the outline has her wait at the opening.
- series / reader-sim 2 (shoulder "tore hot" tic): FIXED, cut from the fight; shoulder dropped from the after-fight wound list (belly rake is the new wound).
- reader-sim 3 ("That was almost worse."): FIXED, now "He lay very still and waited for it to."
- heart 1 / pov-secrets / reader-sim 4 ("growing into a red one" not set up): FIXED, "*So much for jewel colours.*" (ties to 0008's jewel colours line).
- natural 14 (why back in her nest): FIXED, at the foot of the cliff he drinks again and is "too full and too torn up to go anywhere but back under the overhang, and he knew it".
- natural 18 (invented claw habit): FIXED, the claw throbs worse since he forced it into the rock in the crack, feels loose, he tests it with his tongue the way he tested the teeth.
- pace P16 (eggs placed twice): FIXED, cut "The two eggs sat between him and the opening."
- shape ("She'd eaten his marmot." stumble): kept; the growl and the new marmot callback right after make it the reason. 
- progression optional (beetle line): no change; the line already says it.
- reader-sim 5 (EXP 0.03 off page): rejected, by outline plan check fix 4; check_numbers allows it.

## Round 2 merge

Input: c0010v2 reports. NOT PASS: fun only. All others PASS. Output: c0010v3 (1,900 story words; paragraph and number checks pass).

Conflict handled: the round 1 stakes fix (the win must land) is kept, and fun's objection to how it was worded is met. Several PASS reports (reader-sim, heart, natural, pace) liked "I won" and the silent laugh, so the beat stays; only the composed parts go.

Must-fix:
- fun 1 ("He told her lying down." narrator wink): FIXED. Cut it and the failed head-lift line that set it up. The belly cut still stops him in the body: "his belly was wet" just before, and the laugh "hit the cut on his belly and stopped there".
- fun 2 ("*I won. You threw me off a cliff, and I won.*" built-contrast callback): FIXED as the version that fits both sides. Now just "*I won.*": a plain blurt at what's in front of him, so the win still lands (stakes round 1 not undone) with no composed contrast. The cliff grudge is still carried by the fight itself (the lip, "beat him off the cliff again").
- fun 3 (keep the laugh short, no explaining): kept as is; two sentences, body only, ends "at a dead bird" without comment.

Optional, not applied:
- stakes optional 2 (shoulder cuts tear during the drag): rejected, round 1 cut the shoulder tear from the fight as a repeated tic (series/reader-sim); putting it back would flip that fix.
- stakes optional 1 (fear beat when she lands) and 3 (extra action between sheet checks): not applied; optional, and this round was kept to the one must-fix area so passed roles only need a diff re-check.

## Revision: Three fixes. (A) The growth numbers were rebalanced: replace every system line with the exact current engine output (python3 tools/stats.py log --chapter 0010 for notices; python3 tools/stats.py sheet --after 0010, or --only / the right point between events), and fix every prose sentence that quotes or implies a number so it matches; never repeat a system number in the narration (python3 tools/check_numbers.py must pass). (B) Cut the two lines the fun checker left open: '*So much for jewel colours.*' (a quip in the fear beat) and '*Too small for you, is it.*' (a composed taunt); let the moments around them carry it. (C) Apply .claude/skills/author-voice/tells-check.md to the whole chapter: no drum-roll fragments, stacked one-liners, announced feelings or recaps. Before editing, copy the chapter to reviews/0010/rounds/old/pre-revise.md; afterwards write diff -u reviews/0010/rounds/old/pre-revise.md chapters/arc-01/0010.md > reviews/0010/rounds/c0010v1.diff. Change nothing else in the story.

Output: c0010v1 (1,890 story words; paragraph_check and check_numbers pass). Old rounds moved to rounds/old/.

- (A) Kill notice 【EXP +0.44】 -> 【EXP +0.49】; eat notice 【EXP +0.57】 -> 【EXP +0.59】; molt sheet EXP 3.48 -> 3.60 (rest of the sheet unchanged, matches `sheet --after 0010`). Prose "Last night Strength had said 3.40" (stale, and a repeated system number) -> "Last night he'd said his Strength over to himself half the night." Egg notice 【EXP +0.03】 still left off page (allowed).
- (B) Cut "*So much for jewel colours.*" (the pale new scale and the two more coming off carry it) and "*Too small for you, is it.*" (now "...and back to him, and she waited.").
- (C) Tells: merged or cut drum-roll fragments and stacked one-liners: "That, and the itch."; "Then he went."; "He looked at the eggs. He looked at the sky. He looked at the eggs."; "Nothing came."; "After that there was only waiting."; "In here there was no above."; "His teeth went in." / "Five days ago..."; "He had no room for it." / "She was backing out."; "They didn't stop him."; "She dragged him."; "She pulled. He didn't move."; "Not dirt this time."; "She stopped pulling."; "The shudders came slower. Then further apart. Then not at all."; "Then he left it where it was."; "Dull brown scales. Yellow-green eyes."; "Paler. Softer."; "He went very still." Each merged into the sentence next to it; no story change. Kept "*I won.*" and "She'd eaten his marmot." (kept by earlier rounds on purpose).

## Round 1 merge

(Post-revision cycle.) Input: c0010v1 reports. NOT PASS: tells only. All others PASS. Output: c0010v2 (1,839 story words; paragraph_check and check_numbers pass). Nothing in earlier merges is undone: "*I won.*", the laugh, "She'd eaten his marmot.", the hawk-not-hidden beat and the egg position stay.

Must-fix:
- tells 1 ("The five numbers he'd learned by heart were gone..."): FIXED, cut. The sheet's `--` carries it; the "*It's updating*" thought and "Last night he'd said his Strength over to himself half the night" show his reaction.
- tells 2 ("Under Skills there were two lines he hadn't stopped to read"): FIXED, cut. The skills sit in the window and popped up in the fight.

Should-fix / optional:
- tells 3 ("He called it up again. The same five gaps."): FIXED, now "He called it up again, and nothing on it had changed." Keeps the outline beat (called up twice, not a third time). Also merged "He let the sheet go. He tested... They still moved." into one sentence.
- tells 4 (mid-fight "not dirt, and rock didn't come up out of the ground"): FIXED, sentence ends at "dug into rock".
- tells 5 (one-line "She never took him by the scruff."): FIXED by joining it to the end of the climbing paragraph, wording kept verbatim because it is the author's line from the outline (so tells' reworded clause was not used).
- tells 6 ("There was no mess." drum-roll): FIXED, one sentence: "...braced for the raw red mess that had been under it for six days, and found instead the hard, pale tip of a new one."
- reader-sim optional 2 (fight goes to plan): not applied; optional, and the reader-sim itself recommends keeping it as is.
- pace optional (restore the two cut quips): rejected; the revision cut them on purpose for the fun checker.

## Round 2 merge

(Post-revision cycle.) Input: c0010v2 reports. NOT PASS: tells only. All others PASS. Output: c0010v3 (1,834 story words; paragraph_check and check_numbers pass). Nothing in earlier merges is undone: "*I won.*", the laugh, "She'd eaten his marmot.", the hawk-not-hidden beat, the egg position and the outline's scruff line stay.

Must-fix:
- tells 1 (drum-roll before the foster mother arrives, "Then the wind changed..." plus "She'd eaten his marmot." as a punchline paragraph): FIXED. Cut the "Then..." lead-in paragraph; the arrival now hits him mid-bite in one paragraph (gust, light goes, he looks up into the head with dull brown scales and yellow-green eyes). Conflict with reader-sim (which named "She'd eaten his marmot." its best line) and earlier rounds that kept it: met by keeping the exact words but folding them into the start of his reaction paragraph, as the reason he drops flat and growls, which is what tells asked for.

Optional, applied (small, in the same spirit, no story change):
- tells 2 ("She couldn't get above him in here." narrator verdict): now his thought, "*She can't get over me in here.*"
- tells 3 (composed "He'd killed this one himself. He wasn't going to hide it under him."): now the blurt "*No. I killed this one.*" The beat (stops hiding it, eats facing her) is kept, as reader-sim and round 1 series fix wanted.
- tells 4 ("It didn't turn. His teeth went straight through." stacked): merged with the crunch sentence into one.
