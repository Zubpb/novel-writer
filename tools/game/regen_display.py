"""Regenerate the display values in planning docs from the engine (never by hand).

The outlines (0004-0010) and bible/system-math.md quote what his sheet shows. When the display format changes
(tools/sysfmt.py: bars, 【】, --, ???, stats x100), this rewrites those quotes from the engine:

  - every fenced sheet block (``` ... ``` holding "Field: value" lines) is replaced by engine.render_sheet at the
    point of the planned log whose sheet it shows (found by matching every line it holds), keeping only the lines
    the block had (a partial sheet stays partial);
  - every stat value quoted after a stat's name ("Strength 2.70", "Toughness 2.94 to 2.95", "Speed still says
    3.00") is replaced by the engine's display string, but only if the engine really showed that stat with that
    value at some point of the planned log (so a Power or a hardness in the same sentence is never touched);
  - notices in square brackets in backticks (`[EXP +80]`) become the engine's 【】 form;
  - skill ranks in the old shape become "Name Lv. N" (2026-12-17): notices 【Climbing: 2】 -> 【Climbing Lv. 2】,
    【: 1】 -> 【??? Lv. 1】, and sheet lines quoted in backticks (`Climbing: 2` -> `Climbing Lv. 2`);
  - renamed skills and combos get their new name (RENAMED: Hold Fast, Lockjaw -> Clinging Bite).

`check` also fails, anywhere in the text, on the retired race value ("Race: Unreadable", "race unreadable")
and on a stat quoted sheet-style with decimals ("Strength: 3.4"); those are fixed by hand.

Engine values in formulas (Power, hardness, means, kg, multipliers) are not display values and stay as they are.

Usage: python3 tools/game/regen_display.py check  FILE...   exit 1 if a file quotes an old-format display value
       python3 tools/game/regen_display.py write  FILE...   rewrite the files in place
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import engine as E  # noqa: E402
import samples  # noqa: E402
import sysfmt as F  # noqa: E402

STAT_NAMES = "|".join(F.STATS)
OLD_FIELD = re.compile(r"^(Name|Race|Class|Level|EXP|Storage|" + STAT_NAMES + r"|[A-Z][A-Za-z ]*|):\s*(.*)$")
RENAMED = {"Hold Fast": "Clinging Bite", "Lockjaw": "Clinging Bite"}                         # old display name -> new (data/combos.json, skills.json)
RENAMED_RE = re.compile(r"(?<!\")\b(" + "|".join(map(re.escape, RENAMED)) + r")\b(?!\")")   # a quoted old name is history
SKILL_NOTICE_OLD = re.compile(r"【([A-Z][A-Za-z ]*|): (\d{1,2})】")
BT_SKILL_OLD = re.compile(r"`([A-Z][A-Za-z ]*|): (\d{1,2})`")


def skill_name(name):
    """A skill's name as the sheet shows it now: ??? for the nameless one, renamed ones under their new name."""
    name = name.strip()
    return F.SKILL_UNNAMED if name in ("", F.SKILL_UNNAMED) else RENAMED.get(name, name)


def is_skill_name(name):
    name = name.strip()
    return name in ("", F.SKILL_UNNAMED) or name in RENAMED or name.lower() in F.known_skill_names()


def parse_line(line):
    """(field, value) for a sheet line in any shape, old or new; skills as (name as shown now, rank). None if not one."""
    s = line.strip()
    m = F.LOOSE_SKILL_RE.match(s)
    if m:
        return skill_name(m.group(1)), m.group(2)
    m = OLD_FIELD.match(s)
    if not m:
        return None
    if m.group(1) not in F.FIELDS and re.fullmatch(r"\d{1,2}", m.group(2).strip()):
        return skill_name(m.group(1)), m.group(2).strip()
    return m.group(1), m.group(2).strip()


def old_stat(x):
    """The display before 2026-12-17: half up to two decimals."""
    return str(E._dec(x).quantize(E.Decimal("0.01"), rounding=E.ROUND_HALF_UP))


def snapshots():
    D = E.Data()
    plan = samples.planned_ch01_11()
    _, snaps = E.replay(plan, D, snapshots=True)
    return [w for w in snaps if "him" in w.actors]


