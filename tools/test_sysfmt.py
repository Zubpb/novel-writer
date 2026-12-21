"""Tests for tools/sysfmt.py, the one definition of system text, and for every tool that uses it:
the engine's output, check_numbers.py, export_chapter.py, lint_chapter.py and wordcount.py.

House format (bible/system-format.md): sheets between two bars of 14 ━, notices in 【】, -- for an empty field,
??? for his race, stats as whole numbers (x100), commas from 1,000.
Usage: python3 tools/test_sysfmt.py
"""
import pathlib
import subprocess
import sys
import tempfile
import unittest

TOOLS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(TOOLS / "game"))
import sysfmt as F  # noqa: E402
import engine as E  # noqa: E402
import samples  # noqa: E402
import export_chapter as X  # noqa: E402
import wordcount as W  # noqa: E402

B = "━" * 14
D = E.Data()
PLAN = samples.planned_ch01_11()


def win(*lines):
    return "\n".join([B, *lines, B])


def after(ch):
    return E.replay(PLAN, D, upto=E.index_after_chapter(PLAN, ch))


class Lines(unittest.TestCase):
    GOOD_SHEET = ["Name: --", "Name: Bren Hollis", "Race: ???", "Race: Human", "Class: --", "Class: Hunter",
                  "Level: --", "Level: 0", "Level: 14", "EXP: 155", "EXP: 1,250", "EXP: 21,900 of 22,500",
                  "Storage: --", "Storage: 3 of 16", "Strength: 340", "Strength: 3,800", "Senses: --",
                  "Strength: 12,345", "Climbing Lv. 1", "Clinging Bite Lv. 10", "??? Lv. 1", "Bite Lv. 2", "Skills:"]
    BAD_SHEET = ["Name:", "Race: Unreadable", "Race:", "Class:", "Level:", "Storage:", "Strength:", "Strength: 3.40",
                 "Strength: 1250", "EXP: 1250", "EXP: +80", "Strength : 340", "Strength:340", "Strength:  340",
                 "Climbing Lv. 11", "Climbing Lv. 0", "climbing: 1", "Speed: that was all he had.", "*Strength: 340*",
                 "Storage: 0 of 3 kg", "Level: -", "Race: N/A", "Strength: 340 ",
                 "Skills: --", "Skills: 3", "skills:", "Skills :", "Skill:", "SKILLS:", "Skills: Climbing",
                 "Climbing: 2", ": 1", "Climbing Lv 2", "Climbing lv. 2", "Climbing Lv.2", "Climbing LV. 2", "Climbing Lvl. 2",
                 "Climbing Lv. 2 ", "? Lv. 1", "Climbing: Lv. 2", "Lv. 2"]
    GOOD_NOTICE = ["【EXP +80】", "【EXP +1,250】", "【Climbing Lv. 2】", "【Bite Lv. 10】", "【Clinging Bite Lv. 1】", "【??? Lv. 1】", "【Level 15】"]
    BAD_NOTICE = ["[EXP +80]", "【EXP + 80】", "【EXP: +80】", "【+80 EXP】", "【EXP +0】", "【EXP +1250】", "【Level: 15】", "【Level Lv. 15】",
                  "【Level Up!】", "【Stage 1】", "【Molt】", "【Climbing Lv. 0】", "【Climbing:2】", " 【EXP +80】", "【EXP +80】.",
                  "【Climbing: 2】", "【: 1】", "【Climbing Lv 2】", "【Clinging Bite Lv.1】", "【climbing Lv. 2】", "【Climbing Lv. 11】"]

    def test_sheet_lines(self):
        for x in self.GOOD_SHEET:
            self.assertTrue(F.is_sheet_line(x), x)
        for x in self.BAD_SHEET:
            self.assertFalse(F.is_sheet_line(x), x)

    def test_notices(self):
        for x in self.GOOD_NOTICE:
            self.assertTrue(F.is_notice(x), x)
        for x in self.BAD_NOTICE:
            self.assertFalse(F.is_notice(x), x)
        self.assertEqual(F.notice("EXP +80"), "【EXP +80】")

    def test_narration_is_never_system(self):
        for x in ("Speed: that was all he had.", "Then: nothing.", "He looked at it: nothing.", "---", "***",
                  "# Chapter 4: The Goat", "EXP. He knew the word."):
            self.assertFalse(F.is_system_line(x), x)
            self.assertEqual(F.format_problems(x + "\n"), [], x)

    def test_bar(self):
        self.assertEqual(F.BAR, "━" * 14)
        self.assertTrue(F.is_bar(B))
        for x in ("━" * 13, "━" * 15, "═" * 14, " " + B, B + " ", "-" * 14):
            self.assertFalse(F.is_bar(x), x)


