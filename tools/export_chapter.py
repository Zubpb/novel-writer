"""Turn a chapter's markdown into a copy-ready HTML page for the Webnovel editor.

*text* becomes real italics, "---" becomes a centred scene break, and the
"# Chapter N: Title" heading becomes just the title (Webnovel numbers chapters itself).

Usage: python3 tools/export_chapter.py chapters/arc-NN/NNNN.md   (or just the number: 0154, 154a)
Writes exports/<number>.txt (paste this into the Webnovel app; thoughts in single quotes) and exports/<number>.html.
"""
import html
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chapters as _C  # noqa: E402

if len(sys.argv) != 2:
    sys.exit(__doc__)
src = _C.resolve(sys.argv[1])
if src is None:
    sys.exit(f"no chapter {sys.argv[1]} in chapters/arc-*/")

# The review gate: no export until every review step has run on this exact text.
import hashlib
import subprocess
_gate = subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve().parent / "review_gate.py"), "check", str(src)],
                       capture_output=True, text=True)
if _gate.returncode != 0:
    sys.exit(_gate.stdout + "\nExport refused. Finish the write-chapter process first.")

lines = src.read_text(encoding="utf-8").split("\n")

title = ""
if lines and lines[0].startswith("# "):
    title = re.sub(r"^#\s*Chapter\s*\d+[a-z]?\s*:\s*", "", lines[0][2:].strip()) or lines[0][2:].strip()
    lines = lines[1:]

paragraphs = [p.strip() for p in "\n".join(lines).split("\n\n") if p.strip()]
body = []
for p in paragraphs:
    if p == "---":
        body.append('<p class="break">***</p>')
        continue
    text = html.escape(" ".join(p.split("\n")), quote=False)
    text = re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)
    body.append(f"<p>{text}</p>")

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>
body {{ font: 18px/1.6 Georgia, serif; max-width: 680px; margin: 0 auto; padding: 20px; color: #111; background: #fff; }}
h1 {{ font-size: 22px; }}
.break {{ text-align: center; }}
.note {{ font: 14px/1.4 -apple-system, sans-serif; color: #666; border-bottom: 1px solid #ddd; padding-bottom: 12px; }}
</style></head><body>
<p class="note">Title to type in Webnovel: <b>{html.escape(title)}</b>. Select everything below the line and paste it into the chapter.</p>
<div id="chapter">
{chr(10).join(body)}
</div>
</body></html>
"""

exports = pathlib.Path(__file__).resolve().parent.parent / "exports"
exports.mkdir(exist_ok=True)
(exports / f"{src.stem}.sha256").write_text(hashlib.sha256(src.read_bytes()).hexdigest() + "\n")
(exports / f"{src.stem}.html").write_text(page, encoding="utf-8")

# Plain text for pasting into the Webnovel app, which drops italics:
# thoughts (*text*) become single-quoted, scene breaks become ***.
plain = []
for p in paragraphs:
    if p == "---":
        plain.append("***")
        continue
    t = " ".join(p.split("\n"))
    t = re.sub(r"\*(.+?)\*", "\u2018\\1\u2019", t)
    plain.append(t)
out = exports / f"{src.stem}.txt"
out.write_text("\n\n".join(plain) + "\n", encoding="utf-8")
print(out)
