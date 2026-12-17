---
name: autopilot
description: Write several chapters in a row without the author watching (author, 2026-12-17). Use when the author says "write chapters N-M", "keep going" or "run for the next X chapters". Plans the batch, checks it isn't predictable, writes each chapter with write-chapter, notifies on each finished chapter, and stops to ask only for real taste calls.
---

# Autopilot: a run of chapters

The author wants Claude to keep writing chapters while they are away. They get a phone notification for each finished chapter, and a question only when a choice really needs a human's taste.

## Methods to use

Every method we've built is listed in `.claude/skills/autopilot/METHODS.md`. Read it at the start of every run and use every method that applies. When you invent a new test or method, add it there in the same turn.

## 1. Plan the batch before writing any of it

1. Read what `python3 tools/context.py <first chapter of the batch> --role planner` lists (STATE, the arc file, the master plan, secrets, the recent chapters, summaries of the rest; it works the same at chapter 1000), and the outlines that already exist. Check `python3 tools/make_summaries.py missing` prints nothing; write any missing summaries first (`make_summaries.py prompt NNNN`).
2. Write a short outline for every chapter in the batch (`outlines/NNNN.md`: the beats, plus a "Claude's calls" list), using the planners from write-chapter step 2b.
3. **Predictability test (blind readers, `.claude/skills/author-voice/blind-readers.md`).** Three agents read only what a real reader has: the list `python3 tools/context.py NNNN --role reader` prints (the book page, `plot/synopsis.md` after `---`; summaries of older chapters; the last ~5 chapters in full). They never see plot, bible or outline files. Use three reader types: a heavy reader of this genre, a casual fan who drops samey stories, and a cynic who likes to say "I called it". Each writes what they expect in the coming chapters and in the arc.
   A separate judge agent compares the guesses with the outlines and writes `reviews/plot/judge-…md` (`tools/workflows/plan-batch.js` before a batch; `tools/workflows/blind-readers.js` with `{upto, outlines}` for the mid-batch check): each beat, who guessed it, whether it was kept or changed, and why.
   - Two or more readers guessed a beat: change the beat or how it lands. If it's a fixed beat in the arc file, raise it as a taste call instead.
   - A guessed beat can stay when readers *want* it and the surprise is in how it happens. Write that reason down.
   - Every batch needs at least one turn that changes direction, not only rising stakes.
4. Run `.claude/skills/author-voice/plan-check.md` on the batch outlines and fix what it finds.
5. Commit the outlines (`batch NNNN-MMMM outlines`).
6. Send the author the batch plan, one line per chapter, by PushNotification and in chat, marked "FYI, writing starts now; reply to change direction". Don't wait for an answer.

## 2. Write each chapter

Each chapter goes through the full write-chapter pipeline, in order: `Workflow({scriptPath: 'tools/workflows/chapter.js', args: {num: 'NNNN'}})`, which records the gate itself. Then check the gate, export, send. Never start chapter N+1 before chapter N has passed the gate.

**Resume state.** Before each chapter and after each gate step, update the "Autopilot run" section of `STATE.md`: the batch range, the current chapter, the last finished step, and any open taste calls. A fresh chat picks up from there, never from memory.

After each chapter has passed the gate, been exported, had its bookkeeping done, been committed and been pushed:
- **PushNotification:** `Ch N "<title>" done. <one line of what happens>. <count> calls for you to check.`
- **SendUserFile:** `exports/NNNN.txt` and `exports/NNNN.numbered.txt` (status proactive).

**2b. Mid-batch check.** After the fifth chapter of a batch, and again at the end of every batch: run `tools/workflows/blind-readers.js` on the chapters written so far (reader mode: summaries plus the last ~5 in full), then run plan-check on the remaining outlines and the arc file. Fix outlines that no longer follow from what was actually written.

## 3. When to stop and ask the author

Ask only for a **taste call**: a choice where what readers enjoy decides it, the planners and checkers can't settle it, and a wrong answer would change many later chapters. These are:
- the first look of anything big and lasting: the system screen, the foster mother's first scene, a new major character
- anything that touches `bible/secrets.md` or the reveal order
- leaving a fixed beat in the arc file, or keeping a fixed beat the blind readers guessed
- needing something that looks like an idea on a rejected list
- putting anything from "Proposed by Claude, not yet confirmed" or "Decisions waiting on the author" (`STATE.md`) into a chapter as fact
- anything that changes a published chapter (CLAUDE.md warning rule)
- a broken gate or tool that can't be fixed without bypassing it

A line the checkers keep flipping is not a taste call. Pick the better version, ship it, and list the line in the chapter-done message. Everything else is Claude's call too: list it under "Claude's calls" in the outline and mention it in the chapter-done message.

**How to ask (author, 2026-12-17: "don't ask me if I tell you stuff", but "notify me when you genuinely don't know"):**
1. Write the question in `STATE.md` under "Decisions waiting on the author": the situation in 2 lines, 2-3 options with what each leads to, and Claude's recommendation first.
2. PushNotification, under 200 characters: `Need you: <question>. Going with <X> unless you say otherwise. Options in chat.`
3. Post the options in chat.
4. **Keep going with the recommended option.** Mark it "provisional (taste call)" in the outline and in STATE. If the author picks something else later, rewrite the chapters it touched (they aren't published yet) before writing more.

## 4. Limits

- **Scale (author, 2026-12-17: "all these tools should work even if there are 1000 chapters before this").** Never list or read "every chapter": use `tools/chapters.py` to find chapters and `tools/context.py` for what to read. A new arc starts with `Arc: NN` in its first outline (or `arc` in the workflow args), a new `state/arc-NN.json` and a new `chapters/arc-NN/` folder; at an arc's end write `_arc.md` and tag `end-arc-NN`.

- A batch is at most 10 chapters. At the end of every batch, send a summary: what happened, the calls made, the flags, and the result of the mid-batch check. Then stop until the author says go.
- If the author criticises anything during a run, apply write-chapter step 9 in that same turn, before the next pipeline step. A later chapter that already exists gets the same fix.
- Published chapters stay frozen (CLAUDE.md).
