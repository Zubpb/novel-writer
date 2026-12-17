"""Story word count for a chapter: system text doesn't count (author, 2026-12-17).

Readers scroll past the windows, so the 1,500-2,000 target is for story text only. Left out:
- the title line and scene breaks (---),
- every line inside a system window (between two bars of ━),
- one-line system notices in lenticular brackets (【EXP +80】).

Usage: python3 tools/wordcount.py chapters/arc-NN/NNNN.md [...]   prints story words, system lines, total words
"""
import re, sys, pathlib

BAR = re.compile(r"^\s*━{3,}\s*$")
NOTICE = re.compile(r"^\s*【[^】]*】\s*$")

def split(text):
    story, system, inside = [], [], False
    for line in text.splitlines():
        if BAR.match(line):
            inside = not inside; system.append(line); continue
        if inside or NOTICE.match(line):
            system.append(line); continue
        if line.startswith("# ") or line.strip() == "---":
            continue
        story.append(line)
    return "\n".join(story), system

def count(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    story, system = split(text)
    return len(re.findall(r"\S+", story)), len(system), len(re.findall(r"\S+", text))

if __name__ == "__main__":
    for p in sys.argv[1:]:
        s, n, t = count(p)
        print(f"{p}: {s} story words (target 1,500-2,000), {n} system lines not counted, {t} raw words")
