"""Context loader: the budgeted reading list for one chapter and one role (CLAUDE.md "Context loading").

Works the same with 3 chapters or 1000+: it never lists "every chapter", only what fits the budget.

Usage:
  python3 tools/context.py NNNN [--role drafter|checker|planner|reader] [--budget 200000] [--deep]
                                [--full K] [--arc NN] [--format list|paths|json|brief]

  NNNN     drafter/planner: the chapter about to be written (it may not exist yet);
           checker: the chapter under check (it is listed first);
           reader:  the last chapter the reader has read (inclusive).
  --deep   600k budget (finales, reveals, retcons).
  --full K how many recent chapters go in full (default 10; reader 5).

Fill order (CLAUDE.md), each item at its base level if it fits, otherwise a cheaper level:
  1. fixed files for the role (always listed, even over budget: a warning is printed)
  2. entities named in the outline (bible/characters, places, factions; matched on the file's name, its
     heading and any "Aliases:" line; the MC's file always)
  3. the last ~10 chapters in full (newest first if the budget runs short; then L1, then L2)
  4. relevant pulls: chapters where the threads the outline names (T01, T12...) were planted
     (plot/threads-open.md, "Planted" column), and the last appearance of each entity the outline names
     when it falls before the last ~10 (a cached grep index, .cache/mentions.json)
  5. the rest of the current arc at L1 (summaries/arc-NN/NNNN.md)
  6. earlier arcs at L2 (NNNN.short.md), newest arc first; an arc whose L2s don't fit is read through its _arc.md
  7. arc summaries (summaries/arc-NN/_arc.md) and volume summaries (summaries/volumes/vNN.md); step 6 leaves room
     for these
  Leftover budget then upgrades the most recent material first (L1 -> full, L2 -> L1).
Tokens are estimated at 4 characters per token.

READER mode (reader-sim, blind readers): no plot, bible, outline or state files. Only the book page
(plot/synopsis.md, the part after the --- line), summaries/ files for older chapters, and full chapters
for the last ~5 only. Listed in reading order. A missing summary is reported, never replaced by a full chapter.

Output: list (default), brief and paths pack every run of 6+ consecutive summary files into one file in
.cache/context/ (so an agent at chapter 1000 reads a handful of files, not a thousand; --no-pack turns it off);
json lists every file; bundle prints the whole list as one text.
Missing summaries are listed at the end: write them with tools/make_summaries.py (see its docstring).
"""
import argparse
import hashlib
import json
import os
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chapters as C  # noqa: E402

ROOT = C.ROOT
CACHE = ROOT / ".cache" / "mentions.json"
CHARS_PER_TOKEN = 4

AV = ".claude/skills/author-voice"
FIXED = {
    "drafter": ["CLAUDE.md", "STATE.md", ".claude/skills/autopilot/METHODS.md", "bible/reference/shadow-slave-ch2.md",
                f"{AV}/ss-rulebook.md", f"{AV}/SKILL.md", "bible/voice-examples.md", "bible/style-guide.md",
                "bible/core.md", "bible/secrets.md", "bible/power-system.md", "bible/system-math.md", "bible/glossary.md",
                "plot/threads-open.md", "plot/arcs/arc-{arc}.md", "outlines/{num}.md"],
    "planner": ["CLAUDE.md", "STATE.md", ".claude/skills/autopilot/METHODS.md", f"{AV}/SKILL.md", "bible/core.md",
                "bible/secrets.md", "bible/power-system.md", "bible/system-math.md", "bible/glossary.md",
                "plot/master-plan.md", "plot/arcs/arc-{arc}.md", "plot/arcs/arc-{next_arc}.md", "plot/threads-open.md",
                "plot/synopsis.md", "outlines/{num}.md"],
    "reader": ["plot/synopsis.md"],
}
FIXED["checker"] = ["{chapter}"] + FIXED["drafter"]
NOTES = {"plot/synopsis.md": "the book page: only the part after the --- line",
         "bible/reference/shadow-slave-ch2.md": "voice benchmark, read in full; never copy its wording or content",
         f"{AV}/SKILL.md": "the 'Learned from the author' list: every rejected shape stays out",
         "bible/characters/mc.md": "CURRENT STATE on top"}


def tokens_of(path):
    try:
        return (pathlib.Path(path).stat().st_size + CHARS_PER_TOKEN - 1) // CHARS_PER_TOKEN
    except FileNotFoundError:
        return 0


def rel(p):
    return C.rel(p)


# ---------------------------------------------------------------- entities

def entity_files():
    out = []
    for d in ("characters", "places", "factions"):
        out += sorted((ROOT / "bible" / d).glob("*.md"))
    return out


