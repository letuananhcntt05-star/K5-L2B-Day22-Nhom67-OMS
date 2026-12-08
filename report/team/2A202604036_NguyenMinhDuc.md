# Báo cáo cá nhân Day 22 OMS

- **GitHub:** `nmduc2504` (lưu ý: đổi tên tệp này thành `<MSSV>_<HoTenKhongDau>.md` khớp với [TEAM.md](../../TEAM.md) trước khi nộp CP4)
- **Nhóm:** 67 — K5 L2B (ca chiều, gói `class-b-student`)
- **Vai trò:** **Reviewer** — tạo task CVAT, đối chiếu hai lượt gán độc lập, QC 4, review log, export before/after, viết mục 2 và 3 báo cáo nhóm

## Phần việc phụ trách

Theo phân công tại [PHAN_CONG.md](../../PHAN_CONG.md), tôi phụ trách toàn bộ quy trình thiết lập task và kiểm soát chất lượng (CP1 và CP3):

- **CP1 — Tạo 4 task CVAT cho nhóm 67 (`class-b`):**
  - `class-b-Nhom67-OMS` (20 ảnh `d22_wb01.jpg`–`d22_wb20.jpg`, labels `cvat_oms_labels.json`, segment size 5 / overlap 0 → 4 job, upload prelabel `work_noisy.xml` cho `w11`–`w20`).
  - `class-b-Nhom67-Pose` (8 ảnh `w01, w03, w04, w05, w08, w09, w13, w20`, labels `cvat_pose_labels.json`, segment size 4 / overlap 0 → 2 job).
  - `class-b-Nhom67-OMS-double` (5 ảnh `w08, w11, w13, w15, w17`, không upload prelabel).
  - `class-b-Nhom67-Pose-double` (3 ảnh `w08, w13, w20`, ảnh trống).
  - Tham gia calibration 4 ảnh `d22_c01`–`d22_c04` cùng nhóm để thống nhất quy ước `seat`, `belt`, `child_seat`, `can_review`.
- **CP3 — Tổng hợp `before`, đối chiếu 2 lượt gán, sửa và xuất `after`:**
  - Tổng hợp bản gán lượt 1 của Người A, B, C thành [exports/before/oms.xml](../../exports/before/oms.xml) (20 ảnh, 41 box) và [exports/before/pose.xml](../../exports/before/pose.xml) (8 ảnh, 10 skeleton); tổng hợp bản gán độc lập lượt 2 vào `work/double/oms.xml` và `work/double/pose.xml`.
  - Chạy `scripts/run_checks.py` (`oms_lab normalize/check/compare` và `src/double_check.py`).
  - Kiểm tra trực quan toàn bộ 20 ảnh (bao gồm tăng sáng ảnh tối và phóng to khớp pose), chốt các bất đồng và xuất [exports/after/oms.xml](../../exports/after/oms.xml) và [exports/after/pose.xml](../../exports/after/pose.xml).
  - Hoàn thiện [qc/qc_form.csv](../../qc/qc_form.csv) (8/8 câu QC 4), [qc/review_log.csv](../../qc/review_log.csv) (25 dòng log) và mục 2, mục 3 của [báo cáo nhóm](group_report.md).

## Đóng góp và kiểm chéo

