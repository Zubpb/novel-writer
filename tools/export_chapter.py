"""Turn a chapter's markdown into what the author pastes into Webnovel.

*text* becomes a thought (single quotes in the .txt, real italics in the .html), "---" becomes a scene break
(***), and the "# Chapter N: Title" heading becomes just the title (Webnovel numbers chapters itself).

System text (tools/sysfmt.py decides what it is) passes through untouched:
  - every line of a window stays on its own line, the bars (14 ━) included, and the empty lines between its
    groups are kept, so a sheet never collapses into one line;
  - a notice (【EXP +0.80】) stays its own paragraph; 【】 and ━ are never escaped, quoted or italicised.
A paragraph that mixes system lines and story text is refused, with the line number: fix the chapter.

Usage: python3 tools/export_chapter.py chapters/arc-NN/NNNN.md   (or just the number: 0154, 154a)
Writes exports/<number>.txt (paste this into the Webnovel app) and exports/<number>.html.
"""
import hashlib
import html
import pathlib
import re
import subprocess
import sys

TOOLS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import chapters as _C  # noqa: E402
import sysfmt as F  # noqa: E402


class ExportError(Exception):
    pass


def blocks(text):
    """The chapter (title line removed) as [(kind, [lines], first line number)]; kind is 'window', 'notice',
    'break' or 'prose'. Windows keep their inner empty lines; prose paragraphs are split on empty lines."""
    sc = F.scan(text)
    lines, kinds = sc.lines, sc.kinds
    out, i = [], 0
    start = 1 if lines and lines[0].startswith("# ") else 0
    i = start
    while i < len(lines):
        k = kinds[i]
        if k == "blank":
            i += 1
            continue
        if k in ("bar", "window"):
            j = i
            while j < len(lines) and kinds[j] in ("bar", "window"):
                j += 1
            seg = lines[i:j]
            while seg and not seg[-1].strip():
                seg.pop()
            out.append(("window", seg, i + 1))
            i = j
            continue
        if k == "notice":
            out.append(("notice", [lines[i].strip()], i + 1))
            i += 1
            continue
        j = i
        while j < len(lines) and kinds[j] == "prose":
            j += 1
        para = lines[i:j]
        if j < len(lines) and kinds[j] in ("notice", "bar", "window"):
            raise ExportError(f"line {j + 1}: a system line inside a story paragraph; put an empty line before and after it")
        if i > start and kinds[i - 1] in ("notice", "bar", "window"):
            raise ExportError(f"line {i + 1}: story text right after a system line; put an empty line between them")
        out.append(("break" if [x.strip() for x in para] == ["---"] else "prose", para, i + 1))
        i = j
    return out


def title_of(text):
    first = text.split("\n", 1)[0]
    if not first.startswith("# "):
        return ""
    return re.sub(r"^#\s*Chapter\s*\d+[a-z]?\s*:\s*", "", first[2:].strip()) or first[2:].strip()


def render_txt(text):
    """The plain text for the Webnovel app, which drops italics: thoughts in single quotes, *** for breaks,
    system text exactly as written."""
    out = []
    for kind, para, _ in blocks(text):
        if kind == "break":
            out.append("***")
        elif kind in ("window", "notice"):
            out.append("\n".join(para))
        else:
            t = " ".join(x.strip() for x in para)
            out.append(re.sub(r"\*(.+?)\*", "\u2018\\1\u2019", t))
    return "\n\n".join(out) + "\n"


def render_html(text):
    title = title_of(text)
    body = []
    for kind, para, _ in blocks(text):
        if kind == "break":
            body.append('<p class="break">***</p>')
        elif kind in ("window", "notice"):
            body += [f'<p class="sys">{html.escape(x, quote=False) if x else "&nbsp;"}</p>' for x in para]
            body.append('<p class="gap">&nbsp;</p>')
        else:
            t = html.escape(" ".join(x.strip() for x in para), quote=False)
            t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
            body.append(f"<p>{t}</p>")
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>
body {{ font: 18px/1.6 Georgia, serif; max-width: 680px; margin: 0 auto; padding: 20px; color: #111; background: #fff; }}
h1 {{ font-size: 22px; }}
.break {{ text-align: center; }}
.sys, .gap {{ margin: 0; }}
.note {{ font: 14px/1.4 -apple-system, sans-serif; color: #666; border-bottom: 1px solid #ddd; padding-bottom: 12px; }}
</style></head><body>
<p class="note">Title to type in Webnovel: <b>{html.escape(title)}</b>. Select everything below the line and paste it into the chapter.</p>
<div id="chapter">
{chr(10).join(body)}
</div>
</body></html>
"""


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = _C.resolve(sys.argv[1])
    if src is None:
        sys.exit(f"no chapter {sys.argv[1]} in chapters/arc-*/")
    # The review gate: no export until every review step has run on this exact text.
    gate = subprocess.run([sys.executable, str(TOOLS / "review_gate.py"), "check", str(src)], capture_output=True, text=True)
    if gate.returncode != 0:
        sys.exit(gate.stdout + "\nExport refused. Finish the write-chapter process first.")
    text = src.read_text(encoding="utf-8")
    fmt = F.format_problems(text)
    try:
        if fmt:
            raise ExportError("system text breaks the house format:\n" + "\n".join(f"  line {n}: {m}" for n, m in fmt))
        txt, page = render_txt(text), render_html(text)
    except ExportError as e:
        sys.exit(f"{src.name}: {e}\nExport refused.")
    exports = TOOLS.parent / "exports"
    exports.mkdir(exist_ok=True)
    (exports / f"{src.stem}.sha256").write_text(hashlib.sha256(src.read_bytes()).hexdigest() + "\n")
    (exports / f"{src.stem}.html").write_text(page, encoding="utf-8")
    out = exports / f"{src.stem}.txt"
    out.write_text(txt, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
