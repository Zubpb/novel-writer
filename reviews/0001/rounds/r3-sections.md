chapter-sha256: 3c4ef484aef32ed85b5cc7c5a3b007eaee874a8c56c1f3485791929c26f37e84

# 0001 section review (round 3), all four sections

Checked: sec1-4.txt match `split_sections.py` output for the current chapter. Judged r3.diff against my round-2 flags. Lines the merge log keeps on purpose ("Knees. Wrists. Chest.", "They had said it would be soon.", "*I'm a DRAGON.*", "He turned his head to tell Lily.", "Mum and Dad would know by now.") are not reopened.

Step 0, lint: 2 hits, both real.
- l.53 (32 words): "Beyond the light ... all of them curved." See S3-P3.
- l.101 (31 words): the closing sentence. See S4-P6.

Chapter-wide counts. These are fixed: "because" is down to 1 (l.5), "heart going" 1, "legs shaking" 1. These are new or still open:
- "holding his hand" 3x (l.17, 27, 85). The third one is new in round 3. See S3-P19.
- "came out of him" plus "squeak" 2x each (l.23 scream, l.49 laugh). Same wording for two different sounds.
- "broken shell" 3x in three paragraphs (l.91, 97, 99).

---

## Section 1 (l.3-27): PASS

Round-2 flags: the Lily tense is fixed ("Lily had been sitting"). The memory now clearly reads as the past, and her line on l.19 no longer reads as her whispering now. My two cosmetic hints (fold the burn explanation into the sentence, join l.11 onto l.9) were not taken. They were optional, and l.11 is kept on purpose, so I'm not reopening them.

Verdicts: 1 ok, 2 ok, 3 ok (kept), 4 ok, 5 ok (kept), 6 ok, 7 ok, 8 ok (fixed), 9 ok, 10 ok, 11 ok (mild flag 2 on "Shouting always cost him...", optional, not blocking), 12 ok, 13 ok.

---

## Section 2 (l.31-45): NOT PASS (two small fixes)

Verdicts:
1. "He pressed his hands..." ok
2. "He snatched his hand back..." **new flag, banned shape.** "They weren't fingernails. They were claws." is "it's not X, it's Y" (CLAUDE.md), and it comes as two stacked short sentences (flag 7). The physical reaction before it (snatching the hand back, feeling the points) is the real fix and is good. Keep it.
   Fix: "He snatched his hand back and held it against his chest. With his other hand he felt the tips, hooked and hard, growing straight out of his fingers. He scraped again anyway, and there was a shallow dip in the wall now."
   What it loses: the word "claws". That's fine, because l.45 says "His claws, or whatever they were", which then becomes the first time he names them, unsure.
3. "He kept at it. When his arms got tired..." **round-2 flag not resolved.** The trailing "heart going" tag is gone (good). But the repeated beat is still there: "waited for the heavy kind of tired ... and it never came" has the same shape as l.23-25 "waiting for the burn ... It didn't come." The merge log doesn't list it as kept. Craft rule 4: no two beats the same.
   Fix options:
   (a) "He kept at it. When his arms got tired he rested them on his knees, and after a minute they were fine again, so he went back to scraping." It keeps the event and drops the wait-for-it shape. It loses his surprise.
   (b) Keep (a), and give the surprise to the body instead: "...and after a minute they were fine again. He flexed his fingers a few times, not quite trusting it, and went back to scraping."
   I prefer (b): it keeps him present, and "not quite trusting it" ties back to l.5 without repeating its shape.
4. "At some point he fell asleep..." Resolved: the "You weren't supposed to..." landing line is gone. The coffin fear coming back is a good, true reaction. One mild flag 7: "and he couldn't breathe. Then he could." "Then he could." is the "couldn't X. Then could" AI shape.
   Fix: "...and for a second the coffin came back and he couldn't breathe, until his hand found the dip he had scraped. He wiped his face on his arm, gagging." This gives a concrete reason the panic eases and loses nothing.
5-8. ok (approved lines unchanged).

---

## Section 3 (l.49-87): NOT PASS (four small fixes)

Round-2 flags resolved: "not X, it's Y" (P2); "all day" time slip and the label/verdict (P17, now a rough question); both "laughed ... because" clauses; "He turned his head" twice; the "still ... still" sentence and its ambiguity (P18 is clean and under 30 words now); the hatching realisation (the shell glance before "*I'm a DRAGON*" does it without spelling it out; good); the second "heart going". Of the three tidy logic conclusions, two are fixed.

