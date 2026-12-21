"""Test the growth curve's promises (bible/system-math.md, power-system.md "Growth is the main pleasure"),
the tools/stats.py wrapper, and tools/check_numbers.py, all through the engine in tools/game/.

The diets here are SAMPLES (tools/game/samples.py), not canon; none of it is in state/arc-01.json.
The engine's own tests (every worked example in the spec) are tools/game/test_engine.py.

Usage: python3 tools/test_stats.py     (exit 1 on any failure)
"""
import pathlib
import subprocess
import sys
import tempfile

TOOLS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS / "game"))
sys.path.insert(0, str(TOOLS))
import engine as E  # noqa: E402
import samples  # noqa: E402
import check_numbers as CN  # noqa: E402

D = E.Data()
S = D.STATS
ok = True


def check(cond, msg):
    global ok
    print(("ok   " if cond else "FAIL ") + msg)
    ok &= bool(cond)


def ev(chapter, day, event, **kw):
    return {"chapter": chapter, "day": day, "event": event, **kw}


HATCH = ev("0001", 1, "hatch")
w0 = E.replay([HATCH], D)
h0 = w0.him
x = lambda t, act, n=0: w0._exp(h0, D.creature(t), act, 1.0, 1.0, n)[0]  # noqa: E731

# --- the EXP rule
hatch = D.rules["him"]["hatchling"]
check(all(hatch[s] < D.rules["humans"]["anchor"] for s in S), "hatchling is below an untrained adult on every stat")
check(x("hawk", "kill") > 5 * x("lizard", "kill"), f"stronger prey gives far more (a hawk {x('hawk', 'kill')} > 5 lizards)")
check(x("beetle", "kill") == 0, "killing a beetle gives nothing (0005; no notice)")
check([x("lizard", "eat", n) for n in range(8)][-1] == 0, "weak food wears out to 0 (no minimum: the grinding guard)")
goat = [w0._exp(h0, D.creature("mountain goat"), "eat", 0.25, 1, n)[0] for n in range(6)]
check(goat[1] < goat[0] and goat[5] > goat[0] / 2.5, f"strong food wears out too, but slowly {goat}")
try:
    E.replay([HATCH, ev("0002", 1, "kill", thing="hawk egg")], D)
    check(False, "can't kill an egg")
except E.GameError:
    check(True, "can't kill an egg")

# --- molts
for st in D.stages[1:5]:
    m = st["mult"]
    check(all(v > 1 for v in m.values()) and sum(m.values()) / 5 >= 1.17, f"stage {st['n']} molt raises every stat, mean x{sum(m.values()) / 5:.2f}")
check(all(D.stages[i]["per_point"] > D.stages[i + 1]["per_point"] for i in range(len(D.stages) - 1)), "a bigger body needs more food per stat point")
check(all(D.stages[i]["at"] < D.stages[i + 1]["at"] for i in range(len(D.stages) - 1)), "no last stage: thresholds keep rising (no ceiling)")

# --- grinding goes nowhere (with the stomach)
evs, day, room = [HATCH], 1, 0.0
for i in range(1000):
    if room < 0.1 - 1e-9:
        day, room = day + 1, 0.75
    evs += [ev("0002", day, "kill", thing="lizard"), ev("0002", day, "eat", thing="lizard", carcass=f"l{i}", portion=1, kg=0.1)]
    room -= 0.1
g = E.replay(evs, D).him
print(f"\n1,000 lizards killed and eaten over {day} days: EXP {g.exp}, mean {E.mean(g.stats):.2f}, stage {g.stage}")
check(g.exp <= 12 and g.stage == 0, "1,000 lizards give almost nothing and no molt")
check(goat[0] > 10 * g.exp, "one goat portion is worth more than 10x all those lizards")

# --- the ch 1-11 sample
fx = samples.ch01_11()
snap = {ch: E.replay(fx, D, upto=E.index_after_chapter(fx, ch)).him for ch in ("0003", "0004", "0009", "0010", "0011")}
check(snap["0004"].exp - snap["0003"].exp >= 100, "the goat portion in 0004 is a big, visible jump (100+ EXP)")
check(snap["0009"].stage == 0 and snap["0010"].stage == 1, "first molt lands in 0010, set off by killing the hawk that beat him")
check(E.proximity(E.replay(fx, D, upto=E.index_after_chapter(fx, "0009")))["band"] == "close", "after 0009 he is 'close' (the itch)")
check(snap["0011"].rank(D, "hold_fast") == 1, "the first combo forms at the hawk kill")

