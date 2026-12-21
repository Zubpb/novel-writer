"""Regenerate the display values in planning docs from the engine (never by hand).

The outlines (0004-0010), the arc plan, STATE.md and the character files quote what his sheet shows. When the
display format changes (tools/sysfmt.py), this rewrites those quotes from the engine. The current display
(author, 2026-12-21): stats with two decimals (Strength: 1.50), EXP as the engine's / 100 with two decimals
(EXP: 1.55, 【EXP +1.50】, 【EXP +0.01】). The format it replaces showed both x100 as whole numbers (Strength: 150,
EXP: 155, 【EXP +150】).

  - every fenced sheet block (``` ... ``` holding "Field: value" lines) is replaced by engine.render_sheet at the
    point of the planned log whose sheet it shows (found by matching every line it holds, in the old or the new
    display), keeping only the lines the block had (a partial sheet stays partial);
  - every stat value quoted after a stat's name ("Strength 270", "Toughness 294 to 295", "Speed stays 300") is
    replaced by the engine's display string, but only if the engine really showed that stat with that value at
    some point of the planned log (so a Power or a hardness in the same sentence is never touched);
  - EXP quoted the old way becomes the new display, again only for values the engine really had: notices
    (【EXP +150】 -> 【EXP +1.50】), "EXP 155", "EXP: 155", "EXP +5", "EXP 5 to 155", and a running total in
    brackets right after a notice ("`【EXP +3】` (247; ..." -> "(2.47; ...");
  - notices in square brackets in backticks (`[EXP +80]`) become the engine's 【】 form;
  - skill ranks in the old shape become "Name Lv. N" (2026-12-17): notices 【Climbing: 2】 -> 【Climbing Lv. 2】,
    【: 1】 -> 【??? Lv. 1】, and sheet lines quoted in backticks (`Climbing: 2` -> `Climbing Lv. 2`);
  - renamed skills and combos get their new name (RENAMED: Hold Fast, Lockjaw -> Clinging Bite).

`check` also fails, anywhere in the text, on the retired race value ("Race: Unreadable", "race unreadable"),
on a stat quoted sheet-style without its two decimals ("Strength: 150", "Strength: 3.4") and on a whole-number
EXP notice (【EXP +150】); prose that only says a number ("the goat gave 150") is fixed by hand from the engine.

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
    """The display from 2026-12-17 to 2026-12-21: half up to two decimals, shown x100 as a whole number."""
    return E.fmt_int(int(E._dec(x).quantize(E.Decimal("0.01"), rounding=E.ROUND_HALF_UP) * 100))


def old_exp(n):
    """EXP before 2026-12-21: the engine's whole number, commas from 1,000."""
    return E.fmt_int(n)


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


def exp_tables(worlds):
    """({old total: new}, {old gain: new}) for every EXP total he had and every EXP gain the engine gave him."""
    totals, gains = {}, {}
    for w in worlds:
        totals[old_exp(w.him.exp)] = E.fmt_exp(w.him.exp)
    for r in worlds[-1].records:
        if r["exp"] is not None and r["event"].get("who", "him") == "him":
            gains[old_exp(r["exp"])] = E.fmt_exp(r["exp"])
    return totals, gains


def old_sheet(world):
    """His sheet as the old (x100) format showed it: {field: value}."""
    L = E.sheet_lines(world)
    old = {k: v for k, v in L.items() if k != "_skills"}
    old["EXP"] = old_exp(world.him.exp)
    for s in F.STATS:
        old[s] = F.EMPTY if world.him.molting() else old_stat(world.him.stats[s])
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


WHOLE = r"(?<![\d.])(?<!\d,)\d{1,3}(?:,\d{3})*(?!\d|[.,]\d)"                 # a whole number, not part of a decimal
EXP_PROSE = re.compile(rf"\b(EXP:? \+?)({WHOLE})((?: to \+?{WHOLE})*)")         # EXP 155, EXP: 155, EXP +5, EXP 5 to 155
EXP_NOTICE_OLD = re.compile(rf"【EXP \+({WHOLE})】")
AFTER_NOTICE = re.compile(rf"(【EXP \+[\d,]+\.\d\d】`? \()({WHOLE})(?=[);])")       # `【EXP +3】` (247; ...