def entity_terms(path):
    """Names an entity goes by: its file name, its heading (minus brackets), and an 'Aliases:' line."""
    terms = {path.stem.replace("-", " ")}
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if lines and lines[0].startswith("# "):
        head = re.sub(r"\(.*?\)", "", lines[0][2:])
        for part in re.split(r"[,/]| or ", head):
            part = part.strip().strip('"“”*').strip()
            part = re.sub(r"^the\s+", "", part, flags=re.I)
            if len(part) >= 3:
                terms.add(part)
    for line in lines[:30]:
        m = re.match(r"^[\s*_-]*aliases?[\s*_]*:[\s*_]*(.+)$", line, re.I)
        if m:
            terms |= {t.strip().strip('"“”*') for t in m.group(1).split(",") if len(t.strip()) >= 3}
    for name in re.findall(r'\*\*Name[^*]*:\*\*\s*([A-Z][a-z]+)', text[:2000]):
        terms.add(name)
    if path.stem == "mc":
        terms.discard("mc")
    return {t.lower() for t in terms if t}


class Matcher:
    """Finds which entities a text names. One regex, longest names first, so "foster mother" is the
    foster mother's file and not also a hit for "mother"."""

    def __init__(self, ents):
        self.owner = {}
        for p, terms in ents.items():
            for t in terms:
                self.owner.setdefault(t, p.stem)
        alts = sorted(self.owner, key=len, reverse=True)
        self.re = re.compile(r"\b(" + "|".join(re.escape(t) for t in alts) + r")\b", re.I) if alts else None

    def stems(self, text):
        return {self.owner[m.group(1).lower()] for m in self.re.finditer(text)} if self.re else set()


def named_entities(outline_text, ents):
    hit = Matcher(ents).stems(outline_text)
    return [p for p in ents if p.stem == "mc" or p.stem in hit]


def mention_index(ents):
    """{chapter num: [entity file stems mentioned]}, cached in .cache/mentions.json by file size+mtime."""
    sig = hashlib.sha256(json.dumps({rel(p): sorted(t) for p, t in ents.items()}, sort_keys=True).encode()).hexdigest()
    cache = {}
    try:
        c = json.loads(CACHE.read_text())
        if c.get("terms") == sig:
            cache = c.get("chapters", {})
    except (FileNotFoundError, ValueError):
        pass
    matcher = Matcher(ents)
    out, changed = {}, False
    for ch in C.all_chapters():
        st = ch.path.stat()
        stamp = [st.st_size, st.st_mtime_ns]
        hit = cache.get(ch.num)
        if not hit or hit[0] != stamp:
            text = ch.path.read_text(encoding="utf-8")
            hit = [stamp, sorted(matcher.stems(text))]
            changed = True
        out[ch.num] = hit
    if changed or len(out) != len(cache):
        CACHE.parent.mkdir(exist_ok=True)
        CACHE.write_text(json.dumps({"terms": sig, "chapters": out}))
    return {k: v[1] for k, v in out.items()}


def thread_plants(outline_text, before_key):
    """Chapters where the threads the outline names were planted."""
    f = ROOT / "plot" / "threads-open.md"
    if not f.exists():
        return {}
    ids = set(re.findall(r"\bT\d{2,}\b", outline_text))
    out = {}
    for line in f.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0] not in ids:
            continue
        planted = cells[2] if len(cells) > 2 else ""
        for n in re.findall(r"\b\d{4}[a-z]?\b", planted):
            if C.find(n) and C.key(n) < before_key:
                out.setdefault(C.norm(n), []).append(cells[0])
    return out


# ---------------------------------------------------------------- building the list

class Slot:
    """One chapter (or one earlier arc) with the levels it can be read at, best first; `base` is the level
    the fill order asks for. Levels whose files don't exist are dropped."""

    def __init__(self, tier, num, levels, base=0, note="", up_fallback=True):
        self.tier, self.num, self.note = tier, num, note
        want = levels[base][0] if levels else None
        self.levels = [(name, p) for name, p in levels if p]          # [(level, path or [paths])]
        names = [n for n, _ in self.levels]
        self.base = names.index(want) if want in names else next(
            (i for i, (n, _) in enumerate(self.levels) if [x for x, _ in levels].index(n) > base), len(self.levels))
        self.up_fallback = up_fallback
        self.pick = None

    def cost(self, i):
        p = self.levels[i][1]
        return sum(tokens_of(q) for q in (p if isinstance(p, list) else [p]))


