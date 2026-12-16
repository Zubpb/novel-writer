chapter-sha256: 20433e9151bac37b5891d3765cb01877c8dd6921b9835101f21a746f287e7baf

# Hunt: sense in the scene, v12 (whole chapter, read fresh)

Read first: CLAUDE.md, bible/reference/shadow-slave-ch2.md (in full), author-voice "Learned from the author" (newest entry: spelled-out implication), voice-examples section 2, merge-log, mc.md. Then the whole chapter. I did not just check the diff.

## Italic thoughts against his physical state

| Thought | His state at that moment | Verdict |
|---|---|---|
| *Am I... dead?* | Lying still, eyes shut, no pain, just reasoned it through | ok (loud blurt, as in the benchmark) |
| *A coffin. I'm in a coffin!* | Dark, folded up, can't hear the monitor; panic starting | ok (panic blurt, not composed) |
| *What the hell...?* | Feeling claws in the dark, believes it's a dream | ok (a swear) |
| *Since when do I get hungry?* | In the egg, not in danger, stomach growling | ok (approved line, voice-examples s2) |
| *That's not mine!* | Just found the tail, panicking | ok (blurt) |
| *I'm a DRAGON!* | At the pool, tail thrashing, thinks it's a dream | ok (peak blurt) |

No composed thought during danger, cold or pain.

## Spelled-out implication sweep (new failure family)

- No ", which was X" tags are left. The only "Of course" (L29) is his own reasoning ("Of course, this was a dream"), the benchmark's use. Keep.
- The v12 cuts (L29, L69, L77, L89, L103) all read better. None of them left the prose flat. The bite (L89) now runs on the question before it, and "anyway" (L103) carries the desperation without "Desperate,".
- I found one more sentence in the same family that the sweep missed (flag 1 below).

## Flags

| id | quote | fails | closest example | fix |
|---|---|---|---|---|
| **L63 (MUST)** | "He couldn't stay up on two legs, and every time he fell, something behind him swung out and slapped the stone." | It restates what the sentence before it already showed: he fell forward onto his hands twice. "He couldn't stay up on two legs" is the narrator naming the result, and it also hints the four-legs reveal before he looks round. That is the same move as "which was ridiculous": telling the reader what the action already made clear. | "...and of course it followed him, which was ridiculous, because he didn't have a tail." | Join the two sentences and drop the summary: "He tried to stand up and fell forward onto his hands, and when he tried again, the same thing happened, and both times something behind him swung out and slapped the stone." (saves about 8 words; still one flowing benchmark sentence) |
| L77 (should) | "He had seen that face a thousand times, in the books he had read his whole life and in the stories the old man in the next bed told him every night." | Not literally true. Stories are told out loud, so he never *saw* the face in them. The tense also slips ("told him every night" should be "had told"). A careful reader trips on this. | "Not so tough now, are you?" (a line that isn't literally true about what's in front of him) | "He had seen that face a thousand times in the books he had read his whole life, and pictured it every night while the old man in the next bed told his stories." (+2 words) |
| L89 (optional) | "It hurt, sharp and real, right up to the base of his tail." | "real" names the conclusion that the next sentence shows (the cave stays put), and then "So he really had died" says "real" again. It is a small case of the same family. | "Except morphine had never done this, not once." (an emphasis tag on a line that already says it) | "It hurt, sharp and hot, right up to the base of his tail." |
| L107 (optional) | "Something that big had lived in here, right next to his egg, and if there had been one, there could be more, and he couldn't even walk in a straight line yet." | The first clause repeats what L105 just showed (the spine curls round behind his shell). The rest is real fear reasoning, which the author asked for in 0002 ("realize this new world is tough as he can barely even walk"), so keep that part. | restating what the previous sentence showed | "Every scale on him went flat. If one thing that big had lived in here, there could be more, and he couldn't even walk in a straight line yet." (saves about 5 words) |

## Checked and kept (no flag)

- "That made no sense, though, because morphine..." (L7): his reasoning on the page, the way the benchmark reasons.
- "More confused than scared" (L15): the same move as the benchmark's "Sunny was more bewildered than panicked", and the coffin panic follows at once.
- "a high, thin squeak that sounded nothing like a person" (L23): what he hears from his own mouth while panicking. It is perception, not a wink.
- "Well, it was a dream, and dreams were allowed to be weird." (L37): his rationalising, and it carries his attitude. It isn't explaining a joke.
- "grinning in the dark like an idiot" (L47): the reader works out why he's grinning; nothing spells it out.
- "He scrambled backwards in a panic to get away from it, and it came with him..." (L69): the author's own fix.
- "he wasn't laughing any more" (L87): the mood turns after the cramp. It carries his state into "You didn't get cramps in dreams... did you?" Keep.
- "So he really had died." (L91): the turn. The bite shows it isn't a dream, and he takes the next step himself. That is reasoning, not a restatement.
- "so he wouldn't have to hear it" (L93): his motive, and it's the point of the beat (not hearing himself cry). It doesn't explain a joke.
- "bit it anyway" (L103): with "Desperate," cut, "anyway" now carries it on its own. Good.

Word count: 1,979 now. The must-fix saves about 8 words, so all four changes together land at about 1,970, under 2,000.

sentences judged: 125, flagged: 4 (1 must-fix, 1 should-fix, 2 optional)

VERDICT: NOT PASS
