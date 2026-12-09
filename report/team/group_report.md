# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

**Ca và gói:** nhóm 67, lớp L2B, ca chiều. Gói `class-b-student`: 20 ảnh bài làm `d22_wb01.jpg`–`d22_wb20.jpg`, đều 960×640. Gói được cài bằng `install-pack`, lệnh này kiểm SHA-256 của từng ảnh. Manifest nộp ở [qc/pack_manifest.jsonl](../../qc/pack_manifest.jsonl) và giữ nguyên như lệnh tạo ra.

| Nhóm ảnh | Ảnh | Việc |
|---|---|---|
| Ảnh trống, OMS + pose | `wb01`, `wb03`, `wb04`, `wb05`, `wb08`, `wb09` | Vẽ OMS và pose |
| Ảnh trống, chỉ OMS | `wb02`, `wb06`, `wb07`, `wb10` | Vẽ OMS |
| Prelabel lỗi, chỉ OMS | `wb11`, `wb12`, `wb14`–`wb19` | Sửa `work_noisy.xml` |
| Prelabel lỗi, OMS + pose | `wb13`, `wb20` | Sửa OMS, gán pose |
| Gán độc lập lần 2 | OMS `wb08`, `wb11`, `wb13`, `wb15`, `wb17`; pose `wb08`, `wb13`, `wb20` | Task CVAT riêng, người gán khác lượt 1 |

Manifest xác nhận `pose_required=true` đúng 8 ảnh `wb01`, `wb03`, `wb04`, `wb05`, `wb08`, `wb09`, `wb13`, `wb20`, và `prelabel=noisy` đúng 10 ảnh `wb11`–`wb20`.

**Seat map áp dụng:** [`config/seat_maps/zoe_rear.json`](../../config/seat_maps/zoe_rear.json) (`zoe_rear_v1`). Camera nhìn băng ghế sau Renault Zoe.

| Mã | Trạng thái | Quy ước nhóm |
|---|---|---|
| S1, S2 (hàng trước) | `not_present` | Camera không thấy. Không bao giờ gán; gán vào là lỗi `E_SEAT_LAYOUT`. |
| S3 | `observable` | Chỗ ngồi bên trái ảnh |
| S4 | `observable` | Chỗ giữa băng sau. Chỉ dùng khi hông nằm giữa; trong bộ ảnh thường trống. |
| S5 | `observable` | Chỗ ngồi bên phải ảnh |

Ghế xác định theo **chỗ hông đặt lên bệ ghế**, không theo đầu/tay, và không suy từ tọa độ x của box. `child_seat` vẫn gán khi trống. `child_seat` và `person` cùng ghế là bình thường.

**Calibration:** 3 quy ước nhóm áp dụng, rút từ guideline và 4 ảnh `d22_c01`–`d22_c04`:

- Ghế trẻ (kể cả ghế trống) phải có box `child_seat`. Người nhỏ trong ghế trẻ/ghế sơ sinh là `age=child` và bật `can_review`.
- Ảnh tối, không thấy dây chéo vai–hông thì `belt=unknown`, không đoán `fastened`.
- Khóa dây và tựa đầu là bộ phận xe, không gán `item`.

Ghi chú calibration giữ trên máy, không nộp.

