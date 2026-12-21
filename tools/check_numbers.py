"""Check every system line in a chapter against the game engine (the "numbers from scripts" rule) and the house
format (bible/system-format.md; tools/sysfmt.py decides what is a system line and what shape it must have).

What counts as a system line (tools/sysfmt.py):
  - a window: a sheet, full or partial, between two bars of 14 ━; every line inside it, empty ones too;
  - a notice: a line that is only 【...】: 【EXP +1.50】, 【Climbing Lv. 2】, 【??? Lv. 1】, 【Level 15】.
  Inside a window the skill group starts with the heading "Skills:", then "Name Lv. N" lines (??? for the nameless one).

Rules:
  - FORMAT first, strictly: wrong brackets ([EXP +0.80]), a missing or wrong bar, a stat or EXP without its
    two decimals (the retired x100 display: Strength: 150, 【EXP +150】), "Unreadable", an empty field shown blank ("Name:" instead of "Name: --"), markup on a system
    line, sheet lines outside a window, field order, commas from 1,000: every one fails (sysfmt.format_problems).
  - A window must equal the engine's sheet (tools/game/engine.py sheet_lines, the same fmt_stat strings, never
    re-rounded) at ONE point of the chapter: just before its first event, or after any of its events.
    A window with a filled-in Name is that person's sheet (tools/game/data/people.json); otherwise it's his.
    "--" stat lines therefore pass only inside a molt window, his Storage is "--", and the counter's label is EXP.
  - Notices must be notices the engine gave for this chapter's events, in the same order (a chapter may leave
    some out; those are listed, not failed). Any stage or molt notice fails (the system shows nothing at a molt).

Log the chapter's events in state/arc-NN.json first (python3 tools/game/cli.py preview ... helps). The log is
every state/arc-NN.json in arc order (tools/game/cli.py load_events), so a chapter in any arc checks against
everything before it; inserts like 0154a sort after 0154 (engine.chapter_key).
Usage: python3 tools/check_numbers.py chapters/arc-NN/NNNN.md   (or a number like 0154; exit 1 on a mismatch)
"""
import copy
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "game"))
import engine as E  # noqa: E402
import cli  # noqa: E402
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chapters as C  # noqa: E402
import sysfmt as F  # noqa: E402


def parse(text, data=None):
    """Returns (blocks, notices). blocks: one per window, [(lineno, field, value)] read loosely (so a typo is
    named); notices: [(lineno, text)] for every 【...】 line, well-formed or not (format_problems judges shape)."""
    sc = F.scan(text)
    blocks = []
    for top, bot in sc.windows:
        idx = [i for i in range(len(sc.lines)) if sc.kinds[i] == "window"
               and (top is None or i > top) and (bot is None or i < bot)]
        if top is not None and bot is not None:
            idx = list(range(top + 1, bot))
        b = F.window_fields([(i + 1, sc.lines[i]) for i in idx])
        if b:
            blocks.append(b)
    notices = [(i + 1, sc.lines[i].strip()) for i, k in enumerate(sc.kinds) if k == "notice"]
    return blocks, notices


def block_problems(block, world, data):
    """Mismatches of one block against the engine's sheet in `world` (empty list = matches)."""
    names = {v for _, f, v in block if f == "Name" and v and v != F.EMPTY}
    who = "him"
    if names:
        name = names.pop()
        hits = [k for k, a in world.actors.items() if a.kind == "person" and a.name == name]
        if not hits:
            return [f"a sheet for {name!r}, who isn't in tools/game/data/people.json"]
        who = hits[0]
    if who not in world.actors:
        return ["he hasn't hatched at this point"]
    want = E.sheet_lines(world, who)
    skills = {}
    for n, r in want["_skills"]:
        skills.setdefault(n, []).append(r)
    bad = []
    lab = data.rules["display"]["exp_label"]
    for no, field, val in block:
        if field.startswith("?"):
            bad.append(f"line {no}: {field[1:]!r} is not a field or skill the system has (unknown name, or a typo)")
        elif field not in want and field not in skills and field[:1].isupper() and not re.match(r"^\d+$", val):
            bad.append(f"line {no}: {field!r} is not a field or skill the system has (unknown name, or a typo)")
        elif field == "Growth":
            bad.append(f"line {no}: the counter's label is {lab}, not Growth")
        elif field in want and field != "_skills":
            if val != want[field]:
                bad.append(f"line {no}: {field}: chapter shows {val!r}, engine shows {want[field]!r}")
        else:
            if field not in skills:
                bad.append(f"line {no}: {F.skill_line(field, val)} is not on the engine's sheet (no such skill noticed yet)")
            elif val not in skills[field]:
                bad.append(f"line {no}: {field or F.SKILL_UNNAMED}: chapter shows {F.skill_line(field, val)}, "
                           f"engine shows {' or '.join(F.skill_line(field, r) for r in skills[field])}")
    # skills in the order he got them (system-format 2.4): the window's skill lines follow the engine's order
    order = {}
    for n, _ in want["_skills"]:
        order.setdefault(n, len(order))
    last = None
    for no, field, val in block:
        if field in order and field not in want:
            if last is not None and order[field] < order[last[1]]:
                bad.append(f"line {no}: {field or '??? (the nameless skill)'} comes before {last[1] or '??? (the nameless skill)'} "
                           f"on the sheet (skills in the order he got them)")
            last = (no, field)
    return bad


