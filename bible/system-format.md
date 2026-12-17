# System text: the house format

Status: **PROVISIONAL** (2026-12-17). Written from the draft spec after a phone-reader review and a consistency review. Taste calls are marked *(taste call, provisional)* and listed in section 8 for the author to overrule. Until the code changes in section 9 are made, the format below is the target, not what the tools print today.

This file replaces "System messages: format to be decided" in `style-guide.md`. Every number shown comes from `tools/game/cli.py` (`preview`, `log`, `sheet`), never from mental arithmetic.

## 0. The short version

- **Three markers, never mixed.** Thoughts are single curly quotes in the export, ‘like this’ (italics in the markdown). Speech is double quotes. The system is **square brackets for notices** (`[EXP +80]`) and **bare `Field: value` lines for the sheet**. Nothing else in a chapter uses square brackets or starts a line with `Word:` and a number.
- **Notices flash, the sheet is read.** A notice is one bracketed line on its own. The sheet is a stack of plain lines he calls up and reads, like a printout. The brackets tell the reader which is which without explanation.
- **Whole numbers only.** Stats are shown as whole numbers (the engine value ×100: `Strength: 340`, not `3.40`) so a gain looks like a gain on a phone *(taste call, provisional)*. EXP, stats and storage all get commas from 1,000.
- **One line per fact.** Short lines (under 30 characters), no tables, boxes, arrows, bold or alignment.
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
- Webnovel translations use brackets because the platform strips styling. Full-width `【 】` reads as translated-Chinese and renders oddly in some fonts; plain `[ ]` is safer.

What fits our book (`power-system.md`, `system-math.md` 2.5): his system is a printout, not a game menu. No title, no border, no "Ding!", no "Congratulations", no "Status" heading. That restraint is our look, and it makes the blank fields hit harder: an empty `Name:` stands out more on a plain list than in a decorated box.

## 2. Every kind of system text

"MD" is the chapter markdown; "Export" is `exports/NNNN.txt` as pasted into the Webnovel app. The two are identical for system lines. Values are examples.

General rules for every system line:
- ASCII only: letters, digits, `[ ] : + ,` and spaces. No arrows, dashes, box characters, emoji, full-width brackets.
- One space after a colon, none before, no trailing spaces.
- Every number is a whole number with commas from 1,000: `80`, `1,250`, `340`, `3,800`. Skill ranks 1 to 10.
- Field and skill names exactly as `rules.json`, `skills.json` and `combos.json` spell them, Title Case.
- No markdown on or around a system line (no `*`, `_`, backticks, `>`, quotes). A notice in italics would export as ‘[EXP +80]’, a thought.
- Never inside speech or a thought. He doesn't quote the system aloud or in his head; he reacts to it.

### 2.1 EXP notice

When: after an eat or kill that gave at least 1 EXP. Zero gives nothing (the silence is the joke in 0005).

```
[EXP +80]
```
Large: `[EXP +1,250]`. Never `[+80 EXP]`, `[EXP: +80]`, `[EXP + 80]`, `[Gained 80 EXP]`.

### 2.2 Skill or combo noticed (rank 1) or ranked up

The line is exactly the sheet line, in brackets.

```
[Climbing: 1]
[Bite: 2]
[Hold Fast: 1]
```
- A combo looks exactly like a skill. The reader learns it's a combo from the scene (it lands the moment two things he was doing become one move). No `[Combo: ...]`, no `[New skill: ...]`, no `+`.
- **The nameless skill `[: 1]`** never debuts as a notice: on a phone it reads as a typo, and readers who skim a flash go to the comments to say so. Its first appearance is on a **full sheet**, where the pattern is right there on screen: the nameless line sits among the skills, a few lines below the blank `Name:`, and he notices the two blanks match. The narration says it plainly once, in his voice (the line had a rank and nothing in front of the colon, like his own Name line). Only after that may `[: 2]` appear as a notice. If the engine gives the skill as a notice first, leave that notice off the page (allowed: `check_numbers.py` accepts omitted notices) and show it on the next full sheet.

### 2.3 Stage change / molt

**No notice.** The engine emits none and `check_numbers.py` fails any bracket line starting with stage, molt or evolution. A molt shows only as his body (itch, flaking, loose teeth, the new claw), the sheet with blank stat lines during the window (2.4b), and the stat lines back, all higher (2.5).

### 2.4 The full sheet (his)

Order and grouping are fixed by `render_sheet`: six head lines, empty line, five stat lines, empty line, skills and combos in the order he got them. A blank field is the label and colon with nothing after.

