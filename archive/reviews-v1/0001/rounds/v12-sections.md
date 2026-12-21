chapter-sha256: 20433e9151bac37b5891d3765cb01877c8dd6921b9835101f21a746f287e7baf

# v12 section review (ROLE = sections)

Read: CLAUDE.md, shadow-slave-ch2.md, author-voice SKILL.md "Learned from the author" (newest: spelled-out implication), voice-examples section 2, merge-log, r12.diff, sec1-sec4. Lint run: 16 hits (long sentences, two "like" comparisons, coffin repeat, "in the books" once). All judged fine in the benchmark register except L99 (43 words) and L77 ("in the books" sits in a sentence flagged below). Word count 1,979. No em dashes, no "he'd", no ", which was" left. The two remaining "because" clauses (L5, L7) are his reasoning, not explained jokes. "Of course, this was a dream" (L29) is his own conclusion in the benchmark style, not a wink at the reader.

## Section 1: PASS

- "Nothing hurt." ok
- "Luke lay very still ... because it always did." ok (his expectation, not an explanation)
- "For as long as he could remember, the pain had woken up before he did." ok
- "It lived in his knees ... like it owned them, so every morning ... he checked on it." ok
- "Knees, wrists, chest." ok (kept on purpose)
- "This morning, there was nothing there." ok
- "His joints moved without grinding ... it actually scared him." ok
- "Even on the best days something had always hurt, so his first sleepy guess was ... morphine." SHOULD-FIX (restatement): this is the third time in six sentences we're told the pain was always there ("because it always did", "For as long as he could remember"). Replace with: "His first sleepy guess was that the nurses had doubled the morphine." Loses nothing; the morphine reasoning that follows still carries his state.
- "That made no sense, though, because morphine had never done this for him ..." ok (real reasoning)
- "That left one other explanation, and he didn't like it." ok (attitude, like the benchmark's "things were really bad")
- "The doctors had said it would be soon." ok
- "*Am I... dead?*" ok
- "He opened his eyes." ok
- "The green glow of the heart monitor was gone ..." ok
- "The darkness was so complete that he blinked three times ..." ok
- "He tried to sit up and banged his head." ok
- "More confused than scared, he pushed out ..." ok
- "He listened for the monitor, but all he could hear was his own breathing ..." ok
- "The last time he had heard the monitor, it had been slowing down." ok (triggered by listening for it)
- "The old man in the next bed had his radio on low, like every night, and Lily ... so tightly it almost hurt." ok
- "You're okay, Lucky," ok
- "*A coffin. I'm in a coffin!*" ok (kept, benchmark-style loud repeat)
- "He went cold all over." ok
- "They thought he was dead." ok (his conclusion; the reader doesn't have it yet)
- "They had put him in a box ... soon it was going to run out." ok
- "He kicked and shoved ... it shocked him quiet for a moment." ok
- "Then he screamed again anyway ... bracing himself for the burn." ok
- "Shouting always cost him a hot ache ..." ok (needed setup for the burn)
- "It never came." ok
- "He breathed in, and his lungs filled ..." ok
- "He breathed out and did it again ... didn't seem to be running out after all." ok
- "Then he had it." ok
- "Of course, this was a dream." ok (his reasoning)
- "He was still lying in that bed ... at the end." ok
- "He grabbed onto that and held on until his heart calmed down." ok (the v12 cut works; no gap)

## Section 2: PASS

- "He pressed his hands against the wall in front of him, and froze." ok (nit: "hands" here, "his hand" in the next paragraph. Optional: "He pressed a hand against the wall")
- "His fingertips felt wrong, hard and narrow and ending in sharp points." ok
- "When he dragged them down ... little flakes pattered onto his knees." ok
- "He snatched his hand back ... feeling the points with his other hand in the dark." ok
- "They were hooked, and they grew out of the ends of his fingers ..." ok
- "*What the hell...?*" ok
- "Well, it was a dream, and dreams were allowed to be weird." ok (his attitude)
- "Whatever these things were, they worked better than fingernails, so he gritted his teeth ..." ok
- "It was slow work." ok
- "When his arms grew tired ... braced for the heavy kind of exhaustion ..." ok
- "Instead, the ache faded." ok
- "He flexed his arms in the dark, waiting for the catch, and when none came he went back to work." ok
- "At some point he fell asleep ... until his claws found the dip he had scraped." ok
- "Gagging, he wiped his face on his arm." ok
- "His stomach growled so loudly that the sound echoed around him." ok
- "*Since when do I get hungry?*" ok (approved)
- "The hunger sat right under his ribs ... grinning in the dark like an idiot." ok. This is how it should be done: the grin is never explained, and the reader works out why.
- "He scraped faster." ok (approved)
- "Finally, his claws broke through." ok
- "Cold air touched the tips." ok
- "He shoved, and a piece of the wall came away ..." ok
- "He kept shoving and kicking until the whole thing split ..." ok

## Section 3: NOT PASS

- "The stone was freezing, and he was wet all over." ok
- "Luke lay there shaking ... and laughed, a cracked little squeak ..." ok
- "It was some kind of cave." ok
- "Damp rock rose ... a single beam of daylight." ok
- "It fell on the floor a short crawl away, so he dragged himself into it ..." ok
- "Beyond the light, everything was dark." ok
- "Back where he had come out lay the pieces ... and all of them were curved." ok (a clue, not a conclusion)
- "He tried to stand up and fell forward onto his hands, and when he tried again, the same thing happened." ok
- "He couldn't stay up on two legs, and every time he fell, something behind him swung out and slapped the stone." SHOULD-FIX (restatement): "He couldn't stay up on two legs" repeats what the previous sentence just showed. Replace both with: "He tried to stand up and fell forward onto his hands. He tried again and fell again, and both times something behind him swung out and slapped the stone." Keeps the slap and the rhythm.
- "Luke looked round." ok
- "There was a tail. A long, thin, pale tail, and it was coming out of him." ok
- "*That's not mine!*" ok
- "He scrambled backwards in a panic to get away from it, and it came with him, scraping over the stone wherever he went." ok (the v12 fix lands; the reader gets the joke alone)
- "He tried to make it lie still ... and he felt it flick, all the way up his spine." ok
- "At the edge of the light was a small pool." ok
- "He crawled over to it on four legs ... with the stupid tail swinging him sideways ..." ok
- "He meant to have a look first, but the moment his nose touched the water he was drinking ..." ok
- "When he finally did look, a face looked back up at him, and he jerked away so hard that he sat down." ok
- "He crept back." ok
- "It was all neck and eyes, with tiny white teeth and scales ..." ok
- "When he opened his mouth, it opened its mouth." ok
- "He leaned closer and closer until ... the face broke apart into ripples." ok
- "He had seen that face a thousand times, in the books he had read his whole life and in the stories the old man in the next bed told him every night." MUST-FIX (new v12 line, sense and tense). You can't *see* a face in stories someone tells you out loud, and "told him" slips tense (it should be "had told"). Replace with: "He had seen that face on the covers of half the books he owned, and the old man in the next bed had told him about one every night." Keeps both sources and the T12 seed. Bookkeeping: plot/threads-open.md T12 quotes the old wording, so update the quote there.
- "Luke looked at the curved pieces of shell, then back at the pool, and his tail started thrashing ..." ok (the tail reacts before he does, which is good)
- "*I'm a DRAGON!*" ok (the peak)
- "He turned his head to tell Lily ... stared into it with his mouth still open." ok
- "Then he remembered it was a dream, and he twisted round to look for wings so fast that he fell over." ok
- "There they were, two little wings ..." ok
- "He tried to open them and found a muscle across his shoulders ..." ok
- "The wings shivered, barely lifted, and dropped." ok
- "If this was a dream, then he could probably fly." ok (his reasoning)
- "A rock about as high as a kitchen chair ... three tries to scramble on top of it." ok
- "He jumped before he could think better of it ... held him." ok
- "Then they folded, and he landed on his belly and slid across the stone." ok
- "He lay there and laughed until he coughed." ok
- "That was when his stomach cramped, hard enough to fold him in half." ok
- "He curled up on his side and breathed slowly through it, and when it let go, he wasn't laughing any more." SHOULD-FIX (spelled-out mood): the cramp has already stopped the laugh, and the next line ("the bad mornings") carries the change. Replace with: "He curled up on his side and breathed slowly through it until it let go." (This is the same move as the "the laugh was gone" closer cut in round 1.)
- "It had hurt the way the bad mornings used to hurt." ok
- "You didn't get cramps in dreams... did you?" ok
- "He pulled his tail round in front of his face and bit down on it, hard." ok (after the cut, the reader supplies "to wake up" on their own, which is right)
- "It hurt, sharp and real, right up to the base of his tail." MUST-FIX (names the conclusion). "Real" is the verdict that the next sentence ("the cave stayed exactly where it was") and "So he really had died" already deliver, so the answer gets told three times in a row. This is the newest rejection's family. Replace with: "It hurt, a sharp sting right up to the base of his tail."
- "He yelped and let go, then bit down again, harder ... and the cave stayed exactly where it was." ok (shows the answer)
- "So he really had died." ok (the turn: dream to death isn't something the action says alone)
- "Lily had still been holding his hand when the monitor stopped, and Mum and Dad would know by now." ok
- "He thought about them getting that phone call, and his throat closed up." ok
- "He lay down with his chin on his sore tail, facing away from the light." ok
- "A thin, squeaky whine kept leaking out of him, and he pushed his face into his tail ..., and for a long time he didn't move." SHOULD-FIX (43 words, lint). Split: "A thin, squeaky whine kept leaking out of him. He pushed his face into his tail so he wouldn't have to hear it, and for a long time he didn't move."
- "He only made himself get up when the cold crept back into him and his stomach cramped again." ok

## Section 4: NOT PASS

- "He crawled back to the broken shell." ok
- "One piece still had some of the sticky stuff on the inside, the same goo he had gagged on in the dark, and this time he licked it clean without gagging, then kept licking the bare shell long after the taste was gone." MUST-FIX (spelled-out contrast plus callback). "The same goo he had gagged on" sets it up, and then "this time ... without gagging" hands the reader the point. Let the reader make the connection: "One piece still had some of the goo he had gagged on in the dark, and he licked it clean, then kept licking the bare shell long after the taste was gone." Keeps the callback image and the hunger; drops only the underlining. Also saves 6 words.
- "When he finally lifted his head and looked round for anything else to eat ... something pale." ok
- "He got up and wobbled towards it." ok
- "Out there everything went dim, and with his eyes still used to the sun, he had to feel his way the last few steps." ok (old nit: "sun" vs "light")
- "He put a claw on it, and it was dry and ridged and cold, and it was bone." ok
- "He sniffed it and then bit it anyway, but his teeth skidded right off ..." ok (it reads fine without "Desperate")
- "As his eyes caught up with the dark, he looked along it." ok
- "It was a spine as thick as a tree trunk ... ribs rising off it taller than a door." ok
- "At the near end, turned towards him, was a skull with eye sockets bigger than he was." ok
- "Every scale on him went flat." ok (shows the fear, good)
- "Something that big had lived in here, right next to his egg, and if there had been one, there could be more, and he couldn't even walk in a straight line yet." ok (his reasoning on the page, benchmark register; it adds the stakes and doesn't name a feeling)
- "He backed into the patch of light one step at a time." ok
- "Then he crouched there, making himself as small as he could, and stared at the darkness behind the skull." ok

## Flatness check (the other side)
None of the fixes above takes away an action or a reaction. Each one removes words that tell the reader what the scene already showed. The v12 cuts left no flat stretches: L29, L69, L89 and L103 all still read in the flowing register.

## Must-fix
1. L77 "He had seen that face a thousand times, in the books ... and in the stories the old man ... told him every night." -> "He had seen that face on the covers of half the books he owned, and the old man in the next bed had told him about one every night." (and update the T12 quote in plot/threads-open.md)
2. L91 "It hurt, sharp and real, right up to the base of his tail." -> "It hurt, a sharp sting right up to the base of his tail."
3. L99/S4 "the same goo he had gagged on in the dark, and this time he licked it clean without gagging" -> "some of the goo he had gagged on in the dark, and he licked it clean"

Should-fix: L7 "Even on the best days ... so" cut; S3 "He couldn't stay up on two legs" restatement; "he wasn't laughing any more" cut; split the 43-word whine sentence.

VERDICT: NOT PASS
