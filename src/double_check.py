"""So sánh hai lượt gán độc lập (OMS box và pose 17) trên cùng ảnh.

Đầu vào là hai file CVAT for images 1.1: lượt 1 (task chính) và lượt 2 (task
double). Chỉ so các ảnh có trong cả hai file. Đầu ra:

- ``disagreements.csv`` cùng cột với ``qc/review_log.csv``
  (image,issue,status,reason,reviewer). Reviewer mở ảnh, chốt, điền
  ``reason``/``reviewer``/``status`` rồi chép dòng cần giữ sang review log.
- ``summary.json`` đếm số cặp khớp và số bất đồng.

Công cụ chỉ chỉ ra chỗ hai người gán khác nhau. Nó không biết bản nào đúng:
reviewer phải nhìn ảnh và guideline để quyết định.

Chạy từ gốc repo:

    python src/double_check.py --first exports/before/oms.xml --second work/double/oms.xml --out reports/double/oms
    python src/double_check.py --first exports/before/pose.xml --second work/double/pose.xml --out reports/double/pose
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import yaml  # noqa: E402

from oms_lab.match import match_boxes  # noqa: E402
from oms_lab.normalize import load_manifest_by_name, normalize_xml  # noqa: E402
from oms_lab.schema import iou_pass_threshold  # noqa: E402

PERSON_ATTRS = ("seat", "age", "belt", "can_review")
OTHER_ATTRS = ("seat",)
LR_PAIRS = ((2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 13), (14, 15), (16, 17))
REVIEW_LOG_COLUMNS = ("image", "issue", "status", "reason", "reviewer")


def _utf8_console() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def _box_text(box: dict) -> str:
    x1, y1, x2, y2 = (round(float(v)) for v in box["bbox"])
    return f"{box['label']} seat={box.get('seat')} [{x1},{y1},{x2},{y2}]"


def _attrs_for(box: dict) -> tuple[str, ...]:
    return PERSON_ATTRS if box["label"] == "person" else OTHER_ATTRS


def compare_boxes(first: list[dict], second: list[dict], thresholds: dict) -> tuple[list[str], dict]:
    """Return issue texts for one image and counters."""
    issues: list[str] = []
    result = match_boxes(first, second, float(thresholds.get("association_iou", 0.5)))
    stats = {"pairs": len(result["matches"]), "only_first": 0, "only_second": 0, "pairs_disagree": 0}
    for box in result["unmatched_gold"]:
        stats["only_first"] += 1
        issues.append(f"Chỉ lượt 1 có box {_box_text(box)}")
    for box in result["unmatched_pred"]:
        stats["only_second"] += 1
        issues.append(f"Chỉ lượt 2 có box {_box_text(box)}")
    for pair in result["matches"]:
        a, b = pair["gold"], pair["pred"]
        diffs = []
        if a["label"] != b["label"]:
            diffs.append(f"lớp {a['label']} ≠ {b['label']}")
        for key in sorted(set(_attrs_for(a)) | set(_attrs_for(b))):
            if a.get(key) != b.get(key):
                diffs.append(f"{key} {a.get(key)} ≠ {b.get(key)}")
        if bool(a.get("occluded")) != bool(b.get("occluded")):
            diffs.append(f"occluded {bool(a.get('occluded'))} ≠ {bool(b.get('occluded'))}")
        bar = iou_pass_threshold(a["bbox"], thresholds)
        if bar is not None and pair["iou"] < bar:
            diffs.append(f"IoU {pair['iou']:.2f} < {bar:.2f}")
        if diffs:
            stats["pairs_disagree"] += 1
            issues.append(f"Box {_box_text(a)}: " + "; ".join(diffs))
    return issues, stats


def _dist(p: dict, q: dict) -> float:
    return math.hypot(float(p["x"]) - float(q["x"]), float(p["y"]) - float(q["y"]))


def _has_xy(p: dict | None) -> bool:
    return p is not None and p.get("state") != "outside" and p.get("x") is not None


def compare_pose_pair(first: dict, second: dict, thresholds: dict) -> list[str]:
    """Compare two skeletons of the same seat. Return a list of short diff texts."""
    visible_tol = 2 * float(thresholds.get("pose_visible_tol_px", 5))
    occluded_tol = float(thresholds.get("pose_occluded_tol_px", 20))
    a = {int(p["id"]): p for p in first["points"]}
    b = {int(p["id"]): p for p in second["points"]}
    diffs = []

    missing = sorted(set(range(1, 18)) - (set(a) & set(b)))
    if missing:
        diffs.append("thiếu ID " + ",".join(map(str, missing)))

    swapped: set[int] = set()
    for left, right in LR_PAIRS:
        pts = (a.get(left), a.get(right), b.get(left), b.get(right))
        if not all(_has_xy(p) for p in pts):
            continue
        same = _dist(pts[0], pts[2]) + _dist(pts[1], pts[3])
        cross = _dist(pts[0], pts[3]) + _dist(pts[1], pts[2])
        if same > 2 * occluded_tol and cross < 0.5 * same:
            swapped.update((left, right))
            diffs.append(f"nghi đảo trái/phải ảnh cặp {left}/{right}")

    state_diff, far = [], []
    for pid in range(1, 18):
        p, q = a.get(pid), b.get(pid)
        if p is None or q is None:
            continue
        if p["state"] != q["state"]:
            state_diff.append(f"{pid}({p['state']}→{q['state']})")
        if pid in swapped or not (_has_xy(p) and _has_xy(q)):
            continue
        tol = visible_tol if p["state"] == q["state"] == "visible" else occluded_tol
        d = _dist(p, q)
        if d > tol:
            far.append(f"{pid}({d:.0f}px)")
    if state_diff:
        diffs.append("trạng thái khác: " + ", ".join(state_diff))
    if far:
        diffs.append("lệch vị trí: " + ", ".join(far))
    return diffs


def compare_poses(first: list[dict], second: list[dict], thresholds: dict) -> tuple[list[str], dict]:
    issues: list[str] = []
    by_seat_a, by_seat_b = defaultdict(list), defaultdict(list)
    for pose in first:
        by_seat_a[pose.get("seat")].append(pose)
    for pose in second:
        by_seat_b[pose.get("seat")].append(pose)
    stats = {"pose_pairs": 0, "pose_only_first": 0, "pose_only_second": 0, "pose_disagree": 0}
    for seat in sorted(set(by_seat_a) | set(by_seat_b), key=str):
        la, lb = by_seat_a.get(seat, []), by_seat_b.get(seat, [])
        if len(la) > 1 or len(lb) > 1:
            issues.append(f"Pose seat={seat}: nhiều skeleton cùng ghế (lượt 1: {len(la)}, lượt 2: {len(lb)}), so tay")
            continue
        if not lb:
            stats["pose_only_first"] += 1
            issues.append(f"Pose seat={seat}: chỉ lượt 1 có skeleton (kiểm scope / UNCERTAIN_SCOPE)")
            continue
        if not la:
            stats["pose_only_second"] += 1
            issues.append(f"Pose seat={seat}: chỉ lượt 2 có skeleton (kiểm scope / UNCERTAIN_SCOPE)")
            continue
        stats["pose_pairs"] += 1
        diffs = compare_pose_pair(la[0], lb[0], thresholds)
        if diffs:
            stats["pose_disagree"] += 1
            issues.append(f"Pose seat={seat}: " + "; ".join(diffs))
    return issues, stats


def compare_files(
    first_path: Path, second_path: Path, thresholds: dict,
    manifest: dict | None = None, images: set[str] | None = None,
) -> dict:
    first = normalize_xml(first_path, manifest)
    second = normalize_xml(second_path, manifest)
    names_a = {row["file_name"]: row["image_uid"] for row in first["images"]}
    names_b = {row["file_name"]: row["image_uid"] for row in second["images"]}
    common = sorted(set(names_a) & set(names_b))
    if images:
        common = [name for name in common if name in images]

    def group(rows: list[dict]) -> dict:
        out = defaultdict(list)
        for row in rows:
            out[row["image_uid"]].append(row)
        return out

    boxes_a, boxes_b = group(first["boxes"]), group(second["boxes"])
    poses_a, poses_b = group(first["poses"]), group(second["poses"])
    rows: list[dict] = []
    totals: dict[str, int] = defaultdict(int)
    for name in common:
        uid_a, uid_b = names_a[name], names_b[name]
        image_issues: list[str] = []
        if boxes_a.get(uid_a) or boxes_b.get(uid_b):
            found, stats = compare_boxes(boxes_a.get(uid_a, []), boxes_b.get(uid_b, []), thresholds)
            image_issues += found
            for key, value in stats.items():
                totals[key] += value
        if poses_a.get(uid_a) or poses_b.get(uid_b):
            found, stats = compare_poses(poses_a.get(uid_a, []), poses_b.get(uid_b, []), thresholds)
            image_issues += found
            for key, value in stats.items():
                totals[key] += value
        rows += [{"image": name, "issue": text} for text in image_issues]
    summary = {
        "first": str(first_path),
        "second": str(second_path),
        "n_images_compared": len(common),
        "images_compared": common,
        "only_in_first_file": sorted(set(names_a) - set(names_b)),
        "only_in_second_file": sorted(set(names_b) - set(names_a)),
        "n_disagreements": len(rows),
        **dict(totals),
    }
    return {"rows": rows, "summary": summary}


def write_outputs(result: dict, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    with (out_dir / "disagreements.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=REVIEW_LOG_COLUMNS)
        writer.writeheader()
        for row in result["rows"]:
            writer.writerow({"image": row["image"], "issue": row["issue"], "status": "open", "reason": "", "reviewer": ""})
    (out_dir / "summary.json").write_text(
        json.dumps(result["summary"], indent=2, ensure_ascii=False), encoding="utf-8"
    )


def main(argv: list[str] | None = None) -> int:
    _utf8_console()
    parser = argparse.ArgumentParser(description="So sánh hai lượt gán độc lập (CVAT for images 1.1).")
    parser.add_argument("--first", required=True, help="XML lượt 1, ví dụ exports/before/oms.xml")
    parser.add_argument("--second", required=True, help="XML lượt 2 (task double)")
    parser.add_argument("--out", required=True, help="Thư mục kết quả, ví dụ reports/double/oms")
    parser.add_argument("--manifest", default=None,
                        help="Manifest để kiểm kích thước ảnh (mặc định work/images.jsonl nếu có)")
    parser.add_argument("--thresholds", default=str(ROOT / "config/thresholds.yaml"))
    parser.add_argument("--images", default="", help="Chỉ so các ảnh này, ngăn bằng dấu phẩy")
    args = parser.parse_args(argv)

    thresholds = yaml.safe_load(Path(args.thresholds).read_text(encoding="utf-8"))
    manifest_path = Path(args.manifest) if args.manifest else ROOT / "work/images.jsonl"
    manifest = load_manifest_by_name(manifest_path) if manifest_path.is_file() else None
    images = {name.strip() for name in args.images.split(",") if name.strip()} or None
    result = compare_files(Path(args.first), Path(args.second), thresholds, manifest, images)
    write_outputs(result, Path(args.out))
    summary = {k: v for k, v in result["summary"].items() if k not in {"first", "second"}}
    print(json.dumps(summary, ensure_ascii=False))
    if not result["summary"]["n_images_compared"]:
        print("Không có ảnh chung giữa hai file. Kiểm lại tên JPEG khi tạo task.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