def chapter_levels(num, arc, allow_full=True):
    l1, l2 = C.summary_paths(num, arc)
    lv = [("full", C.find(num) if allow_full else None)]
    lv.append(("L1", l1 if l1.exists() else None))
    lv.append(("L2", l2 if l2.exists() else None))
    return lv


def build(num, role="drafter", budget=200_000, full=None, arc=None):
    num = C.norm(num)
    reader = role == "reader"
    full = full if full is not None else (5 if reader else 10)
    arc = C.norm_arc(arc) if arc else C.arc_of(num)
    k = C.key(num)
    target = C.find(num)
    read = C.upto(num, inclusive=reader)               # chapters before it (reader: up to and including it)
    out, warn, missing = [], [], []

    # 1. fixed files
    arcs = sorted({c.arc for c in C.all_chapters()} | {arc}, key=int)
    next_arc = str(int(arc) + 1).zfill(2)
    seen = set()
    for f in FIXED[role]:
        if f == "{chapter}":
            if target is None:
                warn.append(f"chapter {num} doesn't exist yet (checker mode needs it)")
                continue
            p = target
        else:
            p = ROOT / f.format(arc=arc, next_arc=next_arc, num=num)
        if not p.exists():
            if "{next_arc}" not in f:
                warn.append(f"fixed file missing: {rel(p)}")
            continue
        seen.add(p)
        out.append({"tier": "fixed", "path": rel(p), "level": "file", "tokens": tokens_of(p),
                    "note": "the chapter under check" if p == target else NOTES.get(f, "")})

    outline = ROOT / "outlines" / f"{num}.md"
    outline_text = outline.read_text(encoding="utf-8") if outline.exists() and not reader else ""

    # 2. entities
    named = []
    if not reader:
        ents = {p: entity_terms(p) for p in entity_files()}
        named = named_entities(outline_text, ents)
        for p in named:
            if p in seen:
                continue
            seen.add(p)
            out.append({"tier": "entity", "path": rel(p), "level": "file", "tokens": tokens_of(p),
                        "note": NOTES.get(rel(p), "named in the outline")})
    used = sum(x["tokens"] for x in out)
    if used > budget:
        warn.append(f"fixed files alone are {used} tokens, over the {budget} budget")

    # slots
    slots = []
    recent = read[-full:] if full else []
    recent_nums = {c.num for c in recent}
    for c in reversed(recent):                         # newest first: they win when the budget is short
        slots.append(Slot("recent", c.num, chapter_levels(c.num, c.arc), 0))
    if not reader:
        pulls = {}
        for n, ids in thread_plants(outline_text, k).items():
            pulls.setdefault(n, []).append("plants " + ", ".join(ids))
        if named:
            idx = mention_index({p: entity_terms(p) for p in entity_files()})
            for p in named:
                if p.stem == "mc":
                    continue
                last = [c.num for c in read if p.stem in idx.get(c.num, [])]
                if last:
                    pulls.setdefault(last[-1], []).append(f"last appearance of {p.stem}")
        for n in sorted(pulls, key=C.key, reverse=True):
            if n in recent_nums:
                continue
            slots.append(Slot("pull", n, chapter_levels(n, C.arc_of(n)), 0, "; ".join(pulls[n])))
    pulled = {s.num for s in slots}
    for c in reversed([c for c in read if c.arc == arc and c.num not in pulled]):
        slots.append(Slot("arc", c.num, chapter_levels(c.num, c.arc, allow_full=not reader), 1, up_fallback=not reader))
    for c in read:
        if c.num in recent_nums:
            continue
        l1, l2 = C.summary_paths(c.num, c.arc)
        if c.arc == arc and not l1.exists():
            missing.append(rel(l1))
        if not l2.exists():
            missing.append(rel(l2))
    earlier = [a for a in arcs if int(a) < int(arc)]
    gaps = []
    for a in reversed(earlier):                        # newest earlier arc first
        chs = [c for c in read if c.arc == a and c.num not in pulled]
        # A chapter with no L2 can't be read through its arc's L2 list: it gets its own slot (L1, else the full
        # chapter for drafters and checkers; readers never get a full chapter in place of a summary), and it is
        # always named in the warnings, so it never vanishes from the list unnoticed.
        for c in [c for c in chs if not C.summary_paths(c.num, a)[1].exists()]:
            gaps.append(Slot("gap", c.num, chapter_levels(c.num, a, allow_full=not reader), 1, up_fallback=not reader))
        chs = [c for c in chs if C.summary_paths(c.num, a)[1].exists()]
        l1s = [C.summary_paths(c.num, a)[0] for c in chs]
        l2s = [C.summary_paths(c.num, a)[1] for c in chs]
        if chs and not (ROOT / "summaries" / f"arc-{a}" / "_arc.md").exists():
            missing.append(f"summaries/arc-{a}/_arc.md")
        slots.append(Slot("earlier", f"arc-{a}", [("L1", [p for p in l1s if p.exists()]),
                                                  ("L2", [p for p in l2s if p.exists()])], 1, up_fallback=False))
    slots += gaps
    # 7. arc and volume summaries: last in the fill order, but cheap and the only view of a whole old arc,
    # so earlier arcs' L2s may not eat the room they need
    summaries = [ROOT / "summaries" / f"arc-{a}" / "_arc.md" for a in arcs if int(a) <= int(arc)]
    summaries = [p for p in summaries if p.exists()] + sorted((ROOT / "summaries" / "volumes").glob("v*.md"))
    reserve = sum(tokens_of(p) for p in summaries)

    # pass 1: base level in fill order; a cheaper level if it doesn't fit; a dearer one if the base is missing
    for s in slots:
        order = list(range(s.base, len(s.levels)))
        if s.up_fallback:
            order += list(range(min(s.base, len(s.levels)) - 1, -1, -1))
        for i in order:
            if used + s.cost(i) + (reserve if s.tier in ("earlier", "gap") else 0) <= budget:
                s.pick = i
                used += s.cost(i)
                break
        if s.pick is None:
            warn.append(f"{s.num}: left out ({'over budget' if s.levels else 'no summary to read it at'})")
        elif s.tier in ("arc", "gap") and not any(n in ("L1", "L2") for n, _ in s.levels):
            warn.append(f"{s.num}: has no summary, so it is listed in full (write its summaries: make_summaries.py prompt {s.num})")
        elif s.tier == "gap":
            warn.append(f"{s.num}: has no L2 summary, so it is listed at {s.levels[s.pick][0]}")
    sum_items = []
    for p in summaries:
        t = tokens_of(p)
        if used + t <= budget:
            used += t
            sum_items.append({"tier": "summary", "path": rel(p), "level": "file", "tokens": t, "note": ""})

    # pass 2: leftover budget upgrades the most recent material first
    for s in sorted([s for s in slots if s.pick], key=lambda s: (s.tier != "earlier", C.key(s.num) if s.tier != "earlier" else (int(s.num[4:]), "")), reverse=True):
        for i in range(s.pick):
            extra = s.cost(i) - s.cost(s.pick)
            if used + extra <= budget:
                used += extra
                s.pick = i
                break

    for s in slots:
        if s.pick is None:
            continue
        level, p = s.levels[s.pick]
        paths = p if isinstance(p, list) else [p]
        note = s.note
        for q in paths:
            out.append({"tier": s.tier, "path": rel(q), "level": level, "tokens": tokens_of(q), "note": note,
                        "_key": C.key(re.sub(r"\.short$", "", pathlib.Path(q).stem))})
    out += sum_items

    if reader:
        # reading order: book page, arc/volume summaries, then every chapter oldest first
        def rk(x):
            order = {"fixed": 0, "summary": 1}
            return (order.get(x["tier"], 2), x.get("_key", (0, "")))
        out.sort(key=rk)
    else:
        tier_order = {"fixed": 0, "entity": 1, "recent": 2, "pull": 3, "arc": 4, "earlier": 5, "gap": 5, "summary": 6}
        out.sort(key=lambda x: (tier_order[x["tier"]], x.get("_key", (0, ""))))
    for x in out:
        x.pop("_key", None)
    missing = sorted(set(missing))
    warn = group_warnings(warn)
    return {"chapter": num, "role": role, "arc": arc, "budget": budget, "tokens": used, "items": out,
            "warnings": warn, "missing_summaries": missing}