class Scanning(unittest.TestCase):
    TEXT = ("# Chapter 9: Lump\n\nShe dropped it.\n\n【EXP +80】\n\nHe brought up the sheet.\n\n"
            + win("Strength: 340", "Toughness: 343", "Endurance: 301") + "\n\nAll three had been lower.\n\n---\n\nNight.\n")

    def test_kinds_and_split(self):
        sc = F.scan(self.TEXT)
        self.assertEqual(len(sc.windows), 1)
        self.assertEqual(sorted(sc.system_indexes()), [4, 8, 9, 10, 11, 12])
        story, system = F.split_story(self.TEXT)
        self.assertEqual(system, ["【EXP +80】", B, "Strength: 340", "Toughness: 343", "Endurance: 301", B])
        self.assertNotIn("340", story)
        self.assertNotIn("Lump", story)

    def test_empty_lines_inside_a_window_are_system(self):
        sheet = E.render_sheet(after("0004"))
        sc = F.scan("x\n\n" + sheet + "\n\ny\n")
        inside = [i for i, k in enumerate(sc.kinds) if k == "window"]
        self.assertEqual(len(inside), len(sheet.split("\n")) - 2)
        self.assertIn("", [sc.lines[i] for i in inside])

    def test_wordcount_skips_system_text(self):
        with tempfile.TemporaryDirectory() as t:
            p = pathlib.Path(t) / "0009.md"
            p.write_text(self.TEXT, encoding="utf-8")
            story, nsys, raw = W.count(p)
        self.assertEqual(story, len("She dropped it. He brought up the sheet. All three had been lower. Night.".split()))
        self.assertEqual(nsys, 6)
        self.assertGreater(raw, story)


