# 0004 merge log

## Round 1 merge

Input: c0004v1 reports. NOT PASS: continuity, reader-sim. Output: c0004v2 (1,884 story words; paragraph_check and check_numbers pass).

Must-fix:
- Continuity 1 (MUST FIX), "half expected to wake up with the cuts gone" with no sleep since the cuts: **fixed**. Now "He'd half expected them to have closed up by now." Healing guess still broken.
- Reader-sim 1 (required), opening cloud climb repeats 0002-0003, two dead-end ledges: **fixed**. Dead-end ledges cut. The blood smell now comes up through the cloud on the wind, so the descent has a pull ("He climbed faster after that."). Outline beat 1 kept (blind in the cloud, out onto grass, thirst, cuts still open).

Recommended / optional, applied:
- Continuity 3, trickle and goat placement: **fixed** with the same rewrite. The trickle runs down the way the smell comes from; he drinks on the way and follows it to the goat, so the wet ground by the goat's head is the same water.
- Continuity 2, belly vs. opened chest on the same side: **fixed**. He tries "higher up, along the back" before going round.
- Reader-sim 2 and shape note, "Nothing came." twice: **fixed**. Kept for the cough only. Under the roots, a stretch of forest back along the slope goes up in birds, then settles; the threat stays alive without being shown. New canon detail (author to accept or reject).
- Reader-sim 3, wound re-list under the roots: **fixed**. One line (shoulder crusted, itching, not bleeding). "I found that. I was eating that." kept.
- Reader-sim 4 and heart optional, closing hook: **fixed** the specific-to-him way: "the way he'd always read his test results". Ending on *Where's my name?!* kept (outline).
- Natural and meaning, "There was no cough in it." points at the heart beat a second time: **fixed** (cut; both reports agree).
- Fun and series, "*No. Absolutely not.*" repeats 0002: **fixed**. Now only "*That is the inside of a goat.*"
- Series, fourth cramp-folds-him beat: **fixed**. Hunger pulls him forward to the hole instead.
- Series, gag replays the egg: **fixed**. Trimmed to two short paragraphs.
- Series, three "?!" reactions: **fixed**. "*That's a goat?*" made plain; "*Why is this good?!*" and "*Where's my name?!*" kept.
- Meaning, "*Not here. This can't be where you start—*" vague/game talk: **fixed**. Now "*Not again. Not on day two—*" (ties to his first death, still cut off, no reflection).

Rejected:
- Natural, aim "out of spite" at the bird: **rejected**. The report says it can stay; it reads as his pettiness, and the bird is already named in the line before.
- Progression, foreshadow and series batch notes for 0005 (felt size of the Strength jump, root hiding place not "leaves", 0005 not a third food chapter, T13 touch): **not for this chapter**, carried to the 0005 planner.

No flips: this is the first merge.

## Revision: The author changed the system display to small numbers with decimals. Replace every system line in the chapter (the 【EXP +...】 notice and the sheet window) with the exact current engine output: python3 tools/stats.py log --chapter 0004 for the notice and python3 tools/stats.py sheet --after 0004 for the sheet. If any prose sentence quotes one of those numbers, update it to match. Change nothing else. python3 tools/check_numbers.py must pass.

## Revision: The growth numbers were rebalanced (engine data changed; the event log did not). (1) Replace every system line in this chapter (notices and sheet windows) with the exact current engine output: python3 tools/stats.py log --chapter 0004 for notices and python3 tools/stats.py sheet --after 0004 (with --only for a partial sheet, or the point between events for a mid-chapter sheet) for windows. (2) Fix every prose sentence that quotes or implies one of those numbers (a stat value, a ratio like 'eight beetles', 'nearly double') so it matches the new engine values; never repeat a system number in the narration, show his reaction instead (python3 tools/check_numbers.py must pass). (3) Apply .claude/skills/author-voice/tells-check.md to the lines you touch: no drum-roll fragments. Change nothing else in the story.

## Round 1 merge

Input: c0004v1 reports (this run). NOT PASS: tells only; all thirteen other checkers PASS. Output: c0004v2 (1,891 story words; paragraph_check and check_numbers pass). No earlier fix undone; the cough beat from the earlier merge is kept, only re-shaped.

Tells must-fix:
- 1, stacked verdict lines at the tooth marks ("Those were tooth marks." / "Whatever had done this had done it today."): **fixed**. Both cut. The "today" realisation is now his own panicked thought, tied to his day: *It was here this morning. While I was getting hit by a bird, it was down here eating.* Then he pulls his snout out and goes for tracks.
- 2, "Nothing came." (cough beat): **fixed**. Merged into one paragraph of action: he waits for the cough, it doesn't come, his head swings back while his legs keep going. Heart beat kept.
- 3, "More of them this time. And they stayed.": **fixed**. One sentence: "the lines were back in front of his eyes, more of them, and this time they didn't go away."

Tells minor:
- 4, "The warm, full feeling ... turned over into something cold.": **fixed** (cut; "He didn't take his foot out of the toe." carries it).
- 5, "It annoyed him far more than it should have.": **fixed**. Now his voice: *That's MY goat.* / *Sort of.*
- 6, "Name. Then two dashes..." / "Nothing loaded.": **fixed**. "He waited for the dashes after Name to turn into something. They didn't." then *Where's my name?!* (outline ending kept).

Rejected: none. No conflicts between reports.

## Round 2 merge

Input: c0004v2 reports. NOT PASS: fun, tells; the other twelve PASS. Output: c0004v3 (1,878 story words; paragraph_check and check_numbers pass). No earlier fix undone.

Fun must-fix:
- 1, "*That's MY goat.*" / "*Sort of.*" under the roots: **fixed**. Both lines cut; "*I found that. I was eating that.*" restored as the plain, petty version. Conflict note: these two lines were the round-1 fix for tells 5 ("It annoyed him far more than it should have."), so going back to v1 would undo that fix. Resolution that satisfies both: no narrator verdict and no punchline; the thought is followed by a physical action, "He turned his head back the way he'd come, though all he could see from in here was dirt and roots." (the fun report's own suggestion).

Tells must-fix:
- 1, "It was raw heart. It had flies on it. His jaw didn't care.": **fixed** (cut). *Why is this good?!* runs straight into "By the fourth mouthful...".
- 2, "Most of a whole goat." and "it hadn't even had to climb inside": **fixed** (both cut). Now "Nearly all of it was still lying back there, and the thing with that foot was going to come back and crunch up the lot, hide and all." The italic outburst carries the jealousy.

Tells optional, applied (cheap):
- 3, "His whole snout fitted." alone on a line: **fixed**, merged ("...to check, and the whole of his snout fitted."). *Oh, shit.* is the reaction.
- 4, "Not dried. Not even sticky.": **fixed**, folded in ("wet and shining, not even sticky yet.").
- 5, "He was already standing in one.": **kept** as the report advised; with 3 and 4 fixed it now stands alone.
- 6, "It would take him in the same mouthful as the ribs and never know he'd been there.": **fixed**. Now his own blurted thought, *It wouldn't even notice me. I'd go down with the ribs.*, before *Not again. Not on day two—* (unchanged). Outline beat 5 (he works out what it means for him) kept.

Rejected: none.
