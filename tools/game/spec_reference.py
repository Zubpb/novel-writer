"""Reference computation for the PROVISIONAL design in bible/system-math.md (written with the design, 2026-12-17).

Not the engine. It exists so every number in the spec (worked examples, fight odds, tables) comes from code,
not from mental arithmetic. The engine in tools/game/ must reproduce every number printed here; when the
engine exists, its tests replace this file.

EXP and his stats come straight from tools/stats.py (unchanged core). Everything else (skills, combos,
multipliers, combat, human levels, inventory) is implemented here exactly as the spec words it.

Usage: python3 tools/game/spec_reference.py
"""
import math, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import stats as S

STATS = S.STATS

# ---------- order of operations (spec section 5) ----------
CAP_K, CAP_C, CAP_I = 3.0, 2.0, 2.5
E_MIN, E_MAX = 0.25, 2.0

def effective(base, K=(), C=(), B=(), I=(), E=(), state=()):
    k = min(1 + sum(K), CAP_K)
    c = min(1 + sum(C), CAP_C)
    b = math.prod(B) if B else 1.0
    i = min(1 + sum(I), CAP_I)
    e = min(max(math.prod(E) if E else 1.0, E_MIN), E_MAX)
    s = math.prod(state) if state else 1.0
    return base * k * c * b * i * e * s, (k, c, b, i, e, s)

# ---------- skills (spec section 4) ----------
STRAIN = {"easy": 0.0, "hard": 1.0, "limit": 3.0}
FAIL_FACTOR = 0.5
KILL_CREDIT = 0.25
PER_CHAPTER_CAP = 3          # counted uses per skill per chapter (hard or limit)

def rank_for(practice):
    return min(10, int(math.floor(math.sqrt(practice / 10.0) + 1e-9)))   # rank r at 10*r^2

class Skills:
    def __init__(self):
        self.p = {}; self.used = {}; self.notices = []
    def add(self, ch, name, pts):
        before = rank_for(self.p.get(name, 0))
        self.p[name] = self.p.get(name, 0) + pts
        after = rank_for(self.p[name])
        if after > before:
            self.notices.append((ch, name, after))
    def use(self, ch, name, strain, n=1, ok=True):
        key = (ch, name)
        take = max(0, min(n, PER_CHAPTER_CAP - self.used.get(key, 0))) if STRAIN[strain] > 0 else 0
        self.used[key] = self.used.get(key, 0) + take
        self.add(ch, name, take * STRAIN[strain] * (1 if ok else FAIL_FACTOR))
    def rank(self, name):
        return rank_for(self.p.get(name, 0))

# ---------- combat (spec section 5) ----------
def acc(s): return 0.6 * s["Speed"] + 0.4 * s["Senses"]
def eva(s): return 0.7 * s["Speed"] + 0.3 * s["Senses"]
def hp(s): return 5 * s["Toughness"] + 5 * s["Endurance"]
def sta(s): return 10 * s["Endurance"]
def p_hit(a, e): return min(0.95, max(0.05, a / (a + e)))
def dmg(pw, arm): return pw * pw / (pw + arm)

class Fighter:
    def __init__(self, name, stats, W, mods=None, hold=False, weak_arm=1.0, flee_at=0.0):
        self.name, self.s, self.W = name, dict(stats), W
        self.m = {"acc": 1.0, "eva": 1.0, "pow": 1.0, "arm": 1.0, "hold": 1.0, "break": 1.0, "hp": 1.0}
        self.m.update(mods or {})
        self.hold, self.weak_arm, self.flee_at = hold, weak_arm, flee_at
    def A(self): return acc(self.s) * self.m["acc"]
    def E(self): return eva(self.s) * self.m["eva"]
    def P(self): return self.s["Strength"] * self.W * self.m["pow"]
    def R(self): return self.s["Toughness"] * self.m["arm"]
    def H(self): return hp(self.s) * self.m["hp"]
    def holdpow(self): return self.s["Strength"] * self.m["hold"]
    def breakpow(self): return (self.s["Strength"] + self.s["Speed"]) / 2 * self.m["break"]

def expected(a, b):
    """Deterministic quick check: expected damage per exchange and exchanges to win, no holds, no fatigue."""
    da = p_hit(a.A(), b.E()) * dmg(a.P(), b.R())
    db = p_hit(b.A(), a.E()) * dmg(b.P(), a.R())
    return da, db, b.H() / da, a.H() / db

