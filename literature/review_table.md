# Tổng hợp tài liệu nghiên cứu (Literature Review)

## 1. Bảng so sánh 5 nghiên cứu tiêu biểu (2019–2025)

| STT | Tác giả & Năm | Nguồn / DOI | Mục tiêu & Xử lý `wip` thiếu | Cách chia Train/Test | Mô hình tốt nhất | Kết quả chính (từ bài gốc) | Hạn chế / Khoảng trống |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Al-Imran et al. (2019) *(trích qua [3])* | IEEE CoDIT 2019<br>`10.1109/CoDIT.2019.8820486` | Dự đoán `actual_productivity` (1.197 dòng, bộ dữ liệu gốc) | Chia tập chuẩn hồi quy | Deep Neural Network (DNN) | MAE = `0.086`, MSE = `0.018`, MAPE = `0.159` *(so với mốc MAE `0.15`)* | Mô hình DNN dạng "hộp đen", không có XAI; gộp chung hai bộ phận |
| 2 | Balla, Rahayu, & Purnama (2021) | *Jurnal TECHNO Nusa Mandiri*, 18(1), 49–54<br>`10.33480/techno.v18i1.2210` | Dự đoán `actual_productivity`; điền 506 ô `wip` thiếu bằng giá trị trung bình (`mean`) | 10-fold CV ngẫu nhiên (Weka 3.8), xóa `date` | **Random Forest** *(vượt Linear Reg. `0.1081`, NN `0.1218`)* | **MAE = `0.0787`**, RMSE = `0.1236`, Corr = `0.7071` | Điền `mean` cho `wip` của `finishing` sai bản chất; giữ `idle_time`/`idle_men`; không có XAI và chưa triển khai app |
| 3 | Sabuj et al. (2022) | IEEE ICCIT 2022, pp. 236–241<br>`10.1109/ICCIT57492.2022.10054863` | Dự đoán `actual_productivity`; điền `wip` thiếu bằng `0`; lọc IQR còn 1.176 dòng | 70/30 ngẫu nhiên (`823/353`), xóa `date` | **Random Forest** (MAE tốt nhất) & **Gradient Boost** (RMSE tốt nhất) | RF: **MAE = `0.072`**, MSE = `0.013`, RMSE = `0.116`, MAPE = `0.120`<br>GB: MAE = `0.075`, **RMSE = `0.112`** | Đã có biểu đồ SHAP tổng quan nhưng diễn giải rất sơ lược; gộp `sewing` + `finishing`; chia ngẫu nhiên; giữ biến cuối ca (`idle_time`, `idle_men`) |
| 4 | Hosen et al. (2024) | IEEE COMPAS 2024 (Bangladesh) | Dự đoán `actual_productivity`; điền `wip` bằng `interpolate`; xóa `idle_time`, `idle_men`, `no_of_style_change` | 80/20 ngẫu nhiên (`958/239`) + 10-fold CV, xóa `date` | **Stacking** (meta-learner: Gradient Boosting) + GridSearchCV | **MAE = `0.04`**, MSE = `0.008`, **RMSE = `0.09`**, MAPE = `0.10`, **R² = `0.65`** *(XGBoost: MAE `0.05`, R² `0.60`)* | **Không có XAI** (hộp đen); nội suy `wip` ở `finishing` không hợp lý về nghiệp vụ; bỏ mất biến đổi mã hàng (`no_of_style_change`); chia ngẫu nhiên |
| 5 | Al-Faruk et al. (Taylor & Francis Book Chapter) | Taylor & Francis Book Chapter (pp. 1–16) | Dự đoán **`targeted_productivity`**; điền `wip` bằng `interpolate`; xóa `department`, `date`, `day` | 70/30 (`823/353`) + 10-fold CV | Neural Network (NN) + SHAP & LIME | NN: MAE = `0.080`, MSE = `0.010`, R² = `0.987` *(RF: MAE `0.039`, R² `0.330`)* | Đưa `actual_productivity`, `idle_time`, `idle_men` làm biến đầu vào để dự đoán `targeted_productivity` → **rò rỉ thông tin tương lai nghiêm trọng**; chưa có công cụ hỗ trợ ra quyết định |

