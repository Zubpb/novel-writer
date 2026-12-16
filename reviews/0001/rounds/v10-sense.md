chapter-sha256: 5ebefc5a537ab9f64d1419470b135fde5158904787fac8e06cd4a25a0b08c88d

# hunt-sense round 9 recheck: chapters/arc-01/0001.md (v10)

Read first: CLAUDE.md, the benchmark (bible/reference/shadow-slave-ch2.md), "Learned from the author", voice-examples section 2, the merge log, my round-8 report (v9-sense.md) and r10.diff. Then I read the whole chapter again. Ids are paragraph.sentence, with the paragraph numbered by its line in the file.

## Round-8 flags

- 93.2-93.3 grief (MUST FIX): FIXED. "Lily had still been holding his hand when the monitor stopped, and Mum and Dad would know by now. He thought about them getting that phone call, and his throat closed up." No more repeat. "holding his hand" is down to two uses (17, 93).
- 39.3 the dip: FIXED. "scraped properly until he had worn a shallow dip into the wall" puts the time into the sentence. 41 "It was slow work" now looks back over it, which reads fine.
- Note 107: rewritten as one sentence (see the note below). Note 43.2: unchanged, still passes.

## Italic thoughts and his physical situation

No thought changed. 11.1 (lying still, no pain), 21.1 (folded in the dark box, panic: a loud blurt, not composed), 37.1 (in the box, just found claws), 47.1 (in the box, hungry, not in danger), 67.1 (on the cave floor, panic at the tail), 79.1 (calm, at the pool): all ok. No composed thought comes during the cramp (87), the tail bites (89-91) or the skeleton (103-109).

## Flagged sentences

| id | quote | fails | closest example | fix |
|---|---|---|---|---|
| 99.3 (MUST FIX) | "Around him there was only stone and water." | Is it literally true? No. Six lines later the spine, "as thick as a tree trunk", runs "round behind the broken shell", the shell he's crouched at while this line is said. The narrator states a fact that the chapter then proves false, so a reader who goes back thinks "wait, the skeleton was right there". It's the same mistake round 4 fixed ("Apart from the pool, the pale shapes were the only other things in here": not true, he can't know it). It's also a flat one-fact line closing the paragraph, and it leaves 101's "something pale" with no lead-in. | Round 4 "pale shapes were the only other things in here" (not true, fixed to "Nothing else nearby was food") | his real reaction: let the starving search lead into the pale thing, in one flowing sentence. "He crawled back to the broken shell. One piece still had some of the sticky stuff on the inside, the same goo he had gagged on in the dark, and this time he licked it clean without gagging, then kept licking the bare shell long after the taste was gone. When he finally lifted his head and looked round for anything else to eat, there was only the pool and the wet stone, and, just past the edge of the light, something pale." Then 101 starts: "He got up and wobbled towards it. Out there everything went dim..." |

## Notes, not must-fix

- 107.2 "Something that big had lived in here, right next to his egg, while he couldn't even walk in a straight line, and the ribs went on..." The "while" ties two times that don't belong together: the creature lived there in the past (and is dead), and he can't walk now. On a quick read it can sound like "it lived here while he (in the egg) couldn't walk". The fear also still has no reason on the page to be fear of something alive. Suggested, his reasoning in one sentence, without saying what killed it: "Every scale on him went flat. Something that big had lived in here, right next to his egg, and if there had been one there could be more, and he couldn't even walk in a straight line yet. The ribs went on past where he could see, into the dark."
- 101.2 "with his eyes still dazzled from the light". He has just spent a while at the shell, which is out of the beam ("a short crawl away", 57), so "dazzled" (glare) overstates it. "with his eyes still used to the light" is accurate and keeps 105's "As his eyes caught up with the dark".
- 71.3 "He meant to look first": with "into the water" cut, "look" has no object, and it is unclear why he would plan to look before he knows there's a reflection. "He meant to check the water first, but the moment his nose touched it he was drinking..." says it plainly.
- 55.2 "a cracked little squeak of a laugh came out of him, until the cold made him stop." The laugh is the subject, so "made him stop" has nothing for him to stop. "...and he let out a cracked little squeak of a laugh, and kept laughing until the cold made him stop." Small wording point.

## Changed lines checked and passed

7 (split reads like the benchmark's reasoning, "That made no sense, though, because..."), 15 ("more confused than scared" is true before the coffin idea hits at 21, and it's the benchmark's own move), 39, 49 ("The hunger sat"), 59 (the cut "pale shapes" line removes nothing he needs; 101 brings the pale thing in), 81 ("the grin slid right off his face" is a real dip when Lily isn't there, then the dream belief brings him back), 93, 103, 105, 109.

sentences judged: 126, flagged: 1 (1 must-fix)

VERDICT: NOT PASS
