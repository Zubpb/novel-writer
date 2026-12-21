"""System text: the one place that says what is a system line and what shape it must have.

House format (bible/system-format.md, the decisions at the top):
  - a sheet, full or partial, sits between two bars of 14 ━ (U+2501), each bar on its own line;
  - a one-line notice is in lenticular brackets on its own line: 【EXP +0.80】, 【Climbing Lv. 2】, 【??? Lv. 1】, 【Level 15】;
  - a skill or combo is "Name Lv. N" (rank 1-10), on the sheet and in its notice; the nameless skill is "??? Lv. N";
  - an empty field shows --, his Race shows ???; stats and EXP have exactly two decimals (author, 2026-12-21:
    a stat is the engine value, Strength: 1.50; EXP is the engine's / 100, EXP: 1.55, 【EXP +0.01】; a notice of
    +0.00 is never shown); Level, Storage and skill ranks are whole numbers; every number has commas from 1,000;
  - inside a window, the skill group starts with the heading line "Skills:" (nothing after the colon), full or
    partial sheet; no skill lines, no heading. "Skills:" is valid only there.

A system line is: a bar, any line inside a window (empty lines included), or a notice line.
Everything else is story text. wordcount.py, export_chapter.py, lint_chapter.py, check_numbers.py and the engine
all import this module, so they can never disagree.

Main entry points:
  scan(text)             -> Scan: per-line kinds, the windows, the notices
  split_story(text)      -> (story text, [system lines])           (word count)
  format_problems(text)  -> [(line number, message)]               (lint and check_numbers; empty = clean)
  window_fields(lines)   -> [(line number, field, value)]          (check_numbers compares these with the engine)
"""
import re

# ---------------------------------------------------------------- the format's constants

BAR_CHAR = "━"
BAR_LEN = 14
BAR = BAR_CHAR * BAR_LEN
OPEN, CLOSE = "【", "】"
EMPTY = "--"
RACE_UNKNOWN = "???"
EXP_SCALE = 100             # EXP shows as the engine's whole EXP / 100 with two decimals (display only, 2026-12-21)
DECIMALS = 2                # stats and EXP always show exactly two decimals
EXP_LABEL = "EXP"
HEAD = ["Name", "Race", "Class", "Level", EXP_LABEL, "Storage"]
STATS = ["Strength", "Toughness", "Speed", "Endurance", "Senses"]
FIELDS = HEAD + STATS
SKILLS_HEADING = "Skills:"                                 # first line of the skill group inside a window
HEADING = ("heading", "Skills")                            # field_of() for the heading line
SKILL_UNNAMED = "???"                                      # the nameless skill's name (the system can't name it)
LV = "Lv."                                                 # "Climbing Lv. 2"
MAX_NOTICE_RUN = 3

N = r"(?:0|[1-9]\d{0,2}(?:,\d{3})*)"                       # whole number, commas from 1,000
NPOS = r"(?:[1-9]\d{0,2}(?:,\d{3})*)"                       # same, at least 1
D = rf"(?:{N}\.\d{{2}})"                                     # two decimals, commas from 1,000: 1.50, 1,234.56
DPOS = rf"(?!0\.00(?!\d))" + D                               # same, never 0.00
WORD = r"[A-Z][A-Za-z'-]*"
SK = rf"(?:{WORD}(?: {WORD})*|\?\?\?)"                       # skill or combo name; ??? for the skill nobody can name
R = r"(?:10|[1-9])"                                         # rank

FIELD_RE = {
    "Name": re.compile(rf"^Name: (?:{EMPTY}|{WORD}(?: {WORD})*)$"),
    "Race": re.compile(rf"^Race: (?:{re.escape(RACE_UNKNOWN)}|Human)$"),
    "Class": re.compile(rf"^Class: (?:{EMPTY}|{WORD}(?: {WORD})*)$"),
    "Level": re.compile(rf"^Level: (?:{EMPTY}|{N})$"),
    EXP_LABEL: re.compile(rf"^{EXP_LABEL}: {D}(?: of {D})?$"),
    "Storage": re.compile(rf"^Storage: (?:{EMPTY}|{N} of {N})$"),
}
STAT_RE = re.compile(rf"^(?:{'|'.join(STATS)}): (?:{EMPTY}|{D})$")
SKILL_RE = re.compile(rf"^({SK}) Lv\. ({R})$")
NOTICE_RE = [
    ("exp", re.compile(rf"^{OPEN}{EXP_LABEL} \+{DPOS}{CLOSE}$")),
    ("skill", re.compile(rf"^{OPEN}({SK}) Lv\. ({R}){CLOSE}$")),
    ("level", re.compile(rf"^{OPEN}Level [1-9]\d*{CLOSE}$")),
]