class Format(unittest.TestCase):
    def problems(self, text):
        return [m for _, m in F.format_problems(text)]

    def assertFails(self, text, words):
        got = self.problems(text)
        self.assertTrue(got, f"no problem found in {text!r}")
        self.assertIn(words, " | ".join(got), text)

    def test_strict_failures(self):
        self.assertFails("x\n\n[EXP +80]\n", "wrong brackets")
        self.assertFails("x\n\n(EXP +80)\n", "wrong brackets")
        self.assertFails("x\n\n[Climbing: 2]\n", "wrong brackets")
        self.assertEqual(self.problems("x\n\n" + win("Strength: 270") + "\n\ny\n"), [])
        self.assertFails("x\n\n" + win("Strength: 2.70") + "\n", "decimals")
        self.assertFails("x\n\n" + win("Race: Unreadable") + "\n", "???")
        self.assertFails("x\n\nRace: Unreadable\n", "")
        self.assertFails("x\n\n" + win("Name:") + "\n", "empty field shows --")
        self.assertFails("x\n\n" + win("Strength:") + "\n", "empty field shows --")
        self.assertFails("x\n\n" + win("Strength: 2700") + "\n", "commas")
        self.assertFails("x\n\n" + B + "\nStrength: 270\n\ny\n", "never closed")
        self.assertFails("x\n\nStrength: 270\n" + B + "\n\ny\n", "never opened")
        self.assertFails("x\n\nStrength: 270\nToughness: 294\n\ny\n", "outside a window")
        both = self.problems("x\n\nStrength: 270\n" + B + "\n\ny\n\n" + win("EXP: 1") + "\n\nz\n")
        self.assertEqual(len([m for m in both if "never opened" in m]), 1, both)            # never paired across prose
        self.assertFails("x\n\n" + B + "\nStrength: 270\nSpeed 300\nSenses: 600\n" + B + "\n", "not a sheet line")
        self.assertFails("x\n\n" + "━" * 12 + "\nStrength: 270\n" + B + "\n", "exactly 14")
        self.assertFails("x\n\n" + "═" * 14 + "\nStrength: 270\n" + "═" * 14 + "\n", "exactly 14")
        self.assertFails("x\n\n" + win("*Strength: 270*") + "\n", "markup")
        self.assertFails("x\n\n*【EXP +80】*\n", "markup")
        self.assertFails("He saw 【EXP +80】 and blinked.\n", "never inside a sentence")
        self.assertFails("x\n【EXP +80】\n", "own paragraph")
        self.assertFails("x\n\n【Stage 1】\n", "nothing at a molt")
        self.assertFails("x\n\n【EXP +0】\n", "0 EXP")
        self.assertFails("x\n\n" + "\n\n".join(["【EXP +1】"] * 4) + "\n\ny\n", "more than 3 notices")
        self.assertFails("x\n\n【EXP +1】\n\n" + win("EXP: 1") + "\n", "next to a window")
        self.assertFails("x\n" + win("EXP: 1") + "\n", "empty line before its top bar")
        self.assertFails("x\n\n" + win("Strength: 270", "Name: --") + "\n", "field order")
        self.assertFails("x\n\n" + win("EXP: 155", "Strength: 270") + "\n", "empty line between the head and stats")
        self.assertFails("x\n\n" + win("Strength: 270", "", "Speed: 300") + "\n", "no empty line inside")
        self.assertFails("x\n\n" + win("Name: --", "EXP: 5 of 100") + "\n", "nothing after the number")
        self.assertFails("x\n\n" + win("Name: --", "Storage: 0 of 3") + "\n", "Storage is always --")
        self.assertFails("x\n\n" + win("EXP: 5", "Growth: 5") + "\n", "")

    def test_bar_char_only_in_bars(self):
        self.assertFails("He read " + B + " twice.\n", "never in a sentence")
        self.assertFails("x\n\nThe line was ━ long.\n", "never in a sentence")

    def test_prose_with_a_colon_number_is_prose(self):
        for x in ("He counted the eggs: 3", "The answer was simple: 12", "Day: 4", "Time: 10"):
            self.assertEqual(self.problems("x\n\n" + x + "\n\ny\n"), [], x)
        for x in ("Climbing Lv. 2", "Clinging Bite Lv. 1", "??? Lv. 1", "Strength: 340"):
            self.assertFails("x\n\n" + x + "\n\ny\n", "outside a window")

    def test_skills_heading(self):
        head = ["Name: --", "Race: ???", "Class: --", "Level: --", "EXP: 380", "Storage: --"]
        stats = ["Strength: 525", "Toughness: 466", "Speed: 411", "Endurance: 382", "Senses: 728"]
        ok = lambda *ls: self.assertEqual(self.problems("x\n\n" + win(*ls) + "\n\ny\n"), [], ls)
        bad = lambda words, *ls: self.assertFails("x\n\n" + win(*ls) + "\n\ny\n", words)
        ok(*head, "", *stats, "", "Skills:", "Climbing Lv. 2", "Bite Lv. 1", "??? Lv. 1")       # full sheet
        ok(*head, "", *stats)                                                       # no skills, no heading
        ok("Skills:", "Bite Lv. 1")                                                    # partial: one skill line
        ok("EXP: 380", "", "Strength: 525", "", "Skills:", "Climbing Lv. 2")           # partial across groups
        ok("Skills:", "??? Lv. 2")                                                        # the nameless skill
        bad("sit under the heading Skills:", *head, "", *stats, "", "Climbing Lv. 2", "Bite Lv. 1")
        bad("sit under the heading Skills:", "Bite Lv. 1")
        bad("sit under the heading Skills:", "Strength: 525", "", "Bite Lv. 1")
        bad("first line of the skill group", *stats, "", "Skills:", "Climbing Lv. 2", "Skills:", "Bite Lv. 1")
        bad("first line of the skill group", "Skills:", "Climbing Lv. 2", "Bite Lv. 1", "Skills:")
        bad("first line of the skill group", "Climbing Lv. 2", "Skills:", "Bite Lv. 1")
        bad("no skill lines under it", *head, "", *stats, "", "Skills:")
        bad("no empty line inside the skills group", *stats, "", "Skills:", "", "Climbing Lv. 2")
        bad("an empty line between the stats and skills groups", *stats, "Skills:", "Climbing Lv. 2")
        bad("skills come after every head and stat line", "Skills:", "Climbing Lv. 2", "", "Strength: 525")
        bad("skills come after every head and stat line", "Skills:", "", "Strength: 525")
        for wrong in ("Skills: --", "skills:", "Skills :", "SKILLS:", "Skill:", "Skills: none"):
            got = self.problems("x\n\n" + win(*stats, "", wrong, "Climbing Lv. 2") + "\n\ny\n")
            self.assertEqual(len(got), 1, (wrong, got))
            self.assertIn("heading is exactly Skills:", got[0], wrong)
        # outside a window it fails, in prose or as a stray line; prose that only mentions skills is fine
        self.assertFails("x\n\nSkills:\n\ny\n", "Skills: outside a window")
        self.assertFails("x\n\nHe looked.\nSkills:\n\ny\n", "Skills: outside a window")
        self.assertFails("x\n\nSkills:\nClimbing Lv. 2\n\ny\n", "outside a window")
        for x in ("Skills: he had two of them.", "Skills he had: two.", "His skills: climbing and biting."):
            self.assertEqual(self.problems("x\n\n" + x + "\n\ny\n"), [], x)
        # check_numbers reads the heading as no field
        self.assertEqual(F.window_fields([(1, "Skills:"), (2, "Bite Lv. 1")]), [(2, "Bite", "1")])

    def test_old_skill_shape_fails(self):
        """Skill ranks are "Name Lv. N" (author, 2026-12-17); the old "Climbing: 2" shape fails everywhere."""
        stats = ["Strength: 525", "Toughness: 466", "Speed: 411", "Endurance: 382", "Senses: 728"]
        for old in ("Climbing: 2", ": 1", "Climbing Lv 2", "Climbing lv. 2", "Climbing Lv.2", "Climbing Lvl 2"):
            got = self.problems("x\n\n" + win(*stats, "", "Skills:", old) + "\n\ny\n")
            self.assertEqual(len(got), 1, (old, got))
            self.assertIn("a skill line is exactly Name Lv. N", got[0], old)
        for old in ("【Climbing: 2】", "【: 1】", "【Climbing Lv 2】", "【Clinging Bite Lv.1】"):
            self.assertFails("x\n\n" + old + "\n\ny\n", "a skill notice is 【Name Lv. N】")
        for old in ("[Climbing Lv. 2]", "(Bite Lv. 1)", "[??? Lv. 1]", "[Climbing Lv 2]", "[Climbing: 2]"):
            self.assertFails("x\n\n" + old + "\n\ny\n", "wrong brackets")
        for stray in ("Climbing: 2", "Climbing Lv. 2", "??? Lv. 1", "Clinging Bite Lv. 3"):
            self.assertFails("x\n\n" + stray + "\n\ny\n", "outside a window")
        # a full window of Lv lines is still a window (skill lines count as sheet lines)
        self.assertEqual(self.problems("x\n\n" + win("Skills:", "Climbing Lv. 2", "Bite Lv. 2", "Clinging Bite Lv. 1", "??? Lv. 1") + "\n\ny\n"), [])

    def test_blank_stat_gives_one_message(self):
        got = self.problems("x\n\n" + win("EXP: 348", "", "Strength:", "Toughness: --") + "\n\ny\n")
        self.assertEqual(len(got), 1, got)
        self.assertIn("empty field shows --", got[0])

    def test_skill_order_checked_against_engine(self):
        import check_numbers as CN
        w = after("0011")
        sheet = E.render_sheet(w).split("\n")[1:-1]
        block = F.window_fields(list(enumerate(sheet, 1)))
        self.assertEqual(CN.block_problems(block, w, D), [])
        sk = [k for k, (_, f, _) in enumerate(block) if f not in F.FIELDS]
        self.assertGreaterEqual(len(sk), 2)
        swapped = list(block)
        a, b = sk[0], sk[1]
        swapped[a], swapped[b] = (block[a][0], block[b][1], block[b][2]), (block[b][0], block[a][1], block[a][2])
        self.assertTrue(any("order he got them" in m for m in CN.block_problems(swapped, w, D)))

    def test_engine_output_is_clean(self):
        """Everything the engine prints is already in the house format."""
        pages = []
        for ch in ("0004", "0005", "0008", "0009", "0010", "0011"):
            w = after(ch)
            pages.append(E.render_sheet(w))
            pages.append(E.render_sheet(w, only=["EXP", "Strength", "Climbing"]))
        world = E.replay(PLAN, D)
        notes = [n["text"] for r in world.records for n in r["notices"]]
        self.assertIn("【EXP +150】", notes)
        self.assertIn("【Clinging Bite Lv. 1】", notes)
        for n in notes:
            self.assertTrue(F.is_notice(n), n)
        d = E.Data()
        d.people = {"bren": {"name": "Bren Hollis", "level": 14, "class": "hunter", "exp": 21900,
                             "skills": {"tracking": 5, "spear": 5, "lunge": 5, "snare": 4}},
                    "kid": {"name": "Tam", "level": 0}}
        hw = E.World(d)
        pages += [E.render_sheet(hw, "bren"), E.render_sheet(hw, "kid")]
        self.assertIn("Strength: 3,800", pages[-2])
        self.assertIn("Class: --", pages[-1])
        text = "Start.\n\n" + "\n\nHe read it.\n\n".join(pages) + "\n\nEnd.\n"
        self.assertEqual(F.format_problems(text), [])
        for p in pages:
            self.assertTrue(p.startswith(B + "\n") and p.endswith("\n" + B))
            for line in p.split("\n")[1:-1]:
                self.assertTrue(line == "" or F.is_sheet_line(line), line)


