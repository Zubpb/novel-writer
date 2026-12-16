chapter-sha256: 5ebefc5a537ab9f64d1419470b135fde5158904787fac8e06cd4a25a0b08c88d

# Foreshadow CHECKER: chapter 0001 (round 9, v10)

Round 8 passed with no must-fix flags, so nothing is carried over. My optional L81 note is now in (the grin slides off his face, then "Then he remembered it was a dream"). It works, and the humour stops when Lily comes up, as mc.md rule 5 asks. T05's wording has been fixed in threads-open (commit bf8b3f6), which closes my side note. I checked every changed line in r10.diff against secrets.md, master-plan, arc-01, threads-open and the character files, then read the whole chapter again.

## 1. Contradictions with secrets or the future plan
One, and it's a regression.

**L99: "Around him there was only stone and water."** The narrator says this flatly, and it isn't true. Two lines later he walks to "something pale", and L105 has the spine "running round behind the broken shell", which is right where he is standing. A reader sees the contradiction straight away. It also undercuts the most important plant in the chapter: the mother's body curled round her egg (secrets #3). On a reread, this line says nothing was there. The same mistake was flagged by five roles in round 4 ("the pale shapes were the only other things in here": he can't know it, and it isn't true), and it has come back as a trim. Word-neutral fix in the benchmark register, merging L99's last sentence with L101's first:

> "...then kept licking the bare shell long after the taste was gone. In the light there was only stone and water, but past its edge he could just make out something pale, and he got up and wobbled towards it. Out there everything went dim, ..."

This adds 1 word (1,999 in total). It is accurate to what he can see, and the pale shape becomes the next thing he goes after when he's looking for food, so it carries his reasoning and isn't a separate statement.

Everything else is clean:
- L93: "still been holding his hand when the monitor stopped" plus "them getting that phone call". The parents are still absent, which matches mc.md, and the death is still at night.
- L59: the "pale shapes" line is cut. That's fine for foreshadowing, because the skeleton now shows up only when he goes looking for food, which makes it quieter.
- L107: "while he couldn't even walk in a straight line, and the ribs went on past where he could see, into the dark." The fear is still about size and his own weakness, with no killer implied, so the cause of death stays open.
- L7, L15, L39, L49, L55, L71: these are voice changes only, with no lore effect.

## 2. Hints too pointed
None.

## 3. Planned plants still on the page and reading as ordinary
- Nothing hurts (#3, the illness was the egg): L5-7, L25, L41, L87.
- Lily as if alive (T18, #3b): L81 and L93.
- Old man (T12): L17 and L77.
- Old egg (#3b): L59 "like old stone". The bone is "dry" (L103), which fits a thousand years.
- Weak start for a true dragon (#4): L61, L75, L81, L103, L107.
- The skeleton beside the egg (#3): L105-107. He feels only fear. This one is weakened by L99 until the fix above goes in.

## 4. Missed chances
None.

## 5. Threads planted or touched
- T12 planted. T18 planted.
- Secrets #3, #3b and #4 are seeded without thread IDs. T05, T13 and T16 are correctly not planted.
- Canon to log: unchanged from round 8 (he died at night, the parents heard by phone, her bones are too hard for him to bite).

Must-fix flags: L99 "Around him there was only stone and water." (false, and it contradicts the skeleton beside the shell). Use the replacement above.

VERDICT: NOT PASS
