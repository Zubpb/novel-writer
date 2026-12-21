"""Story word count for a chapter: system text doesn't count (author, 2026-12-17).

Readers scroll past the windows, so the 1,500-2,000 target is for story text only. Left out:
- the title line and scene breaks (---),
- every system line as tools/sysfmt.py defines it: the two bars of a window (14 ━) and every line between
  them, and one-line notices in lenticular brackets (【EXP +0.80】).

Usage: python3 tools/wordcount.py chapters/arc-NN/NNNN.md [...]   (or chapter numbers: 0004 154a)
Prints story words (the number every length rule uses), system lines left out, and raw words.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sysfmt as F  # noqa: E402


def count(path):
    """(story words, system lines, raw words)."""
    text = pathlib.Path(path).read_text(encoding="utf-8")
    story, system = F.split_story(text)
    return len(re.findall(r"\S+", story)), len(system), len(re.findall(r"\S+", text))


def story_words(path):
    return count(path)[0]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    import chapters as C
    for arg in sys.argv[1:]:
        p = C.resolve(arg) or pathlib.Path(arg)
        if not p.exists():
            sys.exit(f"no chapter {arg!r}")
        s, n, t = count(p)
        print(f"{p}: {s} story words (target 1,500-2,000), {n} system lines not counted, {t} raw words")
