chapter-sha256: a1d926f6e66bc1f915637f6ab62e5e2fd2d130eaa9934f4f2558891e78a5c449

# hunt-shape, c0004v1

Read: shadow-slave-ch2 benchmark, voice-examples s2/s3, "Learned from the author", no-ai-slop SKILL + eval, chapter, outline. Sentence ids = file line number (each paragraph is one sentence except 15, 151).
Mechanical: `paragraph_check.py` ok (87 paragraphs, median 19, 76% <=25 words, max 34). `lint_chapter.py`: 8 long-sentence warnings (7, 29, 41, 75, 129, 147, 153, 159). No em dashes.

The author's complaint line ("When he licked his shoulder, though, the talon cuts were still open and wet and stinging as much as they had that morning") is gone; line 15 now reads "He licked his shoulder and hissed. The cuts hadn't even started to close." That shape is ok (plain action, plain fact).

## Flags

| id | quote | resembles | fix type | concrete replacement |
|---|---|---|---|---|
| 143 (MUST) | "It didn't come, and he was too scared to stop and wonder why." | Spelled-out implication ("...which was ridiculous, because he didn't have a tail"): narration names what the reader already gets. Outline heart beat says "one action, no comment". | cut | "It didn't come." |
| shape, whole chapter (MUST) | 43 of 87 paragraphs are one sentence built "X, and Y" (e.g. 5, 7, 11, 13, 21, 35, 37, 45, 51, 53, 61, 63, 65, 87, 91, 95, 123, 135, 137, 143, 163, 189) | no-ai-slop final read 1 "repeated sentence shapes / robotic rhythm"; the metronome row in voice-examples s2 ("like a program wrote this using a specific algorithm"). Read in a row (3-13, 59-67, 119-125) it is one rhythm over and over. | split some compounds into two sentences inside the same paragraph (paragraph word counts unchanged) | 11: "It was the first ground since the cave that didn't drop away at the edge. His legs nearly folded with relief." / 13: "A trickle of water ran across it between the stones. He shoved his face into it and drank." / 37: "He backed off and worked his jaw until the ache faded. The stupid hide didn't even have a mark on it." / 65+67: "The taste came through a second later, salty and rich. He liked it, and he gagged with flies still crawling on his eyelids." / 123: "He was standing in one toe. All the warmth from the goat went out of him at once." / 135: "He tried to run. His legs only shook under him." |
| 17 (low) | "That stupid bird was probably sitting up there on her two eggs without a scratch on her." | borderline wry past-tense tag with "probably" ("That was fine, probably."); but it is bitter, which the author wants | give his real reaction (optional) | "*And she's sitting up there on her eggs without a scratch.*" or keep |
| 123 (low) | "all the warmth from the goat went out of him at once" | not a shape flag: the warmth is the literal growth effect and comes back in 159; as a fear figure it reads as if the effect stopped | show the action plainly | "He was standing in one toe, and he went cold all over." |
| 15/37/131 (nit) | "hadn't even", "didn't even", "wouldn't even" | emphasis-tag habit ("Except morphine had never done this, not once.") repeated three times | cut one | 131: "It wouldn't have to chase him, because..." |

Everything else ok: blurts 31, 69, 97, 113, 133, 195 are aimed at what's in front of him (benchmark style); reasoning lines 27, 55, 75, 99, 129, 131, 141 are on-page reasoning like "So Sunny was pretty sure"; 153 is attitude in narration, wanted.

sentences judged: 89, flagged: 5 (2 must-fix)

VERDICT: NOT PASS
