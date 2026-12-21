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

REBALANCE (2026-12-21, the early-growth rebalance): when the DATA changes (tools/game/data/), the same planned events
give new numbers, and every quote of the old numbers must follow. `rebalance --from REV` replays the planned log
(fixtures/planned-ch01-11.json, without its number-pinning expects) under the data files as they were at git
revision REV and under the data files now, event by event, and pairs up what each version showed at the same point:
  - fenced sheet blocks: the point whose old sheet holds every line of the block, rendered again from the new data;
  - a stat value after a stat's name ("Strength 2.70", "Toughness 2.94 to 2.95"), in two decimals or the retired x100;
  - "by heart (276, 295, 253)": the remembered values, matched to the stat names before them;
  - EXP: notices, "EXP 1.55", "EXP 0.05 to 1.55", "(2.47;" after a notice, and gains quoted as "+0.44";
  - "mean 3.79" (his mean at a point), the molt-proximity percent ("76%"), and the hawk-fight rows of
    system-math 5.3 (win and loss percents to one decimal, rounded ones like "47%", and "bracing adds 2.9 points");
  - hardness quoted next to its material's name ("throat (3.0)", "hide 5.5"), for materials whose hardness changed;
  - finally any two-decimal token (bite powers like "3.74", EXP like "0.08") whose old value meant exactly one thing
    and whose new value differs. A token whose old value meant two things (Endurance 2.47 and EXP 2.47) is only ever
    replaced in one of the contexts above.