BUNDLES = ROOT / ".cache" / "context"
PACK_MIN = 6      # a run of this many summary files or more is packed into one file


def bundle_text(items):
    """The files of `items` as one text, each under a '===== path =====' header, in order."""
    parts = []
    for x in items:
        p = ROOT / x["path"]
        body = p.read_text(encoding="utf-8") if p.exists() else "(missing)"
        parts.append(f"===== {x['path']} [{x['level']}] =====\n{body.rstrip()}\n")
    return "\n".join(parts)


def pack(r):
    """Replace each run of PACK_MIN+ consecutive summary items (L1/L2) with one bundle file in .cache/context/,
    so an agent at chapter 1000 reads a handful of files, not a thousand. Order and content are unchanged."""
    out, run, nb = [], [], 0

    def flush():
        nonlocal run, nb
        if len(run) >= PACK_MIN:
            nb += 1
            BUNDLES.mkdir(parents=True, exist_ok=True)
            f = BUNDLES / f"{r['chapter']}-{r['role']}-{nb}.md"
            text = bundle_text(run)
            tmp = f.with_suffix(f".{os.getpid()}.tmp")
            tmp.write_text(text, encoding="utf-8")
            os.replace(tmp, f)
            levels = sorted({x["level"] for x in run})
            out.append({"tier": run[0]["tier"], "path": rel(f), "level": "+".join(levels),
                        "tokens": sum(x["tokens"] for x in run),
                        "note": f"{len(run)} summaries in one file ({run[0]['path']} ... {run[-1]['path']}); "
                                f"read all of it, in parts if it is long"})
        else:
            out.extend(run)
        run = []

    for x in r["items"]:
        if x["level"] in ("L1", "L2"):
            run.append(x)
        else:
            flush()
            out.append(x)
    flush()
    return dict(r, items=out)