- **Tổng hợp và đối chiếu hai lượt gán độc lập (`src/double_check.py`):**
  - **OMS (5 ảnh `w08, w11, w13, w15, w17`, 14/14 cặp box khớp):** Phát hiện 4 bất đồng gồm cờ `occluded` trên `d22_wb11.jpg` (`S3`, `S5`) và `d22_wb13.jpg` (`child_seat` `S3`), cùng thuộc tính `belt` trên trẻ ở `d22_wb13.jpg` (`not_fastened` ≠ `unknown`). Sau khi đối chiếu ảnh gốc, tôi chuẩn hóa `occluded=1` cho các box bị cắt biên dưới/che bởi trẻ và chốt `belt=unknown` cho `d22_wb13.jpg` vì vùng ngực trong nôi quá tối để khẳng định dây an toàn.
  - **Pose 17 (3 ảnh `w08, w13, w20`, 4/4 cặp skeleton khớp, 0 đảo trái/phải ảnh):** Xử lý 4 bất đồng khớp/trạng thái:
    - `d22_wb08.jpg` `S3`: kiểm tra ảnh phóng to xác nhận vai/khuỷu trái ảnh (`7, 9`) nhìn thấy rõ nên giữ `visible`, đồng thời chỉnh khớp hông `12, 13` về đúng đường cạp quần `(323, 405)` và `(266, 400)`.
    - `d22_wb08.jpg` `S5` và `d22_wb20.jpg` `S5`: đối chiếu ảnh xác nhận bản lượt 1 của Người B bám sát vị trí hông/gối giải phẫu hơn (bản lượt 2 bị đặt cao lên thân/đùi 28–57 px) nên giữ bản lượt 1.
    - `d22_wb13.jpg` `S3`: điều chỉnh điểm `5` (tai trái ảnh) và `6, 7` (hai vai) sang `occluded` do nằm trong bóng tối sâu của nôi, giữ `4` là `outside` (còn 13/17 điểm `visible`, đạt `IN_SCOPE`).
- **Ca khó phát hiện khi rà soát trực quan toàn bộ 20 ảnh (`d22_wb18.jpg` & chuẩn hóa `occluded`):**
  - Tại `d22_wb18.jpg`, bằng cách tăng sáng ảnh gốc để kiểm tra vùng tối phía ghế `S5`, tôi phát hiện box `child_seat` `S5` ở bản sửa lượt 1 bị thu hẹp cạnh phải còn `xbr=859` (bỏ sót phần cánh phải của ghế tối kéo tới `x=915`), nên đã mở rộng lại bbox thành `[562, 173, 915, 640]` và bật `occluded=1`.
  - Đồng bộ cờ `occluded=1` cho các box bị cắt tại biên khung hình (`y=640`, `x=0`, `x=960`) hoặc `child_seat` bị trẻ che trên `wb06`–`wb09`, `wb11`–`wb15`, `wb17`–`wb20`.
- **Kiểm tra scope và thuộc tính sau sửa:**
  - Xác nhận 8/8 trẻ (`wb04, wb05, wb08, wb13, wb15, wb17, wb18, wb20`) đều gắn `age=child` và bật `can_review=true` (0 `R_CHILD_REVIEW_FLAG`), 10/10 skeleton trên 8 ảnh đều đạt `IN_SCOPE` (ít nhất là `d22_wb01.jpg` `S3` với 8 `visible`, 5 `occluded`, 4 `outside`).

## Bằng chứng

- **XML trước và sau review (đã sạch `<meta>`):** [exports/before/oms.xml](../../exports/before/oms.xml), [exports/before/pose.xml](../../exports/before/pose.xml), [exports/after/oms.xml](../../exports/after/oms.xml), [exports/after/pose.xml](../../exports/after/pose.xml).
- **Kết quả tự kiểm (`python scripts/run_checks.py`):**
  - `pytest -q`: **39/39 test pass**.
  - `oms_lab preflight --config config/lab.yaml`: `problems: []`, exit `0`.
  - `reports/after/summary.json`: `20` ảnh, `41` box (`20 person`, `15 child_seat`, `6 item`), `10` pose, **0 `ERROR`**, **8 `REVIEW`** (toàn bộ là `R_PENDING` đã xác nhận cho 8 trẻ có `can_review=true`).
  - `reports/double/oms/summary.json`: `5` ảnh, `14` cặp khớp, `4` bất đồng (đã xử lý toàn bộ trong `exports/after/oms.xml` và ghi log).
  - `reports/double/pose/summary.json`: `3` ảnh, `4` cặp khớp, `4` bất đồng (đã xử lý toàn bộ trong `exports/after/pose.xml` và ghi log).
- **Hồ sơ QC & báo cáo nhóm:** [qc/qc_form.csv](../../qc/qc_form.csv), [qc/review_log.csv](../../qc/review_log.csv), mục 2 và 3 trong [report/team/group_report.md](group_report.md).
