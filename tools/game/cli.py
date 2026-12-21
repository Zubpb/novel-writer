"""Command line for the game engine (tools/game/engine.py; spec bible/system-math.md).

Usage (python3 tools/game/cli.py <command> ...; tools/stats.py passes everything through):
  sheet [--after NNNN] [--at I] [--who KEY] [--only F,F]
                                              a sheet exactly as it goes on the page, bars included (him, or a
                                              person in people.json); --only keeps just those lines (a partial
                                              sheet: "Strength,Toughness" or "EXP,Climbing"), in the sheet's order
  log [--after NNNN] [--who KEY]              every event with its index, EXP, notices, molts, warnings
  log --chapter NNNN | --from NNNN            only one chapter's events / events from NNNN on (use these at
                                              chapter 1000+: plain `log` prints the whole book)
  next [--after NNNN] [--at I]                PLANNERS ONLY: stage, and how close the next molt is (band)
  preview EVENT [--after NNNN] [--at I] [options]
                                              what one more event would do (writes nothing). EVENT is JSON
                                              ('{"event": "eat", ...}') or: eat THING | kill THING | use_skill SKILL
                                              | gain_item ITEM; options --day --chapter --portion --kg --carcass
                                              --with a,b --strain --result --count --party-share --where --who.
                                              An eat with no portion or kg takes all that fits his stomach today.
  fight A B [--after NNNN] [--at I] [--n 10000] [--seed 1]
            [--a-skills k,k] [--a-cond braced] [--a-situation s] [--a-items i,i]   (same with --b-...)
                                              win chance, typical exchanges, typical damage. A or B: him, a
                                              creature key ("hawk", "mountain goat"), a person key, or
                                              human:LEVEL:CLASS
  human LEVEL [CLASS] [--exp N] [--name N] [--skills spear=4,lunge=3]
                                              a human sheet from the level and class rules
                                              (--exp is engine EXP: the page shows it / 100)
  through TARGET [--after NNNN] [--at I] [--skills k,k] [--cond braced]
                                              does his bite (or grip) get through: TARGET is CREATURE:MATERIAL
                                              ("mountain goat:hide") or a task from rules.json
  hoard [--after NNNN] [--at I]               everything he (and anyone else) holds, where, and his carry limits
  validate                                    checks the data files and the whole log (exit 1 on a problem)

--at I is a global event index as printed by `log` (the state just after event I). The log is every
state/arc-NN.json in order. Hidden values (G, thresholds, odds) are for planners and never go in a chapter.
"""
import argparse
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import engine as E  # noqa: E402

STATE = E.ROOT / "state"


def arc_logs():
    """Every state/arc-NN.json in arc order (numeric, so arc-100 comes after arc-99)."""
    def key(p):
        m = re.match(r"arc-(\d+)", p.stem)
        return (int(m.group(1)) if m else float("inf"), p.stem)
    return sorted(STATE.glob("arc-*.json"), key=key)


def load_events(paths=None):
    paths = paths or arc_logs()
    out = []
    for p in paths:
        out += E.load_log(p)
    return out


def norm_chapter(ch, events, flag="--after"):
    """A chapter number given on the command line, checked: it must be a chapter that exists (a file in
    chapters/arc-NN/, an outline, or events in the log). A typo must never silently give the final sheet."""
    s = str(ch).strip()
    m = re.match(r"^(\d+)([a-z]*)$", s)
    if not m:
        raise E.GameError(f"{flag} {ch!r} is not a chapter number (like 0005 or 0154a)")
    n = m.group(1).zfill(4) + m.group(2)
    k = E.chapter_key(n)
    if any(E.chapter_key(e["chapter"]) == k for e in events):
        return n
    if (E.ROOT / "outlines" / f"{n}.md").exists():
        return n
    if any((E.ROOT / "chapters").glob(f"arc-*/{n}.md")):
        return n
    raise E.GameError(f"{flag} {n}: no such chapter (no chapter file, no outline, no events in the log)")


def upto(events, after=None, at=None):
    if at is not None:
        if not 0 <= at < len(events):
            raise E.GameError(f"--at {at}: the log has events 0-{len(events) - 1}")
        return at + 1
    if after:
        return E.index_after_chapter(events, norm_chapter(after, events))
    return len(events)


