"""His stat sheet, computed from the event log. PROVISIONAL (taste call for the author).

Every number on the system sheet in a chapter comes from here, never from the drafter's head.
Formulas and the prey table are explained in bible/system-math.md; keep the two in step.

Usage:
  python3 tools/stats.py sheet --after NNNN     his sheet as the system shows it after chapter NNNN
  python3 tools/stats.py log [--after NNNN]     every event with the gain it gave
  python3 tools/stats.py human                  an ordinary untrained adult's sheet, for comparison
  python3 tools/stats.py preview eat|kill THING [--after NNNN]
                                                what one more meal or kill would give (writes nothing)

Event log: state/arc-01.json, a list of {"chapter": "0003", "event": "eat", "thing": "hawk egg"}.
Events: hatch, eat <thing>, kill <thing>. "thing" must be a key of PREY.
"""
import argparse, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOG = ROOT / "state" / "arc-01.json"

STATS = ["Strength", "Toughness", "Speed", "Endurance", "Senses"]

# An ordinary untrained adult human with no levels reads 10 on everything.
HUMAN_BASE = {s: 10.0 for s in STATS}

# A freshly hatched true dragon: cat-sized, weak, good eyes and nose.
HATCHLING = {"Strength": 1.5, "Toughness": 2.0, "Speed": 3.0, "Endurance": 1.5, "Senses": 6.0}

# What the system shows for the fields it can't read (taste call).
UNREAD = {"Name": "", "Race": "Unreadable", "Class": "", "Level": ""}

KILL_SHARE = 0.5   # share of a creature's growth taken by killing it
EAT_SHARE = 0.5    # share taken by eating it (eating your own kill gets both)
REL_MIN, REL_MAX = 0.25, 2.0   # clamp on prey power / his power
REPEAT_STEP = 0.5  # weak food: n-th repeat is worth 1 / (1 + 0.5 * (n-1))

# power: its strength on the human scale (mean stat; a human adult is 10)
# growth: the trace of growth it carries
# feeds: which stats it grows (weights sum to 1)
# eat_only: can't be killed in any meaningful sense (eggs, carrion, scraps)
PREY = {
    "beetle":      {"power": 0.2, "growth": 0.05, "feeds": {"Toughness": 0.5, "Endurance": 0.5}},
    "hawk egg":    {"power": 0.5, "growth": 0.4,  "feeds": {"Endurance": 0.6, "Toughness": 0.4}, "eat_only": True},
    "lizard":      {"power": 1.0, "growth": 0.3,  "feeds": {"Speed": 0.5, "Toughness": 0.5}},
    "fish":        {"power": 1.5, "growth": 0.5,  "feeds": {"Endurance": 0.5, "Speed": 0.5}},
    "marmot":      {"power": 2.0, "growth": 0.8,  "feeds": {"Strength": 0.4, "Endurance": 0.4, "Senses": 0.2}},
    "goat scraps": {"power": 25.0, "growth": 3.0, "feeds": {"Strength": 0.4, "Toughness": 0.3, "Endurance": 0.3}, "eat_only": True},
    "hawk":        {"power": 4.0, "growth": 2.0,  "feeds": {"Speed": 0.4, "Senses": 0.4, "Strength": 0.2}},
    "mountain goat": {"power": 25.0, "growth": 12.0, "feeds": {"Strength": 0.4, "Toughness": 0.3, "Endurance": 0.3}},
    # Reference only, for later arcs: humans give more than a beast of the same power, dragons the most.
    "human":       {"power": 10.0, "growth": 8.0, "feeds": {s: 0.2 for s in STATS}},
    "dragon":      {"power": 60.0, "growth": 200.0, "feeds": {s: 0.2 for s in STATS}},
}


def power(stats):
    return sum(stats.values()) / len(stats)


def gain(stats, action, thing, times_before):
    """Total growth from one eat or kill. times_before: how often he already did this action to this thing."""
    p = PREY[thing]
    if action == "kill" and p.get("eat_only"):
        raise ValueError(f"{thing} can't be killed, only eaten")
    share = KILL_SHARE if action == "kill" else EAT_SHARE
    rel = min(REL_MAX, max(REL_MIN, p["power"] / power(stats)))
    rep = 1.0
    if p["power"] < power(stats):  # only weak food wears out
        rep = 1.0 / (1.0 + REPEAT_STEP * times_before)
    return p["growth"] * share * rel * rep


def apply(stats, action, thing, counts):
    key = (action, thing)
    g = gain(stats, action, thing, counts.get(key, 0))
    counts[key] = counts.get(key, 0) + 1
    new = dict(stats)
    for s, w in PREY[thing]["feeds"].items():
        new[s] += g * w
    return new, g


def run(events, after=None):
    """Replay events up to and including chapter `after`. Returns (stats or None, [(event, gain)])."""
    stats, counts, out = None, {}, []
    for e in events:
        if after is not None and e["chapter"] > after:
            break
        if e["event"] == "hatch":
            stats = dict(HATCHLING); out.append((e, 0.0)); continue
        if stats is None:
            raise ValueError(f"event before hatch: {e}")
        if e["thing"] not in PREY:
            raise ValueError(f"unknown thing '{e['thing']}', add it to PREY first")
        stats, g = apply(stats, e["event"], e["thing"], counts)
        out.append((e, g))
    return stats, out


def sheet(fields, stats):
    lines = [f"{k}: {v}".rstrip() for k, v in fields.items()]
    lines.append("")
    lines += [f"{s}: {stats[s]:.2f}" for s in STATS]
    return "\n".join(lines)


def load():
    events = json.loads(LOG.read_text(encoding="utf-8"))
    chs = [e["chapter"] for e in events]
    if chs != sorted(chs):
        sys.exit("state/arc-01.json: events must be in chapter order")
    return events


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sheet", "log", "human", "preview"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--after", help="chapter number, e.g. 0005 (default: all events)")
    a = ap.parse_args()
    after = a.after.zfill(4) if a.after else None
    if a.cmd == "human":
        print(sheet({"Name": "(their name)", "Race": "Human", "Class": "", "Level": "0"}, HUMAN_BASE)); return
    stats, out = run(load(), after)
    if stats is None:
        sys.exit("not hatched yet at that chapter")
    if a.cmd == "sheet":
        print(sheet(UNREAD, stats))
    elif a.cmd == "log":
        for e, g in out:
            print(f"{e['chapter']}  {e['event']:5} {e.get('thing', ''):14} +{g:.3f}")
    elif a.cmd == "preview":
        action, thing = a.args[0], " ".join(a.args[1:])
        counts = {}
        for e, _ in out:
            if e["event"] != "hatch":
                k = (e["event"], e["thing"]); counts[k] = counts.get(k, 0) + 1
        new, g = apply(stats, action, thing, counts)
        print(f"{action} {thing}: +{g:.3f} total")
        for s in STATS:
            print(f"{s}: {stats[s]:.2f} -> {new[s]:.2f}")


if __name__ == "__main__":
    main()