# --- the arc-1 sample
w, snaps = samples.arc1_world()
first = {}
for ch in sorted(snaps):
    first.setdefault(snaps[ch].him.stage, int(ch))
print("\nSample arc 1: molts at chapters", {k: v for k, v in first.items() if k})
check(first.get(1, 99) <= 10, "stage 1 inside ch 4-10")
check(15 <= first.get(2, 0) <= 25, "stage 2 around ch 15-25")
check(30 <= first.get(3, 0) <= 45, "stage 3 around ch 30-45")
check(45 <= first.get(4, 0) <= 60, "stage 4 around ch 45-60")
gaps = [first[2] - first[1], first[3] - first[2], first[4] - first[3]]
check(gaps[0] <= 12 and min(gaps[1:]) >= gaps[0], f"stages come every ~10 chapters early, slower later {gaps}")
check(5 not in first, "no fifth molt (flight) in arc 1")
prev, jumps = snaps["0010"].him.exp, 0
for n in range(11, 61):
    c = f"{n:04d}"
    if c in snaps:
        jumps += snaps[c].him.exp - prev >= 50
        prev = snaps[c].him.exp
check(jumps >= 10, f"a big jump (50+ EXP) every few chapters ({jumps} in ch 11-60)")   # 11 since the 2026-12-21 rebalance: a stronger him takes a little less per meal (rel)
first_str = min(int(c) for c, s in snaps.items() if s.him.stats["Strength"] >= 10)
check(18 <= first_str <= 25, f"Strength, his best stat, passes an untrained adult (10) around ch 18-25 (ch {first_str})")
first_mean = min(int(c) for c, s in snaps.items() if E.mean(s.him.stats) >= 10)
check(25 <= first_mean <= 35, f"his mean passes an untrained adult around ch 25-35 (ch {first_mean})")
end = w.him.stats
hunter = D.human_stats(10, "hunter")
check(E.mean(end) > 4 * E.mean(hatch), f"arc-1 end: mean {E.mean(end):.2f}, over 4x the hatchling's {E.mean(hatch):.2f}")
check(E.mean(end) > 10, "arc-1 end: past an untrained adult on average")
check(all(end[s] < hunter[s] for s in S), "arc-1 end: still below a level-10 hunter on every stat (the sting)")

print("\nCurve (sample arc 1):  ch    EXP  stage  Str   Tou   Spd   End   Sen   mean")
for c in ["0003", "0004", "0009", "0010", "0015", "0020", "0025", "0030", "0035", "0040", "0045", "0050", "0055", "0060"]:
    if c in snaps:
        hh = snaps[c].him
        print(f"                       {c} {hh.exp:6,}  {hh.stage:5}  " + " ".join(f"{hh.stats[k]:5.1f}" for k in S) + f"  {E.mean(hh.stats):5.2f}")
for lv, cls in ((0, None), (5, "hunter"), (10, "hunter"), (20, "hunter")):
    print(f"  human level {lv:2} {cls or '':6}: mean {E.mean(D.human_stats(lv, cls)):.0f}")

# --- the stats.py wrapper keeps the old commands
# Log-reading commands run against the PLANNED fixture, never the live state/arc-NN.json (which is reset
# and rewritten as chapters are written).
print()
PLAN_LOG = TOOLS / "game" / "fixtures" / "planned-ch01-11.json"
LOG_CMDS = {"sheet", "log", "next", "preview", "fight", "validate"}


