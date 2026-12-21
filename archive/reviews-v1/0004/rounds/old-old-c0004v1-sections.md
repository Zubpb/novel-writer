chapter-sha256: 100f67873148be575b9e2ade0c5a8dd47f7acba81246847a053a297dd14c7f29

Section 1: NOT PASS
chapter-sha256: 100f67873148be575b9e2ade0c5a8dd47f7acba81246847a053a297dd14c7f29
(No file written, as the section role instructs. Section 1 of 1 = the whole chapter, version c0004v1.)

## Step 0: lint
- l.67 SYSTEM FORMAT ERROR (real, must-fix): the sheet has `Climbing: 1`. The engine (`tools/stats.py sheet --after 0004`) prints a `Skills:` header line, then `Climbing Lv. 1`. Replace the line `Climbing: 1` with the two lines `Skills:` and `Climbing Lv. 1`. While this stays, the lint and numbers gate steps can't pass.
- 12 long-sentence hits (l.5, 9, 13, 15, 17, 23, 29, 39, 41, 45 x2, 51). Most of them flow the way the benchmark does and are fine. Two should be split (see Step 2): l.39 (47 words) and l.29 (39 words).

## Step 1a: metronome (must-fix)
There are 7 italic thoughts. Every one sits alone as a one-line paragraph right after a narration paragraph (l.7, 11, 21, 31, 37, 43, 49). From l.29 to the end the rhythm goes paragraph, thought, paragraph(s), thought, four times in a row. The peak blurts earn their place (l.11, 31, 37, and l.43 at a push). The two weakest should go so the pattern breaks:
- l.7 "*Greedy bird. She's still got two left.*" This repeats 0003's closing beat ("The other two eggs were still up there under that bird"). It is a quip in the chapter's first beat, and it is the first metronome tick. Fix: cut it. P2 already carries his sourness through "they stung exactly as much as they had that morning". If a trace of the grudge is wanted, put it in the narration at the end of P2: "...that morning, and that stupid bird was still sitting on two eggs up there."
- l.49 "*And that thing just gets all of it?*" This is a calm question that closes a beat right after terror. Fix: fold it into l.47's narration with his attitude, then cut the italic line. For example: "Still, he had left nearly all of it back there, the meat under the hide not even touched, and that thing was just going to come back and have the lot." This keeps the petty grudge (small things big) without the tick.

## Step 1: paragraph verdicts
- P1 "By midday the cloud..." ok. The hang-off-the-claws beat echoes 0002's fall, but it is short and the scene is different.
- P2 "Then the grey thinned..." ok in shape; two sense errors (Step 2).
- P3 "*Greedy bird...*" metronome / repeat of the previous chapter's beat (cut).
- P4 "He smelled it before..." ok. "showed up lying ahead" is awkward (Step 2).
- P5 "*That's a goat?!*" ok: a peak blurt, literally true.
- P6 "Still, it was dead..." ok: the need, the one skid line as the outline asks, "the stupid hide".
- P7 "The ribs stood up bare..." ok.
- P8 "Getting at it meant..." ok: his own reasoning.
- P9 "Inside, the flies..." ok.
- P10 "*And dragons are supposed to love this stuff?*" ok: sour, aimed at the thing in his mouth.
- P11 "He gagged on the second..." ok. "waited for it to turn into a cramp" is a good old-body stance.
- P12 "The gap between the ribs..." ok: the comedy comes from the order of events.
- Notice 【EXP +150】 ok.
- P13 "Then it was gone..." ok in shape (gamer reflex used as evidence, "pretty sure"). Long sentence and "as dizzy as he was" (Step 2).
- P14 "*What was in that heart?!*" ok: it follows from his "brain showing him things" logic.
- P15 "Still watching the empty air..." ok. "back" is repeated (Step 2).
- P16 "He looked down..." ok in shape (denial and test, rule 9). Sense issue with the leg bone (Step 2).
- P17 "*Its teeth are bigger than my face?!*" ok: a peak.
- P18 "Underneath the bone..." ok. Split the 47-word sentence.
- P19 "He was too scared to move." ok: a certainty leap sized to the stakes.
- P20 "*Please don't come back yet.*" ok: raw, not composed.
- P21 "He tried to run..." ok: the heart beat is one action with no comment.
- P22 "He lay there with his chest heaving..." ok. Fold the thought that follows it in (see 1a).
- P23 "Then he checked himself over..." ok. "they stayed, even though he wasn't dizzy any more" pays off his dizzy theory well.
- P24 ending "He started at the top..." ok per the outline. See the optional note below.