def world_at(a, data=None):
    events = load_events(a.log)
    n = upto(events, a.after, a.at)
    return E.replay(events, data or E.Data(), upto=n), events, n


def csv(s):
    return [x.strip() for x in s.split(",") if x.strip()] if s else []


def cmd_sheet(a):
    w, _, _ = world_at(a)
    if a.who not in w.actors:
        sys.exit("not hatched yet at that point" if a.who == "him" else f"unknown person {a.who!r}")
    print(E.render_sheet(w, a.who, only=csv(a.only) or None))


def describe(ev):
    t = ev["event"]
    bits = {k: v for k, v in ev.items() if k not in ("chapter", "day", "event", "note")}
    main = bits.pop("thing", None) or bits.pop("skill", None) or bits.pop("item", None) or ""
    if isinstance(main, list):
        main = "+".join(main)
    rest = " ".join(f"{k}={v}" for k, v in bits.items())
    return f"{t} {main} {rest}".strip()


def cmd_log(a):
    events = load_events(a.log)
    lo = hi = None
    if a.chapter:
        if a.after or a.from_:
            raise E.GameError("--chapter can't be combined with --after or --from")
        c = norm_chapter(a.chapter, events, "--chapter")
        lo = hi = E.chapter_key(c)
    else:
        if a.from_:
            lo = E.chapter_key(norm_chapter(a.from_, events, "--from"))
        if a.after:
            hi = E.chapter_key(norm_chapter(a.after, events))
    n = sum(1 for e in events if hi is None or E.chapter_key(e["chapter"]) <= hi)
    w = E.replay(events, E.Data(), upto=n)
    total = {}
    for r in w.records:
        ev = r["event"]
        who = ev.get("who", "him")
        if r["exp"] is not None:
            total[who] = total.get(who, 0) + r["exp"]
        if a.who and who != a.who:
            continue
        if lo is not None and E.chapter_key(ev["chapter"]) < lo:
            continue
        line = f"#{r['index']:<3} {ev['chapter']} day {ev['day']:<3} {('[' + who + '] ') if who != 'him' else ''}{describe(ev)}"
        if r["exp"] is not None:
            line += f"   EXP +{E.fmt_exp(r['exp'])}"
            if who == "him":
                line += f" = {E.fmt_exp(total[who])}"
        print(line)
        for d in r["derived"]:
            if d.startswith(("molt", "hatched")):
                print(f"       {d}")
        if r["notices"]:
            print("       notices: " + "  ".join(x["text"] for x in r["notices"]))
        for x in r["warnings"]:
            print(f"       WARNING: {x}")


def cmd_next(a):
    w, _, _ = world_at(a)
    h = w.him
    st = w.data.stage(h.stage)
    print(f"stage {h.stage} ({st['name']}), EXP {E.fmt_exp(h.exp)}" + (f", molting until the start of day {h.molt_until}" if h.molting() else ""))
    if h.queue:
        print(f"queued molts: {h.queue}")
    p = E.proximity(w)
    if p:
        print(f"next: stage {p['next']} at {E.fmt_exp(p['at'])}, {E.fmt_exp(p['at'] - h.exp)} to go, "
              f"{p['frac'] * 100:.0f}% of the way: {p['band']}")
    print(f"stomach room left today (day {w.day}): {h.stomach_room:.3f} kg of {w.data.rules['stomach_factor'] * st['mass']:.3f}")


