"""Write exports/NNNN.numbered.txt: the chapter with paragraph numbers, so the author can flag lines as "P14".

Usage: python3 tools/number_paragraphs.py chapters/arc-01/0002.md
"""
import pathlib, sys
src = pathlib.Path(sys.argv[1])
paras = [p.strip() for p in src.read_text(encoding="utf-8").split("\n\n") if p.strip() and not p.startswith("#")]
out, n = [], 0
for p in paras:
    if p == "---":
        out.append("***"); continue
    n += 1
    out.append(f"P{n}: {p.replace('*', '')}")
dst = src.parent.parent.parent / "exports" / f"{src.stem}.numbered.txt"
dst.write_text("\n\n".join(out) + "\n", encoding="utf-8")
print(dst)
