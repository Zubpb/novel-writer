"""Print one section of a chapter (sections are split by '---' lines), numbered from 1.

Usage:
  python3 tools/split_sections.py chapters/arc-01/0002.md        # list sections with first words
  python3 tools/split_sections.py 0002 3                         # print section 3 in full (number or path)
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chapters as C  # noqa: E402

if len(sys.argv) < 2:
    sys.exit(__doc__)
path = C.resolve(sys.argv[1])
if path is None:
    sys.exit(f"no chapter {sys.argv[1]!r} (give chapters/arc-NN/NNNN.md or a number like 0154)")
try:
    text = pathlib.Path(path).read_text(encoding="utf-8")
except UnicodeDecodeError as e:
    sys.exit(f"{path}: not valid UTF-8 ({e})")
lines = text.split("\n")
if lines and lines[0].startswith("# "):
    lines = lines[1:]
sections = [s.strip() for s in "\n".join(lines).split("\n---\n")]

if len(sys.argv) < 3:
    for i, s in enumerate(sections, 1):
        print(f"{i}: {s[:70]!r}... ({len(s.split())} words)")
else:
    try:
        n = int(sys.argv[2])
    except ValueError:
        sys.exit(f"section must be a number, not {sys.argv[2]!r}")
    if not 1 <= n <= len(sections):
        sys.exit(f"{C.rel(path)} has {len(sections)} section(s); there is no section {n}")
    print(f"=== SECTION {n} of {len(sections)} ===")
    print(sections[n - 1])
