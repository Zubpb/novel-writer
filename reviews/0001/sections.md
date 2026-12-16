chapter-sha256: 3e1db60730c752e59d9205f68bc2418d35ec1959c3c151e5c3285ebbafb9016d

chapter-sha256: 3e1db60730c752e59d9205f68bc2418d35ec1959c3c151e5c3285ebbafb9016d

# v16 section review (ROLE = sections)

Read: CLAUDE.md, reviewer-prompt.md, the newest "Learned from the author" entries, merge-log tail, the benchmark, r16.diff, my v15 report, and sec1 to sec4 fresh as one chapter before going section by section.

Lint: 10 hits. Nine are long sentences (31 to 38 words). Each one flows as one movement in the benchmark register; none is an and-chain that loses the reader. "*A coffin. I'm in a coffin!*" is a panic repeat at a real peak. All fine.
Word count: 1,896 (wc -w), under 2,000. No em dashes, no "he'd" in narration, no ", which was" tags.

## My v15 flags
- No must-fix in v15.
- Nit "fold" x3: fixed (L87 now "double him over").
- Nit L71 "a muscle ... that he had never had before": still there. Still optional (see below).
- Nit "his nose touched the water" at L73 and L75: still there. Still optional.
- L69: "in a panic" is now cut as well as the ", which was ridiculous" tag. "*That's not mine!*" right before already carries the panic, so nothing is lost.

## Hunt: narration telling the reader what the action already made
Checked every "because", "of course", "anyway", "so", every summing-up sentence and every sentence after an action.
- L69 "He scrambled away from it, and it came with him, scraping over the stone.": clean. The reader gets the joke alone.
- L5 "because it always did", L7 "because morphine had never done this": his expectation and reasoning, new to the reader. OK.
- L9 to L11 "The doctors had said it would be soon." then "*Am I... dead?*": close call. The narration implies death and the thought names it. But it's his hesitant question arriving at the word, not the narrator explaining, and the benchmark does exactly this. Keep.
- L29 "Of course, this was a dream.": his conclusion, benchmark use, not a wink. OK.
- L43 "Instead, the ache faded. He flexed his arms in the dark, waiting for the catch, and when none came he went back to work.": close call. "when none came" half-repeats "the ache faded", but the flexing is him not trusting his body, which is real behaviour. Keep. (If anyone wants it tighter: "He flexed his arms in the dark, waiting for the catch, then went back to work." Loses nothing.)
- L93 "So he really had died.": the bite shows it isn't a dream; he takes the step to death. That's the turn, not a restatement. OK.
- L95 "so he wouldn't have to hear it": gives a motive the action alone doesn't (it could read as hiding from the light) and shows shame without naming it. OK.
- L107 "Every scale on him went flat. He had been kicking and squeaking and laughing in here for hours.": judged on its own. It's a concrete fact, and the reader makes the jump (the bones are dead, so the fear is of whatever killed this or anything like it, and he's been loud). It doesn't name the danger, doesn't restate the skeleton, and isn't a quip. The flat scales plus backing away and crouching keep the fear big enough. PASS.
Nothing else in the chapter tells the reader a joke, irony or feeling the action already made.

## Section 1: PASS
- "Nothing hurt." ok
- "Luke lay very still and waited for that to change, because it always did." ok
- "For as long as he could remember, the pain had woken up before he did." ok
- "It lived in his knees ... he checked on it." ok
- "Knees, wrists, chest." ok (his routine)
- "This morning, there was nothing there." ok
- "His joints moved without grinding ... it actually scared him." ok
- "His first sleepy guess was that the nurses had doubled the morphine." ok
- "That made no sense, though, because morphine ... let him sleep." ok
- "That left one other explanation, and he didn't like it." ok
- "The doctors had said it would be soon." ok
- "*Am I... dead?*" ok (close call, above)
- "He opened his eyes." ok
- "The green glow of the heart monitor was gone ..." ok
- "The darkness was so complete that he blinked three times ..." ok
- "He tried to sit up and banged his head." ok
- "More confused than scared, he pushed out ..." ok
- "He listened for the monitor, but all he could hear was his own breathing ..." ok
- "The last time he had heard the monitor, it had been slowing down." ok (triggered by listening)
- "The old man in the next bed ... so tightly it almost hurt." ok
- "You're okay, Lucky," ok
- "*A coffin. I'm in a coffin!*" ok
- "He went cold all over." ok
- "They thought he was dead." ok
- "They had put him in a box ... going to run out." ok
- "He kicked and shoved ... it shocked him quiet for a moment." ok
- "Then he screamed again anyway ... bracing himself for the burn." ok
- "Shouting always cost him a hot ache ..." ok
- "It never came." ok
- "He breathed in, and his lungs filled ..." ok
- "He breathed out and did it again ... after all." ok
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
- "Well, it was a dream, and dreams were allowed to be weird." ok
- "Whatever these things were, they worked better than fingernails ..." ok
- "It was slow work." ok
- "When his arms grew tired ... for days." ok
- "Instead, the ache faded." ok
- "He flexed his arms in the dark ... went back to work." ok (close call, above)
- "At some point he fell asleep ... the dip he had scraped." ok
- "Gagging, he wiped his face on his arm." ok
- "His stomach growled so loudly ..." ok
- "*Since when do I get hungry?*" ok (approved)
- "The hunger sat right under his ribs ... grinning in the dark." ok
- "He scraped faster." ok
- "Finally, his claws broke through." ok
- "Cold air touched the tips." ok
- "He shoved, and a piece of the wall came away ..." ok
- "He kept shoving and kicking ... onto hard stone." ok

