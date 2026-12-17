"""His stat sheet, computed from the event log. PROVISIONAL (taste call for the author, redesigned 2026-12-17).

Every number on the system sheet in a chapter comes from here, never from the drafter's head.
Formulas, the prey table and the stages are explained in bible/system-math.md; keep the two in step.

Usage:
  python3 tools/stats.py sheet --after NNNN     his sheet as the system shows it after chapter NNNN
  python3 tools/stats.py log [--after NNNN]     every event with the Growth it gave, and every molt
  python3 tools/stats.py next [--after NNNN]    PLANNERS ONLY: his stage and how much Growth to the next molt
  python3 tools/stats.py human [--level N]      a human's sheet for comparison (level stats are a placeholder)
  python3 tools/stats.py preview eat|kill THING [--after NNNN]
                                                what one more meal or kill would give (writes nothing)

Event log: state/arc-01.json, a list of {"chapter": "0003", "event": "eat", "thing": "hawk egg"}.
Events: hatch, eat <thing>, kill <thing>. "thing" must be a key of PREY.

How it works, in one paragraph: every meal or kill gives whole Growth points (the counter the system
shows him). Points turn into small stat gains straight away. When the Growth total crosses a stage
threshold, he molts: every stat is multiplied (the body really changes), and from then on each point
is worth a little less (a bigger body needs more food). Stronger prey gives far more points than weak prey,
and the same food wears out when he repeats it (weak food fast, strong food slowly).
"""
import argparse, json, math, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOG = ROOT / "state" / "arc-01.json"

STATS = ["Strength", "Toughness", "Speed", "Endurance", "Senses"]
COUNTER = "Growth"   # the one field the system fills in for him: a running total with no level to fill

# An ordinary untrained adult human with no levels reads 10 on everything.
HUMAN_BASE = {s: 10.0 for s in STATS}
# PLACEHOLDER, reference only: human levels are not designed. Used only to sketch the arc-1 ending
# comparison (a hunter's sheet). Each level adds this much to every stat.
HUMAN_PER_LEVEL = 2.0

# A freshly hatched true dragon: cat-sized, weak, good eyes and nose.
HATCHLING = {"Strength": 1.5, "Toughness": 2.0, "Speed": 3.0, "Endurance": 1.5, "Senses": 6.0}

# What the system shows for the fields it can't read (taste call).
UNREAD = {"Name": "", "Race": "Unreadable", "Class": "", "Level": ""}

KILL_SHARE = 0.4   # share of a creature's growth taken by killing it
EAT_SHARE = 0.6    # share taken by eating it (eating your own kill gets both; eating counts more)
EAT_MIN = 1        # a meal always moves the Growth counter by at least 1 (a kill can give 0)
REL_MIN, REL_MAX = 0.25, 2.5   # clamp on prey power / his power
REPEAT_STEP = 0.5         # weaker food than him: n-th repeat is worth 1 / (1 + 0.5 * (n-1))
STRONG_REPEAT_STEP = 0.2  # food at least as strong as him wears out too, but slowly: 1 / (1 + 0.2 * (n-1))

# Stages. He starts at stage 0. "at": Growth total that sets off the molt.
# "mult": every stat is multiplied by this at the molt. "per_point": stat gain per Growth point
# from then on (summed over the stats the prey feeds). Arc 1 has stages 1-4; 5+ are sketches.
STAGES = [
    {"n": 0, "at": 0,     "per_point": 0.020, "mult": None, "name": "hatchling"},
    {"n": 1, "at": 320,   "per_point": 0.015, "name": "first molt (teeth and claws)",
     "mult": {"Strength": 1.30, "Toughness": 1.25, "Speed": 1.15, "Endurance": 1.15, "Senses": 1.10}},
    {"n": 2, "at": 720,   "per_point": 0.011, "name": "second molt (hard scales, first colour)",
     "mult": {"Strength": 1.15, "Toughness": 1.30, "Speed": 1.15, "Endurance": 1.15, "Senses": 1.20}},
    {"n": 3, "at": 1500,  "per_point": 0.008, "name": "third molt (wings open fully, no flight)",
     "mult": {"Strength": 1.15, "Toughness": 1.15, "Speed": 1.30, "Endurance": 1.20, "Senses": 1.10}},
    {"n": 4, "at": 2600,  "per_point": 0.006, "name": "fourth molt (wolf-sized, jaws)",
     "mult": {"Strength": 1.20, "Toughness": 1.20, "Speed": 1.15, "Endurance": 1.20, "Senses": 1.15}},
    # Sketches for later arcs only (not tuned): flight, then breath.
    {"n": 5, "at": 6000,  "per_point": 0.0045, "name": "fifth molt (sketch: first flight)",
     "mult": {s: 1.25 for s in STATS}},
    {"n": 6, "at": 15000, "per_point": 0.0035, "name": "sixth molt (sketch: breath)",
     "mult": {s: 1.25 for s in STATS}},
]