# Near misses: things that look like system text in the wrong shape.
_BOXY = "━─═▬■▀▄█╍╌┅┄"
BARLIKE_RE = re.compile(rf"^\s*[{_BOXY}=]{{3,}}\s*$")
LOOSE_FIELD_RE = re.compile(r"^([A-Z][A-Za-z' -]{0,25}|)\s*:\s*(.{0,30})$")
_FIELDLIKE_VALUE = r"(?:|--|-|\?\?\?|Unreadable|Human|\d[\d,.]*(?: of [\d,.]+)?|[A-Z][A-Za-z' -]{0,25})"
OUTSIDE_FIELD_RE = re.compile(rf"^(?:{'|'.join(FIELDS)}|Growth)\s*:\s*{_FIELDLIKE_VALUE}$")
SKILLS_LOOSE_RE = re.compile(r"^skills?\s*:\s*(.{0,30})$", re.I)   # a heading-ish line, any spelling
LOOSE_SKILL_RE = re.compile(r"^((?:[A-Za-z][A-Za-z' -]{0,25}?|\?\?\?|))\s*\b[Ll][Vv][Ll]?\.?\s*(\d{1,2})$")  # any Lv-ish skill line
OUTSIDE_SKILL_RE = re.compile(r"^([A-Z][A-Za-z' -]{0,25})?\s*:\s*\d{1,2}$")
_DATA = __import__("pathlib").Path(__file__).resolve().parent / "game" / "data"
_KNOWN = None


def known_skill_names():
    """Display names of every skill and combo in tools/game/data (lowercase), for the outside-a-window test:
    a stray "Climbing: 2" is a sheet line, "Day: 4" or "He counted the eggs: 3" is prose."""
    global _KNOWN
    if _KNOWN is None:
        import json
        _KNOWN = set()
        for f in ("skills.json", "combos.json"):
            try:
                d = json.loads((_DATA / f).read_text(encoding="utf-8"))
            except OSError:
                continue
            _KNOWN |= {v["name"].lower() for k, v in d.items() if isinstance(v, dict) and v.get("name")}
    return _KNOWN


def stray_skill_line(s):
    """A skill line outside a window: "Climbing Lv. 2" (any spelling of Lv), "??? Lv. 1", or the old "Climbing: 2"
    for a known skill name ("Day: 4" or "He counted the eggs: 3" is prose)."""
    m = LOOSE_SKILL_RE.match(s)
    if m and (m.group(1).strip() in ("", SKILL_UNNAMED) or m.group(1)[:1].isupper()):
        return True
    m = OUTSIDE_SKILL_RE.match(s)
    return bool(m) and (not m.group(1) or m.group(1).strip().lower() in known_skill_names())


def skill_line(name, rank):
    """The one shape of a skill or combo: skill_line('Climbing', 2) -> 'Climbing Lv. 2'; a nameless one is ???."""
    return f"{name or SKILL_UNNAMED} {LV} {rank}"
WRONG_BRACKETS_RE = re.compile(
    r"^[\[\(<{「『〔［〖]\s*(?:EXP\b.*|Level\b.*|Stage\b.*|Molt\b.*|Evolution\b.*|[A-Z][A-Za-z' -]{0,25}\s*:\s*\d[\d,.]*|:\s*\d+"
    r"|(?:[A-Z][A-Za-z' -]{0,25}|\?\?\?)\s*Lv\.?\s*\d+)\s*[\]\)>}」』〕］〗]$",
    re.I)
MARKUP = " \t>*_‘’'\"“”`"


def strip_markup(line):
    return line.strip().strip(MARKUP).strip()


# ---------------------------------------------------------------- single lines

def is_bar(line):
    return line == BAR


def notice_kind(line):
    """'exp', 'skill' or 'level' for a well-formed notice line, else None. The line must be exact (no spaces)."""
    for kind, rx in NOTICE_RE:
        if rx.match(line):
            return kind
    return None


def is_notice(line):
    return notice_kind(line) is not None


