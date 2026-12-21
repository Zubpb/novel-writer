"""Tests for the game engine: every worked example in bible/system-math.md as an assertion, plus the curve promises.

Usage: python3 tools/game/test_engine.py      (exit 1 on any failure)
"""
import copy
import json
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import engine as E  # noqa: E402
import samples  # noqa: E402

D = E.Data()
S = D.STATS
FIX = samples.ch01_11()          # older engine-mechanics sample (not the plan)
PLAN = samples.planned_ch01_11()  # the planned events of outlines 0004-0010 (system-math 2.1, 5.3, 8)


def world_after(chapter, events=FIX, data=D):
    return E.replay(events, data, upto=E.index_after_chapter(events, chapter))


def world_upto(n, events=FIX):
    return E.replay(events, D, upto=n)


def sheet(w, who="him"):
    L = E.sheet_lines(w, who)
    return [L[s] for s in S]


def first_index(chapter, event, thing=None, events=FIX):
    for i, e in enumerate(events):
        if e["chapter"] == chapter and e["event"] == event and (thing is None or e.get("thing") == thing):
            return i
    raise KeyError((chapter, event, thing))


def dragon(stats, stage, ranks=None):
    """A stand-in dragon for the hardness table (synthetic stats at a stage, like the spec's rows)."""
    a = E.Actor("x", "dragon")
    a.stats, a.stage = dict(stats), stage
    for k, r in (ranks or {}).items():
        a.practice[k] = float(D.threshold(r))
    return a


def ev(chapter, day, event, **kw):
    return {"chapter": chapter, "day": day, "event": event, **kw}


HATCH = ev("0001", 1, "hatch")


class Rounding(unittest.TestCase):
    def test_display_rounding(self):
        self.assertEqual(E.fmt_stat(2.675), "2.68")          # rounded half up (format(.2f) gives 2.67)
        self.assertEqual(E.fmt_stat(0.1 + 0.2), "0.30")
        self.assertEqual(E.fmt_stat(38), "38.00")             # an untrained adult reads 10.00
        self.assertEqual(E.fmt_stat(1234.5), "1,234.50")      # commas from 1,000
        self.assertEqual(E.fmt_stat(123.456), "123.46")
        # EXP on the page: the engine's whole EXP / 100, two decimals (author, 2026-12-21)
        self.assertEqual(E.fmt_exp(150), "1.50")
        self.assertEqual(E.fmt_exp(1), "0.01")
        self.assertEqual(E.fmt_exp(155), "1.55")
        self.assertEqual(E.fmt_exp(0), "0.00")
        self.assertEqual(E.fmt_exp(123456), "1,234.56")
        self.assertEqual(E.exp_round(2.4999999999), 3)
        self.assertEqual(E.exp_round(2.5), 3)
        self.assertEqual(E.exp_round(0.4), 0)
        self.assertEqual(E.fmt_int(1000), "1,000")
        self.assertEqual(E.fmt_int(999), "999")


class WorkedExample21(unittest.TestCase):
    """The older ch 3-11 sample (not the plan; the plan is PlannedBatch): engine mechanics such as a molt crossed by a kill."""

    def test_each_event(self):
        w = E.replay(FIX, D)
        rows = [r for r in w.records if r["exp"] is not None]
        got = [(r["event"]["chapter"], r["event"]["event"], r["event"]["thing"], r["exp"]) for r in rows]
        self.assertEqual(got, [("0003", "eat", "hawk egg", 7), ("0004", "eat", "mountain goat", 150),
                               ("0005", "kill", "beetle", 0), ("0005", "eat", "beetle", 1), ("0008", "eat", "marmot", 11),
                               ("0009", "eat", "mountain goat", 125), ("0010", "eat", "hawk egg", 3),
                               ("0010", "kill", "hawk", 45), ("0010", "eat", "hawk", 39)])
        ms = [r["derived"][0].split(",")[0] for r in rows]
        self.assertEqual(ms, ["M 1.380", "M 1.436", "M 2.636", "M 2.636", "M 2.644", "M 2.732", "M 3.732", "M 3.756", "M 5.796"])
        rels = [r["derived"][0].split(",")[1].strip() for r in rows]
        self.assertEqual(rels, ["rel 0.362", "rel 2.500", "rel 0.250", "rel 0.250", "rel 0.756", "rel 2.500", "rel 0.250", "rel 1.597", "rel 1.035"])
        ns = [r["derived"][0].split(",")[2].split("->")[0].strip() for r in rows]
        self.assertEqual(ns, ["n 0", "n 0", "n 0", "n 0", "n 0", "n 1", "n 1", "n 0", "n 0"])
        self.assertEqual(w.him.exp, 381)

    def test_totals_by_chapter(self):
        for ch, total in (("0003", 7), ("0004", 157), ("0005", 158), ("0008", 169), ("0009", 294), ("0010", 381)):
            self.assertEqual(world_after(ch).him.exp, total, ch)

    def test_sheet_values(self):
        self.assertEqual(sheet(world_after("0004")), ["2.90", "2.71", "1.50", "2.57", "3.50"])
        self.assertEqual(sheet(world_after("0005"))[1::2], ["2.73", "2.59"])
        self.assertEqual(sheet(world_after("0008")), ["3.08", "2.73", "1.50", "2.76", "3.59"])
        self.assertEqual(sheet(world_after("0009")), ["5.08", "4.23", "1.50", "4.26", "3.59"])
        self.assertEqual(sheet(world_after("0011")), ["7.49", "6.21", "3.64", "6.29", "6.13"])

    def test_sheet_after_0004_text(self):
        bar = "━" * 14
        self.assertEqual(E.render_sheet(world_after("0004")),
                         bar + "\nName: --\nRace: ???\nClass: --\nLevel: --\nEXP: 1.57\nStorage: --\n\n"
                         "Strength: 2.90\nToughness: 2.71\nSpeed: 1.50\nEndurance: 2.57\nSenses: 3.50\n\nSkills:\nClimbing Lv. 1\n" + bar)
        self.assertEqual(E.render_sheet(world_after("0004"), only=["Strength", "Endurance"]),
                         bar + "\nStrength: 2.90\nEndurance: 2.57\n" + bar)
        self.assertEqual(E.render_sheet(world_after("0004"), only=["EXP", "Strength", "Climbing"]),
                         bar + "\nEXP: 1.57\n\nStrength: 2.90\n\nSkills:\nClimbing Lv. 1\n" + bar)
        self.assertEqual(E.render_sheet(world_after("0004"), only=["Climbing"]), bar + "\nSkills:\nClimbing Lv. 1\n" + bar)
        # no skills, no heading
        self.assertNotIn("Skills:", E.render_sheet(world_after("0004"), only=["EXP", "Strength"]))
        self.assertNotIn("Skills:", E.render_sheet(E.replay([HATCH], D)))
        with self.assertRaises(E.GameError):
            E.render_sheet(world_after("0004"), only=["Strenght"])

    def test_molt_window_blanks_stats(self):
        w = world_after("0010")
        self.assertTrue(w.him.molting())
        self.assertEqual(sheet(w), ["--", "--", "--", "--", "--"])
        self.assertEqual(E.sheet_lines(w)["EXP"], "3.81")
        w11 = world_after("0011")
        self.assertFalse(w11.him.molting())
        self.assertEqual(w11.him.stage, 1)

    def test_crossing_uses_old_per_point(self):
        i = first_index("0010", "kill", "hawk")
        before, after = world_upto(i), world_upto(i + 1)
        # 45 EXP x 0.040 (stage 0) x feeds, then the stage-1 multipliers
        for s, w in D.creature("hawk")["feeds"].items():
            self.assertAlmostEqual(after.him.stats[s], (before.him.stats[s] + 45 * 0.040 * w) * D.stage(1)["mult"][s], 9)

    def test_stomach(self):
        w = world_after("0001")
        self.assertAlmostEqual(w.him.stomach_room, 0.75)
        bad = FIX[:6] + [ev("0003", 2, "eat", thing="mountain goat", carcass="g", portion=0.35, kg=0.8)]
        with self.assertRaisesRegex(E.GameError, "stomach"):
            E.replay(bad, D)
        bad = FIX[:6] + [ev("0003", 2, "eat", thing="mountain goat", carcass="g", portion=0.25, kg=0.1)]
        with self.assertRaisesRegex(E.GameError, "can't hold portion"):
            E.replay(bad, D)
        # day 6: egg 0.06 + hawk 0.69 fills 0.75 exactly; one more gram fails
        i = first_index("0010", "eat", "hawk")
        w = world_upto(i + 1)
        self.assertAlmostEqual(w.him.stomach_room, 0.0, 6)
        with self.assertRaisesRegex(E.GameError, "stomach"):
            w.apply(ev("0010", 6, "eat", thing="beetle", carcass="b2", portion=1, kg=0.005), 99)

    def test_goat_heart_first(self):
        w = world_after("0003")
        c = D.creature("mountain goat")
        kg = w._carcass_take(c, {"thing": "mountain goat", "taken": {}, "eaten": 0.0}, 0.25, False, dry=True)
        self.assertEqual(round(kg, 3), 0.214)

    def test_one_carcass_one_n(self):
        evs = [HATCH, ev("0002", 1, "eat", thing="hawk", carcass="h1", portion=0.35, kg=0.006),
               ev("0002", 2, "eat", thing="hawk", carcass="h1", portion=0.2, kg=0.084),
               ev("0002", 2, "eat", thing="hawk", carcass="h2", portion=0.35, kg=0.006)]
        w = E.replay(evs, D)
        ns = [r["derived"][0].split(",")[2].split("->")[0].strip() for r in w.records[1:]]
        self.assertEqual(ns, ["n 0", "n 0", "n 1"])

    def test_marrow_behind_bone(self):
        # 0008: a marmot's bones (4.0) are shut to him, so a marmot is at most 0.75 of its growth to him
        base = FIX[: first_index("0008", "eat", "marmot")]
        with self.assertRaisesRegex(E.GameError, "marrow"):
            E.replay(base + [ev("0008", 4, "eat", thing="marmot", carcass="m", portion=0.8, kg=0.75)], D)


