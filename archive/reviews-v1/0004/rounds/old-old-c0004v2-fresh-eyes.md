chapter-sha256: 63617e0c53c375ca5e98fd614116798e472574427d71f32b7a7224efe1d5628b

# Fresh-eyes review: 0004 "Leftovers", version c0004v2

## My round 1 flags

1. Sheet skill line format: FIXED (`Skills:` / `Climbing Lv. 1`; lint shows no format error).
2. *What was in that heart?!* and the four-in-a-row thought run: FIXED (folded into the narration as "What the hell had been in that heart?"; the thoughts are now spread out, five in all).
3. 47-word footprint sentence: FIXED.
4. Cloud "sank to meet him": FIXED ("By midday Luke had climbed down into the cloud").
5. "first flat ground": FIXED.
6. "showed up lying": FIXED.
7. "back... back": FIXED ("another step backwards").
8. Leg bone out of nowhere: FIXED (it is planted by the ribs at l.13, then found under his feet at l.31).
9. "goat" twice: FIXED.
10, 11 (optional): the ending is now *Where's my name?!*, which is better than any option I offered; the bird grudge moved into the narration, which works.

## Step 0: lint

`tools/lint_chapter.py`: 11 long-sentence hits (31-37 words) and nothing else. None of them read as an "and... and" chain. They flow like the benchmark's long sentences, so I'm not flagging them. No em dashes and no "he'd". 1,677 story words.

## Step 1: paragraph verdicts

1. "By midday Luke had climbed down into the cloud..." ok. It opens on a problem only the cloud causes, and it's short.
2. "Then the grey thinned..." ok. His reasoning about healing is grounded in the egg, and the bird grudge rides in "that stupid bird".
3. "A raw, coppery smell..." ok. The flies-on-the-eye reasoning is good.
4. *That's a goat?!* ok. A peak blurt that's true to what he sees.
5. "Still, it was dead..." ok (nit: "limped along the goat", see below).
6. "The ribs stood up bare..." ok. The fear comes first, then the need wins (nit: "ready to bolt" repeated).
7. "Getting at it meant climbing inside..." ok, alive.
8. "Inside, the flies came off..." ok (nit: "held his breath" twice in a row).
9. *Why is this good?!* ok. Aimed at the thing itself, and nothing in the paragraph before says it for him.
10. "He took a second mouthful anyway..." ok. The reasoning about the last meal drives the overeating, and the warmth is felt.
11. "The gap between the ribs..." ok. The stomach scraping on the bone is a fun beat that nobody points at.
12. 【EXP +150】 ok.
13. "Then it was gone..." ok. The best reasoning in the chapter (gamer knowledge used as evidence, then "pretty sure"), and the closing question is rough.
14. "Still watching the air..." ok.
15. "He looked down, and it was that leg bone..." ok. "his whole snout fitted" does the work without explaining.
16. *Oh, shit.* ok.
17. "Inside the split, the last smears of marrow..." ok. "all the warmth from the goat went out of him" is paid off at l.45.
18. "He was too scared to move." ok. The fear is the right size for the stakes and reasoned out like a scared person would.
19. *Please don't come back yet.* ok. Raw, not composed.
20. "He tried to run..." ok. The cough beat is one action with no comment.
21. "He lay there with his chest heaving..." ok. "bugged him" carries his grudge.
22. "Then he checked himself over..." ok.
23. The sheet: format ok.
24. "He jerked back and banged his head on a root..." ok. The dizzy theory dies on the page, and he gets as far as the first line only.
25. *Where's my name?!* ok. The ending is concrete and in the present.

## Step 1a: the metronome

No run of event, thought, event, thought. The five thoughts are spread out (l.9, 19, 33, 39, 67), and the stretch from l.21 to l.31 has none. Three of them use the "?!" shape (goat, good, name). That's within the benchmark's range, but the series checker may want to watch it across chapters.

## Step 1b: is he there enough?

Yes. His attitude is in almost every paragraph ("stupid hide", "really did not want to", "drooling anyway", "bugged him", "itching like mad"). Every big moment gets a reaction from him. Nothing reads as textbook.

## Step 2: line check (nits only; none is must-fix)

A. **l.7 and l.13: "ready to bolt" twice, three sentences apart.** A careful reader hears the echo.
At l.13, replace "He dropped flat and stared up the slope and along the trees, ready to bolt, until his stomach cramped..." with "He dropped flat and stared up the slope and along the trees for whatever had done it, until his stomach cramped..."
Nothing is lost: the fear stays, and the new phrase names what he is looking for.

B. **l.15 and l.17: "held his breath" in back-to-back paragraphs.** It is the same held breath going on, but it reads like a second one.
At l.17, replace "He held his breath until his chest burned, then gulped air through his mouth..." with "He kept it held until his chest burned, then gulped air through his mouth..."

C. **l.11: "So he limped along the goat looking for anywhere softer".** "Along the goat" is a bit odd.
Replace with "So he limped down the length of the goat looking for anywhere softer".

D. **l.65: "in case the rest was slow".** "The rest" could mean the rest of the sheet, which he hasn't read.
Replace with "He looked again in case his name was just slow to come up, but the dashes were still there."

VERDICT: PASS