def build_event(a, w):
    if a.what and a.what[0].lstrip().startswith("{"):
        ev = json.loads(" ".join(a.what))
    else:
        if len(a.what) < 2:
            raise E.GameError("preview needs an event: eat THING, kill THING, use_skill SKILL, gain_item ITEM, or JSON")
        t, name = a.what[0], " ".join(a.what[1:])
        ev = {"event": t}
        key = {"eat": "thing", "kill": "thing", "use_skill": "skill", "gain_item": "item", "lose_item": "item"}.get(t)
        if not key:
            raise E.GameError(f"unknown event {t!r}")
        ev[key] = name
        for opt, k, conv in (("portion", "portion", float), ("kg", "kg", float), ("carcass", "carcass", str),
                             ("strain", "strain", str), ("result", "result", str), ("count", "count", int),
                             ("party_share", "party_share", float), ("where", "where", str), ("who", "who", str)):
            v = getattr(a, opt)
            if v is not None:
                ev[k] = conv(v)
        if a.with_:
            ev["with"] = csv(a.with_)
    last = w.records[-1]["event"] if w.records else {"chapter": "0001", "day": 1}
    ev.setdefault("chapter", a.chapter or last["chapter"])
    ev.setdefault("day", a.day or last["day"])
    if ev["event"] == "eat":
        ev.setdefault("carcass", "preview")
        who = w.actors.get(ev.get("who", "him"))
        if "portion" not in ev or "kg" not in ev:
            probe = __import__("copy").deepcopy(w)
            if ev["day"] != probe.day:
                probe._advance_day(ev, {"derived": []})
            who = probe.actors.get(ev.get("who", "him"))
            c = w.data.creature(ev["thing"])
            room = who.stomach_room if who.kind == "dragon" else 1e9
            if "kg" in ev:
                ev["portion"] = round(probe.max_portion(who, ev["thing"], ev["carcass"], ev["kg"]), 4)
            elif "portion" in ev:
                carc = probe.carcasses.setdefault(ev["carcass"], {"thing": ev["thing"], "taken": {}, "eaten": 0.0})
                bone_ok = who.kind != "dragon" or probe._bite_power(who, ["bite"]) >= probe._bone(c)
                ev["kg"] = round(probe._carcass_take(c, carc, ev["portion"], bone_ok, dry=True), 4)
            else:
                ev["portion"] = round(probe.max_portion(who, ev["thing"], ev["carcass"], room), 4)
                carc = probe.carcasses.setdefault(ev["carcass"], {"thing": ev["thing"], "taken": {}, "eaten": 0.0})
                bone_ok = who.kind != "dragon" or probe._bite_power(who, ["bite"]) >= probe._bone(c)
                ev["kg"] = round(probe._carcass_take(c, carc, ev["portion"], bone_ok, dry=True), 4) if ev["portion"] > 0 else 0
            if ev["portion"] <= 0:
                raise E.GameError("nothing left that fits (stomach full, or nothing reachable left on that carcass)")
    return ev


def cmd_preview(a):
    import copy
    w, _, n = world_at(a)
    ev = build_event(a, w)
    before = copy.deepcopy(w)
    rec = w.apply(ev, n)
    who = ev.get("who", "him")
    print("event: " + json.dumps(ev))
    for d in rec["derived"]:
        print("  " + d)
    for x in rec["notices"]:
        print("  notice: " + x["text"])
    for x in rec["warnings"]:
        print("  WARNING: " + x)
    if who in before.actors:
        old, new = E.sheet_lines(before, who), E.sheet_lines(w, who)
        for k in [w.data.rules["display"]["exp_label"]] + w.data.STATS:
            mark = "" if old[k] == new[k] else "   (changed)"
            print(f"  {k}: {old[k]} -> {new[k]}{mark}")


def make_fighter(spec, side, a, w, data):
    skills = csv(getattr(a, f"{side}_skills"))
    cond = csv(getattr(a, f"{side}_cond"))
    sit = csv(getattr(a, f"{side}_situation"))
    items = csv(getattr(a, f"{side}_items"))
    if spec == "him":
        if w is None or w.him is None:
            raise E.GameError("he hasn't hatched at that point")
        return E.fighter_him(w, named=skills or None, conditions=cond, situations=sit, items=items), f"him (after event #{len(w.records) - 1}, chapter {w.records[-1]['event']['chapter']})"
    if spec.startswith("human:"):
        parts = spec.split(":")
        lvl, cls = int(parts[1]), (parts[2] if len(parts) > 2 else None)
        return E.fighter_human(data, lvl, cls, named=skills or None, conditions=cond, situations=sit, items=items), spec
    if w is not None and spec in w.actors and w.actors[spec].kind == "person":
        p = w.actors[spec]
        held = [it["item"] for it in w.holding(spec)]
        return E.fighter_human(data, p.level, p.cls, ranks=p.ranks(data), named=skills or None, conditions=cond,
                               situations=sit, items=items or held, base=p.base, name=p.name), spec
    return E.fighter_creature(data, spec, conditions=cond, situations=sit), spec


