# Mã bài làm — Bonus nhóm 67

## `double_check.py` — so sánh hai lượt gán độc lập

Đề yêu cầu gán độc lập lần hai trên OMS `w08`, `w11`, `w13`, `w15`, `w17` và pose `w08`, `w13`, `w20`, rồi reviewer đối chiếu hai bản. Làm tay dễ bỏ sót, nên công cụ này liệt kê mọi chỗ hai người gán khác nhau, theo đúng cột của `qc/review_log.csv`.

**Đầu vào:** hai file CVAT for images 1.1. Lượt 1 là export của task chính (`exports/before/*.xml`), lượt 2 là export của task double (lưu ở `work/double/*.xml`, không commit). Công cụ chỉ so các ảnh có trong cả hai file.

**So OMS:** ghép box bằng cùng thuật toán của checker (`oms_lab.match`, greedy, IoU ≥ 0,50, ghép xuyên lớp). Sau đó báo:

- box chỉ một lượt có (thiếu/thừa người, ghế trẻ, item);
- cặp khác lớp; khác `seat`, `age`, `belt`, `can_review` (person) hoặc `seat` (child_seat, item); khác cờ `occluded`;
- IoU dưới ngưỡng rubric theo cạnh ngắn của box lượt 1 (0,70 khi cạnh 20–50 px, 0,85 khi ≥ 50 px).

**So pose:** ghép skeleton theo thuộc tính `seat`. Sau đó báo:

- skeleton chỉ một lượt có (gợi ý kiểm scope / `UNCERTAIN_SCOPE`);
- thiếu ID; khác trạng thái visible/occluded/outside;
- nghi đảo trái/phải ảnh (cặp 2/3 … 16/17 khớp chéo tốt hơn khớp thẳng);
- lệch vị trí quá 10 px khi cả hai visible (2 × dung sai visible) hoặc quá 20 px khi có điểm occluded. Điểm outside không so tọa độ.

**Lệnh** (từ gốc repo, `.venv` đã kích hoạt):

```text
python src/double_check.py --first exports/before/oms.xml --second work/double/oms.xml --out reports/double/oms
python src/double_check.py --first exports/before/pose.xml --second work/double/pose.xml --out reports/double/pose
```

Hoặc chạy cùng mọi lệnh tự kiểm: `python scripts/run_checks.py`.

**Đầu ra:** `reports/double/<oms|pose>/disagreements.csv` (cột `image,issue,status,reason,reviewer`, status mặc định `open`) và `summary.json` (số ảnh đã so, số cặp khớp, số bất đồng theo loại).

**Cách reviewer dùng:** mở từng ảnh trong CSV, xem guideline, chốt bản đúng và sửa trong task chính. Sau đó điền `status` (`fixed`, `confirmed` hoặc `ignored`), `reason`, `reviewer` và chép dòng sang `qc/review_log.csv`. Bất đồng nào giữ nguyên thì vẫn phải ghi lý do.

**Test:** `python -m pytest -q tests/test_double_check.py`. Test bao các trường hợp: hai bản giống nhau thì không báo; thiếu box; khác belt; IoU thấp; sai ghế/tuổi/`can_review`; đảo trái/phải pose; khác trạng thái điểm; điểm lệch; skeleton chỉ một lượt có; điểm outside; CLI chỉ so ảnh chung và ghi đúng cột review log.

**Giới hạn:**

- Công cụ không biết bản nào đúng, cũng không thay việc nhìn ảnh.
- Nếu cả hai người cùng bỏ sót một người/ghế trẻ, công cụ không thấy.
- Ngưỡng IoU lấy box lượt 1 làm mốc, không phải gold của Coach.
- Ghép pose theo `seat`: nếu hai lượt ghi ghế khác nhau cho cùng một người, công cụ báo "chỉ một lượt có" ở cả hai ghế.

## `../scripts/run_checks.py` — chạy lại toàn bộ lệnh tự kiểm

Chạy lần lượt: `preflight` → kiểm prelabel → `normalize` + `check` cho `before` và `after` → `compare` → `double_check`. Bước nào thiếu file thì bỏ qua và in lý do. Thêm `--verify` để chạy `strip-metadata` và `verify-submission` ở CP4.
