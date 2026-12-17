"""Small, exact helpers for tools/workflows/chapter.js, so no model has to count or judge by eye.

  python3 tools/pipeline_util.py paragraphs <chapter>             JSON list of story paragraph line numbers
                                                                   (not the title, ---, bars, lines inside a window, 【】 notices)
  python3 tools/pipeline_util.py verdicts <chapter> <dir> <prefix> <role> [<role> ...]
                                                                   JSON {role: true/false}: the report <dir>/<prefix>-<role>.md exists,
                                                                   its first line is the chapter's current sha256, and its last
                                                                   VERDICT: line says PASS (not NOT PASS)
  python3 tools/pipeline_util.py sections <chapter>               the number of sections (--- breaks + 1)
"""
import hashlib, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sysfmt

def paragraphs(path):
    out, inside = [], False
    for i, line in enumerate(pathlib.Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if sysfmt.is_bar(line):
            inside = not inside; continue
        if inside or not line.strip() or line.strip() == "---" or line.startswith("# ") or sysfmt.is_notice(line):
            continue
        out.append(i)
    return out

def verdicts(path, d, prefix, roles):
    h = hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()
    res = {}
    for r in roles:
        f = pathlib.Path(d) / f"{prefix}-{r}.md"
        ok = False
        if f.exists():
            lines = f.read_text(encoding="utf-8").splitlines()
            v = [l for l in lines if l.strip().startswith("VERDICT:")]
            ok = bool(lines) and lines[0].strip() == f"chapter-sha256: {h}" and bool(v) and "NOT PASS" not in v[-1] and "PASS" in v[-1]
        res[r] = ok
    return res

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "paragraphs":
        print(json.dumps(paragraphs(sys.argv[2])))
    elif cmd == "verdicts":
        print(json.dumps(verdicts(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:])))
    elif cmd == "sections":
        print(sum(1 for l in pathlib.Path(sys.argv[2]).read_text(encoding="utf-8").splitlines() if l.strip() == "---") + 1)
    else:
        sys.exit(__doc__)