After 0004 (values from `system-math.md` 8, shown ×100):
```
Name:
Race: Unreadable
Class:
Level:
EXP: 155
Storage:

Strength: 270
Toughness: 294
Speed: 300
Endurance: 246
Senses: 600

Climbing: 1
```
- Blank means nothing after the colon. Not `-`, `???`, `[blank]`, `N/A`. The emptiness is the clue.
- His `EXP:` never has `of ...`. His `Storage:` is always blank.
- **Four blank head fields look like a failed load on first read.** So the first time he reads the full sheet (0004/0005), he stops on **Name** and **Level** by name in the narration. Readers forgive Class and Storage once those two are explained. (0005's planned four-line stop must include these two.)

**2.4b During a molt window** (end of 0010): the five stat lines are bare labels.
```
Name:
Race: Unreadable
Class:
Level:
EXP: 348
Storage:

Strength:
Toughness:
Speed:
Endurance:
Senses:

Climbing: 2
Bite: 2
Hold Fast: 1
```

### 2.5 A partial sheet (only the lines his eyes go to)

The system always shows him the whole sheet. Showing part of it is a narration choice: the page prints only the lines he looks at, so the lead-in says where he looked ("straight to whatever had moved", "he went to Strength first"). The partial block keeps the sheet's order and is one group, unless it spans head and stat lines (then keep the sheet's empty line).

```
Strength: 340
Toughness: 343
Endurance: 301
```
- Current values only. No old value, no arrow, no `(+64)`. Change is shown by his memory (3.5).
- Usual partial blocks: the stat lines that moved after a meal; `EXP:` alone; one skill line; the five stat lines coming back after a molt.

### 2.6 Another person's sheet (humans)

He reads a person by looking at them and concentrating. That's perception, not interaction: "Interaction means changing the system's state ... Looking is perception." (`system-math.md` 2.5). This is how a sheet reaches him despite `power-system.md`'s "he cannot interact with it at all". Beasts and dragons never have a sheet.

Full (first close read of a person who matters):
```
Name: Bren Hollis
Race: Human
Class: Hunter
Level: 14
EXP: 21,900 of 22,500
Storage: 3 of 16

Strength: 3,800
Toughness: 3,450
Speed: 4,150
Endurance: 3,450
Senses: 4,150

Tracking: 5
Spear: 5
Lunge: 5
Snare: 4
```
(Name invented for the example only; not canon.)

Short (anyone after the first read, crowds, minor people): Name, Class, Level only.
```
Name: Bren Hollis
Class: Hunter
Level: 14
```
- Human EXP always `X of Y`. That line is the most satisfying one in the format: the reader sees how close the person is. Storage shows `used of slots` from level 1, blank at level 0; Class blank at level 0; `Level: 0` shown.
- Every person whose sheet appears must be in `people.json` first, minor people included.
- A crowd: at most three short sheets, then narration sums up the rest in words using engine numbers.

### 2.7 A human's level-up

He never sees another person's notices (`system-math.md` 2.5). He sees the level-up by reading the person again, as a partial sheet:
```
Level: 15
EXP: 74 of 25,600
```
`[Level 15]` appears only in a chapter told from that human's point of view. Never `[Level Up!]`, `[Level: 15]`, `[Level 14 -> 15]`. (`system-math.md` section 8's heart-eater row changes to match; section 9.)

### 2.8 Inventory, storage, items

- His hoard is never system text: no `[Item obtained]`, no `[Marmot x1]`, no lists. Items are narration; the engine tracks them (`cli.py hoard`).
- His `Storage:` line is always blank.
- Human storage shows only as the count, `Storage: 3 of 16`. He can't see contents. A thing pulled from storage is narration of what he sees.
- A storage list in a human-POV chapter is a new kind, designed when needed, not improvised.

### 2.9 Blank fields (for planners; tables never go in a chapter)

| Field | Him | A human |
|---|---|---|
| `Name:` | always blank | filled |
| `Race:` | `Unreadable` | `Human` |
| `Class:` | always blank | blank at level 0, else filled |
| `Level:` | always blank | a number, `0` included |
| `EXP:` | number, nothing after | `X of Y` |
| `Storage:` | always blank | blank at level 0, else `X of Y` |
| stats | blank only in a molt window | always filled |
| skill name | blank (`: 1`) when no human action fits | always filled |

## 3. Placement rules

### 3.1 Own lines, empty lines around

- Every notice is its own paragraph: an empty line before and after. Never inside a sentence, never at the end of a narration line.
- Every sheet block is its own paragraph run: empty line before and after; one field per line inside; a full sheet keeps its two group-separating empty lines.
- Nothing else in a block: no narration, no thought, no "...".

### 3.2 The export must keep the lines

