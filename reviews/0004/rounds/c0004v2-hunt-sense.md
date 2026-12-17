chapter-sha256: 63617e0c53c375ca5e98fd614116798e472574427d71f32b7a7224efe1d5628b

# hunt-sense, c0004v2 (chapter 4 "Leftovers")

Read first, in order, the full `tools/context.py 0004 --arc 01 --role checker` list: the benchmark in full, the rulebook with its line checks and tics, "Learned from the author", voice-examples sections 2 and 3, mc.md CURRENT STATE, the outline, and chapters 1-3. Sentences are numbered by file line and sentence (L13.3 = line 13, sentence 3). System lines are skipped.

## Earlier flags (c0004v1)

| v1 flag | Now | Status |
|---|---|---|
| 2.4 "fixed itself overnight" | L5: "...to have fixed itself by now." | fixed |
| 7.1 fear too small at the stripped ribs | L13: "Something had got through that hide and eaten here first. He dropped flat and stared up the slope..." | fixed (but the merged wording brought in a new problem, see L13.3 below) |
| 9.T *And dragons are supposed to love this stuff?* | cut; L17-19 "It was salty and rich, and it was good... *Why is this good?!*" | fixed. The blurt is raw and aimed at the exact thing, and it's true. |
| 25.5-26.3 sheet with no reaction, closing stare shot | L45 "and they stayed."; L65 jerk, head on the root, face into the dirt, "He wasn't dizzy any more, so it couldn't be that."; ends on *Where's my name?!* | fixed |
| Doubts: flat ground, hanging off the torn claw, wet skin under the bone, the staircase banister, "dead with flies" repeat | L5, L3 (torn toe catching), L35 (marrow), L41 (cough, no banister), cut | all fixed |

## His physical state at every italic thought

| Thought | Where he is, what hurts, what's dangerous | Verdict |
|---|---|---|
| *That's a goat?!* (L9) | Belly in the grass, just worked out the shape is dead. Hungry and hurt, nothing coming at him. | ok: a peak blurt, true to what he sees |
| *Why is this good?!* (L19) | Inside the ribs, flies on his eyelids, gagging. Disgust, no danger he's aware of. | ok: raw, aimed at the exact thing, not composed |
| *Oh, shit.* (L33) | Snout in a tooth groove. | ok: a single swear |
| *Please don't come back yet.* (L39) | Frozen by the footprint, standing in its food. | ok: a plea, nothing composed |
| *Where's my name?!* (L67) | Under the roots, safe for now, the sheet staying put. | ok: a loud blurt at the exact thing, ends on attitude |

## Flags (must-fix)

| id | quote | fails | closest example | fix |
|---|---|---|---|---|
| L13.3 | "He dropped flat and stared up the slope and along the trees, ready to bolt, until his stomach cramped and dragged his eyes back to the hole." | A body part is given the choice: his stomach drags his eyes. This is the shape the author rejected by name, and this wording came from my own v1 replacement, so I'm flagging it myself. | "he gagged twice and kept chewing, because his stomach wouldn't let him stop" ("Body parts given the choice": "so AI"; same family: "his legs decided", "his body refused") | show the action. **Replacement:** "He dropped flat and stared up the slope and along the trees, ready to bolt, until his stomach cramped and he looked back at the hole." (Rule 11 order kept: fear first, then the need, then what he does.) |

## Should-fix (not blocking)

| id | quote | issue | replacement |
|---|---|---|---|
| L11.3 | "He let go and worked his jaw until the ache faded" | His teeth skidded off in the sentence before, so he wasn't holding anything to let go of. | "He backed off and worked his jaw until the ache faded, and the stupid hide didn't even have a mark on it." |
| L7.2 | "He followed it along the trickle with his belly in the grass, ready to bolt" | He creeps towards a thick blood smell with no reason given (rule 14). The hunger that explains it only shows up four lines later. "ready to bolt" also comes back at L13.3. | Add the reason and drop the repeat: "A raw, coppery smell was coming down the slope on the wind, like the blood from his split cheek, only so thick that he could taste it, and his empty stomach clenched. He followed it along the trickle with his belly in the grass and stopped dead when he saw something big lying ahead of him." |

## Doubts (merger's call)

- L31.3: "he put his snout into the nearest one to check, and his whole snout fitted." The chapter never says "teeth" or "bite", so a quick reader might not see that the grooves are tooth marks. "He wanted them to be cracks" and *Oh, shit.* probably carry it. If the merger wants it certain: "...and his whole snout fitted, the way a tooth would." I'd leave it.
- L17.2: "He held his breath until his chest burned" comes right after "so he held his breath" at L15.2. It reads as the same breath going on, which works. I'd leave it.

sentences judged: 88, flagged: 1 (must-fix), plus 2 should-fix and 2 doubts

VERDICT: NOT PASS