Verdicts:
1. "The stone was freezing..." ok, mild: "a cracked, squeaky laugh came out of him" repeats l.23 ("what came out of him was a high, thin squeak"). Hint: "...gulped the cold air, and laughed, and it cracked halfway." Loses nothing.
2. "There was wet rock on every side..." ok. Plain now. His surprise at the cave is gone, but the laugh in P1 carries his reaction, so it isn't flat.
3. "Beyond the light everything was dark..." **lint, 32 words.** Split: "Next to him lay the pieces of whatever he had been shut in. They were all curved, smooth and wet on the inside, dark and crusted on the outside like old stone." This also puts "curved" first, so the shell glance in P10 lands better.
4. "He tried to stand up..." ok
5. "He looked round." ok
6. "There was a tail..." ok, with one remaining note. "He didn't have a tail. Humans didn't have tails." is still the tidy two-step logic. With P17 and P19 changed, it's the only one left, so it no longer makes a pattern. Not blocking. If the merger touches it: "He didn't have a tail. He had never had a tail." is rougher and loses nothing.
7. "There was a small pool..." ok
8. "When he finally looked..." ok
9. "He crept back..." ok (tag cut)
10. "He knew that face..." mild **sense** issue. The old man *told* him stories, so Luke has never seen a dragon's face. "He knew that face" claims more than he could know. Round 2's "He knew what that was" was right. Fix: "He knew what that was. The old man in the next bed had told him a dragon story every night. He looked at the curved pieces of shell, and back at the pool." This keeps the plain plant (background-figure: nothing more, nothing less) and the shell glance.
11. *I'm a DRAGON.* ok (kept)
12. "He turned his head to tell Lily." ok (kept)
13. "He twisted round to look for wings..." ok. The motive (dragon, so wings) is clear enough without "Dragons had wings."
14. "If this was a dream, he could probably fly." ok (good, rough)
15. "Then they folded..." **flag 6, mild.** "He had been in the air." is the old "because" clause turned into its own short closing line, so the narrator is still explaining the laugh. Fix: show that he wants it again, and let the cramp interrupt that:
    "Then they folded and he landed on his belly and slid. He lay on the stone and laughed until he coughed, and went straight back to the rock. He was halfway up it when his stomach cramped hard enough to fold him up, and he curled on his side until it let go, breathing slowly through it." (This merges P16.)
    What it loses: nothing. It gains energy at the one joyful peak, and the cramp now cuts off something he wants, which is stronger.
16. "His stomach cramped..." ok (or merged as above).
17. "It felt exactly like the bad mornings..." ok, mild. His bad mornings were joints and chest (P3), not his stomach, so "exactly like" claims too much. Hint: "It hurt like the bad mornings did." Not blocking.
18. "It hurt, sharp and real..." ok (fixed)
19. "So he had died, with Lily holding his hand." **new flag 4/3.** "Lily holding his hand" is now used three times (l.17, 27, 85). The third use repeats the phrase at the grief beat, which turns it into a placed callback. The kept line "Mum and Dad would know by now" isn't the problem; the added clause is.
    Options:
    (a) "So he had died. Mum and Dad would know by now." (round-2 wording). Lily is already in the chapter twice and in the turn-to-tell-her reflex.
    (b) "So he had died, and Lily had been right there. Mum and Dad would know by now." The same fact without the repeated phrase. It's still a bit placed.
    (c) "So he really had died. Mum and Dad would know by now."
    I prefer (a). P20 (lying still, facing the dark) carries the feeling.
20. "He lay down with his chin..." ok (fixed: split, no "again ... again")

Metronome: one italic line, at the right peak. Fine. Is he there enough? Yes. The tail panic, the drink-before-looking and the jump are all alive.

---

## Section 4 (l.91-101): NOT PASS (two small fixes, one optional)

Round-2 flags resolved: the "He needed food" label; "because he was starving" (he now bites the bone and his teeth skid off, which shows the hunger and keeps it in the section, as the stakes note wanted); "something had killed it" (secret no longer asserted); the soft "listening to the dark" close; the third "legs shaking". Continuity: crawling back to the shell is good.

Verdicts:
1. "He crawled back to the broken shell..." ok
2. "He got up and went towards the nearest of the pale shapes." **round-2 flag only half resolved.** The label is cut, but he still has no reason to go (rule 2, 1b "acts without weighing"). It's also flat: he could barely walk on l.55-61, and here he just "went". Fix: "The shell was licked clean, and apart from the pool the pale shapes were the only things in here. He got up and wobbled towards the nearest one." It keeps the hunger driving him and his weak legs. The "slowly" tag on "the dark thinned, slowly" is mild flag 9 and could go ("the dark thinned until his eyes caught up").
3. "He put a claw on it..." ok (good fix; "It tasted of dust" is plain, not a landing)
4. "He looked along it..." ok
5. "Every scale on him went flat..." ok on the secret; the "curl round the egg" hook is the intended plant. Two clarity nits:
   - "It lay curled round the broken shell": "It" could mean the skull, the spine or "something that big". Also "broken shell" here comes straight after "running round behind the broken shell" in P4. Fix: "The bones lay curled right round where he had hatched, and the ribs went on past where he could see, into the dark." This drops the third "broken shell".
   - Reaction size: "Every scale on him went flat" plus the P6 crouch is just enough. Optional: one clause of body fear in P5 (his breath stopping, his tail wrapping round his legs) if the merger wants the fear bigger. Don't add a thought.
6. "He backed into the patch of light..." **lint, 31 words.** Split: "He backed into the patch of light one step at a time. He crouched there, as small as he could make himself, with his eyes on the dark behind the skull." This is a good concrete ending. It ties the danger to how small and weak he is, and it isn't a poetic kicker. Keep it.

---

## Summary

- S1: PASS.
- S2: NOT PASS. "They weren't fingernails. They were claws." (new, banned not-X-but-Y); the repeated "waited for X, it never came" beat is still there (round-2 flag); "Then he could." (mild).
- S3: NOT PASS. Lint l.53 split; "Lily holding his hand" a third time at the grief line (new callback); "He had been in the air." still explains the laugh as a closing line; "He knew that face" (he only heard stories).
- S4: NOT PASS. Lint l.101 split; still no motive or weakness when he heads to the bones; the "It" in l.99 is ambiguous and "broken shell" appears three times.
All fixes are single-sentence edits. None of them adds italics or takes energy out of a scene.
