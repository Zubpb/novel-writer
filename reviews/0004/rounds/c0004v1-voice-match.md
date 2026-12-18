chapter-sha256: 2980a1187855ca96105b0a25e38d7a3b8a5032f90fccfa81c44437b70a349c5c

# Voice match, 0004 (c0004v1)

Read: `voice-match.md`, `bible/reference/shadow-slave-ch2.md` (full), `ss-rulebook.md` (full), "Learned from the author", `bible/voice-examples.md`, the outline, mc.md CURRENT STATE, `reviews/0004/merge-log.md` (rulebook: never undo a recorded fix).

Paragraph check (`tools/paragraph_check.py`): 87 paragraphs, median 19, 75% at 25 words or fewer, max 32. **ok.**

Context: `git show 231ec3c` changed about 20 lines of 0004 (sentence splits, connectors dropped, two lines reworded) that the merge log does not record. Most are harmless. Three of them bring back the benchmark's worst failure (point after point: a reasoning link cut into two flat statements) or replace a line the merge log kept on purpose. Those are the must-fixes.

## Paragraph verdicts (by source line)

- 3 ok (reasoning with attitude: "worse than the dark, because...")
- 5 ok. 7 ok (torn toe felt in the action). 9 ok (travel kept to one line).
- 11 FLAG (should-fix): point after point. Two flat facts where the source line was one flowing sentence. See S1.
- 13 ok (author's fix; the need and the pain in one action).
- 15 ok (his grudge with a charged word, "probably" makes it his read, rule 16).
- 17 ok. 19 ok (smell tied to the blood in his own mouth, rule 14).
- 21 ok. 23 ok (reveal in the order he notices, rule 3). 25 ok (one-step reasoning, then the action).
- 27 FLAG (should-fix): camera size list with no sign of him (rule 3). See S2.
- 29 ok (peak blurt, aimed and true). 31 ok ("Still," turns against the blurt, rule 11; Shadow Slave "Still, he was really thirsty.").
- 33 ok (one skid, clear physical picture). 35 ok (failure, then result; "stupid hide" charged word, rule 10/16).
- 37 ok. 39 ok. 41 ok (his plain read of how bad things are, rule 8). 43 ok (fear before need). 45 ok (need, he does the looking).
- 47 ok. 49 ok ("drooling anyway" turns against the stink in the same sentence). 51 ok ("really did not want to", plain feeling). 53 ok (reasoning with "though").
- 55-61 ok. 63-69 ok (order decided in merge log rounds 2 and paragraph round 1; not re-raised).
- 71 ok. 73-75 ok (weighed, then the action, rule 1/11).
- 77-79 ok. 81 ok (small fun beat from what he does). 83-85 ok.
- 87-93 ok (voice-match nit from earlier rounds on three report paragraphs; decided optional, not re-raised).
- 95 ok (gamer reflex once, raw). 97 ok ("pretty sure", his slightly flawed logic, rule 1). 99 ok (rough question in the narration, rule 9).
- 101-107 ok. 109 ok (his hope as an action, rule 9). 111 ok (peak). 113 ok. 115 ok (reason from his fear). 117-119 ok (canon footprint line word for word).
- 121 FLAG (MUST-FIX): stock body idiom, and it replaces a line the merge log kept on purpose. See M1.
- 123 ok. 125 ok (plain action shows he is frozen).
- 127 FLAG (MUST-FIX): reasoning chain cut into flat statements; the link is gone (rule 1). See M2.
- 129 ok (panic leap stated as certainty, his stakes in his terms, rule 6).
- 131 ok. 133 ok (failure stated, result its own sentence, rule 10). 135 ok (retry shows what he changes, rule 15).
- 137-145 ok (heart beat: one action, no comment).
- 147 ok for voice (note N1 for the heart role).
- 149 ok.
- 151 FLAG (MUST-FIX): his grudge and its reason split into a flat second statement. See M3.
- 153-161 ok. Sheet ok (matches the outline's stats output).
- 181-187 ok (body reaction, tests, loud thought aimed at the thing). 189 ok (his own reasoning kills the dizzy theory). 191-195 ok (ending on the Name line, outline beat 6).

## Rulebook line checks

All pass or N/A except:
- Line check 9 (no stock idioms): fail at 121 (M1).
- Rule 1 (reason in linked steps) and rule 2 last bullet (separate sentences must still flow with connectors and his attitude): fail at 127 (M2) and 151 (M3).
- Rule 3 (no size list with no sign of him): fail at 27 (S2).

## Tics to watch (whole chapter)

- "Usually" / "True,": 0. "Suddenly": 0. "Indeed": 0. "Still," as a hinge: 1 (l.31). "he told himself": 0.
- "when... and" turn sentences: 2 (l.85, l.123), at the cap. Don't add another.
- Thoughts: 7, each aimed at a specific thing; no metronome run.

## Must-fix

**M1, l.121.** "Both his front feet were standing in one toe. The full, warm feeling in his belly turned into a cold lump."
"Turned into a cold lump" is a stock body-feeling idiom (line check 9; rule 3's "his stomach dropped" family), and the pair reads as two flat facts. It also replaced "all the warmth from the goat went out of him at once", which the merge log kept on purpose in two rounds (reaction-audit and meaning rely on it, and l.157's warmth coming back pays it off).
Replacement: "Both his front feet were standing in one toe, and all the warmth from the goat went out of him at once."

**M2, l.127.** "Something that cracked bones open for the marrow was not going to forget about the rest of the goat. It was coming back, and he was standing right next to its food."
The connector that made this his reasoning is gone. Now the second sentence is a flat announcement, not a step he reaches. Shadow Slave: "However... So Sunny was pretty sure that..."
Replacement: "Something that cracked bones open for the marrow was not going to forget about the rest of the goat. So it was coming back, and he was standing right next to its food."

**M3, l.151.** "It bugged him that he had left nearly all of it lying back there. The thing with that foot was going to come back and crunch up the lot, hide and all."
The second sentence was the reason it bugged him. As its own sentence it is a flat statement with none of him in it (point after point). The merge log recorded the joined version as the fix for exactly this.
Replacement: "It bugged him that he had left nearly all of it lying back there, where the thing with that foot was going to come back and crunch up the lot, hide and all."

## Should-fix

**S1, l.11.** "It was the first ground since the cave that didn't drop away at the edge. His legs nearly folded with relief."
Replacement (the merge log's version): "It was the first ground since the cave that didn't drop away at the edge, and his legs nearly folded with relief."

**S2, l.27.** "It lay on its side, bigger than a horse, with a long face and flat yellow teeth. Each of the two horns curling back off its head was thicker than his body."
A size list in which he never appears. Rule 3: name it tied to his noticing, with his reaction in the sentence.
Replacement: "It lay on its side, bigger than a horse, with a long face and flat yellow teeth, and when he crept up level with its head, each of the two horns curling back off it was thicker than his body."

## Notes (not voice; for other roles)

- **N1, l.147.** The same unrecorded edit cut "waiting for the cough to catch up with him" from the lie-under-the-roots line. Rounds 1-2 and paragraph round 1 kept it on purpose because heart and meaning rely on it as the cough beat's aftermath. Heart should confirm that dropping it is fine. Voice is fine either way.
- l.141 "It didn't come, and he kept running." replaced "too scared to stop and wonder why". No ", so" metronome comes back, so voice has no objection.

VERDICT: NOT PASS
