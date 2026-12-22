"""Review gate: a chapter is exported and sent only after the checkers have read it and its numbers match the engine.

Reports live in reviews/NNNN/<step>.md. luke, blind-luke, lore and reader are written by the checkers on the first
draft (tools/workflows/chapter.js); numbers is a script and must have run on the exact final text.

Usage (<chapter> is a path or a number such as 0154 or 154a):
  python3 tools/review_gate.py record <chapter> <step> <report-file>
  python3 tools/review_gate.py numbers <chapter>     run check_numbers.py and record it
  python3 tools/review_gate.py check <chapter>       exit 0 if the gate passes
  python3 tools/review_gate.py hook                  PreToolUse hook (reads JSON on stdin)
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import chapters as C  # noqa: E402
ANY_VERSION = ["luke", "blind-luke", "lore", "reader"]   # read the first draft; the writer then fixes it once
CURRENT_VERSION = ["numbers"]                             # script, on the final text
FROM_CHAPTER = {}
STEPS = ANY_VERSION + CURRENT_VERSION


def required(path):
    m = re.match(r"(\d+)", number(path))
    n = int(m.group(1)) if m else 0
    return [s for s in STEPS if n >= FROM_CHAPTER.get(s, 0)]


def chapter_hash(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def number(path):
    return pathlib.Path(path).stem


def review_dir(path):
    return ROOT / "reviews" / number(path)


def record(path, step, text):
    if step not in STEPS:
        sys.exit(f"unknown step {step!r}; steps are {STEPS}")
    if step in CURRENT_VERSION and step not in ("numbers",):
        first = text.strip().split("\n", 1)[0].strip()
        if first != f"chapter-sha256: {chapter_hash(path)}":
            sys.exit(f"{step}: the report's first line must be 'chapter-sha256: {chapter_hash(path)}' (the agent checks the current text and writes it); this report was run on another version or has no hash line")
        text = text.strip().split("\n", 1)[1] if "\n" in text.strip() else ""
    if len(text.strip()) < 80 and step not in ("numbers",):
        sys.exit(f"report for {step} is too short to be a real report")
    d = review_dir(path)
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{step}.md").write_text(f"chapter-sha256: {chapter_hash(path)}\n\n{text}", encoding="utf-8")
    print(f"recorded {step} for {number(path)}")


def problems(path):
    out = []
    h = chapter_hash(path)
    d = review_dir(path)
    for step in required(path):
        f = d / f"{step}.md"
        if not f.exists():
            out.append(f"{step}: missing")
            continue
        body = f.read_text(encoding="utf-8")
        first = body.split("\n", 1)[0]
        if step in CURRENT_VERSION and first != f"chapter-sha256: {h}":
            out.append(f"{step}: run on an older version of the chapter; run it again on the final text")
    return out


def find_chapter(num):
    return C.find(num)


def chapter_arg(x):
    p = C.resolve(x)
    if p is None:
        sys.exit(f"no chapter {x!r} (give chapters/arc-NN/NNNN.md or a number like 0154)")
    return str(p)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd in ("record", "numbers", "check") and len(sys.argv) > 2:
        sys.argv[2] = chapter_arg(sys.argv[2])
    if cmd == "record":
        record(sys.argv[2], sys.argv[3], pathlib.Path(sys.argv[4]).read_text(encoding="utf-8"))
    elif cmd == "numbers":
        r = subprocess.run([sys.executable, str(ROOT / "tools" / "check_numbers.py"), sys.argv[2]],
                           capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit(r.stdout + r.stderr)
        record(sys.argv[2], "numbers", r.stdout)
    elif cmd == "check":
        p = problems(sys.argv[2])
        if p:
            print(f"REVIEW GATE FAILED for {number(sys.argv[2])}:")
            for x in p:
                print("  - " + x)
            sys.exit(1)
        print(f"review gate passed for {number(sys.argv[2])}")
    elif cmd == "hook":
        data = json.load(sys.stdin)
        files = data.get("tool_input", {}).get("files", []) or []
        bad = []
        for f in files:
            m = re.search(r"exports/(\d{4}[a-z]?)\.(txt|html)$", str(f))
            if not m:
                continue
            ch = find_chapter(m.group(1))
            if ch is None:
                bad.append(f"{f}: no chapter file found")
                continue
            bad += [f"{m.group(1)} {x}" for x in problems(ch)]
            stamp = ROOT / "exports" / f"{m.group(1)}.sha256"
            if not stamp.exists() or stamp.read_text().strip() != chapter_hash(ch):
                bad.append(f"{m.group(1)}: export is out of date with the chapter; run tools/export_chapter.py again")
        if bad:
            print("Blocked: this chapter hasn't been through the whole review process.\n" + "\n".join(bad),
                  file=sys.stderr)
            sys.exit(2)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
