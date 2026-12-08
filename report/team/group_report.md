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

_(Reviewer nmduc2504 điền.)_ Ghi tên ảnh, mã annotation khi có, bất đồng giữa hai lượt gán và cách reviewer xử lý. Nêu trường hợp pose chưa đủ scope kèm bằng chứng.

Gợi ý nguồn số liệu:

- `reports/before/summary.json` và `reports/after/summary.json`;
- `reports/compare/`;
- `reports/double/oms/disagreements.csv` và `reports/double/pose/disagreements.csv` (do `src/double_check.py` tạo).

Kết quả checker trên prelabel gốc (baseline trước khi sửa), lệnh ở mục 4: 10 ảnh, 19 box, **3 ERROR, 1 REVIEW**.

- `d22_wb11.jpg`: `E_SEAT_LAYOUT`, box gán ghế S1.
- `d22_wb12.jpg` và `d22_wb19.jpg`: `E_SCHEMA`, person thiếu `belt`.
- `d22_wb14.jpg`: `R_DUP_SEAT`, 2 person cùng ghế S3.

## QC và quyết định bàn giao

_(Reviewer nmduc2504 điền.)_ Liên kết [phiếu QC](../../qc/qc_form.csv) và [review log](../../qc/review_log.csv). Ghi Release, Hold hoặc Rework cùng căn cứ theo [rubric](../../RUBRIC.md#release-hold-và-rework).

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
