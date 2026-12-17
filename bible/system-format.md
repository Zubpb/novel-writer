# System text: the house format

> **Window decision (author asked for "more of a window", 2026-12-17; Claude's call, rendered at phone width in `reviews/format/window-options.png`):** a full box (╔═╗ ║) breaks on phones, because proportional fonts misalign the right edge and narrow screens wrap it. Use a **half-window** instead:
> - a full or partial sheet sits between two bars of 14 `━` (U+2501), each bar on its own line, with nothing on the sides;
> - one-line notices use Webnovel-style lenticular brackets: `【EXP +80】`, `【Climbing: 2】`, `【Bite: 2】`, `【Level 15】`. Readers of translated novels on Webnovel know this look.
>
> This overrides every `[...]` notice and every unframed sheet below. The engine, `check_numbers.py`, `sysfmt.py`, the export and the lint must use it (see "Implementation to do").
