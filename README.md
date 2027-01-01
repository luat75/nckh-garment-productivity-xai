# NCKH: Dự đoán Hiệu suất Chuyền may bằng Học máy có khả năng giải thích (Explainable AI)

**Tên đề tài:** Ứng dụng học máy có khả năng giải thích (Explainable AI) trong dự đoán hiệu suất chuyền may và hỗ trợ điều chỉnh nguồn lực sản xuất  
**Đơn vị:** Bộ môn Kỹ thuật Dệt May – Khoa Cơ khí, Trường ĐH Bách khoa – ĐHQG TP.HCM  
**Tiến độ hiện tại:** Đã hoàn thành 10 / 17 hạng mục (Khung dữ liệu, Tổng quan 5 bài báo, Notebooks `01`–`05`, Đề cương PDF & Web Demo *What-if* https://nckh-garment-appuctivity-xai-zpqy2cax4yfjebozsn8ha6.streamlit.app/) 
 https://luat75.github.io/nckh-garment-productivity-xai/app/demo_chuyen_may_offline.html

## Thành viên & Phân vai
- **TV1 — Nguyễn Hoàng Quang Luật (`@luat75`, Lớp CK25CDM1 – Ngành Công nghệ May):**
  - Trưởng nhóm, đầu mối liên hệ GVHD, quản lý kho mã nguồn GitHub.
  - Chuẩn hóa nghiệp vụ kỹ thuật may (SMV, WIP, chuyển đổi mã hàng), xây dựng pipeline Học máy (`01`–`05`) và ứng dụng Web Demo *What-if*.
- **TV2 — Nguyễn Cửu Nguyên Khoa (`@khoavladimir`, Ngành Quản lý Công nghiệp – QLCN):**
  - Phân tích nhận xét nghiệp vụ quản trị sản xuất / IE / Lean từ biểu đồ EDA, phân tích sai số (*error analysis*) và biểu đồ SHAP.
  - Kiểm thử các kịch bản trên Web Demo, quản lý trích dẫn tài liệu (Zotero/IEEE), chủ trì biên soạn bản thảo Báo cáo tổng kết & Slide bảo vệ.

---

## Bảng theo dõi tiến độ & Phân công công việc (12 tuần)

### Giai đoạn 1: Khởi động & Tổng quan tài liệu (Tuần 1–3)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra trên Repo |
| :---: | :---: | :--- | :---: | :--- |
| [x] | 1 | Dựng kho GitHub, thiết lập cấu trúc 5 thư mục chuẩn | Quang Luật | `data/`, `literature/`, `notebooks/`, `app/`, `report/` |
| [x] | 1 | Chuẩn hóa dữ liệu UCI & lập từ điển 15 biến theo thời điểm vận hành chuyền | Quang Luật | `data/garments_worker_productivity.csv`, `data/feature_dictionary.md` |
| [x] | 1–2 | Tổng hợp & phân tích phản biện 5 công trình quốc tế (2019–2025) | Quang Luật | `literature/review_table.md` |
| [x] | 2 | Xác định 4 khoảng trống nghiên cứu & xuất Đề cương khảo sát 5 trang | Quang Luật | `report/De_Cuong_NCKH_Du_Doan_Hieu_Suat_Chuyen_May_XAI.pdf` |
| [ ] | 3 | Gửi đề cương xin ý kiến định hướng GVHD & điều chỉnh theo góp ý | Cả nhóm | Biên bản góp ý từ GVHD |

### Giai đoạn 2: Khám phá dữ liệu & Hệ mô hình Học máy (Tuần 4–7)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra trên Repo |
| :---: | :---: | :--- | :---: | :--- |
| [x] | 4 | Làm sạch dữ liệu (`wip` khuyết ở `finishing`, lỗi nhãn `sweing`) | Quang Luật | `notebooks/01_data_cleaning.ipynb` |
| [x] | 4–5 | Phân tích khám phá dữ liệu (EDA) tách riêng `sewing` và `finishing` | Quang Luật | `notebooks/02_eda.ipynb` |
| [x] | 5–6 | Chia tập theo mốc ngày (`2015-02-26`), tách 2 kịch bản Đầu ca / Cuối ca & chạy mô hình mốc (`Ridge`) | Quang Luật | `notebooks/03_baseline_model.ipynb` |
| [x] | 6–7 | Tinh chỉnh `TimeSeriesSplit` & so sánh RF, GBR, XGBoost, LightGBM, Stacking | Quang Luật | `notebooks/04_model_comparison.ipynb` |
| [ ] | 7 | Viết báo cáo phân tích sâu nguyên nhân IE/QLCN cho Top 5 ca sai số lớn nhất (*error analysis*) | **Nguyên Khoa** | File phân tích trong `report/` |

### Giai đoạn 3: Giải thích SHAP & Ứng dụng Web Demo (Tuần 8–9)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra trên Repo |
| :---: | :---: | :--- | :---: | :--- |
| [x] | 8 | Phân tích SHAP toàn cục (Beeswarm/Bar) & Waterfall cục bộ từng ca hụt chuẩn | Quang Luật | `notebooks/05_shap_analysis.ipynb` |
| [ ] | 8 | Viết mục "Thảo luận": liên hệ kết quả SHAP với giải pháp cân bằng chuyền / Lean / điều phối WIP | **Nguyên Khoa** | Bản thảo mục Thảo luận (`report/`) |
| [x] | 9 | Xây dựng ứng dụng Web mô phỏng *What-if* (bản Offline HTML + bản Streamlit) | Quang Luật | `app/demo_chuyen_may_offline.html`, `app/streamlit_app.py` |
| [ ] | 9 | Kiểm thử kịch bản trên Web Demo, chụp hình minh họa & triển khai link Streamlit Cloud | **Nguyên Khoa** | Báo cáo kiểm thử + ảnh chụp giao diện |

### Giai đoạn 4: Hoàn thiện Báo cáo & Bảo vệ (Tuần 10–12)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra trên Repo |
| :---: | :---: | :--- | :---: | :--- |
| [ ] | 10 | Viết Báo cáo tổng kết NCKH (Phần 1–3: Đặt vấn đề, Tổng quan, Phương pháp) | **Nguyên Khoa**, Quang Luật | Bản nháp `report/` (Phần 1–3) |
| [ ] | 10–11 | Viết Báo cáo tổng kết NCKH (Phần 4–5: Kết quả thực nghiệm, Thảo luận, Kết luận & Hạn chế) | Quang Luật, **Nguyên Khoa** | Bản nháp `report/` (Phần 4–5) |
| [ ] | 11–12 | Chuẩn hóa trích dẫn IEEE (Zotero), làm Slide bảo vệ & tập dượt hỏi–đáp phản biện | Cả nhóm | Báo cáo hoàn chỉnh + Slide bảo vệ |
