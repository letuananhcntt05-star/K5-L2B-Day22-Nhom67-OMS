# Báo cáo cá nhân Day 22 OMS

Phạm Trung Thành, MSSV `2A202604050`, thành viên Nhóm 67 (L2B, ca chiều, gói `class-b-student`, GitHub `ptt07042005`, vai trò **Người A**).

## Phần việc phụ trách

Tôi phụ trách phần việc của **Người A** theo [PHAN_CONG.md](../../PHAN_CONG.md):

- **Setup và calibration (CP1):** pull repo nhóm, tạo môi trường ảo `.venv` (Python 3.12), cài phụ thuộc từ `requirements.txt`, chạy `pytest` và `preflight`, giải nén `class-b-student.zip` ngoài thư mục repo và cài gói 20 ảnh `d22_wb01.jpg`–`d22_wb20.jpg` bằng `oms_lab install-pack`. Đối chiếu 4 ảnh calibration (`d22_c01`–`d22_c04`) và quy ước seat map `zoe_rear_v1` (`S3`/`S4`/`S5`, không dùng `S1`/`S2`).
- **OMS lượt 1 (Job 1 — task `class-b-Nhom67-OMS`):** gán mới từ ảnh trống cho 5 ảnh `d22_wb01.jpg`–`d22_wb05.jpg` (tổng 8 box: 6 `person`, 2 `child_seat`).
- **Pose 17 lượt 1 (Job 1 — task `class-b-Nhom67-Pose`):** gán skeleton 17 điểm (ID 1–17 theo phía ảnh, thuộc tính `seat` khớp box `person`) cho 4 ảnh có `pose_required=true`: `d22_wb01.jpg`, `d22_wb03.jpg`, `d22_wb04.jpg`, `d22_wb05.jpg` (tổng 5 skeleton, 100% đạt `IN_SCOPE`).
- **Gán độc lập OMS lần 2 (task `class-b-Nhom67-OMS-double`):** gán lại hoàn toàn từ ảnh trống trên 2 ảnh `d22_wb11.jpg` và `d22_wb13.jpg` (tổng 5 box: 3 `person`, 1 `child_seat`, 1 `item`), **không mở** `data/prelabels/work_noisy.xml` hay job của Người C trước khi Reviewer đối chiếu.

## Đóng góp và kiểm chéo

- **Tóm tắt kết quả gán nhãn đã thực hiện:**
  - `d22_wb01.jpg`: 1 `person` (`S3`, `adult`, `belt=unknown`, `occluded=true`) + 1 skeleton `S3` (`8 visible`, `5 occluded`, `4 outside`).
  - `d22_wb02.jpg`: 1 `person` (`S5`, `adult`, `belt=unknown`, `occluded=true`).
  - `d22_wb03.jpg`: 2 `person` (`S3` và `S5`, `adult`, `belt=not_fastened`, `occluded=true`) + 2 skeleton `S3` (`10 visible`, `3 occluded`, `4 outside`) và `S5` (`11 visible`, `2 occluded`, `4 outside`).
  - `d22_wb04.jpg`: 1 `child_seat` (`S3`, `occluded=true`) + 1 `person` (`S3`, `child`, `belt=not_fastened`, `can_review=true`, `occluded=false`) + 1 skeleton `S3` (`15 visible`, `2 occluded`, `0 outside`).
  - `d22_wb05.jpg`: 1 `child_seat` (`S3`, `occluded=true`) + 1 `person` (`S3`, `child`, `belt=unknown`, `can_review=true`, `occluded=true`) + 1 skeleton `S3` (`12 visible`, `5 occluded`, `0 outside`).