def group_warnings(warn):
    """Per-chapter warnings of the same kind become one line (at chapter 1000 there can be hundreds)."""
    kinds = [(r"^(\S+): has no summary, so it is listed in full", "no summary, listed in full instead (write them: make_summaries.py missing)"),
             (r"^(\S+): has no L2 summary, so it is listed at (\S+)$", "no L2 summary, listed at L1 or in full"),
             (r"^(\S+): left out \(no summary to read it at\)$", "left out: no summary to read it at (write them: make_summaries.py missing)"),
             (r"^(\S+): left out \(over budget\)$", "left out: over budget")]
    groups, out = {}, []
    for w in warn:
        for i, (rx, _) in enumerate(kinds):
            m = re.match(rx, w)
            if m:
                if i not in groups:
                    groups[i] = []
                    out.append(i)
                groups[i].append(m.group(1))
                break
        else:
            out.append(w)
    res = []
    for x in out:
        if isinstance(x, int):
            nums = sorted(groups[x], key=lambda n: (0, C.key(n)) if not n.startswith("arc-") else (1, (int(n[4:]), "")))
            res.append(f"{len(nums)} chapter(s) {kinds[x][1]}: " + ", ".join(nums))
        else:
            res.append(x)
    return res


def main(argv=None):
    import signal
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)      # `| head` is fine
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("num")
    ap.add_argument("--role", default="drafter", choices=sorted(FIXED))
    ap.add_argument("--budget", type=int, default=200_000)
    ap.add_argument("--deep", action="store_true", help="600k budget")
    ap.add_argument("--full", type=int, help="recent chapters in full (default 10; reader 5)")
    ap.add_argument("--arc", help="the chapter's arc, for the first chapter of a new arc (else: its folder, the outline's 'Arc: NN' line, or the arc before it)")
    ap.add_argument("--format", default="list", choices=["list", "paths", "json", "brief", "bundle"],
                    help="bundle: the whole reading list as one text on stdout")
    ap.add_argument("--no-pack", action="store_true",
                    help="list/brief/paths: list every summary file on its own line (default: long runs are packed into one file)")
    a = ap.parse_args(argv)
    budget = 600_000 if a.deep else a.budget
    r = build(a.num, a.role, budget, a.full, a.arc)
    if a.format == "bundle":
        sys.stdout.write(bundle_text(r["items"]))
        return
    if a.format in ("list", "brief", "paths") and not a.no_pack:
        r = pack(r)
    if a.format == "json":
        print(json.dumps(r, indent=1))
        return
    if a.format == "paths":
        print("\n".join(x["path"] for x in r["items"]))
        return
    if a.format == "brief":
        print(", ".join(x["path"] + (f" ({x['note']})" if x["note"] else "") for x in r["items"]))
        return
    print(f"# reading list: chapter {r['chapter']}, role {r['role']}, arc {r['arc']}: "
          f"~{r['tokens']:,} of {r['budget']:,} tokens. Read in this order; read nothing else"
          f"{' (no plot, bible, outline or state files)' if a.role == 'reader' else ''}.")
    for x in r["items"]:
        note = f"  -- {x['note']}" if x["note"] else ""
        print(f"{x['path']}\t[{x['tier']}, {x['level']}, ~{x['tokens']:,} tok]{note}")
    for w in r["warnings"]:
        print(f"# WARNING: {w}")
    if r["missing_summaries"]:
        print(f"# missing summaries ({len(r['missing_summaries'])}; write them: python3 tools/make_summaries.py missing): "
              + ", ".join(r["missing_summaries"][:20]) + (" ..." if len(r["missing_summaries"]) > 20 else ""))


if __name__ == "__main__":
    main()
