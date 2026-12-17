"""The game engine for Rebirth of the True Dragon: a pure, deterministic core (spec: bible/system-math.md).

Python 3 standard library only. Every constant comes from tools/game/data/*.json; nothing here invents a number.

What it does:
  - replays the event log (state/arc-NN.json) into a World: his sheet, people's sheets, EXP, stages and molt
    windows, skills with ranks and combos, the stomach, carcasses, the hoard and human storage;
  - resolves any roll through the multiplier chain K x C x B x I x E x S in the spec's order (4.6);
  - combat: the expected-value check (5.2) and a seeded Monte Carlo sim (5.3).

State is only ever built by replay: the same log and the same data give the same output, byte for byte.
Floats inside, rounding only at display (fmt_stat, exp_round).
"""
import copy
import json
import math
import pathlib
import random
import re
import statistics
from decimal import Decimal, ROUND_HALF_UP

HERE = pathlib.Path(__file__).resolve().parent
DATA_DIR = HERE / "data"
ROOT = HERE.parent.parent
EPS = 1e-9


class GameError(Exception):
    """An invalid log or an impossible event. The message says which event and why."""


# ---------------------------------------------------------------- rounding (spec 7.3)

def _dec(x):
    return Decimal(repr(float(x))).quantize(Decimal("1e-9"), rounding=ROUND_HALF_UP)


