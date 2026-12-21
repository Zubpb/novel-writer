chapter-sha256: e3cf284a42100766941572b55bff7ade91e5b183404481f2da19bf4a18f4b057

# Section review, chapter 0001 (v9), round 8, all four sections

Read: CLAUDE.md, the shadow-slave-ch2 benchmark, the author-voice "Learned from the author" list, voice-examples, the merge log (not reopened: "Knees, wrists, chest.", the coffin blurt, *Am I... dead?*, the exhaustion echo, the tail-humans line, "Mum and Dad would know by now", the skull fear without "what killed it", "This morning"), my round-7 report, and r9.diff. I checked every changed line and read the whole chapter again.

## Round-7 flags: status
- S1 L7 rejected point-after-point paragraph: FIXED. It now flows as one run of reasoning in the benchmark register (one new sense slip, see S1).
- S2 "froze again": FIXED ("froze").
- S2 nits ("for a while" twice, "stared at his arms in the dark", "broke away", L43 length): FIXED.
- S3 shell "next to him": FIXED ("Back where he had come out").
- S3 L81 and-chain: FIXED (split, nothing lost).
- S3 "It hurt" opener twice, L95 inversion: FIXED.
- S4 "licked it clean ... licked it again": FIXED (new small tag, see S4).
- S4 skeleton visibility: FIXED ("As his eyes caught up with the dark").
- S4 stock "what else might be waiting back there in the dark": FIXED (cut). The replacement has a new problem, see S4.
- S4 "Every scale on his body": NOT done; minor.

## Step 0: lint
Long sentences at L7 (50), 17, 23, 43, 59, 71 (x2), 83, 91, 95, 99. All except L7 flow and carry his state the way the benchmark does: fine. L7 is handled under S1. Coffin repeat (L21) kept on purpose. "like a person" (L25) and "like an idiot" (L49) are plain usage. No "he'd" in the narration, no em dashes, no stray asterisks.

## Metronome
Six thoughts (*Am I... dead?*, coffin, *What the hell...?*, *Since when do I get hungry?*, *That's not mine!*, *I'm a DRAGON!*), each a loud blurt or a real question, well spaced, and most reactions sit in the narration. No metronome. Word-level tic to watch: "until" appears 14 times in under 2,000 words, five of them in S3's first half (see S3 nit).

---

## SECTION 1: PASS (one small fix recommended)

Sentence verdicts:
- "Nothing hurt." ok
- "Luke lay very still and waited ... because it always did." ok (kept)
- "For as long as he could remember, the pain had woken up before he did." ok
- "It lived in his knees ... so every morning, before he moved, he checked on it." ok
- "Knees, wrists, chest." ok (kept)
- "This morning, there was nothing there." ok
- "His joints moved without grinding, his ribs didn't ache, and his chest felt so light that for a moment it actually scared him." ok. Plain feeling word, benchmark register. Good fix.
- "Even on the best days something had always hurt, so his first sleepy guess ... but that didn't make sense either, because morphine had never done this for him; on a good night it only blurred the pain enough to let him sleep." **sense slip + length.** "either" points back at nothing: no earlier explanation was ruled out. At 50 words with a semicolon, it is also the longest sentence in the chapter and reads a little written. "Even on the best days something had always hurt" still restates P2's "because it always did" (minor; it now works as his reasoning, so I accept it).
- "That left one other explanation, and he didn't like it." ok
- "The doctors had said it would be soon." ok
- *Am I... dead?* ok (kept)
- "He opened his eyes." ok
- "The green glow of the heart monitor was gone ..." ok
- "The darkness was so complete that he blinked three times ..." ok
- "He tried to sit up and banged his head." ok
- "He pushed out with his elbows and knees and found walls ..." ok ("Confused," cut, nothing lost)
- "He listened for the monitor and heard only his own breathing." ok
- "The last time he had heard the monitor, it had been slowing down." ok
- "The old man in the next bed ... holding his hand so tightly it almost hurt." ok
- "You're okay, Lucky," ok
- *A coffin. I'm in a coffin!* ok (kept)
- "He went cold all over." ok
- "They thought he was dead." ok
- "They had put him in a box ... soon it was going to run out." ok
- "He kicked and shoved ... and screamed for help." ok
- "What came out was a high, thin squeak ... shocked him quiet for a moment." ok
- "Then he screamed again anyway ... bracing himself for the burn." ok
- "Shouting always cost him a hot ache low in his chest that took an hour to fade." ok
- "It never came." ok (kept echo)
- "He breathed in, and his lungs filled all the way to the bottom without catching." ok
- "He breathed out and did it again ... didn't seem to be running out after all." ok
- "Then he had it." ok
- "Of course, this was a dream." ok (benchmark "Of course")
- "He was still lying in that bed with Lily next to him ... at the end." ok
- "It was the only explanation that made sense ... until his heart calmed down." ok

Fix (L7, recommended): drop "either" and the semicolon, keeping the flow:
"Even on the best days something had always hurt, so his first sleepy guess was that the nurses had doubled the morphine. That made no sense, though, because morphine had never done this for him, and even on a good night it only blurred the pain enough to let him sleep."
What it loses: nothing; it keeps his reasoning on the page and is still flowing, not point-after-point.