def check(path, events=None, data=None):
    """Returns (ok, report lines)."""
    path = C.resolve(path) or pathlib.Path(path)
    num = path.stem
    data = data or E.Data()
    text = path.read_text(encoding="utf-8")
    fmt = F.format_problems(text)
    blocks, notices = parse(text, data)
    if not blocks and not notices and not fmt:
        return True, [f"numbers: no system lines in {num}; nothing to check"]
    events = cli.load_events() if events is None else events
    idx = [i for i, e in enumerate(events) if e["chapter"] == num]
    if idx:
        points = list(range(idx[0], idx[-1] + 2))           # before the first event .. after the last
    else:
        points = [E.index_after_chapter(events, num)]
    w = E.replay(events[: points[0]], data)
    worlds = {points[0]: copy.deepcopy(w)}
    for k in points[1:]:
        w.apply(events[k - 1], k - 1)
        worlds[k] = copy.deepcopy(w)
    report, ok = [], True
    # Narration never repeats the system's numbers (system-format "never narrate the numbers again"; author,
    # 2026-12-21: "The first goat had given him 1.50. This one gave 0.80." gave the author the ick).
    inside = False
    for no, line in enumerate(text.splitlines(), 1):
        if F.is_bar(line):
            inside = not inside; continue
        if inside or F.is_notice(line):
            continue
        for m in re.finditer(r"(?<![\w.])\d+\.\d{2}(?!\d|\.\d)", line):
            ok = False
            report.append(f"line {no}: narration repeats a system number ({m.group(0)}): let the window/notice carry it and show his reaction instead")
    if fmt:
        ok = False
        report.append("system text breaks the house format (bible/system-format.md, tools/sysfmt.py):")
        report += [f"  - line {no}: {msg}" for no, msg in fmt]
    for bi, block in enumerate(blocks, 1):
        results = {k: block_problems(block, worlds[k], data) for k in points}
        good = [k for k, p in results.items() if not p]
        if good:
            continue
        ok = False
        best = min(points, key=lambda k: (len(results[k]), -k))
        report.append(f"sheet block {bi} (line {block[0][0]}) matches no point of {num}'s events; closest is after event #{best - 1}:")
        report += ["  - " + p for p in results[best]]
    # notices: an in-order subsequence of what the engine gave in this chapter
    final = worlds[points[-1]]
    given = [(r["index"], n["text"]) for r in final.records if r["event"]["chapter"] == num for n in r["notices"]]
    j = 0
    for no, text in notices:
        k = j
        while k < len(given) and given[k][1] != text:
            k += 1
        if k == len(given):
            ok = False
            later = any(t == text for _, t in given[:j])
            why = "out of order with the notices before it" if later else "the engine gave no such notice in this chapter"
            if re.match(r"^【\s*(stage|molt|evolution)", text, re.I):
                why = "the system shows nothing at a molt (system-math 2.5)"
            report.append(f"line {no}: notice {text}: {why}")
        else:
            j = k + 1
    shown = {t for _, t in notices}
    unshown = [t for _, t in given if t not in shown]
    if ok:
        n_lines = sum(len(b) for b in blocks)
        report.insert(0, f"numbers: {n_lines} sheet lines in {len(blocks)} window(s) and {len(notices)} notice(s) in {num} all match the engine and the house format")
        if unshown:
            report.append("  (engine notices this chapter doesn't show: " + " ".join(unshown) + ")")
    else:
        report.insert(0, f"numbers: MISMATCH in {num} (log the chapter's events in state/arc-NN.json first; numbers and sheets only from tools/game/cli.py, copied exactly)")
    return ok, report


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        ok, report = check(sys.argv[1])
    except E.GameError as e:
        print(f"numbers: the event log is invalid: {e}")
        sys.exit(1)
    print("\n".join(report))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
