# NCKH: Dự đoán hiệu suất chuyền may bằng Học máy có thể giải thích (Explainable AI)

**Đề tài:** Ứng dụng học máy có khả năng giải thích (Explainable AI) trong dự đoán hiệu suất chuyền may và hỗ trợ điều chỉnh nguồn lực sản xuất  
**Đơn vị:** Bộ môn Kỹ thuật Dệt May – Khoa Cơ khí, ĐH Bách khoa TP.HCM  
**Thời gian dự kiến:** 12 tuần

## Thành viên & Vai trò
- **TV1 (`@ten-tv1`) — Trưởng nhóm / Kỹ thuật Dệt May:** Quản lý tiến độ, liên hệ GVHD, chuẩn hóa kiến thức ngành may (SMV, WIP, `idle_time`), tổng hợp báo cáo.
- **TV2 (`@ten-tv2`) — Phân tích nghiệp vụ / QLCN:** Tổng hợp tài liệu (Literature Review), phân tích thống kê EDA, giải thích kết quả SHAP theo góc nhìn IE/Lean, thiết kế kịch bản "what-if".
- **TV3 (`@ten-tv3`) — Mô hình ML & Demo:** Tiền xử lý dữ liệu, huấn luyện & so sánh mô hình, chạy SHAP, đóng gói web demo Streamlit. *(TV1 & TV2 hỗ trợ kiểm thử và ghi chú code.)*

> **Lưu ý làm việc nhóm:** Ghi rõ tên khi tạo notebook (ví dụ: `01_eda_lan.ipynb`) để tránh ghi đè file của nhau. Không đăng dữ liệu nhạy cảm nếu sau này có xin thêm số liệu từ xưởng may.

---

## Bảng phân công công việc (12 tuần)

### Giai đoạn 1: Khởi động & Tổng quan tài liệu (Tuần 1–3)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra (Deliverable) |
| :---: | :---: | :--- | :---: | :--- |
| [ ] | 1 | Tạo repo GitHub, mời thành viên, thống nhất quy ước thư mục | TV1 | Repo hoạt động + bảng phân công |
| [ ] | 1 | Tải bộ dữ liệu *Garment Worker Productivity* (UCI/Kaggle) và mô tả ý nghĩa 15 cột | TV1, TV2 | File `data/garments_worker_productivity.csv` + file mô tả biến |
| [ ] | 1–2 | Tìm & đọc 2 bài nền tảng (Imran et al., 2019; Sabuj et al., 2023) + 5–8 bài mới trên Google Scholar | TV1, TV2, TV3 | Bảng tổng hợp tài liệu (`literature/review_table.xlsx` hoặc `.md`) |
| [ ] | 2–3 | Xác định khoảng trống nghiên cứu (Research Gap) & chốt khung đề tài | Cả nhóm | Đề cương thuyết minh ngắn 2–3 trang |
| [ ] | 3 | Gửi đề cương/kết quả bước đầu xin ý kiến GVHD & hỏi quy trình đăng ký NCKH Khoa Cơ khí | TV1 | Biên bản góp ý từ GVHD |

### Giai đoạn 2: Khám phá dữ liệu & Xây dựng mô hình (Tuần 4–7)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra (Deliverable) |
| :---: | :---: | :--- | :---: | :--- |
| [ ] | 4 | Làm sạch dữ liệu: kiểm tra thiếu (`wip`), lỗi gõ nhãn (`department`), ngoại lai | TV2, TV3 | `notebooks/01_data_cleaning.ipynb` |
| [ ] | 4–5 | Phân tích khám phá (EDA) tách riêng *sewing* và *finishing*; vẽ biểu đồ xu hướng theo thời gian/chuyền | TV2 | `notebooks/02_eda.ipynb` + nhận xét nghiệp vụ |
| [ ] | 5–6 | Thiết lập pipeline chia tập train/test **theo thời gian** (tránh rò rỉ dữ liệu) & chạy mô hình mốc (Linear/Ridge Regression) | TV3 | `notebooks/03_baseline_model.ipynb` |
| [ ] | 6–7 | Huấn luyện, tối ưu siêu tham số và so sánh Random Forest, XGBoost, LightGBM (MAE, RMSE, R²) | TV3 | `notebooks/04_model_comparison.ipynb` + bảng kết quả |
| [ ] | 7 | Phân tích các trường hợp mô hình dự đoán sai nhiều nhất (*error analysis*) dưới góc nhìn xưởng may | TV1, TV2 | Mục ghi chú nguyên nhân sai số |

### Giai đoạn 3: Giải thích SHAP & Đóng gói Demo (Tuần 8–9)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra (Deliverable) |
| :---: | :---: | :--- | :---: | :--- |
| [ ] | 8 | Chạy phân tích SHAP (biểu đồ tổng quan + biểu đồ từng chuyền/ngày cụ thể) | TV3 | Biểu đồ SHAP lưu trong `report/figures/` |
| [ ] | 8 | Diễn giải yếu tố ảnh hưởng mạnh nhất & liên hệ giải pháp cân bằng chuyền / IE / giảm WIP | TV1, TV2 | Bản thảo mục "Thảo luận" |
| [ ] | 9 | Xây dựng web demo đơn giản bằng Streamlit (nhập thông số + xem dự đoán + thử kịch bản "what-if") | TV3 | Thư mục `app/` chạy được |
| [ ] | 9 | Dùng thử demo, kiểm tra lỗi nhập liệu và tính dễ hiểu cho người không chuyên AI | TV1, TV2 | Danh sách góp ý chỉnh sửa UI |

### Giai đoạn 4: Viết báo cáo & Nghiệm thu (Tuần 10–12)
| Trạng thái | Tuần | Công việc | Phụ trách | Đầu ra (Deliverable) |
| :---: | :---: | :--- | :---: | :--- |
| [ ] | 10 | Viết phần Đặt vấn đề, Tổng quan tài liệu & Phương pháp nghiên cứu (+ vẽ sơ đồ pipeline) | TV1, TV2 | Bản nháp `report/` (phần 1–3) |
| [ ] | 10 | Viết phần Kết quả thực nghiệm, Bảng so sánh, Kết luận & Hạn chế | TV3, TV1 | Bản nháp `report/` (phần 4–5) |
| [ ] | 11 | Chuẩn hóa trích dẫn bằng Zotero/Mendeley (IEEE hoặc APA), rà soát chính tả & hình vẽ | TV2, TV1 | Bản hoàn chỉnh gửi GVHD duyệt |
| [ ] | 11–12 | Chỉnh sửa theo góp ý GVHD, làm slide/poster, tập thuyết trình & phản biện | Cả nhóm | Slide bảo vệ + Repo hoàn chỉnh |

---

## Quy ước đánh dấu trạng thái
- `[ ]` Chưa làm / Đang làm
- `[x]` Đã hoàn thành

## Tài nguyên nhanh
- **Dữ liệu:** UCI Machine Learning Repository — *Productivity Prediction of Garment Employees*
- **Chạy code online:** Google Colab
- **Quản lý tài liệu tham khảo:** Zotero / Mendeley
