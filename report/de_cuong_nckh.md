# ĐỀ CƯƠNG ĐỀ XUẤT NGHIÊN CỨU KHOA HỌC SINH VIÊN

**Tên đề tài:** Ứng dụng học máy có khả năng giải thích (Explainable AI) trong dự đoán hiệu suất chuyền may và hỗ trợ điều chỉnh nguồn lực sản xuất  
**Đơn vị:** Bộ môn Kỹ thuật Dệt May – Khoa Cơ khí, Trường ĐH Bách khoa – ĐHQG TP.HCM  
**Nhóm thực hiện:** 2 sinh viên (Năm 2)

## 1. Đặt vấn đề & Tính cấp thiết
Chuyền may công nghiệp phụ thuộc lớn vào thao tác thủ công, cân bằng chuyền và điều phối bán thành phẩm (WIP). Việc theo dõi năng suất truyền thống thường tổng hợp vào cuối ca/ngày khiến quản đốc phản ứng muộn khi chuyền hụt mục tiêu. Nghiên cứu này hướng tới dự báo sớm hiệu suất chuyền và giải thích định lượng nguyên nhân gây sụt giảm hiệu suất.

## 2. Tổng quan nghiên cứu & Khoảng trống (Research Gap)
- **Al-Imran et al. (2019)** xây dựng bộ dữ liệu *Garment Worker Productivity* (1.197 bản ghi) và áp dụng mạng DNN dự đoán hiệu suất, nhưng mô hình đóng vai trò "hộp đen", khó giải thích trực tiếp cho quản đốc xưởng.
- **Sabuj et al. (2022)** kết hợp mô hình cây với SHAP để giải thích các yếu tố ảnh hưởng.
- **Khoảng trống nhóm tập trung giải quyết:**
  1. Tách riêng hai công đoạn có bản chất vận hành khác nhau (`sewing` và `finishing`, nơi `wip` bị khuyết hoàn toàn ở `finishing`).
  2. Chia tập huấn luyện/kiểm thử **theo trình tự thời gian** và tách bạch **kịch bản dự đoán đầu ca** (loại bỏ biến rò rỉ tương lai `idle_time`, `idle_men`) với **kịch bản phân tích hậu kiểm cuối ca**.
  3. Chuyển hóa kết quả SHAP thành công cụ web mô phỏng kịch bản *"what-if"* hỗ trợ điều chỉnh nguồn lực chuyền.

## 3. Mục tiêu nghiên cứu
1. Xây dựng pipeline tiền xử lý và so sánh các mô hình (Linear/Ridge baseline, Random Forest, XGBoost, LightGBM) theo MAE, RMSE, R².
2. Ứng dụng SHAP phân tích tác động toàn cục và cục bộ của các thông số IE (`smv`, `wip`, `over_time`, `no_of_style_change`, `no_of_workers`...).
3. Xây dựng giao diện demo bằng Streamlit phục vụ thử nghiệm kịch bản điều phối đầu ca.

## 4. Sản phẩm dự kiến
- Báo cáo tổng kết NCKH + Bộ mã nguồn mở có khả năng tái lập trên GitHub.
- Ứng dụng web demo dự báo và phân tích kịch bản *"what-if"*.