Today `export_chapter.py` joins every line of a paragraph with a space, so a partial sheet exports as `Strength: 340 Toughness: 343 Endurance: 301` (tested). The fix is in section 9. Until it's in, no chapter with a sheet is exported.

**Paste test before 0004 is published** (manual, a blocker in `STATE.md`): paste the export of a chapter with a full sheet into a Webnovel draft and look at it on a phone. Check two things:
1. **Line breaks:** each sheet line on its own line. If single newlines get joined, switch system paragraphs to `"\n\n"` in the export.
2. **Grouping:** the empty lines between head, stats and skills survive. Webnovel may collapse runs of empty lines and space every paragraph evenly, which merges the three groups into one 13-line wall. If so, try a spacer line holding a single non-breaking space (U+00A0). If that also collapses, accept one group and keep full sheets short (head and stats only at routine reads; skills on their own partial block).

### 3.3 How many in a row

- Default: one notice, then at least one beat of his reaction or action, then the next (`system-math.md` 2.5).
- Exception: two or three notices from **one event** may stand together, in the engine's order (an eat that gives `[EXP +12]` and `[Bite: 2]`; a human's `[Level 15]` plus a class skill, in that human's POV). Never more than three. `system-math.md` 2.5 gets this exception written in (section 9).
- A notice is never directly next to a sheet block. He reacts to the flash first, then calls up the sheet.
- Between two sheet blocks: at least one narration paragraph of three or more lines, so two blocks never share one phone screen.
- Notices land after their physical cause (`[Bite: 2]` as the hawk tears free, not before). The beat after can be "he had no attention for it".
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
| Full sheet, blank fields | 0004 end / 0005 | He stops on Name and Level by name (2.4). He reads it like a blood-test printout. |
| "Only real growth counts" | 0005 beetle | The kill gives nothing; eating it gives `[EXP +1]`. |
| Skill rank notice | 0006 `[Climbing: 2]` | `Climbing: 1` was on the sheet in 0005, so the bracketed line reads as "that line went up". |
| Partial sheet | 0005 or 0009 | The lead-in says he looked for what moved. |
| Combo | 0010 `[Hold Fast: 1]` | Lands after the move where bite and grip become one. |
| Blank stat lines | 0010 end | He knows the old numbers; the lines are empty like his name. |
| Nameless skill | later (tail strike) | First on a full sheet, never as a notice (2.2). |
| Human sheet | arc end | The new parts are `of 22,500` and filled fields; the scene is about the size of the numbers. |

### 4.2 Why only the new value

- The system has no voice. An arrow or a delta gives it one and turns it into a game UI, which `power-system.md` rules out.
- One number per line is the fastest read on a phone.
- The reader still gets before and after: his memory at big gains (3.5), and the full sheet within 5 chapters before each molt return (3.3).
- Fewer formats means less drift over 1000 chapters.

### 4.3 Why whole numbers *(taste call, provisional)*

`2.76` to `3.40` looks tiny on a phone, though it's a 23% jump. `276` to `340` looks like what it is. This is a display change only (`fmt_stat`); the math, rounding and every hardness check stay exactly as they are. It also means every number on the page follows one rule (whole, commas from 1,000), and late-game stats like `12,345` stay readable. If the author keeps two decimals instead, the reaction line must translate the gain in words ("a quarter stronger than this morning") at every big gain.

### 4.4 Phone checklist

- Every system line under 30 characters (the longest planned, `EXP: 21,900 of 22,500`, is 21).
- No tables, boxes, columns or space alignment (proportional font, spaces collapse).
- Group with empty lines, not indentation (and check they survive the paste, 3.2).
- Partial blocks 1-5 lines; full sheets 12-20 lines, only at big moments.
- Never a notice inside quotes or a quote inside brackets.

## 5. Checks a script can run

One shared module, `tools/sysfmt.py`, holds the strict regexes below and a single `is_system_line(line)`. **Both the lint and the export import it**, so the two can never disagree on what a system line is. `check_numbers.py` keeps its loose parser only to catch near-miss typos (`Strenght: 340`), not to decide format; its loose pattern would also match narration like "Speed: that was all he had."

Building blocks:
```
N  = (?:0|[1-9]\d{0,2}(?:,\d{3})*)                      # whole number, commas from 1,000
SK = (?:[A-Z][A-Za-z'-]*(?: [A-Z][A-Za-z'-]*)*)?         # skill/combo name, may be empty
R  = (?:[1-9]|10)                                       # rank
```

Per kind (whole line, after `.strip()` only):