def regen_text(text, worlds):
    table = stat_table(worlds)
    totals, gains = exp_tables(worlds)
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
        return stat + re.sub(WHOLE, sub, span)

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

    # 3. EXP (notices, prose, a running total right after a notice), outside code blocks
    def exp_notice(m):
        new = gains.get(m.group(1))
        if new is None:
            return m.group(0)
        changes.append(f"{m.group(0)} -> 【EXP +{new}】")
        return f"【EXP +{new}】"

    def exp_prose(m):
        first = (gains if "+" in m.group(1) else totals).get(m.group(2))
        if first is None:
            return m.group(0)
        rest = m.group(3)
        if rest:
            def one(v):
                new = totals.get(v.group(0)) or gains.get(v.group(0))
                return new if new is not None else v.group(0)
            rest = re.sub(WHOLE, one, rest)
        out = m.group(1) + first + rest
        changes.append(f"{m.group(0)} -> {out}")
        return out

    def after_notice(m):
        new = totals.get(m.group(2))
        if new is None:
            return m.group(0)
        changes.append(f"({m.group(2)} after a notice -> ({new}")
        return m.group(1) + new

    parts = text.split("```")
    for k in range(0, len(parts), 2):
        parts[k] = EXP_NOTICE_OLD.sub(exp_notice, parts[k])
        parts[k] = EXP_PROSE.sub(exp_prose, parts[k])
        parts[k] = AFTER_NOTICE.sub(after_notice, parts[k])
    text = "```".join(parts)

    # 4. notices in the old brackets and skill shapes
    def inner(t):
        m = re.fullmatch(r"EXP \+([\d,]+)", t)
        if m and m.group(1) in gains:
            return f"EXP +{gains[m.group(1)]}"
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

    # 5. sheet skill lines quoted in backticks, and renamed skills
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
    totals, gains = exp_tables(worlds)
    for k, part in enumerate(text.split("```")):
        if k % 2:
            for line in part.split("\n"):
                s = line.strip()
                m = OLD_FIELD.match(s)
                if m and s != F.SKILLS_HEADING and (m.group(1) in F.STATS or m.group(1) == "EXP") \
                        and re.search(r"\d", m.group(2)) and not re.fullmatch(rf"{F.D}(?: of {F.D})?", m.group(2)):
                    left.append(s)                                  # a stat or EXP without its two decimals
                elif m and s != F.SKILLS_HEADING and (s.endswith(":") or "Unreadable" in s):
                    left.append(s)
                elif m and m.group(1) not in F.FIELDS and is_skill_name(m.group(1)) and re.fullmatch(r"\d{1,2}", m.group(2)):
                    left.append(s)                                  # a skill line in the old "Climbing: 2" shape
            left += [m.group(0) for m in SKILL_NOTICE_OLD.finditer(part)]
            left += [m.group(0) for m in RENAMED_RE.finditer(part)]
            continue
        # a stat quoted with an old (x100) value the engine really showed: "Strength 270", "Speed: 300"
        for m in re.finditer(rf"\b({STAT_NAMES}):? ({WHOLE})", part):
            if m.group(2) in table[m.group(1)]:
                left.append(m.group(0))
        # sheet-style stat without exactly two decimals, anywhere ("Strength: 150", "Strength: 3.4")
        left += [m.group(0) for m in re.finditer(rf"\b(?:{STAT_NAMES}): \d[\d,]*(?:\.\d+)?\b", part)
                 if not re.fullmatch(rf"\w+: {F.D}", m.group(0)) and m.group(0) not in left]
        # EXP in the old whole-number display
        left += [m.group(0) for m in EXP_NOTICE_OLD.finditer(part)]
        left += [m.group(0) for m in EXP_PROSE.finditer(part)
                 if m.group(2) in (gains if "+" in m.group(1) else totals)]
        left += [m.group(0) for m in AFTER_NOTICE.finditer(part) if m.group(2) in totals]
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