def cmd_fight(a):
    data = E.Data()
    w, _, _ = world_at(a, data)
    A, la = make_fighter(a.a, "a", a, w, data)
    B, lb = make_fighter(a.b, "b", a, w, data)
    print(f"{la} vs {lb}")
    for f in (A, B):
        s = f.summary(None)
        st = (" states: " + ",".join(f.states)) if f.states else ""
        print(f"  {f.name}: HP {s['hp']:.2f}  Stamina {s['stamina']:.1f}  Power {s['power']:.3f} ({f.attack['name']})  "
              f"Accuracy {s['accuracy']:.3f}  Dodge {s['dodge']:.3f}  Armour {s['armour']:.3f}  Hold {s['hold']:.3f}  "
              f"Break {s['break']:.3f}  skills named: {', '.join(f.named) or '-'}{st}")
    x = E.expected(A, B)
    print(f"expected per exchange: {A.name} deals {x['a_deals']:.3f}, takes {x['a_takes']:.3f}; "
          f"exchanges to win {x['a_needs']:.1f}, to lose {x['b_needs']:.1f}")
    r = E.simulate(A, B, n=a.n, seed=a.seed)
    print(f"monte carlo ({E.fmt_int(r['n'])} fights, seed {r['seed']}): win {r['win'] * 100:.1f}%  loss {r['loss'] * 100:.1f}%  "
          f"flee {r['flee'] * 100:.1f}%" + (f"  he flees {r['a_flee'] * 100:.1f}%" if r["a_flee"] else "") + f"  stall {r['stall'] * 100:.1f}%")
    print(f"typical fight: {r['rounds_median']:g} exchanges (middle half {r['rounds_q1']:g}-{r['rounds_q3']:g}); "
          f"{A.name} deals {r['dealt_median']:.2f} of {r['hp_b']:.2f} HP, takes {r['taken_median']:.2f} of {r['hp_a']:.2f} (medians)")
    print(f"reads as: {E.reads_as(data, r['win'])}")


def cmd_human(a):
    data = E.Data()
    cls = a.cls.lower() if a.cls else None
    if a.level >= 1 and not cls:
        sys.exit("a human of level 1+ has a class: human LEVEL CLASS (classes: " + ", ".join(data.classes) + ")")
    ranks = E.typical_class_ranks(data, a.level, cls)
    for kv in csv(a.skills):
        k, v = kv.split("=")
        ranks[k.strip()] = int(v)
    order = [k for _, k in data.class_skills(cls) if k in ranks] if cls else []
    order += [k for k in ranks if k not in order]
    data.people = {"_preview": {"name": a.name or "", "level": a.level, "class": cls, "exp": a.exp,
                                "skills": {k: ranks[k] for k in order}}}
    w = E.World(data)
    print(E.render_sheet(w, "_preview"))
    st = data.human_stats(a.level, cls)
    _, kg = data.storage_limits(a.level)
    print(f"\n(planner) mean {E.mean(st):.2f}; storage {kg:g} kg; EXP to the next level {E.fmt_exp(data.to_next(a.level))}; "
          f"class skills by the level rule unless --skills says otherwise")


def cmd_through(a):
    data = E.Data()
    w, _, _ = world_at(a, data)
    h = w.him
    tasks = {k: v for k, v in data.rules["tasks"].items() if not k.startswith("_")}
    cond = csv(a.cond)
    if a.target in tasks:
        t = tasks[a.target]
        roll, hard, cond = t["roll"], t["hardness"], cond or t.get("conditions", [])
        label = a.target
    else:
        if ":" not in a.target:
            raise E.GameError("TARGET is CREATURE:MATERIAL (e.g. 'mountain goat:hide') or a task: " + ", ".join(tasks))
        cr, mat = a.target.split(":", 1)
        mats = data.creature(cr).get("materials", {})
        if mat not in mats:
            raise E.GameError(f"{cr} has materials {sorted(mats)}")
        roll, hard, label = "power", mats[mat]["hardness"], a.target
    atk = h.attack(data) if roll == "power" else None
    named = csv(a.skills) or [k for k in ("bite", "climbing") if k in h.practice]
    v, f = E.resolve(data, roll, E.base_for(data, roll, h.stats, atk), ranks=h.ranks(data), named=named,
                     conditions=cond, attack=atk, traits=h.traits(data), states=h.states())
    print(f"{label}: hardness {hard}; his {roll} {v:.4f} = base {f['base']:.4f} x K {f['K']:.2f} x C {f['C']:.2f} "
          f"x B {f['B']:.2f} x I {f['I']:.2f} x E {f['E']:.2f} x S {f['S']:.2f} -> {'THROUGH' if v >= hard else 'no'}")


