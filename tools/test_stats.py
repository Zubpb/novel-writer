"""Test the provisional growth curve in tools/stats.py and print it.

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

h = dict(S.HATCHLING)
check(all(h[s] < S.HUMAN_BASE[s] for s in S.STATS), "hatchling is below an untrained adult on every stat")
check(S.gain(h, "kill", "hawk", 0) > S.gain(h, "kill", "lizard", 0), "stronger prey gives more")
g = [S.gain(h, "eat", "lizard", n) for n in range(5)]
check(all(a > b for a, b in zip(g, g[1:])), "repeats of weak food give less each time")
check(S.gain(h, "eat", "goat scraps", 0) == S.gain(h, "eat", "goat scraps", 5), "strong food doesn't wear out")
check(all(S.gain(h, a, t, 0) > 0 for t, p in S.PREY.items() for a in (["eat"] if p.get("eat_only") else ["eat", "kill"])), "every gain is positive")
try:
    S.gain(h, "kill", "hawk egg", 0); check(False, "can't kill an egg")
except ValueError:
    check(True, "can't kill an egg")

# Curve: a hatchling living on lizards alone, and one that kills and eats a hawk every so often.
print("\nCurve: mean stat after N lizards (killed and eaten) vs N with a hawk every 10th")
counts_a, counts_b, a, b = {}, {}, dict(h), dict(h)
for n in range(1, 101):
    for act in ("kill", "eat"):
        a, _ = S.apply(a, act, "lizard", counts_a)
        b, _ = S.apply(b, act, "hawk" if n % 10 == 0 else "lizard", counts_b)
    if n in (1, 5, 10, 20, 50, 100):
        print(f"  N={n:3}  lizards only {S.power(a):5.2f}   with hawks {S.power(b):5.2f}")
check(S.power(a) < 4.0, "lizards alone never take him near a human (stays under 4)")
check(S.power(b) > S.power(a), "hunting stronger prey beats grinding weak prey")

sys.exit(0 if ok else 1)
