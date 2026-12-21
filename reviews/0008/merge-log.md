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
