chapter-sha256: 47133c52e94b8b1cc3216527922a7fe3dd813eb35728b606ea92ff20e5a4257f

# hunt-shape, c0002v1

Read first: bible/reference/shadow-slave-ch2.md, bible/voice-examples.md, author-voice SKILL.md "Learned from the author", no-ai-slop SKILL.md and eval.md.
Numbering: paragraph.sentence, body paragraphs only (title and the `---` break not counted). Approved passages (cave mouth 52-55, "Then he turned round..." 67.1, "He squeezed into a dip..." 88) not judged.

## Must fix

| id | quote | resembles | fix type | replacement |
|---|---|---|---|---|
| 32.1 | "That scared him more than the skull had." | One-line paragraph closer in the exact shape of the rejected fake-drama line "That hurts more than dying did." (X-ed him more than Y had); also "paragraph-ending punchlines" | cut / show the action plainly | Cut the paragraph and open 33 with the body: "He lay rigid, waiting for it to start again. He tried blaming the cold, but in here he was out of the wind, and his heart went on thumping against the bone." |
| 30.1 | "*Shut up. Shut up!*" | Repeated, stacked reaction: "*No way. No way, no way, no way.*", "*I'm out. I'm out.*" (TikTok acting); lint flags it too | give his real reaction | "*Shut up!*" |
| 89.1 | "...so he lay there shaking with the torn toe held off the stone, because touching it hurt worse than the cold." | "because" clause explaining an action the sentence already showed ("because his stomach wouldn't let him stop"; spelled-out implication rule); paragraph 80-81 already showed how much the toe hurts | cut | "He couldn't sleep, and he didn't have the strength to move, so he lay there shaking with the torn toe held up off the stone." |
| 9.1 | "It had almost certainly laid it, and he was glad it was dead." | Short neat verdict closing the paragraph ("paragraph-ending punchlines"; "That was fine, probably." family of flat narrator verdicts); the feeling arrives with no cause on the page, at the moment he learns this is probably his mother | give his real reaction | "It had almost certainly laid it, and he still couldn't make himself go anywhere near its head." |

## Minor (not blocking)

| id | quote | resembles | fix type | replacement |
|---|---|---|---|---|
| 61.1 | "Still, there was nothing to eat up here, and where there was grass there were usually things eating it." | Aphorism-shaped reasoning, close to the rejected "*Birds live in nests. Nests have eggs.*" | show plainly | "Still, there was nothing to eat up here, and grass meant something might be down there grazing on it." |
| 68.1 | "...and for a second he thought this might not be so bad." | Stock jinx setup before the slip | cut | "He reached it without slipping and lay there a second, heart pounding, before he looked for the next one." |

Not flagged on purpose: long flowing sentences (benchmark shape, lint's length hits are fine); "No wonder he was frozen" (22), "and his mouth watered anyway" (41), "*Moss? I can't keep down moss?!*" (44), "*Shit!*" (76, one swear in danger), "he swore at the mountain out loud, in squeaks" (83), "Weren't dragons supposed to be warm inside..." (87), the ending on "the damn sun" (91): all attitude in the narration or loud blurts the benchmark does. No em dashes. No banned words.

Paragraph check (`tools/paragraph_check.py`): 90 paragraphs, median 20, 73% at 25 words or fewer, max 66: ok.

sentences judged: 112, flagged: 6 (4 must-fix, 2 minor)

VERDICT: NOT PASS
