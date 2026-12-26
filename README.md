# NCKH: Dự đoán hiệu suất chuyền may bằng Học máy có thể giải thích (Explainable AI)

**Đề tài:** Ứng dụng học máy có khả năng giải thích (Explainable AI) trong dự đoán hiệu suất chuyền may và hỗ trợ điều chỉnh nguồn lực sản xuất  
**Đơn vị:** Bộ môn Kỹ thuật Dệt May – Khoa Cơ khí, ĐH Bách khoa TP.HCM  
**Quy mô nhóm:** 2 thành viên | **Thời gian dự kiến:** 12 tuần *(có thể giãn lên 14–16 tuần nếu trùng mùa thi)*

## Thành viên & Phân vai
- **Nguyễn Hoàng Quang Luật (TV1) — Nghiệp vụ Dệt May, Dữ liệu & Báo cáo:**
  - Đầu mối liên hệ GVHD, quản lý tiến độ trên GitHub.
  - Chuẩn hóa kiến thức ngành may (SMV, WIP, `idle_time`, `no_of_style_change`).
  - Làm sạch dữ liệu, phân tích khám phá (EDA), diễn giải kết quả SHAP và kiểm thử giao diện demo.
- **Nguyễn Cửu Nguyên Khoa (TV2) — Mô hình Học máy & Demo:**
  - Thiết lập pipeline chia tập dữ liệu theo thời gian.
  - Huấn luyện, so sánh các mô hình (Ridge, Random Forest, XGBoost, LightGBM).
  - Chạy phân tích SHAP và đóng gói web demo Streamlit (*what-if*).
- **Cả hai cùng làm:** Đọc tài liệu đi trước, phân tích sai số (*error analysis*), viết báo cáo, làm slide và tập phản biện.

> **Mẹo cho nhóm 2 người:** Hẹn họp nhanh **30 phút/tuần** (trực tiếp hoặc Google Meet) để kiểm tra bảng công việc và giải thích cho nhau hiểu phần mình làm — tránh tình trạng người kia không hiểu code/báo cáo khi ra hội đồng.

---

## Bảng phân công công việc (12 tuần)

### Giai đoạn 1: Khởi động & Tổng quan tài liệu (Tuần 1–3)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra (Deliverable) |
| :---: | :---: | :--- | :---: | :--- |
| [x] | 1 | Tạo repo GitHub, mời thành viên, tạo cấu trúc thư mục (`data/`, `literature/`, `notebooks/`, `app/`, `report/`) | TV1 | Repo hoạt động + bảng phân công |
| [x] | 1 | Tải dữ liệu *Garment Worker Productivity* (UCI/Kaggle) và lập bảng giải thích ý nghĩa 15 biến | TV1 | `data/garments_worker_productivity.csv` + mô tả biến |
| [ ] | 1–2 | Đọc 2 bài nền tảng (Imran et al., 2019; Sabuj et al., 2023) + mỗi bạn tìm đọc thêm 3 bài trên Google Scholar | TV1, TV2 | `literature/review_table.md` (tổng 6–8 bài) |
| [ ] | 2–3 | Chốt khoảng trống nghiên cứu (Research Gap) & viết đề cương ngắn 2–3 trang | TV1, TV2 | File đề cương trong `report/` |
| [ ] | 3 | Gửi đề cương xin ý kiến GVHD & hỏi lịch đăng ký NCKH Khoa Cơ khí | TV1 | Ghi chú góp ý từ GVHD |

### Giai đoạn 2: Làm sạch dữ liệu & Mô hình ML (Tuần 4–7)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra (Deliverable) |
| :---: | :---: | :--- | :---: | :--- |
| [ ] | 4 | Làm sạch dữ liệu: kiểm tra thiếu (`wip`), sửa nhãn lỗi (`department`), kiểm tra ngoại lai | TV1 | `notebooks/01_data_cleaning.ipynb` |
| [ ] | 4–5 | Phân tích khám phá (EDA) tách riêng *sewing* và *finishing*; vẽ biểu đồ năng suất theo thời gian/chuyền | TV1 | `notebooks/02_eda.ipynb` + nhận xét |
| [ ] | 5–6 | Chia train/test **theo thứ tự thời gian** (tránh rò rỉ dữ liệu) & chạy mô hình mốc (Linear/Ridge Regression) | TV2 | `notebooks/03_baseline_model.ipynb` |
| [ ] | 6–7 | Huấn luyện, tinh chỉnh và so sánh Random Forest, XGBoost, LightGBM (MAE, RMSE, R²) | TV2 | `notebooks/04_model_comparison.ipynb` + bảng chỉ số |
| [ ] | 7 | Soát lại kết quả chéo & phân tích các ca mô hình dự đoán sai nhiều nhất (*error analysis*) | TV1, TV2 | Ghi chú nguyên nhân sai số |

### Giai đoạn 3: Giải thích SHAP & Demo (Tuần 8–9)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra (Deliverable) |
| :---: | :---: | :--- | :---: | :--- |
| [ ] | 8 | Chạy phân tích SHAP (biểu đồ tổng quan + 2–3 ví dụ chuyền/ngày cụ thể) | TV2 | Biểu đồ lưu trong `report/figures/` |
| [ ] | 8 | Diễn giải yếu tố ảnh hưởng mạnh nhất & đề xuất giải pháp IE/cân bằng chuyền/giảm WIP | TV1 | Bản nháp mục "Thảo luận" |
| [ ] | 9 | Làm web demo đơn giản bằng Streamlit (dự đoán + thử kịch bản "what-if") | TV2 | Thư mục `app/` chạy được |
| [ ] | 9 | Dùng thử web demo, bắt lỗi nhập liệu và chụp ảnh màn hình minh họa cho báo cáo | TV1 | Ảnh chụp demo + danh sách sửa lỗi (nếu có) |

### Giai đoạn 4: Báo cáo & Nghiệm thu (Tuần 10–12)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra (Deliverable) |
| :---: | :---: | :--- | :---: | :--- |
| [ ] | 10 | Viết phần Đặt vấn đề, Tổng quan tài liệu & Phương pháp (+ vẽ sơ đồ pipeline) | TV1 | Bản nháp `report/` (phần 1–3) |
| [ ] | 10 | Viết phần Kết quả thực nghiệm, Bảng so sánh, Giải thích kỹ thuật mô hình & Hạn chế | TV2 | Bản nháp `report/` (phần 4–5) |
| [ ] | 11 | Đọc chéo sửa lỗi cho nhau, chuẩn hóa trích dẫn bằng Zotero/Mendeley (IEEE hoặc APA) | TV1, TV2 | Bản hoàn chỉnh gửi GVHD duyệt |
| [ ] | 11–12 | Chỉnh sửa theo góp ý GVHD, làm slide thuyết trình, tập dượt hỏi–đáp phản biện | TV1, TV2 | Slide bảo vệ + Repo hoàn chỉnh |

---

## Quy ước đánh dấu
- `[ ]` Chưa làm / Đang làm
- `[x]` Đã hoàn thành
- Đặt tên file có hậu tố rõ ràng nếu cùng sửa (ví dụ: `02_eda_v1.ipynb`) để không ghi đè mất bài nhau.
