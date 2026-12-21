"""Run lint on every rejected line in tests/rejected_lines.txt and list the ones it misses; then check that
system text in the house format (tools/sysfmt.py) is exempt from the prose rules and that system text in the
wrong shape fails lint (exit 1, "SYSTEM FORMAT").

Usage: python3 tools/test_lint.py     (exit 1 if lint misses a line or a system-format check is wrong)
Lines tagged [hunter] are expected to be caught by the hunter agents, not lint; they are listed separately.
"""
import pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "game"))
import engine as E  # noqa: E402
import samples  # noqa: E402


def lint(text):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(text)
    return subprocess.run([sys.executable, str(ROOT / "tools" / "lint_chapter.py"), f.name], capture_output=True, text=True)


lines = [l for l in (ROOT / "tests" / "rejected_lines.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
missed, hunter = [], []
for l in lines:
    if l.startswith("[hunter]"):
        hunter.append(l[8:].strip()); continue
    out = lint(l + "\n").stdout
    if not any(":1:" in x or ":0:" in x for x in out.splitlines()):
        missed.append(l)
print(f"lint lines: {len(lines)-len(hunter)}, missed by lint: {len(missed)}")
for m in missed: print("  MISSED:", m)
print(f"hunter-only lines: {len(hunter)} (checked by hunter calibration)")

# System text: the engine's own output is clean and exempt; the wrong shapes fail.
bad = []
plan = samples.planned_ch01_11()
w = E.replay(plan, E.Data(), upto=E.index_after_chapter(plan, "0011"))
good = ("He woke, and it was there.\n\n" + E.render_sheet(w) + "\n\nHe read it twice.\n\n【Bite Lv. 2】\n\n"
        "He let it go.\n\n" + E.render_sheet(w, only=["Strength", "Toughness"]) + "\n\nThen he got up.\n")
r = lint(good)
if r.returncode != 0 or "0 hit(s)" not in r.stdout:
    bad.append("a clean chapter with engine sheets and a notice got lint hits:\n" + r.stdout)
for text, words in (("x\n\n[EXP +0.80]\n", "wrong brackets"), ("x\n\n━━━━━━━━━━━━━━\nStrength: 340\n━━━━━━━━━━━━━━\n", "old format"),
                    ("x\n\n━━━━━━━━━━━━━━\nStrength: 3.4\n━━━━━━━━━━━━━━\n", "exactly two decimals"),
                    ("x\n\n【EXP +80】\n", "old format"),
                    ("x\n\n━━━━━━━━━━━━━━\nName:\n━━━━━━━━━━━━━━\n", "empty field shows --"),
                    ("x\n\nStrength: 3.40\n", "outside a window")):
    r = lint(text)
    if r.returncode != 1 or "SYSTEM FORMAT" not in r.stdout or words not in r.stdout:
        bad.append(f"lint should fail {text!r} with '{words}':\n{r.stdout}")
print(f"system-format checks: {'ok' if not bad else 'FAILED'}")
for b in bad: print("  " + b)
sys.exit(1 if missed or bad else 0)
