"""Logs for the tests (nothing here is in state/arc-NN.json; events go there only at each chapter's bookkeeping).

- the PLANNED ch 1-11 log: fixtures/planned-ch01-11.json, every event listed in outlines/0004-0010
  (system-math 2.1, 4.1, 5.3, 8). Keep it in step with the outlines: change one, change the other.
- an older ch 1-11 sample with sample days: fixtures/sample-ch01-11.json. NOT the plan; kept only because
  it exercises engine mechanics the plan doesn't (a molt crossed by a kill, a stomach filled to the gram).
- the arc-1 sample diet, ch 11-60 (system-math 8): her portions, his hunting, a mid-arc beast, his first goat,
  played on top of the planned ch 1-10. Like the spec's table it ignores the stomach cap from ch 11 on
  (one chapter = enough days) and eats all he can reach.
"""
import copy
import pathlib

import engine as E

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"


def ch01_11():
    """The older engine-mechanics sample (not the plan)."""
    return E.load_log(FIXTURES / "sample-ch01-11.json")


def planned_ch01_11():
    """The planned events of outlines 0004-0010 (with the 0002-0003 backfill)."""
    return E.load_log(FIXTURES / "planned-ch01-11.json")


def arc1_diet():
    """(chapter, action, thing) for ch 11-60 (ch 1-10 are the planned log); 'goat scraps' = a quarter of a goat's growth (her share)."""
    E_ = []

    def both(n, t):
        E_.extend([(f"{n:04d}", "kill", t), (f"{n:04d}", "eat", t)])
    for n in range(11, 61):
        if n in (11, 13, 16, 19, 26, 33, 39, 44, 50):
            E_.append((f"{n:04d}", "eat", "goat scraps"))
        if n in (12, 15, 18, 21, 24, 27, 30, 33, 36, 39):
            both(n, "marmot")
        if n in (14, 17, 20, 23, 29, 35):
            both(n, "fish")
        if n in (22, 25, 28, 31, 34, 37, 40, 43, 47):
            both(n, "hawk")
        if n in (30, 36, 41, 45, 48, 51, 54, 57, 60):
            both(n, "mid beast")
        if n == 55:
            both(n, "mountain goat")
    return E_


def no_stomach_data():
    d = E.Data()
    d.rules = copy.deepcopy(d.rules)
    d.rules["stomach_factor"] = 1e9
    return d


def arc1_world(data=None):
    """Replay the planned ch 1-10, then the arc-1 sample diet from ch 11 (days = chapter numbers, no stomach cap).
    Returns (world, {chapter: snapshot})."""
    data = data or no_stomach_data()
    w = E.World(data)
    snaps, i = {}, 0
    for ev in planned_ch01_11():
        if ev["event"] == "expect":
            continue
        w.apply(ev, i)
        i += 1
        snaps[ev["chapter"]] = copy.deepcopy(w)
    for ch, act, thing in arc1_diet():
        day = int(ch)
        ev = {"chapter": ch, "day": day, "event": act}
        if act == "kill":
            ev["thing"] = thing
        else:
            cid = f"c{ch}{thing}"
            if thing == "goat scraps":
                ev.update(thing="mountain goat", portion=0.25)
            else:
                ev["thing"] = thing
            ev["carcass"] = cid
            probe = copy.deepcopy(w)
            probe._advance_day(ev, {"derived": []})
            if "portion" not in ev:
                ev["portion"] = probe.max_portion(probe.him, ev["thing"], cid, 1e6)
            c = data.creature(ev["thing"])
            bone_ok = probe._bite_power(probe.him, ["bite"]) >= probe._bone(c)
            carc = probe.carcasses.setdefault(cid, {"thing": ev["thing"], "taken": {}, "eaten": 0.0})
            ev["kg"] = probe._carcass_take(c, carc, ev["portion"], bone_ok, dry=True)
        w.apply(ev, i)
        i += 1
        snaps[ch] = copy.deepcopy(w)
    return w, snaps
