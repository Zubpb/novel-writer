"""Write exports/NNNN.numbered.txt: the chapter with paragraph numbers, so the author can flag lines as "P14".

Usage: python3 tools/number_paragraphs.py chapters/arc-NN/NNNN.md   (or just the number)
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chapters as C  # noqa: E402
if len(sys.argv) != 2:
    sys.exit(__doc__)
src = C.resolve(sys.argv[1])
if src is None:
    sys.exit(f"no chapter {sys.argv[1]} in chapters/arc-*/")
paras = [p.strip() for p in src.read_text(encoding="utf-8").split("\n\n") if p.strip() and not p.startswith("#")]
out, n = [], 0
for p in paras:
    if p == "---":
        out.append("***"); continue
    n += 1
    out.append(f"P{n}: {p.replace('*', '')}")
(C.ROOT / "exports").mkdir(exist_ok=True)
dst = C.ROOT / "exports" / f"{src.stem}.numbered.txt"
dst.write_text("\n\n".join(out) + "\n", encoding="utf-8")
print(dst)