class Repeats(unittest.TestCase):
    def test_lizard_wears_out(self):
        w = E.replay([HATCH], D)
        h = w.him
        c = D.creature("lizard")
        eats = [w._exp(h, c, "eat", 1, 1, n)[0] for n in range(8)]
        kills = [w._exp(h, c, "kill", 1, 1, n)[0] for n in range(5)]
        self.assertEqual(eats, [1, 1, 1, 0, 0, 0, 0, 0])
        self.assertEqual(kills, [1, 0, 0, 0, 0])

    def test_grinding_1000_lizards(self):
        evs, day, room = [HATCH], 1, 0.0
        for i in range(1000):
            if room < 0.1 - 1e-9:
                day += 1
                room = 0.75
            evs += [ev("0002", day, "kill", thing="lizard"),
                    ev("0002", day, "eat", thing="lizard", carcass=f"l{i}", portion=1, kg=0.1)]
            room -= 0.1
        w = E.replay(evs, D)
        self.assertEqual(day, 144)
        self.assertEqual(w.him.exp, 4)                    # one goat portion is 150
        self.assertEqual(f"{E.mean(w.him.stats):.2f}", "1.41")
        self.assertEqual(w.him.stage, 0)


class Humans(unittest.TestCase):
    LEVELS = {0: (10, 100, 0, None), 1: (12, 400, 100, (3, 5)), 3: (16, 1600, 1400, (5, 15)), 5: (20, 3600, 5500, (7, 25)),
              10: (30, 12100, 38500, (12, 50)), 14: (38, 22500, 101500, (16, 70)), 20: (50, 44100, 287000, (22, 100)),
              30: (70, 96100, 945500, (32, 150)), 50: (110, 260100, 4292500, (52, 250)), 80: (170, 656100, 17388000, (82, 400))}

    def test_level_table(self):
        for L, (m, nxt, total, storage) in self.LEVELS.items():
            self.assertAlmostEqual(E.mean(D.human_stats(L, "hunter" if L else None)), m)
            self.assertEqual(D.to_next(L), nxt)
            self.assertEqual(sum(D.to_next(k) for k in range(L)), total)
            self.assertEqual(D.storage_limits(L), storage or (0, 0.0))

    def _world(self, people):
        d = copy.copy(D)
        d.people = people
        return d

    def test_table_24(self):
        """First time, alone, each at the level's mean (10 + 2L)."""
        want = {0: (1000, 480, 5000), 5: (500, 240, 5000), 10: (333, 160, 4000), 20: (200, 96, 2400)}
        for L, row in want.items():
            d = self._world({"p": {"level": L, "class": "hunter", "exp": 0,
                                   "skills": {k: 1 for k, lv in (("tracking", 1), ("spear", 1), ("lunge", 3), ("snare", 5)) if L >= lv}}})
            w = E.World(d)
            p = w.actors["p"]
            x = lambda t, act, por=1.0: w._exp(p, D.creature(t), act, por, 1.0, 0)[0]  # noqa: E731
            self.assertEqual((x("mountain goat", "kill") + x("mountain goat", "eat"), x("human/bandit/5", "kill"),
                              x("beast-line dragon", "kill")), row, L)

    def test_level_up_carries_over(self):
        d = self._world({"p": {"level": 0, "class": "hunter", "exp": 0}})
        w = E.replay([HATCH, ev("0002", 1, "kill", who="p", thing="mountain goat")], d)
        r = w.records[-1]
        self.assertEqual(r["exp"], 400)                         # 400 x 0.4 x 2.5
        self.assertEqual([n["text"] for n in r["notices"]], ["【EXP +4.00】", "【Level 1】", "【Tracking Lv. 1】", "【Spear Lv. 1】"])
        self.assertEqual(E.sheet_lines(w, "p")["EXP"], "3.00 of 4.00")
        self.assertEqual(E.sheet_lines(w, "p")["Class"], "Hunter")

    def test_heart_eater(self):
        d = self._world({"heart-eater": {"name": "Bren", "level": 14, "class": "hunter", "exp": 21900,
                                         "skills": {"tracking": 5, "spear": 5, "lunge": 5, "snare": 4}}})
        w = E.replay([HATCH], d)
        self.assertEqual(E.sheet_lines(w, "heart-eater")["EXP"], "219.00 of 225.00")
        rec = w.apply(ev("0060", 90, "eat", who="heart-eater", thing="foster mother", carcass="her", portion=0.35, kg=4.5), 1)
        self.assertEqual(rec["exp"], 674)
        self.assertEqual([n["text"] for n in rec["notices"]], ["【EXP +6.74】", "【Level 15】"])
        L = E.sheet_lines(w, "heart-eater")
        self.assertEqual((L["Level"], L["EXP"], L["Storage"]), ("15", "0.74 of 256.00", "0 of 17"))

    def test_sting_sheets(self):
        rows = {("porter", 3): ["17.50", "16.00", "13.75", "19.00", "13.75"],
                ("hunter", 9): ["28.00", "25.75", "30.25", "25.75", "30.25"],
                ("hunter", 14): ["38.00", "34.50", "41.50", "34.50", "41.50"],
                ("warrior", 17): ["52.50", "52.50", "39.75", "44.00", "31.25"],
                ("hunter", 22): ["54.00", "48.50", "59.50", "48.50", "59.50"]}
        for (cls, L), want in rows.items():
            self.assertEqual([E.fmt_stat(v) for v in D.human_stats(L, cls).values()], want)
            self.assertEqual(D.storage_limits(L)[0], 2 + L)

    def test_level_zero_and_legality(self):
        d = self._world({"kid": {"level": 0}})
        w = E.World(d)
        L = E.sheet_lines(w, "kid")
        self.assertEqual((L["Class"], L["Level"], L["EXP"], L["Storage"]), ("--", "0", "0.00 of 1.00", "--"))
        for bad in ({"level": 3, "class": "hunter", "skills": {"spear": 0}},
                    {"level": 3, "class": "hunter", "exp": 1600, "skills": {"spear": 1, "tracking": 1, "lunge": 1}},
                    {"level": 1, "class": "hunter", "skills": {"spear": 1, "tracking": 1, "running_thrust": 1}},
                    {"level": 2}):
            with self.assertRaises(E.GameError):
                E.World(self._world({"x": bad}))

    def test_class_grants_on_level_up(self):
        d = self._world({"p": {"level": 2, "class": "hunter", "exp": 0, "skills": {"tracking": 1, "spear": 1}}})
        w = E.World(d)
        w.apply(HATCH, 0)
        w.apply(ev("0002", 1, "kill", who="p", thing="beast-line dragon", party_share=0.5), 1)  # 1,500 x ... crosses L3
        r = w.records[-1]
        texts = [n["text"] for n in r["notices"]]
        self.assertIn("【Level 3】", texts)
        self.assertIn("【Lunge Lv. 1】", texts)
        self.assertEqual(w.actors["p"].order[-1], "lunge")


