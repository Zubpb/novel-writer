chapter-sha256: 3c37c94cbe259bc3d375d7d74b9e975d1a71d3ce04fb8c395e01cd1aea6b1174

# Voice match, 0005 (c0005v2)

Read: voice-match.md, ss-rulebook.md, the benchmark (bible/reference/shadow-slave-ch2.md), the chapter, outline 0005, mc.md CURRENT STATE, "Learned from the author", voice-examples.md section 2, my c0005v1 report and the merge log.

Paragraph check (`tools/paragraph_check.py`): 105 paragraphs, median 18, 87% at 25 words or fewer, max 34. **ok**.

## Earlier flags
- Flag 1 ("so" metronome): **fixed.** 20 joints down to 12, spread out and each following from the clause before (line check 1 passes on all 12).
- Flag 2 (maths block restating itself, built lines): **fixed.** L156-L164 now make each step once; L164 is a rough sum in narration with his attitude ("the stupid things"). The "fair" irony line and the "That was..." verdict are gone. Shadow Slave echo "Any way he counted it" is gone.
- Flag 3 (L216+L218 flat run at the peak): **fixed**, now one flowing sentence (L214), followed by a body reaction (L216-L218).
- Minor L9+L11: L11 cut (see minor 1 for the knock-on).

## Paragraph verdicts (v2 line numbers)

Scene 1
- L3 ok (new fact, his reasoning, "dizzy or not" is his). L5 ok (peak blurt, aimed).
- L7 minor (see minor 1). L9 ok (his gripe as one comparison, rule 5, bitter like the benchmark's "as far from ideal"). L11 ok.
- L13 ok (rule 13 habit used as method). L15 ok (plain result). L17 ok (reasoning). L19 ok (rule 15). L21 ok (stakes kept alive).
- L23 ok (rule 16 "the stupid thing"). L25 ok (aimed, outraged). L27-L29 ok (casual flawed reasoning, "no wonder").
- **L31-L39 FLAG** (flag 1 below). L41 ok (reasoning with evidence).
- L43 ok. L45 ok. L47 ok (rough question in narration). L49-L51 ok (habit with its reason).
- L53 ok. L55 ok. L57 ok (loud, aimed). L59 ok (leading feeling participle, 1 in chapter). L61 ok (rule 14 reason then action). L63 ok (plain result, rule 19). L65 ok (relief shown in action).

Scene 2
- L69 ok. L71 ok. L73 ok (warmth stays a plain plant; no explaining-away). L75 ok. L77 minor (see minor 2).

Scene 3
- L81 ok. L83 ok (attitude). L85 ok (reason then action). L87-L89 ok (rule 17 bracing). L91 ok. L93-L95 ok (rule 1 risky logic, "pretty sure" 1). L97 ok (impatience). L99 ok. L101 ok. L103 ok (his excuse). L105 ok. L107 ok. L109 ok. L111 ok.
- L113-L115 ok. L117-L119 ok (rule 15, change of method). L121 ok (reasoning). L123 ok. L125 ok. L127 ok. L129-L133 ok (rule 10: the silence does the joke). L135 ok (rule 11 + stubbornness). L139 ok. L141 ok.
- L150 ok. L152 ok (peak, aimed). L154 ok (body beat, rule 15). L156-L164 ok (fixed, see above). L166 ok (greed named). L168-L170 ok (rule 1 thing everyone knows). L172 ok. L174 ok.

Scene 4
- L178-L184 ok. L186 ok (rule 3: noticing and reaction in one sentence). L188 ok (peak, aimed). L190-L192 ok (live question in narration). L194 ok. L196 ok. L198 ok ("though" turn, his choice). L200-L204 ok (hope while examining). L206-L212 ok. L214 ok (fixed). L216-L218 ok (body first, cause on the page). L220 ok (raw question at the peak, not composed). L222-L224 ok (reasoning in fear, plain). L226 ok (plain action close).

## Line checks (fails only)
- L31-L39: rule 2 last bullet / "Learned from the author: stoic point after point": separate short sentences with no links or attitude. Rule 12: confused question in italics. (Flag 1.)
- L77: rule 2 "don't chain 'waiting for X until Y'" (minor 2).
- Everything else pass or N/A.

## Tics
"Usually" 1, "pretty sure" 1, "Still," 0, "Suddenly" 0, "Indeed" 0, leading feeling participles 1, "so" joints 12 in ~1,875 words (varied, no longer a template), italic thoughts 8, each aimed at a specific thing, none after every event. Short closing lines within one per scene. Ok.

## Must-fix flags

**1. L31-L39: four flat one-fact paragraphs in a row, then a calm italic question (point after point; rule 2 last bullet; rule 12 "when he is merely confused, put the question in the narration").** The v1 "so" fix split the Level/EXP line into two paragraphs, so the block now reads: "Level was more dashes, like Class and Storage." / "EXP said 155, and then nothing." / "Usually, EXP came with a second number..." / "Hitting that number was the best part of any game." / *A hundred and fifty-five out of what?* Each is one fact with no attitude between them, the shape the author rejected as "stoic point after point", and the italic question is the calm-question metronome. Join and give it his annoyance:
- L31+L33 -> "Level was more dashes, like Class and Storage, and EXP said 155 with nothing after it."
- L35+L37 -> "Usually, EXP came with a second number after it, the one you were filling up towards, and hitting that number was the best part of any game."
- L39 -> narration, not italics: "A hundred and fifty-five out of what, though?"
(Storage stays on the page with no comment, as the outline needs.)

## Minor (not blocking)
1. L7 now ends on "taught him what a screen like this was for" and never says what that is, since L11 was cut; the next paragraph is a gripe, so L7 reads like a teaser line. Option: "Years of watching other people's games from a hospital bed had taught him what a screen like this was for, and it was the one thing in this whole mess he actually knew about." Or simply join L7 to L11's purpose: keep as is if the drafter prefers; the reader can follow it.
2. L77 "The second time he kept it up, waiting for something to drop, until the strip of slope between the roots started to go grey." is the "waiting for X until Y" chain. Option: "The second time he kept it up and watched it for something to drop, and he was still watching when the strip of slope between the roots started to go grey."

Overall: the v1 flags are fixed without flattening anything; the night, the beetle fight, the maths and the tracks all sit naturally next to the benchmark. One new flat run, created by the merge, in the EXP block.

VERDICT: NOT PASS