- **Kiểm chéo độc lập cho Người C (`HoaNguyen1903`):** thực hiện gán OMS lần 2 độc lập trên `d22_wb11.jpg` (2 `person` ở `S3` và `S5`, `belt=not_fastened`, `occluded=true`) và `d22_wb13.jpg` (`child_seat` + `person` `age=child`, `can_review=true` ở `S3` và `item` thùng carton ở `S5`) để Reviewer (`nmduc2504`) đối chiếu với bản sửa prelabel bằng [src/double_check.py](../../src/double_check.py), giúp phát hiện lỗi ghế `S1`, thiếu/thừa box hoặc sai thuộc tính trẻ.
- **Các ca khó đã giải quyết và ghi chú gửi Reviewer:**
  - **Ca tay cầm nôi che mặt trẻ (`d22_wb05.jpg`, ghế `S3`):** trẻ sơ sinh nằm trong nôi bị tay cầm vắt ngang che trực tiếp mắt–mũi. Về OMS, tôi gán đủ cả `child_seat` và `person` (`age=child`, bật `can_review=true`, `belt=unknown`, `occluded=true`). Về Pose 17, do trán lộ phía trên tay cầm và cằm/miệng lộ phía dưới nên vùng đầu vẫn có căn cứ định vị rõ → đánh `occluded` cho `ID 1–5` (không đặt `outside`), kết hợp `12/17` điểm thân–tay–chân `visible` nên skeleton vẫn đạt `IN_SCOPE`.
  - **Ca ảnh tối và vệt nắng trên mặt ghế (`d22_wb01.jpg`, `d22_wb02.jpg`):** vùng thân người ngồi rất tối nên không đủ căn cứ kết luận dây an toàn → để `belt=unknown` đúng quy ước calibration; vệt sáng lớn ở phía dưới trái của `d22_wb02.jpg` là ánh nắng chiếu lên họa tiết mặt ghế băng sau, không gán nhầm thành `item`.
  - **Ca tay vươn sang giữa xe (`d22_wb03.jpg`):** hai người lớn ngồi ở `S3` và `S5` nhưng tay đưa vào khu vực giữa khung hình; tôi gán ghế theo vị trí hông (`S3`, `S5`, không gán `S4`) và đánh `occluded` cho cổ tay phải ảnh (`ID 10`) của người `S3` bị tay người `S5` che khuất.
- **Tự kiểm tra chất lượng trước khi bàn giao Reviewer:** chạy chuẩn hóa và kiểm tra cấu trúc cục bộ bằng `oms_lab normalize` và `oms_lab check --fail-on-confirmed-errors` trên cả 3 tập XML của Người A (OMS lượt 1, Pose lượt 1, OMS độc lập lần 2), kiểm đối chiếu 100% khớp `seat` giữa skeleton và box `person`, và rà trực quan từng box/khớp trên ảnh preview. (Có sử dụng trợ lý AI hỗ trợ kiểm tra lệnh, sinh ảnh lưới đối chiếu và rà lỗi schema; tôi tự chịu trách nhiệm rà soát lại nhãn trên từng ảnh theo [RULES.md](../../RULES.md).)

## Bằng chứng

- **Phạm vi ảnh & mã annotation (theo `oms_lab normalize` với `work/images.jsonl`):**
  - OMS lượt 1 (`d22_wb01`–`d22_wb05`): `e8e680bd647e83b3-b1`, `ec4606aa0b22007a-b1`, `736df97a23bc2eb4-b1`, `736df97a23bc2eb4-b2`, `92258c17549c4aac-b1`, `92258c17549c4aac-b2`, `34a27eb5dca8b327-b1`, `34a27eb5dca8b327-b2`.
  - Pose 17 lượt 1 (`d22_wb01`, `wb03`, `wb04`, `wb05`): `e8e680bd647e83b3-p1` (`S3`), `736df97a23bc2eb4-p1` (`S3`), `736df97a23bc2eb4-p2` (`S5`), `92258c17549c4aac-p1` (`S3`), `34a27eb5dca8b327-p1` (`S3`).
  - OMS độc lập lần 2 (`d22_wb11`, `d22_wb13`): `faf3e914a3845084-b1`, `faf3e914a3845084-b2`, `b3c031e8f6ed0651-b1`, `b3c031e8f6ed0651-b2`, `b3c031e8f6ed0651-b3`.
- **Kết quả kiểm tự động cục bộ:**
  - `python -m pytest -q`: **39/39 test pass** (33 test gốc + 6 test bonus).
  - `python -m oms_lab preflight --config config/lab.yaml`: `problems: []`, exit `0`.
  - `oms_lab check --fail-on-confirmed-errors`:
    - OMS `wb01`–`wb05`: **0 ERROR**, **2 REVIEW** (`R_PENDING` cho 2 box trẻ đã bật `can_review=true` ở `d22_wb04.jpg` và `d22_wb05.jpg`, exit `0`).
    - Pose `wb01, wb03, wb04, wb05`: **0 ERROR**, **0 REVIEW** (5/5 skeleton `IN_SCOPE`, khớp 100% `seat` với OMS, exit `0`).
    - OMS độc lập `wb11, wb13`: **0 ERROR**, **1 REVIEW** (`R_PENDING` cho box trẻ đã bật `can_review=true` ở `d22_wb13.jpg`, exit `0`).
- **Tài liệu & hồ sơ nhóm liên quan:** [TEAM.md](../../TEAM.md), [PHAN_CONG.md](../../PHAN_CONG.md), [group_report.md](group_report.md), `qc/qc_form.csv`, `qc/review_log.csv`, `exports/before/` và `exports/after/`.