def stat_table(worlds):
    """{stat: {old display string: new display string}} for every value the engine showed him."""
    out = {s: {} for s in F.STATS}
    for w in worlds:
        if w.him.molting():
            continue
        for s in F.STATS:
            v = w.him.stats[s]
            out[s][old_stat(v)] = E.fmt_stat(v)
    return out


def old_sheet(world):
    """His sheet as the old format showed it: {field: value}, '' for blanks."""
    L = E.sheet_lines(world)
    old = {k: ("" if v == F.EMPTY else v) for k, v in L.items() if k != "_skills"}
    old["Race"] = "Unreadable" if old["Race"] == F.RACE_UNKNOWN else old["Race"]
    for s in F.STATS:
        old[s] = "" if world.him.molting() else old_stat(world.him.stats[s])
    for n, r in L["_skills"]:
        old[n] = r
    return old


def regen_block(lines, worlds):
    """New lines for one fenced sheet block, or None if it isn't a sheet block or matches no point."""
    fields = []
    for line in lines:
        if not line.strip() or line.strip() in (F.SKILLS_HEADING, F.BAR):     # bars and heading: the engine adds them
            continue
        got = parse_line(line)
        if got is None:
            return None
        fields.append(got)
    if len(fields) < 2 and not any(f in F.FIELDS for f, _ in fields):
        return None
    for w in reversed(worlds):
        old = old_sheet(w)
        new = E.sheet_lines(w)
        ok = True
        for f, v in fields:
            want = old.get(f)
            if want is None or (v != want and not (v == new.get(f)) and not (f == "Race" and v == F.RACE_UNKNOWN)):
                ok = False
                break
        if ok:
            only = [f for f, _ in fields]
            full = set(only) >= set(F.FIELDS)
            return E.render_sheet(w, only=None if full else only).split("\n")
    return None


NOTICE_OLD = re.compile(r"`\[((?:EXP \+[\d,]+)|(?:Level \d+)|(?:[A-Z][A-Za-z ]*|): \d+)\]`")


def regen_text(text, worlds):
    table = stat_table(worlds)
    changes = []
    # 1. fenced sheet blocks
    parts = text.split("```")
    for k in range(1, len(parts), 2):
        body = parts[k]
        lines = body.strip("\n").split("\n")
        if lines and lines[0].strip() in ("", "text", "md"):
            pass
        new = regen_block(lines, worlds)
        if new is not None and new != lines:
            parts[k] = "\n" + "\n".join(new) + "\n"
            changes.append(f"sheet block -> engine ({len(new)} lines)")
    text = "```".join(parts)

    # 2. stat values quoted after a stat's name, in prose (outside code blocks)
    def fix_span(m):
        stat, span = m.group(1), m.group(2)

        def sub(v):
            old = v.group(0)
            new = table[stat].get(old)
            if new is None:
                return old
            changes.append(f"{stat} {old} -> {new}")
            return new
        return stat + re.sub(r"(?<![\d.])\d+\.\d\d(?![\d])", sub, span)

    parts = text.split("```")
    for k in range(0, len(parts), 2):
        parts[k] = re.sub(rf"\b({STAT_NAMES})\b((?:(?!\b(?:{STAT_NAMES})\b)[^\n|]){{0,600}}?)(?=\b(?:{STAT_NAMES})\b|\n|\||\. |$)",
                          fix_span, parts[k])
        # a list of old values remembered "by heart" right after a sentence naming the stats
        def heart(m):
            names = re.findall(rf"\b({STAT_NAMES})\b", m.group(1))
            vals = [v.strip() for v in m.group(3).split(",")]
            if len(names) != len(vals):
                return m.group(0)
            out = []
            for n, v in zip(names, vals):
                new = table[n].get(v)
                if new is None:
                    return m.group(0)
                out.append(new)
            changes.append(f"by heart ({', '.join(vals)}) -> ({', '.join(out)})")
            return m.group(1) + m.group(2) + "(" + ", ".join(out) + ")"
        parts[k] = re.sub(r"((?:\b(?:" + STAT_NAMES + r")\b[^.]*?)+\.)(\s[^(.]*by heart\s)\(([\d., ]+)\)", heart, parts[k])
    text = "```".join(parts)

    # 3. notices
    def inner(t):
        m = re.fullmatch(r"([A-Z][A-Za-z ]*|): (\d+)", t)
        return F.skill_line(skill_name(m.group(1)), m.group(2)) if m else t

    def note(m):
        changes.append(f"[{m.group(1)}] -> {F.notice(inner(m.group(1)))}")
        return "`" + F.notice(inner(m.group(1))) + "`"
    text = NOTICE_OLD.sub(note, text)

    def skill_note(m):
        new = F.notice(F.skill_line(skill_name(m.group(1)), m.group(2)))
        changes.append(f"{m.group(0)} -> {new}")
        return new
    text = SKILL_NOTICE_OLD.sub(skill_note, text)

    # 4. sheet skill lines quoted in backticks, and renamed skills
    def bt(m):
        if not is_skill_name(m.group(1)):
            return m.group(0)
        new = "`" + F.skill_line(skill_name(m.group(1)), m.group(2)) + "`"
        changes.append(f"{m.group(0)} -> {new}")
        return new
    text = BT_SKILL_OLD.sub(bt, text)

    def ren(m):
        changes.append(f"{m.group(1)} -> {RENAMED[m.group(1)]}")
        return RENAMED[m.group(1)]
    text = RENAMED_RE.sub(ren, text)
    return text, changes


