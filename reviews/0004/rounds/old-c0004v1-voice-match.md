chapter-sha256: beab842504d5c0b6b7d6eafb5924e023b277238b5f18f13c0b091b2980994760

# Voice match: chapter 0004 (c0004v1)

Benchmark read in full (bible/reference/shadow-slave-ch2.md), rulebook (ss-rulebook.md), "Learned from the author".

Paragraph length (tools/paragraph_check.py): 87 paragraphs, median 20, 77% at 25 words or fewer, max 38. **ok.**

## Paragraph verdicts (by line)

- L3 ok (attitude in "worse than the dark, because...", rule 5 pass)
- L5 ok
- L7 ok (cost with cause, rule 17 pass)
- L9 ok
- L11 ok (relief named plainly)
- L13 ok
- L15-17 ok (reasoning with "though", charged word "stupid bird", rules 1/16 pass)
- L19-21 ok
- L23 ok
- L25 ok (reveal in order he notices, rule 3 pass)
- L27 ok (his reasoning)
- L29 ok (size measured against him)
- L31 ok (peak blurt, literal, rule 12 pass)
- L33 ok (need named once with "Still,", rule 11 pass)
- L35-37 ok (failure stated once, "the stupid hide", rules 10/16 pass)
- L39 FLAG (tic: "So he...", see whole-chapter flag)
- L41-43 ok
- L45 ok (fear sized to the threat, body action)
- L47-51 ok ("he was drooling anyway" good)
- L53-55 ok (reluctance then "though" reasoning)
- L57-59 ok
- L61 ok
- L63-65 FLAG (line check 1, discovery order: he likes the taste, then gags at the flies, then blurts *Why is this good?!*; the gag sits between the cause and the blurt)
- L67 ok
- L69-71 ok (retry with change, "stopped arguing with himself")
- L73-75 FLAG (tic: "so he ate")
- L77-79 ok
- L81-83 FLAG (rule 10: set-up of the funny beat given its own paragraph)
- L85 ok
- L87-93 ok
- L95-99 ok (reasoning from what he knows, "pretty sure" 1x, rough question in narration)
- L101 ok
- L103-109 FLAG (point after point: four one-fact paragraphs in a row, no attitude between them)
- L111 ok (denial as action, rule 9 pass)
- L113 ok (peak blurt)
- L115 FLAG (tic: "so whatever did this")
- L117-119 ok
- L121 FLAG (tic: "so he reached out")
- L123 nit (rule 7: "all the warmth from the goat went out of him" doubles the literal warmth as a fear idiom; reads built, and L161 brings the warmth back)
- L125-127 ok ("too scared to move", plain word, benchmark-style)
- L129 ok (reasoning to a certainty)
- L131-133 FLAG (rule 4 / no stacked punchy lines: "It wouldn't even have to chase him." stands alone as a landing line, then L133 explains it)
- L135 ok
- L137-141 ok (retry changes method, rule 15 pass)
- L143-145 FLAG (tic: "so he kept going")
- L147-155 ok ("It bugged him" good attitude)
- L157-161 ok
- L163 nit ("lines of plain text were in front of his eyes again": flat verb)
- L165 ok
- L185-187 ok (funny by order of events)
- L189 ok (his dizzy theory knocked out by his own reasoning)
- L191 FLAG (too dry: a full status screen in front of a gamer's eyes, and his state before reading is "In the end", nothing of him)
- L193-195 ok ("in case it was still loading" good; blurt literal)

## Whole-chapter tics

- "Usually/True" 0, "Suddenly" 0, "Indeed" 0, "Still," (hinge) 1, "pretty sure" 1, "he told himself" 0: all under caps.
- **", so [action]" is the chapter's metronome: 13 uses** (L15, 27, 39, 55, 75, 97, 111, 115, 121, 129, 145, 189, 193), 12 of them the same "fact, so he did X" shape. Shadow Slave uses "So" once. In paragraphs this short it reads as the "program with an algorithm" rhythm the author rejected. Keep the ones that carry real reasoning (L15, 27, 55, 97, 111, 129, 189, 193); rewrite the rest.
- "Then" opens 5 paragraphs (L9, 25, 47, 89, 157): fine, but don't add more.

## Flags with replacements

### MUST FIX

1. **"so" metronome (13x).** Rewrite five:
   - L39 "So he limped down the length of the goat looking for anywhere softer, ..." -> "He limped down the length of the goat looking for anywhere softer, ..."
   - L75 "He had no idea when he would find another, so he ate until he couldn't fit in one more bite." -> "With no idea when he would find another, he ate until he couldn't fit in one more bite."
   - L115 "Inside the split, the last smears of marrow were still wet and shiny, so whatever did this had been here today." -> "Whatever did this had been here today: the last smears of marrow inside the split were still wet and shiny."
   - L121 "It looked too big to be real, so he reached out and set his front foot inside the mark of one toe." -> "Not quite believing anything left a print that size, he reached out and set his front foot inside the mark of one toe."
   - L145 "It didn't come, so he kept going." -> "It didn't come, and he was too scared to stop and wonder why."

### SHOULD FIX

2. L63-65 order. "The taste came through a second later, salty and rich, and he liked it. / He gagged with flies still crawling on his eyelids." -> "He gagged first, with flies still crawling on his eyelids. / Then the taste came through, salty and rich, and he liked it." (so *Why is this good?!* follows the liking directly)
3. L81-83 set-up paragraph. -> one paragraph: "The gap between the ribs had been easy on the way in, but backing out, he had to suck his stomach in, and it still scraped over the bone."
4. L103-109 point after point. Join L107 and L109 with his attitude: "Something had cracked it open lengthways and scooped the inside out, and he did not like the grooves at all: the one that had caught his foot ran down the outside of the bone, with more like it alongside."
5. L131-133 landing line. -> one paragraph: "It wouldn't even have to chase him, because next to that footprint he was smaller than the scraps, and it would swallow him along with them without noticing."
6. L191 too dry. "In the end he started reading from the top." -> "Nothing he did got rid of them, so in the end, more curious than scared now, he started reading from the top." (if this adds a "so", drop one elsewhere: "Nothing he did got rid of them. In the end, more curious than scared now, he started reading from the top.")

### NITS

7. L123 "and all the warmth from the goat went out of him at once." -> "and he went cold right through, goat and all." or a plain body sign: "and he pulled it out of the mark fast."
8. L163 "when lines of plain text were in front of his eyes again." -> "when lines of plain text came up in front of his eyes again."

VERDICT: NOT PASS