A replaced value is never replaced twice. Prose that only implies a number ("nearly double", "eight beetles") is
not touched: `rebalance` lists it as a warning for a person to fix from the engine's numbers.
Run `rebalance` once, on files that still quote the old numbers: a new value that happens to equal some other old
value would be mapped again on a second run (the check below can't tell those apart either).
`rebalance-check --from REV FILE...` exits 1 if a file still quotes an old value that changed (unique tokens only).

Usage: python3 tools/game/regen_display.py check  FILE...   exit 1 if a file quotes an old-format display value
       python3 tools/game/regen_display.py write  FILE...   rewrite the files in place
       python3 tools/game/regen_display.py rebalance --from REV FILE...         rewrite quotes of old numbers
       python3 tools/game/regen_display.py rebalance-check --from REV FILE...   exit 1 if old numbers are left
       python3 tools/game/regen_display.py tables      print the engine's tables for system-math 2.1, 5.3 and 8
"""
import copy
import pathlib
import re
import subprocess
import sys
import tempfile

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


# ---------------------------------------------------------------- rebalance: old data -> new data, same events

ROOT = HERE.parent.parent
DATA_FILES = ("rules", "creatures", "skills", "combos", "stages", "classes", "items", "people")
MARK_OPEN, MARK_CLOSE = "\x00", "\x01"            # around a replaced value while the passes run: never replaced twice
TOKEN2 = r"(?<![\d.,\x00])\d{1,3}(?:,\d{3})*\.\d\d(?![\d\x01])"          # a two-decimal token: 3.74, 1,234.56


def data_at(rev):
    """The data files as they were at git revision `rev`, loaded by the engine."""
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="regen-data-"))
    for name in DATA_FILES:
        r = subprocess.run(["git", "show", f"{rev}:tools/game/data/{name}.json"], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"git show {rev}:tools/game/data/{name}.json failed: {r.stderr.strip()}")
        (tmp / f"{name}.json").write_text(r.stdout, encoding="utf-8")
    return E.Data(tmp)


def plan_events():
    """The planned log without the expects that pin numbers (they hold one version's values); stage expects stay."""
    return [e for e in samples.planned_ch01_11() if not (e["event"] == "expect" and e.get("what") in ("stat", "exp"))]


class Map:
    """old display string -> new display string; an old string that meant two different new ones is ambiguous."""

    def __init__(self, name):
        self.name, self.m, self.bad = name, {}, set()

    def add(self, old, new):
        if old in self.m and self.m[old] != new:
            self.bad.add(old)
        self.m.setdefault(old, new)

    def get(self, old):
        return None if old in self.bad else self.m.get(old)

    def changed(self):
        return {k: v for k, v in self.m.items() if k not in self.bad and k != v}


def _fight_rows(data, evs):
    """The hawk-fight rows of system-math 5.3 (and PlannedBatch.test_calibration_table) for one data version."""
    def idx(ch, event, thing=None, note=None):
        for i, e in enumerate(evs):
            if e["chapter"] == ch and e["event"] == event and (thing is None or e.get("thing") == thing) \
                    and (note is None or note in e.get("note", "")):
                return i
        raise KeyError((ch, event, thing, note))

    def upto(i):
        return E.replay(evs, data, upto=i + 1)

    def run(w, b, cond=(), sit=(), named=None):
        a = E.fighter_him(w, named=named, conditions=list(cond))
        r = E.simulate(a, E.fighter_creature(data, b, situations=list(sit)))
        return r["win"] * 100, r["loss"] * 100
    w03, pre = upto(idx("0003", "eat", "hawk egg")), upto(idx("0010", "eat", "hawk egg"))
    turn = upto(idx("0010", "use_skill", note="second latch"))
    after = E.replay(evs, data)
    bc, jam = ["bite", "climbing"], ["wings_jammed"]
    rows = {"0003 lip": run(w03, "hawk"), "0003 crack": run(w03, "hawk", (), jam), "lip": run(pre, "hawk"),
            "crack": run(pre, "hawk", (), jam), "braced": run(pre, "hawk", ["braced"], jam, bc),
            "turn": run(turn, "hawk", ["braced"], jam, bc), "0011 ledge": run(after, "hawk"),
            "0011 braced": run(after, "hawk", ["braced"], (), bc)}
    return rows


class Rebalance:
    def __init__(self, old_data, new_data):
        self.old, self.new = old_data, new_data
        evs = plan_events()
        ow, nw = E.World(old_data), E.World(new_data)
        self.pairs = []
        self.stat = {s: Map(s) for s in F.STATS}
        self.exp_total, self.exp_gain, self.mean, self.power, self.pct = (Map(n) for n in ("EXP", "gain", "mean", "power", "%"))
        for i, e in enumerate(evs):
            ow.apply(e, i)
            nw.apply(e, i)
            if "him" not in ow.actors:
                continue
            o, n = ow.him, nw.him
            ro, rn = ow.records[-1], nw.records[-1]
            if ro["exp"] is not None and ro["exp"] >= 1:
                self.exp_gain.add(E.fmt_exp(ro["exp"]), E.fmt_exp(rn["exp"]))
            self.exp_total.add(E.fmt_exp(o.exp), E.fmt_exp(n.exp))
            if not o.molting() and not n.molting():
                for s in F.STATS:
                    self.stat[s].add(E.fmt_stat(o.stats[s]), E.fmt_stat(n.stats[s]))
                    self.stat[s].add(old_stat(o.stats[s]), E.fmt_stat(n.stats[s]))      # the retired x100 display
                self.mean.add(f"{E.mean(o.stats):.2f}", f"{E.mean(n.stats):.2f}")
                for named in (["bite"],):
                    self.power.add(f"{ow._bite_power(o, named):.2f}", f"{nw._bite_power(n, named):.2f}")
                for a, b in zip(ow.carry_limits(o), nw.carry_limits(n)):                  # jaws carry, drag (kg)
                    self.power.add(f"{a:.2f}", f"{b:.2f}")
            if o.molting() and n.molting():                                           # soft bite inside the window
                self.power.add(f"{ow._bite_power(o, ['bite']):.2f}", f"{nw._bite_power(n, ['bite']):.2f}")
            po, pn = E.proximity(ow), E.proximity(nw)
            if not o.molting():
                self.pct.add(f"{round(po['frac'] * 100)}%", f"{round(pn['frac'] * 100)}%")
            self.pairs.append((copy.deepcopy(ow), copy.deepcopy(nw)))
        fo, fn = _fight_rows(old_data, evs), _fight_rows(new_data, evs)
        for k in fo:
            for j in (0, 1):
                self.pct.add(f"{fo[k][j]:.1f}%", f"{fn[k][j]:.1f}%")
                self.pct.add(f"{round(fo[k][j])}%", f"{round(fn[k][j])}%")
        gap = lambda r: f"{round(r['braced'][0], 1) - round(r['crack'][0], 1):.1f}"     # noqa: E731 (as the rows read)
        self.bracing = (gap(fo), gap(fn))
        # materials whose hardness changed: (words before the number, old, new)
        self.hard = []
        for ck, c in old_data.creatures.items():
            for mk, m in c.get("materials", {}).items():
                nm = new_data.creatures.get(ck, {}).get("materials", {}).get(mk)
                if nm and nm["hardness"] != m["hardness"]:
                    self.hard.append((mk, m["hardness"], nm["hardness"]))
        count = {}
        for c in old_data.creatures.values():
            for m in c.get("materials", {}).values():
                count[m["hardness"]] = count.get(m["hardness"], 0) + 1
        self.hard_unique = [(o, n) for _, o, n in self.hard if count[o] == 1]
        # unique two-decimal tokens: an old value that meant exactly one thing and changed
        meaning = {}
        for mp in [*self.stat.values(), self.exp_total, self.exp_gain, self.mean, self.power]:
            for k, v in mp.m.items():
                if re.fullmatch(TOKEN2, k):
                    meaning.setdefault(k, set()).add(None if k in mp.bad else v)
        self.unique = {k: next(iter(v)) for k, v in meaning.items() if len(v) == 1 and None not in v and next(iter(v)) != k}
        self.ambiguous = sorted(k for k, v in meaning.items() if len(v) > 1 and any(x != k for x in v if x))

    # --- passes
    def regen_block(self, lines):
        fields = []
        for line in lines:
            if not line.strip() or line.strip() in (F.SKILLS_HEADING, F.BAR):
                continue
            got = parse_line(line)
            if got is None:
                return None
            fields.append(got)
        if len(fields) < 2 and not any(f in F.FIELDS for f, _ in fields):
            return None
        for ow, nw in reversed(self.pairs):
            have = E.sheet_lines(ow)
            have.update({n: r for n, r in have.pop("_skills")})
            if all(have.get(f) == v for f, v in fields):
                only = [f for f, _ in fields]
                full = set(only) >= set(F.FIELDS)
                return E.render_sheet(nw, only=None if full else only).split("\n")
        return None

    def run(self, text):
        changes = []

        def mark(old, new, why):
            if old != new:
                changes.append(f"{why}: {old} -> {new}")
            return MARK_OPEN + new + MARK_CLOSE

        # 1. fenced sheet blocks
        parts = text.split("```")
        for k in range(1, len(parts), 2):
            lines = parts[k].strip("\n").split("\n")
            new = self.regen_block(lines)
            if new is not None and new != lines:
                parts[k] = "\n" + "\n".join(new) + "\n"
                changes.append(f"sheet block -> engine ({len(new)} lines)")
        text = "```".join(parts)

        def prose(fn):
            nonlocal text
            ps = text.split("```")
            for k in range(0, len(ps), 2):
                ps[k] = fn(ps[k])
            text = "```".join(ps)

        # 2. a stat's values after its name, up to the next stat name, line end, table cell or sentence end
        def stat_span(part):
            def fix(m):
                stat, span = m.group(1), m.group(2)

                def sub(v):
                    new = self.stat[stat].get(v.group(0))
                    return v.group(0) if new is None else mark(v.group(0), new, stat)
                return stat + re.sub(rf"(?<![\d.,\x00])(?:\d+\.\d\d|\d{{1,3}}(?:,\d{{3}})*)(?![\d\x01]|\.\d)", sub, span)
            return re.sub(rf"\b({STAT_NAMES})\b((?:(?!\b(?:{STAT_NAMES})\b)[^\n|);:]){{0,600}}?)(?=\b(?:{STAT_NAMES})\b|[\n|);:]|\. |$)",
                          fix, part)
        prose(stat_span)

        # 3. "by heart (a, b, c)": the values belong to the last stat names before it on the line
        def heart(part):
            def fix(m):
                vals = [v.strip() for v in m.group(1).split(",")]
                line_start = part.rfind("\n", 0, m.start()) + 1
                names = re.findall(rf"\b({STAT_NAMES})\b", part[line_start:m.start()])
                if len(names) < len(vals):
                    return m.group(0)
                names = names[-len(vals):]
                out = []
                for n, v in zip(names, vals):
                    new = self.stat[n].get(v.strip(MARK_OPEN + MARK_CLOSE))
                    if new is None:
                        return m.group(0)
                    out.append(mark(v, new, f"{n} by heart"))
                return "by heart (" + ", ".join(out) + ")"
            return re.sub(r"by heart \(([\d., ]+)\)", fix, part)
        prose(heart)

        # 3b. "the 1.50 he hatched with": the last stat named before it on the line, at hatching
        def hatched(part):
            def fix(m):
                line_start = part.rfind("\n", 0, m.start()) + 1
                names = re.findall(rf"\b({STAT_NAMES})\b", part[line_start:m.start()])
                new = self.stat[names[-1]].get(m.group(1)) if names else None
                return (mark(m.group(1), new, f"{names[-1]} at hatching") if new else m.group(1)) + m.group(2)
            return re.sub(rf"({TOKEN2})( (?:he|you) hatched with)", fix, part)
        prose(hatched)

        # 4. EXP: notices, "EXP x (to y)", a running total right after a notice, "+x" gains
        def exp(part):
            part = re.sub(rf"【EXP \+({TOKEN2})】",
                          lambda m: "【EXP +" + (mark(m.group(1), self.exp_gain.get(m.group(1)), "notice")
                                                if self.exp_gain.get(m.group(1)) else m.group(1)) + "】", part)

            def tot(m):
                v = m.group(2)
                new = (self.exp_gain if "+" in m.group(1) else self.exp_total).get(v)
                return m.group(1) + (mark(v, new, "EXP") if new else v)
            part = re.sub(rf"(\bEXP:? \+?)({TOKEN2})", tot, part)
            part = re.sub(rf"((?:\bto|of a hidden) )({TOKEN2})",
                          lambda m: m.group(1) + (mark(m.group(2), self.exp_total.get(m.group(2)), "EXP")
                                                  if self.exp_total.get(m.group(2)) and re.search(r"EXP[^.\n]{0,12}$", part[:m.start()]) else m.group(2)), part)
            part = re.sub(rf"(\bEXP unchanged \()({TOKEN2})(?=\))",
                          lambda m: m.group(1) + (mark(m.group(2), self.exp_total.get(m.group(2)), "EXP")
                                                  if self.exp_total.get(m.group(2)) else m.group(2)), part)
            part = re.sub(rf"(【EXP \+[^】]*】`? \()({TOKEN2})(?=[);,])",
                          lambda m: m.group(1) + (mark(m.group(2), self.exp_total.get(m.group(2)), "EXP after a notice")
                                                  if self.exp_total.get(m.group(2)) else m.group(2)), part)
            part = re.sub(rf"(?<![\w\x00])\+({TOKEN2})",
                          lambda m: "+" + (mark(m.group(1), self.exp_gain.get(m.group(1)), "gain")
                                           if self.exp_gain.get(m.group(1)) else m.group(1)), part)
            return part
        prose(exp)

        # 5. his mean, percents, bracing
        def misc(part):
            part = re.sub(rf"(\bmean )({TOKEN2})",
                          lambda m: m.group(1) + (mark(m.group(2), self.mean.get(m.group(2)), "mean")
                                                  if self.mean.get(m.group(2)) else m.group(2)), part)
            part = re.sub(r"(?<![\d.,\x00])(\d{1,3}(?:\.\d)?%)",
                          lambda m: mark(m.group(1), self.pct.get(m.group(1)), "percent") if self.pct.get(m.group(1)) else m.group(1), part)
            o, n = self.bracing
            part = re.sub(rf"(bracing adds ){re.escape(o)}( points?)", lambda m: m.group(1) + mark(o, n, "bracing") + m.group(2), part)
            return part
        prose(misc)

        # 6. hardness next to its material's name; a hardness that belongs to one material only, anywhere
        def hard(part):
            for o, n in self.hard_unique:                                             # "against 5.5": only the hide is 5.5
                part = re.sub(rf"(\bagainst ){re.escape(_hfmt(o))}(?![\d]|\.\d)",
                              lambda m: m.group(1) + mark(_hfmt(o), _hfmt(n), "hardness"), part)
            for word, o, n in self.hard:
                part = re.sub(rf"(\b{re.escape(word)}\b[^\d\n\x00]{{0,25}}?\(?)(?<![\d.]){re.escape(_hfmt(o))}(?![\d]|\.\d)",
                              lambda m: m.group(1) + mark(_hfmt(o), _hfmt(n), f"{word} hardness"), part)
            return part
        prose(hard)

        # 7. two-decimal tokens whose old value meant exactly one thing
        def uniq(part):
            return re.sub(TOKEN2, lambda m: mark(m.group(0), self.unique[m.group(0)], "unique value")
                          if m.group(0) in self.unique else m.group(0), part)
        prose(uniq)
        text = text.replace(MARK_OPEN, "").replace(MARK_CLOSE, "")
        return text, changes

    def left(self, text):
        """Old values that changed and still appear (unique tokens, fight percents, changed-material hardness)."""
        out = []
        now = {v for mp in [*self.stat.values(), self.exp_total, self.exp_gain, self.mean, self.power] for v in mp.m.values()}
        for k, part in enumerate(text.split("```")):
            if k % 2:
                continue
            out += [m.group(0) for m in re.finditer(TOKEN2, part) if m.group(0) in self.unique and m.group(0) not in now]
            out += [m.group(1) for m in re.finditer(r"(?<![\d.,])(\d{1,3}\.\d%)", part) if m.group(1) in self.pct.changed()]
            for word, o, n in self.hard:
                out += [m.group(0) for m in re.finditer(rf"\b{re.escape(word)}\b[^\d\n]{{0,25}}?\(?(?<![\d.]){re.escape(_hfmt(o))}(?![\d]|\.\d)", part)]
        return out


def _hfmt(h):
    """A hardness as the docs write it: 3.0, 5.5, 3.75, 35."""
    return str(int(h)) if float(h).is_integer() and h >= 10 else (f"{h:.1f}" if round(h, 1) == h else f"{h:g}")


IMPLIED = re.compile(r"\b(?:(?:nearly|almost|more than|over|about) (?:double|twice|half|\w+ times)|\w+ beetles)\b", re.I)


def rebalance_main(args):
    if len(args) < 3 or args[0] != "--from":
        sys.exit(__doc__)
    rev, files = args[1], args[2:]
    rb = Rebalance(data_at(rev), E.Data())
    bad = False
    for f in files:
        p = pathlib.Path(f)
        text = p.read_text(encoding="utf-8")
        if sys.argv[1] == "rebalance":
            new, changes = rb.run(text)
            if new != text:
                p.write_text(new, encoding="utf-8")
            print(f"{f}: {len(changes)} change(s)")
            for c in changes:
                print("  " + c)
            for m in IMPLIED.finditer(new):
                line = new[:m.start()].count("\n") + 1
                print(f"  warning: line {line} implies a number ('{m.group(0)}'): check it against the new values by hand")
            text = new
        left = rb.left(text)
        if left:
            bad = True
            print(f"{f}: old values left: " + "; ".join(left))
    if rb.ambiguous:
        print("note: old values that meant two things (replaced only in context): " + ", ".join(rb.ambiguous))
    sys.exit(1 if bad else 0)


def spec_tables():
    """The engine-printed tables of bible/system-math.md 2.1, 5.3 and 8 (and the facts quoted around them), as markdown."""
    D = E.Data()
    evs = plan_events()
    out = []
    w = E.World(D)
    total = 0
    out.append("## 2.1 worked example (planned log)\n")
    out.append("| Ch | Day | Event | M before | rel | n | Portion (kg) | EXP | Total |\n|---|---|---|---|---|---|---|---|---|")
    for i, e in enumerate(evs):
        w.apply(e, i)
        r = w.records[-1]
        if r["exp"] is None:
            continue
        m = re.match(r"M ([\d.]+), rel ([\d.]+), n (\d+)", r["derived"][0])
        c = D.creature(e["thing"])
        raw = c["G"] * (0.4 if e["event"] == "kill" else 0.6) * float(e.get("portion", 1)) * float(m.group(2)) \
            / (1 + (D.rules["exp"]["step_weak"] if c["P"] < float(m.group(1)) else D.rules["exp"]["step_strong"]) * int(m.group(3)))
        total += r["exp"]
        por = f"{e['portion']} ({e['kg']})" if e["event"] == "eat" else ""
        out.append(f"| {e['chapter']} | {e['day']} | {e['event']} {e['thing']} (G {c['G']}, P {c['P']:g}) | {m.group(1)} | "
                   f"{m.group(2)} | {m.group(3)} | {por} | {raw:.2f} → **{r['exp']}** | {total} |")
    out.append("\nSheet values (as shown), after each chapter:")
    for ch in ("0003", "0004", "0005", "0008", "0009", "0010", "0011"):
        ww = E.replay(evs, D, upto=E.index_after_chapter(evs, ch))
        L = E.sheet_lines(ww)
        p = E.proximity(ww)
        out.append(f"- after {ch}: EXP {L['EXP']}; " + ", ".join(f"{s} {L[s]}" for s in F.STATS)
                   + f"; mean {E.mean(ww.him.stats):.2f}; {round(p['frac'] * 100)}% to the next molt ({p['band']})")
    out.append("\n## 5.3 calibration (10,000 runs, seed 1)\n")
    rows = _fight_rows(D, evs)
    for k, (win, loss) in rows.items():
        out.append(f"- {k}: win {win:.1f}%, loss {loss:.1f}%")
    out.append("\n## 8 trajectory (sample diet from ch 11)\n")
    world, snaps = samples.arc1_world()
    out.append("| After ch | EXP | Stage | Str | Tou | Spd | End | Sen | Mean | ×adult |\n|---|---|---|---|---|---|---|---|---|---|")
    for ch in ("0003", "0004", "0009", "0010", "0011", "0015", "0020", "0025", "0030", "0040", "0050", "0060"):
        h = snaps[ch].him
        out.append(f"| {ch} | {h.exp:,} | {h.stage} | " + " | ".join(f"{h.stats[s]:.1f}" for s in F.STATS)
                   + f" | {E.mean(h.stats):.2f} | {E.mean(h.stats) / 10:.2f} |")
    first = {}
    for ch in sorted(snaps):
        first.setdefault(snaps[ch].him.stage, ch)
    best = min(c for c, x in snaps.items() if max(x.him.stats.values()) >= 10)
    mean10 = min(c for c, x in snaps.items() if E.mean(x.him.stats) >= 10)
    out.append(f"\nmolts: { {k: v for k, v in first.items() if k} }; best stat passes 10.00 in {best}; mean passes 10.00 in {mean10}")
    h = world.him
    out.append("ch 60 sheet: " + ", ".join(f"{s} {E.fmt_stat(h.stats[s])}" for s in F.STATS) + f"; mean {E.mean(h.stats):.2f}; EXP {E.fmt_exp(h.exp)}")
    return "\n".join(out)


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "tables":
        print(spec_tables())
        return
    if len(sys.argv) >= 2 and sys.argv[1] in ("rebalance", "rebalance-check"):
        return rebalance_main(sys.argv[2:])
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
