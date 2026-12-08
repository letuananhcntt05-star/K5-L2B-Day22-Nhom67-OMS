import csv
import importlib.util
from pathlib import Path

import yaml

from oms_lab.xmlio import write_images_xml

ROOT = Path(__file__).resolve().parents[1]
THR = yaml.safe_load((ROOT / "config/thresholds.yaml").read_text(encoding="utf-8"))
_spec = importlib.util.spec_from_file_location("double_check", ROOT / "src/double_check.py")
dc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dc)


def person(bbox=(100, 100, 300, 500), **attrs):
    base = {"seat": "S3", "age": "adult", "belt": "unknown", "can_review": "false"}
    base.update(attrs)
    return {"label": "person", "bbox": list(bbox), "occluded": False, "attributes": base}


def child_seat(bbox=(600, 300, 800, 600), seat="S5"):
    return {"label": "child_seat", "bbox": list(bbox), "occluded": False, "attributes": {"seat": seat}}


def skeleton(seat="S3", shift=None, states=None, swap=None):
    points = []
    for pid in range(1, 18):
        x, y = 100.0 + pid * 30, 100.0 + pid * 20
        points.append({"id": pid, "state": "visible", "x": x, "y": y})
    by_id = {p["id"]: p for p in points}
    for pid, (dx, dy) in (shift or {}).items():
        by_id[pid]["x"] += dx
        by_id[pid]["y"] += dy
    for pid, state in (states or {}).items():
        by_id[pid]["state"] = state
    if swap:
        a, b = swap
        by_id[a]["x"], by_id[b]["x"] = by_id[b]["x"], by_id[a]["x"]
        by_id[a]["y"], by_id[b]["y"] = by_id[b]["y"], by_id[a]["y"]
    return {"label": "person", "points": points, "attributes": {"seat": seat}}


def image(name, boxes=(), poses=()):
    return {"name": name, "width": 960, "height": 640, "boxes": list(boxes), "poses": list(poses)}


def run(tmp_path, first_images, second_images, **kw):
    first, second = tmp_path / "first.xml", tmp_path / "second.xml"
    write_images_xml(first_images, first)
    write_images_xml(second_images, second)
    return dc.compare_files(first, second, THR, **kw)


def test_identical_annotations_have_no_disagreement(tmp_path):
    img = [image("d22_wb08.jpg", [person(), child_seat()], [skeleton()])]
    result = run(tmp_path, img, img)
    assert result["rows"] == []
    assert result["summary"]["pairs"] == 2
    assert result["summary"]["pose_pairs"] == 1


def test_missing_box_attribute_and_low_iou_are_reported(tmp_path):
    first = [image("d22_wb11.jpg", [person(), child_seat()])]
    # lượt 2: thiếu child_seat, belt khác, box người lệch đủ để IoU < 0.85 nhưng vẫn ghép (>= 0.5)
    second = [image("d22_wb11.jpg", [person(bbox=(130, 100, 330, 500), belt="not_fastened")])]
    result = run(tmp_path, first, second)
    issues = " | ".join(row["issue"] for row in result["rows"])
    assert "Chỉ lượt 1 có box child_seat" in issues
    assert "belt unknown ≠ not_fastened" in issues
    assert "IoU" in issues
    assert result["summary"]["only_first"] == 1
    assert result["summary"]["pairs_disagree"] == 1


def test_wrong_seat_and_age_are_reported(tmp_path):
    first = [image("d22_wb13.jpg", [person(seat="S5", age="child", can_review="true")])]
    second = [image("d22_wb13.jpg", [person(seat="S3", age="adult", can_review="false")])]
    issue = run(tmp_path, first, second)["rows"][0]["issue"]
    for text in ("seat S5 ≠ S3", "age child ≠ adult", "can_review True ≠ False"):
        assert text in issue


def test_pose_left_right_swap_state_and_offset(tmp_path):
    first = [image("d22_wb20.jpg", poses=[skeleton()])]
    second = [image("d22_wb20.jpg", poses=[skeleton(swap=(6, 7), states={1: "occluded"}, shift={10: (40, 0)})])]
    issue = run(tmp_path, first, second)["rows"][0]["issue"]
    assert "đảo trái/phải ảnh cặp 6/7" in issue
    assert "1(visible→occluded)" in issue
    assert "10(40px)" in issue
    assert "6(" not in issue.split("lệch vị trí:")[-1]


def test_pose_only_in_one_pass_and_outside_points(tmp_path):
    first = [image("d22_wb13.jpg", poses=[skeleton("S3"), skeleton("S5", states={16: "outside"})])]
    second = [image("d22_wb13.jpg", poses=[skeleton("S5", states={16: "outside"})])]
    result = run(tmp_path, first, second)
    assert len(result["rows"]) == 1
    assert "seat=S3: chỉ lượt 1" in result["rows"][0]["issue"]


def test_cli_compares_only_common_images_and_writes_review_log_format(tmp_path):
    first = [image("d22_wb07.jpg", [person()]), image("d22_wb08.jpg", [person()])]
    second = [image("d22_wb08.jpg", [person(age="child")])]
    write_images_xml(first, tmp_path / "a.xml")
    write_images_xml(second, tmp_path / "b.xml")
    out = tmp_path / "out"
    code = dc.main(["--first", str(tmp_path / "a.xml"), "--second", str(tmp_path / "b.xml"),
                    "--out", str(out), "--manifest", str(tmp_path / "none.jsonl")])
    assert code == 0
    with (out / "disagreements.csv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        assert tuple(reader.fieldnames) == dc.REVIEW_LOG_COLUMNS
        rows = list(reader)
    assert [row["image"] for row in rows] == ["d22_wb08.jpg"]
    assert rows[0]["status"] == "open"
    assert (out / "summary.json").is_file()