class Stages(unittest.TestCase):
    def test_table(self):
        self.assertEqual([s["at"] for s in D.stages[:7]], [0, 320, 720, 1300, 2050, 6000, 15000])
        self.assertEqual([s["per_point"] for s in D.stages[:7]], [0.040, 0.020, 0.012, 0.008, 0.006, 0.0045, 0.003375])
        self.assertEqual([s["molt_days"] for s in D.stages[1:5]], [1, 2, 3, 4])
        self.assertEqual([s["mass"] for s in D.stages[:5]], [2.5, 5, 9, 22, 45])
        means = [sum(s["mult"].values()) / 5 for s in D.stages[1:5]]
        self.assertTrue(1.40 <= means[0] <= 1.60)                    # the first molt: +40-60%, felt (author, 2026-12-21)
        for s, m in zip(D.stages[1:5], means):
            self.assertTrue(all(v > 1 for v in s["mult"].values()) and m >= 1.20, s["n"])   # later molts: big jumps too
        for s in D.stages[5:]:
            self.assertEqual(set(s["mult"].values()), {1.2})

    def test_traits_replace_per_line(self):
        t = {x["line"]: x["value"] for x in dragon(D.rules["him"]["hatchling"], 4).traits(D)}
        self.assertEqual(t, {"bite": 1.6, "grip": 1.4, "armour": 1.25, "fall": 0.5, "sprint": 1.1})
        t1 = {x["line"]: x["value"] for x in dragon(D.rules["him"]["hatchling"], 1).traits(D)}
        self.assertEqual(t1, {"bite": 1.3, "grip": 1.2})

    def test_open_ended_stages(self):
        """system-math 3.3: past the hand-listed stages, every stage comes from the "beyond" rule. No last stage."""
        last = D.stages[-1]
        self.assertIs(D.stage(last["n"]), last)                                   # listed stages are untouched
        s13 = D.stage(last["n"] + 1)
        self.assertTrue(s13["generated"])
        self.assertEqual(s13["at"], 4_400_000)                                     # 2,000,000 x 2.2
        self.assertAlmostEqual(s13["per_point"], last["per_point"] * 0.75)
        self.assertEqual(set(s13["mult"].values()), {1.2})
        self.assertEqual({t["line"]: t["value"] for t in s13["traits"]}, {"bite": 5.2})
        self.assertEqual(D.stage(14)["at"], 9_700_000)                             # 9,680,000 to 2 significant figures
        prev = D.stage(1)
        for n in range(2, 101):                                                     # far past chapter 1,000
            st = D.stage(n)
            self.assertEqual(st["n"], n)
            self.assertGreater(st["at"], prev["at"] * 2 if n > 12 else prev["at"])  # thresholds keep growing
            self.assertGreater(st["per_point"], 0)
            self.assertLess(st["per_point"], prev["per_point"])
            self.assertGreaterEqual(sum(st["mult"].values()) / 5, 1.17)              # every molt is still a big jump
            self.assertGreaterEqual(st["molt_days"], prev["molt_days"])
            if n > 5:
                # the stat points a whole stage's worth of EXP buys keep growing: gains never shrink
                self.assertGreater((D.stage(n + 1)["at"] - st["at"]) * st["per_point"],
                                   (st["at"] - prev["at"]) * prev["per_point"])
            prev = st
        self.assertLess(D.stage(100)["molt_days"], 60)                              # a molt stays a chapter-sized event
        self.assertEqual(D.stage(40), E.Data().stage(40))                           # deterministic
        self.assertEqual(E.validate_data(D), [])

    def test_crossing_past_listed_stages(self):
        """A huge meal past the last listed stage queues generated molts like any others, and proximity never ends."""
        w = E.replay([HATCH], D)
        h = w.him
        h.exp = D.stage(15)["at"]
        rec = {"derived": []}
        w._cross(h, rec)
        self.assertEqual((h.stage, h.queue), (1, list(range(2, 16))))
        h.stage, h.queue, h.molt_until, h.exp = 30, [], None, D.stage(30)["at"]
        p = E.proximity(w)
        self.assertEqual((p["next"], p["at"]), (31, D.stage(31)["at"]))
        self.assertEqual({t["line"]: t["value"] for t in h.traits(D)}["bite"], D.stage(30)["traits"][0]["value"])
        # the display keeps up with any size: two decimals with commas
        h.stats = {s: 123456.789 for s in S}
        self.assertEqual(sheet(w), ["123,456.79"] * 5)

    def test_feels_big_at_chapter_1000(self):
        """A late molt multiplies numbers in the tens of thousands: on the page it's thousands of points at once."""
        stats = dict(D.rules["him"]["hatchling"])
        for n in range(1, 31):
            for s, m in D.stage(n)["mult"].items():
                stats[s] *= m
        before = {s: E.fmt_stat(v) for s, v in stats.items()}
        after = {s: E.fmt_stat(v * D.stage(31)["mult"][s]) for s, v in stats.items()}
        jump = float(after["Strength"].replace(",", "")) - float(before["Strength"].replace(",", ""))
        self.assertGreater(jump, 20)                                               # from molts alone, before any EXP gain
        self.assertGreater(jump, 0.19 * float(before["Strength"].replace(",", "")))

    def test_queued_molts(self):
        """One huge event crosses four thresholds: molt 1 starts, 2-4 queue, each starts when the one before ends."""
        evs = [HATCH, ev("0002", 1, "kill", thing="beast-line dragon")]
        w = E.replay(evs, D)
        self.assertEqual(w.him.exp, 5000)
        self.assertEqual((w.him.stage, w.him.queue, w.him.molt_until), (1, [2, 3, 4], 2))
        days = {2: (2, 4), 4: (3, 7), 7: (4, 11)}
        for day, (stage, until) in days.items():
            w.apply(ev("0002", day, "expect", what="molting", value=True), 9)
            self.assertEqual((w.him.stage, w.him.molt_until), (stage, until), day)
            self.assertEqual(sheet(w), ["--"] * 5)
        w.apply(ev("0002", 11, "expect", what="molting", value=False), 9)
        self.assertEqual(w.him.stage, 4)
        prod = {s: D.rules["him"]["hatchling"][s] for s in S}
        for s in S:
            prod[s] += 5000 * 0.040 * 0.2                      # the whole event at stage 0's rate
            for n in (1, 2, 3, 4):
                prod[s] *= D.stage(n)["mult"][s]
            self.assertAlmostEqual(w.him.stats[s], prod[s], 9)

    def test_proximity(self):
        p = E.proximity(world_after("0009"))
        self.assertEqual((p["next"], p["at"], p["band"]), (1, 320, "close"))
        self.assertEqual(round(p["frac"] * 100), 92)
        self.assertEqual(E.proximity(world_after("0004"))["band"], "nothing yet")


