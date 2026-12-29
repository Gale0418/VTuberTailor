"""合成座標測試，不讀取角色或模型。"""

import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_garment_motion.py"
OPTIONS = ["--badge-pct", "1", "--waist-px", "0.5", "--leak-px", "0.25",
           "--return-px", "0.1", "--min-response-px", "1"]


def fixture():
    clips = {"chest": [], "hem": []}
    for name, frames in clips.items():
        for i, angle in enumerate([0, 1, 2, 0]):
            pose = dict(pose=[angle], badge=[[0, 0], [4 + angle, 0], [0, 3]],
                        top_l=[0, 4], bottom_l=[0, 4], top_r=[8, 4], bottom_r=[8, 4],
                        chest=[angle, 2], hem=[angle, 8])
            motion = copy.deepcopy(pose)
            motion[name][1] += [0, 1, 3, 0][i]
            drive = [0, 0]
            drive[int(name == "hem")] = int(i == 1)
            frames.append(dict(frame=i, drive=drive, static=pose, dynamic=motion))
    return clips


class GarmentTests(unittest.TestCase):
    def run_cli(self, data, code, options=OPTIONS):
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(SCRIPT), "-", *options],
                                input=json.dumps(data), capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        if code == 2:
            self.assertNotIn("Traceback", result.stderr)
            self.assertEqual(result.stdout, "")
            return
        report = json.loads(result.stdout)
        self.assertEqual(report["passed"], code == 0)
        return report

    def test_matched_pose_and_delayed_response(self):
        data = fixture()
        data["chest"][2]["dynamic"]["bottom_l"][1] += 0.5
        report = self.run_cli(data, 0)
        for name in data:
            self.assertEqual(report[name]["lag_frames"], 1)
            self.assertEqual(report[name]["response_px"], 3)
            self.assertEqual(report[name]["badge_pct"], 0)
            self.assertEqual(report[name]["leak_px"], 0)

    def test_failures_include_closing_edge_both_seams_leakage_and_return(self):
        data = fixture()
        chest = data["chest"][1]["dynamic"]
        chest["badge"][2] = [5, (5**2 + 3**2)**0.5]  # 前兩邊不變，閉合邊拉長。
        chest["hem"][0] += 1
        chest["bottom_l"][0] += 1
        data["hem"][2]["dynamic"]["chest"][1] += 2
        data["hem"][2]["static"]["top_r"][1] += 1
        data["hem"][-1]["dynamic"]["hem"][0] += 0.2
        report = self.run_cli(data, 1)
        self.assertEqual(set(report["chest"]["failed"]), {"badge_pct", "left_px", "leak_px"})
        self.assertEqual(set(report["hem"]["failed"]), {"right_px", "leak_px", "return_px"})

    def test_no_motion_cannot_pass(self):
        data = fixture()
        for frame in data["chest"]:
            frame["dynamic"] = frame["static"]
        report = self.run_cli(data, 1)
        self.assertEqual(report["chest"]["failed"], ["response_px"])
        self.assertIsNone(report["chest"]["lag_frames"])

    def test_rigid_badge_rotation_passes_but_shear_and_reflection_fail(self):
        data = fixture()
        for clip in data.values():
            for frame in clip:
                for state in ("static", "dynamic"):
                    frame[state]["badge"] = [[0, 0], [5, 0], [5, 5], [0, 5]]
        moved = data["chest"][2]["dynamic"]
        moved["badge"] = [[8, 1], [8, 6], [3, 6], [3, 1]]
        self.run_cli(data, 0)
        moved["badge"] = [[0, 0], [5, 0], [8, 4], [3, 4]]
        self.assertIn("badge_pct", self.run_cli(data, 1)["chest"]["failed"])
        moved["badge"] = [[0, 0], [0, 5], [5, 5], [5, 0]]
        self.assertIn("badge_winding", self.run_cli(data, 1)["chest"]["failed"])

    def test_collinear_badge_is_not_valid_evidence(self):
        data = fixture()
        data["hem"][2]["static"]["badge"] = [[0, 0], [1, 1], [3, 3]]
        self.run_cli(data, 2)

    def test_invalid_or_incomplete_evidence(self):
        for mutate in (
            lambda d: d.pop("hem"),
            lambda d: d["chest"].clear(),
            lambda d: d["hem"].pop(),
            lambda d: d["hem"][1].update(drive=[0, 0]),
            lambda d: d["hem"][1].update(drive=[1, 1]),
            lambda d: d["hem"][1].update(frame=2),
            lambda d: d["hem"][1]["static"].update(pose=[2]),
            lambda d: d["chest"][1]["dynamic"].pop("bottom_r"),
            lambda d: d["chest"][1]["dynamic"].update(chest=[1]),
            lambda d: d["chest"][1]["dynamic"].update(chest=[True, 1]),
            lambda d: d["chest"][1]["dynamic"].update(chest=[float("nan"), 1]),
            lambda d: d["hem"][1]["static"].update(hem=[float("inf"), 2]),
            lambda d: d["hem"][1]["static"].update(badge=[[0, 0]] * 3),
            lambda d: d["hem"][1]["dynamic"]["badge"].pop(),
        ):
            with self.subTest(line=mutate.__code__.co_firstlineno):
                data = fixture()
                mutate(data)
                self.run_cli(data, 2)

    def test_thresholds_are_mandatory_and_finite(self):
        for tail in ([], ["--min-response-px", "0"], ["--min-response-px", "inf"],
                     ["--min-response-px", "nan"]):
            self.run_cli(fixture(), 2, OPTIONS[:-2] + tail)


if __name__ == "__main__":
    unittest.main()
