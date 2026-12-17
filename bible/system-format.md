# System text: the house format

> **Window decision (author asked for "more of a window", 2026-12-17; Claude's call, rendered at phone width in `reviews/format/window-options.png`):** a full box (╔═╗ ║) breaks on phones, because proportional fonts misalign the right edge and narrow screens wrap it. Use a **half-window** instead:
> - a full or partial sheet sits between two bars of 14 `━` (U+2501), each bar on its own line, with nothing on the sides;
> - one-line notices use Webnovel-style lenticular brackets: `【EXP +80】`, `【Climbing: 2】`, `【Bite: 2】`, `【Level 15】`. Readers of translated novels on Webnovel know this look.
>
> **Empty and unreadable fields (author, 2026-12-17: "unreadable should probably be like -- or something good"):** an empty field (Name, Class, Level, Storage) shows `--`, so it never looks like a bug. Race shows `???` (Claude's call), because the system tries to read it and fails, which is the hook. Phone readers know `???` as "hidden", and it marks the mystery. This replaces "Unreadable" everywhere.
>
> **Word count (author, 2026-12-17):** system text doesn't count toward the 1,500-2,000 target, because readers scroll past it. Use `python3 tools/wordcount.py <chapter>`.
>
> This overrides every `[...]` notice and every unframed sheet below. The engine, `check_numbers.py`, `sysfmt.py`, the export and the lint must use it (see "Implementation to do").