class Skills(unittest.TestCase):
    def test_rank_curve(self):
        self.assertEqual(D.thresholds, [5 * (r * r - r + 2) for r in range(1, 11)])
        self.assertEqual(D.thresholds, [10, 20, 40, 70, 110, 160, 220, 290, 370, 460])
        self.assertEqual([D.rank_for(p) for p in (0, 9.99, 10, 19, 20, 459, 460, 9999)], [0, 0, 1, 1, 2, 9, 10, 10])

    def test_sample_notices(self):
        w = E.replay(FIX, D)
        got = [(r["event"]["chapter"], n["text"]) for r in w.records for n in r["notices"] if "EXP" not in n["text"]]
        self.assertEqual(got, [("0003", "【Climbing Lv. 1】"), ("0006", "【Climbing Lv. 2】"), ("0010", "【Bite Lv. 1】"), ("0010", "【Clinging Bite Lv. 1】")])
        kill = w.records[first_index("0010", "kill", "hawk")]
        self.assertEqual([n["text"] for n in kill["notices"]], ["【EXP +0.45】", "【Bite Lv. 1】", "【Clinging Bite Lv. 1】"])
        self.assertEqual({k: round(v, 2) for k, v in w.him.practice.items()},
                         {"climbing": 36.25, "bite": 10.0, "tail_strike": 1.0, "hold_fast": 10.0})
        self.assertEqual(E.render_sheet(w).split("\n\n")[-1], "Skills:\nClimbing Lv. 2\nBite Lv. 1\nClinging Bite Lv. 1\n" + "━" * 14)

    def test_first_sheet_has_climbing(self):
        self.assertEqual(E.sheet_lines(world_after("0003"))["_skills"], [("Climbing", "1")])

    def test_blank_name(self):
        evs = [HATCH] + [ev("0002", d, "use_skill", skill="tail_strike", strain="limit", count=3) for d in (1, 2)]
        w = E.replay(evs, D)
        self.assertEqual([n["text"] for n in w.records[-1]["notices"]], ["【??? Lv. 1】"])
        self.assertTrue(E.render_sheet(w).endswith("\n\nSkills:\n??? Lv. 1\n" + "━" * 14))

    def test_uses_per_day_fail_and_easy(self):
        w = E.replay([HATCH, ev("0002", 1, "use_skill", skill="climbing", strain="hard", count=5)], D)
        self.assertEqual(w.him.practice["climbing"], 3)
        self.assertTrue(w.records[-1]["warnings"])
        w = E.replay([HATCH, ev("0002", 1, "use_skill", skill="climbing", strain="limit", result="fail", count=2)], D)
        self.assertEqual(w.him.practice["climbing"], 3)
        w = E.replay([HATCH, ev("0002", 1, "use_skill", skill="climbing", strain="easy", count=3)], D)
        self.assertEqual(w.him.practice.get("climbing", 0), 0)

    def test_kill_credit_one_rank_and_uses(self):
        # a big kill gives credit 0.25 x EXP, but at most one rank
        evs = [HATCH, ev("0002", 1, "kill", thing="mountain goat", with_=None)]
        evs[-1].pop("with_")
        evs[-1].update({"with": ["bite"], "strain": "limit"})
        w = E.replay(evs, D)
        self.assertEqual(w.records[-1]["exp"], 400)
        self.assertEqual((w.him.rank(D, "bite"), w.him.practice["bite"]), (1, 10.0))
        # no uses left that day: no credit
        evs = [HATCH, ev("0002", 1, "use_skill", skill="bite", strain="hard", count=3),
               ev("0002", 1, "kill", thing="lizard", **{"with": ["bite"], "strain": "limit"})]
        w = E.replay(evs, D)
        self.assertEqual(w.him.practice["bite"], 3)

    def test_combo_rules(self):
        base = [HATCH, ev("0002", 1, "use_skill", skill="climbing", strain="limit", count=3),
                ev("0002", 2, "use_skill", skill="climbing", strain="limit", count=1)]          # climbing 12: rank 1
        # bite still rank 0: naming both forms nothing
        w = E.replay(base + [ev("0002", 2, "use_skill", skill=["bite", "climbing"], strain="limit", count=2)], D)
        self.assertEqual((w.him.rank(D, "bite"), w.him.practice.get("hold_fast", 0)), (0, 0))
        # the event that notices bite can form the combo in the same event, once both are rank 1
        w = E.replay(base + [ev("0002", 2, "use_skill", skill="bite", strain="limit", count=2),
                             ev("0002", 3, "use_skill", skill=["bite", "climbing"], strain="limit", count=3),
                             ev("0002", 4, "use_skill", skill=["bite", "climbing"], strain="limit", count=1)], D)
        self.assertEqual(w.him.rank(D, "bite"), 1)
        self.assertEqual(w.records[-2]["notices"][0]["text"], "【Bite Lv. 1】")          # bite noticed in the day-3 event...
        self.assertEqual(w.records[-1]["notices"][0]["text"], "【Clinging Bite Lv. 1】")
        self.assertEqual(w.him.practice["hold_fast"], 12)                             # ...which already gave the combo 9
        self.assertIn("【Bite Lv. 1】", [n["text"] for r in w.records for n in r["notices"]])
        # combo rank never above the lower skill's rank + 1
        a = E.Actor("t", "dragon")
        a.stats = dict(D.rules["him"]["hatchling"])
        w2 = E.World(D)
        w2.day = 1
        a.practice = {"bite": 10.0, "climbing": 460.0, "hold_fast": 19.0}
        rec = {"notices": [], "warnings": [], "derived": []}
        w2._add_practice(a, "hold_fast", 100, rec, limit_rank=2)
        self.assertEqual(a.rank(D, "hold_fast"), 2)
        # a combo key isn't a skill to name
        with self.assertRaisesRegex(E.GameError, "not a skill"):
            E.replay([HATCH, ev("0002", 1, "use_skill", skill="hold_fast", strain="hard")], D)
        # max three named skills
        with self.assertRaises(E.GameError):
            E.replay([HATCH, ev("0002", 1, "use_skill", skill=["bite", "climbing", "tail_strike", "swimming"], strain="hard")], D)


