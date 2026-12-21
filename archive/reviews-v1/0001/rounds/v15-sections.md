chapter-sha256: b3f898f3b39b602f61446835bbff7430bf4d3a1c9657e364f8d893f357e5e914

# v15 section review (ROLE = sections)

What I read: CLAUDE.md, reviewer-prompt.md, shadow-slave-ch2.md, the author-voice "Learned from the author" list (newest entry: spelling out what the reader already gets), the merge log through round 13, r15.diff, my v14 report, and sec1 to sec4, read fresh as one chapter before going section by section.

Lint: 10 hits. Nine are long sentences of 31 to 38 words. Each one flows as a single movement in the benchmark register and none is an and-chain that loses the reader, so they're fine. "*A coffin. I'm in a coffin!*" is a loud panic repeat at a real peak, so it stays.
Word count: 1,910 (`wc -w`), under 2,000. There are no em dashes, no "he'd" in the narration, and no ", which" tags anywhere (grep). "Of course" appears once (L29), and it's his own conclusion, as in the benchmark.

## My v14 flags
I had no must-fix in v14. The round-13 changes, checked:
- L25: "that sounded nothing like a person" is cut. I had passed it as his perception, but on a fresh read the cut is right: "high, thin squeak, and it shocked him quiet" lets the reader do the work. Nothing is lost.
- L69: "wherever he went" is cut, and "it came with him, scraping over the stone" is enough. The rejected line is fully gone.
- L77: "on its own" is cut. The tail's will of its own is already set up at L69 ("the tip curled up on its own"), so nothing is lost.
- L95: "He rolled over" fixes the position error after "didn't get up".
- L107: "Whatever this had been, it had lived right next to his egg, and if there had been one, there could be more." This is his reasoning about danger, not a restatement of the skeleton, and the reaction is still big enough with the flat scales, the backing away and the crouch. OK.
- L71 nit from v14 ("that he had never had before"): still there. It stays optional, see below.

## Hunt for the new failure (narration telling the reader what the action already made)
I checked every "because", "of course", "anyway", "so he", every sentence that sums up, and every sentence that follows an action. Results:
- L5 "because it always did" and L7 "because morphine had never done this": this is his expectation and reasoning, which the reader doesn't have yet. OK.
- L29 "Of course, this was a dream.": his conclusion after the breathing works. Benchmark use, not a wink at the reader. OK.
- L25 "anyway" and L103 "bit it anyway": the first is panic overriding the shock, the second is hunger overriding the fact that it's bone. Both carry his state, and neither explains a joke. OK.
- L95 "so he wouldn't have to hear it": a close call. It gives the motive for pushing his face into his tail, which isn't obvious from the action alone (it could look like hiding from the light), and it shows he's ashamed of the sound without naming the shame. OK.
- L43 "He flexed his arms in the dark, waiting for the catch, and when none came he went back to work.": a close call. "when none came" partly repeats "Instead, the ache faded." But the flexing is him not trusting it, and that is a real behaviour. Keep it.
- L93 "So he really had died.": this is a step the reader hasn't been handed. The bite proves the cave is real, and he takes it one step further, to death. It's the turn. OK.
Nothing in the chapter tells the reader a joke, irony or feeling that the action already made.

