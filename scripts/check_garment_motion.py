#!/usr/bin/env python3
"""唯讀比對同姿態的靜態與動態衣物追蹤點。"""

import argparse
import json
import math
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def vector(values, size, name):
    require(isinstance(values, list) and len(values) == size and size > 0
            and all(type(x) in (int, float) and math.isfinite(x) for x in values),
            f"{name} 需要 {size} 個有限數值")
    return values


def sample(data, n_pose, n_badge):
    pose = vector(data["pose"], n_pose, "pose")
    badge = data["badge"]
    require(isinstance(badge, list) and len(badge) == n_badge >= 3,
            "胸章至少需要三個頂點，順序與點數須固定")
    names = ("top_l", "bottom_l", "top_r", "bottom_r", "chest", "hem")
    points = [vector(data[name], 2, name) for name in names]
    points.extend(vector(p, 2, "badge") for p in badge)
    return pose, points


def signed_area2(points):
    # Translate to the first point before multiplying large canvas coordinates.
    x, y = points[0]
    return math.fsum((a[0] - x) * (b[1] - y) - (a[1] - y) * (b[0] - x)
                     for a, b in zip(points[1:], points[2:]))


def check_clip(frames, target, front, limits):
    require(isinstance(frames, list) and len(frames) >= 3, "至少需要起始、激發和回正三幀")
    n_pose, n_badge = len(front["pose"]), len(front["badge"])
    _, origin = sample(front, n_pose, n_badge)
    active = 0 if target == "chest" else 1
    maximum = dict.fromkeys(limits, 0.0)
    winding_error = False
    peak_drive = 0.0
    drive_frame = response_frame = None

    def record(name, value):
        require(math.isfinite(value), f"{name} 超出數值範圍")
        maximum[name] = max(maximum[name], value)

    for i, frame in enumerate(frames):
        require(type(frame["frame"]) is int and frame["frame"] == i, f"需要連續幀 {i}")
        drive = vector(frame["drive"], 2, "drive")
        require(drive[1 - active] == 0, f"第 {i} 幀同時啟動另一通道")
        pose, static = sample(frame["static"], n_pose, n_badge)
        dynamic_pose, dynamic = sample(frame["dynamic"], n_pose, n_badge)
        require(pose == dynamic_pose, f"第 {i} 幀靜態和動態姿勢不同")
        if i in (0, len(frames) - 1):
            require(not any(pose) and not any(drive), "首尾須正面且兩通道歸零")
            for points in (static, dynamic):
                record("return_px", max(map(math.dist, origin, points)))
        if abs(drive[active]) > peak_drive:
            peak_drive, drive_frame = abs(drive[active]), i
        response = math.dist(static[4 + active], dynamic[4 + active])
        if peak_drive and i < len(frames) - 1 and response > maximum["response_px"]:
            record("response_px", response)
            response_frame = i
        record("leak_px", math.dist(static[5 - active], dynamic[5 - active]))
        for points in (static, dynamic):
            record("left_px", math.dist(points[0], points[1]))
            record("right_px", math.dist(points[2], points[3]))
        # Equal perimeter edges alone can hide a shear. Add two fans of
        # diagonals in linear time, and check orientation separately.
        a, b = static[6:], dynamic[6:]
        area, moved_area = signed_area2(a), signed_area2(b)
        require(math.isfinite(area) and area != 0 and math.isfinite(moved_area),
                f"第 {i} 幀胸章面積無效")
        if moved_area == 0 or (area < 0) != (moved_area < 0):
            winding_error = True
        far = max(range(n_badge), key=lambda j: math.dist(a[0], a[j]))
        for j in range(n_badge):
            for k in {(j + 1) % n_badge, 0, far} - {j}:
                base = math.dist(a[j], a[k])
                require(0 < base < math.inf, f"第 {i} 幀胸章靜態線段無效")
                record("badge_pct", abs(math.dist(b[j], b[k]) / base - 1) * 100)

    require(peak_drive > 0, "缺少獨立激發")
    failed = [k for k, limit in limits.items()
              if (maximum[k] < limit if k == "response_px" else maximum[k] > limit)]
    if winding_error:
        failed.append("badge_winding")
    lag = None if response_frame is None else response_frame - drive_frame
    return {**maximum, "lag_frames": lag, "failed": failed}


def unique_fields(pairs):
    obj = dict(pairs)
    require(len(pairs) == len(obj), "JSON 含重複欄位")
    return obj


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 JSON 路徑，或 - 讀取標準輸入")
    for option in ("badge-pct", "waist-px", "leak-px", "return-px", "min-response-px"):
        parser.add_argument("--" + option, type=float, required=True)
    args = parser.parse_args(argv)
    limits = dict(badge_pct=args.badge_pct, left_px=args.waist_px, right_px=args.waist_px,
                  leak_px=args.leak_px, return_px=args.return_px, response_px=args.min_response_px)
    try:
        require(all(math.isfinite(x) and x >= 0 for x in limits.values())
                and args.min_response_px > 0, "門檻須為有限非負數，最小反應須大於零")
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        data = json.loads(raw, object_pairs_hook=unique_fields)
        require(isinstance(data, dict) and set(data) == {"chest", "hem"}, "需提供 chest 與 hem 兩段")
        front = data["chest"][0]["static"]
        results = {name: check_clip(data[name], name, front, limits) for name in ("chest", "hem")}
        passed = not any(clip["failed"] for clip in results.values())
        print(json.dumps({"passed": passed, "limits": limits, **results}, allow_nan=False, indent=2))
        return 0 if passed else 1
    except (ValueError, TypeError, KeyError, IndexError, OSError, OverflowError) as error:
        parser.error(f"無法判讀：{error}")


if __name__ == "__main__":
    sys.exit(main())
