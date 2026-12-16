"""Run lint on every rejected line in tests/rejected_lines.txt and list the ones it misses.

Usage: python3 tools/test_lint.py
Lines tagged [hunter] are expected to be caught by the hunter agents, not lint; they are listed separately.
"""
import pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
lines = [l for l in (ROOT / "tests" / "rejected_lines.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
missed, hunter = [], []
for l in lines:
    if l.startswith("[hunter]"):
        hunter.append(l[8:].strip()); continue
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(l + "\n")
    out = subprocess.run([sys.executable, str(ROOT / "tools" / "lint_chapter.py"), f.name], capture_output=True, text=True).stdout
    if not any(":1:" in x or ":0:" in x for x in out.splitlines()):
        missed.append(l)
print(f"lint lines: {len(lines)-len(hunter)}, missed by lint: {len(missed)}")
for m in missed: print("  MISSED:", m)
print(f"hunter-only lines: {len(hunter)} (checked by hunter calibration)")