def exp_round(x):
    """EXP is whole by rule: round to 9 decimals with Decimal (kills float noise), then half up to a whole number."""
    return int(_dec(x).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def fmt_stat(x):
    """The one display function for stats: 9 decimals, then half up to 2. Sheets and check_numbers both use it."""
    return str(_dec(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def fmt_int(n):
    """Whole numbers on the page: commas from 1,000."""
    return f"{int(n):,}"


# ---------------------------------------------------------------- data

class Data:
    def __init__(self, path=DATA_DIR):
        path = pathlib.Path(path)

        def load(name):
            d = json.loads((path / f"{name}.json").read_text(encoding="utf-8"))
            return {k: v for k, v in d.items() if not k.startswith("_")}

        self.rules = load("rules")
        self.creatures = load("creatures")
        self.skills = load("skills")
        self.combos = load("combos")
        self.stages = load("stages")["stages"]
        self.classes = load("classes")
        self.items = load("items")
        self.people = load("people")
        self.STATS = self.rules["stats"]
        self.thresholds = self.rules["skills"]["rank_thresholds"]

    # --- lookups
    def creature(self, key):
        if key not in self.creatures:
            raise GameError(f"unknown creature {key!r} (add it to tools/game/data/creatures.json)")
        return self.creatures[key]

    def skill_or_combo(self, key):
        if key in self.skills:
            return self.skills[key]
        if key in self.combos:
            return self.combos[key]
        raise GameError(f"unknown skill {key!r} (skills.json keys: {sorted(self.skills)})")

    def display_name(self, key):
        return self.skill_or_combo(key)["name"]

    def is_passive(self, key):
        return bool(self.skills.get(key, {}).get("passive"))

    def stage(self, n):
        return self.stages[n]

    def rank_for(self, practice):
        r = 0
        for i, t in enumerate(self.thresholds):
            if practice + EPS >= t:
                r = i + 1
        return r

    def threshold(self, r):
        """Total practice for rank r (r >= 1)."""
        return self.thresholds[r - 1]

    def class_skills(self, cls):
        """[(level, skill key)] a class grants, in grant order."""
        out = [(s["grants"][cls], k) for k, s in self.skills.items() if cls in s.get("grants", {})]
        return sorted(out, key=lambda x: x[0])

    def is_grant_level(self, L):
        h = self.rules["humans"]
        gl = h["grant_levels"]
        return L in gl or (L > gl[-1] and (L - gl[-1]) % h["grant_every_after"] == 0)

    def to_next(self, L):
        return self.rules["humans"]["to_next_factor"] * (L + 1) ** 2

    def human_stats(self, level, cls, base=None):
        h = self.rules["humans"]
        w = self.classes[cls]["weights"] if cls else {s: 0 for s in self.STATS}
        base = base or {}
        return {s: base.get(s, h["anchor"]) + h["per_level"] * level + h["class_points_per_level"] * level * w[s]
                for s in self.STATS}

    def storage_limits(self, level):
        h = self.rules["humans"]
        if level < 1:
            return 0, 0.0
        return h["storage_slots_base"] + level, h["storage_kg_per_level"] * level


def mean(stats):
    return sum(stats.values()) / len(stats)


# ---------------------------------------------------------------- multiplier chain (spec 4.5, 4.6)

def _matches(entry, roll, conditions, attack, against):
    """Does a rolls-entry (of a skill, combo, trait or item) apply to this roll?"""
    if entry.get("roll") != roll:
        return False
    if not set(entry.get("when", [])) <= set(conditions):
        return False
    if "attack" in entry:
        if not attack or (entry["attack"] != attack.get("name") and entry["attack"] not in attack.get("tags", [])):
            return False
    if "against" in entry:
        if not against or not (set(entry["against"]) & set(against)):
            return False
    return True


def resolve(data, roll, base, *, ranks=None, named=(), conditions=(), attack=None, against=None,
            traits=(), items=(), situation=(), states=()):
    """value = base x K x C x B x I x E x S. Each category is capped or clamped on its own, then they multiply.

    ranks: {skill or combo key: rank} the actor has; named: the skills named on this action (max 3 non-passive);
    traits: [trait dict] (his current body lines; humans none); items: [item key]; situation: [{roll: mult}];
    states: [state name] (exhausted, molting, latched). Returns (value, factors dict).
    """
    m = data.rules["multipliers"]
    ranks = ranks or {}
    non_passive = [k for k in named if not data.is_passive(k)]
    if len(non_passive) > data.rules["skills"]["max_named"]:
        raise GameError(f"an action names at most {data.rules['skills']['max_named']} skills, got {non_passive}")
    # K: named skills plus every passive skill the actor has
    k = 0.0
    applying = [s for s in named if s in data.skills] + [s for s in ranks if data.is_passive(s) and s not in named]
    for key in applying:
        r = ranks.get(key, 0)
        for e in data.skills[key]["rolls"]:
            if _matches(e, roll, conditions, attack, against):
                k += r * e["per_rank"]
    K = min(1 + k, m["K_cap"])
    # C: at most one combo, the highest-ranked whose two skills are named (ties: combos.json order)
    best = None
    for ck, c in data.combos.items():
        r = ranks.get(ck, 0)
        if r < 1 or not all(s in named for s in c["skills"]):
            continue
        bonus = sum(r * e["per_rank"] for e in c["rolls"] if _matches(e, roll, conditions, attack, against))
        if bonus and (best is None or r > best[1]):
            best = (ck, r, bonus)
    C = min(1 + (best[2] if best else 0.0), m["C_cap"])
    # B: body traits, multiplicative, no cap
    B = 1.0
    for t in traits:
        if any(_matches(e, roll, conditions, attack, against) for e in t["rolls"]):
            B *= t["value"]
    # I: items, additive, capped
    i = 0.0
    for key in items:
        for e in data.items[key].get("bonus", []):
            if _matches(e, roll, conditions, attack, against):
                i += e["value"]
    I = min(1 + i, m["I_cap"])
    # E: situation, multiplicative, clamped
    E = 1.0
    for s in situation:
        E *= s.get(roll, 1.0)
    E = min(max(E, m["E_min"]), m["E_max"])
    # S: state, multiplicative, no cap
    S = 1.0
    for st in states:
        S *= m["states"][st].get(roll, 1.0)
    value = base * K * C * B * I * E * S
    return value, {"base": base, "K": K, "C": C, "B": B, "I": I, "E": E, "S": S, "combo": best[0] if best else None}


def base_for(data, roll, stats, attack=None):
    """The stat (or Strength x W) a roll starts from."""
    c = data.rules["combat"]
    if roll == "power":
        return stats["Strength"] * (attack["W"] if attack else 1.0)
    if roll == "accuracy":
        return sum(stats[s] * w for s, w in c["accuracy"].items())
    if roll == "dodge":
        return sum(stats[s] * w for s, w in c["dodge"].items())
    if roll == "armour":
        return stats["Toughness"]
    if roll == "hp":
        return sum(stats[s] * w for s, w in c["hp"].items())
    if roll == "stamina":
        return stats["Endurance"] * c["stamina_per_endurance"]
    if roll in ("hold", "grip"):
        return stats["Strength"]
    if roll == "break":
        return (stats["Strength"] + stats["Speed"]) / 2
    if roll == "carry":
        return stats["Strength"] * data.rules["him"]["carry_per_strength"]
    if roll in ("move_speed", "climb_speed", "swim_speed"):
        return stats["Speed"]
    if roll == "tracking":
        return stats["Senses"]
    raise GameError(f"no base defined for roll {roll!r}")


# ---------------------------------------------------------------- actors

class Actor:
    """One being whose state the log tracks: him (a dragon, grows by eating) or a person (grows by level)."""

    def __init__(self, key, kind):
        self.key, self.kind = key, kind
        self.exp = 0                    # him: lifetime total; a person: EXP into the current level
        self.practice = {}              # skill or combo key -> practice
        self.order = []                 # skill/combo keys in the order they were noticed (rank 1)
        self.uses = {}                  # (day, key) -> counted uses
        self.n_eat, self.n_kill = {}, {}  # kind -> count (repeats, lifetime)
        self.carcass_n = {}             # carcass id -> n used for every eat of that carcass
        # dragon
        self.stats = None
        self.stage = 0
        self.queue = []
        self.molt_until = None
        self.stomach_room = None
        # person
        self.name = ""
        self.level = 0
        self.cls = None
        self.base = None

    def M(self, data):
        return mean(self.sheet_stats(data))

    def sheet_stats(self, data):
        if self.kind == "dragon":
            return dict(self.stats)
        return data.human_stats(self.level, self.cls, self.base)

    def rank(self, data, key):
        return data.rank_for(self.practice.get(key, 0.0))

    def ranks(self, data):
        return {k: self.rank(data, k) for k in self.practice}

    def molting(self):
        return self.kind == "dragon" and self.molt_until is not None

    def traits(self, data):
        """Current body traits, one per line, the latest stage's value replacing earlier ones."""
        if self.kind != "dragon":
            return []
        lines = {}
        for st in data.stages[: self.stage + 1]:
            for t in st.get("traits", []):
                lines[t["line"]] = t
        return list(lines.values())

    def attack(self, data, name=None):
        attacks = data.rules["him"]["attacks"] if self.kind == "dragon" else [data.rules["humans"]["fist"]]
        if name is None:
            return attacks[0]
        for a in attacks:
            if a["name"] == name:
                return a
        raise GameError(f"{self.key} has no attack {name!r}")

    def states(self):
        return ["molting"] if self.molting() else []


# ---------------------------------------------------------------- the world and replay

EVENT_KEYS = {
    "hatch": set(),
    "eat": {"thing", "carcass", "portion", "kg", "with", "strain", "result"},
    "kill": {"thing", "party_share", "with", "strain"},
    "use_skill": {"skill", "strain", "result", "count"},
    "gain_item": {"item", "where", "owner", "qty", "carcass"},
    "lose_item": {"item", "from", "qty"},
    "move_item": {"item", "from", "to", "qty"},
    "expect": {"what", "value", "skill", "stat", "item", "where"},
}
COMMON_KEYS = {"chapter", "event", "day", "who", "note"}
CHAPTER_RE = re.compile(r"^\d{4,}[a-z]?$")


def chapter_key(ch):
    """Sort key for a chapter number: "0154" < "0154a" < "0154b" < "0155" < "10000" (inserts sort after their base)."""
    m = re.match(r"^(\d+)([a-z]*)$", str(ch))
    return (int(m.group(1)), m.group(2)) if m else (float("inf"), str(ch))


class World:
    def __init__(self, data):
        self.data = data
        self.day = None
        self.actors = {}
        self.carcasses = {}     # id -> {"thing": kind, "taken": {part: fraction}, "eaten": portion}
        self.items = []         # [{"item", "who", "owner", "where", "qty", "carcass"}]
        self.records = []       # one per applied event: what it did
        self.hatched = False
        for key, p in data.people.items():
            self.actors[key] = self._person(key, p)

    def __deepcopy__(self, memo):
        memo[id(self.data)] = self.data          # data is read-only: share it
        new = World.__new__(World)
        memo[id(self)] = new
        for k, v in self.__dict__.items():
            if k == "records":
                # records are append-only and never changed after apply(): share them (a full log of
                # ~20k events would otherwise make every copy slow)
                new.records = list(v)
            else:
                setattr(new, k, copy.deepcopy(v, memo))
        return new

    # --- people from character data
    def _person(self, key, p):
        d = self.data
        a = Actor(key, "person")
        a.name = p.get("name", key)
        a.level = p.get("level", 0)
        a.cls = p.get("class")
        if a.level >= 1 and a.cls not in d.classes:
            raise GameError(f"people.json {key}: level {a.level} needs a class from classes.json")
        if a.cls and a.cls not in d.classes:
            raise GameError(f"people.json {key}: unknown class {a.cls!r}")
        a.base = p.get("base")
        a.exp = p.get("exp", 0)
        if not 0 <= a.exp < d.to_next(a.level):
            raise GameError(f"people.json {key}: EXP {a.exp} must be below the level's {d.to_next(a.level)}")
        granted = {k: lv for lv, k in d.class_skills(a.cls)} if a.cls and a.level >= 1 else {}
        skills = dict(p.get("skills", {}))
        for k, lv in granted.items():
            if lv <= a.level and skills.get(k, 0) < 1:
                raise GameError(f"people.json {key}: class skill {k} is granted at level {lv}, so it is at least rank 1")
        for k, r in skills.items():
            d.skill_or_combo(k)
            if not 0 <= r <= 10:
                raise GameError(f"people.json {key}: {k} rank {r} outside 0-10")
            if k in d.combos:
                c = d.combos[k]
                if min(skills.get(s, 0) for s in c["skills"]) < 1 or r > min(skills.get(s, 0) for s in c["skills"]) + 1:
                    raise GameError(f"people.json {key}: combo {k} rank {r} not allowed by its skills' ranks")
        for k in sorted(skills, key=lambda s: (granted.get(s, 99), s in d.combos)):
            if skills[k] >= 1:
                a.practice[k] = float(d.threshold(skills[k]))
                a.order.append(k)
        for it in p.get("storage", []):
            self.items.append({"item": it, "who": key, "owner": key, "where": "storage", "qty": 1, "carcass": None})
        return a

    @property
    def him(self):
        return self.actors.get("him")

    # --- replay
    def apply(self, ev, index=None):
        rec = {"index": index, "event": ev, "exp": None, "notices": [], "derived": [], "warnings": []}
        try:
            self._check_shape(ev)
            self._advance_day(ev, rec)
            getattr(self, "_ev_" + ev["event"])(ev, rec)
        except GameError as e:
            where = f"event #{index} " if index is not None else ""
            raise GameError(f"{where}({ev.get('chapter', '?')} {ev.get('event', '?')} {ev.get('thing') or ev.get('skill') or ev.get('item') or ''}): {e}") from None
        self.records.append(rec)
        return rec

    def _check_shape(self, ev):
        t = ev.get("event")
        if t not in EVENT_KEYS:
            raise GameError(f"unknown event type {t!r}; events: {sorted(EVENT_KEYS)}")
        extra = set(ev) - EVENT_KEYS[t] - COMMON_KEYS
        if extra:
            raise GameError(f"unknown keys {sorted(extra)} for a {t} event")
        if not CHAPTER_RE.match(str(ev.get("chapter", ""))):
            raise GameError("every event needs a chapter like \"0003\" (or \"0154a\")")
        if isinstance(ev.get("day"), bool) or not isinstance(ev.get("day"), int) or ev["day"] < 1:
            raise GameError("every event needs a whole in-story \"day\" (1 = the hatching day)")
        if self.records and chapter_key(ev["chapter"]) < chapter_key(self.records[-1]["event"]["chapter"]):
            raise GameError(f"out of chapter order (after {self.records[-1]['event']['chapter']})")
        if self.day is not None and ev["day"] < self.day:
            raise GameError(f"out of day order (day {ev['day']} after day {self.day})")
        if t != "hatch" and not self.hatched:
            raise GameError("event before hatch")
        if t == "hatch" and self.hatched:
            raise GameError("he hatches once")

    def _advance_day(self, ev, rec):
        day = ev["day"]
        if self.day == day:
            return
        self.day = day
        h = self.him
        if h is None:
            return
        # molt windows that end by today close; a queued molt starts when the one before it ends
        while h.molt_until is not None and day >= h.molt_until:
            end = h.molt_until
            rec["derived"].append(f"molt {h.stage} done (start of day {end})")
            h.molt_until = None
            if h.queue:
                self._start_molt(h, h.queue.pop(0), end, rec)
        h.stomach_room = self.data.rules["stomach_factor"] * self.data.stage(h.stage)["mass"]

    def _start_molt(self, h, n, day, rec):
        st = self.data.stage(n)
        h.stage = n
        for s, m in st["mult"].items():
            h.stats[s] *= m
        h.molt_until = day + st["molt_days"]
        rec["derived"].append(f"molt {n} starts: stage {n} ({st['name']}), stat lines blank until the start of day {h.molt_until}")

    def _cross(self, h, rec):
        stages = self.data.stages
        nxt = h.stage + 1 + len(h.queue)
        while nxt < len(stages) and h.exp >= stages[nxt]["at"]:
            if h.molt_until is None:
                self._start_molt(h, nxt, self.day, rec)
            else:
                h.queue.append(nxt)
                rec["derived"].append(f"molt {nxt} queued (starts when molt {h.stage + len(h.queue) - 1} ends)")
            nxt += 1

    def _actor(self, ev):
        who = ev.get("who", "him")
        if who not in self.actors:
            raise GameError(f"unknown who {who!r} (add them to tools/game/data/people.json)")
        return self.actors[who]

    # --- events
    def _ev_hatch(self, ev, rec):
        d = self.data
        h = Actor("him", "dragon")
        h.stats = dict(d.rules["him"]["hatchling"])
        h.stomach_room = d.rules["stomach_factor"] * d.stage(0)["mass"]
        self.actors["him"] = h
        self.hatched = True
        rec["derived"].append("hatched: stage 0 (hatchling)")

    def _bite_power(self, a, named):
        d = self.data
        atk = a.attack(d)
        v, _ = resolve(d, "power", base_for(d, "power", a.stats, atk), ranks=a.ranks(d), named=named,
                       attack=atk, traits=a.traits(d), states=a.states())
        return v

    def _exp(self, a, c, action, portion, party_share, n):
        r = self.data.rules["exp"]
        M = a.M(self.data)
        P, G = c["P"], c["G"]
        rel = min(r["rel_max"], max(r["rel_min"], P / M))
        rep = 1.0 / (1.0 + (r["step_weak"] if P < M else r["step_strong"]) * n)
        share = r["kill_share"] if action == "kill" else r["eat_share"]
        return exp_round(G * share * portion * party_share * rel * rep), {"M": M, "rel": rel, "n": n}

    def _carcass_take(self, c, carcass, portion, bone_ok, dry=False):
        """Eat `portion` of a carcass's growth, richest parts first. Returns the least kg that holds it."""
        d = self.data
        if c["mass"] < d.rules["whole_below_kg"]:
            left = 1.0 - carcass["eaten"]
            if portion > left + 1e-6:
                raise GameError(f"portion {portion} takes the carcass past 1 (only {left:.3f} left)")
            if not dry:
                carcass["eaten"] += portion
            return portion * c["mass"]
        kg, left = 0.0, portion
        taken = dict(carcass["taken"])
        for p in d.rules["parts"]:
            if left <= 1e-12:
                break
            if p.get("needs_bite_through") and not bone_ok:
                continue
            avail = p["growth"] * (1.0 - taken.get(p["part"], 0.0))
            take = min(left, avail)
            if take <= 0:
                continue
            kg += take / p["growth"] * p["mass"] * c["mass"]
            taken[p["part"]] = taken.get(p["part"], 0.0) + take / p["growth"]
            left -= take
        if left > 1e-6:
            why = " (the marrow is behind bone his bite can't get through)" if not bone_ok else ""
            raise GameError(f"portion {portion} is more than is left of this carcass to him{why}; {portion - left:.3f} reachable")
        if not dry:
            carcass["taken"] = taken
            carcass["eaten"] += portion
        return kg

    def max_portion(self, a, thing, carcass_id, kg):
        """The most growth `kg` of this carcass can hold, richest parts first (for previews and planners)."""
        d = self.data
        c = d.creature(thing)
        carcass = self.carcasses.get(carcass_id, {"thing": thing, "taken": {}, "eaten": 0.0})
        if c["mass"] < d.rules["whole_below_kg"]:
            return min(1.0 - carcass["eaten"], kg / c["mass"])
        bone_ok = a.kind != "dragon" or self._bite_power(a, ["bite"]) >= self._bone(c)
        p_sum, left = 0.0, kg
        for p in d.rules["parts"]:
            if p.get("needs_bite_through") and not bone_ok:
                continue
            mk = p["mass"] * c["mass"] * (1.0 - carcass["taken"].get(p["part"], 0.0))
            take = min(left, mk)
            if mk > 0:
                p_sum += p["growth"] * (1.0 - carcass["taken"].get(p["part"], 0.0)) * take / mk
            left -= take
            if left <= 1e-12:
                break
        return p_sum

    def _bone(self, c):
        for m in c.get("materials", {}).values():
            if m["role"] == "bone":
                return m["hardness"]
        return 0.0

    def _ev_eat(self, ev, rec):
        d = self.data
        a = self._actor(ev)
        thing = ev.get("thing")
        c = d.creature(thing)
        cid = ev.get("carcass")
        if not cid:
            raise GameError("an eat needs a carcass id (one carcass, one n; eggs are one carcass each)")
        if "portion" not in ev or "kg" not in ev:
            raise GameError("an eat needs portion (share of the carcass's growth) and kg (what went down)")
        portion, kg = float(ev["portion"]), float(ev["kg"])
        if not 0 < portion <= 1:
            raise GameError(f"portion {portion} must be in (0, 1]")
        carcass = self.carcasses.setdefault(cid, {"thing": thing, "taken": {}, "eaten": 0.0})
        if carcass["thing"] != thing:
            raise GameError(f"carcass {cid} is a {carcass['thing']}, not a {thing}")
        named = list(ev.get("with", []))
        for k in named:
            d.skill_or_combo(k)
        if a.kind == "dragon":
            bone_ok = self._bite_power(a, named or ["bite"]) >= self._bone(c)
        else:
            bone_ok = True
        need = self._carcass_take(c, carcass, portion, bone_ok)
        tol = d.rules["kg_tolerance"]
        if kg + tol < need:
            raise GameError(f"{kg} kg can't hold portion {portion}: even eating the richest parts first needs {need:.4f} kg")
        if a.kind == "dragon":
            if kg > a.stomach_room + tol:
                raise GameError(f"stomach: {kg} kg, but only {a.stomach_room:.3f} kg room left on day {self.day} "
                                f"(0.3 x {d.stage(a.stage)['mass']} kg body)")
            a.stomach_room -= kg
        # repeats: one carcass, one n
        if cid in a.carcass_n:
            n = a.carcass_n[cid]
        else:
            n = a.n_eat.get(thing, 0)
            a.n_eat[thing] = n + 1
            a.carcass_n[cid] = n
        g, info = self._exp(a, c, "eat", portion, 1.0, n)
        self._gain(a, c, g, rec, info)
        if named:
            self._practice(a, named, ev.get("strain", "hard"), ev.get("result", "success"), 1, rec)
        rec["derived"].append(f"portion {portion} in {kg} kg (needs {need:.3f}); carcass {cid} {carcass['eaten']:.3f} eaten")

    def _ev_kill(self, ev, rec):
        d = self.data
        a = self._actor(ev)
        thing = ev.get("thing")
        c = d.creature(thing)
        if c.get("eat_only"):
            raise GameError(f"{thing} can only be eaten")
        n = a.n_kill.get(thing, 0)
        a.n_kill[thing] = n + 1
        ps = float(ev.get("party_share", 1.0))
        if not 0 < ps <= 1:
            raise GameError("party_share must be in (0, 1]")
        g, info = self._exp(a, c, "kill", 1.0, ps, n)
        self._gain(a, c, g, rec, info)
        named = list(ev.get("with", []))
        if named:
            if "strain" not in ev:
                raise GameError("a kill that names skills needs a strain (hard or limit)")
            self._practice(a, named, ev["strain"], "success", 1, rec, kill_exp=g)

    def _gain(self, a, c, g, rec, info):
        d = self.data
        rec["exp"] = g
        rec["derived"].append(f"M {info['M']:.3f}, rel {info['rel']:.3f}, n {info['n']} -> EXP +{g}")
        if g >= 1:
            rec["notices"].append({"who": a.key, "text": f"[{d.rules['display']['exp_label']} +{fmt_int(g)}]"})
        if a.kind == "dragon":
            per = d.stage(a.stage)["per_point"]       # the stage held before the event, even if this event crosses
            for s, w in c["feeds"].items():
                a.stats[s] += g * per * w
            a.exp += g
            self._cross(a, rec)
        else:
            a.exp += g
            while a.exp >= d.to_next(a.level):
                a.exp -= d.to_next(a.level)
                self._level_up(a, rec)

    def _level_up(self, a, rec):
        d = self.data
        a.level += 1
        if a.level == 1 and not a.cls:
            raise GameError(f"{a.key} reaches level 1 but people.json gives no class")
        rec["notices"].append({"who": a.key, "text": f"[Level {a.level}]"})
        for lv, k in d.class_skills(a.cls):
            if lv < a.level:
                before = a.rank(d, k)
                a.practice[k] = a.practice.get(k, 0.0) + d.rules["humans"]["practice_per_level_up"]
                self._rank_notice(a, k, before, rec)
            elif lv == a.level:
                before = a.rank(d, k)
                a.practice[k] = max(a.practice.get(k, 0.0), float(d.threshold(1)))
                self._rank_notice(a, k, before, rec)

    def _rank_notice(self, a, k, before, rec):
        d = self.data
        r = a.rank(d, k)
        if r > before:
            if k not in a.order:
                a.order.append(k)
            rec["notices"].append({"who": a.key, "text": f"[{d.display_name(k)}: {r}]", "skill": k, "rank": r})

    def _take_uses(self, a, key, count, rec):
        cap = self.data.rules["skills"]["uses_per_day"]
        used = a.uses.get((self.day, key), 0)
        got = max(0, min(count, cap - used))
        a.uses[(self.day, key)] = used + got
        if got < count:
            rec["warnings"].append(f"{key}: {count - got} use(s) over {cap} a day on day {self.day} count 0")
        return got

    def _add_practice(self, a, key, pts, rec, one_rank=False, limit_rank=None):
        """Add practice. A kill's credit raises a skill by at most one rank (practice past it is lost, spec 4.1);
        a combo never passes the lower of its two skills' ranks plus one (spec 4.4)."""
        d = self.data
        before = a.rank(d, key)
        new = a.practice.get(key, 0.0) + pts
        caps = ([before + 1] if one_rank else []) + ([limit_rank] if limit_rank is not None else [])
        if caps and min(caps) <= 10:
            new = min(new, float(d.threshold(min(caps))))
        a.practice[key] = new
        self._rank_notice(a, key, before, rec)

    def _practice(self, a, named, strain, result, count, rec, kill_exp=None):
        d = self.data
        sk = d.rules["skills"]
        if strain not in sk["strain_practice"]:
            raise GameError(f"strain must be one of {sorted(sk['strain_practice'])}")
        if result not in ("success", "fail"):
            raise GameError("result must be success or fail")
        for k in named:
            if k not in d.skills:
                raise GameError(f"{k!r} is not a skill (combos form by themselves; name their two skills)")
        non_passive = [k for k in named if not d.is_passive(k)]
        if len(non_passive) > sk["max_named"]:
            raise GameError(f"one action names at most {sk['max_named']} skills")
        if len(set(named)) != len(named):
            raise GameError("a skill is named twice")
        base = sk["strain_practice"][strain]
        if base == 0:
            return
        fail = sk["fail_factor"] if result == "fail" else 1.0

        def pts(got):
            if kill_exp is not None:
                return got * (base + sk["kill_credit"] * kill_exp)
            return got * base * fail

        n = 1 if kill_exp is not None else count
        for k in named:
            got = self._take_uses(a, k, n, rec)
            if got:
                self._add_practice(a, k, pts(got), rec, one_rank=kill_exp is not None)
        # combos: listed pairs, both named, both rank >= 1 after this event's own practice
        for ck, c in d.combos.items():
            s1, s2 = c["skills"]
            if s1 in named and s2 in named and a.rank(d, s1) >= 1 and a.rank(d, s2) >= 1:
                got = self._take_uses(a, ck, n, rec)
                if got:
                    lim = min(a.rank(d, s1), a.rank(d, s2)) + 1
                    self._add_practice(a, ck, pts(got), rec, one_rank=kill_exp is not None, limit_rank=lim)

    def _ev_use_skill(self, ev, rec):
        a = self._actor(ev)
        named = ev.get("skill")
        named = [named] if isinstance(named, str) else list(named or [])
        if not named:
            raise GameError("use_skill needs a skill (or a list of up to 3 used in one action)")
        count = int(ev.get("count", 1))
        if count < 1:
            raise GameError("count must be at least 1")
        self._practice(a, named, ev.get("strain", "hard"), ev.get("result", "success"), count, rec)

    # --- items
    def _check_place(self, a, where):
        d = self.data
        if a.kind == "dragon":
            if where == "carried:jaws" or where.startswith("stash:"):
                return
            if where == "carried:back":
                if a.stage < d.rules["him"]["back_from_stage"]:
                    raise GameError(f"he can't carry on his back before stage {d.rules['him']['back_from_stage']}")
                return
            if where == "storage":
                raise GameError("his Storage is blank: the system gave a dragon body no pocket")
            raise GameError(f"unknown place {where!r} (carried:jaws, carried:back, stash:<place>)")
        if where in ("storage", "carried") or where.startswith("stash:"):
            if where == "storage" and a.level < 1:
                raise GameError("storage unlocks at level 1")
            return
        raise GameError(f"unknown place {where!r} for a person (storage, carried, stash:<place>)")

    def holding(self, who, place_prefix=None):
        return [it for it in self.items if it["who"] == who and (place_prefix is None or it["where"].startswith(place_prefix))]

    def carry_limits(self, a):
        d = self.data
        hm = d.rules["him"]
        st = a.sheet_stats(d)
        carry = hm["carry_per_strength"] * st["Strength"]
        if a.kind == "dragon" and a.stage < hm["back_from_stage"]:
            carry *= hm["jaws_factor"]
        return carry, carry * hm["drag_factor"]

    def _check_load(self, a, rec):
        d = self.data
        if a.kind == "person":
            used = self.holding(a.key, "storage")
            slots, kg_cap = d.storage_limits(a.level)
            kinds = {it["item"] for it in used}
            kg = sum(d.items[it["item"]]["kg"] * it["qty"] for it in used)
            if len(kinds) > slots or kg > kg_cap + EPS:
                raise GameError(f"storage full: {len(kinds)} of {slots} slots, {kg} of {kg_cap} kg")
            return
        kg = sum(d.items[it["item"]]["kg"] * it["qty"] for it in self.holding(a.key, "carried"))
        carry, drag = self.carry_limits(a)
        if kg > drag + EPS:
            raise GameError(f"{kg} kg is over his drag limit {drag:.2f} kg: he can't move it")
        if kg > carry + EPS:
            rec["warnings"].append(f"{kg} kg is over his carry limit {carry:.2f} kg: Speed x0.5 on movement, Stamina cost x2 (he can drag it, not run with it)")

    def _find(self, who, item, place):
        for it in self.items:
            if it["who"] == who and it["item"] == item and (place is None or it["where"] == place):
                return it
        return None

    def _ev_gain_item(self, ev, rec):
        d = self.data
        a = self._actor(ev)
        item = ev.get("item")
        if item not in d.items:
            raise GameError(f"unknown item {item!r} (add it to tools/game/data/items.json)")
        where = ev.get("where")
        if not where:
            raise GameError("gain_item needs where (carried:jaws, stash:<place>, storage ...)")
        self._check_place(a, where)
        qty = int(ev.get("qty", 1))
        it = self._find(a.key, item, where)
        if it and it.get("owner") == ev.get("owner", a.key):
            it["qty"] += qty
        else:
            self.items.append({"item": item, "who": a.key, "owner": ev.get("owner", a.key), "where": where, "qty": qty,
                               "carcass": ev.get("carcass")})
        self._check_load(a, rec)
        rec["derived"].append(f"{a.key} gains {qty} x {item} at {where}")

    def _ev_lose_item(self, ev, rec):
        a = self._actor(ev)
        item, place, qty = ev.get("item"), ev.get("from"), int(ev.get("qty", 1))
        it = self._find(a.key, item, place)
        if not it or it["qty"] < qty:
            raise GameError(f"{a.key} doesn't have {qty} x {item}" + (f" at {place}" if place else ""))
        it["qty"] -= qty
        if it["qty"] == 0:
            self.items.remove(it)
        rec["derived"].append(f"{a.key} loses {qty} x {item}")

    def _ev_move_item(self, ev, rec):
        a = self._actor(ev)
        item, src, dst, qty = ev.get("item"), ev.get("from"), ev.get("to"), int(ev.get("qty", 1))
        if not src or not dst:
            raise GameError("move_item needs from and to")
        it = self._find(a.key, item, src)
        if not it or it["qty"] < qty:
            raise GameError(f"{a.key} has no {qty} x {item} at {src}")
        self._check_place(a, dst)
        it["qty"] -= qty
        if it["qty"] == 0:
            self.items.remove(it)
        self.items.append({"item": item, "who": a.key, "owner": it["owner"], "where": dst, "qty": qty, "carcass": it.get("carcass")})
        self._check_load(a, rec)
        rec["derived"].append(f"{a.key} moves {qty} x {item}: {src} -> {dst}")

    # --- expect
    def _ev_expect(self, ev, rec):
        d = self.data
        a = self._actor(ev)
        what, want = ev.get("what"), ev.get("value")
        if what == "stage":
            got = a.stage
        elif what == "exp":
            got = a.exp
        elif what == "level":
            got = a.level
        elif what == "skill":
            d.skill_or_combo(ev.get("skill"))          # an unknown skill or combo key is an error, not rank 0
            got = a.rank(d, ev.get("skill"))
        elif what == "stat":
            got, want = sheet_lines(self, a.key).get(ev.get("stat")), (want if want == "" else fmt_stat(want))
        elif what == "molting":
            got = a.molting()
        elif what == "item":
            it = self._find(a.key, ev.get("item"), ev.get("where"))
            got = it["qty"] if it else 0
        else:
            raise GameError("expect what: stage, exp, level, skill, stat, molting or item")
        if got != want:
            raise GameError(f"expect {what}{' ' + str(ev.get('skill') or ev.get('stat') or ev.get('item')) if what in ('skill', 'stat', 'item') else ''} = {want!r}, engine has {got!r}")
        rec["derived"].append(f"expect {what} = {want!r}: ok")


def load_log(path):
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))


def replay(events, data=None, upto=None, snapshots=False):
    """Apply events in order. upto: stop after this many events. Returns the World (and [World after each event])."""
    data = data or Data()
    w = World(data)
    snaps = []
    for i, ev in enumerate(events):
        if upto is not None and i >= upto:
            break
        w.apply(ev, i)
        if snapshots:
            snaps.append(copy.deepcopy(w))
    return (w, snaps) if snapshots else w


def index_after_chapter(events, chapter):
    """Number of events up to and including chapter NNNN (inserts like 0154a count as after 0154)."""
    k = chapter_key(chapter)
    return sum(1 for e in events if chapter_key(e["chapter"]) <= k)


# ---------------------------------------------------------------- sheets

def sheet_lines(world, who="him"):
    """{field: shown value} exactly as the system shows it. Skill lines are keyed by display name ('' for blank)."""
    d = world.data
    a = world.actors[who]
    lab = d.rules["display"]["exp_label"]
    out = {}
    if a.kind == "dragon":
        out["Name"], out["Race"], out["Class"], out["Level"] = d.rules["him"]["name"], d.rules["him"]["race"], "", ""
        out[lab] = fmt_int(a.exp)
        out["Storage"] = ""
        for s in d.STATS:
            out[s] = "" if a.molting() else fmt_stat(a.stats[s])
    else:
        out["Name"], out["Race"] = a.name, "Human"
        out["Class"] = d.classes[a.cls]["name"] if a.cls and a.level >= 1 else ""
        out["Level"] = str(a.level)
        out[lab] = f"{fmt_int(a.exp)} of {fmt_int(d.to_next(a.level))}"
        slots, _ = d.storage_limits(a.level)
        used = len({it["item"] for it in world.holding(who, "storage")})
        out["Storage"] = f"{used} of {slots}" if a.level >= 1 else ""
        for s, v in a.sheet_stats(d).items():
            out[s] = fmt_stat(v)
    out["_skills"] = [(d.display_name(k), str(a.rank(d, k))) for k in a.order]
    return out


def render_sheet(world, who="him"):
    d = world.data
    L = sheet_lines(world, who)
    lab = d.rules["display"]["exp_label"]
    head = [f"{k}: {L[k]}".rstrip() for k in ("Name", "Race", "Class", "Level", lab, "Storage")]
    stats = [f"{s}: {L[s]}".rstrip() for s in d.STATS]
    skills = [f"{n}: {r}" for n, r in L["_skills"]]
    return "\n".join(head + [""] + stats + ([""] + skills if skills else []))


def proximity(world):
    """Planners only: how close he is to the next molt, as a band (spec 3.2)."""
    d = world.data
    h = world.him
    nxt = h.stage + 1 + len(h.queue)
    if nxt >= len(d.stages):
        return None
    last = d.stage(nxt - 1)["at"]
    frac = (h.exp - last) / (d.stage(nxt)["at"] - last)
    band = "nothing yet"
    for lim, name in d.rules["him"]["proximity_bands"]:
        if frac >= lim:
            band = name
    return {"next": nxt, "at": d.stage(nxt)["at"], "frac": frac, "band": band}


# ---------------------------------------------------------------- combat (spec 5)

class Fighter:
    """A combatant with every roll resolved through the multiplier chain once, before the fight."""

    def __init__(self, data, name, stats, attack, *, ranks=None, named=(), conditions=(), traits=(), items=(),
                 situation=(), states=(), flee_at=0.0, weak=1.0, against_attack=None):
        self.data, self.name, self.stats, self.attack = data, name, dict(stats), attack
        self.ranks, self.named, self.conditions = dict(ranks or {}), list(named), list(conditions)
        self.traits, self.items, self.situation, self.states = list(traits), list(items), list(situation), list(states)
        self.flee_at, self.weak = flee_at, weak
        self.hold = bool(attack.get("hold"))
        self._vals = {}

    def value(self, roll, against=None, extra_states=()):
        key = (roll, tuple(against or ()), tuple(extra_states))
        if key not in self._vals:
            atk = self.attack if roll in ("power", "accuracy") else None
            v, f = resolve(self.data, roll, base_for(self.data, roll, self.stats, atk), ranks=self.ranks,
                           named=self.named, conditions=self.conditions, attack=atk, against=against,
                           traits=self.traits, items=self.items, situation=self.situation,
                           states=self.states + list(extra_states))
            self._vals[key] = (v, f)
        return self._vals[key][0]

    def factors(self, roll, against=None):
        self.value(roll, against)
        return self._vals[(roll, tuple(against or ()), ())][1]

    def summary(self, against=None):
        return {r: self.value(r, against if r == "armour" else None) for r in ("hp", "stamina", "power", "accuracy", "dodge", "armour", "hold", "break")}


def _default_named(data, ranks):
    """Up to 3 skills the fighter has, highest rank first, that touch a combat roll."""
    combat = {"power", "accuracy", "dodge", "armour", "hold", "break", "hp"}
    cand = [k for k in ranks if k in data.skills and not data.is_passive(k) and ranks[k] >= 1
            and any(e["roll"] in combat for e in data.skills[k]["rolls"])]
    cand.sort(key=lambda k: -ranks[k])
    return cand[: data.rules["skills"]["max_named"]] + [k for k in ranks if data.is_passive(k)]


def _situations(data, names):
    out = []
    for n in names:
        if n not in data.rules["situations"]:
            raise GameError(f"unknown situation {n!r}; known: {[k for k in data.rules['situations'] if not k.startswith('_')]}")
        out.append(data.rules["situations"][n])
    return out


def weak_factor(creature):
    """Weak spot hardness / body hardness from the materials table; 1.0 with no listed weak spot."""
    mats = creature.get("materials", {}) if creature else {}
    body = [m["hardness"] for m in mats.values() if m["role"] == "body"]
    weak = [m["hardness"] for m in mats.values() if m["role"] == "weak"]
    return (weak[0] / body[0]) if body and weak else 1.0


def fighter_him(world, named=None, conditions=(), situations=(), items=()):
    d = world.data
    h = world.him
    ranks = h.ranks(d)
    return Fighter(d, "him", h.stats, h.attack(d), ranks=ranks, named=named if named is not None else _default_named(d, ranks),
                   conditions=conditions, traits=h.traits(d), items=items, situation=_situations(d, situations),
                   states=h.states(), weak=1.0)


def fighter_creature(data, key, conditions=(), situations=()):
    c = data.creature(key)
    if "stats" not in c or "attacks" not in c:
        raise GameError(f"{key} has no stat block or attack in creatures.json, so it can't fight yet")
    return Fighter(data, key, c["stats"], c["attacks"][0], conditions=conditions, situation=_situations(data, situations),
                   flee_at=c.get("flee_at", 0.0), weak=weak_factor(c))


def fighter_human(data, level, cls, *, ranks=None, named=None, conditions=(), situations=(), items=(), base=None, name=None):
    cls = cls or None
    if ranks is None:
        ranks = typical_class_ranks(data, level, cls)
    weapon = None
    for it in items:
        if it not in data.items:
            raise GameError(f"unknown item {it!r}")
        if "weapon" in data.items[it]:
            weapon = data.items[it]["weapon"]
    attack = weapon or data.rules["humans"]["fist"]
    return Fighter(data, name or f"human L{level} {cls or 'no class'}", data.human_stats(level, cls, base), attack,
                   ranks=ranks, named=named if named is not None else _default_named(data, ranks),
                   conditions=conditions, items=items, situation=_situations(data, situations))


def typical_class_ranks(data, level, cls):
    """Class skills by the rule alone: rank 1 when granted, +10 practice every level-up after."""
    out = {}
    if not cls:
        return out
    per = data.rules["humans"]["practice_per_level_up"]
    for lv, k in data.class_skills(cls):
        if lv <= level:
            out[k] = data.rank_for(data.threshold(1) + per * (level - lv))
    return out


def p_hit(data, acc, dodge):
    c = data.rules["combat"]
    return min(c["hit_max"], max(c["hit_min"], acc / (acc + dodge)))


def dmg(power, armour):
    return power * power / (power + armour)


def expected(a, b):
    """Spec 5.2: expected damage per exchange both ways, and exchanges to win. No holds, fatigue or fleeing."""
    d = a.data
    da = p_hit(d, a.value("accuracy"), b.value("dodge")) * dmg(a.value("power"), b.value("armour", a.attack["tags"]))
    db = p_hit(d, b.value("accuracy"), a.value("dodge")) * dmg(b.value("power"), a.value("armour", b.attack["tags"]))
    return {"a_deals": da, "a_takes": db, "a_needs": b.value("hp") / da if da else math.inf,
            "b_needs": a.value("hp") / db if db else math.inf}


def simulate(a, b, n=None, seed=None):
    """Spec 5.3: the exchange loop with dice. Both act at once; damage lands at the end of the exchange."""
    d = a.data
    c = d.rules["combat"]
    n = c["default_runs"] if n is None else n
    seed = c["default_seed"] if seed is None else seed
    rng = random.Random(seed)
    latch = d.rules["multipliers"]["states"]["latched"]
    ex = d.rules["multipliers"]["states"]["exhausted"]
    A = {"acc": a.value("accuracy"), "eva": a.value("dodge"), "pow": a.value("power"), "arm": a.value("armour", b.attack["tags"]),
         "hp": a.value("hp"), "sta": a.value("stamina"), "hold": a.value("hold"), "brk": a.value("break")}
    B = {"acc": b.value("accuracy"), "eva": b.value("dodge"), "pow": b.value("power"), "arm": b.value("armour", a.attack["tags"]),
         "hp": b.value("hp"), "sta": b.value("stamina"), "hold": b.value("hold"), "brk": b.value("break")}
    res = {"win": 0, "loss": 0, "flee": 0, "a_flee": 0, "stall": 0}
    rounds, dealt, taken = [], [], []
    for _ in range(n):
        ha, hb, sa, sb = A["hp"], B["hp"], A["sta"], B["sta"]
        a_hold = b_hold = False
        r, out = 0, "stall"
        while r < c["max_exchanges"]:
            r += 1
            exa = ex["power"] if sa <= 0 else 1.0       # exhausted x0.5 on Accuracy, Dodge and Power
            exb = ex["power"] if sb <= 0 else 1.0
            # his (a's) action
            if a_hold:
                d_a = dmg(A["pow"] * latch["power"] * exa, B["arm"] * b.weak)
            else:
                d_a = 0.0
                if rng.random() < p_hit(d, A["acc"] * exa, B["eva"] * exb * (latch["dodge"] if b_hold else 1.0)):
                    d_a = dmg(A["pow"] * exa, B["arm"])
                    if a.hold and not b_hold:
                        a_hold = True
            sa -= c["struggle_cost"] if b_hold else c["attack_cost"]
            # the other side's action
            if b_hold:
                d_b = dmg(B["pow"] * latch["power"] * exb, A["arm"] * a.weak)
            else:
                d_b = 0.0
                if rng.random() < p_hit(d, B["acc"] * exb, A["eva"] * exa * (latch["dodge"] if a_hold else 1.0)):
                    d_b = dmg(B["pow"] * exb, A["arm"])
                    if b.hold and not a_hold:
                        b_hold = True
            sb -= c["struggle_cost"] if a_hold else c["attack_cost"]
            ha -= d_b
            hb -= d_a
            if a_hold:
                bp, hp_ = B["brk"] * exb, A["hold"] * exa
                if rng.random() < c["break_factor"] * bp / (bp + hp_):
                    a_hold = False
            if b_hold:
                bp, hp_ = A["brk"] * exa, B["hold"] * exb
                if rng.random() < c["break_factor"] * bp / (bp + hp_):
                    b_hold = False
            if hb <= 0 and ha > 0:
                out = "win"
                break
            if ha <= 0:
                out = "loss"
                break
            if b.flee_at and hb < b.flee_at * B["hp"] and not a_hold:
                out = "flee"
                break
            if a.flee_at and ha < a.flee_at * A["hp"] and not b_hold:
                out = "a_flee"
                break
        res[out] += 1
        rounds.append(r)
        dealt.append(min(B["hp"], B["hp"] - hb))
        taken.append(min(A["hp"], A["hp"] - ha))
    q = statistics.quantiles(rounds, n=4) if len(rounds) > 1 else [rounds[0]] * 3
    return {"n": n, "seed": seed, **{k: v / n for k, v in res.items()},
            "rounds_median": statistics.median(rounds), "rounds_q1": q[0], "rounds_q3": q[2],
            "dealt_median": statistics.median(dealt), "taken_median": statistics.median(taken),
            "hp_a": A["hp"], "hp_b": B["hp"]}


def reads_as(data, win):
    for lim, text in data.rules["combat"]["win_bands"]:
        if win >= lim:
            return text
    return ""


# ---------------------------------------------------------------- data checks

def validate_data(data):
    """Problems in the data files (empty list when clean)."""
    bad = []
    S = data.STATS
    for k, c in data.creatures.items():
        if abs(sum(c["feeds"].values()) - 1) > 1e-9 or set(c["feeds"]) - set(S):
            bad.append(f"creature {k}: feeds must be stat weights summing to 1")
        if not isinstance(c["G"], int):
            bad.append(f"creature {k}: G is stored whole")
        if "stats" in c and abs(mean(c["stats"]) - c["P"]) > 1e-9:
            bad.append(f"creature {k}: P {c['P']} is not the mean of its stats ({mean(c['stats'])})")
        for a in c.get("attacks", []):
            if "natural" in a["tags"] and not set(a["tags"]) & {"tooth", "talon", "horn", "claw"}:
                bad.append(f"creature {k}: a natural attack also needs tooth, talon, horn or claw")
    for k, cl in data.classes.items():
        if abs(sum(cl["weights"].values()) - 1) > 1e-9:
            bad.append(f"class {k}: weights must sum to 1")
    for k, s in data.skills.items():
        for g in s.get("grants", {}):
            if g not in data.classes:
                bad.append(f"skill {k}: granted by unknown class {g}")
    for k, c in data.combos.items():
        if len(c["skills"]) != 2 or any(s not in data.skills for s in c["skills"]):
            bad.append(f"combo {k}: needs two known skills")
            continue
        t1, t2 = (set(data.skills[s]["tags"]) for s in c["skills"])
        if not any((x in t1 and y in t2) or (x in t2 and y in t1) for x, y in data.rules["skills"]["combo_tag_links"]):
            bad.append(f"combo {k}: its skills' tags don't link ({sorted(t1)} / {sorted(t2)})")
        if any(data.is_passive(s) for s in c["skills"]):
            bad.append(f"combo {k}: combos are not built from passive skills")
    T = data.thresholds
    for r in range(1, 11):
        if T[r - 1] != 5 * (r * r - r + 2):
            bad.append(f"rank {r}: threshold {T[r - 1]} != 5 x (r^2 - r + 2)")
    st = data.stages
    for i, s in enumerate(st):
        if s["n"] != i:
            bad.append(f"stage {i}: n is {s['n']}")
        if i and (s["at"] <= st[i - 1]["at"] or s["per_point"] >= st[i - 1]["per_point"]):
            bad.append(f"stage {i}: thresholds rise and per_point falls with every stage")
        if i and (not s["mult"] or any(v <= 1 for v in s["mult"].values())):
            bad.append(f"stage {i}: a molt raises every stat")
    for k, it in data.items.items():
        for b in it.get("bonus", []):
            if b["roll"] not in ("power", "accuracy", "dodge", "armour", "hp", "hold", "break", "carry"):
                bad.append(f"item {k}: bonus on unknown roll {b['roll']}")
    try:
        World(data)
    except GameError as e:
        bad.append(f"people.json: {e}")
    return bad
