# Ghi chú bàn giao của Người A (`ptt07042005` — Phạm Trung Thành) gửi Reviewer (`nmduc2504`)

## 1. Các file XML CVAT 1.1 đã xuất sẵn (không chứa `<meta>`, đã qua `oms_lab check` 0 ERROR)

- **OMS lượt 1 (`wb01`–`wb05`, Job 1 của `class-b-Nhom67-OMS`):** `work/nguoi_a/oms_w01_w05.xml` — 5 ảnh, 8 box (`0 ERROR`, `2 REVIEW` đều là `R_PENDING` cho 2 box trẻ `wb04`, `wb05`).
- **Pose 17 lượt 1 (`wb01`, `wb03`, `wb04`, `wb05`, Job 1 của `class-b-Nhom67-Pose`):** `work/nguoi_a/pose_w01_w03_w04_w05.xml` — 4 ảnh, 5 skeleton × 17 điểm (`0 ERROR`, `0 REVIEW`, khớp 100% `seat` với OMS).
- **OMS độc lập lần 2 (`wb11`, `wb13` của `class-b-Nhom67-OMS-double`):** `work/nguoi_a/oms_double_w11_w13.xml` — 2 ảnh, 5 box (`0 ERROR`, `1 REVIEW` là `R_PENDING` cho box trẻ `wb13`). Gán hoàn toàn từ ảnh trống, không mở `work_noisy.xml` hay bài Người C.
- **Ảnh preview kiểm trực quan:** `work/nguoi_a/previews/d22_wb*_preview.jpg`.

> **Lưu ý khi nạp lên CVAT:**
> - Với Job 1 của `class-b-Nhom67-OMS` và Job 1 của `class-b-Nhom67-Pose` (thuộc riêng Người A): vào đúng Job → Menu → **Upload annotations → CVAT 1.1** để nạp XML, rồi rà nhanh từng frame và **Save**.
> - Với `class-b-Nhom67-OMS-double`: nếu task này chỉ có 1 job dùng chung cho cả A, B, C thì **không** dùng Upload annotations đè cả job (sẽ mất nhãn của B và C). Hãy vẽ 5 box của `wb11`, `wb13` theo preview, hoặc gửi trực tiếp `work/nguoi_a/oms_double_w11_w13.xml` cho Reviewer chạy `python src/double_check.py --first exports/before/oms.xml --second work/nguoi_a/oms_double_w11_w13.xml --images d22_wb11.jpg,d22_wb13.jpg --out reports/double/oms_a`.

## 2. Ca khó & điểm cần Reviewer lưu ý đưa vào `qc/review_log.csv`

| Ảnh | Ghế | Vấn đề / Ca khó | Lý do & cách xử lý của Người A |
|---|---|---|---|
| `d22_wb01.jpg` | `S3` | Ảnh rất tối ở vùng ngực và đầu; phần chân bị cắt dưới mép ảnh | `belt=unknown` (tối, không đủ căn cứ thấy dây); `occluded=true` (chân khuất mép dưới). Pose: đầu cúi và bị tóc che nên ID `1–5` đánh `occluded`, `6–13` `visible` (8/17), `14–17` `outside` → đạt `IN_SCOPE`. |
| `d22_wb02.jpg` | `S5` | Vùng ngực người ngồi tối; vệt nắng sáng chiếu xuống mặt băng ghế phía dưới bên trái (`x≈260..475`) | Xác nhận vệt sáng trên ghế chỉ là ánh nắng trên bề mặt ghế xe, không gán `item`. Người ở `S5` để `belt=unknown` do vùng thân rất tối, `occluded=true` (chân khuất mép dưới). |
| `d22_wb03.jpg` | `S3`, `S5` | Hai người lớn đều vươn tay về phía giữa khung hình | Xác định ghế theo vị trí hông (`S3` và `S5`, không gán `S4`). Vùng ngực cả hai thấy rõ không có dây chéo vai–hông → `belt=not_fastened`. Pose: cổ tay phải ảnh (`ID 10`) của người `S3` bị tay người `S5` che → `occluded`; mũ lưỡi trai che mắt phải ảnh (`ID 2`) của `S3` → `occluded`; đầu gối và cổ chân (`14–17`) đều `outside`. |
| `d22_wb04.jpg` | `S3` | Trẻ ngồi trong ghế trẻ hướng về trước | Gán cả `child_seat` (`occluded=true`, mép dưới chạm `y=639`) và `person` (`age=child`, `can_review=true`, `belt=not_fastened`, `occluded=false` vì toàn thân từ đầu tới giày nằm gọn trong khung). Pose đủ 15/17 `visible`, 2 điểm mặt nghiêng (`3, 5`) `occluded`. Checker báo `R_PENDING` theo đúng quy ước `can_review=true` cho trẻ. |
| `d22_wb05.jpg` | `S3` | Trẻ sơ sinh trong nôi; tay cầm nôi vắt ngang che trực tiếp vùng mắt–mũi | Gán `child_seat` (`occluded=true`) và `person` (`age=child`, `can_review=true`, `belt=unknown`, `occluded=true`). Pose: `ID 1–5` bị tay cầm che nhưng trán lộ phía trên và cằm/miệng lộ phía dưới nên có căn cứ định vị rõ → đánh `occluded` (không đánh `outside`); 12/17 khớp thân–tay–chân `visible` → đạt `IN_SCOPE`. Checker báo `R_PENDING` cho cờ `can_review=true`. |
| `d22_wb11.jpg` | `S3`, `S5` | Gán độc lập OMS lần 2 — hai người lớn ngồi hai bên | Cả hai người đều ở `S3` và `S5` (`S4` trống), ngực thấy rõ không có dây an toàn → `belt=not_fastened`, `occluded=true` (chân cắt mép dưới; người `S5` tay phải ảnh khuất sau lưng). |
| `d22_wb13.jpg` | `S3`, `S5` | Gán độc lập OMS lần 2 — nôi trẻ tối + thùng carton ở ghế phải | `S3`: `child_seat` (`occluded=true`) + `person` (`age=child`, `can_review=true`, `belt=unknown` do vùng nôi tối, `occluded=false`). `S5`: `item` (thùng carton xám, `occluded=false`). Checker báo `R_PENDING` cho cờ `can_review=true` của trẻ. |