def run(*args):
    extra = ["--log", str(PLAN_LOG)] if args[0] in LOG_CMDS else []
    r = subprocess.run([sys.executable, str(TOOLS / "stats.py"), *args, *extra], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


rc, out = run("sheet", "--after", "0003")
check(rc == 0 and "EXP: 0.07\n" in out and "Race: ???" in out and "Strength: 0.50" in out and "Name: --" in out
      and out.startswith("━" * 14 + "\n"), "stats.py sheet --after 0003 (house format)")
rc, out = run("log")
check(rc == 0 and "EXP +0.07" in out, "stats.py log")
rc, out = run("next", "--after", "0003")
check(rc == 0 and "stage 0" in out, "stats.py next")
rc, out = run("human", "--level", "3", "--class", "porter")
check(rc == 0 and "Strength: 17.50" in out and "EXP: 0.00 of 16.00" in out, "stats.py human --level 3 --class porter")
rc, out = run("human")
check(rc == 0 and "Level: 0" in out and "Strength: 10.00" in out and "Class: --" in out, "stats.py human (level 0)")
rc, out = run("preview", "eat", "mountain", "goat", "--portion", "0.25", "--after", "0003")
check(rc == 0 and "EXP +1.50" in out, "stats.py preview eat mountain goat --portion 0.25")
rc, out = run("preview", "kill", "hawk", "--after", "0003")
check(rc == 0 and "EXP +0.70" in out, "stats.py preview kill hawk")
rc, out = run("fight", "him", "hawk", "--n", "200")
check(rc == 0 and "win" in out, "stats.py fight passes through to the engine")
rc, out = run("validate")
check(rc == 0 and out.strip().splitlines()[-1].startswith("valid"), "stats.py validate: data and the planned log are valid")

# --- check_numbers.py against the ch 1-11 sample (system text in the house format: tools/sysfmt.py)
BAR = "━" * 14
SHEET_0004 = E.render_sheet(E.replay(fx, D, upto=E.index_after_chapter(fx, "0004"))) + "\n"
check(SHEET_0004 == BAR + "\nName: --\nRace: ???\nClass: --\nLevel: --\nEXP: 1.57\nStorage: --\n\nStrength: 2.90\n"
      "Toughness: 2.71\nSpeed: 1.50\nEndurance: 2.57\nSenses: 3.50\n\nSkills:\nClimbing Lv. 1\n" + BAR + "\n", "the 0004 sheet in the house format")


def win(*lines):
    return "\n".join([BAR, *lines, BAR]) + "\n"


def cn(chapter, text):
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t) / f"{chapter}.md"
        p.write_text(text, encoding="utf-8")
        good, report = CN.check(p, events=fx, data=D)
    return good, "\n".join(report)


cases = [
    ("0004", "He blinked.\n\n【EXP +1.50】\n\nIt came back.\n\n" + SHEET_0004 + "\nHe thought: no.\n", True, "full sheet and notice after 0004"),
    ("0004", SHEET_0004.replace("2.90", "2.91"), False, "a wrong stat fails"),
    ("0004", SHEET_0004.replace("Strength: 2.90", "Strength: 290"), False, "a stat in the retired x100 display fails"),
    ("0004", SHEET_0004.replace("EXP: 1.57", "EXP: 157"), False, "EXP in the retired x100 display fails"),
    ("0004", "x\n\n【EXP +150】\n", False, "an EXP notice in the retired x100 display fails"),
    ("0004", SHEET_0004.replace("EXP: 1.57", "Growth: 157"), False, "the old 'Growth' label fails"),
    ("0004", SHEET_0004.replace("Race: ???", "Race: Unreadable"), False, "'Unreadable' fails"),
    ("0004", SHEET_0004.replace("Name: --", "Name:"), False, "an empty field shown blank fails"),
    ("0004", SHEET_0004.replace("Storage: --", "Storage: 0 of 3"), False, "his Storage must be --"),
    ("0004", SHEET_0004.replace("Climbing Lv. 1", "Climbing Lv. 2"), False, "a wrong skill rank fails"),
    ("0004", SHEET_0004.replace("Climbing Lv. 1", "Climbing Lv. 1\nKick Lv. 1"), False, "an unknown skill line fails"),
    ("0004", SHEET_0004.replace(BAR + "\n", "", 1), False, "a missing bar fails"),
    ("0004", SHEET_0004.replace(BAR, "━" * 12, 1), False, "a bar of the wrong length fails"),
    ("0004", SHEET_0004.replace("\n\nStrength", "\nStrength"), False, "a missing gap between groups fails"),
    ("0004", "x\n\n[EXP +150]\n", False, "square-bracket notices fail (wrong brackets)"),
    ("0004", "x\n\n*【EXP +1.50】*\n", False, "a notice in italics fails"),
    ("0004", "He saw 【EXP +1.50】 and blinked.\n", False, "a notice inside a sentence fails"),
    ("0004", "Strength: 2.70\n", False, "sheet lines with no window fail"),
    ("0004", win("Strength: 0.50"), True, "a partial sheet from before the chapter's meal"),
    ("0004", win("EXP: 1.57", "", "Strength: 0.50"), False, "one window must come from one point"),
    ("0010", win("EXP: 2.97", "", "Strength: 5.08") + "\nlater\n\n" + win("EXP: 3.81", "", "Strength: --", "Toughness: --"), True,
     "mid-chapter sheet, then -- stat lines in the molt window"),
    ("0009", win("EXP: 2.94", "", "Strength: --"), False, "-- stat lines outside a molt window fail"),
    ("0010", "【EXP +0.03】\n\nx\n\n【EXP +0.45】\n\nx\n\n【Bite Lv. 1】\n\nx\n\n【Clinging Bite Lv. 1】\n\nx\n\n【EXP +0.39】\n", True, "the 0010 notices in order"),
    ("0010", "【Bite Lv. 1】\n\nx\n\n【EXP +0.45】\n", False, "notices out of order fail"),
    ("0010", "【EXP +0.45】\n\nx\n\n【Stage 1】\n", False, "a stage notice fails (nothing shows at a molt)"),
    ("0005", "【EXP +0.00】\n", False, "a zero-EXP notice fails (silence)"),
    ("0011", win("EXP: 3.81", "", "Strength: 7.49", "", "Skills:", "Climbing Lv. 2", "Bite Lv. 1", "Clinging Bite Lv. 1"), True, "the after-molt sheet with skills and the combo"),
    ("0011", win("EXP: 3.81", "", "Strength: 7.49", "", "Climbing Lv. 2", "Bite Lv. 1"), False, "skill lines without the Skills: heading fail"),
    ("0011", win("Skills:", "Bite Lv. 1"), True, "a partial sheet with one skill line, under the heading"),
    ("0011", win("Skills:", "Bite Lv. 2"), False, "a wrong rank under the heading still fails"),
    ("0011", win("Name: Bren", "", "Level: 14"), False, "a person not in people.json fails"),
    ("0003", "He looked at it: nothing.\nSo: fine.\n\nSpeed: that was all he had.\n", True, "prose with colons is not a system line"),
]
for chap, text, want, label in cases:
    got, rep = cn(chap, text)
    check(got == want, f"check_numbers: {label}" + ("" if got == want else "\n" + rep))

