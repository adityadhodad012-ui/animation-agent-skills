import importlib.util, os, re, subprocess, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = ["threejs-3d-scene", "blender-automation", "camera-and-lighting",
          "2d-animation-pipeline", "lip-sync-2d", "parallax-and-motion"]


def load(skill, script):
    path = os.path.join(ROOT, "skills", skill, "scripts", script)
    spec = importlib.util.spec_from_file_location(script[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestFrontmatter(unittest.TestCase):
    def test_all_skills_have_valid_frontmatter(self):
        for skill in SKILLS:
            text = open(os.path.join(ROOT, "skills", skill, "SKILL.md")).read()
            m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---", text)
            self.assertIsNotNone(m, skill)
            self.assertEqual(m.group(1).strip(), skill)
            self.assertGreater(len(m.group(2)), 40, skill)
            self.assertIn("## Common mistakes", text, skill)


class TestHelpers(unittest.TestCase):
    def test_scene_template(self):
        mod = load("threejs-3d-scene", "scene_template.py")
        html = mod.render("Demo", "0xff5533", "0x101418")
        self.assertIn("<title>Demo</title>", html)
        self.assertIn("HemisphereLight", html)
        self.assertIn("getDelta", html)
        self.assertIn("0xff5533", html)

    def test_keyframe_plan(self):
        mod = load("blender-automation", "keyframe_plan.py")
        p = mod.plan(24, [("intro", 3), ("walk", 5)])
        self.assertEqual(p["total_frames"], 192)
        self.assertEqual(p["scenes"][1]["start_frame"], 73)
        self.assertEqual(p["scenes"][1]["end_frame"], 192)

    def test_shot_list_sums_to_duration(self):
        mod = load("camera-and-lighting", "shot_list.py")
        rows = mod.shot_list(30, mod.parse_shots("wide,closeup:2,orbit"))
        self.assertEqual(rows[-1]["end"], 30)
        self.assertEqual(rows[1]["seconds"], 15)

    def test_frame_timing(self):
        mod = load("2d-animation-pipeline", "frame_timing.py")
        c = mod.chart(2, 24, 2)
        self.assertEqual(c["total_frames"], 48)
        self.assertEqual(c["drawings_needed"], 24)

    def test_viseme_map(self):
        mod = load("lip-sync-2d", "viseme_map.py")
        seq = [v for _, v in mod.visemes("mama papa")]
        self.assertEqual(seq[0], "MBP")
        self.assertIn("REST", seq)
        hindi = [v for _, v in mod.visemes("नमस्ते")]
        self.assertEqual(hindi[0], "L")

    def test_easing_endpoints_and_shape(self):
        mod = load("parallax-and-motion", "easing.py")
        vals = mod.values("ease-in-out", 25, 0.0, 100.0)
        self.assertEqual(vals[0], 0.0)
        self.assertEqual(vals[-1], 100.0)
        self.assertAlmostEqual(vals[12], 50.0, places=6)
        self.assertLess(vals[2] - vals[1], vals[12] - vals[11])  # slow start

    def test_helpers_help_runs(self):
        for skill, script in [("threejs-3d-scene", "scene_template.py"),
                              ("lip-sync-2d", "viseme_map.py")]:
            path = os.path.join(ROOT, "skills", skill, "scripts", script)
            r = subprocess.run([sys.executable, path, "--help"],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, script)
            self.assertIn("usage", r.stdout.lower())


if __name__ == "__main__":
    unittest.main()