class Multipliers(unittest.TestCase):
    def test_A_bite_after_molt(self):
        h = world_after("0011").him
        atk = h.attack(D)
        v, f = E.resolve(D, "power", E.base_for(D, "power", h.stats, atk), ranks=h.ranks(D), named=["bite", "climbing"],
                         attack=atk, traits=h.traits(D), states=h.states())
        self.assertEqual(f"{v:.4f}", "10.7173")
        self.assertEqual((round(f["K"], 2), f["C"], f["B"]), (1.10, 1.0, 1.3))   # Clinging Bite never adds to Power

    def test_A2_hold_braced(self):
        h = world_after("0011").him
        v, f = E.resolve(D, "hold", h.stats["Strength"], ranks=h.ranks(D), named=["bite", "climbing"], conditions=["braced"],
                         traits=h.traits(D))
        self.assertEqual(f"{v:.4f}", "12.4111")
        self.assertEqual((round(f["K"], 2), round(f["C"], 2), f["B"], f["combo"]), (1.2, 1.15, 1.2, "hold_fast"))
        v2, f2 = E.resolve(D, "hold", h.stats["Strength"], ranks=h.ranks(D), named=["bite", "climbing"], traits=h.traits(D))
        self.assertEqual((f2["K"], f2["C"], f2["B"]), (1.0, 1.0, 1.0))           # not braced: none of it applies

    def test_B_hunter_spear(self):
        f = E.fighter_human(D, 14, "hunter", ranks={"spear": 4, "lunge": 3, "running_thrust": 2}, named=["spear", "lunge"],
                            conditions=["closing"], situations=["downhill"], items=["hunting spear", "barbed head"])
        self.assertEqual(f"{f.value('power'):.4f}", "213.8822")
        fa = f.factors("power")
        self.assertEqual((round(fa["K"], 2), round(fa["C"], 2), fa["B"], round(fa["I"], 2), round(fa["E"], 2)), (1.64, 1.3, 1.0, 1.2, 1.1))

    def test_C_caps(self):
        d = copy.deepcopy(D)
        d.skills["t1"] = {"name": "T1", "tags": ["strike"], "rolls": [{"roll": "power", "per_rank": 0.1}]}
        d.skills["t2"] = {"name": "T2", "tags": ["strike"], "rolls": [{"roll": "power", "per_rank": 0.1}]}
        d.skills["t3"] = {"name": "T3", "tags": ["strike"], "rolls": [{"roll": "power", "per_rank": 0.06}]}
        v, f = E.resolve(d, "power", 10, ranks={"t1": 10, "t2": 10, "t3": 10}, named=["t1", "t2", "t3"],
                         situation=[{"power": 0.5}, {"power": 0.4}])
        self.assertEqual((f"{v:.4f}", f["K"], f["E"]), ("7.5000", 3.0, 0.25))
        v, f = E.resolve(d, "power", 10, situation=[{"power": 3.0}])
        self.assertEqual(f["E"], 2.0)

    def test_D_exhausted(self):
        d = copy.deepcopy(D)
        d.skills["t1"] = {"name": "T1", "tags": ["strike"], "rolls": [{"roll": "power", "per_rank": 0.1}]}
        v, _ = E.resolve(d, "power", 10, ranks={"t1": 3}, named=["t1"], states=["exhausted"])
        self.assertEqual(f"{v:.4f}", "6.5000")

    def test_one_combo_per_action_and_caps_I_C(self):
        d = copy.deepcopy(D)
        d.combos["second"] = {"name": "Second", "skills": ["bite", "climbing"], "rolls": [{"roll": "hold", "per_rank": 0.5, "when": ["braced"]}]}
        _, f = E.resolve(d, "hold", 10, ranks={"bite": 3, "climbing": 3, "hold_fast": 2, "second": 3}, named=["bite", "climbing"],
                         conditions=["braced"])
        self.assertEqual((f["combo"], f["C"]), ("second", 2.0))                   # highest rank wins, C capped at 2
        _, f = E.resolve(d, "hold", 10, ranks={"bite": 3, "climbing": 3, "hold_fast": 3, "second": 3}, named=["bite", "climbing"],
                         conditions=["braced"])
        self.assertEqual(f["combo"], "hold_fast")                                  # tie: combos.json order
        d.items["big"] = {"name": "big", "kg": 1, "tags": [], "bonus": [{"roll": "power", "value": 5}]}
        _, f = E.resolve(d, "power", 10, items=["big"])
        self.assertEqual(f["I"], 2.5)

    def test_passive_always_applies(self):
        v, f = E.resolve(D, "hp", 100, ranks={"endure": 2})
        self.assertAlmostEqual(v, 110)

    def test_B_uncapped(self):
        a = dragon(D.rules["him"]["hatchling"], 12)
        _, f = E.resolve(D, "power", 1, attack=D.rules["him"]["attacks"][0], traits=a.traits(D))
        self.assertAlmostEqual(f["B"], 4.8)

    def test_stage2_armour_against_natural(self):
        a = dragon(D.rules["him"]["hatchling"], 2)
        _, f = E.resolve(D, "armour", 1, traits=a.traits(D), against=["natural", "talon"])
        _, g = E.resolve(D, "armour", 1, traits=a.traits(D), against=["point"])
        self.assertEqual((f["B"], g["B"]), (1.25, 1.0))


class Hardness(unittest.TestCase):
    """4.7: power (full chain) >= hardness."""

    def bite(self, w_or_actor, named=("bite",)):
        h = w_or_actor.him if isinstance(w_or_actor, E.World) else w_or_actor
        atk = h.attack(D)
        v, _ = E.resolve(D, "power", E.base_for(D, "power", h.stats, atk), ranks=h.ranks(D), named=list(named),
                         attack=atk, traits=h.traits(D), states=h.states())
        return v

    def test_table(self):
        hard = lambda c, m: D.creature(c)["materials"][m]["hardness"]  # noqa: E731
        self.assertEqual(f"{self.bite(world_after('0002')):.2f}", "0.50")
        self.assertLess(self.bite(world_after("0002")), hard("hawk egg", "shell"))
        self.assertLess(self.bite(world_after("0003")), hard("mountain goat", "hide"))
        w = world_after("0005")
        self.assertEqual(f"{self.bite(w):.2f}", "2.90")
        self.assertGreaterEqual(self.bite(w), hard("marmot", "skin"))
        w = world_after("0008")
        self.assertEqual(f"{self.bite(w):.2f}", "3.08")
        self.assertLess(self.bite(w), hard("mountain goat", "hide"))
        w = world_upto(first_index("0010", "kill", "hawk"))
        self.assertEqual(f"{w.him.stats['Strength']:.2f}", "5.08")
        self.assertGreaterEqual(self.bite(w), hard("hawk egg", "shell"))
        self.assertGreaterEqual(self.bite(w), hard("hawk", "throat"))
        self.assertGreaterEqual(self.bite(w), hard("hawk", "feathers"))   # this older sample's bigger lump (the plan's: PlannedBatch)
        w = world_after("0011")
        self.assertEqual(f"{self.bite(w):.2f}", "10.72")
        self.assertGreaterEqual(self.bite(w), hard("mountain goat", "hide"))
        w = world_after("0010")                                  # still molting: x0.7
        self.assertTrue(w.him.molting())
        self.assertEqual(f"{self.bite(w):.2f}", "7.50")
        self.assertLess(self.bite(w), hard("mountain goat", "hide"))

    def test_later_stages(self):
        bone = D.creature("mountain goat")["materials"]["leg bone"]["hardness"]
        rows = [(18.3, 3, 3, "30.93", False), (18.3, 3, 6, "38.06", False), (18.3, 3, 10, "47.58", True),
                (25.7, 4, 2, "49.34", True), (25.7, 4, 3, "53.46", True)]
        for strn, stage, r, want, through in rows:
            a = dragon({**D.rules["him"]["hatchling"], "Strength": strn}, stage, {"bite": r})
            v = self.bite(a)
            self.assertEqual((f"{v:.2f}", v >= bone), (want, through), (stage, r))
        cling = D.rules["tasks"]["cling to her back for days"]
        for strn, stage, r, want, through in [(18.3, 3, 3, "28.55", False), (18.3, 3, 5, "32.94", False), (25.7, 4, 3, "46.77", True)]:
            a = dragon({**D.rules["him"]["hatchling"], "Strength": strn}, stage, {"climbing": r})
            v, _ = E.resolve(D, "grip", strn, ranks=a.ranks(D), named=["climbing"], conditions=cling["conditions"], traits=a.traits(D))
            self.assertEqual((f"{v:.2f}", v >= cling["hardness"]), (want, through))