def simulate(a, b, n=10000, seed=1, max_rounds=300):
    rng = random.Random(seed)
    wins = losses = flees = stall = 0
    rounds = []
    for _ in range(n):
        ha, hb, sa, sb = a.H(), b.H(), sta(a.s), sta(b.s)
        holding, r = False, 0
        while r < max_rounds:
            r += 1
            exa = 0.5 if sa <= 0 else 1.0
            exb = 0.5 if sb <= 0 else 1.0
            # a acts
            if holding:
                d_a = dmg(a.P() * 0.8 * exa, b.R() * b.weak_arm)
                sa -= 1
            else:
                d_a = 0.0
                if rng.random() < p_hit(a.A() * exa, b.E() * exb):
                    d_a = dmg(a.P() * exa, b.R())
                    if a.hold: holding = True
                sa -= 1
            # b acts
            e_a = a.E() * exa * (0.5 if holding else 1.0)
            d_b = dmg(b.P() * exb, a.R()) if rng.random() < p_hit(b.A() * exb, e_a) else 0.0
            sb -= 1.5 if holding else 1
            ha -= d_b; hb -= d_a
            if holding:
                bp, hpw = b.breakpow() * exb, a.holdpow() * exa
                if rng.random() < 0.5 * bp / (bp + hpw): holding = False
            if hb <= 0 and ha > 0: wins += 1; rounds.append(r); break
            if ha <= 0: losses += 1; break
            if b.flee_at and hb < b.flee_at * b.H() and not holding: flees += 1; break
        else:
            stall += 1
    rounds.sort()
    med = rounds[len(rounds) // 2] if rounds else None
    return {"win": wins / n, "lose": losses / n, "flee": flees / n, "stall": stall / n, "median_rounds": med}

# ---------- humans (spec sections 1, 2, 6) ----------
CLASSES = {
    "Hunter":  {"Strength": .20, "Toughness": .15, "Speed": .25, "Endurance": .15, "Senses": .25},
    "Warrior": {"Strength": .30, "Toughness": .30, "Speed": .15, "Endurance": .20, "Senses": .05},
    "Porter":  {"Strength": .30, "Toughness": .20, "Speed": .05, "Endurance": .40, "Senses": .05},
}
def to_next(L): return 100 * (L + 1) ** 2
def total_to(L): return sum(to_next(k) for k in range(L))
def human_stats(L, cls):
    w = CLASSES[cls] if L >= 1 else {s: 0 for s in STATS}
    return {s: 10 + L + 5 * L * w[s] for s in STATS}
def storage(L): return (0, 0) if L < 1 else (2 + L, 5 * L)   # slots, kg

def human_gain(L, P, G, action, n_before=0):
    M = 10 + 2 * L
    share = 0.4 if action == "kill" else 0.6
    rel = min(2.5, max(0.25, P / M))
    step = 0.5 if P < M else 0.2
    return int(math.floor(G * share * rel / (1 + step * n_before) + 0.5))

# ---------- carrying (spec section 6) ----------
def carry(strength, jaws_only=False):
    c = 2.5 * strength * (0.4 if jaws_only else 1.0)
    return c, 3 * c

# ---------- creatures used in the examples ----------
HAWK = {"Strength": 4, "Toughness": 3, "Speed": 10, "Endurance": 5, "Senses": 8}
MARMOT = {"Strength": 2, "Toughness": 2, "Speed": 2.5, "Endurance": 2, "Senses": 1.5}
GOAT = {"Strength": 35, "Toughness": 30, "Speed": 20, "Endurance": 25, "Senses": 15}
HER = {"Strength": 90, "Toughness": 85, "Speed": 55, "Endurance": 70, "Senses": 50}

def his_stats(after):
    st, _ = S.run(S.load() if after <= "0003" else _batch_events(), after)
    return dict(st.stats), st

def _batch_events():
    batch = [("0003", "eat", "hawk egg"), ("0004", "eat", "goat scraps"), ("0005", "kill", "beetle"),
             ("0005", "eat", "beetle"), ("0008", "eat", "marmot"), ("0009", "eat", "goat scraps")]  # = test_stats.BATCH up to 0009
    return [{"chapter": "0001", "event": "hatch"}] + [{"chapter": c, "event": a, "thing": t} for c, a, t in batch]

def main():
    out = print
    out("== 1. Order of operations, worked examples ==")
    # Example A: his bite at stage 1 inside the crack, Bite 1, Climbing 2, combo Hold Fast 1.
    st1 = {"Strength": 5.33}
    v, f = effective(st1["Strength"] * 1.0, K=[0.10 * 1], C=[0.15 * 1], B=[1.3], E=[1.0])
    out(f"A  bite Power, stage 1, Bite 1, Hold Fast 1: 5.33 x1.0(W) -> K{f[0]:.2f} C{f[1]:.2f} B{f[2]:.2f} = {v:.4f}")
    hold, f = effective(5.33, K=[0.10 * 2], C=[0.15 * 1], B=[1.2])
    out(f"A' hold strength, Climbing 2 (grip), Hold Fast 1, stage-1 claws: K{f[0]:.2f} C{f[1]:.2f} B{f[2]:.2f} = {hold:.4f}")
    # Example B: level-14 hunter, spear thrust: Spear 4 (+0.10/rank), Lunge 3 (+0.08/rank), combo Running Thrust 2 (+0.15/rank),
    # hunting spear W 2.0, item 'barbed head' I +0.2, downhill E x1.1.
    hs = human_stats(14, "Hunter")
    v, f = effective(hs["Strength"] * 2.0, K=[0.10 * 4, 0.08 * 3], C=[0.15 * 2], I=[0.2], E=[1.1])
    out(f"B  hunter L14 spear: Str {hs['Strength']:.2f} x2.0 -> K{f[0]:.2f} C{f[1]:.2f} I{f[3]:.2f} E{f[4]:.2f} = {v:.4f}")
    # Example C: caps. A K sum of +2.6 caps at x3.0; E product 0.2 floors at 0.25.
    v, f = effective(10, K=[1.0, 1.0, 0.6], E=[0.5, 0.4])
    out(f"C  caps: base 10, K sum 2.6 -> K{f[0]:.2f}, E 0.5x0.4=0.20 -> E{f[4]:.2f} = {v:.4f}")
    # Example D: exhausted: state x0.5 last.
    v, f = effective(10, K=[0.3], state=[0.5])
    out(f"D  exhausted: base 10, K+0.3, state x0.5 = {v:.4f}")

    out("\n== 2. Skill practice sample (ch 1-10, planning sample, not canon) ==")
    sk = Skills()
    sk.use("0002", "Climbing", "limit", 3)          # out of the egg cave and down the face (hung by one claw)
    sk.use("0003", "Climbing", "hard", 3)           # ledges down
    sk.use("0003", "Bite", "limit", 1, ok=False)    # bite on the hawk fails
    sk.use("0003", "(tail)", "hard", 1)             # tail whip breaks the egg
    sk.use("0004", "Bite", "hard", 1, ok=False)     # goat hide skids
    sk.use("0006", "Climbing", "limit", 3)          # the chase up the cliff
    sk.use("0008", "Bite", "hard", 1)               # opens the marmot
    sk.use("0009", "Bite", "hard", 2, ok=False)     # goat hide skids again
    sk.use("0010", "Climbing", "hard", 1)           # up to the crack
    sk.use("0010", "Bite", "hard", 1)               # the egg shell goes
    sk.use("0010", "Bite", "limit", 2)              # throat hold; cap 3 per chapter
    sk.add("0010", "Bite", KILL_CREDIT * 42)        # kill credit, hawk kill +42 EXP
    sk.add("0010", "Climbing", KILL_CREDIT * 42)    # braced in the crack during the kill
    for n in sorted(sk.p): out(f"   {n:10} practice {sk.p[n]:6.2f}  rank {sk.rank(n)}")
    for ch, n, r in sk.notices: out(f"   notice {ch}: {n} {r}")

    out("\n== 3. Fights (10,000 runs, seed 1) ==")
    s3, _ = his_stats("0003")
    s9 = dict(S.run(_batch_events(), "0009")[0].stats)
    st10 = S.State(); st10.stats = dict(s9); st10.growth = 295; st10.apply("eat", "hawk egg"); s9e = st10.stats
    cases = []
    me3 = Fighter("him 0003", s3, 1.0, hold=True, weak_arm=0.5)
    cases.append(("0003 on the open lip, vs hawk", me3, Fighter("hawk", HAWK, 1.2, flee_at=0.0)))
    me10 = Fighter("him 0010 pre-molt", s9e, 1.0, hold=True, weak_arm=0.5)
    cases.append(("0010 open lip, vs hawk", me10, Fighter("hawk", HAWK, 1.2)))
    # In the crack: wings jammed. Hawk acc x0.6, eva x0.4, pow x0.7 (can't rake from above), break x0.5.
    crack = {"acc": 0.6, "eva": 0.4, "pow": 0.7, "break": 0.5}
    cases.append(("0010 inside the crack, vs hawk", me10, Fighter("hawk", HAWK, 1.2, crack)))
    me10b = Fighter("him braced (Climbing 1 grip, hold x1.10)", s9e, 1.0, {"hold": 1.10}, hold=True, weak_arm=0.5)
    cases.append(("0010 crack, braced", me10b, Fighter("hawk", HAWK, 1.2, crack)))
    st_m = S.run(_batch_events(), "0010")[0].stats
    cases.append(("after molt 1, open, vs hawk", Fighter("him stage 1", st_m, 1.0, {"pow": 1.3, "hold": 1.2}, hold=True, weak_arm=0.5), Fighter("hawk", HAWK, 1.2)))
    s4 = S.run(_batch_events(), "0004")[0].stats
    s8 = S.run(_batch_events(), "0008")[0].stats
    cases.append(("0008 vs a live marmot", Fighter("him 0008", s8, 1.0, hold=True, weak_arm=0.5), Fighter("marmot", MARMOT, 0.6, flee_at=0.3)))
    cases.append(("0004 vs mountain goat", Fighter("him 0004", s4, 1.0, hold=True), Fighter("goat", GOAT, 1.5)))
    cases.append(("her vs mountain goat", Fighter("her", HER, 2.0, hold=True, weak_arm=0.5), Fighter("goat", GOAT, 1.5, flee_at=0.3)))
    for label, a, b in cases:
        da, db, ta, tb = expected(a, b)
        r = simulate(a, b)
        out(f"   {label:38} EV: he deals {da:6.3f}/exch (kills in {ta:7.1f}), takes {db:6.3f} (dies in {tb:7.1f}) | "
            f"MC win {r['win']*100:5.1f}% lose {r['lose']*100:5.1f}% flee {r['flee']*100:4.1f}% stall {r['stall']*100:4.1f}% median {r['median_rounds']}")

    out("\n== 4. Humans ==")
    for L in (0, 1, 3, 5, 10, 14, 20, 30, 50, 80):
        out(f"   level {L:2}: to next {to_next(L):>9,}  total {total_to(L):>11,}  mean {10+2*L:5.1f}  storage {storage(L)}")
    out("   EXP for a level-L human, first time, kill+eat:")
    for L in (0, 5, 10, 20):
        g = human_gain(L, 25, 400, "kill") + human_gain(L, 25, 400, "eat")
        hb = human_gain(L, 20, 600, "kill")
        d = human_gain(L, 60, 5000, "kill")
        out(f"     L{L:2}: mountain goat {g:5}, level-5 bandit kill {hb:5}, beast-line dragon (solo kill share) {d:6}")
    out("   Hunter sheets (Hunter/Porter/Warrior):")
    for L, c in ((3, "Porter"), (9, "Hunter"), (14, "Hunter"), (17, "Warrior"), (22, "Hunter")):
        hs = human_stats(L, c)
        out(f"     L{L:2} {c:8} " + " ".join(f"{s[:3]} {hs[s]:6.2f}" for s in STATS) + f"  mean {sum(hs.values())/5:5.2f}  storage {storage(L)}")
    # Her heart: hollow trace. Her power 70, beast-line trace 83, hollow factor 0.3, heart share 0.35 of the eat share.
    P, G = 70, round(83 * 70)
    for L in (14,):
        M = 10 + 2 * L
        rel = min(2.5, max(0.25, P / M))
        full = int(math.floor(G * 0.6 * 0.35 * rel + 0.5))
        hol = int(math.floor(G * 0.3 * 0.6 * 0.35 * rel + 0.5))
        out(f"   her heart to a level-14 hunter: expected (beast-line) {full:,}, actual (hollow x0.3) {hol:,}; G {G:,}")

    out("\n== 5. Carry ==")
    for ch in ("0003", "0004", "0008"):
        sv = S.run(_batch_events(), ch)[0].stats if ch > "0003" else s3
        c, d = carry(sv["Strength"], jaws_only=True)
        out(f"   after {ch}: Str {sv['Strength']:.2f} jaws carry {c:.2f} kg, drag/hold {d:.2f} kg")
    c, d = carry(10); out(f"   untrained adult: carry {c:.1f} kg, drag {d:.1f} kg")

    out("\n== 6. Long-run sketch (stages 5-12: x1.20 each, per point x0.6 each; not tuned) ==")
    th = [6000, 15000, 35000, 80000, 180000, 400000, 900000, 2000000]
    mean, per, prev = 15.45, 0.0045, 3046
    # stage 4 per point 0.006 up to 6000
    mean += (6000 - prev) * 0.006 / 5
    for i, t in enumerate(th):
        mean *= 1.20
        if i + 1 < len(th):
            mean += (th[i + 1] - t) * per / 5
            per *= 0.6
        L = max(k for k in range(200) if total_to(k) <= t)
        out(f"   stage {i+5:2} at EXP {t:>9,}: his mean ~{mean:7.1f} | a human with the same EXP total: level {L}, mean {10+2*L}")

if __name__ == "__main__":
    main()
