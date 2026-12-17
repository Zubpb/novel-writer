"""Reference computation for the PROVISIONAL design in bible/system-math.md (revision 2, 2026-12-17,
after the systems critic and the LitRPG reader).

Not the engine. It exists so every number in the spec (worked examples, fight odds, tables) comes from code,
not from mental arithmetic. The engine in tools/game/ must reproduce every number printed here; when the
engine exists, its tests replace this file.

Revision 2 implements the revised EXP rule itself (no meal minimum, stomach cap, portions by growth-rich parts,
one n per carcass, Decimal rounding, molt windows by in-story day with queued molts, skill uses per day,
capped kill credit, the new rank curve, hold-only Clinging Bite). tools/stats.py still has the old rule until it
is updated (system-math.md section 9); only the stage multipliers and the hatchling are read from it.

Usage: python3 tools/game/spec_reference.py
"""
import math, pathlib, random, sys
from decimal import Decimal, ROUND_HALF_UP
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import stats as S

STATS = S.STATS

# ---------- rounding (spec 7.3) ----------
def _dec(x):
    return Decimal(repr(float(x))).quantize(Decimal("1e-9"), rounding=ROUND_HALF_UP)

def exp_round(x):
    """EXP: round to 9 decimals first (kills float noise like 2.4999999999), then half up to a whole number."""
    return int(_dec(x).quantize(Decimal("1"), rounding=ROUND_HALF_UP))

