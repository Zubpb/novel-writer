# Voice rulebook: writing like Shadow Slave chapter 2

## How to use

- **Never undo a recorded fix.** Before rewriting any line, check `reviews/NNNN/merge-log.md`. A rewrite of chapter 1 brought back "backwards in a panic... wherever he went" on the tail line, undoing three fixes the merge log had recorded, one of them for a line the author rejected. Lines the merge log fixed or kept on purpose stay as they are unless a checker raises a new problem with them.

- **Drafter:** keep this open while you write. Before you finish each paragraph, find the "When" that fits it and write it the "Do instead" way, then run "Line checks before you finish a paragraph" on it. Read `bible/reference/shadow-slave-ch2.md` in full before the first draft of a session. This rulebook replaces comparing every paragraph to Shadow Slave again.
- **Voice-match checker:** go through the chapter one paragraph at a time. For each paragraph, name the rules that apply and mark each pass or fail. Every fail must quote the line and give a replacement written the "Do instead" way. Then run every item of "Line checks before you finish a paragraph" on the paragraph and mark each pass or fail the same way. Replace a failing line. Don't just delete it, because that leaves a flat spot. Also check the whole chapter for overuse (see "Tics to watch" at the end). A rule applied in every paragraph becomes the same metronome the author rejected.
- **What always wins:** the author's rejections in `.claude/skills/author-voice/SKILL.md` ("Learned from the author") and `bible/voice-examples.md` section 2 override everything here. No rule below permits any of these:
  - narrator quips
  - ", which was [verdict]" tags
  - "that still counts" verdicts
  - gushing win thoughts
  - runs of flat statements
  - callback or reference blurts
  - caps for effect
  - a body part deciding for him
  - composed thoughts while he is in danger or pain
  - "of course" winks at the reader
  - spelling out what the reader already gets

  The one rule over all the others: reactions should feel natural. Lines the author wrote himself stay word for word, for example *But what the hell is with that weak-looking body?*
- **Borrow the method, never the content.** Shadow Slave quotes show the shape only. Don't copy its wording, setting or tropes. Don't reuse its signature phrases verbatim ("lost his composure", "in a world of pain", "To Sunny's irritation", "However you judged it", "trying to convince himself", "Surely... right?"). Write Luke's own version. Plain single words like scared or bewildered are fine. Don't copy its em dashes either: we never use them.
- **No "he'd" in the narration.** Write "he had" or "he would", or use the simple past, as Shadow Slave does. Contractions are fine in his thoughts and speech.
- Rules are ordered by how often the problem showed up in chapter 1, most often first.

---

## 1. Reason on the page, in linked steps

- **When:** he is working out what is happening, talking himself into or out of something, reaching a conclusion he fears, or recovering from a letdown. This rule does not apply while he is in danger or pain. Then his head has no room for an argument: show the body and what he does.
- **Shadow Slave does:**
  - The reasoning is in the narration, one step per sentence, joined by plain connectors (True, Usually, However, So, After all).
  - Something he was told earlier goes into the argument as evidence.
  - The end shows how sure he is, in his own words ("pretty sure", "at least").
  - Example: "However, the Spell was as much about challenge as it was about balance. As the old policeman said, it created trials, not executions. So Sunny was pretty sure that, to counter this abysmal start, it would reward him with something good. A powerful Aspect, at least."
- **We did:** flat facts one after another, a warning left as a stand-alone ominous sentence, and conclusions with no link to what came before.
  - "They thought he was dead. They had put him in a box and shut it while he was still breathing, and..."
  - "The doctors had said it would be soon."
  - "If this was a dream, then he could probably fly."
  - "So he really had died."