RACE_OLD = re.compile(r"\brace\W{0,3}unreadable\b", re.I)


def old_values_left(text, worlds):
    """Old-format display quotes still in the text (for `check`)."""
    left = []
    table = stat_table(worlds)
    for k, part in enumerate(text.split("```")):
        if k % 2:
            for line in part.split("\n"):
                s = line.strip()
                m = OLD_FIELD.match(s)
                if m and s != F.SKILLS_HEADING and (re.search(r"\d\.\d\d$", s) or s.endswith(":") or "Unreadable" in s):
                    left.append(s)
                elif m and m.group(1) not in F.FIELDS and is_skill_name(m.group(1)) and re.fullmatch(r"\d{1,2}", m.group(2)):
                    left.append(s)                                  # a skill line in the old "Climbing: 2" shape
            left += [m.group(0) for m in SKILL_NOTICE_OLD.finditer(part)]
            left += [m.group(0) for m in RENAMED_RE.finditer(part)]
            continue
        for m in re.finditer(rf"\b({STAT_NAMES}):? (\d+\.\d\d)\b", part):
            if m.group(2) in table[m.group(1)]:
                left.append(m.group(0))
        # display-style stat with decimals anywhere ("Strength: 3.4"); engine values in prose have no colon
        left += [m.group(0) for m in re.finditer(rf"\b(?:{STAT_NAMES}): \d+\.\d+\b", part)
                 if m.group(0) not in left]
        # the retired race value, quoted or described: "Race: Unreadable", race unreadable, "race: unreadable"
        left += [m.group(0) for m in RACE_OLD.finditer(part)]
        left += [m.group(0) for m in NOTICE_OLD.finditer(part)]
        left += [m.group(0) for m in SKILL_NOTICE_OLD.finditer(part)]
        left += [m.group(0) for m in BT_SKILL_OLD.finditer(part) if is_skill_name(m.group(1))]
        left += [m.group(0) for m in RENAMED_RE.finditer(part)]
    return left


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("check", "write"):
        sys.exit(__doc__)
    worlds = snapshots()
    bad = False
    for f in sys.argv[2:]:
        p = pathlib.Path(f)
        text = p.read_text(encoding="utf-8")
        if sys.argv[1] == "write":
            new, changes = regen_text(text, worlds)
            if new != text:
                p.write_text(new, encoding="utf-8")
            print(f"{f}: {len(changes)} change(s)")
            for c in changes:
                print("  " + c)
            text = new
        left = old_values_left(text, worlds)
        if left:
            bad = True
            print(f"{f}: old-format display values left: " + "; ".join(left))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