def fmt_stat(x):
    """The one display function for stats (sheet and check_numbers): 9 decimals, then half up to 2."""
    return str(_dec(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

# ---------- rules (spec 2, 3, 4) ----------
KILL_SHARE, EAT_SHARE = 0.4, 0.6
REL_MIN, REL_MAX = 0.25, 2.5
STEP_WEAK, STEP_STRONG = 0.5, 0.2
STOMACH = 0.3                       # kg per in-story day, x his body mass (stage mass at the start of the day)
# Where a carcass keeps its growth (every creature over 0.5 kg; smaller things are eaten whole, growth even by mass).
PARTS = [  # (part, share of growth, share of body mass), in the order a predator eats them: richest first
    ("heart", 0.35, 0.005),
    ("blood", 0.20, 0.07),
    ("bone and marrow", 0.25, 0.15),
    ("meat", 0.20, 0.775),
]
WHOLE_BELOW_KG = 0.5

STAGES = [  # per_point, mass kg, molt days (N), multipliers from stats.py for 1-4; 5+ sketch
    {"n": 0, "at": 0, "per": 0.020, "mass": 2.5, "days": 0, "mult": None},
    {"n": 1, "at": 320, "per": 0.015, "mass": 5, "days": 1, "mult": S.STAGES[1]["mult"]},
    {"n": 2, "at": 720, "per": 0.011, "mass": 9, "days": 2, "mult": S.STAGES[2]["mult"]},
    {"n": 3, "at": 1500, "per": 0.008, "mass": 22, "days": 3, "mult": S.STAGES[3]["mult"]},
    {"n": 4, "at": 2600, "per": 0.006, "mass": 45, "days": 4, "mult": S.STAGES[4]["mult"]},
]
LONG_AT = [6000, 15000, 35000, 80000, 180000, 400000, 900000, 2000000]   # stages 5-12, sketch
LONG_MULT = 1.20
PER_DECAY = 0.75                    # per_point of stage n+1 = per_point of stage n x 0.75 (stages 1-5 already follow it)

# creatures: P, G (stored, never trace x P), feeds, mass kg, bone hardness (marrow needs a bite through it), eat_only
C = {
    "beetle":        {"P": 0.2, "G": 4,   "mass": 0.005, "feeds": {"Toughness": .5, "Endurance": .5}},
    "hawk egg":      {"P": 0.5, "G": 30,  "mass": 0.06,  "feeds": {"Endurance": .6, "Toughness": .4}, "eat_only": True},
    "lizard":        {"P": 1.0, "G": 10,  "mass": 0.1,   "feeds": {"Speed": .5, "Toughness": .5}},
    "fish":          {"P": 1.5, "G": 15,  "mass": 0.5,   "feeds": {"Endurance": .5, "Speed": .5}, "bone": 1.0},
    "marmot":        {"P": 2.0, "G": 40,  "mass": 4.0,   "feeds": {"Strength": .4, "Endurance": .4, "Senses": .2}, "bone": 4.0},
    "hawk":          {"P": 6.0, "G": 70,  "mass": 1.2,   "feeds": {"Speed": .4, "Senses": .4, "Strength": .2}, "bone": 2.0},
    "mid beast":     {"P": 12.0, "G": 160, "mass": 15,   "feeds": {"Strength": .4, "Speed": .3, "Toughness": .3}, "bone": 12.0},
    "mountain goat": {"P": 25.0, "G": 400, "mass": 60,   "feeds": {"Strength": .4, "Toughness": .3, "Endurance": .3}, "bone": 35.0},
}

def rel(P, M): return min(REL_MAX, max(REL_MIN, P / M))
def rep(P, M, n): return 1.0 / (1.0 + (STEP_WEAK if P < M else STEP_STRONG) * n)

def exp_for(G, P, M, action, portion=1.0, n=0, party_share=1.0):
    share = KILL_SHARE if action == "kill" else EAT_SHARE
    return exp_round(G * share * portion * party_share * rel(P, M) * rep(P, M, n))

def kg_for_portion(c, portion, marrow_ok):
    """Least kg that holds this share of the carcass's growth, eating the richest parts first."""
    if c["mass"] < WHOLE_BELOW_KG:
        return portion * c["mass"]
    kg, left = 0.0, portion
    for part, g, m in PARTS:
        if part == "bone and marrow" and not marrow_ok:
            continue
        take = min(left, g)
        kg += take / g * m * c["mass"]
        left -= take
        if left <= 1e-12: return kg
    return math.inf          # not reachable (marrow locked behind bone he can't bite through)

def portion_for_kg(c, kg, marrow_ok):
    if c["mass"] < WHOLE_BELOW_KG:
        return min(1.0, kg / c["mass"])
    p, left = 0.0, kg
    for part, g, m in PARTS:
        if part == "bone and marrow" and not marrow_ok:
            continue
        mk = m * c["mass"]
        take = min(left, mk)
        p += g * take / mk
        left -= take
        if left <= 1e-12: break
    return p

# ---------- skills (spec 4) ----------
STRAIN = {"easy": 0.0, "hard": 1.0, "limit": 3.0}
FAIL = 0.5
KILL_CREDIT = 0.25
USES_PER_DAY = 3
def T(r): return 5 * (r * r - r + 2)          # practice for rank r: 10, 20, 40, 70, 110, 160, 220, 290, 370, 460
def rank_for(p): return max([0] + [r for r in range(1, 11) if p + 1e-9 >= T(r)])
COMBOS = {"Clinging Bite": ("Bite", "Climbing")}

class Skills:
    def __init__(self): self.p, self.used, self.notices = {}, {}, []
    def rank(self, k): return rank_for(self.p.get(k, 0.0))
    def _add(self, ch, k, pts, cap_one_rank=False):
        r0 = self.rank(k)
        new = self.p.get(k, 0.0) + pts
        if cap_one_rank and r0 < 10: new = min(new, T(r0 + 1))
        self.p[k] = new
        if self.rank(k) > r0: self.notices.append((ch, k, self.rank(k)))
    def _take(self, day, k, n):
        got = max(0, min(n, USES_PER_DAY - self.used.get((day, k), 0)))
        self.used[(day, k)] = self.used.get((day, k), 0) + got
        return got
    def use(self, ch, day, k, strain, n=1, ok=True):
        if STRAIN[strain] == 0: return
        got = self._take(day, k, n)
        self._add(ch, k, got * STRAIN[strain] * (1 if ok else FAIL))
    def kill(self, ch, day, names, strain, exp):
        """A kill naming skills: one use each (strain practice + kill credit), at most one rank per skill per event."""
        for k in names:
            if self._take(day, k, 1):
                self._add(ch, k, STRAIN[strain] + KILL_CREDIT * exp, cap_one_rank=True)
        for combo, (a, b) in COMBOS.items():
            if a in names and b in names and self.rank(a) >= 1 and self.rank(b) >= 1 and self._take(day, combo, 1):
                self._add(ch, combo, STRAIN[strain] + KILL_CREDIT * exp, cap_one_rank=True)
                lim = min(self.rank(a), self.rank(b)) + 1
                self.p[combo] = min(self.p[combo], T(lim)) if lim < 10 else self.p[combo]

# ---------- his state (spec 2, 3) ----------
class Him:
    def __init__(self):
        self.stats = dict(S.HATCHLING); self.exp = 0; self.stage = 0; self.queue = []
        self.molt_until = None; self.n = {}; self.carcass_seen = {}; self.day = None; self.room = None
        self.sk = Skills(); self.log = []
    def M(self): return sum(self.stats.values()) / 5
    def mass(self): return STAGES[self.stage]["mass"]
    def new_day(self, day):
        if self.day == day: return
        self.day = day
        if self.molt_until is not None and day >= self.molt_until:
            self.log.append((day, f"molt {self.stage} done"))
            self.molt_until = None
            if self.queue: self._start_molt(self.queue.pop(0))
        self.room = STOMACH * self.mass()
    def _start_molt(self, n):
        self.stage = n
        for s, m in STAGES[n]["mult"].items(): self.stats[s] *= m
        self.molt_until = self.day + STAGES[n]["days"]
        self.log.append((self.day, f"molt {n} starts"))
    def _cross(self):
        nxt = self.stage + 1 + len(self.queue)
        while nxt < len(STAGES) and self.exp >= STAGES[nxt]["at"]:
            if self.molt_until is None: self._start_molt(nxt)
            else: self.queue.append(nxt); self.log.append((self.day, f"molt {nxt} queued"))
            nxt += 1
    def bite(self, K=0.0, B=1.0):
        s = 0.7 if self.molt_until is not None else 1.0
        return self.stats["Strength"] * 1.0 * (1 + K) * B * s
    def event(self, ch, day, action, thing, portion=None, kg=None, carcass=None, with_=(), strain="hard"):
        self.new_day(day)
        c = C[thing]
        M = self.M()
        if action == "eat":
            marrow_ok = self.bite(K=0.1 * self.sk.rank("Bite"), B=self.trait("bite")) >= c.get("bone", 0)
            if portion is None:                          # eat as much as the stomach holds, richest parts first
                eaten = self.carcass_seen.get(carcass, 0.0)
                full = portion_for_kg(c, kg_for_portion(c, eaten, marrow_ok) + self.room, marrow_ok)
                portion = min(1.0, full) - eaten
            need = kg_for_portion(c, self.carcass_seen.get(carcass, 0.0) + portion, marrow_ok) - kg_for_portion(c, self.carcass_seen.get(carcass, 0.0), marrow_ok)
            assert need <= self.room + 1e-9, f"{ch}: {thing} portion {portion:.3f} needs {need:.3f} kg, stomach room {self.room:.3f}"
            self.room -= need
            key = ("eat", thing)
            if carcass not in self.carcass_seen:
                n = self.n.get(key, 0); self.n[key] = n + 1; self.carcass_seen[carcass] = 0.0
            else:
                n = self.n[key] - 1
            self.carcass_seen[carcass] += portion
            g = exp_for(c["G"], c["P"], M, "eat", portion, n)
            info = f"portion {portion:.3f}, {need:.3f} kg"
        else:
            key = ("kill", thing); n = self.n.get(key, 0); self.n[key] = n + 1
            g = exp_for(c["G"], c["P"], M, "kill", 1.0, n); info = ""
        per = STAGES[self.stage]["per"]
        for s, w in c["feeds"].items(): self.stats[s] += g * per * w
        self.exp += g
        self.log.append((day, f"{ch} {action} {thing}: M {M:.3f} rel {rel(c['P'], M):.3f} n {n} {info} -> EXP +{g} = {self.exp}"))
        self._cross()
        if action == "kill" and with_:
            self.sk.kill(ch, day, list(with_), strain, g)
        return g
    def trait(self, line):
        return {0: {"bite": 1.0, "grip": 1.0}, 1: {"bite": 1.3, "grip": 1.2}, 2: {"bite": 1.3, "grip": 1.2},
                3: {"bite": 1.3, "grip": 1.2}, 4: {"bite": 1.6, "grip": 1.4}}[min(self.stage, 4)][line]

def batch():
    """Ch 1-11 with SAMPLE in-story days (the outlines don't fix days; the replanner does)."""
    h = Him(); sk = h.sk
    h.new_day(1); sk.use("0002", 1, "Climbing", "limit", 3)
    h.new_day(2); sk.use("0003", 2, "Climbing", "hard", 3); sk.use("0003", 2, "Bite", "limit", 1, ok=False); sk.use("0003", 2, "(tail)", "hard", 1)
    h.event("0003", 2, "eat", "hawk egg", portion=1.0, carcass="egg1")
    sk.use("0004", 2, "Bite", "hard", 1, ok=False)
    h.event("0004", 2, "eat", "mountain goat", portion=0.25, carcass="goatA")
    h.event("0005", 2, "kill", "beetle"); h.event("0005", 2, "eat", "beetle", portion=1.0, carcass="beetle1")
    snap = {"0005": (h.exp, dict(h.stats))}
    h.new_day(3); sk.use("0006", 3, "Climbing", "limit", 3)
    h.new_day(4); sk.use("0008", 4, "Bite", "hard", 1)
    h.event("0008", 4, "eat", "marmot", carcass="marmotA")
    snap["0008"] = (h.exp, dict(h.stats))
    h.new_day(5); sk.use("0009", 5, "Bite", "hard", 2, ok=False)
    h.event("0009", 5, "eat", "mountain goat", portion=0.25, carcass="goatB")
    snap["0009"] = (h.exp, dict(h.stats))
    h.new_day(6); sk.use("0010", 6, "Climbing", "hard", 1); sk.use("0010", 6, "Bite", "hard", 1)
    h.event("0010", 6, "eat", "hawk egg", portion=1.0, carcass="egg2")
    pre = dict(h.stats)
    sk.use("0010", 6, "Bite", "limit", 1)
    h.event("0010", 6, "kill", "hawk", with_=("Bite", "Climbing"), strain="limit")
    h.event("0010", 6, "eat", "hawk", carcass="hawkA")
    snap["0010"] = (h.exp, dict(h.stats))
    h.new_day(7)
    snap["0011"] = (h.exp, dict(h.stats))
    return h, snap, pre

# ---------- multipliers (spec 4.6) ----------
CAP_K, CAP_C, CAP_I = 3.0, 2.0, 2.5
E_MIN, E_MAX = 0.25, 2.0
def effective(base, K=(), C_=(), B=(), I=(), E=(), state=()):
    k = min(1 + sum(K), CAP_K); c = min(1 + sum(C_), CAP_C); b = math.prod(B) if B else 1.0
    i = min(1 + sum(I), CAP_I); e = min(max(math.prod(E) if E else 1.0, E_MIN), E_MAX); s = math.prod(state) if state else 1.0
    return base * k * c * b * i * e * s, (k, c, b, i, e, s)

# ---------- combat (spec 5) ----------
def acc(s): return 0.6 * s["Speed"] + 0.4 * s["Senses"]
def eva(s): return 0.7 * s["Speed"] + 0.3 * s["Senses"]
def hp(s): return 5 * s["Toughness"] + 5 * s["Endurance"]
def sta(s): return 10 * s["Endurance"]
def p_hit(a, e): return min(0.95, max(0.05, a / (a + e)))
def dmg(pw, arm): return pw * pw / (pw + arm)
LATCH = 0.8   # category S while latched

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
    da = p_hit(a.A(), b.E()) * dmg(a.P(), b.R()); db = p_hit(b.A(), a.E()) * dmg(b.P(), a.R())
    return da, db

def simulate(a, b, n=10000, seed=1, max_rounds=300):
    rng = random.Random(seed); wins = losses = flees = stall = 0
    for _ in range(n):
        ha, hb, sa, sb = a.H(), b.H(), sta(a.s), sta(b.s); holding, r = False, 0
        while r < max_rounds:
            r += 1
            exa = 0.5 if sa <= 0 else 1.0; exb = 0.5 if sb <= 0 else 1.0
            if holding:
                d_a = dmg(a.P() * LATCH * exa, b.R() * b.weak_arm)
            else:
                d_a = 0.0
                if rng.random() < p_hit(a.A() * exa, b.E() * exb):
                    d_a = dmg(a.P() * exa, b.R())
                    if a.hold: holding = True
            sa -= 1
            e_a = a.E() * exa * (0.5 if holding else 1.0)
            d_b = dmg(b.P() * exb, a.R()) if rng.random() < p_hit(b.A() * exb, e_a) else 0.0
            sb -= 1.5 if holding else 1
            ha -= d_b; hb -= d_a
            if holding:
                bp, hpw = b.breakpow() * exb, a.holdpow() * exa
                if rng.random() < 0.5 * bp / (bp + hpw): holding = False
            if hb <= 0 and ha > 0: wins += 1; break
            if ha <= 0: losses += 1; break
            if b.flee_at and hb < b.flee_at * b.H() and not holding: flees += 1; break
        else:
            stall += 1
    return wins / n, losses / n, flees / n

HAWK = {"Strength": 4, "Toughness": 3, "Speed": 10, "Endurance": 5, "Senses": 8}
MARMOT = {"Strength": 2, "Toughness": 2, "Speed": 2.5, "Endurance": 2, "Senses": 1.5}
GOAT = {"Strength": 35, "Toughness": 30, "Speed": 20, "Endurance": 25, "Senses": 15}
HER = {"Strength": 90, "Toughness": 85, "Speed": 55, "Endurance": 70, "Senses": 50}

# ---------- humans ----------
CLASSES = {
    "Hunter":  {"Strength": .20, "Toughness": .15, "Speed": .25, "Endurance": .15, "Senses": .25},
    "Warrior": {"Strength": .30, "Toughness": .30, "Speed": .15, "Endurance": .20, "Senses": .05},
    "Porter":  {"Strength": .30, "Toughness": .20, "Speed": .05, "Endurance": .40, "Senses": .05},
}
def to_next(L): return 100 * (L + 1) ** 2
def total_to(L): return sum(to_next(k) for k in range(L))

def main():
    out = print
    out("== EXP rule checks ==")
    out(f"   float trap: 0.1+0.2 shows {0.1+0.2!r}; fmt_stat(2.675) = {fmt_stat(2.675)} (format .2f gives {format(2.675, '.2f')})")
    out(f"   exp_round(2.4999999999) = {exp_round(2.4999999999)}, exp_round(2.5) = {exp_round(2.5)}")

    out("\n== Batch ch 1-11 (sample days) ==")
    h, snap, pre = batch()
    for d, line in h.log: out(f"   day {d}: {line}")
    for ch, (e, st) in snap.items():
        out(f"   after {ch}: EXP {e:,}  " + "  ".join(f"{s[:3]} {fmt_stat(st[s])}" for s in STATS) + f"  mean {sum(st.values())/5:.2f}")
    out("   skills: " + ", ".join(f"{k} {v:.1f} (rank {h.sk.rank(k)})" for k, v in h.sk.p.items()))
    for ch, k, r in h.sk.notices: out(f"   notice {ch}: [{k if k != '(tail)' else ''}: {r}]")

    out("\n== Grinding: 1,000 lizards killed and eaten, stomach cap per day ==")
    g = Him(); day = 1; eaten_today = 0
    for i in range(1000):
        if g.room is None or g.room < C["lizard"]["mass"] - 1e-9: day += 1; g.new_day(day)
        g.event("g", day, "kill", "lizard"); g.event("g", day, "eat", "lizard", portion=1.0, carcass=f"liz{i}")
    out(f"   days {day}, EXP {g.exp}, mean {g.M():.2f}, stage {g.stage}")
    ex = [exp_for(10, 1.0, 2.8, "eat", 1, n) for n in range(8)]; kx = [exp_for(10, 1.0, 2.8, "kill", 1, n) for n in range(5)]
    out(f"   lizard at M 2.80, eat n=0..7: {ex}; kill n=0..4: {kx}")
    m = Him(); m.new_day(1)
    out(f"   stomach at stage 0: {STOMACH * 2.5:.2f} kg/day; goat portion 0.25 needs {kg_for_portion(C['mountain goat'], 0.25, False):.3f} kg (heart first)")
    out(f"   goat portion 0.25 by plain meat only would need {0.25/0.20*0.775*60:.1f} kg (impossible): why portion is by parts")

    out("\n== Table 2.4 (first time; goat = kill + eat, bandit and dragon = kill only) ==")
    for L in (0, 5, 10, 20):
        M = 10 + 2 * L
        goat = exp_for(400, 25, M, "kill") + exp_for(400, 25, M, "eat")
        out(f"   L{L:2}: goat {goat:5}, level-5 bandit kill {exp_for(600, 20, M, 'kill'):5}, dragon solo kill {exp_for(5000, 60, M, 'kill'):6}")
    out(f"   her heart (G 1,743 stored = 5,810 x hollow 0.3) to a level-14: {exp_for(1743, 70, 38, 'eat', 0.35):,}")

    out("\n== Hardness checks, full chain (4.6) ==")
    st11 = snap["0011"][1]
    def line(lbl, v, hard): out(f"   {lbl}: {v:.2f} vs {hard} -> {'through' if v >= hard else 'no'}")
    s3 = dict(S.HATCHLING)
    line("0003 egg, Str 1.50, no Bite", s3["Strength"], 3.0)
    line("0004 goat hide (before the meal)", s3["Strength"], 5.5)
    line("0008 marmot skin (bite before the meal)", snap["0005"][1]["Strength"], 2.5)
    line("0010 egg shell, Bite 0", pre["Strength"], 3.0)
    line("0010 hawk body feathers", pre["Strength"], 4.0)
    line("0009 goat hide (before the meal)", snap["0008"][1]["Strength"], 5.5)
    v, _ = effective(st11["Strength"], K=[0.1], B=[1.3]); line("0011 goat hide, molt done, Bite 1, B 1.3", v, 5.5)
    v2, _ = effective(st11["Strength"], K=[0.1], B=[1.3], state=[0.7]); line("0011 goat hide if still molting (x0.7)", v2, 5.5)
    for lbl, strn, K, B in (("stage 3 leg bone, Bite 3", 13.6, .3, 1.3), ("stage 3 leg bone, Bite 6", 13.6, .6, 1.3),
                            ("stage 3 leg bone, Bite 10 (cap of skill)", 13.6, 1.0, 1.3), ("stage 4 leg bone, Bite 2", 22.0, .2, 1.6),
                            ("stage 4 leg bone, Bite 3", 22.0, .3, 1.6)):
        v, _ = effective(strn, K=[K], B=[B]); line(lbl, v, 35)
    old, _ = effective(13.6, K=[.3], C_=[.3], B=[1.3]); out(f"   (old rule, Clinging Bite 2 on the bite, stage 3: {old:.2f} vs 25: the critic's bug)")
    for lbl, strn, K, B in (("stage 3 cling, Climbing 3", 13.6, .3, 1.2), ("stage 3 cling, Climbing 5", 13.6, .5, 1.2),
                            ("stage 4 cling, Climbing 3", 22.0, .3, 1.4)):
        v, _ = effective(strn, K=[K], B=[B]); line(lbl, v, 30)

    out("\n== Worked multiplier examples ==")
    v, f = effective(st11["Strength"], K=[0.10], B=[1.3]); out(f"   A  bite Power after molt 1, Bite 1: {fmt_stat(st11['Strength'])} -> K{f[0]:.2f} B{f[2]:.2f} = {v:.4f}")
    v, f = effective(st11["Strength"], K=[0.20], C_=[0.15], B=[1.2]); out(f"   A' hold braced, Climbing 2, Clinging Bite 1, grip 1.2: = {v:.4f}")
    hs = {s: 10 + 14 + 5 * 14 * CLASSES["Hunter"][s] for s in STATS}
    v, f = effective(hs["Strength"] * 2.0, K=[0.40, 0.24], C_=[0.30], I=[0.2], E=[1.1]); out(f"   B  L14 hunter spear: = {v:.4f}")
    v, _ = effective(10, K=[1.0, 1.0, 0.6], E=[0.5, 0.4]); out(f"   C  caps = {v:.4f}")
    v, _ = effective(10, K=[0.3], state=[0.5]); out(f"   D  exhausted = {v:.4f}")

    out("\n== Fights (10,000 runs, seed 1) ==")
    s9e = pre
    crack = {"acc": 0.6, "eva": 0.4, "pow": 0.7, "break": 0.5}
    st_m = snap["0011"][1]
    cases = [
        ("0003 open lip vs hawk", Fighter("him", dict(S.HATCHLING), 1.0, hold=True), Fighter("hawk", HAWK, 1.2)),
        ("0010 pre-molt, open lip", Fighter("him", s9e, 1.0, hold=True), Fighter("hawk", HAWK, 1.2)),
        ("0010 pre-molt, crack", Fighter("him", s9e, 1.0, hold=True), Fighter("hawk", HAWK, 1.2, crack)),
        ("0010 crack, Climbing 2 braced (hold K x1.20)", Fighter("him", s9e, 1.0, {"hold": 1.20}, hold=True), Fighter("hawk", HAWK, 1.2, crack)),
        ("after molt 1, on the ground, Bite 1", Fighter("him", st_m, 1.0, {"pow": 1.1 * 1.3, "hold": 1.2}, hold=True), Fighter("hawk", HAWK, 1.2)),
        ("0008 stats vs live marmot", Fighter("him", snap["0008"][1], 1.0, hold=True), Fighter("marmot", MARMOT, 0.6, flee_at=0.3)),
        ("0004 stats vs mountain goat", Fighter("him", snap["0005"][1], 1.0, hold=True), Fighter("goat", GOAT, 1.5)),
        ("her vs mountain goat", Fighter("her", HER, 2.0, hold=True), Fighter("goat", GOAT, 1.5, flee_at=0.3)),
    ]
    # weak-point factor = weak spot hardness / body hardness from the materials table (hawk throat 3.0 / feathers 4.0);
    # creatures with no listed weak spot: 1.0
    for label, a, b in cases:
        b.weak_arm = 0.75 if b.name == "hawk" else 1.0
        da, db = expected(a, b); w, l, fl = simulate(a, b)
        out(f"   {label:44} EV {da:7.3f} / {db:7.3f}  win {w*100:5.1f}%  lose {l*100:5.1f}%  flee {fl*100:5.1f}%")

    out("\n== Sample arc 1 (ch 11-60 from test_stats.sample_arc1, revised rule, no stomach cap, days = chapters) ==")
    return h, snap

def sample_arc1():
    """Same diet as tools/test_stats.py sample_arc1 (a SAMPLE, not canon); copied because test_stats exits on import."""
    E = [("0003", "eat", "hawk egg"), ("0004", "eat", "goat scraps"), ("0005", "kill", "beetle"), ("0005", "eat", "beetle"),
         ("0008", "eat", "marmot"), ("0009", "eat", "goat scraps"), ("0010", "eat", "hawk egg"), ("0010", "kill", "hawk"),
         ("0010", "eat", "hawk")]
    def both(n, t): E.extend([(f"{n:04d}", "kill", t), (f"{n:04d}", "eat", t)])
    for n in range(11, 61):
        if n in (11, 13, 16, 19, 26, 33, 39, 44, 50): E.append((f"{n:04d}", "eat", "goat scraps"))
        if n in (12, 15, 18, 21, 24, 27, 30, 33, 36, 39): both(n, "marmot")
        if n in (14, 17, 20, 23, 29, 35): both(n, "fish")
        if n in (22, 25, 28, 31, 34, 37, 40, 43, 47): both(n, "hawk")
        if n in (30, 36, 41, 45, 48, 51, 54, 57, 60): both(n, "mid beast")
        if n == 55: both(n, "mountain goat")
    return E

def arc_sample():
    class TS: pass
    TS.sample_arc1 = staticmethod(sample_arc1)
    h = Him(); day = 0; cnum = 0; snaps = {}; molts = {}
    for ch, act, thing in TS.sample_arc1():
        d = int(ch); h.new_day(d)
        h.room = 1e9                                     # sample ignores the stomach cap (one chapter = enough days)
        if thing == "goat scraps":
            thing, por = "mountain goat", 0.25
        else:
            por = None                                   # all he can get at: marrow only once his bite beats the bone
        before = h.stage
        if act == "eat":
            cnum += 1; h.event(ch, d, "eat", thing, portion=por, carcass=f"c{ch}{thing}")
        else:
            h.event(ch, d, "kill", thing)
        snaps[ch] = (h.exp, dict(h.stats), h.stage)
        for x in range(before + 1, h.stage + 1 + len(h.queue)): molts.setdefault(x, ch)
    return snaps, molts

def long_run(end_mean, end_exp):
    rows = []; mean = end_mean; per = 0.006
    mean += (LONG_AT[0] - end_exp) * per / 5
    for i, t in enumerate(LONG_AT):
        mean *= LONG_MULT; per *= PER_DECAY
        if i + 1 < len(LONG_AT): mean += (LONG_AT[i + 1] - t) * per / 5
        L = max(k for k in range(300) if total_to(k) <= t)
        rows.append((i + 5, t, mean, L, 10 + 2 * L, per))
    return rows

if __name__ == "__main__":
    main()
    snaps, molts = arc_sample()
    print("   molts at", {k: v for k, v in molts.items()})
    for c in ["0010", "0015", "0020", "0030", "0040", "0050", "0060"]:
        if c in snaps:
            e, s, sg = snaps[c]
            print(f"   {c} EXP {e:6,} stage {sg} " + " ".join(f"{k[:3]} {s[k]:5.1f}" for k in STATS) + f" mean {sum(s.values())/5:5.2f}")
    last = max(snaps); e, s, sg = snaps[last]
    print("\n== Long run (stages 5-12 x1.20, per_point x0.75 per stage; sketch) ==")
    for st_, t, mean, L, hm, per in long_run(sum(s.values()) / 5, e):
        need_B = (170 * 15) / (mean * 3 * 2)
        print(f"   stage {st_:2} at {t:>9,}: per_point {per:.5f} his mean ~{mean:7.1f} | same-EXP human L{L} mean {hm} | "
              f"B his main line needs to beat a capped level-80 human (170 x15): {need_B:5.2f}")