class Combat(unittest.TestCase):
    """Engine calibration on the older sample, 10,000 runs, seed 1 (the plan's fight rows are in PlannedBatch)."""

    def run_case(self, w, b, cond=(), sit=()):
        a = E.fighter_him(w, conditions=list(cond))
        bb = E.fighter_creature(D, b, situations=list(sit))
        x = E.expected(a, bb)
        r = E.simulate(a, bb)
        return f"{x['a_deals']:.3f}", f"{x['a_takes']:.3f}", f"{r['win'] * 100:.1f}", f"{r['loss'] * 100:.1f}", f"{r['flee'] * 100:.1f}"

    def test_calibration(self):
        pre = world_upto(first_index("0010", "kill", "hawk"))
        cases = [
            (world_upto(first_index("0003", "eat")), "hawk", (), (), ("0.010", "3.299", "0.0", "100.0", "0.0")),
            (pre, "hawk", (), (), ("0.567", "2.030", "0.0", "100.0", "0.0")),
            (pre, "hawk", (), ("wings_jammed",), ("1.077", "1.043", "94.0", "6.0", "0.0")),
            (pre, "hawk", ("braced",), ("wings_jammed",), ("1.077", "1.043", "95.2", "4.8", "0.0")),
            (world_after("0011"), "hawk", (), (), ("2.614", "1.381", "100.0", "0.0", "0.0")),
            (world_after("0008"), "marmot", (), (), ("0.960", "0.182", "40.5", "0.0", "59.5")),
            (world_after("0005"), "mountain goat", (), (), ("0.028", "44.689", "0.0", "100.0", "0.0")),
        ]
        for w, b, cond, sit, want in cases:
            self.assertEqual(self.run_case(w, b, cond, sit), want, (b, cond, sit))

    def test_her_vs_goat(self):
        a, b = E.fighter_creature(D, "foster mother"), E.fighter_creature(D, "mountain goat")
        x, r = E.expected(a, b), E.simulate(a, b)
        self.assertEqual((f"{x['a_deals']:.1f}", f"{x['a_takes']:.1f}", f"{r['win'] * 100:.1f}", f"{r['flee'] * 100:.1f}"),
                         ("114.4", "5.0", "89.9", "10.1"))

    def test_weak_point_and_determinism(self):
        self.assertEqual(E.weak_factor(D.creature("hawk")), 0.75)
        self.assertEqual(E.weak_factor(D.creature("marmot")), 1.0)
        a = E.fighter_him(world_after("0011"))
        b = E.fighter_creature(D, "hawk")
        r1, r2 = E.simulate(a, b, n=500, seed=7), E.simulate(a, b, n=500, seed=7)
        self.assertEqual(r1, r2)
        self.assertNotEqual(E.simulate(a, b, n=500, seed=8), r1)

    def test_molting_is_soft(self):
        a = E.fighter_him(world_after("0010"))
        self.assertEqual(a.states, ["molting"])
        self.assertAlmostEqual(a.value("armour"), world_after("0010").him.stats["Toughness"] * 0.7)


class Items(unittest.TestCase):
    def test_carry_limits(self):
        for ch, carry, drag in (("0003", "0.50", "1.50"), ("0004", "2.90", "8.70")):
            w = world_after(ch)
            c, d = w.carry_limits(w.him)
            self.assertEqual((f"{c:.2f}", f"{d:.2f}"), (carry, drag))

    def test_marmot_dragged_not_carried(self):
        w = world_after("0007")
        rec = w.records[first_index("0007", "gain_item")]
        self.assertTrue(any("carry limit" in x for x in rec["warnings"]))
        self.assertEqual(w.items[0]["where"], "carried:jaws")

    def test_rejections(self):
        base = [HATCH]
        for bad, msg in (
            (ev("0002", 1, "gain_item", item="hunting spear", where="carried:back"), "back"),
            (ev("0002", 1, "gain_item", item="pendant", where="storage"), "Storage is blank"),
            (ev("0002", 1, "gain_item", item="marmot carcass", where="carried:jaws", qty=2), "drag limit"),
            (ev("0002", 1, "lose_item", item="pendant"), "doesn't have"),
            (ev("0002", 1, "gain_item", item="sword", where="carried:jaws"), "unknown item"),
        ):
            with self.assertRaisesRegex(E.GameError, msg):
                E.replay(base + [bad], D)

    def test_pendant_owner_and_moves(self):
        w = E.replay([HATCH, ev("0002", 1, "gain_item", item="pendant", where="carried:jaws", owner="foster mother"),
                      ev("0002", 1, "move_item", item="pendant", **{"from": "carried:jaws", "to": "stash:cave"}),
                      ev("0002", 1, "expect", what="item", item="pendant", where="stash:cave", value=1)], D)
        self.assertEqual((w.items[0]["owner"], w.items[0]["where"]), ("foster mother", "stash:cave"))

    def test_human_storage(self):
        d = copy.copy(D)
        d.people = {"p": {"level": 1, "class": "hunter", "skills": {"tracking": 1, "spear": 1}, "storage": ["pendant", "barbed head"]}}
        w = E.World(d)
        self.assertEqual(E.sheet_lines(w, "p")["Storage"], "2 of 3")
        w.apply(HATCH, 0)
        w.apply(ev("0002", 1, "gain_item", who="p", item="hunting spear", where="storage"), 1)
        self.assertEqual(E.sheet_lines(w, "p")["Storage"], "3 of 3")
        with self.assertRaisesRegex(E.GameError, "storage full"):
            w.apply(ev("0002", 1, "gain_item", who="p", item="fist", where="storage"), 2)


