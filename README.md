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
python kaggle/train.py
```

Kết quả local nằm trong `outputs/`. Muốn thử model riêng, thay nội dung `kaggle/train.py`; nếu cần dataset hoặc GPU, cập nhật metadata trong workflow tương ứng. Random Forest hiện tại dùng CPU dù bật GPU.

Tài liệu chính thức: [Kaggle CLI authentication](https://github.com/Kaggle/kaggle-cli/blob/main/skills/references/auth.md), [kernel push](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels.md), [kernel metadata](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md).
