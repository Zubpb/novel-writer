"""Chapter resolver: find any chapter by number, in any arc folder, in reading order.

Chapters live in chapters/arc-NN/NNNN.md (4-digit global numbers, never renumbered; inserts like 0154a
sort after 0154 and before 0155). Every tool that needs "the previous chapters", "which arc" or "the
chapter file for 0154" uses this, so nothing assumes arc-01 or reads every chapter.

Library:
  import chapters as C
  C.norm("4") -> "0004";  C.key("0154a") -> (154, "a")
  C.all_chapters() -> [Chapter(num, arc, path)] in reading order (cached per run)
  C.find("0154a") -> Path or None;  C.resolve("4" | "0004" | "chapters/arc-01/0004.md") -> Path or None
  C.arc_of("0154") -> "02" (folder of the chapter; for an unwritten one: the outline's "Arc: NN" line,
                     else the arc of the last chapter before it, else "01")
  C.previous("0154", k=3) -> the k chapters before it, across arc boundaries, oldest first
  C.upto("0154", inclusive=True) -> every chapter up to it;  C.in_arc("02") -> that arc's chapters
  C.path_for("0154", arc=None) -> where the chapter file is or will be
  C.summary_paths("0154") -> (L1 path, L2 path)

CLI (python3 tools/chapters.py ...):
  find NUM                 the chapter's path (exit 1 if it doesn't exist)
  path NUM [--arc NN]      where the chapter is or will be written
  arc NUM                  its arc number (NN)
  list [--arc NN] [--from NUM] [--to NUM]   chapters in reading order: num, arc, path
  prev NUM [-k 3]          the K chapters before NUM (paths, oldest first), across arcs
  next                     the number after the last written chapter
  arcs                     every arc with its first and last chapter and count
  info NUM [-k 3]          JSON: num, arc, path, exists, prev (paths), first/last of its arc, summaries
"""
import argparse
import functools
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHAPTERS = ROOT / "chapters"
OUTLINES = ROOT / "outlines"
SUMMARIES = ROOT / "summaries"
NUM_RE = re.compile(r"^(\d+)([a-z]*)$")
ARC_DIR_RE = re.compile(r"^arc-(\d+)$")


class Chapter(tuple):
    """(num, arc, path): num '0154a', arc '02', path Path."""
    __slots__ = ()

    def __new__(cls, num, arc, path):
        return tuple.__new__(cls, (num, arc, path))

    num = property(lambda s: s[0])
    arc = property(lambda s: s[1])
    path = property(lambda s: s[2])


def norm(num):
    """'4' -> '0004', '154a' -> '0154a', 'chapters/arc-01/0004.md' -> '0004'."""
    s = str(num).strip()
    if s.endswith(".md") or "/" in s:
        s = pathlib.Path(s).name
        s = re.sub(r"(\.short)?\.md$", "", s)
    m = NUM_RE.match(s)
    if not m:
        raise ValueError(f"not a chapter number: {num!r}")
    return m.group(1).zfill(4) + m.group(2)


def key(num):
    """Sort key: 0154 < 0154a < 0154b < 0155 < 10000."""
    m = NUM_RE.match(norm(num))
    return (int(m.group(1)), m.group(2))


def arc_key(arc):
    return int(str(arc))


def norm_arc(arc):
    return str(int(str(arc).replace("arc-", ""))).zfill(2)


@functools.lru_cache(maxsize=1)
def _scan():
    out = []
    if CHAPTERS.exists():
        for d in CHAPTERS.iterdir():
            m = ARC_DIR_RE.match(d.name)
            if not (d.is_dir() and m):
                continue
            for f in d.glob("*.md"):
                if NUM_RE.match(f.stem):
                    out.append(Chapter(norm(f.stem), m.group(1), f))
    out.sort(key=lambda c: key(c.num))
    seen = {}
    for c in out:
        if c.num in seen:
            raise SystemExit(f"chapter {c.num} exists twice: {seen[c.num]} and {c.path}")
        seen[c.num] = c.path
    return tuple(out)


def refresh():
    _scan.cache_clear()


def all_chapters():
    return list(_scan())


def find(num):
    n = norm(num)
    for c in _scan():
        if c.num == n:
            return c.path
    return None


def resolve(arg):
    """A chapter number or a path -> the chapter's Path (None if it doesn't exist)."""
    p = pathlib.Path(str(arg))
    if str(arg).endswith(".md") and p.exists():
        return p
    try:
        return find(arg)
    except ValueError:
        return None


