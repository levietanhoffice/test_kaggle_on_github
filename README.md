# YOLO trên Kaggle bằng GitHub Actions

**Run workflow → Kaggle → YOLOv8n train 1 epoch trên GPU → lưu weights và metrics trên Kaggle.**

Dataset public: [Ultralytics COCO128](https://www.kaggle.com/datasets/ultralytics/coco128), gồm 128 ảnh và nhãn object detection. Workflow gắn dataset bằng `dataset_sources: ['ultralytics/coco128']`; script đọc dữ liệu được Kaggle mount dưới `/kaggle/input`, không tải ảnh từ nguồn khác.

## Thiết lập và chạy

1. Trên [Kaggle API settings](https://www.kaggle.com/settings/api), tạo API token.
2. GitHub → **Settings → Secrets and variables → Actions**: thêm secret `KAGGLE_API_TOKEN` và variable `KAGGLE_USERNAME`.
3. Tài khoản Kaggle cần được phép dùng GPU và Internet, có quota GPU khả dụng. Hoàn tất xác minh nếu Kaggle yêu cầu.
4. Push code mới → **Actions → Train on Kaggle → Run workflow**.
5. Mở link trong Summary để xem log và output phiên bản vừa gửi trên Kaggle.

Không commit token hoặc `kaggle.json`. GitHub runner chỉ gửi job; workflow xanh chưa xác nhận train hoàn tất. Timeout 10 phút của GitHub không giới hạn thời gian train trên Kaggle.

## Cấu hình

- Model pretrained `yolov8n.pt`, **1 epoch**, image size **640**, batch **8**, GPU đầu tiên.
- Bật Internet để cài `ultralytics>=8.3,<9` và tải weights. Script báo lỗi nếu không có GPU.
- Script tìm dataset và tạo `/kaggle/working/data.yaml` với đường dẫn mount thực tế và class mapping chính thức.
- COCO128 dùng chung ảnh train và validation theo cấu hình chính thức. Đây là bài thử pipeline; metrics không đại diện cho khả năng tổng quát trên dữ liệu mới.
- Bài thử 25 phút đã được thay bằng 1 epoch; thời gian phụ thuộc GPU và khởi tạo môi trường.

## Output Kaggle

- `runs/yolov8n-coco128/weights/best.pt` và `last.pt`.
- `runs/yolov8n-coco128/results.csv`: loss và metrics.
- `runs/yolov8n-coco128/`: biểu đồ, ảnh minh họa.
- `metrics.json`: trạng thái hoàn tất, epoch, GPU, thời gian tổng gồm cài thư viện/tải weights/train.
- `data.yaml`: cấu hình dataset.

Slug vẫn là `github-actions-training-demo`; mỗi run cập nhật phiên bản mới. Xem đúng phiên bản vừa gửi để tránh đọc output cũ.

Muốn dùng dataset public khác, cần thay cả `dataset_sources` trong workflow và đường dẫn/class trong script cho đúng định dạng YOLO; chỉ thay URL chưa đủ.

## Kiểm tra local

```powershell
python -m unittest discover -s tests
```

Test kiểm tra tìm dataset và lỗi thiếu nhãn, không tải dữ liệu hay chạy GPU. Script train dành cho Kaggle.

Tài liệu: [Ultralytics train](https://docs.ultralytics.com/modes/train/), [COCO128 config](https://github.com/ultralytics/ultralytics/blob/main/ultralytics/cfg/datasets/coco128.yaml), [Kaggle metadata](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md).
