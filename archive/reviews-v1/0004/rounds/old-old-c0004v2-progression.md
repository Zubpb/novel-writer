chapter-sha256: 63617e0c53c375ca5e98fd614116798e472574427d71f32b7a7224efe1d5628b

# Progression check (CHECKER), 0004 "Leftovers", version c0004v2

Read: the context.py checker list in order (benchmark in full), progression-check.md, the c0004v1 progression report and the merge log, `tools/stats.py log --from 0001 --after 0004`, `tools/stats.py sheet --after 0004` and `--after 0003`, `tools/review_gate.py numbers 0004` ("recorded numbers for 0004").

## Earlier flags
- **7. Skill group in the old shape (must-fix): FIXED.** Lines 61-62 are now `Skills:` / `Climbing Lv. 1`, the same as the engine's sheet. The numbers gate records.
- **Nit, para 29 repeat ("The goat had been dead..."): FIXED.** Cut. Line 27 now reads "and he had not killed anything. So, dizzy and stuffed full like this, he was pretty sure his brain was just showing him things." The reasoning still feeds T16 without pointing at it.

## Full re-read

1. **Growth this chapter: PASS.** It's the batch's first big jump. By the script, before and after 0004: EXP 5 to 155, Strength 150 to 270, Toughness 204 to 294, Endurance 156 to 246. Speed stays at 300, which 0005's lizard needs.
2. **Earned: PASS, and stronger than in v1.** His teeth skid off the hide (line 11). Then comes the new fear beat at the stripped ribs (line 13: he drops flat, ready to bolt, until the cramp drags his eyes back). After that he has to climb into the carcass and eat gagging, with flies on his eyelids (lines 15-21). Now the risk is felt before the meal as well as after it, so the gain is paid for with nerve and not only with disgust.
3. **Felt and seen: PASS.**
   - Felt: the warmth is measured against the egg's ("that one had faded once his legs stopped shaking. This one went hot and kept spreading"), and the cuts go "from burning to itch" (line 21). The fear drains it ("all the warmth from the goat went out of him at once", line 35), and it comes back "stronger than it had been in the ribs" until he's "hot all the way through and shaking with it" (line 45). It's a clean rise, drop and peak, all in his body.
   - The run (line 41) is the first use: "his legs kept landing under him instead of folding", the cough doesn't come, and his chest gives out "a long way along the slope".
   - Seen: the notice flashes and he doubts it with a reason his gamer brain would give. The full sheet arrives at the peak and has a body reaction now (he jerks back, bangs his head on a root, turns his face into the dirt and the lines come with it). Big jump, proper moment. He reads only the Name line, which leaves the numbers read for 0005 as planned. The reader still sees the numbers on the page. Fine.
4. **Used: PASS (set up).** The hide skid has a clear physical picture: the click in his jaw and "didn't even have a mark on it". That gives 0011 its "before". The run is shown against his old body's cough. Climbing is on the sheet for 0006, and the unchanged Speed is there for 0005.
5. **Rhythm: PASS.** Chapters 1-3 had small physical gains only, and the egg's +5 stayed off the page. Now comes the first big jump, with one notice and one sheet. Not a menu. A sharp reader will notice that the sheet says 155 after a +150 notice and work out that the egg counted, which is a small reward rather than a hole.
6. **Meaning: PASS.** "he braced for the cough, because running even this far had always ended in one. It didn't come, so he kept going." This is one action, from his life, with no comment. It matches the outline's heart beat exactly. There's no speech about growing anywhere in the chapter.
7. **Numbers: PASS.** Every value matches `tools/stats.py sheet --after 0004`: EXP 155, Strength 270, Toughness 294, Speed 300, Endurance 246, Senses 600, Climbing Lv. 1. The notice `【EXP +150】` matches log event #8. No gain is above the curve.

## Nits (optional, outside my role)
- Line 13: "until his stomach cramped and dragged his eyes back to the hole" gives a body part the choice, which is the author's rejected shape ("Body parts given the choice", SKILL.md). Replacement: "until his stomach cramped, and he looked back at the hole." Left to the line hunters.

VERDICT: PASS
