chapter-sha256: 2fc0bfed7c8a59bfa955b287c4e94776e8275f1efb766bddf064c1d8c1154c30

# Voice match, 0005 (c0005v1)

Read: voice-match.md, ss-rulebook.md, bible/reference/shadow-slave-ch2.md, the chapter, outline 0005, mc.md CURRENT STATE, "Learned from the author", voice-examples.md. Merge log for 0005 is empty (no recorded fixes to protect).

Paragraph check (`tools/paragraph_check.py`): 106 paragraphs, median 20, 90% at 25 words or fewer, max 31. **ok**.

## Paragraph verdicts (by line number)

Scene 1 (the sheet)
- L3 ok (attitude: "glared"). L5 ok (rule 1 conclusion). L7 ok (peak blurt, aimed). L9 ok (rule 13 memory with a job).
- L11 minor: generic stand-alone line explaining what a status screen is; join to L9 (see minor flags).
- L13 ok. L15-17 ok (rule 5 normal-vs-now, the benchmark's own "Usually... / Starting out as a powerless slave" shape, with his bitterness). L19 ok.
- L21 ok (rule 13: hospital habit used as method). L23 ok (plain result, like "Nothing happened."). L25 ok. L27 ok (rule 15: retry with a change, "slower"). L29 ok (rule 16 "the stupid thing"). L31 ok (rule 12, aimed, ?!). L33 ok. L35 ok (casual flawed reasoning). L37 ok (rule 1, "pretty sure" #1).
- L39 FLAG (tic: "so" metronome, see flag 1). L41 ok ("Usually" #1). L43 ok. L45 minor: calm confused question in italics (rule 12 wants it in narration); acceptable as the planned gamer-confusion beat.
- L47 ok (rule 3, reaction in the same sentence). L49 ok. L51 ok (rough question in narration, rule 9). L53 ok (habit with its reason, rule 7). L55 ok.
- L57 ok. L59 ok. L61 ok (loud, aimed). L63 ok (leading feeling participle #1). L65 ok (rule 14, reason then action). L67 ok (plain result, rule 19). L69 ok (relief shown through action).

Scene 2 (the night)
- L73 ok. L75 ok. L77 FLAG (flag 1). L79 ok. L81 ok. L83 FLAG (flag 1). L85 ok. L87 ok. L89 ok (heart beat shown in what he does; "waiting... until" chain is mild, scene closer is a plain action).

Scene 3 (lizard, beetle, the maths)
- L93 ok. L95 ok (attitude). L97 ok. L99 ok (rule 17 bracing). L101 ok. L103 ok. L105-107 ok (rule 1 risky logic, "pretty sure" #2, flawed on purpose). L109 ok (impatience). L111 ok. L113 ok.
- L115 FLAG (flag 1). L117 ok. L119 ok. L121 ok. L123 ok (attitude). L125 ok. L127 ok (rule 10, order of events does the joke). L129 ok (reasoning). L131 ok. L133 ok. L135 FLAG (flag 1). L137 ok (silence is the joke). L139 ok. L141 ok (rule 11 + stubbornness). L145 ok. L154 ok. L156 ok.
- L158 ok (minor: "Any way he counted it" is a close echo of Shadow Slave's "However you judged it"; not verbatim).
- L160 ok. **L162 FLAG** (flag 2). L164 ok. **L166 FLAG** (flag 2). **L168 FLAG** (flag 2). L170 ok. L172 ok. L174 FLAG (flag 1; the lion logic itself is fine, rule 1 "thing everyone knows"). L176 ok.

Scene 4 (the tracks)
- L180-L186 ok. L188 ok (rule 3: noticing plus body reaction in one sentence). L190 ok (peak, aimed). L192 ok. L194 ok (live question in narration). L196 ok. L198 ok. L200 ok. L202-L214 ok (L212 rule 9 hope while examining).
- **L216-L218 FLAG** (flag 3). L220 ok. L222 ok. L224 ok (fear named after its cause). L226 ok. L228 FLAG (flag 1).

## Line checks (fails only)
- Check 2/6/17 and the rest: pass or N/A across the chapter.
- Tics: "Usually" 1, "pretty sure" 2 (at cap), "Still," 0, "Suddenly" 0, "Indeed" 0, leading feeling participles 1, short closing lines within limits. **Uncapped tic over the line: ", so" / "So" reasoning joints, 20 in ~1,900 words** (benchmark: one "So"). See flag 1.

## Must-fix flags

**1. "X, so Y" metronome (rulebook "How to use": a rule applied in every paragraph becomes the metronome the author rejected).** 20 "so" joints; almost every paragraph of reasoning or action turns on it, so his head starts to sound like one template. Vary about half of them:
- L39 "Level was more dashes, so he went down to EXP. It said 155, and then nothing." -> "Level was just more dashes. EXP said 155, and then nothing."
- L77 "Nothing had, so he started again from the top." -> "Nothing had. He started again from the top anyway."
- L83 "The goat had kept him hot all afternoon, so it was probably still that, and he went back to sleep." -> "The goat had kept him hot all afternoon, and he put it down to that and went back to sleep."
- L115 "That lizard had to be fast even for a lizard, so he brought up the sheet and went to Speed to make sure." -> "That lizard had to be fast even for a lizard. He brought up the sheet and went to Speed to make sure."
- L135 "That had been a proper fight, so it had to be worth something." -> "That had been a proper fight, and a proper fight had to be worth something."
- L174 "..., so he figured he had until the afternoon." -> "Lions in nature videos slept for a day after a big kill, and he figured that gave him until the afternoon."
- L228 "He couldn't choose, so he just kept backing up." -> "He couldn't pick one, and he just kept backing up."

**2. The maths block restates itself and ends on built lines (L158-L168; rule 1 "three or four steps at most", rule 6 "make each step once", "Learned from the author": neat verdicts, built mini-essays, "That was X" tags).** Seven one-step paragraphs; L162 repeats L158's "the kill got him nothing"; L166 is a crafted irony (angrier because it is fair) with no reason on the page why "fair" makes it worse; L168 is a balanced, quotable "That was..." line.
- L162 "He had nearly bitten his own foot wrestling that beetle, and it hadn't made any difference. So the work didn't count, and neither did the kill." -> "He had nearly bitten his own foot wrestling that beetle, and none of that had counted either."
- L166 "The stupid sheet was even fair about it, and somehow that made him angrier than the one point had." -> "The trouble was that a beetle was about the biggest thing he could catch." (avoid "Fair enough": the author rejected that shape in 0002)
- L168 "That was a hundred and fifty beetles for one goat, weeks of wrestling bugs to get what one heart had handed him in an afternoon." -> "At that rate he would need a hundred and fifty of the stupid things to make up one goat, and he would be wrestling bugs for weeks."
(Note: "stupid" also appears at L29, L141; if the drafter keeps it here, drop it from L141 or L166.)

**3. Flat run at the chapter's peak (point after point; rule 3 reveal with his reaction; rule 4 no placed hindsight lines).** L216 and L218 are two one-fact paragraphs in a row ("His hollow was on the other side of that dirt, a body length in." / "He had slept all night with his back pressed warm against it."), the second a placed hindsight line, right where the benchmark would give one flowing sentence. Join them (the warmth stays implicit; no spelling out):
- L216+L218 -> "His hollow was right on the other side of that dirt, a body length in, and he had slept all night with his back pressed warm against it."

## Minor (not blocking)
- L9+L11: "...had taught him what a screen like this was for." / "It told you how strong you were, and how to get stronger." -> one paragraph: "Years of watching other people's games from a hospital bed had taught him what a screen like this was for: it told you how strong you were, and how to get stronger."
- L45 *A hundred and fifty-five out of what?* is a calm question; could go into narration ("A hundred and fifty-five out of what, though?") per rule 12. Fine to keep as the planned gamer beat.
- L158 "Any way he counted it" echoes Shadow Slave's "However you judged it"; optional replacement: "As far as he could tell, the kill had got him nothing..." (then change L164's "As far as he could tell" to "It seemed to come down to what he ate").

Overall: the voice is close to the benchmark: his attitude rides in the narration, reasoning is on the page with flawed casual logic, blurts are aimed and loud at real peaks, the heart beat is shown in behaviour. The three flags above are pattern-level slips the author has rejected before.

VERDICT: NOT PASS
