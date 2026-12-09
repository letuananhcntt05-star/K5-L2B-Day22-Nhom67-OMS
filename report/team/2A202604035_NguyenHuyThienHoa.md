# Báo cáo cá nhân Day 22 OMS

- **Họ tên:** Nguyễn Huy Thiên Hòa
- **MSSV:** 2A202604035
- **GitHub:** `HoaNguyen1903`
- **Vai trò:** Người C — Nhóm 67 (Ca chiều `class-b`)

## Phần việc phụ trách

- **Cài đặt và kiểm tra môi trường:**
  - Thiết lập `.venv`, cài đặt `requirements.txt`, chạy `pytest -q` (33/33 test pass) và `python -m oms_lab preflight --config config/lab.yaml` (`OFFLINE_READY`).
  - Cài đặt gói ảnh ca chiều `class-b-student` bằng `python -m oms_lab install-pack --pack "../class-b-student"` (20 ảnh `d22_wb01.jpg`–`d22_wb20.jpg`, tạo `qc/pack_manifest.jsonl`).
  - Tham gia calibration 4 ảnh `d22_c01`–`d22_c04` cùng nhóm để thống nhất quy ước `seat`, `belt`, `child_seat`, `can_review`.
- **Gán nhãn OMS lượt 1 (task `class-b-Nhom67-OMS`, job 3 + job 4: `d22_wb11.jpg`–`d22_wb20.jpg`):**
  - Sửa prelabel từ `data/prelabels/work_noisy.xml` theo ảnh gốc và `docs/GUIDELINE.md`.
- **Gán độc lập lần 2:**
  - `class-b-Nhom67-OMS-double`: `d22_wb08.jpg` (vẽ mới từ ảnh trống, không xem bản của Người B).
  - `class-b-Nhom67-Pose-double`: `d22_wb08.jpg`, `d22_wb13.jpg`, `d22_wb20.jpg` (17 điểm theo trái/phải ảnh, gắn thuộc tính `seat` khớp với box OMS).

## Đóng góp và kiểm chéo

- **Kiểm tra trước prelabel `work_noisy.xml`:** Chạy `normalize` và `check` phát hiện 3 `ERROR` (`E_SEAT_LAYOUT` ở `d22_wb11.jpg`, `E_SCHEMA` thiếu `belt` ở `d22_wb12.jpg` và `d22_wb19.jpg`) và 1 `REVIEW` (`R_DUP_SEAT` ở `d22_wb14.jpg`).
- **Kiểm chéo trực quan trên ảnh gốc `w11`–`w20`:** Phát hiện các lỗi mà checker tự động không bắt được để sửa và ghi chú cho Reviewer:
  - **Nhầm lớp `person` ↔ `item`:** `d22_wb12.jpg` (`S5` là thùng carton), `d22_wb16.jpg` (`S3` là balo đỏ), `d22_wb19.jpg` (`S3` là balo đỏ).
  - **Thiếu box `person` / `child_seat`:** `d22_wb11.jpg` thiếu `person` ở `S5`; `d22_wb13.jpg`, `d22_wb17.jpg`, `d22_wb18.jpg` thiếu `person` (trẻ em) trong `child_seat` ở `S3`; `d22_wb20.jpg` thiếu `person` (trẻ em) ở `S5`; `d22_wb15.jpg` thiếu `child_seat` ở `S5` và gán nhầm `age=adult` cho trẻ ở `S5`.
- **Một ca điển hình đã giải quyết (`d22_wb14.jpg` và `d22_wb13.jpg`):**
  - Tại `d22_wb14.jpg`, checker báo `R_DUP_SEAT` (2 box `person` cùng `S3`). Sau khi đối chiếu ảnh gốc, xác nhận chỉ có 1 người lớn ngồi ở `S3` (không phải trường hợp người lớn bế trẻ), nên đã xóa box trùng và cập nhật `belt=not_fastened`.
  - Tại `d22_wb13.jpg`, trẻ nằm trong `child_seat` ở `S3` trong điều kiện tối nên đã bổ sung box `person` (`age=child`, `can_review=true`, `occluded=true`, `belt=unknown`) và kiểm tra scope pose 17 điểm để báo Reviewer đối chiếu.
- **Thực hiện gán độc lập lần 2** cho `w08` (OMS + Pose) và `w13`, `w20` (Pose) để Reviewer đối chiếu với Người B trước khi chốt `exports/after/`.

## Bằng chứng

- Ảnh đã xử lý: `d22_wb08.jpg`, `d22_wb11.jpg`–`d22_wb20.jpg`
- Prelabel đầu vào và kết quả kiểm tra: `data/prelabels/work_noisy.xml`, `reports/noisy/issues.csv`
- File export cá nhân đã tách sạch metadata (`before-C-oms.xml` cho `wb11`–`wb20`, `double-C-oms.xml` cho `wb08`, `double-C-pose.xml` cho `wb08`, `wb13`, `wb20`), đã được Reviewer đối chiếu và gộp vào [exports/before/](../../exports/before/), [exports/after/](../../exports/after/) (dọn tệp trung gian khỏi fork public trước khi nộp CP4).
- Task CVAT: `class-b-Nhom67-OMS` (job 3–4), `class-b-Nhom67-OMS-double` (`d22_wb08.jpg`), `class-b-Nhom67-Pose-double` (`d22_wb08.jpg`, `d22_wb13.jpg`, `d22_wb20.jpg`)
- Tài liệu báo cáo cá nhân: `report/team/2A202604035_NguyenHuyThienHoa.md`
