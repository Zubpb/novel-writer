"""Adversarial tests for the game engine, written from bible/system-math.md alone.

Every expected number here is worked out from the spec's own formulas, in this file, by small hand models
(`hand_exp`, `Hatchling`), never by calling the engine's helpers. The engine is only the thing under test:
we feed it events or roll inputs and compare what it says with what the spec says it must say.

Usage: python3 tools/game/test_adversarial.py      (exit 1 on any failure)
"""
import copy
import pathlib
import random
import sys
import unittest
from decimal import Decimal, ROUND_HALF_UP

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import engine as E  # noqa: E402

STATS = ["Strength", "Toughness", "Speed", "Endurance", "Senses"]
HATCHLING = {"Strength": 0.5, "Toughness": 0.8, "Speed": 1.5, "Endurance": 0.6, "Senses": 3.5}   # spec 1 (rebalance 2026-12-21)
PER_POINT = [0.040, 0.020, 0.012, 0.008, 0.006]                                                    # spec 3.3
STAGE_AT = [0, 320, 720, 1300, 2050]
MULT = [None,
        {"Strength": 1.35, "Toughness": 1.45, "Speed": 1.50, "Endurance": 1.45, "Senses": 1.35},
        {"Strength": 1.25, "Toughness": 1.35, "Speed": 1.25, "Endurance": 1.25, "Senses": 1.30},
        {"Strength": 1.20, "Toughness": 1.20, "Speed": 1.30, "Endurance": 1.25, "Senses": 1.20},
        {"Strength": 1.25, "Toughness": 1.25, "Speed": 1.15, "Endurance": 1.20, "Senses": 1.15}]
MOLT_DAYS = [0, 1, 2, 3, 4]
MASS = [2.5, 5, 9, 22, 45]


# ---------------------------------------------------------------- hand models (spec only)

def r9(x):
    return Decimal(repr(float(x))).quantize(Decimal("1e-9"), rounding=ROUND_HALF_UP)


