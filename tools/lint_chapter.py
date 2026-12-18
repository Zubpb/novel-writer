"""Mechanical checks for a chapter, from the author's rejected patterns.

Usage: python3 tools/lint_chapter.py chapters/arc-01/0002.md    (or a chapter number: 0002, 154a)
       python3 tools/lint_chapter.py chapters/arc-01/0002.md --thoughts   (list every thought)
Prints each hit with its line number. Judgement calls stay with the reviewers.

System text (windows between two bars of 14 ━, and 【...】 notices; tools/sysfmt.py decides) is exempt from the
prose checks, but its shape is checked strictly (sysfmt.format_problems): those hits are marked
"SYSTEM FORMAT" and make the exit code 1, so the review gate won't record the lint until they're fixed.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chapters as C  # noqa: E402
import sysfmt as F  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
if not args:
    sys.exit(__doc__)
found = C.resolve(args[0])
if found is None:
    sys.exit(f"no chapter {args[0]!r} (give chapters/arc-NN/NNNN.md or a number like 0154)")
path = str(found)
try:
    lines = pathlib.Path(path).read_text(encoding="utf-8").split("\n")
except UnicodeDecodeError as e:
    sys.exit(f"{path}: not valid UTF-8 ({e}); fix the file's encoding before linting")
hits = []

# System lines: checked for format here, then blanked so no prose rule ever fires on them.
_text = "\n".join(lines)
format_hits = F.format_problems(_text)
_system = F.scan(_text).system_indexes()
lines = ["" if i in _system else line for i, line in enumerate(lines)]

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
    if re.search(r",\s+\w+(?:ly)?\s+and\s+\w+ly\s*[.!?]", nar) or re.search(r"\bthe way \w+ \w+ (?:in|on) (?:videos|films|tv|the books)\b", nar, re.I):
        hits.append((n, "tacked-on comparison or trailing adverbs ('the way cats came down trees in videos, slowly and badly')"))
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
    if re.search(r"\bfor (?:about |only )?(?:a|an|half a|one|two|three|\w+) (?:day|days|hour|hours|minute|minutes|week|weeks)\b[^.]*\b(?:already|and he)\b", nar, re.I) or re.search(r"\balready (?:hated|loved|missed|regretted)\b", nar, re.I):
        hits.append((n, "dry narrator quip (time-stamp irony: 'had X for half a day and already hated it'), author: 'SO AI'"))
    if re.search(r"\b(?:his|her|its)\s+(?:stomach|body|legs?|hands?|feet|claws?|mouth|brain|heart|instincts?)\s+(?:wouldn't|would not|won't|refused|decided|insisted|didn't let|did not let)\b", nar, re.I) or re.search(r"\bwouldn't let him\b", nar, re.I):
        hits.append((n, "body part given the choice ('his stomach wouldn't let him stop'): author 'so AI'; show the action and stop"))
    if re.search(r"\bThat was (?:fine|okay|ok|good|great|something)\b[^.]*\b(?:probably|maybe|anyway|right)\b", nar):
        hits.append((n, "wry past-tense tag ('That was fine, probably'): narrator winking, author rejected"))
    if re.search(r",\s*which was (?:ridiculous|absurd|stupid|insane|crazy|weird|funny|ironic|typical|perfect|great|wrong|unfair|ridiculous enough)\b", nar, re.I) or re.search(r"\band of course (?:it|he|she|they)\b", nar, re.I):
        hits.append((n, "narrator spells out the implication (', which was ridiculous', 'and of course it'): let the action make the point"))
    if re.search(r"\b(?:that|it|this) (?:still )?count(?:s|ed)\b", line, re.I):
        hits.append((n, "wry 'that still counted' verdict: author rejected it as AI slop"))
    if re.search(r"\bas (?:much|badly|bad|hard) as (?:it|they|he|she) (?:had|did) (?:that morning|this morning|before|earlier|yesterday|last night)\b", nar, re.I):
        hits.append((n, "status recap against an earlier time ('stinging as much as they had that morning'): author called it AI. Show his reaction now instead"))
    if re.search(r"^When he [^,]+, though, ", nar) or re.search(r"\bhad half expected\b", nar, re.I):
        hits.append((n, "set-up-then-reversal ('had half expected X... When he Y, though, Z'): author called it AI. Do the action and show what he finds"))
    if re.search(r"\bsomehow (?:he|she|it) (?:ended up|found himself|found herself|was)\b", nar, re.I):
        hits.append((n, "'somehow he ended up': an action with no reason he could give (author: makes no sense). Give him a reason"))
    if re.search(r"\b(?:because )?apparently he was\b", nar, re.I):
        hits.append((n, "sarcastic narrator aside about him: show what he does instead"))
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

# Point after point: 4+ short flat sentences in a row inside one paragraph (author: "very stoic point after point").
for n, line in enumerate(lines, 1):
    if not line.strip() or line.startswith("#") or line.strip() == "---":
        continue
    sents = [x for x in re.split(r"(?<=[.?!])\s+", narration(line)) if x.strip()]
    run = 0
    for x in sents:
        run = run + 1 if len(x.split()) <= 14 else 0
        if run >= 4:
            hits.append((n, "point after point: 4+ short flat sentences in a row; write it as the benchmark chapter would (flowing, with his attitude and reasoning)"))
            break

# Metronome: plain paragraph followed by an italic-only paragraph, again and again.
paras = []
for n, line in enumerate(lines, 1):
    if line.strip() and not line.startswith("#") and line.strip() != "---":
        paras.append((n, line.strip()))
    elif line.strip() == "---":
        paras.append((n, "---"))
def italic_only(t):
    return bool(re.fullmatch(r"(\*[^*]+\*\s*)+", t))
run, start = 0, None
for i in range(1, len(paras)):
    prev, cur = paras[i - 1][1], paras[i][1]
    if italic_only(cur) and prev != "---" and not italic_only(prev):
        run += 1
        start = start or paras[i - 1][0]
    elif not italic_only(cur) and italic_only(prev):
        continue
    else:
        if run >= 3:
            hits.append((start, f"metronome: plain paragraph then one-line thought {run} times in a row; put his reaction in the narration"))
        run, start = 0, None
if run >= 3:
    hits.append((start, f"metronome: plain paragraph then one-line thought {run} times in a row; put his reaction in the narration"))
total = sum(1 for _, t in paras if t != "---")
ital = sum(1 for _, t in paras if italic_only(t))
if total and ital / total > 0.3:
    hits.append((0, f"{ital} of {total} paragraphs are a lone italic thought; his head should mostly be in the narration"))

filler = {}
for n, line in enumerate(lines, 1):
    for m in re.finditer(r"\b(just|really|actually|honestly|simply|literally|truly|basically|suddenly|slowly)\b", narration(line), re.I):
        filler.setdefault(m.group(1).lower(), []).append(n)
for w, ns in filler.items():
    if len(ns) > 2:
        hits.append((0, f"often-empty adverb \"{w}\" {len(ns)} times in narration (lines {ns}): cut the ones that add nothing (no-ai-slop)"))

emph = []
for n, line in enumerate(lines, 1):
    for m in re.finditer(r"\b(not once|every single|at all|in (?:his|my) life|whatsoever|not one single)\b", narration(line), re.I):
        emph.append((n, m.group(0)))
for n, w in emph:
    hits.append((n, f"emphasis tag \"{w}\": does the sentence need it? (max one in a chapter)"))

for k, ns in openers.items():
    if len(ns) > 2:
        hits.append((0, f"{len(ns)} thoughts open with '{k}' (lines {ns}); max 2 a chapter"))
for k, ns in tics.items():
    if len(ns) > 1:
        hits.append((0, f"'{k}' in {len(ns)} thoughts (lines {ns}); it's a tic, max 1"))

if books > 1:
    hits.append((0, f"{books} book/film references in the chapter (max 1)"))

hits += [(n, f"SYSTEM FORMAT: {msg} (bible/system-format.md)") for n, msg in format_hits]
for n, msg in sorted(hits):
    print(f"{path}:{n}: {msg}")
print(f"{len(hits)} hit(s)")
if format_hits:
    print(f"{len(format_hits)} system-format error(s): fix them before the gate records this lint")
    sys.exit(1)