# --- check_numbers.py against the PLANNED ch 1-11 log (outlines 0004-0010): what the outlines put on the page
plan = samples.planned_ch01_11()


def cnp(chapter, text):
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t) / f"{chapter}.md"
        p.write_text(text, encoding="utf-8")
        good, report = CN.check(p, events=plan, data=D)
    return good, "\n".join(report)


plan_cases = [
    ("0007", "x\n\n【Bite Lv. 1】\n\nx\n", True, "0007: 【Bite Lv. 1】 at the lump"),
    ("0008", "【EXP +0.11】\n\nx\n\n" + win("Strength: 3.08"), True, "0008: the notice and the Strength line"),
    ("0009", "【EXP +0.80】\n\nx\n\n" + win("Strength: 4.36", "Toughness: 3.69", "Endurance: 3.72"), True, "0009: the notice and the three changed lines"),
    ("0010", "【Bite Lv. 2】\n\nx\n\n【Clinging Bite Lv. 1】\n\nx\n\n【EXP +0.49】\n\nx\n\n【EXP +0.59】\n\nx\n\n"
             + win("Name: --", "Race: ???", "Class: --", "Level: --", "EXP: 3.60", "Storage: --", "",
                   "Strength: --", "Toughness: --", "Speed: --", "Endurance: --", "Senses: --", "",
                   "Skills:", "Climbing Lv. 2", "Bite Lv. 2", "Clinging Bite Lv. 1"), True, "0010: four notices (【EXP +0.03】 left off) and the -- sheet"),
    ("0011", win("Strength: 7.05", "Toughness: 5.42", "Speed: 4.84", "Endurance: 5.50", "Senses: 7.18"), True, "0011: the stats after the molt"),
]
for chap, text, want, label in plan_cases:
    got, rep = cnp(chap, text)
    check(got == want, f"check_numbers (plan): {label}" + ("" if got == want else "\n" + rep))

for c in sorted((TOOLS.parent / "chapters").glob("*/*.md")):
    good, rep = CN.check(c)
    check(good, f"check_numbers on {c.name}: {rep[0]}")

sys.exit(0 if ok else 1)