def _outline_arc(n):
    f = OUTLINES / f"{n}.md"
    if not f.exists():
        return None
    for line in f.read_text(encoding="utf-8").splitlines()[:20]:
        m = re.match(r"^[\s*_>-]*arc[\s*_]*:[\s*_]*(?:arc-)?(\d+)", line, re.I)
        if m:
            return m.group(1).zfill(2)
    return None


def arc_of(num):
    n = norm(num)
    for c in _scan():
        if c.num == n:
            return c.arc
    a = _outline_arc(n)
    if a:
        return a
    before = [c for c in _scan() if key(c.num) < key(n)]
    return before[-1].arc if before else "01"


def path_for(num, arc=None):
    n = norm(num)
    p = find(n)
    if p and arc is None:
        return p
    return CHAPTERS / f"arc-{norm_arc(arc) if arc else arc_of(n)}" / f"{n}.md"


def previous(num, k=3):
    kk = key(num)
    before = [c for c in _scan() if key(c.num) < kk]
    return before[-k:] if k else before


def upto(num, inclusive=True):
    kk = key(num)
    return [c for c in _scan() if key(c.num) < kk or (inclusive and key(c.num) == kk)]


def in_arc(arc):
    a = norm_arc(arc)
    return [c for c in _scan() if c.arc == a]


def arcs():
    """{arc: [chapters]} in arc order."""
    out = {}
    for c in _scan():
        out.setdefault(c.arc, []).append(c)
    return dict(sorted(out.items(), key=lambda kv: arc_key(kv[0])))


def next_number():
    ch = _scan()
    if not ch:
        return "0001"
    return str(key(ch[-1].num)[0] + 1).zfill(4)


def summary_paths(num, arc=None):
    n = norm(num)
    d = SUMMARIES / f"arc-{norm_arc(arc) if arc else arc_of(n)}"
    return d / f"{n}.md", d / f"{n}.short.md"


def rel(p):
    try:
        return str(pathlib.Path(p).resolve().relative_to(ROOT))
    except ValueError:
        return str(p)


def main(argv=None):
    import signal
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    ap = argparse.ArgumentParser(description="Find chapters across arcs (see the module docstring).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("find", "arc"):
        sub.add_parser(name).add_argument("num")
    p = sub.add_parser("path"); p.add_argument("num"); p.add_argument("--arc")
    p = sub.add_parser("list"); p.add_argument("--arc"); p.add_argument("--from", dest="frm"); p.add_argument("--to")
    p = sub.add_parser("prev"); p.add_argument("num"); p.add_argument("-k", type=int, default=3)
    sub.add_parser("next")
    sub.add_parser("arcs")
    p = sub.add_parser("info"); p.add_argument("num"); p.add_argument("-k", type=int, default=3)
    a = ap.parse_args(argv)
    if a.cmd == "find":
        p = find(a.num)
        if not p:
            sys.exit(f"no chapter {norm(a.num)} in chapters/arc-*/")
        print(rel(p))
    elif a.cmd == "path":
        print(rel(path_for(a.num, a.arc)))
    elif a.cmd == "arc":
        print(arc_of(a.num))
    elif a.cmd == "list":
        for c in (in_arc(a.arc) if a.arc else all_chapters()):
            if a.frm and key(c.num) < key(a.frm):
                continue
            if a.to and key(c.num) > key(a.to):
                continue
            print(f"{c.num}\tarc-{c.arc}\t{rel(c.path)}")
    elif a.cmd == "prev":
        for c in previous(a.num, a.k):
            print(rel(c.path))
    elif a.cmd == "next":
        print(next_number())
    elif a.cmd == "arcs":
        for arc, cs in arcs().items():
            print(f"arc-{arc}\t{cs[0].num}-{cs[-1].num}\t{len(cs)} chapters")
    elif a.cmd == "info":
        n = norm(a.num)
        arc = arc_of(n)
        cs = in_arc(arc)
        l1, l2 = summary_paths(n, arc)
        print(json.dumps({
            "num": n, "arc": arc, "path": rel(path_for(n)), "exists": find(n) is not None,
            "prev": [rel(c.path) for c in previous(n, a.k)],
            "arc_first": cs[0].num if cs else None, "arc_last": cs[-1].num if cs else None,
            "summary": rel(l1), "summary_short": rel(l2),
        }, indent=1))


if __name__ == "__main__":
    main()