def field_of(line):
    """The field a well-formed window line belongs to: a HEAD or STATS name, ('skill', name) for a skill line,
    HEADING for the "Skills:" heading, or None if the line isn't a valid window line."""
    if line == SKILLS_HEADING:
        return HEADING
    for f, rx in FIELD_RE.items():
        if rx.match(line):
            return f
    if STAT_RE.match(line):
        return line.split(":", 1)[0]
    m = SKILL_RE.match(line)
    if m and m.group(1) not in FIELDS and m.group(1) != "Skills":
        return ("skill", m.group(1))
    return None


def is_sheet_line(line):
    """A well-formed window line. The "Skills:" heading counts (it's only valid inside a window, which
    format_problems checks)."""
    return field_of(line) is not None


def is_system_line(line):
    """Context-free test: a bar, a notice, or a well-formed sheet line. Lines inside a window (empty ones too)
    are system lines by position; use scan() for a whole text."""
    return is_bar(line) or is_notice(line) or is_sheet_line(line)


def group(field):
    if isinstance(field, tuple):
        return "skills"
    return "head" if field in HEAD else "stats"


# ---------------------------------------------------------------- whole texts

class Scan:
    """kinds[i] for line i (0-based): 'bar', 'window' (a line inside a window, empty or not), 'notice',
    'prose', 'blank'. windows: [(top bar index, bottom bar index or None if it never closes)]."""

    def __init__(self, lines, kinds, windows, problems):
        self.lines, self.kinds, self.windows, self.problems = lines, kinds, windows, problems

    def system_indexes(self):
        return {i for i, k in enumerate(self.kinds) if k in ("bar", "window", "notice")}


def _barlike(line):
    return bool(BARLIKE_RE.match(line)) and line.strip() not in ("---", "***")


def _windowish(line):
    """Could this line be inside a window? Empty, or short and not a sentence (sheet lines are short)."""
    s = line.strip()
    return not s or (len(s) <= 40 and (s.endswith(RACE_UNKNOWN) or not re.search(r"[.!?,;]$", s)))


def _fieldlike(line):
    s = strip_markup(line)
    return len(s) <= 40 and bool(LOOSE_FIELD_RE.match(s) or LOOSE_SKILL_RE.match(s)) and not re.search(r"[.!,;]$", s)


def scan(text):
    lines = text.split("\n")
    kinds = []
    for line in lines:
        s = line.strip()
        if not s:
            kinds.append("blank")
        elif _barlike(line):
            kinds.append("bar")
        elif s.startswith(OPEN) and s.endswith(CLOSE) and s.count(OPEN) == 1:
            kinds.append("notice")
        else:
            kinds.append("prose")
    windows, problems = [], []
    i = 0
    while i < len(lines):
        if kinds[i] != "bar":
            i += 1
            continue
        j = i + 1
        while j < len(lines) and kinds[j] != "bar" and kinds[j] != "notice" and _windowish(lines[j]):
            j += 1
        inner = [lines[k] for k in range(i + 1, j) if lines[k].strip()]
        if j < len(lines) and kinds[j] == "bar" and inner and 2 * sum(map(_fieldlike, inner)) >= len(inner):
            windows.append((i, j))
            for k in range(i + 1, j):
                kinds[k] = "window"
            i = j + 1
            continue
        # a bar with no partner: it opens the sheet lines right after it, or closes the ones right before it
        def run(k, step):
            got, gaps = [], 0
            while 0 <= k < len(lines) and kinds[k] in ("prose", "blank"):
                if kinds[k] == "blank":
                    gaps += 1
                    if gaps > 1:
                        break
                elif _fieldlike(lines[k]):
                    gaps = 0
                    got.append(k)
                else:
                    break
                k += step
            return got
        fwd, back = run(i + 1, 1), run(i - 1, -1)
        if fwd:
            windows.append((i, None))
            for k in range(i + 1, fwd[-1] + 1):
                kinds[k] = "window"
            problems.append((i + 1, "a window is opened by a bar but never closed: add the bottom bar (14 ━) on its own line"))
            i = fwd[-1] + 1
            continue
        elif back:
            windows.append((None, i))
            for k in range(back[-1], i):
                kinds[k] = "window"
            problems.append((i + 1, "a window is closed by a bar but never opened: add the top bar (14 ━) on its own line"))
        else:
            problems.append((i + 1, "a bar with no sheet lines: bars go only around a sheet"))
            i = j
            continue
        i += 1
    return Scan(lines, kinds, windows, problems)