## Section 3: PASS
- "The stone was freezing, and he was wet all over." ok
- "Luke lay there shaking ... until the cold made him stop." ok
- "It was some kind of cave." ok
- "Damp rock rose on every side ..." ok
- "It fell on the floor a short crawl away ..." ok
- "Beyond the light, everything was dark." ok
- "Back where he had come out ... all of them were curved." ok
- "He tried to stand up and fell forward ... slapped the stone." ok
- "Luke looked round." ok
- "There was a tail. A long, thin, pale tail, and it was coming out of him." ok
- "*That's not mine!*" ok
- "He scrambled away from it, and it came with him, scraping over the stone." ok (rejected line fixed)
- "He tried to make it lie still ... all the way up his spine." ok
- "At the edge of the light was a small pool." ok
- "He crawled over to it on four legs ... the stupid tail ..." ok
- "He meant to have a look first ... shivering again." ok
- "When he finally did look ... he sat down." ok
- "He crept back." ok
- "It was all neck and eyes ..." ok
- "When he opened his mouth, it opened its mouth." ok
- "He leaned closer and closer until his nose touched the water ..." ok (nit: repeats "his nose touched the water" from two sentences earlier)
- "He had pictured that face a hundred times ..." ok
- "Luke looked at the curved pieces of shell, then back at the pool ..." ok
- "*I'm a DRAGON!*" ok (loud peak)
- "He turned his head to tell Lily ... mouth still open." ok
- "Then he remembered it was a dream ... fell over." ok
- "There they were, two little wings ..." ok
- "He tried to open them and found a muscle ... never had before." ok (optional nit)
- "The wings shivered, barely lifted, and dropped." ok
- "If this was a dream, then he could probably fly." ok
- "A rock about as high as a kitchen chair ..." ok
- "He jumped before he could think better of it ..." ok
- "Then they folded, and he landed on his belly ..." ok
- "He lay there and laughed until he coughed." ok
- "That was when his stomach cramped, hard enough to double him over." ok
- "He curled up on his side ... he didn't get up." ok
- "It had hurt the way the bad mornings used to hurt." ok
- "You didn't get cramps in dreams... did you?" ok
- "He pulled his tail round ... hard." ok
- "It hurt, a sharp sting ..." ok
- "He yelped and let go ... the cave stayed where it was." ok
- "So he really had died." ok
- "Lily must still have been holding his hand ..." ok
- "He thought about them getting that phone call ..." ok
- "He rolled over with his chin on his sore tail ..." ok
- "A thin, squeaky whine ... didn't move." ok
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
- "It was a spine as thick as a tree trunk ..." ok
- "At the near end ... bigger than he was." ok
- "Every scale on him went flat." ok
- "He had been kicking and squeaking and laughing in here for hours." ok (see hunt)
- "He backed into the patch of light one step at a time." ok
- "Then he crouched there ... behind the skull." ok (ends on action)

## Flatness check
The v16 cuts ("in a panic", the L107 reasoning) left no dead spot. The panic is carried by "*That's not mine!*" and the scramble. The ending keeps a real, sized fear through the flat scales, the noise he made, and the crouch. I propose no cuts.

## Optional nits (no new round needed)
- L75 repeat: "He leaned closer and closer until he was nearly touching it and the face broke apart into ripples." Nothing lost.
- L71: "found a new muscle across his shoulders." Loses a little surprise; author's call.
- L43: "waiting for the catch, then went back to work." Nothing lost.

## Must-fix
None.

VERDICT: PASS