class Validation(unittest.TestCase):
    def test_rejects(self):
        cases = [
            ([HATCH, ev("0002", 1, "eat", thing="hawk egg", carcass="e", portion=1, kg=0.06, spice=1)], "unknown keys"),
            ([HATCH, ev("0003", 1, "use_skill", skill="climbing"), ev("0002", 1, "use_skill", skill="climbing")], "chapter order"),
            ([HATCH, ev("0002", 3, "use_skill", skill="climbing"), ev("0002", 2, "use_skill", skill="climbing")], "day order"),
            ([HATCH, {"chapter": "0002", "event": "use_skill", "skill": "climbing"}], "day"),
            ([ev("0001", 1, "use_skill", skill="climbing")], "before hatch"),
            ([HATCH, ev("0002", 1, "kill", thing="hawk egg")], "only be eaten"),
            ([HATCH, ev("0002", 1, "eat", thing="hawk egg", carcass="e", portion=1, kg=0.06),
              ev("0002", 1, "eat", thing="hawk egg", carcass="e", portion=0.5, kg=0.03)], "past 1"),
            ([HATCH, ev("0002", 1, "eat", thing="hawk egg", portion=1, kg=0.06)], "carcass"),
            ([HATCH, ev("0002", 1, "eat", thing="dodo", carcass="d", portion=1, kg=0.06)], "unknown creature"),
            ([HATCH, ev("0002", 1, "eat", thing="hawk egg", carcass="e", portion=1, kg=0.06),
              ev("0002", 1, "eat", thing="lizard", carcass="e", portion=1, kg=0.1)], "is a hawk egg"),
            ([HATCH, ev("0002", 1, "expect", what="exp", value=5)], "expect"),
            ([HATCH, ev("0002", 1, "jump")], "unknown event"),
            ([HATCH, ev("0002", 1, "kill", thing="hawk", **{"with": ["bite"]})], "strain"),
        ]
        for evs, msg in cases:
            with self.assertRaisesRegex(E.GameError, msg):
                E.replay(evs, D)

    def test_data_clean(self):
        self.assertEqual(E.validate_data(D), [])

    def test_bad_data_caught(self):
        d = copy.deepcopy(D)
        d.creatures["hawk"]["feeds"]["Speed"] = 0.9
        d.combos["bad"] = {"name": "Bad", "skills": ["tracking", "swimming"], "rolls": []}
        d.classes["hunter"]["weights"]["Strength"] = 0.5
        bad = " ".join(E.validate_data(d))
        self.assertIn("feeds", bad)
        self.assertIn("don't link", bad)
        self.assertIn("weights", bad)

    def test_real_log_is_valid(self):
        """The live state/arc-NN.json log replays without errors. No value asserts: it is reset and
        rewritten as chapters are written (the planned values are tested against fixtures/)."""
        import cli
        evs = cli.load_events()
        self.assertEqual(E.validate_data(D), [])
        if evs:
            E.replay(evs, D)

    def test_determinism(self):
        a = E.render_sheet(E.replay(FIX, D))
        b = E.render_sheet(E.replay(json.loads(json.dumps(FIX)), E.Data()))
        self.assertEqual(a, b)


class PlannedBatch(unittest.TestCase):
    """The planned events of outlines 0004-0010 (fixtures/planned-ch01-11.json): system-math 2.1, 4.1, 5.3 and 8.
    If an outline's numbers change, change the fixture and this class in the same commit."""

    def after(self, ch):
        return world_after(ch, events=PLAN)

    def upto(self, n):
        """The state just after event n (the CLI's --at n)."""
        return E.replay(PLAN, D, upto=n + 1)

    def idx(self, chapter, event, thing=None, note=None):
        for i, e in enumerate(PLAN):
            if e["chapter"] == chapter and e["event"] == event and (thing is None or e.get("thing") == thing) \
                    and (note is None or note in e.get("note", "")):
                return i
        raise KeyError((chapter, event, thing, note))

    def test_exp_events(self):
        w = E.replay(PLAN, D)
        got = [(r["event"]["chapter"], r["event"]["event"], r["event"]["thing"], r["exp"]) for r in w.records if r["exp"] is not None]
        self.assertEqual(got, [("0003", "eat", "hawk egg", 7), ("0004", "eat", "mountain goat", 150),
                               ("0005", "kill", "beetle", 0), ("0005", "eat", "beetle", 1), ("0008", "eat", "marmot", 11),
                               ("0009", "eat", "mountain goat", 80), ("0010", "eat", "hawk egg", 3),
                               ("0010", "kill", "hawk", 49), ("0010", "eat", "hawk", 59)])
        for ch, total in (("0004", 157), ("0005", 158), ("0008", 169), ("0009", 249), ("0010", 360)):
            self.assertEqual(self.after(ch).him.exp, total, ch)

    def test_notices_by_chapter(self):
        w = E.replay(PLAN, D)
        by = {}
        for r in w.records:
            for n in r["notices"]:
                by.setdefault(r["event"]["chapter"], []).append(n["text"])
        self.assertEqual(by, {"0003": ["【Climbing Lv. 1】", "【EXP +0.07】"], "0004": ["【EXP +1.50】"], "0005": ["【EXP +0.01】"],
                              "0006": ["【Climbing Lv. 2】"], "0007": ["【Bite Lv. 1】"], "0008": ["【EXP +0.11】"], "0009": ["【EXP +0.80】"],
                              "0010": ["【EXP +0.03】", "【Bite Lv. 2】", "【Clinging Bite Lv. 1】", "【EXP +0.49】", "【EXP +0.59】"]})
        # the kill leaves Bite just short of rank 3 (39.75 of 40): no third skill line in the fight
        self.assertEqual(round(w.him.practice["bite"], 2), 39.75)
        # [Bite: 1] comes when the lump breaks off (day 4), not in the flight
        self.assertEqual(w.records[self.idx("0007", "use_skill", note="breaks off")]["notices"][0]["text"], "【Bite Lv. 1】")

    def test_sheets(self):
        self.assertEqual(sheet(self.after("0004")), ["2.90", "2.71", "1.50", "2.57", "3.50"])
        self.assertEqual(sheet(self.after("0005")), ["2.90", "2.73", "1.50", "2.59", "3.50"])
        self.assertEqual(sheet(self.after("0008")), ["3.08", "2.73", "1.50", "2.76", "3.59"])
        self.assertEqual(sheet(self.after("0009")), ["4.36", "3.69", "1.50", "3.72", "3.59"])
        w = self.after("0010")
        self.assertTrue(w.him.molting())
        self.assertEqual(sheet(w), ["--", "--", "--", "--", "--"])
        self.assertEqual(sheet(self.after("0011")), ["7.05", "5.42", "4.84", "5.50", "7.18"])
        self.assertEqual(E.render_sheet(self.after("0011")).split("\n\n")[-1], "Skills:\nClimbing Lv. 2\nBite Lv. 2\nClinging Bite Lv. 1\n" + "━" * 14)

    def test_climb_is_felt(self):
        """Author, 2026-12-21 ("I just don't feel the satisfying weak to strong"): a real meal is a visible jump,
        the beetle stays a joke, and the first molt is a big one (+40-60% on his stats, mean 5-6 after it)."""
        before, after = self.upto(self.idx("0004", "eat", "mountain goat") - 1).him, self.after("0004").him
        self.assertGreaterEqual(after.stats["Strength"] - before.stats["Strength"], 2.0)     # the goat: +2.40 Strength
        b5 = self.upto(self.idx("0005", "eat", "beetle") - 1).him
        self.assertLess(max(self.after("0005").him.stats[s] - b5.stats[s] for s in S), 0.05)   # the beetle: +0.02
        i = self.idx("0010", "eat", "hawk")
        w = self.upto(i)
        pre = {s: w.him.stats[s] / D.stage(1)["mult"][s] for s in S}                        # his stats just before the molt
        post = self.after("0011").him.stats
        self.assertTrue(1.40 <= E.mean(post) / E.mean(pre) <= 1.60, E.mean(post) / E.mean(pre))
        self.assertTrue(5.0 <= E.mean(post) <= 6.0, E.mean(post))

    def test_itching_after_0009(self):
        p = E.proximity(self.after("0009"))
        self.assertEqual((p["band"], round(p["frac"] * 100)), ("itching", 78))

    def test_through(self):
        hard = lambda c, m: D.creature(c)["materials"][m]["hardness"]  # noqa: E731
        bite = Hardness.bite
        w = self.upto(self.idx("0003", "eat", "hawk egg"))
        self.assertLess(bite(None, w), hard("hawk", "throat"))                   # 0003: not even the throat
        w = self.upto(self.idx("0010", "eat", "hawk egg"))
        self.assertEqual(f"{bite(None, w):.2f}", "4.79")
        self.assertGreaterEqual(bite(None, w), hard("hawk egg", "shell"))
        self.assertGreaterEqual(bite(None, w), hard("hawk", "throat"))
        self.assertLess(bite(None, w), hard("hawk", "feathers"))
        w = self.upto(self.idx("0010", "use_skill", note="first latch"))          # Bite 2
        self.assertEqual(f"{bite(None, w):.2f}", "5.23")
        self.assertGreaterEqual(bite(None, w), hard("hawk", "feathers"))
        w = self.after("0010")                                                    # inside the molt
        self.assertEqual(f"{bite(None, w):.2f}", "7.70")
        self.assertLess(bite(None, w), hard("mountain goat", "hide"))
        w = self.after("0011")
        self.assertEqual(f"{bite(None, w):.2f}", "10.99")
        self.assertGreaterEqual(bite(None, w), hard("mountain goat", "hide"))

    def test_hawk_fight(self):
        def win(w, cond=(), named=None, sit=("wings_jammed",)):
            a = E.fighter_him(w, named=named, conditions=list(cond))
            b = E.fighter_creature(D, "hawk", situations=list(sit))
            return f"{E.simulate(a, b)['win'] * 100:.1f}"
        w03 = self.upto(self.idx("0003", "eat", "hawk egg"))
        pre = self.upto(self.idx("0010", "eat", "hawk egg"))
        turn = self.upto(self.idx("0010", "use_skill", note="second latch"))
        self.assertEqual(win(w03), "0.0")                                         # 0003 body, crack
        self.assertEqual(win(pre, sit=()), "0.0")                                 # today's body, open lip
        self.assertEqual(win(pre), "40.4")                                        # today's body, crack
        self.assertEqual(win(pre, ("braced",), ["bite", "climbing"]), "45.1")     # his plan
        self.assertEqual(win(turn, ("braced",), ["bite", "climbing"]), "75.1")    # after the turn, as if fresh

    def test_calibration_table(self):
        """system-math 5.3, every row: (deals, takes, win, loss, flee) per exchange, 10,000 runs, seed 1."""
        def run(w, b, cond=(), sit=(), named=None):
            a = E.fighter_him(w, named=named, conditions=list(cond))
            bb = E.fighter_creature(D, b, situations=list(sit))
            x, r = E.expected(a, bb), E.simulate(a, bb)
            return (f"{x['a_deals']:.3f}", f"{x['a_takes']:.3f}", f"{r['win'] * 100:.1f}", f"{r['loss'] * 100:.1f}",
                    f"{r['flee'] * 100:.1f}")
        w03 = self.upto(self.idx("0003", "eat", "hawk egg"))
        pre = self.upto(self.idx("0010", "eat", "hawk egg"))
        turn = self.upto(self.idx("0010", "use_skill", note="second latch"))
        bc, jam = ["bite", "climbing"], ["wings_jammed"]
        rows = [
            (run(w03, "hawk"), ("0.010", "3.235", "0.0", "100.0", "0.0")),
            (run(w03, "hawk", sit=jam), ("0.020", "1.872", "0.0", "100.0", "0.0")),
            (run(pre, "hawk"), ("0.521", "2.158", "0.0", "100.0", "0.0")),
            (run(pre, "hawk", sit=jam), ("0.989", "1.122", "40.4", "59.6", "0.0")),
            (run(pre, "hawk", ["braced"], jam, bc), ("0.989", "1.122", "45.1", "54.9", "0.0")),
            (run(turn, "hawk", ["braced"], jam, bc), ("1.124", "1.122", "75.1", "24.9", "0.0")),
            (run(self.after("0011"), "hawk"), ("3.102", "1.364", "100.0", "0.0", "0.0")),
            (run(self.after("0011"), "hawk", ["braced"], (), bc), ("3.102", "1.364", "100.0", "0.0", "0.0")),
            (run(self.after("0008"), "marmot"), ("1.095", "0.182", "40.3", "0.0", "59.7")),
            (run(self.after("0005"), "mountain goat"), ("0.028", "44.689", "0.0", "100.0", "0.0")),
        ]
        for got, want in rows:
            self.assertEqual(got, want)

    def test_marmot_carry_warning_and_hoard(self):
        w = E.replay(PLAN, D)
        self.assertTrue(any("carry limit" in x for x in w.records[self.idx("0007", "gain_item")]["warnings"]))
        self.assertEqual([x for r in w.records for x in r["warnings"] if "carry limit" not in x], [])
        # natural check (0008): his numb jaw drops the marmot before he bites her toe, so his jaws are free
        self.assertLess(self.idx("0008", "move_item"), self.idx("0008", "use_skill", note="her toe"))