## Step 2: must-fix line flags
1. l.67 sheet format: see Step 0. Replace `Climbing: 1` with `Skills:` / `Climbing Lv. 1`.
2. l.5 "so he had half expected this body to have fixed itself overnight." The hawk cut him this morning (0003), so no night has passed since the cuts. Replace with: "so he had half expected this body to have fixed itself by now."
3. l.5 "It was the first flat ground he had stood on since he hatched". He stood on the cave floor and on wide ledges, and this same sentence's slope is "sloping". Replace with: "It was the first ground since the cave that didn't drop away at the edge, and his legs nearly folded with relief."
4. l.35 "it was the goat's big leg bone under his feet." Earlier he bit "the nearest leg" with its hide on and limped "past the legs", so the reader can't tell where a separate, cracked-open leg bone came from. Replace with: "He looked down, and it was a leg bone, torn off the goat and dropped in the grass." The next sentence ("Something had cracked it open...") then reads cleanly.
5. Metronome: cut l.7 and fold l.49 into l.47 (Step 1a).

## Should-fix (smaller)
- l.9 "and froze when something big showed up lying ahead." This is awkward and uses the stock freeze. Use: "and stopped dead when he saw something big lying in the grass ahead."
- l.29 (39 words) split: "...so he swung his head round to the ribs and the trees for whatever had put it there. There was nothing." Also "So, as dizzy as he was," can read as "although dizzy". Use: "So, dizzy and stuffed with raw heart, he was pretty sure his brain was just showing him things."
- l.33 "came back, he took another step back. His back foot" puts "back" three times in two lines. Use: "Still watching the empty air in case the line returned, he took another step backwards, and his hind foot slid into a rut he couldn't see. He nearly went over."
- l.39 (47 words) split: "He backed away from it towards the goat's head, where the trickle had soaked the ground into mud. That was where he saw the footprint: four toes and a heel pad pressed deep into the mud, so wide that he could have lain down in it."
- l.47 "He knew what would be coming back for it." is a flat stand-alone line. It goes away with the 1a fold. If it stays, join it: "He knew what would be coming back for it, and still, he had left nearly all of it..."
- l.51 "the warmth from the goat came back up through him, stronger than it had been inside the goat" uses "goat" twice. Use: "stronger than it had been inside the ribs".

## Optional (chapter ending; not must-fix)
The ending is a closing shot of him staring, which rule 4 lists as a "We did" fault. But the outline calls for exactly this, and 0005 opens on the sheet read, so it can stay. If the merger wants his reaction at the big first, here are options, recommended first:
- (a) Keep the ending as it is.
- (b) Change the last sentence to: "...but the dashes stayed. He had read his name on a wristband every day for twenty years, and now even that was gone."

Option (b) risks being a placed sad detail, so use it only if the heart checker wants a beat here.

## Step 1b
He is present all through: reasoning on the page (l.13, 17, 23, 29, 41), stances against his old body (the cramp wait, the cough), and charged words ("stupid hide"). There are no "he'd" in the narration, no em dashes, no emphasis tags and no body part making his choices. The torn front claw goes unmentioned while he hangs off his front claws in l.3. That is a small gap: "off his front claws, the torn one too," would cover it.

Section 1 verdict: NOT PASS

VERDICT: NOT PASS