class Export(unittest.TestCase):
    def chapter(self):
        sheet = E.render_sheet(after("0010"))
        return ("# Chapter 10: The Crack\n\nHe climbed. *Easy now.*\nStill climbing.\n\n【Bite Lv. 2】\n\nShe tore free.\n\n---\n\n"
                "Night. He checked again.\n\n" + sheet + "\n\nThe claw came away.\n")

    def test_txt_keeps_system_lines(self):
        text = self.chapter()
        out = X.render_txt(text)
        sheet = E.render_sheet(after("0010"))
        self.assertIn("\n\n" + sheet + "\n\n", out)                     # every line, both bars, the group gaps
        self.assertEqual(out.count("\n\n" + B), 1)
        self.assertIn("\n\n【Bite Lv. 2】\n\n", out)
        self.assertIn("He climbed. \u2018Easy now.\u2019 Still climbing.", out)
        self.assertIn("\n\n***\n\n", out)
        self.assertNotIn("Crack", out)
        body = sheet.split("\n")
        self.assertEqual(len(body), 19)                                 # 2 bars + 6 head + 5 stats + Skills: + 3 skills + 2 gaps
        self.assertIn("Strength: --", out)

    def test_partial_sheet_three_lines_out(self):
        text = "x\n\n" + win("Strength: 340", "Toughness: 343", "Endurance: 301") + "\n\ny\n"
        self.assertEqual(X.render_txt(text), "x\n\n" + win("Strength: 340", "Toughness: 343", "Endurance: 301") + "\n\ny\n")

    def test_html_one_line_each(self):
        h = X.render_html(self.chapter())
        self.assertIn('<p class="sys">【Bite Lv. 2】</p>', h)
        self.assertIn('<p class="sys">' + B + "</p>", h)
        self.assertIn('<p class="sys">&nbsp;</p>', h)                    # the empty lines between groups
        self.assertIn("<i>Easy now.</i>", h)

    def test_mixed_paragraph_refused(self):
        with self.assertRaises(X.ExportError):
            X.render_txt("He looked.\n【EXP +80】\n")
        with self.assertRaises(X.ExportError):
            X.render_txt("x\n\n" + win("EXP: 5") + "\nHe looked.\n")

    def test_old_chapters_unchanged(self):
        """Chapters with no system text export exactly as before (exports/0001-0003.txt)."""
        root = TOOLS.parent
        for n in ("0001", "0002", "0003"):
            src = next((root / "chapters").glob(f"arc-*/{n}.md"), None)
            exp = root / "exports" / f"{n}.txt"
            if src is None:
                continue                                    # rewritten after the 2026-12-21 restart; old text in archive/
            if exp.exists():
                self.assertEqual(X.render_txt(src.read_text(encoding="utf-8")), exp.read_text(encoding="utf-8"), n)


