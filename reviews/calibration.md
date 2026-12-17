# Hunter calibration log

## 2026-12-16, first run (blind: rejected rows removed from the examples the hunters read)

Test texts: `git show 53033b4:chapters/arc-01/0002.md` (A) and `git show 7d3878c:chapters/arc-01/0002.md` (B).

| Rejected line | in | hunt-shape | hunt-sense |
|---|---|---|---|
| *Whose side are you on?* | A | caught | caught |
| *If I fall off here for an egg, I swear...* | A | missed | missed |
| *Fair enough. I was eating her eggs.* | A | caught | skipped (mc.md cites it as an example) |
| *You didn't have to go for the face, though.* | A | caught | skipped (same) |
| That was fine, probably. | A, B | caught, caught | missed, missed |
| because apparently he was an idiot | A, B | caught, caught | caught, caught |
| He had owned a tail for about half a day... | B | caught | caught |
| goat scene too calm (story level) | A, B | n/a | caught (partly leaked: the goat lesson stayed in the blind file) |

Union of both hunters: 9 of 10 line catches. Approved lines: "*Seven? That's it?*", "*Oh. My legs stopped shaking.*", the curl-up passage were not flagged. The author's requested class line was flagged by both (it stays: the author asked for it).
False-positive load: 18-27 flags per ~210 sentences per hunter; many plausible (dry asides like "He had been counting on the scales.", "It was a lot thicker than wine.").

Changes after this run: hunter-sense now writes down his physical situation for every thought and flags composed thoughts in danger. `mc.md` still cites "Fair enough / face" as personality examples; the author later rejected them, so mc.md needs updating.

## Heart

Log the author's reactions to heart beats here (beat, ensemble score, author verdict) to tune heart-check.md.