# power: its strength on the human scale (mean stat; a human adult is 10)
# growth: the trace of growth it carries, in Growth points before share, size and repeats
# feeds: which stats it grows (weights sum to 1)
# eat_only: can't be killed in any meaningful sense (eggs, carrion, scraps)
PREY = {
    "beetle":      {"power": 0.2, "growth": 4,   "feeds": {"Toughness": 0.5, "Endurance": 0.5}},
    "hawk egg":    {"power": 0.5, "growth": 30,  "feeds": {"Endurance": 0.6, "Toughness": 0.4}, "eat_only": True},
    "lizard":      {"power": 1.0, "growth": 10,  "feeds": {"Speed": 0.5, "Toughness": 0.5}},
    "fish":        {"power": 1.5, "growth": 15,  "feeds": {"Endurance": 0.5, "Speed": 0.5}},
    "marmot":      {"power": 2.0, "growth": 40,  "feeds": {"Strength": 0.4, "Endurance": 0.4, "Senses": 0.2}},
    "hawk":        {"power": 6.0, "growth": 70,  "feeds": {"Speed": 0.4, "Senses": 0.4, "Strength": 0.2}},
    # PLACEHOLDER tier for planning arc 1's middle (no such creature is canon yet; name it before use).
    "mid beast":   {"power": 12.0, "growth": 160, "feeds": {"Strength": 0.4, "Speed": 0.3, "Toughness": 0.3}},
    # A portion of a goat someone else killed (her leftovers, or the share she chews for him).
    "goat scraps": {"power": 25.0, "growth": 100, "feeds": {"Strength": 0.4, "Toughness": 0.3, "Endurance": 0.3}, "eat_only": True},
    "mountain goat": {"power": 25.0, "growth": 400, "feeds": {"Strength": 0.4, "Toughness": 0.3, "Endurance": 0.3}},
    # Reference only, for later arcs: humans give more than a beast of the same power, dragons the most.
    "human":       {"power": 10.0, "growth": 300,  "feeds": {s: 0.2 for s in STATS}},
    "dragon":      {"power": 60.0, "growth": 5000, "feeds": {s: 0.2 for s in STATS}},
}


def power(stats):
    return sum(stats.values()) / len(stats)


def round_half_up(x):
    return int(math.floor(x + 0.5))


def points(stats, action, thing, times_before):
    """Growth points from one eat or kill. times_before: how often he already did this action to this thing."""
    p = PREY[thing]
    if action not in ("eat", "kill"):
        raise ValueError(f"unknown action {action}")
    if action == "kill" and p.get("eat_only"):
        raise ValueError(f"{thing} can't be killed, only eaten")
    share = KILL_SHARE if action == "kill" else EAT_SHARE
    rel = min(REL_MAX, max(REL_MIN, p["power"] / power(stats)))
    step = REPEAT_STEP if p["power"] < power(stats) else STRONG_REPEAT_STEP
    rep = 1.0 / (1.0 + step * times_before)
    pts = round_half_up(p["growth"] * share * rel * rep)
    return max(pts, EAT_MIN) if action == "eat" else pts


def stage_for(total):
    return max(st["n"] for st in STAGES if total >= st["at"])