def cmd_hoard(a):
    data = E.Data()
    w, _, _ = world_at(a, data)
    if not w.items:
        print("nothing held")
    for it in w.items:
        own = f" (owner: {it['owner']})" if it["owner"] != it["who"] else ""
        c = f", carcass {it['carcass']} {w.carcasses.get(it['carcass'], {}).get('eaten', 0):.3f} of its growth gone" if it.get("carcass") else ""
        print(f"{it['who']}: {it['qty']} x {it['item']} at {it['where']}{own}{c}")
    if w.him:
        carry, drag = w.carry_limits(w.him)
        kg = sum(data.items[i["item"]]["kg"] * i["qty"] for i in w.holding("him", "carried"))
        print(f"him: carrying {kg:g} kg; carry limit {carry:.2f} kg, drag/hold limit {drag:.2f} kg")


def cmd_validate(a):
    data = E.Data()
    bad = E.validate_data(data)
    for b in bad:
        print("DATA: " + b)
    events = load_events(a.log)
    warn = 0
    try:
        w = E.replay(events, data)
        for r in w.records:
            for x in r["warnings"]:
                warn += 1
                print(f"WARNING #{r['index']} ({r['event']['chapter']}): {x}")
    except E.GameError as e:
        bad.append(str(e))
        print("LOG: " + str(e))
    if bad:
        sys.exit(1)
    print(f"valid: data files and {len(events)} events ({warn} warnings)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def point(p):
        p.add_argument("--after", help="chapter, e.g. 0005 (default: the whole log)")
        p.add_argument("--at", type=int, help="global event index from `log` (state just after it)")
        p.add_argument("--log", nargs="*", help=argparse.SUPPRESS)

    p = sub.add_parser("sheet"); point(p); p.add_argument("--who", default="him"); p.add_argument("--only")
    p = sub.add_parser("log"); p.add_argument("--after"); p.add_argument("--who"); p.add_argument("--log", nargs="*", help=argparse.SUPPRESS)
    p.add_argument("--chapter", help="only this chapter's events (running EXP totals still count everything before)")
    p.add_argument("--from", dest="from_", help="only events from this chapter on")
    p = sub.add_parser("next"); point(p)
    p = sub.add_parser("preview"); point(p); p.add_argument("what", nargs="+")
    for o in ("day", "count"):
        p.add_argument(f"--{o}", type=int)
    for o in ("chapter", "portion", "kg", "carcass", "strain", "result", "where", "who"):
        p.add_argument(f"--{o}")
    p.add_argument("--party-share", dest="party_share"); p.add_argument("--with", dest="with_")
    p = sub.add_parser("fight"); point(p); p.add_argument("a"); p.add_argument("b")
    p.add_argument("--n", type=int, default=None); p.add_argument("--seed", type=int, default=None)
    for side in ("a", "b"):
        for o in ("skills", "cond", "situation", "items"):
            p.add_argument(f"--{side}-{o}", dest=f"{side}_{o}")
    p = sub.add_parser("human"); p.add_argument("level", type=int); p.add_argument("cls", nargs="?")
    p.add_argument("--exp", type=int, default=0); p.add_argument("--name"); p.add_argument("--skills")
    p = sub.add_parser("through"); point(p); p.add_argument("target"); p.add_argument("--skills"); p.add_argument("--cond")
    p = sub.add_parser("hoard"); point(p)
    p = sub.add_parser("validate"); p.add_argument("--log", nargs="*", help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    try:
        globals()["cmd_" + a.cmd](a)
    except E.GameError as e:
        sys.exit(f"error: {e}")


if __name__ == "__main__":
    main()
