"""Check every system-sheet number in a chapter against tools/stats.py (the "numbers from scripts" rule).

A sheet line in the chapter looks like "Strength: 2.70" or "Growth: 1,268" (any markup around it is ignored).
Each number must match his sheet after some prefix of the event log that ends inside this chapter
(so a sheet shown mid-chapter, between two meals, also matches). Fields the system can't read must
show exactly what stats.UNREAD says. In a chapter where he molts, a stat line may be shown blank
(the system can't read him while his body changes).

Usage: python3 tools/check_numbers.py chapters/arc-01/NNNN.md   (exit 1 on a mismatch)
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import stats as S

def main():
    path = pathlib.Path(sys.argv[1]); num = path.stem[:4]
    text = path.read_text(encoding="utf-8")
    pat = re.compile(r"^[\s>*_‘'\"]*(" + "|".join(S.STATS + [S.COUNTER] + list(S.UNREAD)) + r")[ \t]*:[ \t]*([^*_’'\"\n]*)", re.M)
    found = [(m.group(1), m.group(2).strip()) for m in pat.finditer(text)]
    if not found:
        print(f"numbers: no system sheet in {num}; nothing to check"); return
    events = S.load()
    states = []
    for k in range(len(events) + 1):
        pre = events[:k]
        if not pre or pre[-1]["chapter"] > num: continue
        if k < len(events) and events[k]["chapter"] < num: continue  # prefix must end in this chapter or be the last before it
        st, _ = S.run(pre)
        if st: states.append(st)
    if not states:
        st, _ = S.run(events, num); states = [st] if st else []
    molts_here = any(m for e, _, m in S.run(events, num)[1] if e["chapter"] == num)
    bad = []
    for field, val in found:
        if field in S.UNREAD:
            if val != S.UNREAD[field]: bad.append(f"{field}: chapter shows {val!r}, system shows {S.UNREAD[field]!r}")
            continue
        if field == S.COUNTER:
            ok = {S.fmt_growth(st.growth) for st in states}
        elif val == "" and molts_here:
            continue
        else:
            ok = {f"{st.stats[field]:.2f}" for st in states}
        if val not in ok: bad.append(f"{field}: chapter shows {val}, stats.py allows {sorted(ok)} (log the chapter's meals/kills in state/arc-01.json first)")
    if bad:
        print("numbers: MISMATCH\n" + "\n".join("  - " + b for b in bad)); sys.exit(1)
    print(f"numbers: {len(found)} sheet values in {num} all match tools/stats.py")

if __name__ == "__main__":
    main()
