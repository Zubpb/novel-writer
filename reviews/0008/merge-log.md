# 0008 merge log

## Round 1 merge

Input: c0008v1 reports (NOT PASS: fun, reader-sim; the rest PASS with should-fix notes). Output: c0008v2 (1,761 story words; paragraph and number checks pass).

- fun must-fix 1, "Nobody had told this one" narrator wink: fixed, cut; the book line stays as plain fact.
- fun should-fix 2, "His hoard was bigger than hers": fixed, cut; "He was lying on most of a marmot." stays under his thought.
- fun optional 3 / meaning optional, "He decided he was both": fixed, cut; the chapter section ends on "annoyed or proud".
- reader-sim 1, dead stretch before and after the toe bite (A and B): fixed. Cut "She wasn't in any hurry at all", folded the "Something that size didn't need to hurry" paragraph into one line of his own (no "hurry" left), and cut the aftermath ("Nothing happened", "Still nothing", the light moving, "Why aren't you doing anything?", "worse than the teeth") down to two lines plus a larder-theory turn (see series F2). Scene break after the first look removed.
- reader-sim 2, spite mouthful repeats 0004: fixed; the extra mouthful is now taken because she is still watching (the point-making), can't-swallow image kept.
- reader-sim 3 / shape nit / pace P33, "worse" twice: fixed. Reports disagreed on which to keep (shape: the second; fun praised the first). Kept the first ("That's worse. That's so much worse.", his honest reaction at the first look, which fun counts as a big-moment beat) and cut the second, since reader-sim wanted the aftermath stretch gone.
- series F1, small-EXP reaction replays 0005's beetle beat: fixed, satisfying fun too. Cut the re-check ("in case it had misread. It hadn't."); the loud reaction stays but now comes from beetle maths he can only do now: "Eight beetles. I risked my life for this marmot, and it's worth eight beetles!" (0.08 / 0.01 from 0005, no new number).
- series F2, "why isn't it doing anything" re-asked a fourth time: fixed; he tests 0007's larder theory instead (a larder doesn't get to chew on you) and it gets shakier, with no better idea.
- series F3 / continuity 1 / foreshadow note, he backs into rock he was already against: fixed; he stays against the rock and the marmot rolls out down the branches onto the open floor, nearer her than him (keeps the going-out-to-it choice).
- series F4, her measured with 0006's measures: fixed. Toe measured against the marmot; scale size dropped from the climb; the claw now brushes his nose instead of a gust flattening him. "pressed flat" at the first look also removed.
- series tics: fixed. "like a dog with a rope" replaced (0007 had the sock); one "tucked up" dropped (climb); "for a long time" x2 and the extra "He looked at it" cut; last beat no longer a third "looked at".
- continuity 2, circle against a rock wall: fixed; she curls against the back wall, nose meeting tail where the way out was, rock behind him and scales everywhere else.
- continuity 3, hollow size note: no text change; for the place file / bookkeeping.
- stakes 1, starvation gone quiet: fixed; his mouth floods at the smell, and standing up the hollow tips the way the cave did in 0007.
- stakes 2, calm walk back after the rumble: fixed; legs won't go straight, he lies on the marmot shaking.
- stakes 3, shoulder cuts unmentioned: fixed; they tear hot on the third pull up her tail and he hangs there until he can go on.
- natural nit, goat comparison as a list: fixed; middle sentence cut.
- natural nit, why she lifts her head: fixed; she lifts it to look at him over the marmot.
- pov-secrets optional, "she" without a reason: rejected; the narration settling on a pronoun reads naturally, and adding a reason line would put back words the dead-stretch fix just cut. Author can overrule.
- foreshadow optional, "and put it round their neck": rejected; it reads as the victim's neck on a first read and pays on reread, which is the plan for T19.
- progression optional, skin giving could read as luck: rejected for now, as the report advises (no other checker raised it; the outline cut the callback on purpose).
- series optional, inventory thought on the hoard: rejected; not owed, and the hoard joke is already one line.
- heart / progression notes for 0009 (no more than one hospital touch; deliver the bigger jump; break the "trapped, nothing happens" ending): carried to 0009, no change here.

## Revision: The growth numbers were rebalanced (engine data changed; the event log did not). (1) Replace every system line in this chapter (notices and sheet windows) with the exact current engine output: python3 tools/stats.py log --chapter 0008 for notices and python3 tools/stats.py sheet --after 0008 (with --only for a partial sheet, or the point between events for a mid-chapter sheet) for windows. (2) Fix every prose sentence that quotes or implies one of those numbers (a stat value, a ratio like 'eight beetles') so it matches the new engine values; never repeat a system number in the narration, show his reaction instead (python3 tools/check_numbers.py must pass). (3) Apply .claude/skills/author-voice/tells-check.md to the lines you touch: no drum-roll fragments. Change nothing else in the story.

