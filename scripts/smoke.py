#!/usr/bin/env python3
"""Exercise the standalone image QA tools with a tiny synthetic RGBA pair."""

import argparse
import json
import sys
import tempfile
from pathlib import Path

from PIL import Image

import compare_overlay
import inspect_rgba


def run_checks(folder):
    source = folder / "source.png"
    candidate = folder / "candidate.png"
    image = Image.new("RGBA", (8, 8))
    image.paste((32, 96, 160, 255), (2, 2, 6, 6))
    image.putpixel((1, 3), (0, 0, 0, 128))
    image.save(source)
    image.putpixel((3, 3), (56, 96, 160, 255))
    image.save(candidate)

    roi = (3, 3, 2, 2)
    _, inspection = inspect_rgba.inspect(source, roi)
    transform = compare_overlay.read_transform(None)
    background = [255, 255, 255]
    same = compare_overlay.compare(source, source, folder / "identity", transform, [roi], background)
    changed = compare_overlay.compare(source, candidate, folder / "changed", transform, [roi], background)
    identity = same["metrics_per_roi"]["full"]
    delta = changed["metrics_per_roi"]
    checks = {
        "alpha_pixels": inspection["alpha_pixels"],
        "roi_alpha_pixels": inspection["roi"]["alpha_pixels"],
        "identity_rgb_max": identity["composited_rgb_max_delta_0_255"],
        "identity_alpha_mae": identity["alpha_mae_0_255"],
        "changed_rgb_mae": delta["full"]["composited_rgb_mae_0_255"],
        "changed_roi_rgb_mae": delta["roi_1"]["composited_rgb_mae_0_255"],
        "changed_roi_rgb_max": delta["roi_1"]["composited_rgb_max_delta_0_255"],
    }
    # One red channel increases by 24 in both the 8x8 frame and the 2x2 ROI.
    expected = {
        "alpha_pixels": {"transparent": 47, "partial": 1, "opaque": 16},
        "roi_alpha_pixels": 4,
        "identity_rgb_max": 0,
        "identity_alpha_mae": 0,
        "changed_rgb_mae": 24 / (8 * 8 * 3),
        "changed_roi_rgb_mae": 24 / (2 * 2 * 3),
        "changed_roi_rgb_max": 24,
    }
    failures = {key: value for key, value in expected.items() if checks[key] != value}
    return {"passed": not failures, "checks": checks, "expected_on_failure": failures}


def main(argv=None):
    parser = argparse.ArgumentParser(description="以合成 RGBA 圖檢查透明度、ROI 與疊圖差異。")
    parser.add_argument("--output", type=Path, help="保留報告和影像的新目錄，省略時會自動清除暫存檔。")
    args = parser.parse_args(argv)
    report = {
        "output": None,
        "limitations": ["僅測試合成 RGBA 圖的 QA 工具，未驗證角色、Cubism Editor、Core 或 VTube Studio。"],
    }
    try:
        if args.output is None:
            with tempfile.TemporaryDirectory(prefix="vtubertailor-smoke-") as tmp:
                report.update(run_checks(Path(tmp)))
        else:
            args.output.mkdir(parents=True, exist_ok=False)
            report["output"] = str(args.output.resolve())
            report.update(run_checks(args.output))
            (args.output / "smoke-report.json").write_text(
                json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
    except Exception as exc:
        report.update(passed=False, error=str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
