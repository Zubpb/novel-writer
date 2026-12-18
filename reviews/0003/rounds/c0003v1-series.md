chapter-sha256: 7b24933e84fd49f2750127701ebfc3098626ddc1e4926589f10ef4b59f273342

# Series check, 0003 (c0003v1), against 0001-0002

Started from `python3 tools/series_lint.py chapters/arc-01/0003.md`. Only two chapters come before this one, so the comparison set is 0001 and 0002. Blind-reader files in `reviews/plot/` were written after chapters 1-3 and predict 0004 onward, so check 6 has nothing to test here.

## 1. Repeated beats

**a. The second gust (lines 67-69). Should fix.** 0002 ends on gusts shoving him off the cliff. 0003 has the wing gust at 35-39 (he goes flat), then a second gust on the lip at 67-69 (face pressed to rock, holds on). The first one is turned by the wings, which is new. The second is the same beat a page later; the only change is that the torn claw has to grip, and line 65 already gives us that toe burning. This is the role file's own example of a repeat ("a second gust that he survives by pressing flat").
Fix, changing what happens rather than the wording: drop the gust and make the lip's own problem the bird mess the chapter already set up at line 53. Replace 67-69 with:
> Halfway along, the rock under his front feet went white and slick with old bird mess, and the torn toe skated on it. He jammed the toe into a crack to stop himself, and the pain went up his leg so hard his eyes watered.
(Keep 71, "He did the rest squinting...", or change it to "He did the rest with his eyes on his feet, and didn't look up until his nose bumped into twigs.")

**b. Bite skids off (line 83).** 0001 had "his teeth skidded right off" on the bone; 0003 has "His teeth skidded straight off" on the egg; the ch 4 plan has a third failed bite on goat hide. The egg one turns (the jaw click, then the tail solution), so the beat itself is fine, but the word is identical. Replace with:
> His teeth slid off the curve of the shell without marking it. Something clicked in his jaw...

**c. Dragon-thing deflated.** Roar to squeak (0001), jump-fly (0001), "fire in their bellies" (0002), fire to spit (0003). Each one escalates (0003 is the first real try, in a fight), so no flag now. Note for 0004 onward: this gag has been used in every chapter so far; skip it for a few chapters.

**d. Going down a ledge the hard way.** 0002's slip and 0003's fall off the lip (175-177) differ: this one is forced by an enemy. No flag.

## 2. Repeated wording and tics (counts: 0001 / 0002 / 0003)

- "flat" (pressing himself flat): 2 / 6 / 4 (lines 37, 63, 103, plus 69's face pressed to rock). Vary two in 0003:
  - 63 "he did that stretch flat against the cliff" -> "he did that stretch with his side scraping the cliff".
  - 103 "He ducked flat and stared out at the sky" -> "He froze and stared out at the sky".
- "came out (of him)": 6 / 3 / 3. Line 101 "A squeak came out of him, much too loud" -> "He squeaked, much too loud, and it bounced round the crack." (Leave 167/169, the fire beat needs it.)
- "hissing through his teeth": 0 / 1 / 1, word for word. Line 97 "he hopped on the spot hissing through his teeth" -> "he hopped on the spot, sucking air through his teeth".
- "swore / swearing": 0 / 1 / 2 (63 "swearing under his breath", 117 "He swore"). Cut one: 117 "He swore, jerked it level" -> "He jerked it level, too late".
- Swear thoughts at the crisis: 0002 *Shit!* at the claw, 0003 *Fuck!* at the hawk. One each is fine; watch that 0004 doesn't give the footprint a third.
- "his stomach cramped (again)": 3 / 3 / 3. The hunger cramp is the engine of all three chapters. 0003 uses it twice (51, 81). Line 81 "Then his stomach cramped again, and he bit down." -> "Then his empty stomach decided for him, and he bit down." Note for 0004: he's fed now; the cramp should retire.
- "came round the mountain" (gusts): 0002 and 0003 line 35. Fine once; goes away with fix 1a.
- "with grass in the cracks": 0002 and 0003 line 49. Reads as a callback; leave it.
- Paragraph openers: "He had" 5 times in 0003 (13, 77, 79, 131, 141), and 77 and 79 are back to back. Line 79 "He had his mouth open over the nearest one and stopped" -> "His mouth was open over the nearest one when he stopped".

## 3. Loop test

- 0001: wakes trapped, wants out, digs out, finds he's a dragon, ends hiding from the skull.
- 0002: hungry and cold, leaves the cave, climbs down, gets hurt by the mountain (torn claw), ends cold and unfed on a ledge.
- 0003: hungry, crosses to a nest, eats (first win), gets hurt by a creature, ends fed but cut, heading down.
0002 and 0003 share "hungry, on the cliff, hurt" but 0003 turns it: first success, first enemy, first fight, and he ends fed. Not a loop. Warning for 0004: a third "hungry, goes down, gets hurt" would be one; the 0004 plan (goat carcass, the system, the footprint, the run) breaks it.

## 4. Movement

Yes: first food, first fight and loss, injuries that carry into 0004 onward (shoulder cuts, cheek, ribs), no fire established, the hawk and two eggs set up for 0010, and "no people anywhere" on the page. Passes.

## 5. Open threads

T13 (rib lump) planted in 0002, quiet for one chapter: fine. T18 fed (line 27). "Something wrong with him in particular" (197) keeps the weakness question alive. Nothing has been quiet for 3+ chapters.

## 6. Blind-reader guesses

Not applicable to 0003 (the readers read it). For the record, blind readers 2 and 3 both predict the hawk revenge at ch 9-10 (high), which matters for the 0010 series check, not this one.

No must-fix items. 1a is the one a reader is most likely to notice and should be taken; the rest are wording.

VERDICT: PASS