## Round 1 merge

Input: c0008v1 delta reports after the growth revision (NOT PASS: tells; the rest PASS, reader-sim with optional fixes). Output: c0008v2 (1,701 story words; paragraph and number checks pass).

- tells 1, narration restating the window ("Strength had moved. Barely." and "And it had moved."): fixed. Both cut; the window goes straight to his eleven-beetles blurt, and the printouts line now ends "and this one hadn't." as his own reaction.
- tells 2, drum-roll "Something in the bones caught the light.": fixed; merged into the daylight paragraph as something small among the bones that shone, then the metal and chain in one line.
- tells 3, stacked verdict lines after the chain: fixed. "And it was lying among the bones she'd eaten." cut; "So there were people here. Or there had been." became his own thought (*People. Here, somewhere. Or once.*) folded into the "couldn't tell when" paragraph. *You ate someone.* stays as the one statement (outline: one thought, never repeated).
- tells 4, composed moral line in panic ("You lay there and things got done to you."): fixed; one concrete memory instead, the hospital bed with people standing over it deciding things.
- tells 5, five stacked short lines at the skin giving: fixed. "The skin gave with a small pop..." is one line; "She didn't move, so he ate, and not like someone who was hungry..." folds into the making-a-point paragraph. The froze-with-mouth-full line kept. Skin beat (outline plan-check fix 5) intact.
- tells 6 / reader-sim 2, "annoyed or proud" summary and the goat-was-free explanation: fixed, satisfying progression too. Both cut; the earned part survives in one clause ("He'd opened it with his own teeth, though.") before the printouts line, so annoyed (blurt) and proud (printouts) are shown, not named. This cuts further than the earlier round's ending on "annoyed or proud"; it doesn't undo the "He decided he was both" cut.
- reader-sim 3, larder theory dropped too slowly: fixed, keeping series F2 (he tests the theory and has nothing better). Now his thought *So much for the larder. Who lets their dinner chew on them?* plus "He didn't have a better idea."
- reader-sim 1, "she" unexplained (0007 calls the dragon "it" throughout): fixed this time, reversing the earlier rejection of pov-secrets' optional note because two readers now noticed it. One clause at the first look: somewhere on the flight, with her claws in his shoulder, *it* turned into *she* in his head and he couldn't say why. He admits he's guessing; no mothering hint added. "Then at her." became "Then at the dragon." so the switch happens in that line.
- reader-sim 4, progression fatigue: carried to 0009 (bigger jump owed there), no change here.
- shape note, 0009 still says "Strength had been 2.76" after the marmot: out of scope for 0008; 0009 must be updated to 3.08 when it is revised.

## Round 2 merge

Input: c0008v2 reports (NOT PASS: fun, tells; the rest PASS). Output: c0008v3 (1,711 story words; paragraph and number checks pass).

- fun 1, "*So much for the larder. Who lets their dinner chew on them?*" composed quip in a moment of terror: fixed. Back to plain reasoning, close to v1 but shorter: *I'm the larder.* had been his theory a few minutes ago (0007's line, said in this hollow); you kept a larder from wandering off, you didn't let it chew on you. "He didn't have a better idea." stays. This keeps series F2 (he tests the theory) and reader-sim 3 (dropped fast: two lines, no "starting to look stupid" stretch), so none of the earlier fixes are undone.
- tells 1, "Then she rumbled." drum-roll line: fixed; joined to the claw paragraph ("...out of the light, and a rumble came out of her."). The next paragraph carries the sound.
- tells 2, printouts summary line: fixed. Cut; "He'd opened it with his own teeth, though" became "But he'd opened it with his own teeth." plus his blurt *It went up. It actually went up.* Annoyed (beetles) then proud (blurt), shown not settled. This cuts the hospital-printouts touch from the earlier round; the outline's annoyed-and-proud beat still lands, and the hospital already appears twice in the chapter (bed, night nurse).
- tells 3, "Not much." verdict fragment: fixed; "A little warmth spread through his chest, thin next to the goat's." (no number).
- tells 4, "He sat there." timing line: fixed; cut, the ending is now "Her eyes hadn't opened." then "He started counting the scales on her tail."
- tells optional, "Halfway. / The ground under him moved.": fixed; one sentence ("He was halfway, and could feel the night air on the other side, when the ground under him moved.").
- tells optional, "A lot bigger." one-line paragraph: fixed; "She was a lot bigger than the goat had been."
- tells optional, stacked "Most of the marmot... / She was still watching him.": fixed; merged into one line.
- tells optional, "the hospital bed again": no change; the report says it can stay, and it drives the "No." that follows.
- Note: tools/lint_chapter.py (suggested by fun) still prints the old anti-AI style hits (he'd, "just", long sentences); ignored, those rules were removed by the author.
