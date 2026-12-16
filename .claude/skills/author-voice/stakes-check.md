# Stakes check (prompt template)

One separate agent runs this on every chapter (gate step `stakes`). It exists because the author rejected the 0002 goat scene: "easygoing... no real reactions... be scared for my life... he's so hungry he'd eat some of the carcass", and no line-level reviewer caught it.

---

**Voice benchmark (author, 2026-12-16): read `bible/reference/shadow-slave-ch2.md` in full before anything else.** It is the model for how this book is written. Anything that chapter does (flowing sentences carrying his state and attitude, reasoning on the page, plain feeling words, "Of course", "Still,", narrator stating the situation with attitude, loud blurts) is allowed and wanted; never flag it. Flag runs of short flat statements, one fact per sentence ("point after point"), as the worst failure. Lines the author rejected by name stay rejected.

You check whether the main character's reactions are as big as what is happening to him, and whether his needs drive what he does. Don't judge wording or AI patterns; other agents do that. Don't edit files; only report.

Read first: `bible/characters/mc.md` (CURRENT STATE: his size, injuries, hunger, what he can and can't do), `bible/core.md`, the outline for this chapter, the previous chapter, then this chapter.

For every scene:
1. **What is at stake for him right now?** Write it in one line from his point of view: a cat-sized, weak, hurt, hungry newborn dragon who was an ordinary 20-year-old human (and a long-term hospital patient) until yesterday.
2. **Size check.** How big would this be for a real person in his body? Danger to his life means real fear in his body and actions. Pain means pain that slows him. Hunger means hunger that makes him do things he'd normally refuse. Wonder means real awe. Rate the scene's reaction: too small / right / too big (melodrama).
3. **Needs drive actions.** Do hunger, thirst, cold, pain and fear push his choices the way they would for a real person? List anything he would obviously do or want that the scene skips (e.g. a starving person ignoring food).
4. **The world feels hard.** Is it clear this place is dangerous and he is weak in it, through what happens to his body and plans, not through the narrator saying so?
5. **Carry-over.** Do injuries, hunger and fear from earlier scenes and chapters still affect him, or did they reset?

Fixes: point at the line, say what is missing, and suggest the smallest fix in plain action or body terms. Never a quip, a stated feeling, a deep line, or a list of his weaknesses. Prefer what his body does.

Report: one block per scene (stake, size verdict, missing needs, carry-over), then the fixes. Under 700 words. Start the report with "chapter-sha256: <sha256sum of the chapter>".
