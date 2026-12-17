"""Chapter and arc summaries: find what's missing, check the formats, print the brief for the agent that writes them.

The summaries are what lets the context loader (tools/context.py) work at chapter 1000: older chapters are
read at L1 or L2, not in full. An agent writes them from the final chapter text (write-chapter bookkeeping,
chapter.js does it); this script never writes summary text itself.

Files (summaries/arc-NN/):
  NNNN.md        L1: about 400 words (300-700), key lines quoted.
                 Line 1: "# NNNN: <chapter title>". Plain past-tense retelling of what happens, in order,
                 with at least one line quoted from the chapter ("..." or a > quote).
  NNNN.short.md  L2: a fact block plus 2-3 sentences, under 250 words.
                 Line 1: "# NNNN short: <chapter title>". Then these fact lines, each "- Key: value"
                 ("none" is a value): Place, Time, Body, Items, New facts. Optional: Threads, People.
                 Then a blank line and 2-3 plain sentences (at most 4, at most 120 words).
  _arc.md        written when an arc ends (a later arc has chapters, or the arc is tagged end-arc-NN):
                 Line 1: "# Arc NN: <name>", 300-1500 words, written from the chapters' L1s, not the plan.
Volume summaries (summaries/volumes/vNN.md) are written the same way at a volume's end.

Usage:
  python3 tools/make_summaries.py missing [--upto NNNN]   list chapters without L1/L2 and ended arcs without _arc.md (exit 1 if any)
  python3 tools/make_summaries.py check [NNNN ...]        check the format of the given (default: every) summary (exit 1 on a problem)
  python3 tools/make_summaries.py prompt NNNN             the brief for the agent that writes NNNN's L1 and L2
  python3 tools/make_summaries.py prompt-arc NN           the brief for the agent that writes arc NN's _arc.md
"""
import argparse
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chapters as C  # noqa: E402

ROOT = C.ROOT
FACTS = ["Place", "Time", "Body", "Items", "New facts"]
OPTIONAL = ["Threads", "People"]


def words(t):
    return len(re.findall(r"\S+", t))


def ended_arcs():
    """Arcs that have ended: a later arc has chapters, or a git tag end-arc-NN exists."""
    arcs = list(C.arcs())
    out = set(arcs[:-1])
    try:
        tags = subprocess.run(["git", "-C", str(ROOT), "tag", "--list", "end-arc-*"], capture_output=True, text=True).stdout
        out |= {C.norm_arc(t[len("end-arc-"):]) for t in tags.split() if t[len("end-arc-"):].isdigit()}
    except OSError:
        pass
    return sorted(out & set(arcs), key=int)


def missing(upto=None):
    out = []
    for c in C.all_chapters():
        if upto and C.key(c.num) > C.key(upto):
            break
        l1, l2 = C.summary_paths(c.num, c.arc)
        for p in (l1, l2):
            if not p.exists():
                out.append(p)
    for a in ended_arcs():
        if upto:
            chs = C.in_arc(a)
            # Only arcs that are over by chapter `upto`: its last chapter is at or before it.
            if not chs or C.key(chs[-1].num) > C.key(upto):
                continue
        p = ROOT / "summaries" / f"arc-{a}" / "_arc.md"
        if not p.exists():
            out.append(p)
    return out


def check_l1(p, num):
    t = p.read_text(encoding="utf-8")
    bad = []
    first = t.splitlines()[0] if t.strip() else ""
    if not re.match(rf"^# {re.escape(num)}: \S", first):
        bad.append(f"line 1 must be '# {num}: <title>' (is {first[:60]!r})")
    n = words(t)
    if not 300 <= n <= 700:
        bad.append(f"{n} words; L1 is 300-700 (about 400)")
    if not re.search(r"[\"“”]|^>", t, re.M):
        bad.append("no quoted line from the chapter")
    ch = C.find(num)
    if ch and words(t) > 0.6 * words(ch.read_text(encoding="utf-8")):
        bad.append("too close to the chapter's own length: summarise, don't copy")
    return bad


def check_l2(p, num):
    t = p.read_text(encoding="utf-8")
    lines = t.splitlines()
    bad = []
    if not lines or not re.match(rf"^# {re.escape(num)} short: \S", lines[0]):
        bad.append(f"line 1 must be '# {num} short: <title>'")
    keys = {}
    prose = []
    for line in lines[1:]:
        m = re.match(r"^\s*[-*]\s*\**([A-Za-z ]+?)\**\s*:\s*\**\s*(.*)$", line)
        if m and m.group(1).strip().title() in [k.title() for k in FACTS + OPTIONAL]:
            keys[m.group(1).strip().title()] = m.group(2).strip()
        elif line.strip():
            prose.append(line.strip())
    for k in FACTS:
        if k.title() not in keys:
            bad.append(f"fact line '- {k}: ...' missing")
        elif not keys[k.title()]:
            bad.append(f"fact line '{k}' is empty (write 'none')")
    text = " ".join(prose)
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if not prose:
        bad.append("no 2-3 sentence summary after the fact block")
    elif len(sentences) > 4 or words(text) > 120:
        bad.append(f"summary part is {len(sentences)} sentences / {words(text)} words; keep it to 2-3 sentences, under 120 words")
    if words(t) > 250:
        bad.append(f"{words(t)} words; L2 is under 250")
    return bad


