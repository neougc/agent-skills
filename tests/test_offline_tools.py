import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import safe_zone_check
import script_pacing
import txt_to_srt


class TestTxtToSrt(unittest.TestCase):
    def test_english_srt_output(self):
        script = "Stop overpaying for blind ad tests. Try modular 6-second hooks first. Ship faster."
        srt = txt_to_srt.text_to_subtitles(script, fmt="srt")
        self.assertIn("1\n00:00:00,000 --> ", srt)
        self.assertIn("Stop overpaying for blind ad tests.", srt)
        self.assertIn("3\n", srt)

    def test_vtt_and_cjk_splitting(self):
        script = "前3秒决定你的广告完播率。先用低成本分镜测出爆款钩子，再放量真人实拍。"
        vtt = txt_to_srt.text_to_subtitles(script, fmt="vtt", max_chars=18)
        self.assertTrue(vtt.startswith("WEBVTT\n"))
        self.assertIn(" --> ", vtt)
        self.assertNotIn(",", vtt.split("\n")[2])  # VTT uses dot for ms

    def test_cli_stdin_stdout(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/txt_to_srt.py"), "--format", "srt"],
            input="Hook line one. Proof line two.",
            text=True,
            capture_output=True,
            check=True,
        )
        self.assertIn("Hook line one.", proc.stdout)
        self.assertIn("-->", proc.stdout)


class TestScriptPacing(unittest.TestCase):
    def test_hook_gate_pass_and_beats(self):
        script = (
            "Your sunscreen still leaves a white cast.\n"
            "Switch to a sheer gel formula that absorbs in ten seconds flat.\n"
            "Tap below to grab the travel kit today."
        )
        rep = script_pacing.analyze_script(script, wpm=155, scene_seconds=6)
        self.assertTrue(rep["hook"]["pass_3s_gate"])
        self.assertGreaterEqual(rep["recommended_scenes"], 2)
        self.assertEqual(rep["warnings"], [])

    def test_long_hook_triggers_warning(self):
        long_hook = " ".join(["word"] * 18) + "."
        rep = script_pacing.analyze_script(long_hook)
        self.assertFalse(rep["hook"]["pass_3s_gate"])
        self.assertTrue(any("Opening hook" in w for w in rep["warnings"]))

    def test_cli_json(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/script_pacing.py"), "--json"],
            input="Fast hook here. Demo proof next.",
            text=True,
            capture_output=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        self.assertIn("estimated_seconds", data)
        self.assertIn("beats", data)


class TestSafeZoneCheck(unittest.TestCase):
    def test_safe_center_box(self):
        res = safe_zone_check.check_box(100, 500, 760, 200, platform="universal")
        self.assertTrue(res["safe"])
        self.assertEqual(res["collisions"], [])

    def test_bottom_cta_collision(self):
        res = safe_zone_check.check_box(100, 1550, 760, 200, platform="tiktok")
        self.assertFalse(res["safe"])
        self.assertTrue(any("Bottom edge" in c for c in res["collisions"]))
        self.assertLessEqual(res["recommended_origin"]["y"] + 200, 1500)

    def test_cli_exit_codes(self):
        ok = subprocess.run(
            [sys.executable, str(ROOT / "scripts/safe_zone_check.py"), "--x", "100", "--y", "600", "--width", "700", "--height", "180"],
            capture_output=True, text=True,
        )
        self.assertEqual(ok.returncode, 0)
        bad = subprocess.run(
            [sys.executable, str(ROOT / "scripts/safe_zone_check.py"), "--x", "100", "--y", "1700", "--width", "700", "--height", "180"],
            capture_output=True, text=True,
        )
        self.assertEqual(bad.returncode, 1)


if __name__ == "__main__":
    unittest.main()
