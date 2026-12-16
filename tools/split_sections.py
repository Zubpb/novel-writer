"""Print one section of a chapter (sections are split by '---' lines), numbered from 1.

Usage:
  python3 tools/split_sections.py chapters/arc-01/0002.md        # list sections with first words
  python3 tools/split_sections.py chapters/arc-01/0002.md 3      # print section 3 in full
"""
import pathlib
import sys

text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
lines = text.split("\n")
if lines and lines[0].startswith("# "):
    lines = lines[1:]
sections = [s.strip() for s in "\n".join(lines).split("\n---\n")]

if len(sys.argv) < 3:
    for i, s in enumerate(sections, 1):
        print(f"{i}: {s[:70]!r}... ({len(s.split())} words)")
else:
    n = int(sys.argv[2])
    print(f"=== SECTION {n} of {len(sections)} ===")
    print(sections[n - 1])