- **Do instead:**
  - Let him argue it out in three or four steps at most, each step one sentence joined to the next by a connector.
  - Use what he knows or was told as a reason, but only when it is the actual thing he is reasoning about. Never bring it in as decoration or as a joke callback. Give only the part of the memory that supports the conclusion; no side-detail about the memory itself (when it happened, how it felt) in the middle of a reveal. Shadow Slave keeps only the usable part: "As the old policeman said, it created trials, not executions."
  - End on what he now believes and how sure he is, in rough, slightly hopeful or grudging words. Then the action.
  - Heavy conclusions come from inside him and are still half resisted.
  - Write it as narration, not as a "he remembered" report. The action follows straight from the logic.
  - No "before he could think better of it" tag. Don't let his tail react before his mind has added things up.
  - Don't build a set-up, contrast and twist arc: that is the rejected mini-essay.
  - Give each step its own sentence, and name the feeling at the exact step that causes it, not earlier on a side detail (the light chest is not what scares him; the only explanation left is). Shadow Slave names the feeling at the step that triggers it: "He quickly found the rune describing his Aspect… and, finally, lost his composure." A remembered warning works as a step when it comes with its connector ("After all, the doctors had said..."); the fault in "We did" was leaving it stand-alone.
  - Keep the steps plain: "That made no sense, though." / "That left one other explanation, and it scared him." Start a new paragraph at the step that brings the fear, so it doesn't run on inside the calmer reasoning before it. The new paragraph carries on past the fear line (the reason for it, or what he does); it never stops on it as a one-liner. Shadow Slave gives its turn a paragraph of its own: "However, the Spell was as much about challenge as it was about balance." Don't hang a poetic tag on the feeling ("one explanation he was scared to look at"), and never reuse wording the author already rejected (for example "Morphine had never done this"): check "Learned from the author" before keeping a line that sounds familiar.
  - When he works out something big about himself (what he has turned into), show the pieces he puts together and let him reach the answer himself, as a thought with the shock in it (?!). Don't have the narrator announce "he realised X" (rule 20 is only for things he sees happen). Use at most one memory fact, the one the deduction needs.
  - He can only recognise what he has actually seen. Something he was only told about tells him what the pieces add up to ("The old man in the next bed had told enough stories for Luke to know what that added up to"), never "He knew that face". Nothing hangs off the end of the realisation ("only much bigger" reads as a built-in joke). Shadow Slave uses a told fact as a general rule, not as recognition: "As the old policeman said, it created trials, not executions."
  - When he acts on a belief, put the one step linking the belief to the action on the page (it is a dream, and a dragon in a dream would have wings). "Then he remembered it was a dream" is not a link.
  - When he talks himself into something risky (jumping off a rock to fly), give his own confident, slightly flawed logic in a casual register: a turn word, a thing everyone knows, then "pretty sure" ("Still, people flew in dreams all the time, so Luke was pretty sure the wings would work"). Not a neutral rule about how things ought to work ("A dragon in a dream ought to be able to fly"). Shadow Slave: "So Sunny was pretty sure that". Vary the wording; don't turn "So Luke was pretty sure that" into a template.
  - Put his confidence inside the conclusion sentence ("so this had to be a dream"). Never hang a separate self-qualifying tag after a conclusion the narration already drew ("He was pretty sure of that, at least."). Shadow Slave builds it in: "So Sunny was pretty sure that". Its short "at least" closer adds new content (what he hopes to get); it doesn't re-qualify the same claim.
  - State his confidence once, at his level ("pretty sure"). One short hedge at most, never a stack of qualifiers trailing off the end ("if he got some air under them, a little at least"). Shadow Slave: "So Sunny was pretty sure that, to counter this abysmal start, it would reward him with something good."
  - A rationalisation is his actual line of reasoning with a turn word: "It was only a dream, though, so it hardly mattered what was growing out of his fingers." Not a short claim plus "he told himself". That holds while the belief still fits what he knows. Once the evidence is against it (he has just seen he is a dragon, Lily isn't there), the belief is denial, and it must be marked as his own insistence, then joined to what he does: "This was a dream, he told himself, and a dragon in a dream would have wings". The narration never states the false belief flatly ("It was still a dream, though"). Shadow Slave makes the denial his effort: "trying to convince himself that he was maybe just seeing things" (method only; don't reuse the phrase).
  - When a test settles a big question (the bite proves it isn't a dream), he first states the result to himself in one short plain sentence ("It wasn't a dream, then."), and the fallout follows straight on in the same paragraph. Never leave the result as a stand-alone line. Don't skip the conclusion and jump to the grief; the reader has to fill the gap. Shadow Slave puts the read on the page before his reaction: "However you judged it, things were really bad." The fault in "So he really had died." (We did) was a bare conclusion left on its own; join it straight to what it means.
  - Once the conclusion is on the page, don't restate it as if-then logic. Go straight to what it means for him: the people he left, with one concrete image he pictures (a specific person doing a specific thing, such as his mum answering the phone), never an abstract "when he thought about them getting the call", and no wry tag on the end ("however much he wanted to argue"). Shadow Slave goes straight from the event to his feeling: "Sunny watched him go with well-concealed malice." And when he imagines something, it is a specific picture: "If this was a historical drama, the soldier would definitely be a male lead."

## 2. One beat per sentence; no "and... and..." chains

- **When:** any sentence over about 30 words, or any sequence of attempts, sensations or failures.
- **Shadow Slave does:**
  - A sequence becomes separate sentences, or one clean list with commas and a single "and": "Time slowed, stopped, and then resumed its usual pace."
  - A sudden turn is one cause-and-result sentence with the sensation inside it: "He was just about to take the flask when a whip cracked in the air, and suddenly Sunny was in a world of pain."
- **We did:**
  - Three or four clauses joined by "and", so separate beats blur together:
    - "He turned his head to tell Lily, and found only the dark past the light, and for a second he didn't move."
    - "He tried to make it lie still, and instead the tip curled up on its own and flicked, and he felt it flick, all the way up his spine."
    - "He put a claw on it, and it was dry and ridged and cold, and it was bone."
  - The opposite fault too: a short sensory sentence dropped between two action sentences, so the turn reads like camera shots: "Finally, his claws broke through. Cold air touched the tips. He shoved..."
- **Do instead:**
  - Never use more than one "and" to join clauses in a sentence. A comma list of verbs with a final "and" is fine.
  - Say each failure or attempt once.
  - Write a turn (a breakthrough, a hit, a fall) as one "when..." cause-and-result sentence that carries the sensation, not as separate shots. "Suddenly" is optional and rare (see the tics list).
  - Never chain a whole long effort and its payoff into one "when... until... and then" sentence: that reads like a report. Give the payoff its own step and mark it with his relief ("Finally"), the way Shadow Slave marks the end of a long build: "and, finally, lost his composure."
  - Put actions and reactions in the order they would really happen, and fold a small reaction into the flowing sentence instead of a clipped stand-alone one ("He stopped, startled."). Shadow Slave: "As soon as this thought appeared in his mind, he lost the rhythm of his steps and stumbled, pulling the chain down with his weight." A squeak startles him, he screams anyway, then braces for the usual cost.
  - A surprise and his response each get a full clause with the cause stated, not a run of comma-separated participles ("and he stopped, startled, then screamed again"). Write what came out, that it startled him so much he stopped, then what he did anyway. Shadow Slave gives the cause a full clause before the result: "He was just about to take the flask when a whip cracked in the air".
  - A leading participle is fine for a state he is already in ("Speechless, Sunny stared at the runes"), not for an event that should come after the action. He wipes his face, then gags; not "Gagging, he wiped".
  - End a test-and-result beat on the result he sees, in its own clause. Don't chain "waiting for X until Y" into one sentence. Shadow Slave states the outcome plainly: "A moment later, he was once again walking steadily".
  - After a sentence that brings in a new noun, never use "it" for an earlier noun (after "the dark", "he followed it along" reads as following the dark). Name the thing again. Shadow Slave repeats the noun instead of a pronoun: "The whip that sliced the back of Sunny's tunic open and drew blood belonged to him."
  - Reread compound clauses: a qualifier like "hungry enough to... anyway" goes only on the verb that needs it. "He sniffed it, and he was hungry enough to bite it anyway", not "hungry enough to sniff it and bite it anyway".
  - When he finds out what something is, put the discovery in the main clause, early. Details can follow after a colon or in a participle clause: "It was bone, dry and ridged and cold under his claw." Don't build a list of adjectives with the key fact held back to the end.
  - Separate sentences must still flow with connectors and his attitude. Short sentences with no links are the rejected point-after-point run.

## 3. Reveal things in the order he notices them, with his reaction in the same sentence

- **When:** something big, new or frightening comes into view (a tail, a bone, a skeleton, his reflection).
- **Shadow Slave does:**
  - "He noticed" sits in an ordinary sentence, with the reaction in the same sentence: "Cold shivers ran down Sunny's back as he noticed human bones littering the ground."
  - The look, the find and the reaction stay together: "He quickly found the rune describing his Aspect… and, finally, lost his composure."
- **We did:**
  - We made the look its own drumroll paragraph ("Luke looked round.").
  - We wrote "There was X." and then repeated X in a fragment with adjectives ("There was a tail. A long, thin, pale tail, and it was coming out of him.").
  - We held the thing back as a teaser at the end of a paragraph ("and, just past the edge of the light, something pale.").
  - We wrote size lists with no sign of him in them, and put the scariest fact inside a modifier ("running round behind the broken shell").
- **Do instead:**
  - Name the thing once, in a full sentence tied to his noticing, with his body reaction attached.
  - Give the fact that connects it to him (it is wrapped round his own shell, it is coming out of him) a clause of its own.
  - No suspense paragraph made of one look, no noun followed by an adjective fragment, no teaser at the end of a paragraph.
  - A blurt can follow only at a real peak (rule 12). Many reveals need no thought at all.
  - Let a big thing unfold through what he does (he follows the bone along and it keeps going), not "he saw that it was X" plus a list. Shadow Slave: "Sunny looked up and down, noticing a long chain winding up the road". No inverted literary order ("lay a skull").
  - Put the cause on the page before the reaction. He has to notice something (hard, pointed fingertips) before he snatches his hand back. A flinch with nothing before it is a reaction to nothing. Shadow Slave: the whip cracks first, then "He stumbled".
  - No stock body-feeling cliché ("his stomach dropped", "his heart sank") in front of a reveal. Show the thing, and let the reaction come with it or after it. Shadow Slave ties the reaction to the noticing in the same sentence: "as he noticed human bones littering the ground".
  - At a shocking find on his own body, his second check or denial comes before the narration names the thing (rule 9): he holds the hand to his chest, hopes he got it wrong, looks again, and blurts. The narrator doesn't catalogue it calmly first.

## 4. Paragraph endings: no landing lines

- **When:** you are writing the last sentence of any paragraph.
- **Shadow Slave does:**
  - Most paragraphs end mid-flow, on a plain action with what he is concentrating on, a consequence, or his reason: "Sunny silently shook his head and concentrated on not falling again."
  - Its few short closers are his own hedge, in his words, attached to reasoning ("A powerful Aspect, at least."). They are never an image, a summary or a neat cadence.
- **We did:**
  - three-word list fragments ("Knees, wrists, chest.")
  - short action tags ("He scraped faster.")
  - balanced images that repeat a verb ("and the beam of light stayed on the floor and the cave stayed where it was.")
  - placed hindsight lines ("He had been kicking and squeaking and laughing in here for hours.")
  - a closing shot of him staring into the dark ("Then he crouched there, making himself as small as he could, and stared at the darkness behind the skull.")
- **Do instead:**
  - Fold a short closing action into the sentence that carries the feeling or the consequence, without breaking rule 2.
  - End most paragraphs on an action or a fact that leads somewhere.
  - Say a dangerous hindsight fact from his side, with his attitude in the wording, inside his reasoning.
  - End a tense scene on a plain action plus what he is focused on or trying to do, in one sentence. Not a camera shot.
  - Allow at most one short closing line per scene, and only as his own hedge or a plain fact.
  - Don't close a beat on a tidy statement of a decision ("He decided to believe that, at least for now."). Close on a plain action that fits (so he got up). Shadow Slave closes on what he does: "Sunny silently shook his head and concentrated on not falling again."
  - When a scare resolves, close on how he feels about himself, not on a neat logic verdict ("A dream couldn't run out of air"). His feeling never trails after the action as a tag ("..., feeling a bit stupid about all the screaming"); if it goes in, it leads and the plain action ends the sentence ("Feeling a bit stupid about all the screaming, he lay there and waited for his heart to calm down"; example, don't reuse). A leading participle is one option, not a template. Shadow Slave leads with his state: "Speechless, Sunny stared at the runes".

## 5. Measure the strange thing against his normal

- **When:** he wakes up somewhere wrong, his body works better or worse than he expects, or he meets something for the first time.
- **Shadow Slave does:** one plain word for his state, then a "True... / Usually..." comparison with what he knows is normal. It is written as narration that turns into his reasoning: "Sunny was more bewildered than panicked. True, these circumstances were not like what the First Nightmares were supposed to be."
- **We did:**
  - We logged one sense after another, or repeated actions, with no attitude:
    - "It was dark, darker than the ward had ever been" (restate-and-intensify, with nothing of him in it).
    - "and the stale air didn't seem to be running out after all" (a narrator summary of a test instead of the test).
  - Or we made the comparison with no attitude to the gap: "When his arms grew tired he stopped to rest, braced for the heavy kind of exhaustion... Instead, the ache faded."
- **Do instead:**
  - Name his state in one plain word.
  - Set his old body or old life against now in one sentence, and let his attitude to the gap (bewildered, suspicious, delighted) come through in it.
  - Keep it to one comparison. A "tonight" contrast with a punchline is a built mini-essay, which the author rejected.
  - Vary the connector ("Usually" is capped in the tics list).
  - When something feels different, name the concrete thing that normally happened instead (a breath that deep usually ended in a coughing fit). Shadow Slave names the normal concretely: "Usually, freshly chosen aspirants would find themselves in a scenario that presented them with a fair amount of agency".
  - Show an unusual sensation through something he does to test it (he blinked three times to be sure his eyes were open). Never an "X, more X than ever" intensifier. Shadow Slave shows his attention through an action: "Sunny turned his head slightly, listening."
  - When something impossible-good happens (his lungs work, nothing hurts), he tests or repeats it before the narration moves on (he tried a second time and a third, and the air kept coming). Don't just report that it worked. Shadow Slave has him stare again at what he can't believe: "Speechless, Sunny stared at the runes".
  - In a discovery beat (dark, no monitor, walls), keep his head in it: one comparison of feelings ("more confused than scared") or one live question in the narration ("Where was the monitor?"), not only a list of what he finds. The comparison comes after the finds that cause it, never as the paragraph's opening verdict, and it must not contradict the fear named just before it. Shadow Slave names his state only after the chain, the slaves and the horsemen are on the page: "Sunny was more bewildered than panicked."
  - When his old body would have punished something (tiredness, a deep breath), say what he waits for in his own words ("waited for the bad part", "that kind of tired") and show his doubt in what he does next ("He flexed his arms in the dark", plus his doubt in his own words). Not "He was bewildered when the ache faded". Shadow Slave shows attention through an action, not a label: "Sunny turned his head slightly, listening."

## 6. Name feelings plainly, once, with no hedges or emphasis

- **When:** he feels something unexpected, gets startled, or reacts to a realisation.
- **Shadow Slave does:** a plain feeling word stated with confidence in the narration, often weighed against another feeling or carried by "really". The point is made once.
  - "However you judged it, things were really bad."
  - "Sunny was more bewildered than panicked."
- **We did:** hedges, emphasis clauses and dry understatement.
  - "his chest felt so light that for a moment it actually scared him"
  - "because morphine had never done this for him, and on a good night it only blurred the pain"
  - "That left one other explanation, and he didn't like it."
- **Do instead:**
  - State one plain word (scared, bewildered, irked, furious) straight, in the narration.
  - For a sensation in his own body, give him a stance toward it (he doesn't trust it, he waits for the catch), not a generic word: "his chest felt so light that he didn't trust it", not "so light that it confused him" (example; find the stance that fits each time, don't reuse "trust it"). Never the frame "He was [feeling] when [event]". Shadow Slave gives an attitude, not a mood: "Sunny watched him go with well-concealed malice."
  - Cut "for a moment", "actually", "not once" and "at all".
  - Make each reasoning step once, and don't add a clause that repeats the proof.
  - Name one emotion per beat at most.
  - Feeling labels belong in the narration, never in italic thoughts. "*That's actually amazing*" is rejected.
  - Size the feeling to what it means for him: a threat to his life gets fear, not mild unease.
  - At a panic peak, don't just label it ("he panicked"). Give the specific thought and the body response it is made of: "For a second all he could think was coffin, and his breath stuck in his throat." (example, don't reuse). Plain feeling words are for weighing calmer states. A body sign of fear (a caught breath) with no thought behind it is a stage direction; put the concrete thing he fears next to it.
  - But if an italic thought just said it (*A coffin. I'm in a coffin!*), don't paraphrase it in narration ("all he could think was that they had buried him alive"). Go straight to the body's reaction or the next concrete worry. Shadow Slave follows a thought with what it does to him: "As soon as this thought appeared in his mind, he lost the rhythm of his steps and stumbled".
  - In panic, his leap is a certainty, the way a scared person jumps to it: "They must have thought he was dead and shut him in a box". A conditional ("If they had shut him in a box...") reads as calm analysis. Shadow Slave's threat is stated flat: "The weakling will be dead by sunrise anyway."
  - A later scare whose cause he can't see (waking in the dark again) gets its concrete thought too, not just body signs (breath stuck, groping). When the cause was just shown on the page (the skull), a body reaction alone is fine ("Every scale on him went flat.").
  - When he panics, put the specific thing he fears will happen on the page, in his terms (the air in the box would run out sooner or later), so the stakes are clear and a later beat can pay it off. Shadow Slave names the concrete outcome and when: "The weakling will be dead by sunrise anyway."

## 7. Plain words, not writerly turns

- **When:** you are describing a condition, a sensation, a startle, a calming moment or a fear coming back.
- **Shadow Slave does:** it states a condition as a fact with its cause, then what he does about it. It never personifies the condition: "Due to his thin body and small stature, both caused by malnourishment, Sunny was often mistaken for someone younger."
- **We did:**
  - "It lived in his knees and his wrists and sat on his ribs like it owned them"
  - "it shocked him quiet for a moment"
  - "He grabbed onto that and held on until his heart calmed down."
  - "for a second he was back in the coffin and couldn't breathe"
- **Do instead:**
  - Say it as a plain fact with its cause, and give his practical attitude to it.
  - Show a startle with a plain word or a slip in his body (he stumbles, loses his rhythm).
  - No personified pain, no figurative "back in", no images of clinging to an idea. That includes cute actions given to an abstract thing ("the pain always woke up before he did"). State a habitual feeling or routine literally, with its history (for as long as he could remember, the pain was there before he was properly awake), and keep what he waits for exact ("waited for it to start", not "waited for that to change"). Shadow Slave states a recurring fact literally: "Sunny was often mistaken for someone younger."
  - A habit gets his own reason, so the reader sees what it means to him: he checked his joints every morning so he would know how bad the day was going to be. Shadow Slave gives a habit its purpose: "Usually, he didn't hesitate to use it to his advantage". Not a flat list of joints.
  - When a habit comes with a list and a purpose, break at the natural pause: the fact, a colon, the list, then the purpose in its own sentence ("the pain had been there before he was properly awake: in his knees, in his wrists, heavy on his ribs. Every morning, he checked on it before he moved, so he would know..."). Don't chain all three with commas and "so". Shadow Slave sets the list off with a colon: "His wrists were the main source of agony:"
  - Swap stock phrases ("a trick of the light") for what this person would actually hope, in plain words (he hoped it would be gone). Shadow Slave's denial is plain too: "maybe just seeing things" (method only, don't reuse it).
  - Give a small action a motive in his own terms, not a neutral function word: he buries his face so he wouldn't have to hear himself, not "to muffle it". Shadow Slave: "concentrated on not falling again."

## 8. The narrator never winks, announces or explains

- **When:** you are about to add a sentence that frames his thought, comments on him, or announces a turn.
- **Shadow Slave does:**
  - The reasoning belongs to him ("Sunny was pretty sure that...").
  - Its rare free-standing lines are his own plain read of a real situation ("things were really bad"), not jokes about him.
  - Turns use plain time words: "Suddenly, a third voice joined the conversation from somewhere further back."
- **We did:**
  - "Well, it was a dream, and dreams were allowed to be weird." (a wry past-tense tag)
  - "Then he had it." (a drumroll)
  - "That was when his stomach cramped" (a storyteller's set-up)
  - "It was slow work." (a stage note with nothing of him in it)
- **Do instead:**
  - Give the excuse or belief to him as his own reasoning, slightly hopeful and self-serving, then go to the action.
  - Move to the next event with plain time words (A moment later, Then, and rarely Suddenly).
  - Open a paragraph of effort on his situation or attitude, not on a neutral summary.
  - A free-standing narration line may only be his plain read of how bad or good things are. It must never be a joke, a verdict on him, or a past-tense "That was X" tag.
  - Don't frame his belief with "he told himself" unless the reasoning it introduces is on the page in the same sentence. A bare "It was the dream, he told himself" adds nothing; write the reasoning itself (rule 1). The exception is denial after the evidence has turned against him: then "he told himself" is what marks it as his, and the narration must not state the belief as true (rule 1).

## 9. When he examines something wrong, show what he wants to be true

- **When:** after the first shock, he looks at something impossible about himself (a new limb, his reflection) or something that threatens his dream theory.
- **Shadow Slave does:** the fact and his effort to deny it share one sentence, and a rough, doubting question follows in the narration: "Speechless, Sunny stared at the runes, trying to convince himself that he was maybe just seeing things. Surely, he couldn't be that unlucky… right?"
- **We did:** camera lists with no sign of what he wants.
  - "They were hooked, and they grew out of the ends of his fingers where his nails should have been."
  - "He crept back. It was all neck and eyes..."
- **Do instead:**
  - Put his hope or his denial into the sentence where he examines the thing, as something he is doing (he holds the hand to his chest, hopes he got it wrong, checks again for the fingernails).
  - The denial or second check comes before the narration names the thing outright. Don't write "hooked claws" in a long explaining sentence and then add a reasoned question.
  - Then let one rough question in his own words come out of that mood, at most once a scene.
  - Use your own words. Don't reuse "trying to convince himself" or "Surely... right?".
  - Already right in chapter 1: "You didn't get cramps in dreams... did you?"

## 10. Failures that should be funny: the order of events does the joke

- **When:** a small failure or comedown (the tail follows him, a squeak instead of a roar, a crash landing), or a reaction that doesn't fit the situation, such as laughing while freezing.
- **Shadow Slave does:** the attempt and the failure are stated once each, with the concrete result, and one connector carries the irony. Nobody is told it is funny: "He stumbled, once again pulling on the chain and causing the shifty slave behind him to curse."
- **We did:**
  - The payoff was buried in an and-chain: "He tried again from lower down in his chest, and it cracked even higher, and the thing in the water... just stood there with its mouth open."
  - The narrator explained the joke: "which was ridiculous, because he didn't have a tail", rejected by the author.
  - A laugh came with no cost before it: "He lay there and laughed until he coughed."
- **Do instead:**
  - State the failure and end the sentence. Then give the result, or his stunned look, its own sentence.
  - If he reacts against the grain, give the cost first and turn on a hinge word (Still, but). The cause of the reaction must be stated in the same sentence or the one before: "It hurt, and his voice cracked into a squeak, but he was out of the box." A "Still, he laughed" that points at no stated cause is wrong. Shadow Slave's "Still, he was really thirsty." works because the thing it turns against is in the sentence before.
  - No ", which was...", no "of course" wink, no "because" clause explaining the joke.
  - Plain telling must not remove his reaction. A big comedown still gets his honest, plain reaction, as `fun-check.md` plans it. Model reaction (the author's line): *But what the hell is with that weak-looking body?*
  - Don't give the set-up before a funny reaction its own paragraph, and don't add a filler stage action before it ("took a deep breath"). Keep the set-up attached to the action, with his attitude in it (the reflection just stood there), so the blurt follows straight on. Shadow Slave keeps the find and the reaction in one line before the blurt: "He quickly found the rune describing his Aspect… and, finally, lost his composure."
  - Model sentence: "He scrambled backwards in a panic to get away from it, and it came with him, scraping over the stone wherever he went."

## 11. Needs: name them once, then the action

- **When:** hunger, thirst or cold overrides what he meant to do, pushes him into something odd, or gets him moving again after a low point.
- **Shadow Slave does:** a short, plain sentence of its own names the need as the reason his plan or pride lost, then moves straight on: "Still, he was really thirsty."
- **We did:** the need was never named, so the action looked random or simply happened to him.
  - "He sniffed it and then bit it anyway"
  - The opposite fault: the need put up front and the intention left as a flat stand-alone sentence after it ("He meant to have a look first."), with a clause explaining the joke ("drinking instead").
  - "A thin, squeaky whine kept leaking out of him... He only made himself get up when the cold crept back into him and his stomach cramped again."
- **Do instead:**
  - Name the need once, either as a plain state sentence ("He was really thirsty") or as one telling sign ("His stomach growled, so loud it echoed in the box."). Never both.
  - Then the action. Never explain the action afterwards.
  - No body part decides for him.
  - Keep the order he lives it: his intention, then the need that overrides it, joined in one thought, then the action (he meant to have a look first, but he was so thirsty, and then he was gulping). Shadow Slave keeps that order: the irritation first, then "Still, he was really thirsty."

## 12. Thoughts: aimed at the exact thing, raw, never built

- **When:** the first shock or the one big shock of a scene, or a moment when someone or something specific offends, annoys or wrongs him.
- **Shadow Slave does:**
  - Peaks get one loud thought aimed at the specific thing in front of him, so it could only be said in that moment. The shock is in the punctuation (?!) or in a swear or stammer. The narration sets it up, and nothing explains or repeats it afterwards.
    - "'What kind of a situation is this?!'"
    - "'What?! What the actual fuck?!'"
  - Between peaks, short sour or hostile thoughts aimed at a person or a situation that is treating him badly:
    - "'What are you looking at? You're not much older than me!'"
    - "'What a charming pair.'"
    - "'I don't know how, but I will watch you die first.'"
  - When things are bad, his thoughts sound like someone having a bad time: outraged, sulky, bitter.
- **We did:**
  - A generic blurt that would fit any event and used up a phrase the author's canon line needs later ("*What the hell...?*").
  - Caps for effect ("*I'm a DRAGON!*").
  - A callback joke ("*The old man's dragons ate KNIGHTS!*", rejected by the author).
  - Stacked denial ("*No, no. That is not mine… People don't have tails!*", rejected by the author).
- **Do instead:**
  - Write one blurt per peak, literally true to what he sees, rude if that fits.
  - Outside peaks, italics are only for a sour, petty or bitter reaction to something specific.
  - Never use italics for:
    - a calm question after every event (the rejected metronome)
    - a gushing win thought
    - wit while he is in danger or pain
    - narrating his own moves
  - No caps, no callbacks to stories, no built contrast, no stacked repeats.
  - When he is merely confused or searching, put the question in the narration in the past tense, not in another italic line.

## 13. Memories: one way in, plain past, a job to do now

- **When:** a memory comes up, including a loved one's words.
- **Shadow Slave does:** the memory comes in through one clause in the simple past and is put to work at once, either as evidence or as a method: "Remembering popular webtoons he read as a child, Sunny concentrated and thought about words like "status", "myself" and "information"."
- **We did:**
  - A chain of "had": "The last time he had heard the monitor, it had been slowing down... Lily had been sitting..."
  - Flashback grammar on a quote: "'You're okay, Lucky,' she had whispered."
  - A placed sentimental line: "He had pictured that face a hundred times, lying awake in the dark while the old man in the next bed told his stories."
- **Do instead:**
  - Use one entry phrase ("The last thing he remembered was...") and then the plain past.
  - Give a kind line its own paragraph with a plain tag. Never explain why it matters, and move on.
  - A memory needs a trigger in the present and a job: how to do something, what to expect, or the feeling he is having right now (the people he lost when he realises he died). Never use one for mood.

## 14. Every test or discovery has a reason he could say

- **When:** he touches, tries or tests something and finds out something about his body or surroundings.
- **Shadow Slave does:** the ordinary source of the idea comes first, then the action, in one flowing sentence. The discovery is reported plainly as the result. See the quote in rule 13, followed by "Indeed, as soon as he focused, shimmering runes appeared in the air in front of him."
- **We did:**
  - An action with no reason, then a stock freeze and a vague "wrong" before the detail: "He pressed his hands against the wall in front of him, and froze. His fingertips felt wrong..."
  - A test with an emphasis tag in a bare one-line paragraph: "He pulled his tail round in front of his face and bit down on it, hard." (Here the reason is fine, because the dream question before it supplies it. The fault is "hard" and the bare paragraph.)
- **Do instead:**
  - Give the reason in one clause from what he is thinking right now.
  - Skip the reason when the line before already makes it obvious, or when the test is one every reader knows (checking for a dream right after "You didn't get cramps in dreams... did you?"). Stating it ("People pinched themselves to check") explains the joke. Just have him do it. Shadow Slave never says why he listens: "Sunny turned his head slightly, listening."
  - Then the action, then the concrete find. No "froze", no "felt wrong". Name the thing.
  - When he uses a new body part for the first time, say what it took or felt like from the inside (opening them took a muscle across his shoulders that he had never had before), not "he found a muscle", which is the narrator reporting a discovery. Shadow Slave describes a new ability by how it works for him: "the meaning behind it was somehow clear".

## 15. Retries show how he is reacting

- **When:** a second attempt after a failure, or repeating an action because he won't accept the result.
- **Shadow Slave does:** the retry shows a change in effort or method: "Sunny hurriedly dismissed the runes, which were only visible to him, and tried to recover his balance."
- **We did:**
  - "when he tried again, the same thing happened"
  - "He yelped and let go, then bit down again, harder, until his eyes watered"
- **Do instead:** show what he changes (he hurries, concentrates, tries another way), or say once, plainly, that he refuses to accept the result. "Harder" by itself is choreography, not a person.

## 16. His attitude rides in one charged word, not in a quip

- **When:** he is annoyed during an action beat, or a small scare has just ended and he is recovering.
- **Shadow Slave does:** his own charged word or a plain feeling phrase sits inside the narration, and that is where the humour lives: "To Sunny's irritation, the asshole was really pretty, too."
- **We did:**
  - A neutral recovery with no attitude: "He grabbed onto that and held on until his heart calmed down."
  - In rejected drafts, a whole narrator quip sentence: "He had owned a tail for about half a day and he already hated it."
- **Do instead:**
  - Give him an honest attitude through one word of his inside a normal sentence. "the stupid tail" is right.
  - Never write a separate joke sentence or a wry past-tense tag.
  - Don't copy the "To X's irritation" frame.
  - The attitude must fit the stakes. After a real threat (the skeleton), fear comes first, not irritation or embarrassment.

## 17. Pain comes with its cause, in the moment

- **When:** he gets hurt, or remembers what his old body cost him.
- **Shadow Slave does:** the pain and its cause share one sentence, joined by a colon or a participle clause, in everyday words. Then it goes straight to what the pain makes him do: "His wrists were the main source of agony: badly hurt by the iron shackles, they sent a sharp pang of pain every time the freezing metal touched his broken skin."
- **We did:** a separate background sentence after the action ("Shouting always cost him a hot ache low in his chest that took an hour to fade.").
- **Do instead:** put the old cost inside the action sentence as what he is bracing for, then go to what happens.

## 18. A reaction the reader can't explain gets one line of background

- **When:** a short reaction fires and the reader really lacks the background to see why it hit him that way.
- **Shadow Slave does:** one narration sentence sets his usual life against now. "'Child? Child?!'" is followed by "Usually, he didn't hesitate to use it to his advantage, but now, for some reason, being called a child really irked him."
- **Do instead:**
  - Add one such sentence, and only when the reader lacks the fact.
  - First check whether the line before already supplies it. In chapter 1, "*Since when do I get hungry?*" already explains the grin, so adding a line there would spell it out.
  - Never explain a joke or an implication the reader can already work out (author rule: no spelling out).

## 19. Small wins: report them, don't celebrate them

- **When:** an attempt partly works.
- **Shadow Slave does:** it reports the success plainly in the narration and moves on: "Indeed, as soon as he focused, shimmering runes appeared in the air in front of him."
- **We did:** in chat fixes, a gushing thought and a smug verdict, both rejected by the author: "*I flew. I actually flew.*" / "and that still counted".
- **Do instead:**
  - Narrate the win plainly. His pleasure can show in one word or a plain feeling phrase in the narration, or say nothing.
  - No italic thought that celebrates it, and no verdict on whether it counts.
  - After a small win, show his reaction (it stung, but he lay there and laughed; he got up). Never add a clause that sums up the win ("but he had flown for half a second"): it is the "that still counted" verdict in another form. Shadow Slave reports the result and moves straight on: "Indeed, as soon as he focused, shimmering runes appeared in the air in front of him."

## 20. When he realises something, say so in one sentence

- **When:** something he sees overturns what he believed, and he now has enough to know it.
- **Shadow Slave does:** "Sunny realized that he was seeing the flow of time in reverse."
- **We did:** we described the evidence and ended on the clue like a punchline, while his old belief silently stayed in place ("...dark and crusted on the outside like old stone, and all of them were curved.").
- **Do instead:**
  - Once he knows, say it in one plain sentence, with no reasoning added after it.
  - This covers only his own conclusions. Story secrets stay hidden, and you never explain an implication for the reader.
  - This rule is for something he watches happen. When he deduces a fact about himself from clues (scales, claws, tail, a shell), use rule 1 instead: the pieces, then his own shocked thought. Never "he realised he had hatched out of an egg".

---

## Line checks before you finish a paragraph

The drafter runs these on every paragraph before moving on. The voice-match checker runs them on every paragraph and marks each pass or fail. They are the small slips the blind judges still found in the third chapter 1 test. Mark a check that doesn't fit the paragraph N/A and report only the fails, each with a replacement line. A fail is fixed by rewriting the line, never by cutting it. The Luke lines quoted here are examples of the fix, not lines to reuse.

1. **Discovery order.** Things happen in the order he finds them out: he blinks, bangs his head, finds the walls, then listens. Every "so" must follow from the clause before it ("banged his head, so he pushed out" doesn't). Shadow Slave has him look first, then find: "Sunny looked up and down, noticing a long chain winding up the road".
2. **Feeling after its cause.** A summary feeling ("more confused than scared") comes after the reader has seen what causes it, never as a paragraph opener, and it doesn't contradict the feeling just before it (rule 5). Shadow Slave: the chain and the slaves first, then "Sunny was more bewildered than panicked."
3. **"Kept doing", "again" and "still doing" only after the first time.** "Kept kicking" needs a kick earlier on the page. ("Still," as a hinge word is a different thing and is fine.) A breakthrough keeps its momentum: each action follows from the one before, in quick clauses ("He shoved, a piece of the wall came away, and..."). Shadow Slave: "once again pulling on the chain" comes after he has already pulled it down once.
4. **Panic leaps.** In panic his conclusion is a certainty ("They must have"), not a conditional ("If they had") (rule 6). Shadow Slave: "The weakling will be dead by sunrise anyway."
5. **Fear has its thought.** When fear hits and its cause isn't on the page (the dark, the box), the one concrete thing his mind jumps to sits beside the body sign, on a later scare too. When the cause was just shown, a body reaction alone is fine (rule 6). Shadow Slave: "Cold shivers ran down Sunny's back as he noticed human bones".
6. **Stance, not label.** A sensation in his own body gets his attitude to it (distrust, suspicion), not a generic word ("it confused him"), and never the frame "He was [feeling] when [event]" (rules 5 and 6). A plain state word placed after its causes ("more bewildered than panicked") is still fine. Shadow Slave: "with well-concealed malice".
7. **Denial is his.** Once the evidence is against a belief, it is his insistence ("he told himself", or a thought); the narration never states it as true (rule 1). Shadow Slave: "trying to convince himself" (method only; don't reuse it).
8. **One phrase, one meaning.** A phrase that already means something in the chapter ("the other explanation" = death) is never reused for something else. Name the new thing plainly. Shadow Slave keeps one label for one man all chapter: "The broad-shouldered man cast a look back."
9. **No stock idioms, no "the kind that..." tags.** "startled him into silence" becomes "startled him so much that he stopped". Don't hang "the kind that took an hour to fade" on a detail that already lands. Shadow Slave says it plainly: "he lost the rhythm of his steps and stumbled".
10. **Plain verbs in physical comedy.** Finite verbs in order, each with a clear subject: "he landed on his belly and slid", not "dropping him on his belly to slide". Shadow Slave: "The sun rose from the west, streaked across the sky and disappeared in the east."
11. **No dangling participles, anywhere.** A participle belongs to the subject of its sentence: "when he opened them, watering" leaves "watering" with no owner. Shadow Slave keeps its participle on its subject: "Without even glancing at the slaves, the older soldier pierced his younger colleague".
12. **Don't explain a test the reader knows.** He just does it, and the result comes in his casual words ("It stung like crazy"), with no tag that restates the verb ("It hurt, a sharp sting...") (rule 14). Shadow Slave never says why he listens: "Sunny turned his head slightly, listening."
13. **Recognition only from what he has.** He puts together what is in front of him; second-hand knowledge says what it adds up to, never "he knew that face". No wry qualifier after it (rule 1). Shadow Slave: "As the old policeman said, it created trials, not executions."
14. **Risky try, his logic.** He justifies it in his own confident, slightly flawed words ("Still,", "pretty sure"), not as a rule about how things ought to work (rule 1). Shadow Slave: "So Sunny was pretty sure that".
15. **Result before fallout.** When a test settles a big question, he says the result to himself in one plain sentence, and the grief or panic it causes follows straight on in the same paragraph (rule 1). Shadow Slave: "However you judged it, things were really bad."
16. **Break a habit, a list and a purpose apart.** Fact, colon, list; then the purpose in its own sentence (rule 7). Shadow Slave: "His wrists were the main source of agony:"
17. **Resolve on him.** A scare that resolves closes on how he feels about himself with a plain action, not on a tidy logic verdict, and the feeling never trails as a tag (rule 4). Shadow Slave: "Speechless, Sunny stared at the runes".

## Tics to watch (whole-chapter check)

Shadow Slave uses each of these once or twice in a whole chapter. Above these caps they become the rejected metronome:

- "Usually" / "True," comparisons (rules 5 and 18 together): at most 2
- "Suddenly": at most 1
- "Indeed": at most 1
- "Still,": at most 2
- "when... and" turn sentences: at most 2
- "he told himself": at most 1 (only for denial after the evidence, line check 7)
- "pretty sure": at most 2
- "trust it" / "not trusting it": at most 1
- "all he could think was": at most 1
- leading feeling participles ("Feeling a bit stupid..., he"): at most 2
- denial-plus-question beats (rule 9): at most 1 per scene
- short closing lines (rule 4): at most 1 per scene
- italic thoughts: no fixed number, but never after every event, and never calm questions

## Already right in chapter 1 (models, not faults)

- Chapter opening: one plain declarative ("Nothing hurt.").
- First quiet shock thought, on its own line, with nothing after it: *Am I... dead?*
- After a thought, a bare action: "He opened his eyes."
- Peak blurt: *A coffin. I'm in a coffin!*
- Approved need beat: "His stomach growled, so loud it echoed in the box." / *Since when do I get hungry?*
- The big shock: "When he finally did look, a face looked back up at him, and he jerked away so hard that he sat down."
- Need and action in one sentence: "It fell on the floor a short crawl away, so he dragged himself into it on his elbows and lay in the warm patch..."
- Need shown through one action: "kept licking the bare shell long after the taste was gone".
- A rough doubting question in the narration: "You didn't get cramps in dreams... did you?"
- Fear as a body reaction: "Every scale on him went flat."
- Plain step between beats: "He got up and wobbled towards it."
- Author's canon line, kept word for word: *But what the hell is with that weak-looking body?*

## Dropped from the 77

- Duplicates were merged into the 20 rules above.
- "Action first, reaction after; no leading participle" ("Gagging, he wiped...") was dropped because it is wrong. Shadow Slave leads with participles itself ("Speechless, Sunny stared...", "Remembering popular webtoons...").
- The "keep this" findings became the list above instead of rules.
- The "honest attitude after a scare" rule was merged into rule 16 and limited to one charged word. On its own it would invite the narrator quips the author rejected.
