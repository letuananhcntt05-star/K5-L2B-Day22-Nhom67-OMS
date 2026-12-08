# Phân công nhóm 67 — Day 22 OMS

> Mọi người `git pull` rồi đọc file này trước khi làm. Đọc kỹ thêm: [STUDENT_LAB.md](STUDENT_LAB.md), [docs/GUIDELINE.md](docs/GUIDELINE.md), [RUBRIC.md](RUBRIC.md).
>
> **Nhóm học ca chiều → gói `class-b-student`, ảnh `d22_wb01.jpg`–`d22_wb20.jpg`.** Trong file này `wXX` = `d22_wbXX.jpg`. Task CVAT đặt tên `class-b-Nhom67-...`.
>
> Lấy `class-b-student.zip` từ trưởng nhóm, giải nén **cạnh** thư mục repo (không giải nén vào trong repo), rồi từ gốc repo chạy:
> `python -m oms_lab install-pack --pack "../class-b-student"` (sửa đường dẫn nếu để chỗ khác).
> **Không commit** ảnh `d22_wb*.jpg`, zip hay `data/prelabels/` (đã có trong `.gitignore`).

## Tóm tắt

| # | GitHub | Vai trò | Ảnh OMS (lượt 1) | Pose (lượt 1) | Gán độc lập lần 2 |
|---:|---|---|---|---|---|
| 1 | `letuananhcntt05-star` | **Trưởng nhóm**: setup, tài liệu, script kiểm, nộp bài | — | — | — |
| 2 | `ptt07042005` | **Người A**: vẽ ảnh trống + pose | `w01`–`w05` | `w01`, `w03`, `w04`, `w05` | OMS `w11`, `w13` |
| 3 | `entity-solo` | **Người B**: vẽ ảnh trống + pose | `w06`–`w10` | `w08`, `w09`, `w13`, `w20` | OMS `w15`, `w17` |
| 4 | `HoaNguyen1903` | **Người C**: sửa prelabel | `w11`–`w20` (sửa `work_noisy.xml`) | — | OMS `w08`; Pose `w08`, `w13`, `w20` |
| 5 | `nmduc2504` | **Reviewer**: tạo task CVAT, đối chiếu, QC 4, export | — | — | — |

Kiểm tra tính độc lập: người gán lần 2 luôn **khác** người gán lần 1 của cùng ảnh (w08 OMS: B ↔ C; w11, w13: C ↔ A; w15, w17: C ↔ B; pose w08, w13, w20: B ↔ C).

## Mốc thời gian (theo [CHECKPOINTS.md](CHECKPOINTS.md))

| Mốc | Phút | Việc cả nhóm |
|---|---|---|
| CP1 | 0–45 | Pull repo, cài `.venv`, cài gói ảnh của ca. Cả nhóm xem 4 ảnh calibration `d22_c01`–`c04` và thống nhất quy ước. Reviewer tạo task CVAT. |
| CP2 | 45–150 | A, B, C gán lượt 1 và lượt 2 song song. Xong thì báo Reviewer. |
| CP3 | 150–210 | Reviewer export `before`, đối chiếu, sửa, export `after`, điền QC + review log. A/B/C hỗ trợ khi được hỏi. |
| CP4 | 210–240 | Trưởng nhóm chạy `strip-metadata`, `verify-submission`, tag và nộp. Mọi người nộp URL fork trên LMS. |

## Việc chung của **mọi người**