## SECTION 2: PASS (one small fix recommended)

Sentence verdicts:
- "He pressed his hands against the wall in front of him, and froze." ok (fixed)
- "His fingertips felt wrong, hard and narrow and ending in sharp points." ok
- "When he dragged them down ... little flakes pattered onto his knees." ok
- "He snatched his hand back ... feeling the points with his other hand in the dark." ok
- "They were hooked, and they grew out of the ends of his fingers ..." ok
- *What the hell...?* ok
- "Well, it was a dream, and dreams were allowed to be weird." ok
- "Whatever these things were, they worked better than fingernails, so he gritted his teeth and started scraping properly." ok
- "There was a shallow dip in the wall." **clarity / time slip.** With "Soon," trimmed, this reads as if the dip was already there, and it is a flat one-fact closer right after he starts.
- "It was slow work." ok
- "When his arms grew tired he stopped to rest, braced for the heavy kind of exhaustion ..." ok
- "Instead, the ache just faded." ok
- "He flexed his arms in the dark, waiting for the catch, and when none came he went back to work." ok (fixed)
- "At some point he fell asleep ... something wet and sticky." ok
- "He was still folded up in the same darkness ... until his claws found the dip he had scraped." ok
- "Gagging, he wiped his face on his arm." ok
- "His stomach growled so loudly that the sound echoed around him." ok
- *Since when do I get hungry?* ok (author-approved shape)
- "The ache sat right under his ribs, hollow and gnawing, and he was grinning in the dark like an idiot." ok (nit: "The ache" comes two paragraphs after the arm ache "faded"; "The hunger sat right under his ribs..." would remove any doubt)
- "He scraped faster." ok (approved)
- "Finally, his claws broke through." ok
- "Cold air touched the tips." ok
- "He shoved, and a piece of the wall came away ..." ok (fixed)
- "He kept shoving and kicking until the whole thing split ..." ok

Fix (L39, recommended): fold the dip into the scraping so it is clearly his work:
"Whatever these things were, they worked better than fingernails, so he gritted his teeth and scraped properly until he had worn a shallow dip into the wall."
What it loses: nothing; it removes a flat closer and keeps the later "the dip he had scraped" clear.

## SECTION 3: NOT PASS (one must-fix)

Sentence verdicts:
- "The stone was freezing, and he was wet all over." ok
- "Luke lay there shaking ... and laughed, a cracked squeak of a laugh, until the cold made him stop." **nit: repeat.** "laughed ... a laugh", and the same "laughed until" shape returns at L85 ("laughed until he coughed"), with "until" again in the next sentence.
- "It was some kind of cave." ok
- "Damp rock rose on every side ... a single beam of daylight." ok
- "It fell on the floor a short crawl away ... until the shaking eased." ok
- "Beyond the light, everything was dark." ok
- "Pale shapes stood out there, too dim to make out." ok
- "Back where he had come out lay the pieces ... and all of them were curved." ok (fixed)
- "He tried to stand up and fell forward ..." ok
- "He couldn't stay up on two legs ... slapped the stone." ok
- "Luke looked round." ok
- "There was a tail." / "A long, thin, pale tail, and it was coming out of him." ok
- *That's not mine!* ok
- "He scrambled away from it in a panic ..." ok (best paragraph)
- "Humans didn't have tails, that was like the first thing about humans." ok (kept)
- "He tried to make it lie still ... all the way up his spine." ok
- "At the edge of the light was a small pool." ok
- "He crawled over to it on four legs ... until he wanted to bite it." ok
- "He meant to look into the water first ... shivering again." ok
- "When he finally did look ... he jerked away so hard that he sat down." ok
- "He crept back." ok
- "It was all neck and eyes ..." ok
- "When he opened his mouth, it opened its mouth." ok
- "He leaned closer and closer ... broke apart into ripples." ok
- "He knew exactly what that was." ok
- "He had read about them his whole life ... told him a story about one." ok
- "Luke looked at the curved pieces of shell ... slapped the water." ok
- *I'm a DRAGON!* ok
- "He turned his head to tell Lily, and found only the dark past the light." ok
- "Then he remembered it was a dream, and twisted round ... fell over." ok (fixed split)
- "There they were, two little wings ..." ok
- "He tried to open them and found a muscle ..." ok
- "The wings shivered, barely lifted, and dropped." ok
- "If this was a dream, then he could probably fly." ok
- "A rock about as high as a kitchen chair ..." ok
- "He jumped before he could think better of it ..." ok
- "Then they folded, and he landed on his belly ..." ok
- "He lay there and laughed until he coughed." ok (but see the L55 repeat)
- "That was when his stomach cramped ..." ok
- "He curled up on his side ... he wasn't laughing any more." ok
- "It had hurt the way the bad mornings used to hurt." ok
- "You didn't get cramps in dreams... did you?" ok
- "Uneasy, he pulled his tail round ... bit down on it, hard, to wake himself up." ok
- "It hurt, sharp and real, right up to the base of his tail." ok
- "He yelped and let go, then bit down again, harder ..." ok
- "So he really had died." ok
- "Lily had been holding his hand when it happened, and Mum and Dad would know by now." **repeat (with the next sentence)**
- "He thought about Lily still holding his hand after the monitor stopped, and Mum and Dad getting the phone call, and his throat closed up." **repeat.** Two sentences in a row each say "Lily ... holding his hand" and "Mum and Dad ...". At the chapter's grief beat this reads as the same thought written twice, and the author will see it (it is also the third "holding his hand" in the chapter, counting L17).
- "He lay down with his chin on his sore tail ..." ok
- "A thin, squeaky whine kept leaking out of him ..." ok
- "He only made himself get up when the cold crept back into him ..." ok (fixed)

