# Train trên Kaggle bằng GitHub Actions

Luồng thử nghiệm: **Run workflow → Kaggle API → train trên CPU Kaggle → lưu model và metrics trên Kaggle**.

Demo dùng Random Forest và bộ Iris có sẵn trong scikit-learn. Không cần dataset bên ngoài hay GPU. GitHub runner chỉ cài CLI và gửi script; quá trình train chạy trên Kaggle.

## Thiết lập một lần

1. Đưa thư mục này lên một repository GitHub, giữ nguyên thư mục `.github/workflows`.
2. Trên [Kaggle API settings](https://www.kaggle.com/settings/api), tạo API token.
3. Trên GitHub, vào **Settings → Secrets and variables → Actions**:
   - Tab **Secrets**: thêm `KAGGLE_API_TOKEN` chứa token vừa tạo.
   - Tab **Variables**: thêm `KAGGLE_USERNAME` chứa username Kaggle (không phải tên hiển thị).
4. Vào **Actions → Train on Kaggle → Run workflow**.
5. Mở link trong phần Summary của workflow để xem trạng thái, log và output trên Kaggle.

Không commit token hoặc file `kaggle.json` vào repo.

## Kết quả

Script tạo một notebook/script private có slug `github-actions-training-demo` trong tài khoản Kaggle. Mỗi lần chạy cập nhật cùng slug này; nếu đã dùng slug đó cho công việc khác, đổi `id` và link trong workflow trước khi chạy.

Output trên Kaggle gồm:

- `model.joblib`: model đã train.
- `metrics.json`: accuracy và số lượng mẫu train/test.

**Workflow xanh chỉ xác nhận đã gửi job thành công**, không xác nhận train thành công. Phiên bản này không chờ train và không tải output về GitHub. Xem kết quả cuối cùng trên Kaggle.

## Thử script trên máy

```powershell
python -m pip install scikit-learn joblib
python kaggle/train.py --minutes 0.02
```

Kết quả local nằm trong `outputs/`. Muốn thử model riêng, thay nội dung `kaggle/train.py`; nếu cần dataset hoặc GPU, cập nhật metadata trong workflow tương ứng. Random Forest hiện tại dùng CPU dù bật GPU.

Tài liệu chính thức: [Kaggle CLI authentication](https://github.com/Kaggle/kaggle-cli/blob/main/skills/references/auth.md), [kernel push](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels.md), [kernel metadata](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md).

## Thử timeout với 25 phút train

Script mặc định lặp lại việc train Random Forest trên CPU trong ít nhất 25 phút, in tiến độ khoảng mỗi phút, rồi lưu model và metrics. Đây là bài thử thời gian chạy; train lặp trên cùng dữ liệu không nhằm cải thiện accuracy. Thời gian thực tế có thể vượt nhẹ 25 phút vì script hoàn thành vòng train hiện tại trước khi dừng.

Push code mới, chọn **Run workflow** để tạo run mới và theo dõi log trên Kaggle. Không dùng Re-run jobs của run cũ. GitHub vẫn chỉ gửi job, nên `timeout-minutes: 10` không giới hạn thời gian train trên Kaggle. Không cần giữ GitHub Actions chạy chờ 25 phút.

Khi hoàn tất, `metrics.json` có `completed: true`, `elapsed_seconds >= 1500` và `training_rounds`. Kiểm tra đúng phiên bản vừa gửi trên Kaggle để tránh đọc output cũ. Nếu job bị dừng trước khi hoàn tất, xem trạng thái và log phiên bản đó; script chỉ ghi model/metrics ở cuối. Thành công ở 25 phút chỉ xác nhận bài thử này chạy qua mốc đó.

Để đổi sang 30 phút, sửa `default=25` thành `default=30` trong `kaggle/train.py`. Khi chạy local có thể dùng `python kaggle/train.py --minutes 30`.