class ArcTrajectory(unittest.TestCase):
    """Section 8 (sample diet, not canon): molts, sheet rows, and the arc-end comparison."""

    @classmethod
    def setUpClass(cls):
        cls.w, cls.snaps = samples.arc1_world()

    def test_molts(self):
        first = {}
        for ch in sorted(self.snaps):
            first.setdefault(self.snaps[ch].him.stage, ch)
        self.assertEqual({k: v for k, v in first.items() if k}, {1: "0010", 2: "0019", 3: "0036", 4: "0055"})

    def test_rows(self):
        rows = {"0015": (581, 1, "8.8 6.6 4.9 6.9 7.2", "6.88"), "0020": (749, 2, "12.6 10.2 6.2 9.9 9.4", "9.66"),
                "0030": (1091, 2, "14.1 11.2 7.2 10.2 9.8", "10.48"), "0040": (1389, 3, "18.3 14.4 10.3 13.2 12.0", "13.62"),
                "0050": (1646, 3, "19.1 15.0 10.7 13.3 12.0", "14.03"), "0060": (2144, 4, "25.9 20.2 12.6 17.1 13.8", "17.90")}
        for ch, (xp, stage, stats, m) in rows.items():
            h = self.snaps[ch].him
            self.assertEqual((h.exp, h.stage, " ".join(f"{h.stats[s]:.1f}" for s in S), f"{E.mean(h.stats):.2f}"), (xp, stage, stats, m), ch)

    def test_promises(self):
        h = self.w.him
        hatch = E.mean(D.rules["him"]["hatchling"])
        self.assertGreater(E.mean(h.stats), 4 * hatch)
        self.assertGreater(E.mean(h.stats), 10)
        hunter10 = D.human_stats(10, "hunter")
        self.assertTrue(all(h.stats[s] < hunter10[s] for s in S))           # the sting: below a level-10 hunter
        porter = D.human_stats(3, "porter")
        self.assertGreater(h.stats["Strength"], porter["Strength"])         # the one line where he's ahead
        first_best = min(int(c) for c, w in self.snaps.items() if max(w.him.stats.values()) >= 10)
        first_mean = min(int(c) for c, w in self.snaps.items() if E.mean(w.him.stats) >= 10)
        self.assertTrue(18 <= first_best <= 25, first_best)                 # his best stat passes an untrained adult
        self.assertTrue(25 <= first_mean <= 35, first_mean)                 # his mean does (author, 2026-12-21)
        self.assertGreater(E.mean(self.snaps["0011"].him.stats), 5)         # after the first molt: half an adult
        self.assertLess(h.exp, D.to_next(14))                                # less than one hunter's single level


if __name__ == "__main__":
    unittest.main(verbosity=1)
