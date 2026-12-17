"""Check every system line in a chapter against the game engine (the "numbers from scripts" rule).

What counts as a system line (any markup or quotes around it are ignored):
  - sheet lines: Name, Race, Class, Level, EXP, Storage, the five stats, skill and combo lines
    ("Climbing: 2", ": 1" for a skill the system can't name); a run of them is one sheet block;
  - notices: a line that is only "[...]": "[EXP +150]", "[Climbing: 2]", "[: 1]", "[Level 15]".

Rules:
  - A sheet block must equal the engine's sheet (tools/game/engine.py sheet_lines, the same fmt_stat strings,
    never re-rounded) at ONE point of the chapter: just before its first event, or after any of its events.
    A block with a filled-in Name is that person's sheet (tools/game/data/people.json); otherwise it's his.
    Blank stat lines therefore pass only inside a molt window, Storage must be blank on his sheet, and the
    counter's label is EXP (a "Growth:" line fails).
  - Notices must be notices the engine gave for this chapter's events, in the same order (a chapter may leave
    some out; those are listed, not failed). Anything else in brackets on its own line fails, including any
    stage or molt notice (the system shows nothing at a molt).

Log the chapter's events in state/arc-NN.json first (python3 tools/game/cli.py preview ... helps). The log is
every state/arc-NN.json in arc order (tools/game/cli.py load_events), so a chapter in any arc checks against
everything before it; inserts like 0154a sort after 0154 (engine.chapter_key).
Usage: python3 tools/check_numbers.py chapters/arc-NN/NNNN.md   (or a number like 0154; exit 1 on a mismatch)
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "game"))
import engine as E  # noqa: E402
import cli  # noqa: E402
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chapters as C  # noqa: E402

STRIP = " \t>*_‘’'\"“”`"


def clean(line):
    return line.strip().strip(STRIP).strip()


def parse(text, data):
    """Returns (blocks, notices). blocks: [[(lineno, field, value)]]; notices: [(lineno, text)]."""
    known = ["Name", "Race", "Class", "Level", data.rules["display"]["exp_label"], "Growth", "Storage"] + data.STATS
    known += [s["name"] for s in list(data.skills.values()) + list(data.combos.values()) if s["name"]]
    field_re = re.compile(r"^(" + "|".join(re.escape(k) for k in sorted(known, key=len, reverse=True)) + r")[ \t]*:[ \t]*(.*)$")
    blank_skill = re.compile(r"^:[ \t]*(\d+)$")
    generic = re.compile(r"^([A-Z][\w' -]{0,30})[ \t]*:[ \t]*(\d[\d,.]*(?: of [\d,]+)?)?$")
    notice_re = re.compile(r"^\[[^\[\]]*\]$")
    blocks, notices, cur = [], [], None
    for no, raw in enumerate(text.splitlines(), 1):
        line = clean(raw)
        if not line:
            continue                                   # blank lines don't break a block
        m = field_re.match(line)
        b = blank_skill.match(line)
        if m or b or (cur is not None and generic.match(line)):
            if cur is None:
                cur = []
                blocks.append(cur)
            if m:
                cur.append((no, m.group(1), m.group(2).strip().strip(STRIP)))
            elif b:
                cur.append((no, "", b.group(1)))
            else:
                g = generic.match(line)
                cur.append((no, "?" + g.group(1), (g.group(2) or "").strip()))
            continue
        cur = None
        if notice_re.match(line):
            notices.append((no, line))
    return blocks, notices


def block_problems(block, world, data):
    """Mismatches of one block against the engine's sheet in `world` (empty list = matches)."""
    names = {v for _, f, v in block if f == "Name" and v}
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
        elif field == "Growth":
            bad.append(f"line {no}: the counter's label is {lab}, not Growth")
        elif field in want and field != "_skills":
            if val != want[field]:
                bad.append(f"line {no}: {field}: chapter shows {val!r}, engine shows {want[field]!r}")
        else:
            label = field or "(blank-name skill)"
            if field not in skills:
                bad.append(f"line {no}: {label}: {val} is not on the engine's sheet (no such skill noticed yet)")
            elif val not in skills[field]:
                bad.append(f"line {no}: {label}: chapter shows {val}, engine shows {' or '.join(skills[field])}")
    return bad


def check(path, events=None, data=None):
    """Returns (ok, report lines)."""
    path = C.resolve(path) or pathlib.Path(path)
    num = path.stem
    data = data or E.Data()
    blocks, notices = parse(path.read_text(encoding="utf-8"), data)
    if not blocks and not notices:
        return True, [f"numbers: no system lines in {num}; nothing to check"]
    events = cli.load_events() if events is None else events
    idx = [i for i, e in enumerate(events) if e["chapter"] == num]
    if idx:
        points = list(range(idx[0], idx[-1] + 2))           # before the first event .. after the last
    else:
        points = [E.index_after_chapter(events, num)]
    import copy
    w = E.replay(events[: points[0]], data)
    worlds = {points[0]: copy.deepcopy(w)}
    for k in points[1:]:
        w.apply(events[k - 1], k - 1)
        worlds[k] = copy.deepcopy(w)
    report, ok = [], True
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
            if re.match(r"^\[\s*(stage|molt|evolution)", text, re.I):
                why = "the system shows nothing at a molt (system-math 2.5)"
            report.append(f"line {no}: notice {text}: {why}")
        else:
            j = k + 1
    shown = {t for _, t in notices}
    unshown = [t for _, t in given if t not in shown]
    if ok:
        n_lines = sum(len(b) for b in blocks)
        report.insert(0, f"numbers: {n_lines} sheet lines in {len(blocks)} block(s) and {len(notices)} notice(s) in {num} all match the engine")
        if unshown:
            report.append("  (engine notices this chapter doesn't show: " + " ".join(unshown) + ")")
    else:
        report.insert(0, f"numbers: MISMATCH in {num} (log the chapter's events in state/arc-NN.json first; numbers only from tools/game/cli.py)")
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