| Kind | Regex |
|---|---|
| EXP notice | `^\[EXP \+[1-9]\d{0,2}(?:,\d{3})*\]$` |
| Skill/combo notice | `^\[SK: R\]$` |
| Level notice (human POV only) | `^\[Level [1-9]\d*\]$` |
| Name | `^Name:(?: [A-Z][A-Za-z' -]*)?$` |
| Race | `^Race: (?:Unreadable\|Human)$` |
| Class | `^Class:(?: [A-Z][A-Za-z -]*)?$` |
| Level | `^Level:(?: N)?$` |
| EXP line | `^EXP: N(?: of N)?$` |
| Storage | `^Storage:(?: N of N)?$` |
| Stat | `^(?:Strength\|Toughness\|Speed\|Endurance\|Senses):(?: N)?$` |
| Skill line | `^SK: R$` |

Structural checks:
1. **Bracket lines:** any line matching `^\[.*\]$` that fits none of the notice regexes fails (`[Level: 15]`, `[EXP + 80]`, `[Molt]`, `[Item obtained]`). A `[Level N]` notice fails unless the chapter's POV is a human (9).
2. **No inline notices:** a notice pattern with text before or after it on the same line fails.
3. **No markup or quotes:** a line that matches a system regex only after stripping `*_` backticks, `>` and quote marks fails. This also covers a sheet or notice inside speech or a thought.
4. **Isolation:** empty line before and after every notice and every sheet block; a paragraph mixing system and narration lines fails.
5. **Field order:** fields in a block are a subsequence of `Name, Race, Class, Level, EXP, Storage, Strength, Toughness, Speed, Endurance, Senses`, then skills.
6. **Groups in a full sheet:** exactly one empty line between head, stat and skill groups; none inside a group.
7. **His sheet:** a block with a blank `Name:` has no `of` on its EXP line and a blank `Storage:`.
8. **Commas:** `\d{4,}` inside a system line fails (all numbers, stats included, get commas).
9. **Runs:** more than 3 notices with only empty lines between fails; 2-3 warns unless `check_numbers.py` maps them to one event; a notice next to a sheet block fails; two sheet blocks with less than one 3-line narration paragraph between them fail.
10. **Restated values (warning):** the exact system token (`+80`, `340`, `21,900`) appearing in narration in the next paragraph after a system line warns "don't narrate the shown number again". Exact tokens only, so ordinary numbers elsewhere don't trip it.
11. **Invented numbers (warning):** a numeral of 100 or more in narration that the engine never showed him warns.
12. **Counts (warning):** more than two of his sheet blocks in a chapter; full sheets in chapters fewer than 2 apart without a molt between; a molt-return sheet with no full sheet in the previous 5 chapters.
13. **Nameless skill debut:** a `[: N]` notice before any full sheet containing a `: N` line fails.

`check_numbers.py` is the source of truth for numbers; these checks are only shape. The engine's display functions (`fmt_int`, `fmt_stat`, `render_sheet`) are the source of truth for the format: if one changes, this file, `sysfmt.py` and the tests change in the same commit.

## 6. Format sample (0009, the lump)

**Format sample, not prose.** It shows placement only; the narration is cut to plain hand-over and reaction lines, and the proof line is a placeholder, not canon. The chapter draft goes through `write-chapter` as normal. Numbers from the 0009 outline (`[EXP +80]`, Strength 3.40, Toughness 3.43, Endurance 3.01; that morning Strength 2.76, Toughness 2.95, Endurance 2.53), shown ×100.

### Chapter markdown

```
She dropped the lump in front of him and waited while he ate it.

Warmth spread out from his middle, the same as after the goat, but weaker.

[EXP +80]

He waited for the line to fade, then brought up the sheet and went straight to whatever had moved.

Strength: 340
Toughness: 343
Endurance: 301

All three had been under three hundred that morning.

[Placeholder: he tries the thing that beat him earlier, and this time it gives.]

***

That night the itching started.
```

### Export (`exports/0009.txt`, with the export fix)

