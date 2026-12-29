import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import smoke


class SmokeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def cli(self, *args):
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "smoke.py"), *args],
            cwd=self.root, env={**os.environ, "TMPDIR": str(self.root)},
            capture_output=True, encoding="utf-8",
        )
        self.assertTrue(result.stdout, result.stderr)
        return result.returncode, json.loads(result.stdout)

    def test_default_cleans_up_and_reports_actual_differences(self):
        code, report = self.cli()
        self.assertEqual(code, 0, report)
        self.assertTrue(report["passed"])
        self.assertTrue(report["limitations"])
        self.assertIsNone(report["output"])
        self.assertEqual(report["checks"]["identity_rgb_max"], 0)
        self.assertEqual(report["checks"]["changed_roi_rgb_max"], 24)
        self.assertEqual(report["checks"]["changed_rgb_mae"], 0.125)
        self.assertEqual(report["checks"]["alpha_pixels"]["partial"], 1)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_requested_output_is_retained_and_never_reused(self):
        out = self.root / "合成 QA"
        code, report = self.cli("--output", out)
        self.assertEqual(code, 0, report)
        self.assertEqual(report["output"], str(out.resolve()))
        saved = out / "smoke-report.json"
        self.assertEqual(json.loads(saved.read_text(encoding="utf-8")), report)
        for name in ("identity", "changed"):
            self.assertTrue((out / name / "overlay_50.png").is_file())
            self.assertTrue((out / name / "metrics.json").is_file())
        saved.write_bytes(b"keep this report")
        code, rejected = self.cli("--output", out)
        self.assertNotEqual(code, 0)
        self.assertFalse(rejected["passed"])
        self.assertEqual(saved.read_bytes(), b"keep this report")

    def test_comparator_that_misses_a_change_fails_smoke(self):
        compare = smoke.compare_overlay.compare

        def ignore_candidate(source, candidate, *args):
            return compare(source, source, *args)

        stdout = io.StringIO()
        with patch.object(smoke.compare_overlay, "compare", ignore_candidate), redirect_stdout(stdout):
            code = smoke.main([])
        report = json.loads(stdout.getvalue())
        self.assertNotEqual(code, 0)
        self.assertFalse(report["passed"])
        self.assertEqual(report["checks"]["changed_roi_rgb_max"], 0)
        self.assertEqual(report["expected_on_failure"]["changed_roi_rgb_max"], 24)


if __name__ == "__main__":
    unittest.main()
