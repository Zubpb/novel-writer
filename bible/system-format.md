# System text: the house format

> **Small numbers with decimals (author, 2026-12-21; this overrides the ×100 whole-number display):** "I like the EXP and numbers to be smaller and maybe even decimals at the start, so when we go up in later chapters it's not like 18381983321 EXP gained." Every value shows at engine scale ÷ 100 for EXP, and as the engine value for stats, with two decimals: `Strength: 1.50`, `EXP: 1.55`, `【EXP +1.50】`, `【EXP +0.01】`. An untrained adult reads 10.00. Display only: the math doesn't change.
>
> **Window decision (author asked for "more of a window", 2026-12-17; Claude's call, rendered at phone width in `reviews/format/window-options.png`):** a full box (╔═╗ ║) breaks on phones, because proportional fonts misalign the right edge and narrow screens wrap it. Use a **half-window** instead:
> - a full or partial sheet sits between two bars of 14 `━` (U+2501), each bar on its own line, with nothing on the sides;
> - one-line notices use Webnovel-style lenticular brackets: `【EXP +0.80】`, `【Climbing Lv. 2】`, `【Bite Lv. 2】`, `【Level 15】`. Readers of translated novels on Webnovel know this look.
>
> **Skills heading (author, 2026-12-17: "that's fine if it's down beneath a skill: tab"):** in a window, the skill lines sit under a heading line `Skills:` (nothing after the colon), the first line of the skill group. No skills, no heading. A partial sheet that shows any skill line keeps the heading above it. `Skills:` is valid only there: a skill line without it fails, and `Skills:` outside a window fails.
>
> **Skill ranks with "Lv." (author, 2026-12-17: "it makes more sense with lvl"):** a skill or combo is `Name Lv. N` everywhere, on the sheet (`Climbing Lv. 2`) and in its notice (`【Climbing Lv. 2】`). The skill the system can't name is `??? Lv. 1`, the same `???` as his Race. EXP and a human's level notice don't change (`【EXP +0.80】`, `【Level 15】`). The old `Climbing: 2` and `【: 1】` shapes fail.
>
> **Combo name (2026-12-17):** the author called "Hold Fast" mid and leaves skill names to Claude. Bite + Climbing is now **Clinging Bite** (`tools/game/data/combos.json`).
>
> **Empty and unreadable fields (author, 2026-12-17: "unreadable should probably be like -- or something good"):** an empty field (Name, Class, Level, Storage) shows `--`, so it never looks like a bug. Race shows `???` (Claude's call), because the system tries to read it and fails, which is the hook. Phone readers know `???` as "hidden", and it marks the mystery. This replaces "Unreadable" everywhere.
>
> **Word count (author, 2026-12-17):** system text doesn't count toward the 1,500-2,000 target, because readers scroll past it. Use `python3 tools/wordcount.py <chapter>`.
>
> These decisions override anything older. The body below was restored (an earlier commit had dropped it by mistake) and brought in line with them on 2026-12-17; every sheet and notice in it is printed by the engine. The engine, `check_numbers.py`, `sysfmt.py`, the export, the lint and the word count all use it (section 9).

Status: **PROVISIONAL** (2026-12-17). Written from the draft spec after a phone-reader review and a consistency review, then updated for the half-window, `--`, `???` and the word-count decisions above. Taste calls are marked *(taste call, provisional)* and listed in section 8 for the author to overrule.

This file replaces "System messages: format to be decided" in `style-guide.md`. Every number shown comes from `tools/game/cli.py` (`preview`, `log`, `sheet`), never from mental arithmetic.

## 0. The short version

- **Three markers, never mixed.** Thoughts are single curly quotes in the export, ‘like this’ (italics in the markdown). Speech is double quotes. The system is **lenticular brackets for notices** (`【EXP +0.80】`) and **a half-window for the sheet**: `Field: value` lines between two bars of 14 `━`. Nothing else in a chapter uses 【】 or ━, or starts a line with `Word:` and a number.
- **Notices flash, the sheet is read.** A notice is one 【】 line on its own. The sheet is a stack of plain lines between two bars that he calls up and reads, like a printout. The brackets tell the reader which is which without explanation.
- **Small numbers with two decimals (author, 2026-12-21).** Stats show the engine value with two decimals (`Strength: 3.40`; an untrained adult human reads `10.00`). EXP shows the engine's EXP ÷ 100 with two decimals (`EXP: 1.55`, `【EXP +1.50】`, a beetle's `【EXP +0.01】`), so late-game numbers stay readable instead of `18,381,983,321`. Level, Storage and skill ranks stay whole numbers. Every number gets commas from 1,000 (`1,234.50`). The whole-number ×100 display (`Strength: 3.40`, `【EXP +1.50】`) is retired and fails the checks.
- **One line per fact.** Short lines (under 30 characters), no tables, side borders, arrows, bold or alignment. The only frame is the two bars.
- **Empty fields show `--`, his race `???`** (author, 2026-12-17), so nothing looks like a bug and the mystery is marked.
- **The system never compares or cheers.** It shows the current value only. The "before" is his memory, in narration, at big moments only (3.5).
- **The number goes up, then the body proves it.** The first gain of each kind is followed by something physical he couldn't do before (3.6).
- **Narration hands over, the system speaks, he reacts.** The value he read is never typed out again in narration.

## 1. Research: what the best-loved system novels do

Sources: search-result snippets from r/litrpg and LitRPG forums (royalroad.com refused the fetcher; goodreads and litrpgreads were outside the allowed hosts), plus general knowledge of the genre (The Primal Hunter, Defiance of the Fall, He Who Fights With Monsters, Dungeon Crawler Carl, Azarinth Healer, Super Supportive, Webnovel "system" translations). Nothing is copied.

What readers say:
- Walls of stats get skipped, and too many make people drop a book. Full status screens rarely; single-line updates as they happen.
- Tables and boxes break on phones (they don't reflow). Plain lines read fine.
- Over a long series, blocks bloat. For a 1000+ chapter novel this is the main risk.

What the well-liked ones share:
- One fixed look per kind of message, so a reader learns it once and then reads it at a glance.
- Notifications short and on their own line; the reaction comes after.
- The full sheet is a moment, not routine.
- First appearances explained by the scene, not by a narrator paragraph.
- Webnovel translations use brackets because the platform strips styling. Full-width `【 】` reads as translated-Chinese; that was first a reason to use plain `[ ]`, then the author asked for "more of a window" and `【】` plus the bars won (the decisions at the top; phone render in `reviews/format/window-options.png`).

What fits our book (`power-system.md`, `system-math.md` 2.5): his system is a printout, not a game menu. No title, no side border (two bars only), no "Ding!", no "Congratulations", no "Status" heading. That restraint is our look, and it makes the empty fields hit harder: a `Name: --` stands out more on a plain list than in a decorated box.

## 2. Every kind of system text

"MD" is the chapter markdown; "Export" is `exports/NNNN.txt` as pasted into the Webnovel app. The two are identical for system lines. Values are examples.

General rules for every system line:
- Plain characters only: letters, digits, `: + , - .` and spaces, plus `【】` around a notice, `━` in the bars and `???` for his race and the nameless skill. No arrows, other box characters, emoji or other brackets.
- One space after a colon, none before, no trailing spaces.
- Stats and EXP have exactly two decimals, commas from 1,000: `0.80`, `12.50`, `3.40`, `1,234.50`. Level and Storage are whole numbers (`Level: 14`, `Storage: 0 of 16`). Skill ranks 1 to 10, written `Name Lv. N` (one space, `Lv.` with a capital L and a full stop, one space).
- Field and skill names exactly as `rules.json`, `skills.json` and `combos.json` spell them, Title Case.
- No markdown on or around a system line (no `*`, `_`, backticks, `>`, quotes). A notice in italics would export as ‘【EXP +0.80】’, a thought.
- Never inside speech or a thought. He doesn't quote the system aloud or in his head; he reacts to it.

### 2.1 EXP notice

When: after an eat or kill that gave at least 1 engine EXP (`【EXP +0.01】` on the page). Zero gives nothing: `【EXP +0.00】` is never shown (the silence is the joke in 0005).

```
【EXP +0.80】
```
Large: `【EXP +1,250.00】`. Never the old whole number (`【EXP +80】`), one decimal (`【EXP +0.8】`), `[+0.80 EXP]`, `[EXP: +0.80]`, `[EXP + 0.80]`, `[Gained 0.80 EXP]`.

### 2.2 Skill or combo noticed (rank 1) or ranked up

The line is exactly the sheet line, in brackets.

```
【Climbing Lv. 1】
【Bite Lv. 2】
【Clinging Bite Lv. 1】
```
- A combo looks exactly like a skill. The reader learns it's a combo from the scene (it lands the moment two things he was doing become one move). No `[Combo: ...]`, no `[New skill: ...]`, no `+`.
- **The nameless skill `【??? Lv. 1】`** never debuts as a notice: in a flash it reads as a glitch with nothing to anchor it, and readers who skim a flash go to the comments to say so. Its first appearance is on a **full sheet**, where the pattern is right there on screen: the `??? Lv. 1` line sits under `Skills:`, a few lines below `Name: --` and `Race: ???`, and he links the missing names. The narration says it plainly once, in his voice (the system couldn't name the skill any more than it could name him). Only after that may `【??? Lv. 2】` appear as a notice. If the engine gives the skill as a notice first, leave that notice off the page (allowed: `check_numbers.py` accepts omitted notices) and show it on the next full sheet.

### 2.3 Stage change / molt

**No notice.** The engine emits none and `check_numbers.py` fails any 【】 line starting with stage, molt or evolution. A molt shows only as his body (itch, flaking, loose teeth, the new claw), the sheet with `--` stat lines during the window (2.4b), and the stat lines back, all higher (2.5).

### 2.4 The full sheet (his)

Order and grouping are fixed by `render_sheet`: top bar, six head lines, empty line, five stat lines, empty line, the heading `Skills:` and then skills and combos as `Name Lv. N` in the order he got them, bottom bar. No skills, no `Skills:` line and no third group. An empty field shows `--`. Every sheet below is printed by the engine (`python3 tools/stats.py sheet --after NNNN`, `--only` for a partial one).

After 0004 (values from `system-math.md` 8; stats with two decimals, EXP ÷ 100):
```
━━━━━━━━━━━━━━
Name: --
Race: ???
Class: --
Level: --
EXP: 1.55
Storage: --

Strength: 2.70
Toughness: 2.94
Speed: 3.00
Endurance: 2.46
Senses: 6.00

Skills:
Climbing Lv. 1
━━━━━━━━━━━━━━
```
- Empty is `--`, never a bare colon, `-`, `[blank]` or `N/A`. His Race is `???`. The emptiness is still the clue.
- His `EXP:` never has `of ...`. His `Storage:` is always `--`.
- **Four `--` head fields look like a failed load on first read.** So the first time he reads the full sheet (0004/0005), he stops on **Name** and **Level** by name in the narration. Readers forgive Class and Storage once those two are explained. (0005's planned four-line stop must include these two.)

**2.4b During a molt window** (end of 0010): the five stat lines show `--`.
```
━━━━━━━━━━━━━━
Name: --
Race: ???
Class: --
Level: --
EXP: 3.48
Storage: --

Strength: --
Toughness: --
Speed: --
Endurance: --
Senses: --

Skills:
Climbing Lv. 2
Bite Lv. 2
Clinging Bite Lv. 1
━━━━━━━━━━━━━━
```

### 2.5 A partial sheet (only the lines his eyes go to)

The system always shows him the whole sheet. Showing part of it is a narration choice: the page prints only the lines he looks at, so the lead-in says where he looked ("straight to whatever had moved", "he went to Strength first"). The partial block keeps the sheet's order and is one group, unless it spans head and stat lines (then keep the sheet's empty line).

```
━━━━━━━━━━━━━━
Strength: 3.40
Toughness: 3.43
Endurance: 3.01
━━━━━━━━━━━━━━
```
- Current values only. No old value, no arrow, no `(+0.64)`. Change is shown by his memory (3.5).
- Usual partial blocks: the stat lines that moved after a meal; `EXP:` alone; one skill line (under its `Skills:` heading); the five stat lines coming back after a molt.
- A partial block with any skill line keeps `Skills:` above them (`python3 tools/stats.py sheet --after 0003 --only Climbing` prints it):
```
━━━━━━━━━━━━━━
Skills:
Climbing Lv. 1
━━━━━━━━━━━━━━
```

### 2.6 Another person's sheet (humans)

He reads a person by looking at them and concentrating. That's perception, not interaction: "Interaction means changing the system's state ... Looking is perception." (`system-math.md` 2.5). This is how a sheet reaches him despite `power-system.md`'s "he cannot interact with it at all". Beasts and dragons never have a sheet.

Full (first close read of a person who matters):
```
━━━━━━━━━━━━━━
Name: Bren Hollis
Race: Human
Class: Hunter
Level: 14
EXP: 219.00 of 225.00
Storage: 0 of 16

Strength: 38.00
Toughness: 34.50
Speed: 41.50
Endurance: 34.50
Senses: 41.50

Skills:
Tracking Lv. 5
Spear Lv. 5
Lunge Lv. 5
Snare Lv. 4
━━━━━━━━━━━━━━
```
(Name invented for the example only; not canon.)

Short (anyone after the first read, crowds, minor people): Name, Class, Level only.
```
━━━━━━━━━━━━━━
Name: Bren Hollis
Class: Hunter
Level: 14
━━━━━━━━━━━━━━
```
- Human EXP always `X of Y`. That line is the most satisfying one in the format: the reader sees how close the person is. Storage shows `used of slots` from level 1, `--` at level 0; Class `--` at level 0; `Level: 0` shown.
- Every person whose sheet appears must be in `people.json` first, minor people included.
- A crowd: at most three short sheets, then narration sums up the rest in words using engine numbers.

### 2.7 A human's level-up

He never sees another person's notices (`system-math.md` 2.5). He sees the level-up by reading the person again, as a partial sheet:
```
━━━━━━━━━━━━━━
Level: 15
EXP: 0.74 of 256.00
━━━━━━━━━━━━━━
```
`【Level 15】` appears only in a chapter told from that human's point of view. Never `[Level Up!]`, `【Level: 15】`, `[Level 14 -> 15]`. (`system-math.md` section 8's heart-eater row matches.)

### 2.8 Inventory, storage, items

- His hoard is never system text: no `[Item obtained]`, no `[Marmot x1]`, no lists. Items are narration; the engine tracks them (`cli.py hoard`).
- His `Storage:` line is always `--`.
- Human storage shows only as the count, `Storage: 3 of 16`. He can't see contents. A thing pulled from storage is narration of what he sees.
- A storage list in a human-POV chapter is a new kind, designed when needed, not improvised.

### 2.9 Empty fields (for planners; tables never go in a chapter)

| Field | Him | A human |
|---|---|---|
| `Name:` | always `--` | filled |
| `Race:` | `???` | `Human` |
| `Class:` | always `--` | `--` at level 0, else filled |
| `Level:` | always `--` | a number, `0` included |
| `EXP:` | number, nothing after | `X of Y` |
| `Storage:` | always `--` | `--` at level 0, else `X of Y` |
| stats | `--` only in a molt window | always filled |
| skill name | `???` (`??? Lv. 1`) when no human action fits, the same `???` as his Race, because the pattern is the clue | always filled |

## 3. Placement rules

### 3.1 Own lines, empty lines around

- Every notice is its own paragraph: an empty line before and after. Never inside a sentence, never at the end of a narration line.
- Every sheet is a window: an empty line before the top bar and after the bottom bar; one field per line inside; a full sheet keeps its two group-separating empty lines, and a partial one that spans groups keeps the empty line between them.
- Nothing else in a block: no narration, no thought, no "...".

### 3.2 The export must keep the lines

Done (2026-12-17): `export_chapter.py` keeps every system line on its own line, the bars and the empty lines inside a window included, and refuses a paragraph that mixes system lines and story text (tested in `tools/test_sysfmt.py`).

**Paste test before 0004 is published** (manual, a blocker in `STATE.md`): paste the export of a chapter with a full sheet into a Webnovel draft and look at it on a phone. Check two things:
1. **Line breaks:** each sheet line on its own line. If single newlines get joined, switch system paragraphs to `"\n\n"` in the export.
2. **Grouping:** the empty lines between head, stats and skills survive. Webnovel may collapse runs of empty lines and space every paragraph evenly, which merges the three groups into one 13-line wall. If so, try a spacer line holding a single non-breaking space (U+00A0). If that also collapses, accept one group and keep full sheets short (head and stats only at routine reads; skills on their own partial block).

### 3.3 How many in a row

- Default: one notice, then at least one beat of his reaction or action, then the next (`system-math.md` 2.5).
- Exception: two or three notices from **one event** may stand together, in the engine's order (an eat that gives `【EXP +0.12】` and `【Bite Lv. 2】`; a human's `【Level 15】` plus a class skill, in that human's POV). Never more than three. `system-math.md` 2.5 gets this exception written in (section 9).
- A notice is never directly next to a sheet block. He reacts to the flash first, then calls up the sheet.
- Between two sheet blocks: at least one narration paragraph of three or more lines, so two blocks never share one phone screen.
- Notices land after their physical cause (`【Bite Lv. 2】` as the hawk tears free, not before). The beat after can be "he had no attention for it".
- Per chapter: a full sheet at most every 2-3 chapters, plus at every molt. At most two blocks of his sheet in one chapter.
- **Before a molt's return sheet**, a full sheet must have appeared within the previous 5 chapters, so a reader can scroll back and compare.

### 3.4 Hand-over

- The paragraph before says how it reached him: it appeared by itself (notice) or he called it up / looked at a person (sheet). For a partial sheet, it also says which lines he went to.
- A whole sentence in his voice, ending in a full stop. No "The screen read:" stubs, no colon-ended lead-ins.
- A notice can land right after the action that caused it with no lead-in: that's what "appears by itself" looks like.

### 3.5 Hand-back, and the old value

- The next paragraph is his reaction or what he does. Never type the shown value again in that scene.
- He may name a field in narration, capitalised as on the sheet ("Strength had moved"), so the reader links the two.
- **The old value, in his memory, only at big gains:** the first gain of a kind, a jump of about a fifth or more, and molts. Not after routine gains: a "that morning it had said..." after every meal becomes the callback habit `author-voice` bans.
- When he does remember, **one memory line covers all the moved stats** in the block ("Every one of them had been under three hundred that morning"), so the reader isn't left with one before/after and two unexplained numbers.
- It's plausible because he does track these numbers by heart (twenty years of reading test results). It must be a value the engine really showed him (`cli.py sheet --after`), and in words or a rough figure, not a new system-looking line.
- No sums on the shown numbers in narration ("half of what it said now", "nearly twice that"). Rough comparisons in words only, and only when he'd make them.

### 3.6 The number goes up, then the body proves it

The first gain of each new kind gets a reaction that lands: something physical he couldn't do before, placed right after the block or within the next few paragraphs. First stat jump, first rank 3 of a skill, first return from a molt, first time a stat passes a material's hardness. The lift he failed, the rim he couldn't get over, the hide that stopped his teeth. Proof must use a failure the reader already saw, with the numbers from `cli.py` (hardness checks in `system-math.md` 5). One grudging reaction is a fine beat once; it can't be the pattern.

## 4. Readability

### 4.1 First time each kind appears: learnt from the scene

One concrete reaction per first appearance, never a narrator paragraph explaining the system.

| Kind | First | How the scene teaches it |
|---|---|---|
| EXP notice | 0004 at the goat | Right after the meal, nothing else around; he blinks, it's gone, he blames dizziness. Every LitRPG reader knows "EXP". |
| Full sheet, `--` fields | 0004 end / 0005 | He stops on Name and Level by name (2.4). He reads it like a blood-test printout. |
| "Only real growth counts" | 0005 beetle | The kill gives nothing; eating it gives `【EXP +0.01】`. |
| Skill rank notice | 0006 `【Climbing Lv. 2】` | `Climbing Lv. 1` was on the sheet in 0005, so the bracketed line reads as "that line went up". |
| Partial sheet | 0005 or 0009 | The lead-in says he looked for what moved. |
| Combo | 0010 `【Clinging Bite Lv. 1】` | Lands after the move where bite and grip become one. |
| `--` stat lines | 0010 end | He knows the old numbers; the lines are empty like his name. |
| Nameless skill | later (tail strike) | First on a full sheet, never as a notice (2.2). |
| Human sheet | arc end | The new parts are `of 225.00` and filled fields; the scene is about the size of the numbers. |

### 4.2 Why only the new value

- The system has no voice. An arrow or a delta gives it one and turns it into a game UI, which `power-system.md` rules out.
- One number per line is the fastest read on a phone.
- The reader still gets before and after: his memory at big gains (3.5), and the full sheet within 5 chapters before each molt return (3.3).
- Fewer formats means less drift over 1000 chapters.

### 4.3 Why small numbers with decimals (author, 2026-12-21)

The author: "I like the EXP and numbers to be smaller and maybe even decimals at the start, so when we go up in later chapters it's not like 18381983321 EXP gained." Stats show the engine value (`2.76` to `3.40`), EXP the engine's ÷ 100 (`【EXP +1.50】`, `EXP: 1.55`), so the early book is in small decimals and the late book in readable thousands. This is a display change only (`fmt_stat`, `fmt_exp`); the math, rounding and every hardness check stay exactly as they are. A small gain still has to read as a gain: at big gains his reaction carries the size ("more than double what he hatched with"), from the engine's numbers. (Replaces the 2026-12-17 call to show stats ×100 as whole numbers.)

### 4.4 Phone checklist

- Every system line under 30 characters (the longest planned, `EXP: 219.00 of 225.00`, is 21).
- No tables, side borders, columns or space alignment (proportional font, spaces collapse). The bars are 14 `━`, short enough not to wrap on a narrow phone.
- Group with empty lines, not indentation (and check they survive the paste, 3.2).
- Partial blocks 1-6 lines; full sheets 12-21 lines, only at big moments.
- Never a notice inside quotes or a quote inside brackets.

## 5. Checks a script can run (built, 2026-12-17)

`tools/sysfmt.py` is the one definition: what a system line is (a bar, any line inside a window, a 【】 notice) and the strict shape of each (`FIELD_RE`, `STAT_RE`, `SKILL_RE`, `NOTICE_RE`; stats and EXP with exactly two decimals, Level and Storage whole, commas from 1,000, ranks 1-10, `--`, `???`). The engine renders with it, and `check_numbers.py`, `lint_chapter.py`, `export_chapter.py` and `wordcount.py` all read text through it, so they can never disagree. `sysfmt.format_problems(text)` fails, with the line number:

1. **Brackets:** `[EXP +0.80]` or any other bracket style around a notice; 【】 inside a sentence; a 【】 line that isn't `【EXP +N.NN】`, `【Skill Lv. N】`, `【??? Lv. N】` or `【Level N】` (the old `【Climbing: 2】` shape fails too) (stage, molt or evolution notices, `【EXP +0.00】`, the old whole-number `【EXP +150】`, one decimal, a decimal rank or level, `【Level: 15】`).
2. **Bars:** a bar that isn't exactly 14 `━` (other box characters, other lengths, anything else on the line); a window opened and never closed or closed and never opened (a missing bar); sheet lines outside a window.
3. **Values:** a stat or EXP without exactly two decimals (the old `Strength: 340` and `EXP: 155`, or `Strength: 3.4`), a Level or Storage with decimals, a number of 1,000 or more without commas, `Race: Unreadable`, an empty field shown blank (`Name:`), `-` or `N/A` for an empty field, `Growth:` for EXP, spaces around the colon.
4. **Markup:** `*`, `_`, quotes or `>` on or around a system line (an italic notice exports as a thought).
5. **Isolation:** an empty line before and after every notice and every window; no notice right next to a window; at most 3 notices in a row.
6. **Window shape:** fields in sheet order, skills last; the skill group starts with `Skills:` (a skill line without it fails, `Skills:` with no skill under it fails, `Skills:` outside a window fails); skill lines are `Name Lv. N` (`Climbing: 2`, `Climbing Lv 2`, `[Climbing Lv. 2]` fail); one empty line between groups, none inside a group, none at the window's edges.
7. **His sheet:** `Name: --` goes with `Race: ???`, his EXP has no `of`, his Storage is `--`.

`check_numbers.py` runs these first, then compares every window with the engine's sheet at one point of the chapter's events and every notice with the engine's notices, in order. `lint_chapter.py` skips system lines for every prose rule and reports the format problems as `SYSTEM FORMAT` hits with exit code 1, so `review_gate.py lint` won't record it. Not built yet (judgement or cross-chapter, for the shape checker): restated values in the next paragraph, invented numbers in narration, how many sheets a chapter or a stretch of chapters has, and the nameless skill's debut on a full sheet before any `【: N】` notice.

`check_numbers.py` is the source of truth for numbers; these checks are shape. The engine's display functions (`fmt_int`, `fmt_stat`, `fmt_exp`, `render_sheet`) and `sysfmt.py` are the source of truth for the format: if one changes, this file, the tests and the outlines change in the same commit (`tools/game/regen_display.py` regenerates the quoted display values).

## 6. Format sample (0009, the lump)

**Format sample, not prose.** It shows placement only; the narration is cut to plain hand-over and reaction lines, and the proof line is a placeholder, not canon. The chapter draft goes through `write-chapter` as normal. Numbers from the engine for the 0009 outline (`【EXP +0.80】`, Strength 3.40, Toughness 3.43, Endurance 3.01; that morning Strength 2.76, Toughness 2.95, Endurance 2.53).

### Chapter markdown (sheet and notice printed by the engine)

```
She dropped the lump in front of him and waited while he ate it.

Warmth spread out from his middle, the same as after the goat, but weaker.

【EXP +0.80】

He waited for the line to fade, then brought up the sheet and went straight to whatever had moved.

━━━━━━━━━━━━━━
Strength: 3.40
Toughness: 3.43
Endurance: 3.01
━━━━━━━━━━━━━━

All three had been under three that morning.

(Placeholder: he tries the thing that beat him earlier, and this time it gives.)

---

That night the itching started.
```

### Export (`python3 tools/export_chapter.py`, its `render_txt` on the text above)

```
She dropped the lump in front of him and waited while he ate it.

Warmth spread out from his middle, the same as after the goat, but weaker.

【EXP +0.80】

He waited for the line to fade, then brought up the sheet and went straight to whatever had moved.

━━━━━━━━━━━━━━
Strength: 3.40
Toughness: 3.43
Endurance: 3.01
━━━━━━━━━━━━━━

All three had been under three that morning.

(Placeholder: he tries the thing that beat him earlier, and this time it gives.)

***

That night the itching started.
```
(The placeholder line is a sample note, not canon.)

What it shows: the notice lands after its cause with no lead-in; the sheet has a lead-in saying he called it up and where he looked; current values only; one memory line covers all three moved stats; proof follows the gain; no number is typed twice.

## 7. Notes on scale (1000+ chapters)

- Formats are fixed by the engine and checked by script, so chapter 900 looks like chapter 9.
- Sheets don't grow with the series: the head and stat groups are always 11 lines; skills are the only part that grows. Once his skill list passes about 8 lines, full sheets show head, stats and the skills that changed; the complete list only at molts.
- Two decimals with commas scale to any size (`Strength: 12,345.00`, `【EXP +1,250.00】`), and evolution never runs out of stages (`system-math.md` 3.3).

## 8. Calls made (provisional, for the author to overrule)

1. **Stats with two decimals, EXP ÷ 100 with two decimals** (author, 2026-12-21; replaces Claude's ×100 whole numbers).
2. 【】 for notices, a half-window (two bars of 14 ━) for the sheet (author asked for more of a window; Claude's call on the shape). Alternative: a full box, which breaks on phones.
3. Empty fields show `--` (author), his race `???` (Claude's call); the nameless skill shows `??? Lv. 1` (Claude's call on the author's "Lv."), because the matching `???` is the clue.
4. Only new values on the page; the old one in his memory, at big gains only, one line per block.
5. He never sees other people's notices; a human level-up reaches him as a re-read.
6. Partial sheets are a narration choice; the lead-in says where his eyes went.
7. Short human sheets are Name, Class, Level.
8. The nameless skill debuts on a full sheet, never as a notice.
9. Physical proof after the first gain of each kind.
10. Runs of 2-3 notices allowed only from one event.

## 9. Implementation (done 2026-12-17)

**Code**
- `tools/sysfmt.py` (new): the constants (`BAR`, `【】`, `--`, `???`, `EXP_SCALE` 100, two decimals), the strict line shapes, `scan`, `split_story`, `format_problems`, `window_fields`. Tests: `tools/test_sysfmt.py`.
- Engine (`tools/game/engine.py`): `fmt_stat` keeps the 9-decimal step and half-up rounding to 0.01 and shows two decimals with commas (`3.40`, `38.00`, `1,234.50`, 2.675 → `2.68`); `fmt_exp` shows the whole engine EXP ÷ 100 the same way (150 → `1.50`, 1 → `0.01`) on sheets, notices and the CLI (author, 2026-12-21); `sheet_lines` gives `--` and `???`; `render_sheet` puts the bars round the sheet and takes `only=[...]` for a partial sheet (`cli.py sheet --only Strength,Toughness`); notices come out in 【】. An `expect` on a stat with a string value compares the sheet's display (`"4.95"`, `"--"`). The math, rounding and hardness checks are unchanged.
- `check_numbers.py`: the strict format first, then windows and notices against the engine.
- `export_chapter.py`: every system line on its own line, the empty lines inside a window kept, 【】 and ━ untouched; a paragraph mixing system lines and story text is refused; the `.html` writes one `<p class="sys">` per line.
- `lint_chapter.py`: system lines exempt from prose rules; format problems are `SYSTEM FORMAT` hits with exit code 1 (`review_gate.py lint` refuses to record).
- `wordcount.py`: story words only, through `sysfmt.split_story`; the chapter workflow, the shape and pace checkers, `write-chapter` and the style guide measure length with it.
- Tests, fixtures and the planned numbers in `system-math.md` and outlines 0004-0010 regenerated from the engine (`tools/game/regen_display.py`).

**Still to do (outside code)**
- **Webnovel paste test** (3.2) before 0004 is published: a blocker for the author's phone (in `STATE.md`, with the section 8 calls).
- `bible/glossary.md`: the field names as the one spelling.
- Checks not built yet (section 5, last paragraph): restated values, invented numbers, sheet counts across chapters, the nameless skill's debut. The shape checker covers them by hand until then.