1. `git pull`, tạo `.venv`, `pip install -r requirements.txt`, chạy `python -m pytest -q` và `python -m oms_lab preflight --config config/lab.yaml` (xem [README](README.md#cài-và-kiểm-tra)).
2. Nhận zip gói ảnh của ca, giải nén **ngoài** thư mục repo, chạy `python -m oms_lab install-pack --pack "../class-?-student"`.
3. Tham gia calibration 4 ảnh `d22_c01`–`d22_c04` (không nộp, không commit ghi chú calibration).
4. **Gửi Họ tên + MSSV cho trưởng nhóm** để điền [TEAM.md](TEAM.md). Không tự sửa TEAM.md (tránh conflict).
5. Tự viết báo cáo cá nhân: copy [report/team/MSSV_HoTen.md](report/team/MSSV_HoTen.md) thành `report/team/<MSSV>_<HoTenKhongDau>.md` (ví dụ `2A20260000_NguyenVanAn.md`), điền đủ 3 mục. **Chỉ commit file của mình.**
6. Ghi chú ca khó trong lúc gán (tên ảnh, ghế, vấn đề, lý do) và gửi Reviewer để đưa vào `review_log.csv`.

## Quy tắc gán nhãn quan trọng (tóm tắt [GUIDELINE](docs/GUIDELINE.md))

- Ghế theo **vị trí hông**: trái ảnh `S3`, giữa `S4`, phải ảnh `S5`. **Không bao giờ** dùng `S1`/`S2` (lỗi `E_SEAT_LAYOUT`).
- `child_seat` **vẫn gán khi ghế trống**. Trẻ: `age=child` + **bật `can_review`**.
- `belt=fastened` chỉ khi thấy dây chéo vai–hông; không thấy dây ở vùng nhìn được → `not_fastened`; thiếu căn cứ (tối, bị che) → `unknown`.
- Box ôm phần **nhìn thấy**; bật `occluded` khi bị che. `item` không phải bộ phận xe (khóa dây, tựa đầu… không gán).
- Pose: ID 1–17 theo **trái/phải ảnh**, không theo giải phẫu. ID chẵn = phải ảnh, ID lẻ = trái ảnh. Điểm ngoài ảnh/không suy được → `outside`, không để visible ở (0,0). Skeleton phải có thuộc tính `seat` trùng box person.
- Scope pose: ≥ 6 điểm visible và có ít nhất 1 điểm đầu (ID 1–5). Không đủ → ghi `UNCERTAIN_SCOPE` gửi Reviewer, không xóa box OMS.

---

## 1. `letuananhcntt05-star` — Trưởng nhóm (setup, tài liệu, nộp bài)

- ✅ Fork + cài đặt repo, kiểm tra pytest/preflight, cài gói `class-b-student`, commit `qc/pack_manifest.jsonl`.
- ✅ [TEAM.md](TEAM.md): đã điền thông tin nhóm. **Còn thiếu họ tên + MSSV của 4 bạn**, gửi cho trưởng nhóm.
- ✅ [report/team/group_report.md](report/team/group_report.md): mục **1. Seat map và bộ dữ liệu** và mục **4. Phân công và lệnh chạy lại**.
- ✅ Script chạy toàn bộ lệnh tự kiểm: `python scripts/run_checks.py` (thêm `--verify` ở CP4).
- ✅ Bonus: [src/double_check.py](src/double_check.py), so 2 lượt gán độc lập, xuất bất đồng đúng cột review log, có test. Hướng dẫn ở [src/README.md](src/README.md).
- ✅ Báo cáo cá nhân.
- ⏳ CP4: `strip-metadata`, `verify-submission`, kiểm `git diff --cached --name-only`, commit, tag `day22-submission`, push tag, kiểm tra fork ở cửa sổ ẩn danh.

## 2. `ptt07042005` — Người A

- **OMS lượt 1:** job 1 của task OMS chính, ảnh trống `w01`–`w05` (vẽ mới mọi `person`, `child_seat`, `item`).
- **Pose lượt 1:** job 1 của task Pose chính, `w01`, `w03`, `w04`, `w05` — mỗi người đủ scope 1 skeleton 17 điểm + `seat`.
- **Gán độc lập lần 2:** task OMS-double, ảnh `w11`, `w13` — vẽ lại **từ ảnh trống**, **không mở** job `w11`–`w20` của task chính hay XML của Người C cho tới khi Reviewer đã export cả hai bản.
- Báo cáo cá nhân.

## 3. `entity-solo` — Người B

- **OMS lượt 1:** job 2 của task OMS chính, ảnh trống `w06`–`w10`.
- **Pose lượt 1:** job 2 của task Pose chính, `w08`, `w09`, `w13`, `w20`.
- **Gán độc lập lần 2:** task OMS-double, ảnh `w15`, `w17` — gán từ ảnh trống, **không xem** bản của Người C.
- Báo cáo cá nhân.

## 4. `HoaNguyen1903` — Người C

- **OMS lượt 1:** job 3 + job 4 của task OMS chính, `w11`–`w20`. Ảnh đã có prelabel từ `work_noisy.xml` **cố ý sai** → sửa theo ảnh và guideline (ghế, tuổi, belt, box thiếu/thừa, `can_review`, `occluded`). Không giữ nguyên prelabel.
  - Checker đã bắt được (nhưng **chưa phải tất cả lỗi** — checker không phát hiện người/ghế trẻ bị thiếu box, sai tuổi, box lệch… phải nhìn ảnh từng tấm):
    - `d22_wb11.jpg`: box có `seat=S1` → ghế không tồn tại trên camera này (`E_SEAT_LAYOUT`).
    - `d22_wb12.jpg`, `d22_wb19.jpg`: box person thiếu `belt` (`E_SCHEMA`).
    - `d22_wb14.jpg`: 2 person cùng ghế `S3` (`R_DUP_SEAT`) → xem ảnh: người lớn bế trẻ thì giữ, nếu không thì sửa ghế/xóa box thừa.
- **Gán độc lập lần 2:**
  - task OMS-double: `w08` (từ ảnh trống, không xem bản Người B);
  - task Pose-double: `w08`, `w13`, `w20` (không xem pose của Người B).
- Báo cáo cá nhân.

## 5. `nmduc2504` — Reviewer

**CP1 – Tạo task CVAT** (theo [Tạo task CVAT](STUDENT_LAB.md#tạo-task-cvat)); dán labels bằng **Labels → Raw** trước khi tạo:

| Task | Ảnh | Labels | Segment / Overlap | Ghi chú |
|---|---|---|---|---|
| `<ca>-Nhom67-OMS` | 20 ảnh `w01`–`w20` | `cvat_oms_labels.json` | 5 / 0 → 4 job | Upload `data/prelabels/work_noisy.xml` (CVAT 1.1), mở `w11` kiểm box hiện đúng |
| `<ca>-Nhom67-Pose` | `w01 w03 w04 w05 w08 w09 w13 w20` | `cvat_pose_labels.json` | 4 / 0 → 2 job | Ảnh trống |
| `<ca>-Nhom67-OMS-double` | `w08 w11 w13 w15 w17` | `cvat_oms_labels.json` | — | **Không** upload prelabel |
| `<ca>-Nhom67-Pose-double` | `w08 w13 w20` | `cvat_pose_labels.json` | — | Ảnh trống |

Giao job: OMS job1 → A, job2 → B, job3+4 → C; Pose job1 → A, job2 → B; OMS-double: A (`w11`, `w13`), B (`w15`, `w17`), C (`w08`); Pose-double → C. Thử quyền sửa của từng người và quyền export ở cấp task.

**CP3 – Review:**

1. Khi A, B, C xong lượt 1: **export ngay** task chính → `exports/before/oms.xml`, `exports/before/pose.xml` (Export task dataset → CVAT for images 1.1, tắt Save images). Export 2 task double → để ở `work/double/` (không commit).
2. Lưu export 2 task double thành `work/double/oms.xml` và `work/double/pose.xml`, rồi chạy `python scripts/run_checks.py`. Script chạy checker trên `before` và công cụ so 2 lượt gán. Danh sách bất đồng nằm ở `reports/double/oms/disagreements.csv` và `reports/double/pose/disagreements.csv`, đúng cột của review log. Mở ảnh gốc, chốt và **sửa trong task chính**.
3. Xử lý mọi `ERROR`, `R_CHILD_REVIEW_FLAG` (bật `can_review` cho trẻ đã xác nhận) và giải thích các `REVIEW` còn lại.
4. Export bản sau sửa → `exports/after/oms.xml`, `exports/after/pose.xml`; chạy checker `after` + `compare`.
5. Điền `qc/qc_form.csv` (copy từ `data/templates/qc_form.csv`, đủ 8 câu yes/no/N/A + bằng chứng + người kiểm).
6. Điền `qc/review_log.csv` (copy từ `data/templates/review_log.csv`): mỗi vấn đề 1 dòng, cột `image` là tên file gốc, `status` ∈ `open/confirmed/ignored/fixed`, có `reason`, `reviewer`.
7. [group_report.md](report/team/group_report.md): mục **2. Before/after và ca khó** và mục **3. QC và quyết định bàn giao** (Release / Hold / Rework + căn cứ theo [RUBRIC](RUBRIC.md#release-hold-và-rework)).
8. Báo cáo cá nhân.

---

## Quy tắc Git để không đè nhau

| File / thư mục | Ai commit |
|---|---|
| `TEAM.md`, `PHAN_CONG.md`, `src/`, mục 1 + 4 của `group_report.md` | `letuananhcntt05-star` |
| `exports/`, `qc/qc_form.csv`, `qc/review_log.csv`, mục 2 + 3 của `group_report.md` | `nmduc2504` |
| `qc/pack_manifest.jsonl` (do `install-pack` tạo, **không sửa tay**) | `letuananhcntt05-star` |
| `report/team/<MSSV>_<HoTen>.md` | Từng người, chỉ file của mình |

- Luôn `git pull` trước khi sửa và trước khi push.
- **Không commit**: ảnh JPEG của gói lớp, file zip, `data/prelabels/`, `work/`, `reports/`, `.venv/`, file chứa tài khoản/token CVAT, ghi chú calibration. Trước khi commit chạy `git status --short` và `git diff --cached --name-only`.
- Không ai tạo hay đổi tag `day22-submission` trừ trưởng nhóm.