```
She dropped the lump in front of him and waited while he ate it.

Warmth spread out from his middle, the same as after the goat, but weaker.

[EXP +80]

He waited for the line to fade, then brought up the sheet and went straight to whatever had moved.

Strength: 340
Toughness: 343
Endurance: 301

All three had been under three hundred that morning.

[Placeholder: he tries the thing that beat him earlier, and this time it gives.]

***

That night the itching started.
```
(The placeholder line is in brackets only because it's a sample note; lint check 1 would fail it in a real chapter.)

What it shows: the notice lands after its cause with no lead-in; the sheet has a lead-in saying he called it up and where he looked; current values only; one memory line covers all three moved stats; proof follows the gain; no number is typed twice.

## 7. Notes on scale (1000+ chapters)

- Formats are fixed by the engine and checked by script, so chapter 900 looks like chapter 9.
- Sheets don't grow with the series: the head and stat groups are always 11 lines; skills are the only part that grows. Once his skill list passes about 8 lines, full sheets show head, stats and the skills that changed; the complete list only at molts.
- Whole numbers with commas scale to any size (`Strength: 12,345`).

## 8. Calls made (provisional, for the author to overrule)

1. **Stats as whole numbers (×100)** instead of two decimals. Alternative: keep `3.40` and translate gains in words every time.
2. Brackets for notices, bare lines for the sheet. Alternative: brackets on every sheet line, louder but the sheet reads as 16 notices.
3. Blank fields stay empty, no placeholder.
4. Only new values on the page; the old one in his memory, at big gains only, one line per block.
5. He never sees other people's notices; a human level-up reaches him as a re-read.
6. Partial sheets are a narration choice; the lead-in says where his eyes went.
7. Short human sheets are Name, Class, Level.
8. The nameless skill debuts on a full sheet, never as a notice.
9. Physical proof after the first gain of each kind.
10. Runs of 2-3 notices allowed only from one event.

## 9. Implementation to do

Not done yet; no code was changed with this file.

**Engine (`tools/game/engine.py`, `tools/game/spec_reference.py`)**
- `fmt_stat(x)`: keep the 9-decimal `Decimal` step and half-up rounding to 0.01, then multiply by 100 and return `fmt_int` of the result (`3.40` → `"340"`, `38.00` → `"3,800"`). One function, used by the sheet and `check_numbers.py` as now. Rounding behaviour is unchanged (2.675 → 268).
- `render_sheet`, `sheet_lines`, `_gain`, `_level_up`, `_rank_notice`: no change (checked: order, blank fields, `[: 1]`, `of` on human EXP and Storage already match this file).
- Update every test and fixture that asserts a stat string (`PlannedBatch` in the engine tests, `tools/test_stats.py`, `tools/test_scale.py`, `planned-ch01-11.json` if it stores display strings) to the ×100 form.

**`tools/sysfmt.py` (new)**
- The section 5 regexes and `is_system_line(line)`, `is_notice(line)`, `block_kind(lines)`. Tests for each regex with good and bad lines (27 cases from the draft's `rx.py`, updated for whole-number stats, plus narration like "Speed: that was all he had." and "Then: nothing.").

**`tools/check_numbers.py`**
- Filter allowed notices by actor: keep only notices with `n["who"] == "him"`, unless the chapter's POV is a human, in which case keep that person's. POV comes from a `pov:` field in the outline header (default `him`).
- Compare stat lines with the new `fmt_stat` strings (commas included).
- Keep the loose `parse` only for near-miss typo warnings; use `sysfmt.is_system_line` to decide what is a system line.

**`tools/export_chapter.py`**
- Import `sysfmt`. A paragraph whose every non-empty line is a system line keeps its breaks: `.txt` joins its lines with `"\n"` (paragraphs still `"\n\n"`), `.html` writes one `<p class="sys">` per line.
- A paragraph mixing system and narration lines: refuse to export, with the line number.
- Inside a full sheet, keep the group-separating empty lines (or the U+00A0 spacer, if the paste test calls for it, 3.2).
- Test: the 0010 molt-window sheet in, the same 16 lines and two group gaps out; a partial sheet in, three lines out.

**Lint (`tools/lint_chapter.py`, `tools/test_lint.py`)**
- Add checks 1-13 from section 5, importing `sysfmt`. Fails block the review gate; warnings go to the shape checker. One test per check (one passing, one failing case).

**Docs (outside code)**
- `bible/style-guide.md` "System messages": replace "to be decided" with a short version of sections 0, 3 and 4, pointing here.
- `bible/system-math.md`: line 13 ("two decimals on every sheet") and 2.5's sample sheet to whole numbers; 2.5's notice rule gets the one-event exception (3.3) and "partial sheets are a narration choice"; section 8 values shown ×100 where they're display values, and the heart-eater row's `then [Level 15]` becomes a re-read (`Level: 15`, `EXP: 74 of 25,600`); taste call 9's example to `340` and `495`.
- Outlines 0004-0010: display numbers to the ×100 form; 0005's sheet stop includes Name and Level; each first gain names its physical proof.
- `STATE.md`: add "Webnovel paste test (line breaks and grouping, 3.2)" as a blocker before 0004 is published, and the section 8 calls to "Decisions waiting on the author".
- `bible/glossary.md`: field names as the one spelling.
- `.claude/skills/write-chapter`: the shape checker gets sections 3 and 4.