class State:
    def __init__(self):
        self.stats = dict(HATCHLING)
        self.growth = 0
        self.stage = 0
        self.counts = {}

    def copy(self):
        s = State(); s.stats = dict(self.stats); s.growth = self.growth; s.stage = self.stage; s.counts = dict(self.counts)
        return s

    def apply(self, action, thing):
        """Apply one event. Returns (points, [stages molted into])."""
        key = (action, thing)
        g = points(self.stats, action, thing, self.counts.get(key, 0))
        self.counts[key] = self.counts.get(key, 0) + 1
        per = STAGES[self.stage]["per_point"]
        for s, w in PREY[thing]["feeds"].items():
            self.stats[s] += g * per * w
        self.growth += g
        molts = []
        while self.stage + 1 < len(STAGES) and self.growth >= STAGES[self.stage + 1]["at"]:
            self.stage += 1
            for s, m in STAGES[self.stage]["mult"].items():
                self.stats[s] *= m
            molts.append(self.stage)
        return g, molts


def run(events, after=None):
    """Replay events up to and including chapter `after`. Returns (State or None, [(event, points, molts)])."""
    st, out = None, []
    for e in events:
        if after is not None and e["chapter"] > after:
            break
        if e["event"] == "hatch":
            st = State(); out.append((e, 0, [])); continue
        if st is None:
            raise ValueError(f"event before hatch: {e}")
        if e.get("thing") not in PREY:
            raise ValueError(f"unknown thing '{e.get('thing')}', add it to PREY first")
        g, molts = st.apply(e["event"], e["thing"])
        out.append((e, g, molts))
    return st, out


def fmt_growth(n):
    return f"{n:,}"


def sheet(fields, stats, growth_line):
    lines = [f"{k}: {v}".rstrip() for k, v in fields.items()]
    lines.append(f"{COUNTER}: {growth_line}")
    lines.append("")
    lines += [f"{s}: {stats[s]:.2f}" for s in STATS]
    return "\n".join(lines)


def his_sheet(st):
    return sheet(UNREAD, st.stats, fmt_growth(st.growth))


def human_sheet(level=0, into_level=0, level_size=None):
    """PLACEHOLDER human sheet. A human's Growth counter fills toward the next level and starts again."""
    stats = {s: HUMAN_BASE[s] + HUMAN_PER_LEVEL * level for s in STATS}
    size = level_size if level_size else 100 * (level + 1)
    return sheet({"Name": "(their name)", "Race": "Human", "Class": "(their class)" if level else "", "Level": str(level)},
                 stats, f"{fmt_growth(into_level)} of {fmt_growth(size)}")


def load():
    events = json.loads(LOG.read_text(encoding="utf-8"))
    chs = [e["chapter"] for e in events]
    if chs != sorted(chs):
        sys.exit("state/arc-01.json: events must be in chapter order")
    return events


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sheet", "log", "human", "preview", "next"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--after", help="chapter number, e.g. 0005 (default: all events)")
    ap.add_argument("--level", type=int, default=0)
    a = ap.parse_args()
    after = a.after.zfill(4) if a.after else None
    if a.cmd == "human":
        print(human_sheet(a.level)); return
    st, out = run(load(), after)
    if st is None:
        sys.exit("not hatched yet at that chapter")
    if a.cmd == "sheet":
        print(his_sheet(st))
    elif a.cmd == "log":
        total = 0
        for e, g, molts in out:
            total += g
            print(f"{e['chapter']}  {e['event']:5} {e.get('thing', ''):14} +{g:<5} Growth {fmt_growth(total)}")
            for m in molts:
                print(f"{e['chapter']}  MOLT  -> stage {m}: {STAGES[m]['name']}")
    elif a.cmd == "next":
        print(f"stage {st.stage} ({STAGES[st.stage]['name']}), Growth {fmt_growth(st.growth)}")
        if st.stage + 1 < len(STAGES):
            nxt = STAGES[st.stage + 1]
            print(f"next: stage {nxt['n']} ({nxt['name']}) at {fmt_growth(nxt['at'])}, {fmt_growth(nxt['at'] - st.growth)} to go")
    elif a.cmd == "preview":
        action, thing = a.args[0], " ".join(a.args[1:])
        new = st.copy()
        g, molts = new.apply(action, thing)
        print(f"{action} {thing}: +{g} Growth ({fmt_growth(st.growth)} -> {fmt_growth(new.growth)})")
        for m in molts:
            print(f"MOLT -> stage {m}: {STAGES[m]['name']}")
        for s in STATS:
            print(f"{s}: {st.stats[s]:.2f} -> {new.stats[s]:.2f}")


if __name__ == "__main__":
    main()