**Giấy phép và dữ liệu:** ảnh là cảnh tổng hợp (render) từ SVIRO, không phải người thật. Tác giả Dias da Cruz, Wasenmüller, Beise, Stifter, Stricker, *SVIRO: Synthetic Vehicle Interior Rear Seat Occupancy Dataset and Benchmark*, WACV 2020 (DFKI, https://sviro.kl.dfki.de/). Giấy phép **CC BY-NC-SA 4.0**: ghi công DFKI/SVIRO, không thương mại, phát lại thì giữ cùng giấy phép. Xem [data/licenses/SVIRO.md](../../data/licenses/SVIRO.md) và [docs/DATA_USAGE.md](../../docs/DATA_USAGE.md).

Theo quy định, nhóm **không** đưa lên fork public các file sau: JPEG của gói lớp, file zip, `data/prelabels/work_noisy.xml`, thư mục `work/` và `reports/`, ghi chú calibration và thông tin tài khoản CVAT. `.gitignore` đã chặn ảnh `d22_w*.jpg`, `data/prelabels/`, `work/`, `reports/` và `*.zip`.

Bộ dữ liệu có ba giới hạn (theo [docs/DECISIONS.md](../../docs/DECISIONS.md)):

- không có trẻ thật;
- không có nhãn dây an toàn đã duyệt, nên gold để `belt=unknown`;
- không nhìn được hàng ghế trước.

## Before/after và ca khó

**So sánh số liệu qua các mốc kiểm tra** (nguồn `reports/noisy/summary.json`, `reports/before/summary.json`, `reports/after/summary.json`, `reports/compare/compare.json`):

| Mốc | Ảnh | Box | Pose | `ERROR` | `REVIEW` | Ghi chú |
|---|---:|---:|---:|---:|---:|---|
| Prelabel gốc (`work_noisy.xml`, `w11`–`w20`) | 10 | 19 | 0 | 3 | 1 | `E_SEAT_LAYOUT` (`wb11` S1), 2 `E_SCHEMA` thiếu `belt` (`wb12`, `wb19`), `R_DUP_SEAT` (`wb14` S3) |
| `exports/before/` (lượt 1: A + B + C) | 20 | 41 | 10 | 0 | 8 | 8 `R_PENDING` (`can_review=true` cho 8 trẻ); hết lỗi schema nhưng còn bất đồng `occluded`, `belt`, bbox tối và pose |
| `exports/after/` (sau review & đối chiếu) | 20 | 41 | 10 | 0 | 8 | Chỉ còn 8 `R_PENDING` đã xác nhận trên 8 trẻ (`wb04, 05, 08, 13, 15, 17, 18, 20`); 0 `R_CHILD_REVIEW_FLAG`, 0 `R_DUP_SEAT`, 0 `R_SCOPE` |

Chi tiết tiền xử lý prelabel gốc (`work_noisy.xml`, 10 ảnh, 19 box, **3 ERROR, 1 REVIEW**) đã được Người C xử lý ở lượt 1:

- `d22_wb11.jpg`: sửa `E_SEAT_LAYOUT` (box gán ghế `S1` → `S3`) và bổ sung box `person` thiếu ở `S5`.
- `d22_wb12.jpg` và `d22_wb19.jpg`: bổ sung `belt=not_fastened` cho `person` (hết `E_SCHEMA`), đổi nhầm lớp `person` → `item` cho thùng carton (`wb12` S5) và balo đỏ (`wb19` S3).
- `d22_wb14.jpg`: kiểm ảnh gốc xác nhận chỉ có 1 người lớn ở `S3` (`R_DUP_SEAT`), xóa box trùng và đặt `belt=not_fastened`.
- Các lỗi thiếu box không do checker báo (`wb13, wb17, wb18, wb20` thiếu trẻ/child_seat; `wb15` thiếu `child_seat` S5 và gán nhầm `age=adult`; `wb16` S3 nhầm balo thành `person`) đều đã được phát hiện và sửa ở bản `before`.

**Đối chiếu hai lượt gán độc lập (`src/double_check.py`):**

1. **OMS (`reports/double/oms/disagreements.csv` — 5 ảnh `wb08, wb11, wb13, wb15, wb17`, 14/14 cặp box khớp, 0 box thừa/thiếu, 4 bất đồng):**
   - `d22_wb11.jpg` (`faf3e914a3845084-b1` S3 và `faf3e914a3845084-b2` S5): bất đồng `occluded False ≠ True`. Trên ảnh gốc, phần chân dưới của cả hai hành khách bị cắt tại cạnh dưới `y=640` → Reviewer cập nhật `occluded=1` theo lượt 2 (A).
   - `d22_wb13.jpg` (`b3c031e8f6ed0651-b2` `child_seat` S3): bất đồng `occluded False ≠ True`. Nôi trẻ bị trẻ che phía trước và bị cắt tại cạnh trái/dưới ảnh → cập nhật `occluded=1`.
   - `d22_wb13.jpg` (`b3c031e8f6ed0651-b1` `person` S3): bất đồng `belt not_fastened ≠ unknown`. Ảnh gốc vùng nôi ở `S3` rất tối, không đủ căn cứ nhìn rõ dây chéo vai–hông trên thân trẻ → chốt `belt=unknown` theo quy ước calibration.
2. **Pose 17 (`reports/double/pose/disagreements.csv` — 3 ảnh `wb08, wb13, wb20`, 4/4 cặp skeleton khớp, 0 đảo trái/phải ảnh, 4 bất đồng):**
   - `d22_wb08.jpg` S3 (`845c2db7baf30990-p1`): khác trạng thái vai/khuỷu trái ảnh `7, 9` (`visible` ở B vs `occluded` ở C) và lệch hông/gối `12(24px), 13(23px), 14(23px)`. Kiểm tra ảnh phóng to cho thấy tay trái ảnh hạ tự nhiên xuống đùi và lộ rõ vai `7`, khuỷu `9` (trong khi tay kia vắt ngang trước ngực đến `10`), nên giữ `7, 9` là `visible` và chỉnh khớp hông `12, 13` về đúng đường cạp quần `(323, 405)` và `(266, 400)`.
   - `d22_wb08.jpg` S5 (`845c2db7baf30990-p2`): lệch hông `12(40px), 13(57px)` và vai `6(12px)`. Đối chiếu ảnh xác nhận bản lượt 1 của Người B đặt `12, 13` đúng thắt lưng/cạp quần (bản lượt 2 đặt cao lên giữa thân) → giữ bản lượt 1.
   - `d22_wb13.jpg` S3 (`b3c031e8f6ed0651-p1`): khác trạng thái `4, 5, 6, 7` và lệch `11–17 px` ở một số khớp do ảnh rất tối. Tai phải ảnh `4` khuất phía tối giữ `outside`; tai trái ảnh `5` và hai vai `6, 7` nằm trong bóng tối sâu của nôi chuyển `occluded` (`13 visible, 3 occluded, 1 outside` → vẫn `IN_SCOPE`).
   - `d22_wb20.jpg` S5 (`899305b791615060-p1`): lệch hông/gối/cổ chân `12–28 px`. Đối chiếu ảnh xác nhận bản lượt 1 của Người B đặt khớp hông `12, 13` và gối `14, 15` chính xác hơn (bản lượt 2 đặt gối `15` lên giữa đùi, lệch 28 px) → giữ bản lượt 1.

**Ca khó và chỉnh sửa trực quan bổ sung của Reviewer (từ `before` → `after`):**

- `d22_wb18.jpg` (`child_seat` S5, `7056a4b8651142f5-b1`): khi tăng sáng ảnh kiểm tra vùng tối bên phải, Reviewer phát hiện ghế trẻ trên `S5` kéo rộng tới `x=915`, trong khi bản sửa trước đó thu hẹp còn `[569, 178, 859, 640]`. Đã mở rộng lại bbox thành `[562, 173, 915, 640]` và bật `occluded=1`.
- Chuẩn hóa `occluded=1` cho toàn bộ các box bị cắt tại biên khung hình (`y=640`, `x=0`, `x=960`) hoặc `child_seat` bị trẻ ngồi che khuất trên `wb06`–`wb09`, `wb11`–`wb15`, `wb17`–`wb20` (trừ `child_seat` S5 trống hoàn toàn trong khung ở `wb16`, `wb17`).
- **Tình trạng scope Pose 17 (8 ảnh, 10 skeleton):** Toàn bộ **10/10 skeleton đều đạt `IN_SCOPE`** (0 `UNCERTAIN_SCOPE`, 0 `OUT_OF_SCOPE`, `R_SCOPE = 0`). Ca khó/ít điểm visible nhất là `d22_wb01.jpg` S3 (`e8e680bd647e83b3-p1`: 8 `visible`, 5 `occluded` vùng đầu `1–5` do cabin tối, 4 `outside` chân `14–17`), `d22_wb05.jpg` S3 (`34a27eb5dca8b327-p1`: 12 `visible`, 5 `occluded` vùng đầu `1–5` do tay cầm nôi che ngang) và `d22_wb13.jpg` S3 (`b3c031e8f6ed0651-p1`: 13 `visible`, 3 `occluded` `[5, 6, 7]`, 1 `outside` `[4]` do nôi tối).

## QC và quyết định bàn giao

- **Phiếu QC 4:** [qc/qc_form.csv](../../qc/qc_form.csv) — đã kiểm và điền đủ 8/8 mục đều đạt **`yes`**, kèm bằng chứng ảnh/ID cụ thể bởi `nmduc2504`.
- **Review log:** [qc/review_log.csv](../../qc/review_log.csv) — 25 dòng ghi nhận đầy đủ 4 lỗi prelabel gốc, 8 bất đồng từ 2 lượt gán độc lập (4 OMS, 4 Pose), các ca sửa trực quan (`wb18` S5 bbox, chuẩn hóa `occluded`) và xác nhận 8 ca `R_PENDING` (`can_review=true` cho trẻ).
- **Quyết định đề xuất theo [RUBRIC.md](../../RUBRIC.md#release-hold-và-rework):** **Release** cho gói dữ liệu nhãn `exports/after/oms.xml` và `exports/after/pose.xml` (đã hoàn tất đủ 5/5 thành viên trong [TEAM.md](../../TEAM.md), 5/5 báo cáo cá nhân, dọn tệp trung gian ngoài phạm vi nộp và vượt qua `oms_lab verify-submission` ở CP4).
  - **Căn cứ kỹ thuật:**
    1. **0 `ERROR`** trên cả `exports/after/oms.xml` (20 ảnh, 41 box: 20 `person`, 15 `child_seat`, 6 `item`) và `exports/after/pose.xml` (8 ảnh, 10 skeleton, 100% `IN_SCOPE`, khớp 100% thuộc tính `seat` với box `person`).
    2. **Không vi phạm tiêu chí Rework:** không bỏ sót trẻ hay `child_seat` trống (8/8 trẻ đều có `age=child` và bật `can_review=true`, 0 `R_CHILD_REVIEW_FLAG`), không dùng `S1`/`S2` (0 `E_SEAT_LAYOUT`), không trùng ghế sai quy ước (0 `R_DUP_SEAT`), không có `item` dưới 20 px (cạnh ngắn 156–243 px, 0 `R_SMALL_ITEM`).
    3. **Đã đối chiếu độc lập 2 lượt và kiểm tra trực quan 100% ảnh (kể cả tăng sáng ảnh tối):** toàn bộ bất đồng về `occluded`, `belt=unknown` trong vùng tối (`wb13`), bbox ghế tối (`wb18`) và khớp pose (`wb08`, `wb13`, `wb20`) đều đã được chốt và ghi vết đầy đủ trong `qc/review_log.csv`.

## Phân công và lệnh chạy lại

**Phân công:** [TEAM.md](../../TEAM.md) (danh sách thành viên) và [PHAN_CONG.md](../../PHAN_CONG.md) (chi tiết từng người, mốc thời gian, quy tắc Git). Người gán lượt 2 luôn khác người gán lượt 1 của cùng ảnh:

- OMS `wb08`: lượt 1 Người B, lượt 2 Người C.
- OMS `wb11`, `wb13`: lượt 1 Người C, lượt 2 Người A.
- OMS `wb15`, `wb17`: lượt 1 Người C, lượt 2 Người B.
- Pose `wb08`, `wb13`, `wb20`: lượt 1 Người B, lượt 2 Người C.

**Môi trường:** Python ≥ 3.10, `.venv` tại gốc repo, `pip install -r requirements.txt`. Toàn bộ test pass, gồm 33 test gốc và 6 test của công cụ bonus. `preflight` không báo lỗi.

**Lệnh chạy lại** (từ gốc repo, `.venv` đã kích hoạt; gói ảnh giải nén cạnh thư mục repo):

```text
python -m pytest -q
python -m oms_lab preflight --config config/lab.yaml
python -m oms_lab install-pack --pack "../class-b-student"

# Kiểm prelabel gốc (baseline)
python -m oms_lab normalize --input data/prelabels/work_noisy.xml --manifest work/images.jsonl --out work/noisy
python -m oms_lab check --input work/noisy --out reports/noisy --config config/lab.yaml

# Bản trước và sau review
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare

# So hai lượt gán độc lập (bonus); work/double/ là export task double, không commit
python src/double_check.py --first exports/before/oms.xml --second work/double/oms.xml --out reports/double/oms
python src/double_check.py --first exports/before/pose.xml --second work/double/pose.xml --out reports/double/pose

# Kiểm bài nộp (CP4)
python -m oms_lab strip-metadata
python -m oms_lab verify-submission
```

Có thể chạy toàn bộ các lệnh trên bằng một lệnh: `python scripts/run_checks.py`; thêm `--verify` để chạy cả `strip-metadata` và `verify-submission`. Bước nào thiếu file thì script bỏ qua và in lý do. Mô tả công cụ bonus ở [src/README.md](../../src/README.md).
