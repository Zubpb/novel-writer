"""Scale tests: the tools must work the same with 1000+ chapters across many arcs (author, 2026-12-17).

Builds a throwaway project (10 arcs x 100 chapters, an insert 0154a, summaries for most chapters, a ~20k-event
log split over two arc files) in a temp folder with a copy of tools/, and checks:
  - tools/chapters.py: order with inserts, previous chapters across arc boundaries, arc of an unwritten chapter;
  - tools/context.py: the budget holds, recent chapters come in full, older ones as summaries, pulls work,
    READER mode lists no plot/bible/outline file and no full chapter beyond the last 5;
  - tools/make_summaries.py: finds missing L1/L2 and missing arc summaries, checks formats;
  - tools/series_lint.py: compares the first chapter of an arc with the end of the last one;
  - the engine: chapter order with inserts and 5-digit numbers, arc logs in numeric order, and a ~20k-event
    replay plus a check_numbers run each well under 2 s;
  - the house format at chapter 1,000 (tools/sysfmt.py) through check_numbers, lint, wordcount and the export, and
    evolution stages that never run out (the "beyond" rule);
  - the 1,200-chapter stress-test findings: chapter numbers for lint/split, bad --after values fail, log --chapter,
    the removed lint step is refused, arc summaries due only once over, no chapter dropped silently, packed lists.
Usage: python3 tools/test_scale.py
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

HERE = pathlib.Path(__file__).resolve().parent
REAL = HERE.parent
sys.path.insert(0, str(HERE / "game"))
import engine as E  # noqa: E402


def build_project(root):
    shutil.copytree(HERE, root / "tools", ignore=shutil.ignore_patterns("__pycache__", "fixtures"))
    for f in ("CLAUDE.md", "STATE.md"):
        shutil.copy(REAL / f, root / f)
    for d in ("bible", "plot"):
        shutil.copytree(REAL / d, root / d)
    shutil.copytree(REAL / ".claude", root / ".claude", ignore=shutil.ignore_patterns("settings*.json"))
    (root / "outlines").mkdir()
    words = "he ran up the hill and the foster mother watched him climb while the wind pulled at the grass".split()
    n = 0
    for arc in range(1, 11):
        d = root / f"chapters/arc-{arc:02d}"
        s = root / f"summaries/arc-{arc:02d}"
        d.mkdir(parents=True)
        s.mkdir(parents=True)
        for k in range(100):
            n += 1
            num = f"{n:04d}"
            body = " ".join(words[(i * 7 + n) % len(words)] for i in range(1700))
            if n == 123:
                body += " The old man in the next bed laughed."
            (d / f"{num}.md").write_text(f"# Chapter {n}: T{n}\n\n{body}\n")
            if n == 154:
                (d / "0154a.md").write_text("# Chapter 154a: Insert\n\nshort insert\n")
            if n % 7:
                (s / f"{num}.md").write_text(f"# {num}: T{n}\n\n" + " ".join(["word"] * 400) + ' "a quoted line"\n')
                (s / f"{num}.short.md").write_text(f"# {num} short: T{n}\n- Place: a ledge\n- Time: day {n}\n- Body: fine\n"
                                                   "- Items: none\n- New facts: none\n\nHe climbed. He ate.\n")
        if arc not in (3, 10):
            (s / "_arc.md").write_text(f"# Arc {arc:02d}: Name\n\n" + " ".join(["w"] * 500) + "\n")
    (root / "outlines/1001.md").write_text("# 1001 outline\n\nThe old man comes back. Pays off T12.\n")
    (root / "plot/arcs/arc-10.md").write_text("# arc 10\n")
    # ~20k events: 20 a chapter for chapters 2-1000, split over arc-01.json and arc-02.json
    evs = [{"chapter": "0001", "day": 1, "event": "hatch"}]
    for ch in range(2, 1001):
        c = f"{ch:04d}"
        for i in range(9):
            evs.append({"chapter": c, "day": ch, "event": "use_skill", "skill": ["bite", "climbing"][i % 2],
                        "strain": ["easy", "hard", "limit"][i % 3]})
        evs.append({"chapter": c, "day": ch, "event": "kill", "thing": "beetle", "with": ["bite"], "strain": "hard"})
        evs.append({"chapter": c, "day": ch, "event": "eat", "thing": "beetle", "carcass": f"b-{c}", "portion": 1, "kg": 0.005})
        for i in range(9):
            evs.append({"chapter": c, "day": ch, "event": "use_skill", "skill": "climbing", "strain": "easy"})
    (root / "state").mkdir()
    (root / "state/arc-01.json").write_text(json.dumps([e for e in evs if e["chapter"] <= "0500"]))
    (root / "state/arc-02.json").write_text(json.dumps([e for e in evs if e["chapter"] > "0500"]))
    return evs


class Scale(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = pathlib.Path(cls.tmp.name)
        cls.events = build_project(cls.root)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def run_tool(self, *args, ok=True):
        r = subprocess.run([sys.executable, *args], cwd=self.root, capture_output=True, text=True)
        if ok:
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r.stdout

    # --- resolver
    def test_order_and_prev_across_arcs(self):
        out = self.run_tool("tools/chapters.py", "prev", "0155", "-k", "3").split()
        self.assertEqual(out, ["chapters/arc-02/0153.md", "chapters/arc-02/0154.md", "chapters/arc-02/0154a.md"])
        out = self.run_tool("tools/chapters.py", "prev", "0201", "-k", "2").split()
        self.assertEqual(out, ["chapters/arc-02/0199.md", "chapters/arc-02/0200.md"])
        out = self.run_tool("tools/chapters.py", "prev", "0301", "-k", "1").split()
        self.assertEqual(out, ["chapters/arc-03/0300.md"])
        self.assertEqual(self.run_tool("tools/chapters.py", "arc", "1001").strip(), "10")
        self.assertEqual(self.run_tool("tools/chapters.py", "find", "154a").strip(), "chapters/arc-02/0154a.md")
        self.assertEqual(self.run_tool("tools/chapters.py", "next").strip(), "1001")
        info = json.loads(self.run_tool("tools/chapters.py", "info", "101"))
        self.assertEqual((info["arc"], info["prev"][-1]), ("02", "chapters/arc-01/0100.md"))

    # --- context loader
    def ctx(self, *args):
        return json.loads(self.run_tool("tools/context.py", *args, "--format", "json"))

    def test_context_budget_and_levels(self):
        t = time.time()
        r = self.ctx("1001", "--role", "drafter")
        self.assertLess(time.time() - t, 5)
        self.assertLessEqual(r["tokens"], 200_000)
        items = r["items"]
        recent = [x["path"] for x in items if x["tier"] == "recent"]
        self.assertEqual(recent, [f"chapters/arc-10/{k:04d}.md" for k in range(991, 1001)])
        self.assertTrue(all(x["level"] == "full" for x in items if x["tier"] == "recent"))
        self.assertTrue(any(x["tier"] == "earlier" for x in items), "earlier arcs at L2 or their arc summary")
        self.assertFalse([x for x in items if x["tier"] == "earlier" and x["level"] == "full"])
        self.assertIn("summaries/arc-02/_arc.md", [x["path"] for x in items])
        pulls = [x for x in items if x["tier"] == "pull"]
        self.assertIn("chapters/arc-01/0001.md", [x["path"] for x in pulls], "T12 was planted in 0001")
        self.assertIn("summaries/arc-03/_arc.md", r["missing_summaries"])
        deep = self.ctx("1001", "--deep")
        self.assertLessEqual(deep["tokens"], 600_000)
        self.assertGreater(deep["tokens"], r["tokens"])
        small = self.ctx("1001", "--budget", "90000")
        self.assertLessEqual(small["tokens"], 90_000 + 0)

    def test_reader_mode(self):
        r = self.ctx("0700", "--role", "reader")
        paths = [x["path"] for x in r["items"]]
        self.assertEqual(paths[0], "plot/synopsis.md")
        self.assertFalse([p for p in paths if p.startswith(("bible/", "outlines/", "state/", "STATE", "CLAUDE"))
                          or (p.startswith("plot/") and p != "plot/synopsis.md")])
        full = [p for p in paths if p.startswith("chapters/")]
        self.assertEqual(full, [f"chapters/arc-07/{k:04d}.md" for k in range(696, 701)])
        self.assertLessEqual(r["tokens"], 200_000)
        chs = [p for p in paths if p.startswith("summaries/arc-07/0")]
        self.assertEqual(chs, sorted(chs), "reader mode lists summaries in reading order")

    # --- summaries
    def test_make_summaries(self):
        out = self.run_tool("tools/make_summaries.py", "missing", ok=False)
        self.assertIn("summaries/arc-01/0007.md", out)
        self.assertIn("summaries/arc-02/0154a.short.md", out)
        self.assertIn("summaries/arc-03/_arc.md", out)
        self.assertNotIn("summaries/arc-10/_arc.md", out, "the last arc hasn't ended")
        self.run_tool("tools/make_summaries.py", "check")
        bad = self.root / "summaries/arc-01/0001.short.md"
        keep = bad.read_text()
        bad.write_text("# 0001 short: T1\n- Place: a\n\nOne.\n")
        out = self.run_tool("tools/make_summaries.py", "check", "0001", ok=False)
        self.assertIn("Time", out)
        bad.write_text(keep)

    def test_series_lint_crosses_arcs(self):
        out = self.run_tool("tools/series_lint.py", "0201")
        self.assertIn("vs 0198", out)
        self.assertIn("vs 0200", out)

    # --- engine
    def test_engine_order_and_speed(self):
        k = E.chapter_key
        self.assertTrue(k("0154") < k("0154a") < k("0154b") < k("0155") < k("9999") < k("10000"))
        self.assertEqual(E.index_after_chapter(self.events, "0002"), 21)
        self.assertEqual(E.index_after_chapter(self.events, "0002a"), 21)
        t = time.time()
        w = E.replay(self.events)
        dt = time.time() - t
        self.assertLess(dt, 2.0, f"replay of {len(self.events)} events took {dt:.2f}s")
        self.assertEqual(len(w.records), len(self.events))
        import copy
        t = time.time()
        for _ in range(20):
            copy.deepcopy(w)
        self.assertLess(time.time() - t, 2.0, "20 world copies (what check_numbers makes per chapter)")

    def test_arc_logs_in_numeric_order(self):
        sys.path.insert(0, str(HERE / "game"))
        import cli
        st = self.root / "state2"
        st.mkdir()
        for a in (9, 10, 100, 2):
            (st / f"arc-{a:02d}.json").write_text("[]")
        old = cli.STATE
        cli.STATE = st
        try:
            self.assertEqual([p.stem for p in cli.arc_logs()], ["arc-02", "arc-09", "arc-10", "arc-100"])
        finally:
            cli.STATE = old

    def test_cli_and_numbers_speed(self):
        t = time.time()
        self.run_tool("tools/stats.py", "sheet", "--after", "0990")
        self.assertLess(time.time() - t, 3)
        ch = self.root / "chapters/arc-10/0990.md"
        ch.write_text(ch.read_text() + "\n【Climbing Lv. 9】\n")
        t = time.time()
        self.run_tool("tools/check_numbers.py", "0990", ok=False)
        self.assertLess(time.time() - t, 3)


    def test_system_text_at_chapter_1000(self):
        """The house format at chapter 1,000: a sheet copied from the CLI passes check_numbers, lint skips it,
        wordcount leaves it out, the export keeps every line, and a decimal or a missing bar still fails."""
        sheet = self.run_tool("tools/stats.py", "sheet", "--after", "0995").strip("\n")
        self.assertTrue(sheet.startswith("━" * 14) and sheet.endswith("━" * 14))
        self.assertIn("Race: ???", sheet)
        ch = self.root / "chapters/arc-10/0995.md"
        keep = ch.read_text()
        try:
            ch.write_text(keep + "\nHe called it up.\n\n" + sheet + "\n\nNothing new.\n")
            out = self.run_tool("tools/check_numbers.py", "0995")
            self.assertIn("all match the engine and the house format", out)
            self.assertNotIn("SYSTEM FORMAT", self.run_tool("tools/lint_chapter.py", "0995"))   # exit 0 too
            wc = self.run_tool("tools/wordcount.py", "0995")
            self.assertIn(f"{len(sheet.splitlines())} system lines not counted", wc)
            txt = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, 'tools'); import export_chapter as X; "
                                  "print(X.render_txt(open('chapters/arc-10/0995.md').read()), end='')"],
                                 cwd=self.root, capture_output=True, text=True).stdout
            self.assertIn("\n\n" + sheet + "\n\n", txt)
            ch.write_text(keep + "\nHe called it up.\n\n" + sheet.replace("━" * 14 + "\n", "", 1) + "\n\nNothing new.\n")
            self.run_tool("tools/check_numbers.py", "0995", ok=False)
            self.assertEqual(subprocess.run([sys.executable, "tools/lint_chapter.py", "0995"], cwd=self.root,
                                            capture_output=True).returncode, 1)
        finally:
            ch.write_text(keep)

    def test_evolution_never_runs_out(self):
        """Ten thousand chapters' worth of molts: stages keep coming from the rule, thresholds keep growing."""
        D = E.Data()
        ats = [D.stage(n)["at"] for n in range(0, 200)]
        self.assertTrue(all(b > a for a, b in zip(ats, ats[1:])))
        w = E.replay([{"chapter": "0001", "day": 1, "event": "hatch"}], D)
        w.him.exp = ats[60]
        w._cross(w.him, {"derived": []})
        self.assertEqual(w.him.queue[-1], 60)
        self.assertIsNotNone(E.proximity(w))

    # --- stress-test regressions (1,200-chapter run, 2026-12-17)
    def test_number_args_and_bad_input(self):
        r = lambda *a: subprocess.run([sys.executable, *a], cwd=self.root, capture_output=True, text=True)
        self.assertIn("hit(s)", self.run_tool("tools/lint_chapter.py", "1000"))
        self.assertIn("1:", self.run_tool("tools/split_sections.py", "154a"))
        x = r("tools/split_sections.py", "1000", "9")
        self.assertNotEqual(x.returncode, 0)
        self.assertNotIn("Traceback", x.stderr)
        for bad in ("abc", "0154c", "9999"):
            x = r("tools/stats.py", "sheet", "--after", bad)
            self.assertNotEqual(x.returncode, 0, bad)
            self.assertIn("error:", x.stderr)
        one = self.run_tool("tools/stats.py", "log", "--chapter", "1000")
        self.assertTrue(one.strip())
        self.assertTrue(all(" 1000 day" in line for line in one.splitlines() if line.startswith("#")))
        self.assertLess(len(one), 5000)
        self.assertEqual(len(self.run_tool("tools/stats.py", "log", "--from", "0999").split("\n#")),
                         len([e for e in self.events if e["chapter"] >= "0999"]))
        # the removed lint step is refused and records nothing; agent steps record through `record`
        x = r("tools/review_gate.py", "lint", "0999")
        self.assertNotEqual(x.returncode, 0)
        self.assertIn("removed", x.stdout + x.stderr)
        self.assertFalse((self.root / "reviews/0999/lint.md").exists())
        f = self.root / "chapters/arc-10/0999.md"
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        rep = self.root / "pace-report.md"
        rep.write_text(f"chapter-sha256: {h}\n" + "Every paragraph earns its place; nothing to cut. " * 3, encoding="utf-8")
        self.run_tool("tools/review_gate.py", "record", "0999", "pace", str(rep))
        self.assertTrue((self.root / "reviews/0999/pace.md").exists())
        # arc summaries are only due once their arc is over by --upto
        x = r("tools/make_summaries.py", "missing", "--upto", "0250")
        self.assertNotIn("arc-03/_arc.md", x.stdout)       # arc 03 is 0201-0300: not over at 0250
        x = r("tools/make_summaries.py", "missing", "--upto", "0350")
        self.assertIn("arc-03/_arc.md", x.stdout)
        self.assertNotIn("arc-10/_arc.md", x.stdout)

    def test_context_never_drops_silently_and_packs(self):
        r = json.loads(self.run_tool("tools/context.py", "1001", "--role", "drafter", "--format", "json"))
        listed = {pathlib.Path(x["path"]).name.split(".")[0] for x in r["items"]}
        warned = " ".join(r["warnings"])
        for n in ("0007", "0014", "0700"):         # no summaries (every 7th chapter)
            self.assertTrue(n in listed or n in warned, n)
        out = self.run_tool("tools/context.py", "1001", "--role", "drafter")
        files = [l for l in out.splitlines() if l and not l.startswith("#")]
        self.assertLess(len(files), 200)
        self.assertTrue(any(".cache/context/" in l for l in files))
        rd = [l for l in self.run_tool("tools/context.py", "1000", "--role", "reader").splitlines() if l and not l.startswith("#")]
        self.assertLess(len(rd), 30)
        bundle = self.run_tool("tools/context.py", "1000", "--role", "reader", "--format", "bundle")
        self.assertIn("===== chapters/arc-10/1000.md", bundle)


if __name__ == "__main__":
    unittest.main(verbosity=1)
