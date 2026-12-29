#!/usr/bin/env python3
"""python3 tests/test_plugin.py   (about ten seconds; needs macOS for the picture tests)"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "lib"))
import compare  # noqa: E402
import project as projects  # noqa: E402
from check_design import Checker  # noqa: E402


class WithProject(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp()).resolve()
        (self.dir / "App").mkdir()
        config = json.loads((ROOT / "templates/mobile-design.json").read_text())
        config.update(source="App", skip=["App/Theme.swift"])
        (self.dir / "mobile-design.json").write_text(json.dumps(config))
        self.screen = self.dir / "App/Home.swift"
        self.write("Text(\"Hi\").font(.title)")
        self.project = projects.find(self.dir / "App")

    def tearDown(self):
        shutil.rmtree(str(self.project.notes()))
        shutil.rmtree(str(self.dir))

    def write(self, line, after=0):
        self.screen.write_text("import SwiftUI\nstruct Home: View {\n    " + line + "\n}\n#Preview {\n    Color.red\n}\n")
        os.utime(str(self.screen), (time.time() + after,) * 2)

    def run_script(self, name, *words, **more):
        return subprocess.run([sys.executable, str(ROOT / "scripts" / name)] + list(words), cwd=str(more.get("cwd", self.dir)), input=more.get("said", ""),
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)

    def hook(self, event, **said):
        said = dict({"cwd": str(self.dir), "session_id": "s1"}, **said)
        done = self.run_script("hook.py", event, said=json.dumps(said))
        return done.returncode, done.stderr


class Check(WithProject):
    def test_rules(self):
        bad = {
            "colour": [".foregroundStyle(.white)", "Color(hex: 0xFF0000)", "x.opacity(on ? 1 : 0.4)", "Color.black"],
            "font": [".font(.system(size: size))", ".font(.headline)"],
            "space": [".padding(.top, 48)", "HStack(spacing: 14) {", ".padding(-3)"],
            "radius": ["RoundedRectangle(cornerRadius: 20, style: .continuous)"],
            "size": [".frame(width: 96, height: 108)", ".stroke(ink, lineWidth: 2)"],
            "shadow": [".shadow(color: ink, radius: 1)"],
            "motion": [".animation(.easeOut(duration: 0.2), value: on)"],
        }
        checker = Checker(self.project)
        for rule, lines in bad.items():
            for line in lines:
                self.assertIn(rule, checker.broken(line), line)
        for line in [".foregroundStyle(Theme.Palette.text)", ".opacity(on ? 1 : 0)", "VStack(spacing: 0) {", ".font(.rowTitle)",
                     ".frame(width: Theme.Size.avatar, height: 0)", "Text(\"Top 10\") // was .padding(12)", ".animation(Theme.Motion.card, value: on)"]:
            self.assertEqual(checker.broken(line), [], line)

    def test_only_new_values_fail(self):
        self.assertEqual(self.run_script("check_design.py").returncode, 1)
        self.assertEqual(self.run_script("check_design.py", "--accept").returncode, 0)
        self.assertEqual(self.run_script("check_design.py").returncode, 0)  # and the preview's red is not counted
        self.write("Text(\"Hi\").font(.title).padding(12)")
        done = self.run_script("check_design.py")
        self.assertEqual(done.returncode, 1)
        self.assertIn("Theme.Space", done.stdout)


class Hooks(WithProject):
    def test_silent_without_a_config(self):
        (self.dir / "mobile-design.json").unlink()
        for event in ("start", "stop"):
            self.assertEqual(self.hook(event), (0, ""))
        self.assertEqual(self.hook("edit", tool_input={"file_path": str(self.screen)}), (0, ""))

    def test_edit_reports_only_that_file(self):
        (self.dir / "App/Other.swift").write_text("import SwiftUI\nlet x = Color.red\n")
        code, words = self.hook("edit", tool_input={"file_path": str(self.screen)})
        self.assertEqual(code, 2)
        self.assertIn("Home.swift:3", words)
        self.assertNotIn("Other.swift", words)
        self.assertEqual(self.hook("edit", tool_input={"file_path": "/etc/hosts"}), (0, ""))

    def test_stop_asks_for_a_screenshot_once(self):
        self.write("Text(\"Hi\")", after=-60)
        self.hook("start")
        self.assertEqual(self.hook("stop"), (0, ""))
        self.write("Text(\"Hello\")", after=5)
        code, words = self.hook("stop")
        self.assertEqual(code, 2)
        self.assertIn("App/Home.swift", words)
        self.assertEqual(self.hook("stop", stop_hook_active=True), (0, ""))
        os.utime(str(self.project.notes() / "session-s1"), (time.time() - 60,) * 2)
        self.write("Text(\"Hello\")", after=-5)
        self.project.stamp("last-shot")
        self.assertEqual(self.hook("stop"), (0, ""))

    def test_a_model_file_needs_no_screenshot(self):
        self.write("Text(\"Hi\")", after=-60)
        self.hook("start")
        model = self.dir / "App/Model.swift"
        model.write_text("import Foundation\n")
        os.utime(str(model), (time.time() + 5,) * 2)
        self.assertEqual(self.hook("stop"), (0, ""))


@unittest.skipUnless(shutil.which("sips"), "sips is macOS only")
class Pictures(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.a, self.b = self.dir / "a/x.png", self.dir / "b/x.png"
        self.rows = [bytes([200, 100, 50]) * 101 for _ in range(100)]
        compare.write(self.a, 101, self.rows)

    def tearDown(self):
        shutil.rmtree(str(self.dir))

    def run_compare(self, *words):
        return subprocess.run([sys.executable, str(ROOT / "scripts/compare.py"), str(self.dir / "a"), str(self.dir / "b")] + list(words),
                              stdout=subprocess.PIPE, universal_newlines=True)

    def test_same(self):
        shutil.copytree(str(self.dir / "a"), str(self.dir / "b"))
        self.assertEqual(self.run_compare().returncode, 0)

    def test_a_small_change_is_found_and_placed(self):
        rows = [bytearray(r) for r in self.rows]
        for y in range(10, 15):
            rows[y][30:45] = b"\0" * 15  # 5 wide, 5 high, at (10, 10)
        compare.write(self.b, 101, rows)
        done = self.run_compare("--diff", str(self.dir / "d"), "--pairs", str(self.dir / "p"))
        self.assertEqual(done.returncode, 1)
        self.assertIn("0.248% changed, between (10, 10) and (14, 14)", done.stdout)
        wide, high, drawn = compare.read(self.dir / "d/x.png")
        self.assertEqual(compare.read(self.dir / "p/x.png")[:2], (101 * 2 + 24, 100))
        self.assertGreater(drawn[12][36], 200)
        self.assertLess(drawn[12][37], 60)

    def test_missing_sizes_and_accept(self):
        compare.write(self.b, 50, [r[:150] for r in self.rows])
        self.assertIn("different sizes", self.run_compare().stdout)
        self.b.rename(self.b.with_name("new.png"))
        done = self.run_compare()
        self.assertEqual(done.returncode, 1)
        self.assertIn("no baseline yet", done.stdout)
        self.assertIn("missing from the new shots", done.stdout)
        self.a.unlink()
        self.run_compare("--accept")
        self.assertEqual(self.run_compare().returncode, 0)


class Files(unittest.TestCase):
    def test_skills_point_at_files_that_exist(self):
        import re
        for skill in ROOT.glob("skills/*/SKILL.md"):
            for name in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]*\w)", skill.read_text()):
                self.assertTrue((ROOT / name).exists(), "{} names {}".format(skill, name))


if __name__ == "__main__":
    unittest.main()
