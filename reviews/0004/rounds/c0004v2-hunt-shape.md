chapter-sha256: 63617e0c53c375ca5e98fd614116798e472574427d71f32b7a7224efe1d5628b

# Line hunter: shape, chapter 0004 "Leftovers", version c0004v2

Read: the benchmark (shadow-slave-ch2.md) in full, the rulebook with its line checks and tics, "Learned from the author", voice-examples section 2, no-ai-slop and its eval, the outline, mc.md, chapters 1-3, my v1 report and the merge log. Sentence ids are line.sentence by `cat -n` line.

## My v1 flags

- 19.2-19.3 "Holding his breath only lasted so long..." : FIXED (17.2).
- 19.5 callback list "After the egg, the hawk and the hide...": FIXED (cut; 17.3 carries it).
- 9.1 "He smelled it before he saw anything.": FIXED (cut).
- 15.1 "and... and" chain at the ribs: FIXED (split, 13.1-13.2), but the rewrite brought in a new fault, see 13.3 below.
- 39.5 "all the warmth from the goat went out of him": rejected in the merge log on purpose; not re-raised.
- 45.4 banister memory: FIXED (41.4).
- 45.6 "with every breath / with every stride": FIXED (41.6).
- 51.3 "His ribs were no better, but no worse either.": FIXED (45.2).
- 49 "*And that thing just gets all of it?*": FIXED (folded into 43.3).

## New flags in v2

| id | quote | resembles | fix type | concrete replacement | weight |
|---|---|---|---|---|---|
| 13.3 | "He dropped flat and stared up the slope and along the trees, ready to bolt, until his stomach cramped and dragged his eyes back to the hole." | Body part made the decider ("because his stomach wouldn't let him stop", author: "so AI"; rulebook rule 11 "No body part decides for him"). The stomach "drags his eyes". Also repeats "ready to bolt" from 7.2. | show the action plainly | "He dropped flat and stared up the slope and along the trees, but nothing moved out there, and his stomach was cramping again, so he looked back at the hole." | MUST-FIX |
| 13.5 | "He could already smell what it was going to taste like, and he was drooling anyway." | "anyway" turns against a cost the sentence never states (rule 10: the hinge must point at a stated cause); "what it was going to taste like" is vague | show the action plainly | "It stank of old blood and flies, and he was drooling anyway." | should-fix |
| 17.4-17.5 | "The taste hit him a second later. It was salty and rich, and it was good." | Drumroll set-up (rule 8, "Then he had it.") then a short flat line: two clipped statements in a row (stoic point after point) | show the action plainly | "A second later the taste came through, salty and rich, and it was good." (17.6 then reads "With flies crawling on his eyelids, liking it turned his stomach worse than the smell had, and he gagged.", which also fixes the vague "that" subject) | should-fix |
| 11.2 | "...his teeth skidded off the hide the same way they had off the egg, with the same click in his jaw." | Robotic symmetry, "the same... the same" (no-ai-slop robotic rhythm) | show the action plainly | "...his teeth skidded off the hide the way they had off the egg, and something clicked in his jaw again." | nit |
| 65.4 | "In the end he read it from the top, and the top was as far as he got." | Built echo turn ("the top... the top"), a slight teaser cadence (rule 3 teaser) | show the action plainly | "So he started reading from the top, and the first line stopped him." | nit |

Checked and kept: 5.5 "while that stupid bird sat up there on her two eggs" (merge-log decision, one charged word, not a quip); 27.5-27.7 game reasoning, "pretty sure", the rough question in narration (rules 1 and 9); 31.4 "He wanted them to be cracks..." (rule 9 model); *Oh, shit.*, *Please don't come back yet.*, *Why is this good?!*, *Where's my name?!* (raw, aimed at the thing, none in danger-wit shape); 37.3 "It wouldn't even have to chase him." (his read of how bad it is, inside reasoning); 43.2 "Neither came, ..." ; 45.5 "There were more of them this time, and they stayed." Tics: "Still," hinge 1, "pretty sure" 1, "Suddenly"/"Indeed"/"Usually" 0, no em dashes, no "he'd", no ", which was", no "of course". Lint hits are long flowing sentences only, which the benchmark allows.

sentences judged: 82, flagged: 5 (1 must-fix)

VERDICT: NOT PASS