def split_story(text):
    """(story text, system lines): the title line and scene breaks are dropped from the story text."""
    sc = scan(text)
    story, system = [], []
    for line, kind in zip(sc.lines, sc.kinds):
        if kind in ("bar", "window", "notice"):
            system.append(line)
        elif line.startswith("# ") or line.strip() in ("---", "***"):
            continue
        else:
            story.append(line)
    return "\n".join(story), system


def window_fields(numbered_lines):
    """[(line number, field, value)] for the non-empty lines of one window, read loosely so check_numbers can
    name near-miss typos. field: a HEAD/STATS name, a skill name (??? for the nameless skill), or '?Text' for a
    line that isn't any field."""
    out = []
    for no, raw in numbered_lines:
        line = strip_markup(raw)
        if not line or line == SKILLS_HEADING:
            continue
        m = LOOSE_SKILL_RE.match(line)
        if m:
            out.append((no, m.group(1).strip(), m.group(2)))
            continue
        m = LOOSE_FIELD_RE.match(line)
        if not m:
            out.append((no, "?" + line[:30], ""))
            continue
        name, val = m.group(1).strip(), m.group(2).strip()
        out.append((no, name, val))
    return out


# ---------------------------------------------------------------- the strict format checks

def _why_bad_window_line(line):
    s = strip_markup(line)
    if s != line.strip():
        return "no markup or quotes on a system line"
    if line != line.strip():
        return "no spaces before or after a system line"
    if SKILLS_LOOSE_RE.match(s):
        return f"the skill group's heading is exactly {SKILLS_HEADING} (capital S, nothing after the colon)"
    if _skillish(s):
        return f"a skill line is exactly Name Lv. N, rank 1-10 ({skill_line('Climbing', 2)}, {skill_line('', 1)} for the nameless skill)"
    m = LOOSE_FIELD_RE.match(s)
    if not m:
        return "not a sheet line (Field: value)"
    name, val = m.group(1).strip(), m.group(2)
    if val.strip() == "" and name != "":
        return f"an empty field shows {EMPTY}, never a blank"
    if re.search(r"\s:|:(?! )|:  ", s):
        return "one space after the colon, none before"
    if name == "Growth":
        return "the counter's label is EXP, not Growth"
    if "Unreadable" in val:
        return "Race shows ??? (\"Unreadable\" is retired)"
    if val == "":
        return f"an empty field shows {EMPTY}, never a blank"
    if name in STATS or name == EXP_LABEL:
        nums = re.findall(r"\d[\d,.]*", val)
        if nums and all(re.fullmatch(r"[\d,]+", x) for x in nums):
            return (f"old format: {'stats show' if name in STATS else 'EXP shows'} exactly two decimals "
                    f"({'Strength: 1.50' if name in STATS else 'EXP: 1.55'}); the whole-number x100 display is retired")
        if any(not re.fullmatch(r"[\d,]+\.\d\d", x) for x in nums):
            return "stats and EXP show exactly two decimals (1.50, 0.01, 1,234.56)"
    elif re.search(r"\d\.\d", val):
        return f"{name or 'this field'} is a whole number (no decimals)"
    if re.search(r"\d{4,}", val):
        return "numbers from 1,000 need commas"
    if val in ("-", "—", "N/A", "none", "None", "[blank]"):
        return f"an empty field shows {EMPTY}"
    if name == "Race" and val not in (RACE_UNKNOWN, "Human"):
        return f"Race is {RACE_UNKNOWN} (his) or Human"
    if name in FIELDS:
        return f"bad value for {name}"
    return "not a valid sheet line (Field: value, or a skill as Name Lv. N) or an unknown field"


def _skillish(s):
    """A line meant as a skill line, in any shape: "Climbing Lv 2", "Climbing: 2" (the old shape), ": 1"."""
    if LOOSE_SKILL_RE.match(s):
        return True
    m = re.match(r"^([A-Za-z?][A-Za-z' ?-]{0,25}|)\s*:\s*(\d{1,2})$", s)
    return bool(m) and m.group(1).strip() not in FIELDS


