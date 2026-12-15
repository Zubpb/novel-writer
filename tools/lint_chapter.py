"""Mechanical checks for a chapter, from the author's rejected patterns.

Usage: python3 tools/lint_chapter.py chapters/arc-01/0002.md
       python3 tools/lint_chapter.py chapters/arc-01/0002.md --thoughts   (list every thought)
Prints each hit with its line number. Judgement calls stay with the reviewers.
"""
import re
import sys

path = sys.argv[1]
lines = open(path, encoding="utf-8").read().split("\n")
hits = []

if "--thoughts" in sys.argv:
    for n, line in enumerate(lines, 1):
        for t in re.findall(r"\*([^*]+)\*", line):
            print(f"{n}: *{t}*")
    sys.exit(0)

openers = {}
tics = {}

def narration(line):
    """The line with italic thoughts and quoted speech removed."""
    return re.sub(r'"[^"]*"', "", re.sub(r"\*[^*]+\*", "", line))

books = 0
for n, line in enumerate(lines, 1):
    if not line.strip() or line.startswith("#") or line.strip() == "---":
        continue
    nar = narration(line)
    if "—" in line:
        hits.append((n, "em dash"))
    if re.search(r"\b(?:[Hh]e|[Ss]he|[Tt]hey|[Ii]t)'d\b", nar):
        hits.append((n, "\"he'd/she'd/they'd/it'd\" in narration: write had / would, or simple past"))
    for m in re.finditer(r"\b(in the books|every book|in films|in the films|documentary)\b", line, re.I):
        books += 1
        hits.append((n, f"book/film reference ({m.group(0)}): only for dragon fantasy ideas, max once a chapter"))
    for m in re.finditer(r"\b(as if|as though|the way [a-z]+ (?:used to|did|do)|like a|like an)\b", nar):
        hits.append((n, f"comparison \"{m.group(0)}\": is it the clearest way to say it?"))
    if "!" in nar:
        hits.append((n, "exclamation mark in narration"))
    for s in re.split(r"(?<=[.?!])\s+", nar):
        w = len(s.split())
        if w > 30:
            hits.append((n, f"long sentence ({w} words): split it"))
    if re.search(r"\b(then again|tonight he|he had no idea what to do with)\b", nar, re.I):
        hits.append((n, "built-turn phrase (mini-essay family)"))
    if re.search(r"\b(took him a (?:moment|second|while) to (?:work out|realise|understand)|which had not happened in|he realised that)\b", nar, re.I):
        hits.append((n, "narrator explains his feeling: give the sensation and his reaction instead"))
    if re.search(r"\b(decided not to think|deciding not to think|for a second too long|uninvited)\b", line, re.I):
        hits.append((n, "narrator flourish the author rejected"))
    th = re.findall(r"\*([^*]+)\*", line)
    for t in th:
        if re.search(r"\b(\w{4,})\b[^.?]*\. .*\b\1\b", t, re.I) and len(t.split()) <= 10:
            hits.append((n, f"thought repeats a word, possible neat verdict or stacked line: *{t}*"))
        if re.search(r"\b(that counts|so much for)\b", t, re.I):
            hits.append((n, f"neat verdict thought: *{t}*"))
        if re.search(r"\b(amazing|embarrassing|awesome|incredible|beautiful|wow|so cool|way better|great\.)", t, re.I):
            hits.append((n, f"emotion label in a thought: *{t}*"))
        if re.search(r"\b(some kind of record|what could possibly go wrong|discount version)\b", t, re.I):
            hits.append((n, f"template joke: *{t}*"))
        m = re.match(r"\s*(okay|huh|wait|hang on|come on|great|fine)\b", t, re.I)
        if m:
            k = m.group(1).lower(); openers.setdefault(k, []).append(n)
        for w in re.findall(r"\b(actually|literally|seriously)\b", t, re.I):
            tics.setdefault(w.lower(), []).append(n)

for k, ns in openers.items():
    if len(ns) > 2:
        hits.append((0, f"{len(ns)} thoughts open with '{k}' (lines {ns}); max 2 a chapter"))
for k, ns in tics.items():
    if len(ns) > 1:
        hits.append((0, f"'{k}' in {len(ns)} thoughts (lines {ns}); it's a tic, max 1"))

if books > 1:
    hits.append((0, f"{books} book/film references in the chapter (max 1)"))

for n, msg in sorted(hits):
    print(f"{path}:{n}: {msg}")
print(f"{len(hits)} hit(s)")
