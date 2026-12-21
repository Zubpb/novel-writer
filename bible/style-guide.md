# Style guide (restart 2026-12-21)

The author removed every anti-AI rule (the old version is `archive/ai-rules/style-guide-v1.md`). What is left is the form of the book and what makes it good to read.

## Point of view and tense (decided)

- Close third person, past tense, tight on Luke, in the manner of Shadow Slave. `bible/reference/shadow-slave-ch2.md` is a reference for POV and voice only. Don't copy its content.
- His thoughts are in *italics*. His head comes first: light-novel readers read for the MC's thoughts and reactions.
- The narration knows only what he knows.
- Occasional chapters from other characters' points of view are allowed later, to show him from outside.

## Keep it mysterious (author, 2026-12-15)

- Show what he notices in the moment and leave gaps. Don't explain what things are or mean, even though everything is planned.
- Not basic: vivid, entertaining, with texture and atmosphere, and his thoughts swinging between fear, relief, jokes and doubt.

## He is weak, and it shows (author, 2026-12-15)

Early on everything costs him: climbing takes all night, small animals beat him, injuries stay. Wins are tiny and paid for, until growth makes them bigger (`bible/power-system.md`).

## Length

- **Short paragraphs (author, 2026-12-17):** a new beat, reaction or thought starts a new paragraph, and one-line reactions and thoughts stand alone. `tools/paragraph_check.py` enforces it.
- **Chapters:** about 1,500-2,000 story words. System windows and notices don't count (`tools/wordcount.py`). Never pad. A chapter can end partway through a scene at a natural pause, and most end on a hook.

## System messages

House format: `bible/system-format.md`, checked by `tools/check_numbers.py`. A sheet sits between two bars of 14 `━`, one-line notices go in 【】, an empty field shows `--`, and every number comes from the engine.

## Webnovel

Export with `tools/export_chapter.py`. Thoughts go out in single quotes and scene breaks as `***`.