---

## 2. Tổng hợp 4 khoảng trống nghiên cứu (Research Gap) nhóm giải quyết
1. **Tách biệt bản chất hai công đoạn (`sewing` vs `finishing`):** Thay vì gộp chung hoặc nội suy/điền trung bình sai bản chất cho 506 ô `wip` khuyết ở `finishing`, nhóm tách riêng mô hình cho từng công đoạn (thực nghiệm mốc cho thấy `sewing` đạt R² = `0.6697` còn `finishing` chỉ đạt `0.1076`).
2. **Đánh giá chuẩn theo trình tự thời gian & chống rò rỉ dữ liệu (*Data Leakage*):** Giữ nguyên thứ tự thời gian (`date`) để chia tập `80%` ngày đầu huấn luyện – `20%` ngày cuối kiểm thử, đồng thời tách rõ **kịch bản dự đoán đầu ca** (bỏ `idle_time`, `idle_men` nhưng **giữ `no_of_style_change`**) với **kịch bản hậu kiểm cuối ca**.
3. **Kết hợp sức mạnh Ensemble/Tuning (học từ Hosen 2024) với XAI chuyên sâu ngành may (mở rộng Sabuj 2022):** Không chỉ dừng ở biểu đồ SHAP tĩnh, nhóm phân tích cả tác động toàn cục lẫn từng ca hụt năng suất cụ thể gắn với kiến thức IE (SMV, WIP, đổi mã hàng, cân bằng chuyền).
4. **Đóng gói ứng dụng thử kịch bản *"what-if"* (Streamlit):** Hiện thực hóa đúng hướng mở rộng (*Future Work*) mà Balla (2021) và Al-Faruk (2025) đề xuất cho quản đốc chuyền may.

---

## 3. Tài liệu tham khảo (Chuẩn IEEE)
[1] A. Al-Imran, M. N. Amin, M. R. I. Rifat, and S. Mehreen, "Deep Neural Network Approach for Predicting the Productivity of Garment Employees," in *Proc. 6th Int. Conf. Control, Decision and Information Technologies (CoDIT)*, Paris, France, Apr. 2019, pp. 1402–1407, doi: 10.1109/CoDIT.2019.8820486.  
[2] I. Balla, S. Rahayu, and J. J. Purnama, "Garment Employee Productivity Prediction Using Random Forest," *Jurnal TECHNO Nusa Mandiri*, vol. 18, no. 1, pp. 49–54, Mar. 2021, doi: 10.33480/techno.v18i1.2210.  
[3] H. H. Sabuj, N. S. Nuha, P. R. Gomes, A. Lameesa, and M. A. Alam, "Interpretable Garment Workers' Productivity Prediction in Bangladesh Using Machine Learning Algorithms and Explainable AI," in *Proc. 25th Int. Conf. Computer and Information Technology (ICCIT)*, Cox's Bazar, Bangladesh, Dec. 2022, pp. 236–241, doi: 10.1109/ICCIT57492.2022.10054863.  
[4] M. H. Hosen, N. Tasnia, M. Amran, R. Chowdhury, A. Uddin, and A. Saha, "Stacking Ensemble Techniques for Productivity Forecasting in Bangladesh's Garment Industry," in *Proc. 2024 IEEE Int. Conf. Computing, Applications and Systems (COMPAS)*, Bangladesh, Sep. 2024, pp. 1–6.  
[5] J. Al-Faruk, M. R. Hossen, J. Das, E. Hossain, Y. Safat, and O. J. Akhi, "Evaluating Targeted Productivity in Bangladesh's Garment Sector Using Machine Learning and Deep Learning with Explainable AI: A Data-Driven Method for Enhanced Production Planning," *Taylor and Francis Book Chapter*, pp. 1–16.