def whole(x):
    """Spec 2.1: round to 9 decimals with Decimal, then half up to a whole number."""
    return int(r9(x).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def two(x):
    """Spec 7.3: round to 9 decimals, then half up to 2."""
    return str(r9(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def shown(x):
    """system-format.md: a sheet shows a stat rounded as in 7.3, with two decimals, commas from 1,000."""
    return f"{Decimal(two(x)):,.2f}"


def shown_exp(n):
    """system-format.md (author, 2026-12-21): EXP on the page is the whole engine EXP / 100, two decimals."""
    return f"{Decimal(n) / 100:,.2f}"


def hand_exp(G, P, M, action, portion=1.0, party=1.0, n=0):
    share = 0.4 if action == "kill" else 0.6
    rel = min(2.5, max(0.25, P / M))
    step = 0.5 if P < M else 0.2
    return whole(G * share * portion * party * rel / (1 + step * n))


class Hatchling:
    """The spec's EXP-to-stats rule for him, by hand: gain = EXP x per_point(stage before) x feeds; molt after."""

    def __init__(self):
        self.s = dict(HATCHLING)
        self.exp = 0
        self.stage = 0

    def M(self):
        return sum(self.s.values()) / 5

    def feed(self, exp, feeds):
        for k, w in feeds.items():
            self.s[k] += exp * PER_POINT[self.stage] * w
        self.exp += exp
        while self.stage + 1 < len(STAGE_AT) and self.exp >= STAGE_AT[self.stage + 1]:
            self.stage += 1
            for k, m in MULT[self.stage].items():
                self.s[k] *= m


def ev(chapter, day, event, **kw):
    return {"chapter": chapter, "day": day, "event": event, **kw}


HATCH = ev("0001", 1, "hatch")


def fresh():
    return E.Data()


def run(events, data=None):
    return E.replay(events, data or fresh())


# the planned ch 1-11 events, typed here from spec 7.2, 2.1 and 8 (not loaded from the builder's fixture)
CH = [
    HATCH,
    ev("0002", 1, "use_skill", skill="climbing", strain="limit", count=3),
    ev("0003", 2, "use_skill", skill="climbing", strain="hard", count=3),
    ev("0003", 2, "use_skill", skill="bite", strain="limit", result="fail"),
    ev("0003", 2, "use_skill", skill="tail_strike", strain="hard"),
    ev("0003", 2, "eat", thing="hawk egg", carcass="egg-1", portion=1, kg=0.06),
    ev("0004", 2, "use_skill", skill="bite", strain="hard", result="fail"),
    ev("0004", 2, "eat", thing="mountain goat", carcass="goat-0004", portion=0.25, kg=0.214),
    ev("0005", 2, "kill", thing="beetle"),
    ev("0005", 2, "eat", thing="beetle", carcass="beetle-0005", portion=1, kg=0.005),
    ev("0006", 3, "use_skill", skill="climbing", strain="limit", count=3),
    ev("0007", 4, "gain_item", item="marmot carcass", where="carried:jaws", carcass="marmot-0007"),
    ev("0008", 4, "use_skill", skill="bite", strain="hard"),
    ev("0008", 4, "eat", thing="marmot", carcass="marmot-0007", portion=0.579, kg=0.75),
    ev("0009", 5, "use_skill", skill="bite", strain="hard", result="fail", count=2),
    ev("0009", 5, "eat", thing="mountain goat", carcass="goat-0009", portion=0.25, kg=0.214),
    ev("0010", 6, "use_skill", skill="climbing", strain="hard"),
    ev("0010", 6, "use_skill", skill="bite", strain="hard"),
    ev("0010", 6, "eat", thing="hawk egg", carcass="egg-2", portion=1, kg=0.06),
    ev("0010", 6, "use_skill", skill="bite", strain="limit"),
    ev("0010", 6, "kill", thing="hawk", strain="limit", **{"with": ["bite", "climbing"]}),
    ev("0010", 6, "eat", thing="hawk", carcass="hawk-0010", portion=0.89, kg=0.69),
]

FEEDS = {"hawk egg": {"Endurance": 0.6, "Toughness": 0.4}, "mountain goat": {"Strength": 0.4, "Toughness": 0.3, "Endurance": 0.3},
         "beetle": {"Toughness": 0.5, "Endurance": 0.5}, "marmot": {"Strength": 0.4, "Endurance": 0.4, "Senses": 0.2},
         "hawk": {"Speed": 0.4, "Senses": 0.4, "Strength": 0.2}}


# ---------------------------------------------------------------- 1. rounding at display only

class Rounding(unittest.TestCase):
    def test_exp_whole_half_up_with_noise_removed(self):
        self.assertEqual(E.exp_round(4.5), 5)
        self.assertEqual(E.exp_round(0.4), 0)
        self.assertEqual(E.exp_round(0.5), 1)                 # half up, not banker's
        self.assertEqual(E.exp_round(2.5), 3)
        self.assertEqual(E.exp_round(2.4999999999), 3)        # float noise past 9 decimals is removed
        self.assertEqual(E.exp_round(2.4999999), 2)           # a real 2.4999999 stays below half

    def test_fmt_stat(self):
        self.assertEqual(E.fmt_stat(2.675), "2.68")           # format(2.675, ".2f") gives 2.67
        self.assertEqual(E.fmt_stat(1.005), "1.01")
        self.assertEqual(E.fmt_stat(2.674999), "2.67")
        self.assertEqual(E.fmt_stat(5), "5.00")
        self.assertEqual(E.fmt_stat(10), "10.00")             # an untrained adult
        self.assertEqual(E.fmt_stat(41.5), "41.50")
        self.assertEqual(E.fmt_stat(4150), "4,150.00")        # commas from 1,000
        self.assertEqual(E.fmt_stat(0.004999), "0.00")
        for n in (0, 1, 5, 99, 100, 150, 155, 999, 1000, 123456, 18381983321):
            self.assertEqual(E.fmt_exp(n), shown_exp(n))
        self.assertEqual(E.fmt_exp(18381983321), "183,819,833.21")
        self.assertEqual(E.fmt_int(999), "999")
        self.assertEqual(E.fmt_int(1000), "1,000")
        self.assertEqual(E.fmt_int(2671), "2,671")

    def test_stats_kept_unrounded_inside(self):
        w = run(CH[:14])                                    # through the marmot (11 EXP x 0.04 x 0.2: Senses +0.088)
        self.assertAlmostEqual(w.him.stats["Senses"], 3.588, places=12)
        self.assertEqual(E.sheet_lines(w)["Senses"], "3.59")

    def test_exp_rounded_once_per_event_not_cumulative(self):
        # beetle kill 0.4 -> 0 and beetle eat 0.6 -> 1: total 1, not round(1.0)=1 by luck; check each event
        w = run(CH[:10])
        exps = [r["exp"] for r in w.records[7:10]]
        self.assertEqual(exps, [150, 0, 1])


# ---------------------------------------------------------------- 2. EXP rule and the worked example (2.1)

class WorkedExample(unittest.TestCase):
    def test_every_event_by_hand(self):
        h = Hatchling()
        want = []
        # (index in CH, kind, G, P, action, portion, n)
        plan = [(5, "hawk egg", 30, 0.5, "eat", 1, 0), (7, "mountain goat", 400, 25, "eat", 0.25, 0),
                (8, "beetle", 4, 0.2, "kill", 1, 0), (9, "beetle", 4, 0.2, "eat", 1, 0),
                (13, "marmot", 40, 2, "eat", 0.579, 0), (15, "mountain goat", 400, 25, "eat", 0.25, 1),
                (18, "hawk egg", 30, 0.5, "eat", 1, 1), (20, "hawk", 70, 6, "kill", 1, 0), (21, "hawk", 70, 6, "eat", 0.89, 0)]
        for i, kind, G, P, act, portion, n in plan:
            g = hand_exp(G, P, h.M(), act, portion, 1, n)
            want.append((i, g))
            h.feed(g, FEEDS[kind])
        self.assertEqual([g for _, g in want], [7, 150, 0, 1, 11, 125, 3, 45, 39])   # this older sample's events
        w = run(CH)
        self.assertEqual([w.records[i]["exp"] for i, _ in want], [g for _, g in want])
        self.assertEqual(w.him.exp, 381)
        self.assertEqual(h.exp, 381)
        for s in STATS:
            self.assertAlmostEqual(w.him.stats[s], h.s[s], places=9)
        # 0011, after the molt window: 7.49 / 6.21 / 3.64 / 6.29 / 6.13
        w2 = run(CH + [ev("0011", 7, "expect", what="stage", value=1)])
        self.assertEqual([E.sheet_lines(w2)[s] for s in STATS], ["7.49", "6.21", "3.64", "6.29", "6.13"])
        self.assertEqual([shown(h.s[s]) for s in STATS], ["7.49", "6.21", "3.64", "6.29", "6.13"])

    def test_sheet_after_0004_and_0009(self):
        w = run(CH[:8])
        self.assertEqual([E.sheet_lines(w)[s] for s in STATS], ["2.90", "2.71", "1.50", "2.57", "3.50"])
        w = run(CH[:16])
        self.assertEqual([E.sheet_lines(w)[s] for s in STATS], ["5.08", "4.23", "1.50", "4.26", "3.59"])
        self.assertEqual(E.sheet_lines(w)["EXP"], "2.94")

    def test_kill_crossing_uses_old_rate_then_multiplies(self):
        w = run(CH[:21])                       # through the hawk kill
        pre = run(CH[:20]).him.stats
        for s in STATS:
            gain = 45 * PER_POINT[0] * FEEDS["hawk"].get(s, 0)
            self.assertAlmostEqual(w.him.stats[s], (pre[s] + gain) * MULT[1][s], places=9)
        self.assertEqual(w.him.stage, 1)
        self.assertTrue(w.him.molting())
        self.assertEqual(E.sheet_lines(w)["Strength"], "--")

    def test_notices_at_the_kill(self):
        w = run(CH[:21])
        self.assertEqual([n["text"] for n in w.records[20]["notices"]], ["【EXP +0.45】", "【Bite Lv. 1】", "【Clinging Bite Lv. 1】"])
        self.assertEqual(w.records[8]["notices"], [])              # beetle kill gave 0: silence

    def test_proximity_after_0009(self):
        p = E.proximity(run(CH[:16]))
        self.assertEqual(p["band"], "close")                       # 294 of 320 = 91.9%
        self.assertAlmostEqual(p["frac"], 294 / 320)

    def test_kill_and_eat_counted_separately_party_share(self):
        D = fresh()
        ev_ = [HATCH, ev("0002", 1, "kill", thing="marmot", party_share=0.5),
               ev("0002", 1, "eat", thing="marmot", carcass="m1", portion=0.2, kg=0.02)]
        w = run(ev_, D)
        h = Hatchling()
        g1 = hand_exp(40, 2, h.M(), "kill", 1, 0.5, 0)
        h.feed(g1, FEEDS["marmot"])
        g2 = hand_exp(40, 2, h.M(), "eat", 0.2, 1, 0)       # n for eat is 0: kills don't count as meals
        self.assertEqual([w.records[1]["exp"], w.records[2]["exp"]], [g1, g2])


# ---------------------------------------------------------------- 3. repeats and relative strength

class Repeats(unittest.TestCase):
    def test_lizard_eats_wear_out(self):
        evs = [HATCH] + [ev("0002", 1 + i // 7, "eat", thing="lizard", carcass=f"l{i}", portion=1, kg=0.1) for i in range(8)]
        w = run(evs)
        got = [r["exp"] for r in w.records[1:]]
        h, want = Hatchling(), []
        for n in range(8):
            g = hand_exp(5, 0.5, h.M(), "eat", 1, 1, n)
            want.append(g)
            h.feed(g, {"Speed": 0.5, "Toughness": 0.5})
        self.assertEqual(want, [1, 1, 1, 0, 0, 0, 0, 0])           # spec 2.1
        self.assertEqual(got, want)

    def test_lizard_kills_wear_out(self):
        w = run([HATCH] + [ev("0002", 1, "kill", thing="lizard") for _ in range(5)])
        self.assertEqual([r["exp"] for r in w.records[1:]], [1, 0, 0, 0, 0])

    def test_step_boundary_P_equals_M_is_strong(self):
        D = fresh()
        D.creatures["probe"] = {"P": sum(HATCHLING.values()) / 5, "G": 100, "mass": 0.01, "feeds": {"Senses": 1.0}}
        self.assertAlmostEqual(D.creatures["probe"]["P"], 1.38)    # P == M exactly
        # first kill with a tiny party share gives 0 EXP (M unchanged), second kill sees n = 1 at P == M
        w = run([HATCH, ev("0002", 1, "kill", thing="probe", party_share=0.01), ev("0002", 1, "kill", thing="probe")], D)
        self.assertEqual(w.records[1]["exp"], 0)
        self.assertEqual(w.records[2]["exp"], whole(100 * 0.4 / 1.2))       # 33, not 27 (weak step)

    def test_one_carcass_one_n(self):
        evs = [HATCH,
               ev("0002", 1, "eat", thing="mountain goat", carcass="g1", portion=0.1, kg=0.09),
               ev("0002", 2, "eat", thing="mountain goat", carcass="g1", portion=0.1, kg=0.09),
               ev("0002", 3, "eat", thing="mountain goat", carcass="g2", portion=0.1, kg=0.09)]
        w = run(evs)
        self.assertEqual([r["exp"] for r in w.records[1:]], [60, 60, whole(400 * 0.6 * 0.1 * 2.5 / 1.2)])

    def test_rel_clamps(self):
        w = run(CH[:6])
        self.assertEqual(w.records[5]["exp"], 7)        # egg: 0.5 / 1.38 = 0.362, no clamp -> 6.52 -> 7
        w = run(CH[:19])
        self.assertEqual(w.records[18]["exp"], 3)       # second egg: 0.5 / 3.73 clamps up to 0.25, n 1 -> 4.5 / 1.5 = 3
        w = run(CH[:8])
        self.assertEqual(w.records[7]["exp"], 150)      # goat: 25 / 1.44 clamps down to 2.5

    def test_grinding_1000_lizards(self):
        evs, day, k = [HATCH], 1, 0
        for i in range(1000):
            if k == 7:
                day, k = day + 1, 0
            evs.append(ev("0011", day, "kill", thing="lizard"))
            evs.append(ev("0011", day, "eat", thing="lizard", carcass=f"z{i}", portion=1, kg=0.1))
            k += 1
        w = run(evs)
        h = Hatchling()
        for n in range(1000):
            h.feed(hand_exp(5, 0.5, h.M(), "kill", 1, 1, n), {"Speed": 0.5, "Toughness": 0.5})
            h.feed(hand_exp(5, 0.5, h.M(), "eat", 1, 1, n), {"Speed": 0.5, "Toughness": 0.5})
        self.assertEqual(h.exp, 4)
        self.assertEqual(w.him.exp, 4)
        self.assertEqual(day, 143)                      # spec says 144 days; 1000 / 7 = 142.9 -> day 143
        self.assertEqual(two(w.him.M(w.data)), two(h.M()))
        self.assertEqual(two(h.M()), "1.41")
        self.assertEqual(w.him.stage, 0)


# ---------------------------------------------------------------- 4. levels (2.4)

class Levels(unittest.TestCase):
    def person(self, level=0, cls="hunter", exp=0, **kw):
        D = fresh()
        D.people["p"] = {"level": level, "class": cls, "exp": exp, **kw}
        return D

    def test_to_next_and_totals(self):
        tot = 0
        for L in range(0, 81):
            if L in (1, 3, 5, 10, 14, 20, 30, 50, 80):
                self.assertEqual(tot, {1: 100, 3: 1400, 5: 5500, 10: 38500, 14: 101500, 20: 287000, 30: 945500,
                                       50: 4292500, 80: 17388000}[L])
            self.assertEqual(fresh().to_next(L), 100 * (L + 1) ** 2)
            tot += 100 * (L + 1) ** 2

    def test_human_stats(self):
        D = fresh()
        self.assertEqual(D.human_stats(14, "hunter"),
                         {"Strength": 38.0, "Toughness": 34.5, "Speed": 41.5, "Endurance": 34.5, "Senses": 41.5})
        self.assertEqual(D.human_stats(17, "warrior")["Strength"], 52.5)
        self.assertEqual(D.human_stats(0, None), {s: 10 for s in STATS})

    def test_several_levels_in_one_meal_and_carry_over(self):
        D = self.person(0)
        D.creatures["big"] = {"P": 1000, "G": 2000, "mass": 0.3, "feeds": {"Senses": 1}}
        # 2000 x 0.6 x 2.5 = 3000 EXP: levels 0->1 (100), 1->2 (400), 2->3 (900), 3->4 (1600): 3000 exactly
        w = run([HATCH, ev("0002", 1, "eat", who="p", thing="big", carcass="b", portion=1, kg=0.3)], D)
        p = w.actors["p"]
        self.assertEqual((p.level, p.exp), (4, 0))
        self.assertEqual([n["text"] for n in w.records[1]["notices"] if n["text"].startswith("【Level")],
                         ["【Level 1】", "【Level 2】", "【Level 3】", "【Level 4】"])
        self.assertEqual(E.sheet_lines(w, "p")["EXP"], "0.00 of 25.00")

    def test_heart_eater(self):
        D = self.person(14, exp=21900, skills={"tracking": 1, "spear": 1, "lunge": 1, "snare": 1})
        w = run([HATCH, ev("0060", 1, "eat", who="p", thing="foster mother", carcass="her", portion=0.35, kg=4.5)], D)
        self.assertEqual(w.records[1]["exp"], whole(1743 * 0.6 * 0.35 * (70 / 38)))
        self.assertEqual(w.records[1]["exp"], 674)
        self.assertEqual(E.sheet_lines(w, "p")["EXP"], "0.74 of 256.00")
        self.assertEqual(w.actors["p"].level, 15)

    def test_table_24_kill_then_eat_levels_up_between(self):
        # spec 2.4 says a level-0 human gets 1,000 from killing and eating a mountain goat. That holds only if
        # the kill (400) doesn't level them up before the eat. By the rule (M read just before each event)
        # it does: level 1, M 12, so the eat gives 400 x 0.6 x 25/12 = 500, total 900. See Review notes.
        D = self.person(0)
        w = run([HATCH, ev("0002", 1, "kill", who="p", thing="mountain goat"),
                 ev("0002", 1, "eat", who="p", thing="mountain goat", carcass="g", portion=1, kg=60)], D)
        self.assertEqual(w.records[1]["exp"], 400)
        self.assertEqual(w.records[2]["exp"], hand_exp(400, 25, 12, "eat"))
        self.assertEqual(w.records[1]["exp"] + w.records[2]["exp"], 900)
        # with the level held (what the table means): level 5 hunter, 0 EXP into the level, M 20
        D = self.person(5, skills={"tracking": 1, "spear": 1, "lunge": 1, "snare": 1})
        w = run([HATCH, ev("0002", 1, "kill", who="p", thing="mountain goat"),
                 ev("0002", 1, "eat", who="p", thing="mountain goat", carcass="g", portion=1, kg=60)], D)
        self.assertEqual(w.records[1]["exp"] + w.records[2]["exp"], 500)

    def test_class_grants(self):
        D = self.person(0)
        D.creatures["big"] = {"P": 1000, "G": 2000, "mass": 0.3, "feeds": {"Senses": 1}}
        w = run([HATCH, ev("0002", 1, "eat", who="p", thing="big", carcass="b", portion=1, kg=0.3)], D)
        p = w.actors["p"]
        # spear granted at 1, then +10 at levels 2, 3, 4 = 40 -> rank 3; lunge granted at 3, +10 at 4 = 20 -> rank 2
        self.assertEqual(p.rank(w.data, "spear"), 3)
        self.assertEqual(p.rank(w.data, "tracking"), 3)
        self.assertEqual(p.rank(w.data, "lunge"), 2)
        self.assertEqual(p.rank(w.data, "snare"), 0)
        D = fresh()
        self.assertEqual([L for L in range(1, 41) if D.is_grant_level(L)], [1, 3, 5, 10, 15, 20, 25, 30, 35, 40])

    def test_illegal_people(self):
        for bad in [{"level": 3, "class": "hunter", "exp": 1600},                         # EXP not below to_next
                    {"level": 3, "class": "hunter", "skills": {"tracking": 1}},           # spear granted at 1, missing
                    {"level": 1, "class": "hunter", "skills": {"tracking": 1, "spear": 11}},
                    {"level": 3, "class": "hunter", "skills": {"tracking": 1, "spear": 1, "lunge": 1, "running_thrust": 3}},
                    {"level": 2}]:
            D = fresh()
            D.people["p"] = bad
            with self.assertRaises(E.GameError, msg=bad):
                E.World(D)


# ---------------------------------------------------------------- 5. the multiplier chain (4.5, 4.6)

def stage_traits(n):
    D = fresh()
    a = E.Actor("x", "dragon")
    a.stats, a.stage = dict(HATCHLING), n
    return a.traits(D)


BITE = {"name": "bite", "W": 1.0, "tags": ["natural", "tooth"], "hold": True}


class Chain(unittest.TestCase):
    def test_A_bite_after_molt(self):
        D = fresh()
        w = run(CH)
        st = w.him.stats["Strength"]
        v, f = E.resolve(D, "power", st * 1.0, ranks={"bite": 1, "climbing": 2, "hold_fast": 1}, named=["bite", "climbing"],
                         attack=BITE, traits=stage_traits(1))
        self.assertAlmostEqual(v, st * 1.10 * 1.30, places=12)
        self.assertEqual(f["C"], 1.0)                       # Clinging Bite never adds to Power
        self.assertEqual(f"{v:.4f}", "10.7173")

    def test_A2_hold_braced_and_unbraced(self):
        D = fresh()
        st = run(CH).him.stats["Strength"]
        kw = dict(ranks={"bite": 1, "climbing": 2, "hold_fast": 1}, named=["bite", "climbing"], attack=BITE, traits=stage_traits(1))
        v, _ = E.resolve(D, "hold", st, conditions=["braced"], **kw)
        self.assertAlmostEqual(v, st * 1.20 * 1.15 * 1.20, places=12)
        self.assertEqual(f"{v:.4f}", "12.4111")
        v, f = E.resolve(D, "hold", st, **kw)               # not braced: no Climbing, no Clinging Bite, no grip trait
        self.assertEqual((f["K"], f["C"], f["B"]), (1.0, 1.0, 1.0))

    def test_B_hunter_spear(self):
        D = fresh()
        spear = D.items["hunting spear"]["weapon"]
        v, f = E.resolve(D, "power", 38.0 * 2.0, ranks={"spear": 4, "lunge": 3, "running_thrust": 2}, named=["spear", "lunge"],
                         conditions=["closing"], attack=spear, items=["barbed head"], situation=[{"power": 1.1}])
        self.assertAlmostEqual(v, 76 * 1.64 * 1.30 * 1.20 * 1.10, places=9)
        self.assertEqual(f"{v:.4f}", "213.8822")

    def caps_data(self):
        D = fresh()
        for k in ("t1", "t2", "t3"):
            D.skills[k] = {"name": k, "tags": ["strike"], "rolls": [{"roll": "power", "per_rank": 0.1}]}
        D.combos["hold_more"] = {"name": "x", "skills": ["bite", "climbing"], "rolls": [{"roll": "hold", "per_rank": 0.2, "when": ["braced"]}]}
        D.items["charm1"] = {"name": "c", "kg": 0, "tags": [], "bonus": [{"roll": "power", "value": 0.9}]}
        D.items["charm2"] = {"name": "c", "kg": 0, "tags": [], "bonus": [{"roll": "power", "value": 0.9}]}
        return D

    def test_C_caps_each_category_before_multiplying(self):
        D = self.caps_data()
        v, f = E.resolve(D, "power", 10, ranks={"t1": 10, "t2": 10, "t3": 6}, named=["t1", "t2", "t3"],
                         situation=[{"power": 0.5}, {"power": 0.4}])
        self.assertEqual((f["K"], f["E"]), (3.0, 0.25))
        self.assertAlmostEqual(v, 7.5, places=12)
        v, f = E.resolve(D, "power", 10, items=["charm1", "charm2"], situation=[{"power": 1.5}, {"power": 1.5}])
        self.assertEqual((f["I"], f["E"]), (2.5, 2.0))     # 1 + 1.8 capped at 2.5; 2.25 clamped to 2.0
        self.assertAlmostEqual(v, 50.0, places=12)

    def test_D_exhausted(self):
        D = fresh()
        D.skills["t1"] = {"name": "t", "tags": [], "rolls": [{"roll": "power", "per_rank": 0.1}]}
        v, _ = E.resolve(D, "power", 10, ranks={"t1": 3}, named=["t1"], states=["exhausted"])
        self.assertAlmostEqual(v, 6.5, places=12)

    def test_combo_cap_one_combo_and_ties(self):
        D = self.caps_data()
        base = dict(named=["bite", "climbing"], conditions=["braced"])
        _, f = E.resolve(D, "hold", 1, ranks={"bite": 10, "climbing": 10, "hold_fast": 10}, **base)
        self.assertEqual(f["C"], 2.0)                       # 1 + 1.5, capped at 2.0
        _, f = E.resolve(D, "hold", 1, ranks={"bite": 3, "climbing": 3, "hold_fast": 3, "hold_more": 2}, **base)
        self.assertEqual((f["combo"], f["C"]), ("hold_fast", 1 + 3 * 0.15))   # highest rank only, never stacked
        _, f = E.resolve(D, "hold", 1, ranks={"bite": 3, "climbing": 3, "hold_fast": 2, "hold_more": 2}, **base)
        self.assertEqual(f["combo"], "hold_fast")           # tie: combos.json order
        self.assertAlmostEqual(f["C"], 1.30)
        _, f = E.resolve(D, "hold", 1, ranks={"bite": 3, "climbing": 3, "hold_fast": 3}, named=["bite"], conditions=["braced"])
        self.assertEqual(f["C"], 1.0)                       # only one of its skills named: no combo

    def test_named_limit_passives_and_unnamed(self):
        D = fresh()
        with self.assertRaises(E.GameError):
            E.resolve(D, "power", 1, named=["spear", "lunge", "bite", "climbing"])
        v, f = E.resolve(D, "hp", 100, ranks={"endure": 2, "haul": 1, "spear": 1, "lunge": 1, "bite": 1},
                         named=["spear", "lunge", "bite", "endure", "haul"])
        self.assertAlmostEqual(f["K"], 1.10)                # passives don't count toward 3, and apply
        _, f = E.resolve(D, "hp", 100, ranks={"endure": 2})
        self.assertAlmostEqual(f["K"], 1.10)                # passive applies unnamed
        _, f = E.resolve(D, "power", 1, ranks={"bite": 5}, attack=BITE)
        self.assertEqual(f["K"], 1.0)                       # non-passive unnamed doesn't apply

    def test_states_multiply(self):
        D = fresh()
        _, f = E.resolve(D, "power", 1, states=["molting", "latched"])
        self.assertAlmostEqual(f["S"], 0.56)
        _, f = E.resolve(D, "armour", 1, states=["molting", "latched"])
        self.assertAlmostEqual(f["S"], 0.7)

    def test_traits_replace_per_line(self):
        t4 = {t["line"]: t["value"] for t in stage_traits(4)}
        self.assertEqual(t4, {"bite": 1.6, "grip": 1.4, "armour": 1.25, "fall": 0.5, "sprint": 1.1})
        D = fresh()
        _, f = E.resolve(D, "power", 1, attack=BITE, traits=stage_traits(4))
        self.assertEqual(f["B"], 1.6)                       # not 1.3 x 1.6
        _, f = E.resolve(D, "armour", 1, against=["natural", "talon"], traits=stage_traits(4))
        self.assertEqual(f["B"], 1.25)
        _, f = E.resolve(D, "armour", 1, against=["point"], traits=stage_traits(4))
        self.assertEqual(f["B"], 1.0)

    def test_materials_table_47(self):
        D = fresh()
        st = run(CH).him.stats["Strength"]
        kw = dict(ranks={"bite": 1}, named=["bite"], attack=BITE, traits=stage_traits(1))
        self.assertGreaterEqual(E.resolve(D, "power", st, **kw)[0], 9.0)                        # goat hide, after window
        self.assertLess(E.resolve(D, "power", st, states=["molting"], **kw)[0], 9.0)           # inside: skid
        p = lambda s, r, n: E.resolve(D, "power", s, ranks={"bite": r}, named=["bite"], attack=BITE, traits=stage_traits(n))[0]
        self.assertEqual(f"{p(18.3, 3, 3):.2f}", "30.93")                                       # leg bone 45: no
        self.assertEqual(f"{p(18.3, 6, 3):.2f}", "38.06")                                       # no
        self.assertEqual(f"{p(18.3, 10, 3):.2f}", "47.58")                                      # yes, only at Bite 10
        self.assertEqual(f"{p(25.7, 2, 4):.2f}", "49.34")                                       # stage 4: yes
        g = lambda s, r, n: E.resolve(D, "grip", s, ranks={"climbing": r}, named=["climbing"], conditions=["braced"], traits=stage_traits(n))[0]
        self.assertEqual(f"{g(18.3, 3, 3):.2f}", "28.55")                                       # cling 40: no
        self.assertEqual(f"{g(18.3, 5, 3):.2f}", "32.94")                                       # no
        self.assertEqual(f"{g(25.7, 3, 4):.2f}", "46.77")                                       # stage 4: yes


# ---------------------------------------------------------------- 6. stages: one big meal, several at once (3.1)

class BigMeals(unittest.TestCase):
    def titan(self, G):
        D = fresh()
        D.creatures["titan"] = {"P": 100.0, "G": G, "mass": 0.4, "feeds": {"Strength": 1.0}}
        return D

    def test_one_crossing(self):
        D = self.titan(220)                                 # 220 x 0.6 x 2.5 = 330 EXP: crosses 320
        w = run([HATCH, ev("0002", 3, "eat", thing="titan", carcass="t", portion=1, kg=0.4)], D)
        h = Hatchling()
        h.feed(330, {"Strength": 1.0})
        self.assertEqual(w.him.stage, 1)
        self.assertAlmostEqual(w.him.stats["Strength"], (0.5 + 330 * 0.04) * 1.35)
        self.assertAlmostEqual(w.him.stats["Strength"], h.s["Strength"])
        self.assertEqual(w.records[1]["notices"], [{"who": "him", "text": "【EXP +3.30】"}])   # nothing at a molt
        self.assertTrue(w.him.molting())
        # the stomach that day is still the hatchling's (0.75 kg): 0.4 kg more doesn't fit
        with self.assertRaises(E.GameError):
            run([HATCH, ev("0002", 3, "eat", thing="titan", carcass="t", portion=1, kg=0.4),
                 ev("0002", 3, "eat", thing="lizard", carcass="l", portion=1, kg=0.1),
                 ev("0002", 3, "eat", thing="lizard", carcass="l2", portion=1, kg=0.1),
                 ev("0002", 3, "eat", thing="lizard", carcass="l3", portion=1, kg=0.1),
                 ev("0002", 3, "eat", thing="lizard", carcass="l4", portion=1, kg=0.1)], D)
        # window ends at the start of day 3 + 1
        w = run([HATCH, ev("0002", 3, "eat", thing="titan", carcass="t", portion=1, kg=0.4),
                 ev("0003", 4, "expect", what="molting", value=False)], D)
        self.assertEqual(E.sheet_lines(w)["Strength"], shown((0.5 + 13.2) * 1.35))
        self.assertAlmostEqual(w.him.stomach_room, 0.3 * 5)

    def test_three_stages_in_one_meal(self):
        D = self.titan(1100)                                # 1650 EXP: crosses 320, 720 and 1300 (not 2050)
        s0 = 0.5 + 1650 * 0.04
        base = [HATCH, ev("0002", 10, "eat", thing="titan", carcass="t", portion=1, kg=0.4)]
        exp_at = {10: (1, True, s0 * 1.35), 11: (2, True, s0 * 1.35 * 1.25), 12: (2, True, s0 * 1.35 * 1.25),
                  13: (3, True, s0 * 1.35 * 1.25 * 1.2), 15: (3, True, s0 * 1.35 * 1.25 * 1.2),
                  16: (3, False, s0 * 1.35 * 1.25 * 1.2)}
        for day, (stage, molting, st) in exp_at.items():
            evs = base + ([ev("0003", day, "expect", what="exp", value=1650)] if day > 10 else [])
            w = run(evs, D)
            self.assertEqual((day, w.him.stage, w.him.molting()), (day, stage, molting))
            self.assertAlmostEqual(w.him.stats["Strength"], st, places=9)
            self.assertEqual(E.sheet_lines(w)["Speed"], "--" if molting else shown(1.5 * 1.50 * 1.25 * 1.30))
        # jumping straight to a far day closes all three windows in order
        w = run(base + [ev("0003", 40, "expect", what="stage", value=3)], D)
        self.assertFalse(w.him.molting())
        self.assertAlmostEqual(w.him.stats["Toughness"], 0.8 * 1.45 * 1.35 * 1.20)
        self.assertAlmostEqual(w.him.stomach_room, 0.3 * 22)

    def test_meal_inside_a_queued_window_uses_the_started_stage(self):
        D = self.titan(1100)
        w = run([HATCH, ev("0002", 10, "eat", thing="titan", carcass="t", portion=1, kg=0.4),
                 ev("0002", 10, "eat", thing="lizard", carcass="l", portion=1, kg=0.1)], D)
        g = w.records[2]["exp"]
        self.assertGreaterEqual(g, 1)
        before = run([HATCH, ev("0002", 10, "eat", thing="titan", carcass="t", portion=1, kg=0.4)], D).him.stats["Speed"]
        self.assertAlmostEqual(w.him.stats["Speed"] - before, g * 0.020 * 0.5)   # stage 1's rate

    def test_second_crossing_in_window_is_queued_not_refused(self):
        D = self.titan(220)
        D.creatures["titan2"] = {"P": 100.0, "G": 300, "mass": 0.3, "feeds": {"Senses": 1.0}}
        w = run([HATCH, ev("0002", 3, "eat", thing="titan", carcass="t", portion=1, kg=0.4),
                 ev("0002", 3, "eat", thing="titan2", carcass="t2", portion=1, kg=0.3)], D)
        self.assertEqual(w.him.exp, 330 + w.records[2]["exp"])
        self.assertGreaterEqual(w.him.exp, 720)
        self.assertEqual((w.him.stage, w.him.queue), (1, [2]))


# ---------------------------------------------------------------- 7. skills (4.1, 4.4)

class Skills(unittest.TestCase):
    def test_curve(self):
        D = fresh()
        want = [5 * (r * r - r + 2) for r in range(1, 11)]
        self.assertEqual(want, [10, 20, 40, 70, 110, 160, 220, 290, 370, 460])
        for r, t in enumerate(want, 1):
            self.assertEqual(D.rank_for(t), r)
            self.assertEqual(D.rank_for(t - 0.01), r - 1)
        self.assertEqual(D.rank_for(100000), 10)

    def test_practice_rates_and_daily_cap(self):
        w = run([HATCH, ev("0002", 1, "use_skill", skill="climbing", strain="hard", count=5),
                 ev("0002", 1, "use_skill", skill="climbing", strain="limit"),
                 ev("0002", 2, "use_skill", skill="climbing", strain="limit", result="fail", count=2),
                 ev("0002", 2, "use_skill", skill="climbing", strain="easy", count=3)])
        self.assertAlmostEqual(w.him.practice["climbing"], 3 + 0 + 3)   # 3 counted hard, 2 over, limit over cap; then 2 x 1.5
        self.assertTrue(w.records[1]["warnings"] and w.records[2]["warnings"])
        self.assertEqual(w.him.rank(w.data, "climbing"), 0)

    def test_notice_and_blank_name(self):
        evs = [HATCH] + [ev("0002", d, "use_skill", skill="tail_strike", strain="limit", count=3) for d in (1, 2)]
        w = run(evs)
        self.assertEqual(w.records[1]["notices"], [])
        self.assertEqual([n["text"] for n in w.records[2]["notices"]], ["【??? Lv. 1】"])
        self.assertIn("??? Lv. 1", E.render_sheet(w).splitlines())

    def test_rank_up_notices_climbing_2_in_0006(self):
        w = run(CH[:11])
        self.assertEqual(w.him.practice["climbing"], 21)
        self.assertEqual([n["text"] for n in w.records[10]["notices"]], ["【Climbing Lv. 2】"])
        self.assertEqual([n["text"] for n in run(CH[:3]).records[2]["notices"]], ["【Climbing Lv. 1】"])

    def test_kill_credit_one_rank_one_use(self):
        w = run(CH[:21])
        self.assertEqual(w.him.practice["bite"], 10)                    # 8 + 13.5 capped at rank 1's 10
        self.assertAlmostEqual(w.him.practice["climbing"], 22 + 3 + 0.25 * 45)   # 36.25 < 40, under the cap
        self.assertEqual(w.him.practice["hold_fast"], 10)
        # no uses left that day: no credit
        evs = [HATCH, ev("0002", 1, "use_skill", skill="bite", strain="hard", count=3),
               ev("0002", 1, "kill", thing="marmot", strain="limit", **{"with": ["bite"]})]
        w = run(evs)
        self.assertEqual(w.him.practice["bite"], 3)
        self.assertTrue(w.records[2]["warnings"])

    def test_kill_credit_jump_capped_at_one_rank(self):
        D = fresh()
        D.creatures["titan"] = {"P": 100.0, "G": 200, "mass": 0.4, "feeds": {"Senses": 1.0}}
        w = run([HATCH, ev("0002", 1, "kill", thing="titan", strain="limit", **{"with": ["bite"]})], D)
        self.assertEqual(w.records[1]["exp"], 200)
        self.assertEqual(w.him.rank(w.data, "bite"), 1)                # 3 + 50 = 53 would be rank 3
        self.assertEqual(w.him.practice["bite"], 10)

    def test_combo_needs_both_named_and_ranked(self):
        evs = [HATCH, ev("0002", 1, "use_skill", skill="climbing", strain="limit", count=3),
               ev("0002", 1, "use_skill", skill="bite", strain="limit", count=3),
               ev("0002", 2, "use_skill", skill=["bite", "climbing"], strain="limit", count=3)]
        w = run(evs)
        # day 2: bite 9 -> 18 (rank 1 in the event), climbing 9 -> 18; combo then counts: 9
        self.assertEqual(w.him.practice.get("hold_fast"), 9)
        self.assertEqual(w.him.rank(w.data, "hold_fast"), 0)
        w = run(evs + [ev("0002", 3, "use_skill", skill=["bite", "climbing"], strain="hard")])
        self.assertEqual(w.him.rank(w.data, "hold_fast"), 1)
        self.assertEqual([n["text"] for n in w.records[4]["notices"]], ["【Clinging Bite Lv. 1】"])
        # one skill alone never feeds the combo
        w = run(evs[:3] + [ev("0002", 2, "use_skill", skill="bite", strain="limit", count=3)])
        self.assertNotIn("hold_fast", w.him.practice)

    def test_naming_rules(self):
        for bad in [ev("0002", 1, "use_skill", skill=["bite", "bite"]),
                    ev("0002", 1, "use_skill", skill=["bite", "climbing", "tail_strike", "swimming"]),
                    ev("0002", 1, "use_skill", skill="hold_fast"),
                    ev("0002", 1, "use_skill", skill="flying")]:
            with self.assertRaises(E.GameError, msg=bad):
                run([HATCH, bad])


# ---------------------------------------------------------------- 8. inventory (6)

class Inventory(unittest.TestCase):
    def test_his_carry_and_drag(self):
        w = run(CH[:8])
        carry, drag = w.carry_limits(w.him)
        self.assertAlmostEqual(carry, 2.5 * 2.9 * 0.4)
        self.assertAlmostEqual(drag, 3 * 2.5 * 2.9 * 0.4)
        w = run(CH[:12])                                     # the 4 kg marmot: over carry, under drag
        self.assertTrue(any("carry" in x for x in w.records[11]["warnings"]))
        D = fresh()
        D.items["rock"] = {"name": "rock", "kg": 5.0, "tags": []}
        with self.assertRaises(E.GameError):                 # 5 kg > drag 1.5 kg at the start
            run([HATCH, ev("0002", 1, "gain_item", item="rock", where="carried:jaws")], D)
        run([HATCH, ev("0002", 1, "gain_item", item="rock", where="stash:cave")], D)   # stashes weigh nothing on him

    def test_his_places(self):
        for where in ("storage", "carried:back", "pocket"):
            with self.assertRaises(E.GameError, msg=where):
                run([HATCH, ev("0002", 1, "gain_item", item="pendant", where=where)])

    def test_human_storage_slots_and_kg(self):
        D = fresh()
        self.assertEqual([D.storage_limits(L) for L in (0, 1, 3, 5, 10, 14, 80)],
                         [(0, 0.0), (3, 5), (5, 15), (7, 25), (12, 50), (16, 70), (82, 400)])
        D.people["p"] = {"level": 1, "class": "hunter", "skills": {"tracking": 1, "spear": 1}}
        g = lambda item, qty=1: ev("0002", 1, "gain_item", who="p", item=item, where="storage", qty=qty)
        w = run([HATCH, g("hunting spear"), g("barbed head"), g("pendant")], D)
        self.assertEqual(E.sheet_lines(w, "p")["Storage"], "3 of 3")
        with self.assertRaises(E.GameError):                 # a fourth kind: no slot
            run([HATCH, g("hunting spear"), g("barbed head"), g("pendant"), g("fist")], D)
        with self.assertRaises(E.GameError):                 # 3 spears = 6 kg > 5 kg, though one slot
            run([HATCH, g("hunting spear", 3)], D)
        run([HATCH, g("hunting spear", 2), g("barbed head", 5)], D)   # 4 + 1 = 5 kg exactly fits
        D.people["q"] = {"level": 0}
        with self.assertRaises(E.GameError):
            run([HATCH, ev("0002", 1, "gain_item", who="q", item="pendant", where="storage")], D)

    def test_lose_and_move(self):
        base = [HATCH, ev("0002", 1, "gain_item", item="pendant", where="carried:jaws", owner="foster mother")]
        w = run(base + [ev("0002", 1, "move_item", item="pendant", **{"from": "carried:jaws", "to": "stash:cave"})])
        it = w.holding("him")
        self.assertEqual([(i["where"], i["owner"]) for i in it], [("stash:cave", "foster mother")])
        with self.assertRaises(E.GameError):
            run(base + [ev("0002", 1, "lose_item", item="pendant", qty=2)])
        with self.assertRaises(E.GameError):
            run([HATCH, ev("0002", 1, "lose_item", item="pendant")])


# ---------------------------------------------------------------- 9. combat and determinism (5, 7.3)

class Combat(unittest.TestCase):
    def test_expected_0003_by_hand(self):
        w = run(CH[:5])                                       # the hawk fight comes before the egg
        a, b = E.fighter_him(w), E.fighter_creature(w.data, "hawk")
        x = E.expected(a, b)
        acc, dod = 0.6 * 1.5 + 0.4 * 3.5, 0.7 * 1.5 + 0.3 * 3.5
        hacc, hdod = 0.6 * 9.5 + 0.4 * 7, 0.7 * 9.5 + 0.3 * 7
        deals = acc / (acc + hdod) * 0.5 ** 2 / (0.5 + 4.5)
        takes = hacc / (hacc + dod) * 4.8 ** 2 / (4.8 + 0.8)
        self.assertAlmostEqual(x["a_deals"], deals)
        self.assertAlmostEqual(x["a_takes"], takes)
        self.assertEqual((f"{deals:.3f}", f"{takes:.3f}"), ("0.010", "3.299"))      # this older sample (the plan's row is spec 5.3)
        self.assertAlmostEqual(a.value("hp"), 5 * 0.8 + 5 * 0.6)

    def test_hit_clamp_and_damage(self):
        D = fresh()
        self.assertEqual(E.p_hit(D, 1000, 1), 0.95)
        self.assertEqual(E.p_hit(D, 1, 1000), 0.05)
        self.assertAlmostEqual(E.dmg(2, 6), 0.5)

    def test_sim_deterministic(self):
        w = run(CH[:20])
        mk = lambda: (E.fighter_him(w), E.fighter_creature(w.data, "hawk", situations=["wings_jammed"]))
        r1 = E.simulate(*mk(), n=2000, seed=7)
        random.seed(12345)                                    # global random state must not matter
        random.random()
        r2 = E.simulate(*mk(), n=2000, seed=7)
        self.assertEqual(r1, r2)
        r3 = E.simulate(*mk(), n=2000, seed=8)
        self.assertNotEqual(r1, r3)
        full = E.simulate(*mk())
        self.assertEqual((full["n"], full["seed"]), (10000, 1))
        self.assertEqual(f"{full['win']:.3f}", "0.940")       # this older sample, seed 1

    def test_replay_byte_for_byte(self):
        a = [E.render_sheet(run(CH[:i])) for i in range(2, len(CH) + 1)]
        b = [E.render_sheet(run(copy.deepcopy(CH[:i]))) for i in range(2, len(CH) + 1)]
        self.assertEqual(a, b)


# ---------------------------------------------------------------- 10. invalid logs (7.3)

class Invalid(unittest.TestCase):
    BAD = {
        "unknown key": [HATCH, ev("0002", 1, "eat", thing="lizard", carcass="l", portion=1, kg=0.1, flavour="x")],
        "unknown event": [HATCH, ev("0002", 1, "fly")],
        "chapter order": [HATCH, ev("0003", 1, "use_skill", skill="bite"), ev("0002", 1, "use_skill", skill="bite")],
        "day order": [HATCH, ev("0002", 3, "use_skill", skill="bite"), ev("0002", 2, "use_skill", skill="bite")],
        "missing day": [HATCH, {"chapter": "0002", "event": "use_skill", "skill": "bite"}],
        "bool day": [HATCH, {"chapter": "0002", "day": True, "event": "use_skill", "skill": "bite"}],
        "bad chapter": [HATCH, ev("2", 1, "use_skill", skill="bite")],
        "before hatch": [ev("0001", 1, "use_skill", skill="bite")],
        "hatch twice": [HATCH, HATCH],
        "kill eat-only": [HATCH, ev("0002", 1, "kill", thing="hawk egg")],
        "unknown creature": [HATCH, ev("0002", 1, "kill", thing="unicorn")],
        "over stomach": [HATCH, ev("0002", 1, "eat", thing="mountain goat", carcass="g", portion=0.4, kg=0.8)],
        "too few kg": [HATCH, ev("0002", 1, "eat", thing="mountain goat", carcass="g", portion=0.25, kg=0.1)],
        "past 1": [HATCH, ev("0002", 1, "eat", thing="hawk egg", carcass="e", portion=1, kg=0.06),
                   ev("0002", 1, "eat", thing="hawk egg", carcass="e", portion=0.5, kg=0.03)],
        "marrow behind bone": [HATCH, ev("0002", 1, "eat", thing="marmot", carcass="m", portion=0.8, kg=0.75)],
        "carcass kind": [HATCH, ev("0002", 1, "eat", thing="lizard", carcass="x", portion=0.5, kg=0.05),
                         ev("0002", 1, "eat", thing="beetle", carcass="x", portion=1, kg=0.005)],
        "no carcass": [HATCH, ev("0002", 1, "eat", thing="lizard", portion=1, kg=0.1)],
        "combo not listed": [HATCH, ev("0002", 1, "expect", what="skill", skill="iron_jaw", value=0)],
        "lost item not held": [HATCH, ev("0002", 1, "lose_item", item="pendant")],
        "failed expect": [HATCH, ev("0002", 1, "expect", what="exp", value=5)],
        "failed stat expect": [HATCH, ev("0002", 1, "expect", what="stat", stat="Strength", value=1.6)],
        "party share": [HATCH, ev("0002", 1, "kill", thing="lizard", party_share=0)],
        "kill skills without strain": [HATCH, ev("0002", 1, "kill", thing="lizard", **{"with": ["bite"]})],
    }

    def test_each_rejected(self):
        for name, evs in self.BAD.items():
            with self.subTest(name):
                with self.assertRaises(E.GameError):
                    run(evs)

    def test_warning_not_error_for_over_cap(self):
        w = run([HATCH, ev("0002", 1, "use_skill", skill="bite", count=4)])
        self.assertEqual(len(w.records[1]["warnings"]), 1)

    def test_expect_passes_when_right(self):
        run([HATCH, ev("0002", 1, "expect", what="stat", stat="Strength", value=0.5),
             ev("0002", 1, "expect", what="skill", skill="hold_fast", value=0)])

    def test_cli_validate_on_real_log(self):
        import subprocess
        r = subprocess.run([sys.executable, str(HERE / "cli.py"), "validate"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=1)
