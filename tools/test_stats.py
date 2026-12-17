"""Test the provisional growth curve in tools/stats.py and print it.

Asserts what bible/system-math.md promises. The arc-1 diet below is a SAMPLE for testing the curve
(nothing in it is canon, and none of it is in state/arc-01.json); planners use `stats.py next` and
`preview` for real chapters.

Usage: python3 tools/test_stats.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import stats as S

ok = True
def check(cond, msg):
    global ok
    print(("ok   " if cond else "FAIL ") + msg)
    ok &= bool(cond)


def replay(events):
    """events: (chapter, action, thing). Returns per-chapter snapshots and molt chapters."""
    st, snaps, molts = S.State(), {}, {}
    for ch, act, thing in events:
        g, m = st.apply(act, thing)
        for n in m:
            molts[n] = ch
        snaps[ch] = (st.growth, dict(st.stats), st.stage)
    return st, snaps, molts


# The planned batch 0004-0010 (outlines; only 0003 is in the log so far).
# Reworked 2026-12-17: he keeps the bait marmot (eaten 0008) and kills the hawk himself in 0010.
BATCH = [("0003", "eat", "hawk egg"), ("0004", "eat", "goat scraps"), ("0005", "kill", "beetle"),
         ("0005", "eat", "beetle"), ("0008", "eat", "marmot"), ("0009", "eat", "goat scraps"),
         ("0010", "eat", "hawk egg"), ("0010", "kill", "hawk"), ("0010", "eat", "hawk")]


def sample_arc1():
    """A plausible arc-1 diet, about 60 chapters: her portions in the Her stretch, his own hunting in her absences,
    the first 'mid beast' set piece around ch 30, his first own mountain goat kill around ch 55."""
    E = list(BATCH)
    def both(n, t): E.extend([(f"{n:04d}", "kill", t), (f"{n:04d}", "eat", t)])
    for n in range(11, 61):
        if n in (11, 13, 16, 19, 26, 33, 39, 44, 50): E.append((f"{n:04d}", "eat", "goat scraps"))
        if n in (12, 15, 18, 21, 24, 27, 30, 33, 36, 39): both(n, "marmot")
        if n in (14, 17, 20, 23, 29, 35): both(n, "fish")
        if n in (22, 25, 28, 31, 34, 37, 40, 43, 47): both(n, "hawk")
        if n in (30, 36, 41, 45, 48, 51, 54, 57, 60): both(n, "mid beast")
        if n == 55: both(n, "mountain goat")
    return E


h = dict(S.HATCHLING)
fresh = S.State()
check(all(h[s] < S.HUMAN_BASE[s] for s in S.STATS), "hatchling is below an untrained adult on every stat")
check(S.points(h, "kill", "hawk", 0) > 5 * S.points(h, "kill", "lizard", 0), "stronger prey gives far more (a hawk > 5 lizards)")
check(all(S.points(h, "eat", t, 0) >= 1 for t in S.PREY), "eating anything at all moves the Growth counter")
check(S.points(h, "kill", "beetle", 0) == 0, "killing a beetle moves nothing (0005)")
g = [S.points(h, "eat", "lizard", n) for n in range(4)]
check(g[0] > g[-1], "repeats of weak food give less")
gs = [S.points(h, "eat", "goat scraps", n) for n in range(6)]
check(gs[1] < gs[0] and gs[5] > gs[0] / 2.5, "strong food wears out too, but slowly")
try:
    S.points(h, "kill", "hawk egg", 0); check(False, "can't kill an egg")
except ValueError:
    check(True, "can't kill an egg")

# Molts: every stat goes up, and the jump is big enough to feel.
for n in range(1, 5):
    m = S.STAGES[n]["mult"]
    check(all(v > 1 for v in m.values()) and sum(m.values()) / 5 >= 1.17, f"stage {n} molt raises every stat, mean x{sum(m.values())/5:.2f}")
check(all(S.STAGES[i]["per_point"] > S.STAGES[i + 1]["per_point"] for i in range(len(S.STAGES) - 1)), "a bigger body needs more food per stat point")

# Grinding goes nowhere.
grind = S.State()
for _ in range(100):
    grind.apply("kill", "lizard"); grind.apply("eat", "lizard")
print(f"\n100 lizards (killed and eaten): Growth {grind.growth}, mean stat {S.power(grind.stats):.2f}, stage {grind.stage}")
check(grind.growth < S.STAGES[2]["at"] and S.power(grind.stats) < 5, "100 lizards never reach the second molt or a mean of 5")
one_goat = S.points(h, "eat", "goat scraps", 0)
check(one_goat > grind.growth / 4, "one goat portion is worth more than a quarter of 100 lizards")

# The planned batch.
st, snaps, molts = replay(BATCH)
check(snaps["0004"][0] >= 100, "the goat scraps in 0004 are a big, visible jump (100+ Growth)")
check(molts.get(1) == "0010", "first molt lands in 0010, set off by killing the hawk that beat him")
check(snaps["0009"][2] == 0, "no molt before 0010")

# The sample arc 1.
st, snaps, molts = replay(sample_arc1())
mc = {n: int(c) for n, c in molts.items()}
print("\nSample arc 1: molts at chapters", mc)
check(mc.get(1, 99) <= 10, "stage 1 inside ch 4-10")
check(15 <= mc.get(2, 0) <= 25, "stage 2 around ch 15-25")
check(30 <= mc.get(3, 0) <= 45, "stage 3 around ch 30-45")
check(45 <= mc.get(4, 0) <= 60, "stage 4 around ch 45-60")
gaps = [mc[2] - mc[1], mc[3] - mc[2], mc[4] - mc[3]]
check(gaps[0] <= 12 and min(gaps[1:]) >= gaps[0], f"stages come every ~10 chapters early, slower later {gaps}")
check(5 not in mc, "no fifth molt (flight) in arc 1")

prev, jumps, flat = 0, 0, 0
for n in range(11, 61):
    c = f"{n:04d}"
    if c in snaps:
        d = snaps[c][0] - prev; prev = snaps[c][0]
        jumps += d >= 50
first_str = min(int(c) for c, v in snaps.items() if v[1]["Strength"] >= 10)
check(jumps >= 15, f"a big jump (50+ Growth) every 2-3 chapters on average ({jumps} in ch 11-60)")
check(first_str <= 35, f"Strength passes an untrained adult (10) by ch 35 (ch {first_str})")

end = st.stats
hunter = {s: S.HUMAN_BASE[s] + S.HUMAN_PER_LEVEL * 10 for s in S.STATS}
check(S.power(end) > 4 * S.power(h), f"arc-1 end: mean {S.power(end):.2f}, over 4x the hatchling's {S.power(h):.2f}")
check(S.power(end) > 10, "arc-1 end: past an untrained adult on average")
check(all(end[s] < hunter[s] for s in S.STATS), "arc-1 end: still below a level-10 hunter on every stat (the sting)")

print("\nCurve (sample arc 1):  ch   Growth  stage  Str   Tou   Spd   End   Sen   mean")
for c in ["0003", "0004", "0009", "0010", "0015", "0020", "0025", "0030", "0035", "0040", "0045", "0050", "0055", "0060"]:
    if c in snaps:
        gr, s, sg = snaps[c]
        print(f"                       {c} {gr:6,}  {sg:5}  " + " ".join(f"{s[k]:5.1f}" for k in S.STATS) + f"  {S.power(s):5.2f}")
for lv in (0, 5, 10, 20):
    print(f"  human level {lv:2}: every stat {S.HUMAN_BASE['Strength'] + S.HUMAN_PER_LEVEL * lv:.0f} (placeholder)")

sys.exit(0 if ok else 1)