class PlanningDocs(unittest.TestCase):
    """Outlines 0004-0010, system-math.md and the arc plan quote display values regenerated from the engine."""
    FILES = [*(f"outlines/{n:04d}.md" for n in range(4, 11)), "bible/system-math.md", "plot/arcs/arc-01.md",
             "plot/threads-open.md", "bible/power-system.md", "STATE.md"]

    def test_no_old_format_left(self):
        r = subprocess.run([sys.executable, str(TOOLS / "game" / "regen_display.py"), "check", *self.FILES],
                           cwd=TOOLS.parent, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_check_sees_old_values_in_plain_text(self):
        for bad in ('stops on "Race: Unreadable" first', "name blank, race unreadable, no class",
                    'shows "race: unreadable" and', "Strength: 3.4 in prose", "notice `[EXP +3]` here"):
            with tempfile.TemporaryDirectory() as t:
                p = pathlib.Path(t) / "x.md"
                p.write_text("Plan.\n\n" + bad + "\n", encoding="utf-8")
                r = subprocess.run([sys.executable, str(TOOLS / "game" / "regen_display.py"), "check", str(p)],
                                   capture_output=True, text=True)
                self.assertEqual(r.returncode, 1, bad)

    def test_sheet_blocks_are_house_format(self):
        for f in self.FILES:
            parts = (TOOLS.parent / f).read_text(encoding="utf-8").split("```")
            for block in parts[1::2]:
                if F.BAR in block:
                    self.assertEqual(F.format_problems("x\n\n" + block.strip("\n") + "\n\ny\n"), [], f)


class Lint(unittest.TestCase):
    def lint(self, text):
        with tempfile.TemporaryDirectory() as t:
            p = pathlib.Path(t) / "0010.md"
            p.write_text(text, encoding="utf-8")
            return subprocess.run([sys.executable, str(TOOLS / "lint_chapter.py"), str(p)], capture_output=True, text=True)

    def test_system_lines_exempt_from_prose_rules(self):
        sheet = E.render_sheet(after("0011"))
        r = self.lint("He woke.\n\n" + sheet + "\n\nHe blinked at it.\n\n【Bite Lv. 2】\n\nHe got up.\n")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("0 hit(s)", r.stdout)

    def test_format_errors_fail_lint(self):
        r = self.lint("He woke.\n\n[EXP +80]\n\n" + win("Strength: 3.40") + "\n\nHe got up.\n")
        self.assertEqual(r.returncode, 1)
        self.assertIn("SYSTEM FORMAT: wrong brackets", r.stdout)
        self.assertIn("SYSTEM FORMAT: a value with decimals", r.stdout)
        self.assertIn("system-format error(s)", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=1)