def format_problems(text):
    """Every way the system text in `text` breaks the house format. [(line number, message)], sorted."""
    sc = scan(text)
    lines, kinds = sc.lines, sc.kinds
    out = list(sc.problems)

    def blank(i):
        return i < 0 or i >= len(lines) or not lines[i].strip()

    # bars
    for i, k in enumerate(kinds):
        if k == "bar" and lines[i] != BAR:
            s = lines[i].strip()
            if set(s) == {BAR_CHAR} and s == lines[i]:
                out.append((i + 1, f"a bar is exactly {BAR_LEN} ━ (this one has {len(s)})"))
            else:
                out.append((i + 1, f"a bar is exactly {BAR_LEN} ━ (U+2501) and nothing else on the line"))
    # windows
    for top, bot in sc.windows:
        if top is not None and not blank(top - 1):
            out.append((top + 1, "a window needs an empty line before its top bar"))
        if bot is not None and not blank(bot + 1):
            out.append((bot + 1, "a window needs an empty line after its bottom bar"))
        lo = (top + 1) if top is not None else min(i for i in range(len(lines)) if kinds[i] == "window" and i < bot)
        hi = bot if bot is not None else max(i for i in range(len(lines)) if kinds[i] == "window" and i > top) + 1
        body = list(range(lo, hi))
        if body and blank(body[0]):
            out.append((body[0] + 1, "no empty line right after the top bar"))
        if body and blank(body[-1]):
            out.append((body[-1] + 1, "no empty line right before the bottom bar"))
        seen, prev_field, prev_i, gap, fields = [], None, None, 0, {}
        heading_at, skills_under, no_heading_said = None, 0, False
        for i in body:
            line = lines[i]
            if not line.strip():
                gap += 1
                if gap == 2:
                    out.append((i + 1, "one empty line at most between groups in a window"))
                continue
            f = field_of(line)
            if f is None:
                out.append((i + 1, _why_bad_window_line(line)))
                label = line.split(":", 1)[0].strip()
                # a bad line still holds its place: judge the next line's grouping against it, not past it
                if SKILLS_LOOSE_RE.match(strip_markup(line)):
                    heading_at = i if heading_at is None else heading_at
                    prev_field, prev_i = HEADING, i
                elif _skillish(strip_markup(line)):
                    skills_under += 1
                    prev_field, prev_i = ("skill", None), i
                elif label in FIELDS:
                    if prev_field is not None and gap and group(prev_field) == group(label):
                        out.append((prev_i + 2, f"no empty line inside the {group(label)} group"))
                    prev_field, prev_i = label, i
                else:
                    prev_field = None
                gap = 0
                continue
            g = group(f)
            key = f
            if key in seen:
                what = SKILLS_HEADING if f == HEADING else (f if isinstance(f, str) else f[1] or '(nameless skill)')
                out.append((i + 1, f"{what} twice in one window"))
            if f == HEADING:
                if heading_at is None:
                    heading_at = i
                if isinstance(prev_field, tuple) and prev_field[0] == "skill":
                    out.append((i + 1, f"{SKILLS_HEADING} is the first line of the skill group, above every skill line"))
            elif isinstance(f, tuple):
                if heading_at is None and not no_heading_said:
                    out.append((i + 1, f"skill lines sit under the heading {SKILLS_HEADING} (the skill group's first line)"))
                    no_heading_said = True
                skills_under += heading_at is not None
            if isinstance(f, str):
                fields[f] = line.split(": ", 1)[1]
                if prev_field is not None and isinstance(prev_field, str) and FIELDS.index(f) < FIELDS.index(prev_field):
                    out.append((i + 1, f"field order is {', '.join(FIELDS)}, then skills ({f} after {prev_field})"))
                if prev_field is not None and isinstance(prev_field, tuple):
                    out.append((i + 1, f"skills come after every head and stat line ({f} after a skill)"))
            if prev_field is not None:
                pg = group(prev_field)
                if pg != g and gap == 0:
                    out.append((i + 1, f"an empty line between the {pg} and {g} groups"))
                if pg == g and gap:
                    out.append((prev_i + 2, f"no empty line inside the {g} group"))
            seen.append(key)
            prev_field, prev_i, gap = f, i, 0
        if heading_at is not None and not skills_under:
            out.append((heading_at + 1, f"{SKILLS_HEADING} with no skill lines under it (no skills, no heading)"))
        # his sheet vs a person's
        name = fields.get("Name")
        if name == EMPTY or fields.get("Race") == RACE_UNKNOWN:
            if fields.get("Race", RACE_UNKNOWN) != RACE_UNKNOWN or (name not in (None, EMPTY)):
                out.append(((top if top is not None else bot) + 1, f"his sheet: Name {EMPTY} and Race {RACE_UNKNOWN} go together"))
            if " of " in fields.get(EXP_LABEL, ""):
                out.append(((top if top is not None else bot) + 1, "his EXP has nothing after the number (no 'of')"))
            if fields.get("Storage", EMPTY) != EMPTY:
                out.append(((top if top is not None else bot) + 1, f"his Storage is always {EMPTY}"))
    # notices and prose
    run, run_start = 0, None
    for i, k in enumerate(kinds):
        line = lines[i]
        if k == "notice":
            s = line.strip()
            if s != line:
                out.append((i + 1, "no spaces before or after a notice"))
            if not is_notice(s):
                inner = s[1:-1]
                why = f"not a notice the system gives (【EXP +N.NN】, 【{skill_line('Skill', 'N')}】, 【{skill_line('', 'N')}】, 【Level N】)"
                if re.match(r"^\s*(stage|molt|evolution)", inner, re.I):
                    why = "the system shows nothing at a molt (no stage or molt notice)"
                elif re.match(r"^EXP\s*\+\s*0(?:\.0*)?$", inner):
                    why = "no notice for 0 EXP (silence): +0.00 is never shown"
                elif re.match(r"^EXP\s*\+\s*[\d,]+$", inner):
                    why = "old format: an EXP notice shows two decimals (【EXP +1.50】, 【EXP +0.01】); the whole-number display is retired"
                elif re.match(r"^EXP\s*\+\s*[\d,]*\.\d(?:\d{2,})?$", inner):
                    why = "an EXP notice shows exactly two decimals (【EXP +1.50】)"
                elif re.search(r"\d{4,}", inner):
                    why = "numbers from 1,000 need commas"
                elif re.search(r"\d\.\d", inner) and not inner.startswith("EXP"):
                    why = "a skill rank or level is a whole number (no decimals)"
                elif _skillish(inner.strip()):
                    why = f"a skill notice is 【Name Lv. N】, rank 1-10 (【{skill_line('Climbing', 2)}】, 【{skill_line('', 1)}】)"
                out.append((i + 1, why))
            if not blank(i - 1) or not blank(i + 1):
                out.append((i + 1, "a notice is its own paragraph: an empty line before and after"))
            # next to a window?
            for step in (-1, 1):
                j = i + step
                while 0 <= j < len(lines) and blank(j) and kinds[j] == "blank":
                    j += step
                if 0 <= j < len(lines) and kinds[j] == "bar":
                    out.append((i + 1, "a notice never sits right next to a window: his reaction comes between"))
                    break
            if run == 0:
                run_start = i
            run += 1
            if run == MAX_NOTICE_RUN + 1:
                out.append((run_start + 1, f"more than {MAX_NOTICE_RUN} notices in a row with nothing between"))
            continue
        if k == "blank":
            continue
        run = 0
        if k != "prose":
            continue
        s = strip_markup(line)
        if OPEN in line or CLOSE in line:
            if s.startswith(OPEN) and s.endswith(CLOSE) and s.count(OPEN) == 1:
                out.append((i + 1, "no markup or quotes around a notice (a notice in italics exports as a thought)"))
            else:
                out.append((i + 1, "【】 only around a whole notice on its own line (never inside a sentence)"))
        elif WRONG_BRACKETS_RE.match(s):
            out.append((i + 1, f"wrong brackets: a notice is {OPEN}...{CLOSE} (e.g. 【EXP +0.80】)"))
        elif BAR_CHAR in line:
            out.append((i + 1, f"━ is only for the bars of a window ({BAR_LEN} ━ on a line of their own), never in a sentence"))
        elif SKILLS_LOOSE_RE.match(s) and not SKILLS_LOOSE_RE.match(s).group(1).strip(".!?, "):
            out.append((i + 1, f"{SKILLS_HEADING} outside a window: the heading goes only inside a sheet, between two bars of {BAR_LEN} ━"))
        elif OUTSIDE_FIELD_RE.match(s) or stray_skill_line(s):
            out.append((i + 1, f"a sheet line outside a window (a missing bar): a sheet sits between two bars of {BAR_LEN} ━"))
        elif re.search(r"Race:\s*Unreadable", line):
            out.append((i + 1, "Race shows ??? (\"Unreadable\" is retired)"))
    return sorted(set(out))


def render_window(lines):
    """A list of sheet lines (empty strings for group gaps) between the two bars."""
    return "\n".join([BAR] + list(lines) + [BAR])


def notice(text):
    """The notice for its inner text: notice('EXP +0.80') -> '【EXP +0.80】'."""
    return f"{OPEN}{text}{CLOSE}"