Must-fix (L93). Keep "Mum and Dad would know by now" (merge log), say each person once:
- Option A: "So he really had died, and Mum and Dad would know by now. He thought about Lily still sitting on the edge of the bed, holding his hand after the monitor stopped, and his throat closed up."
  Loses: the phone call image.
- Option B: "So he really had died. Lily had still been holding his hand when the monitor stopped, and Mum and Dad would know by now. He thought about them getting that phone call, and his throat closed up."
  Loses: nothing; keeps every image once.
I'd take B.

Recommended (L55): "Luke lay there shaking and gulping down the cold air, and a cracked, squeaky laugh came out of him, the first sound he had made since the screaming." Or simply: "...and a cracked little squeak of a laugh came out of him." Either removes the "laughed ... laugh" double and the first "laughed until"; L85 keeps its "laughed until he coughed".

## SECTION 4: NOT PASS (one must-fix)

Sentence verdicts:
- "He crawled back to the broken shell." ok
- "One piece still had some of the sticky stuff ... licked it clean without gagging, then kept licking the bare shell, in case." **nit: trailing tag.** "in case" hangs off the end and leaves the reader to finish it (in case of what?).
- "Nothing else nearby was food." ok (mild landing line; acceptable)
- "He got up and wobbled towards the nearest of the pale shapes ..." ok
- "Out there everything went dim, and with his eyes still full of the bright light, he had to feel his way ..." ok
- "He put a claw on it, and it was dry and ridged and cold, and it was bone." ok
- "Desperate, he sniffed it and then bit it anyway ..." ok
- "As his eyes caught up with the dark, he looked along it." ok (fixed visibility)
- "It was a spine as thick as a tree trunk ..." ok
- "At the near end, turned towards him, was a skull with eye sockets bigger than he was." ok
- "Every scale on his body went flat as he understood what he was looking at." **narrator explains him (flag 19) / textbook.** He already knows it is bone; "as he understood what he was looking at" is a label for the reader, at the chapter's peak of fear. ("on his body" also echoes "his whole body" from v8; minor.)
- "Something that big had lived in here, right next to his egg, and he couldn't even walk in a straight line." ok as reasoning, but it is now a separate flat sentence after the label.
- "The ribs went on far past where he could see." **landing line.** With the stock clause gone, the paragraph ends on a short flat statement, so the climax fear reads as three reports in a row: the point-after-point shape the author rejected, at the end of the chapter.
- "He backed into the patch of light one step at a time." ok
- "Then he crouched there ... stared at the darkness behind the skull." ok (ending, keep)

Must-fix (L107). Put the fear back into one flowing run with his reasoning, no label, no killer or mother hint:
- Option A (closest to the text): "Every scale on him went flat. Something that big had lived in here, right next to his egg, while he couldn't even walk in a straight line, and the ribs went on far past where he could see, into the dark he had just been feeling his way through."
  Loses: the label only. Gains: the fear is tied to what he just did.
- Option B: "Every scale on him went flat. Something that big had lived in here, right next to his egg, and he couldn't even walk in a straight line, and the ribs just kept going, past the light and past where he could see, until he stopped wanting to know how far."
- Option C (most plain): "Every scale on him went flat. Something that big had lived in here, right next to his egg, while he couldn't even walk in a straight line, and the ribs went on far past where he could see."
I'd take A.

Recommended (L99): "...and this time he licked it clean without gagging, then kept licking the bare shell long after the taste was gone. Nothing else nearby was food."

---

## Summary

| Section | Verdict | Must-fix |
|---|---|---|
| 1 | PASS | recommended: "didn't make sense either" (nothing to be "either" to); split the 50-word sentence |
| 2 | PASS | recommended: "There was a shallow dip in the wall." reads as if the dip was already there |
| 3 | NOT PASS | L93: "Lily ... holding his hand" and "Mum and Dad" each said twice in two sentences at the grief beat |
| 4 | NOT PASS | L107: "as he understood what he was looking at" (label) plus a flat landing line; the climax fear reads point after point |

All round-7 must-fixes are fixed, and the S1 opening now sits naturally in the benchmark register. The two new must-fixes are both one-paragraph edits that came in with the v9 trims; neither replacement drains the scene.

VERDICT: NOT PASS