## Section 1: PASS
- "Nothing hurt." ok
- "Luke lay very still and waited for that to change, because it always did." ok
- "For as long as he could remember, the pain had woken up before he did." ok
- "It lived in his knees ... he checked on it." ok
- "Knees, wrists, chest." ok (his routine, not a stacked fragment)
- "This morning, there was nothing there." ok
- "His joints moved without grinding ... it actually scared him." ok (plain feeling word, benchmark)
- "His first sleepy guess was that the nurses had doubled the morphine." ok
- "That made no sense, though, because morphine ... let him sleep." ok (reasoning on the page)
- "That left one other explanation, and he didn't like it." ok (benchmark understatement; the reader needs the next line to know what the explanation is)
- "The doctors had said it would be soon." ok
- "*Am I... dead?*" ok
- "He opened his eyes." ok
- "The green glow of the heart monitor was gone ..." ok
- "The darkness was so complete that he blinked three times ..." ok
- "He tried to sit up and banged his head." ok
- "More confused than scared, he pushed out ..." ok (the benchmark's "more bewildered than panicked" move)
- "He listened for the monitor, but all he could hear was his own breathing ..." ok
- "The last time he had heard the monitor, it had been slowing down." ok (triggered by listening for it)
- "The old man in the next bed had his radio on low ... so tightly it almost hurt." ok
- "You're okay, Lucky," ok (on its own line)
- "*A coffin. I'm in a coffin!*" ok (loud peak)
- "He went cold all over." ok
- "They thought he was dead." ok (his panicked inference)
- "They had put him in a box ... soon it was going to run out." ok
- "He kicked and shoved at the walls ... What came out was a high, thin squeak, and it shocked him quiet for a moment." ok (better after the cut)
- "Then he screamed again anyway ... bracing himself for the burn." ok
- "Shouting always cost him a hot ache ..." ok
- "It never came." ok
- "He breathed in, and his lungs filled all the way to the bottom without catching." ok
- "He breathed out and did it again ... didn't seem to be running out after all." ok (answers the coffin fear)
- "Then he had it." ok
- "Of course, this was a dream." ok
- "He was still lying in that bed ... at the end." ok
- "He grabbed onto that and held on until his heart calmed down." ok

## Section 2: PASS
- "He pressed his hands against the wall in front of him, and froze." ok
- "His fingertips felt wrong ..." ok
- "When he dragged them down ..." ok
- "He snatched his hand back ..." ok
- "They were hooked ..." ok
- "*What the hell...?*" ok
- "Well, it was a dream, and dreams were allowed to be weird." ok (his reasoning)
- "Whatever these things were, they worked better than fingernails ..." ok
- "It was slow work." ok
- "When his arms grew tired ... pin him to the bed for days." ok
- "Instead, the ache faded." ok
- "He flexed his arms in the dark, waiting for the catch, and when none came he went back to work." ok (close call, see the hunt above)
- "At some point he fell asleep without meaning to ... the dip he had scraped." ok
- "Gagging, he wiped his face on his arm." ok
- "His stomach growled so loudly that the sound echoed around him." ok
- "*Since when do I get hungry?*" ok (approved line)
- "The hunger sat right under his ribs, hollow and gnawing, and he was grinning in the dark." ok (the reader works out why he grins)
- "He scraped faster." ok
- "Finally, his claws broke through." ok
- "Cold air touched the tips." ok
- "He shoved, and a piece of the wall came away ..." ok
- "He kept shoving and kicking ... onto hard stone." ok

## Section 3: PASS
- "The stone was freezing, and he was wet all over." ok
- "Luke lay there shaking ... a cracked little squeak, until the cold made him stop." ok
- "It was some kind of cave." ok
- "Damp rock rose on every side ..." ok
- "It fell on the floor a short crawl away ..." ok
- "Beyond the light, everything was dark." ok
- "Back where he had come out lay the pieces ... all of them were curved." ok (shows the egg without naming it)
- "He tried to stand up and fell forward onto his hands ... slapped the stone." ok
- "Luke looked round." ok
- "There was a tail. A long, thin, pale tail, and it was coming out of him." ok
- "*That's not mine!*" ok (loud blurt)
- "He scrambled away from it in a panic, and it came with him, scraping over the stone." ok. The rejected line is fully fixed: no tag, and the reader gets the joke alone.
- "He tried to make it lie still ... and he felt it flick, all the way up his spine." ok
- "At the edge of the light was a small pool." ok
- "He crawled over to it on four legs ... the stupid tail swinging him sideways ..." ok ("stupid" is his attitude, benchmark)
- "He meant to have a look first, but the moment his nose touched the water he was drinking ..." ok
- "When he finally did look ... he sat down." ok
- "He crept back." ok
- "It was all neck and eyes ..." ok
- "When he opened his mouth, it opened its mouth." ok
- "He leaned closer and closer until his nose touched the water ..." ok (nit: "his nose touched the water" appears three sentences after the same phrase at L73)
- "He had pictured that face a hundred times ... told his stories." ok (triggered by the face; keeps T12)
- "Luke looked at the curved pieces of shell, then back at the pool, and his tail started thrashing and slapped the water." ok
- "*I'm a DRAGON!*" ok
- "He turned his head to tell Lily ... with his mouth still open." ok (concrete, grief not named)
- "Then he remembered it was a dream ... fell over." ok
- "There they were, two little wings folded flat ..." ok
- "He tried to open them and found a muscle across his shoulders that he had never had before." ok (optional nit, below)
- "The wings shivered, barely lifted, and dropped." ok
- "If this was a dream, then he could probably fly." ok (his logic)
- "A rock about as high as a kitchen chair ..." ok
- "He jumped before he could think better of it ..." ok
- "Then they folded, and he landed on his belly and slid across the stone." ok
- "He lay there and laughed until he coughed." ok
- "That was when his stomach cramped, hard enough to fold him in half." ok (nit: "fold" repeat, below)
- "He curled up on his side ... he didn't get up." ok
- "It had hurt the way the bad mornings used to hurt." ok
- "You didn't get cramps in dreams... did you?" ok
- "He pulled his tail round ... bit down on it, hard." ok
- "It hurt, a sharp sting right up to the base of his tail." ok
- "He yelped and let go ... the cave stayed where it was." ok (shows the result without stating it)
- "So he really had died." ok (the turn)
- "Lily must still have been holding his hand ... would know by now." ok
- "He thought about them getting that phone call, and his throat closed up." ok
- "He rolled over with his chin on his sore tail ..." ok
- "A thin, squeaky whine kept leaking out of him ... didn't move." ok
- "He only made himself get up when ..." ok

## Section 4: PASS
- "He crawled back to the broken shell." ok
- "One piece still had some of the sticky stuff ... long after the taste was gone." ok
- "When he finally lifted his head ... something pale." ok
- "He got up and wobbled towards it." ok
- "Out there everything went dim ..." ok
- "He put a claw on it ... and it was bone." ok
- "He sniffed it and then bit it anyway ..." ok
- "As his eyes caught up with the dark, he looked along it." ok
- "It was a spine as thick as a tree trunk ..." ok (scale given in his own measures)
- "At the near end ... eye sockets bigger than he was." ok
- "Every scale on him went flat." ok
- "Whatever this had been, it had lived right next to his egg, and if there had been one, there could be more." ok
- "He backed into the patch of light one step at a time." ok
- "Then he crouched there ... stared at the darkness behind the skull." ok (ends on action, not a landing line)

## Flatness check
None of the round-13 cuts left a dead spot. The squeak, the tail and the pool still carry his reaction through what he does. The ending lost "couldn't even walk in a straight line", but the flat scales, the reasoning, backing away step by step and crouching small still size the fear. I propose no cuts.

## Optional nits (no new round needed)
- "fold" three times in a row: L81 "folded flat", L85 "Then they folded", L87 "hard enough to fold him in half". Replacement for L87: "That was when his stomach cramped, hard enough to double him over." Nothing is lost.
- L71 "found a muscle across his shoulders that he had never had before": slightly spells out the obvious. Option: "found a new muscle across his shoulders." It loses a little of his surprise, so this is the author's call.
- "his nose touched the water" at L73 and L75: change the second to "until he was nearly touching it and the face broke apart into ripples."

## Must-fix
None.

VERDICT: PASS
