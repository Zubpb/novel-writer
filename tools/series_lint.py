"""Mechanical repetition evidence across chapters, for the series check.

Counts paragraph openers, thought lines, swears and 4-word phrases in a chapter that also appear
in the previous three chapters.
Usage: python3 tools/series_lint.py chapters/arc-01/NNNN.md
"""
import collections, pathlib, re, sys

def words(t): return re.findall(r"[a-z']+", t.lower())

def main():
    p = pathlib.Path(sys.argv[1]); n = int(p.stem[:4])
    prev = [p.parent / f"{k:04d}.md" for k in range(n - 3, n) if k >= 1 and (p.parent / f"{k:04d}.md").exists()]
    cur = p.read_text(encoding="utf-8")
    def grams(t, k=4):
        w = words(t); return collections.Counter(" ".join(w[i:i+k]) for i in range(len(w) - k + 1))
    def openers(t): return collections.Counter(" ".join(words(par)[:2]) for par in t.split("\n\n") if words(par))
    def thoughts(t): return re.findall(r"^\*([^*\n]+)\*\s*$", t, re.M)
    common = {"he had been","he didn't","and he","of the","in the","on the"}
    cg, co = grams(cur), openers(cur)
    for q in prev:
        t = q.read_text(encoding="utf-8"); pg, po = grams(t), openers(t)
        shared = [(g, cg[g], pg[g]) for g in cg if g in pg and not set(g.split()) <= {"the","a","and","he","his","of","to","it","was","in","on","at","had","that"}]
        shared.sort(key=lambda x: -(x[1] + x[2]))
        print(f"== vs {q.stem}: shared 4-word phrases (this/that): " + "; ".join(f"'{g}' {a}/{b}" for g, a, b in shared[:15]))
        print(f"   shared paragraph openers used 2+ times here: " + "; ".join(f"'{o}' {c}" for o, c in co.most_common() if c >= 2 and o in po and o not in common))
    th = thoughts(cur)
    print(f"== thoughts in {p.stem}: {len(th)}: " + " | ".join(th))
    sw = collections.Counter(w for w in words(cur) if w in {"shit","fuck","damn","hell","crap","bloody"})
    print(f"== swears: {dict(sw)}")

if __name__ == "__main__":
    main()
