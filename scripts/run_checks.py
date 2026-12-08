"""Chạy toàn bộ lệnh tự kiểm Day 22 theo đúng thứ tự trong STUDENT_LAB.md.

Từ gốc repo, trong terminal đã kích hoạt .venv:

    python scripts/run_checks.py            # before, after, compare + so lượt gán độc lập nếu có
    python scripts/run_checks.py --verify   # thêm strip-metadata và verify-submission (CP4)

Bước nào thiếu đầu vào thì bỏ qua và in lý do. Dừng ở lệnh đầu tiên lỗi.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = "config/lab.yaml"
MANIFEST = "work/images.jsonl"


def _utf8_console() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def run(*args: str) -> None:
    cmd = [sys.executable, *args]
    print("\n$ python " + " ".join(args), flush=True)
    code = subprocess.call(cmd, cwd=ROOT)
    if code != 0:
        raise SystemExit(f"Lệnh trên trả exit {code}. Sửa lỗi rồi chạy lại.")


def exists(rel: str) -> bool:
    return (ROOT / rel).is_file()


def check_stage(name: str) -> bool:
    folder = f"exports/{name}"
    if not (exists(f"{folder}/oms.xml") or exists(f"{folder}/pose.xml")):
        print(f"\n[bỏ qua] chưa có XML trong {folder}/")
        return False
    run("-m", "oms_lab", "normalize", "--input", folder, "--manifest", MANIFEST, "--out", f"work/{name}")
    run("-m", "oms_lab", "check", "--input", f"work/{name}", "--out", f"reports/{name}", "--config", CONFIG)
    print(f"-> chi tiết: reports/{name}/issues.csv")
    return True


def double_stage() -> None:
    for kind in ("oms", "pose"):
        second = f"work/double/{kind}.xml"
        first = f"exports/before/{kind}.xml"
        if not (exists(second) and exists(first)):
            print(f"\n[bỏ qua] so lượt gán độc lập {kind}: cần {first} và {second}")
            continue
        run("src/double_check.py", "--first", first, "--second", second,
            "--out", f"reports/double/{kind}", "--manifest", MANIFEST)
        print(f"-> bất đồng: reports/double/{kind}/disagreements.csv")


def main() -> None:
    _utf8_console()
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--verify", action="store_true", help="chạy thêm strip-metadata và verify-submission")
    args = parser.parse_args()

    if not exists(MANIFEST):
        raise SystemExit("Chưa có work/images.jsonl. Chạy install-pack với gói class-b-student trước.")
    run("-m", "oms_lab", "preflight", "--config", CONFIG)
    if exists("data/prelabels/work_noisy.xml"):
        run("-m", "oms_lab", "normalize", "--input", "data/prelabels/work_noisy.xml",
            "--manifest", MANIFEST, "--out", "work/noisy")
        run("-m", "oms_lab", "check", "--input", "work/noisy", "--out", "reports/noisy", "--config", CONFIG)
    has_before = check_stage("before")
    has_after = check_stage("after")
    if has_before and has_after:
        run("-m", "oms_lab", "compare", "--before", "reports/before", "--after", "reports/after",
            "--out", "reports/compare")
    double_stage()
    if args.verify:
        run("-m", "oms_lab", "strip-metadata")
        run("-m", "oms_lab", "verify-submission")
    print("\nXong. Lỗi ERROR phải sửa; REVIEW đối chiếu ảnh rồi ghi vào qc/review_log.csv.")


if __name__ == "__main__":
    main()
