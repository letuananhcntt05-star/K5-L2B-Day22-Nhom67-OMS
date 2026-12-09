# Báo cáo cá nhân Day 22 OMS

- **Họ tên:** Nguyen The Tung
- **MSSV:** 2A202603320
- **Nhóm:** 67 — K5 L2B
- **Vai trò:** Người B — gán OMS, pose và gán độc lập lần 2

## Phần việc phụ trách

- **OMS lượt 1:** 5 ảnh `d22_wb06.jpg`–`d22_wb10.jpg`, task CVAT cá nhân `L2B-Nhom67-B-OMS`.
- **Pose lượt 1:** `d22_wb08.jpg`, `d22_wb09.jpg`, `d22_wb13.jpg`, `d22_wb20.jpg`, task cá nhân `L2B-Nhom67-B-Pose`.
- **Gán độc lập lần 2:** `d22_wb15.jpg`, `d22_wb17.jpg`, task cá nhân `L2B-Nhom67-B-OMS-double`, được tạo từ ảnh trống.

## Đóng góp và kiểm chéo

- Đã xuất và push bản OMS gồm **9 box** (3 `person`, 4 `child_seat`, 2 `item`) trên 5 ảnh.
- Đã xuất và push bản Pose gồm **5 skeleton** trên 4 ảnh.
- Đã xuất và push bản OMS độc lập gồm **6 box** (3 `person`, 3 `child_seat`) trên 2 ảnh, để Reviewer đối chiếu với lượt đầu.
- Kiểm tra tự động từng bản: OMS có **0 ERROR, 1 REVIEW**; Pose **0 ERROR, 0 REVIEW**; OMS độc lập **0 ERROR, 2 REVIEW**. Checker không thay thế rà soát trực quan và không tự phát hiện mọi box thiếu hoặc nhãn sai.
- Đã bật `can_review=true` cho các box đang gán `age=child`: `d22_wb08.jpg` (`845c2db7baf30990-b2`, S3), `d22_wb15.jpg` (`1d68e48fb28ae4c4-b2`, S5), `d22_wb17.jpg` (`6ff1d6acf6ed5832-b1`, S3). Checker không còn `R_CHILD_REVIEW_FLAG`; ba cảnh báo `R_PENDING` vẫn mở vì các box được đánh dấu cần review.
- Đối chiếu hai lượt độc lập, review log và các quyết định QC của nhóm: **chưa có kết quả**, chờ Reviewer.
- Có dùng trợ lý AI để hỗ trợ thiết lập, xuất XML và chạy kiểm tra; thành viên và nhóm cần rà lại nhãn trên ảnh.

## Bằng chứng

- Các XML cá nhân đã loại metadata (`before-B-oms.xml`, `before-B-pose.xml`, `double-B-oms.xml`) đã được Reviewer đối chiếu, gộp vào [exports/before/](../../exports/before/) và [exports/after/](../../exports/after/), và dọn khỏi fork public trước khi nộp CP4.
- Mã gói ảnh: `class-b-student` (ca chiều, các ảnh có tiền tố `d22_wb`).
- Pose: `845c2db7baf30990-p1`, `845c2db7baf30990-p2`, `5adaf6423f2118eb-p1`, `b3c031e8f6ed0651-p1`, `899305b791615060-p1`.
- Tự kiểm: dùng `python -m oms_lab normalize` với `work/images.jsonl`, sau đó `python -m oms_lab check` trên từng bản; kết quả cục bộ nằm trong `reports/nguoi-b-oms`, `reports/nguoi-b-pose`, `reports/nguoi-b-double` (không commit).
- Reviewer cần đối chiếu hai lượt, ghi quyết định vào `qc/review_log.csv` và gộp các bản trước/sau theo hướng dẫn nộp.