def check_arc(p, arc):
    t = p.read_text(encoding="utf-8")
    bad = []
    first = t.splitlines()[0] if t.strip() else ""
    if not re.match(rf"^# Arc {int(arc)}\b|^# Arc {arc}\b", first):
        bad.append(f"line 1 must be '# Arc {arc}: <name>'")
    n = words(t)
    if not 300 <= n <= 1500:
        bad.append(f"{n} words; an arc summary is 300-1500")
    return bad


def check(nums=None):
    problems = []
    targets = [C.norm(n) for n in nums] if nums else [c.num for c in C.all_chapters()]
    for n in targets:
        arc = C.arc_of(n)
        l1, l2 = C.summary_paths(n, arc)
        if l1.exists():
            problems += [f"{C.rel(l1)}: {b}" for b in check_l1(l1, n)]
        if l2.exists():
            problems += [f"{C.rel(l2)}: {b}" for b in check_l2(l2, n)]
    if not nums:
        for d in sorted((ROOT / "summaries").glob("arc-*")):
            p = d / "_arc.md"
            if p.exists():
                problems += [f"{C.rel(p)}: {b}" for b in check_arc(p, d.name[4:])]
            for f in d.glob("*.md"):
                stem = f.name[:-len(".short.md")] if f.name.endswith(".short.md") else f.stem
                if stem != "_arc" and not C.find(stem):
                    problems.append(f"{C.rel(f)}: no chapter {stem} (stale or misplaced summary)")
                elif stem != "_arc" and C.arc_of(stem) != d.name[4:]:
                    problems.append(f"{C.rel(f)}: chapter {stem} is in arc {C.arc_of(stem)}, not {d.name[4:]}")
    return problems


def prompt(num):
    n = C.norm(num)
    ch = C.find(n)
    if not ch:
        sys.exit(f"no chapter {n}")
    l1, l2 = C.summary_paths(n)
    before = C.previous(n, 1)
    if not before:
        prev = "none (this is the first chapter)"
    else:
        have = [C.rel(p) for p in C.summary_paths(before[0].num) if p.exists()]
        if have:
            prev = ", ".join(have)
        else:
            prev = (f"MISSING: chapter {before[0].num} has no summaries yet; read {C.rel(before[0].path)} instead "
                    f"(and its summaries should be written first: make_summaries.py prompt {before[0].num})")
    return f"""Write the summaries of chapter {n} from its final text, {C.rel(ch)} (read it in full; nothing else is needed
except the summaries of the chapter before it, for continuity of names: {prev}).
Summarise only what is on the page: no plans, no secrets the chapter doesn't show, no judgement of the writing.
Use the names exactly as bible/glossary.md spells them. Plain words, past tense.

1. {C.rel(l1)} (L1): line 1 "# {n}: <the chapter's title>", then about 400 words (300-700) retelling what happens in
   order: where he is, what he wants, what he does, what goes wrong, what changed by the end (body, knowledge,
   items, system lines exactly as shown). Quote the key lines (at least one) word for word in "...".
2. {C.rel(l2)} (L2): line 1 "# {n} short: <title>", then the fact block, one line each:
   - Place: ...
   - Time: ... (in-story day and time of day)
   - Body: ... (injuries, hunger, stage, anything changed)
   - Items: ... (what he has and where; "none")
   - New facts: ... (anything the reader learned for the first time; "none")
   optional "- Threads: ..." and "- People: ...", then a blank line and 2-3 plain sentences (under 120 words).
Then run: python3 tools/make_summaries.py check {n} and fix anything it lists."""


def prompt_arc(arc):
    a = C.norm_arc(arc)
    chs = C.in_arc(a)
    return f"""Write summaries/arc-{a}/_arc.md, the summary of arc {a} (chapters {chs[0].num}-{chs[-1].num}), from what was
actually written: read the L1 summaries summaries/arc-{a}/NNNN.md of every chapter in the arc, in order
(python3 tools/chapters.py list --arc {a} lists them), and the arc's last chapter in full, {C.rel(chs[-1].path)}.
Not from the plan. Line 1 "# Arc {a}: <name>", then 300-1500 words: how he starts and ends the arc (body, stage, skills,
items, what he knows and believes), the main events in order with chapter numbers, the people met and where each
relationship stands, threads planted and paid off (IDs from plot/threads-open.md / threads-closed.md), and the
key lines quoted. Then run: python3 tools/make_summaries.py check"""


def main(argv=None):
    import signal
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("missing"); p.add_argument("--upto")
    p = sub.add_parser("check"); p.add_argument("nums", nargs="*")
    p = sub.add_parser("prompt"); p.add_argument("num")
    p = sub.add_parser("prompt-arc"); p.add_argument("arc")
    a = ap.parse_args(argv)
    if a.cmd == "missing":
        m = missing(a.upto)
        for p in m:
            print(C.rel(p))
        print(f"# {len(m)} summary file(s) missing" if m else "# no summaries missing", file=sys.stderr)
        sys.exit(1 if m else 0)
    elif a.cmd == "check":
        probs = check(a.nums)
        for x in probs:
            print(x)
        print(f"# {len(probs)} problem(s)" if probs else "# summaries ok", file=sys.stderr)
        sys.exit(1 if probs else 0)
    elif a.cmd == "prompt":
        print(prompt(a.num))
    elif a.cmd == "prompt-arc":
        print(prompt_arc(a.arc))


if __name__ == "__main__":
    main()
