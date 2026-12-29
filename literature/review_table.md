# Tổng hợp tài liệu nghiên cứu (Literature Review)

## 1. Bảng so sánh các nghiên cứu tiêu biểu (2019–2025)

| STT | Tác giả & Năm | Nguồn / DOI | Bài toán & Dữ liệu | Mô hình chính | Kết quả nổi bật | Hạn chế / Khoảng trống |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Al-Imran et al. (2019) | IEEE CoDIT 2019<br>`10.1109/CoDIT.2019.8820486` | Hồi quy dự đoán `actual_productivity` trên bộ dữ liệu tự thu thập tại nhà máy may Bangladesh (1.197 dòng) | Deep Neural Network (DNN) | MAE ≈ `0.086` (giảm mạnh so với mức mốc ~`0.15`) | Mô hình DNN dạng "hộp đen", khó giải thích nguyên nhân cho quản đốc chuyền; chưa tách phân tích vận hành riêng theo công đoạn |
| 2 | Al-Imran, Rahim, & Ahmed (2021) | *Int. J. Business Intelligence & Data Mining*, Vol. 19(3), pp. 319–342<br>`10.1504/IJBIDM.2021.118183` | Bản tạp chí mở rộng trên bộ dữ liệu năng suất may (UCI) | So sánh 8 thuật toán khai phá dữ liệu (gồm Tree Ensembles & Gradient Boosted Trees) | Các mô hình cây kết hợp (Tree Ensemble / GBT) vượt trội hơn mô hình đơn lẻ `[Mở PDF điền MAE/RMSE cụ thể]` | Tập trung so sánh độ chính xác dự báo, chưa đi sâu vào giải thích cục bộ từng ca sản xuất hay công cụ mô phỏng điều phối |
| 3 | Sabuj et al. (2022) | IEEE ICCIT 2022 (xuất bản 2023)<br>`10.1109/ICCIT57492.2022.10054863` | Dự đoán năng suất công nhân may kết hợp giải thích mô hình (XAI) | Random Forest, Decision Tree, SVM + **SHAP** | Mở khóa "hộp đen", chỉ ra vai trò lớn của `over_time`, `incentive`, `no_of_workers`... `[Mở PDF điền MAE/RMSE/R²]` | Chưa phân tách rõ kịch bản **dự đoán đầu ca** (tránh rò rỉ `idle_time`/`idle_men`) với kịch bản hậu kiểm cuối ca |
| 4 | Biswas et al. (2024–2025) | Preprint (ResearchGate / SSRN) | Đánh giá & lập kế hoạch năng suất ngành may theo hướng dữ liệu | Linear Regression, RF, KNN, **XGBoost**, NN/DNN/CNN + **SHAP & LIME** | Các mô hình boosting (XGBoost) và mạng học sâu đạt kết quả cao; kết hợp SHAP & LIME hỗ trợ ra quyết định `[Mở PDF đối chiếu số]` | Là bản preprint (cần kiểm tra tình trạng bình duyệt); chưa xây dựng giao diện thử kịch bản *"what-if"* cho chuyền trưởng |

---

## 2. Tóm tắt ngắn từng nghiên cứu (viết lại theo góc nhìn đề tài)

### Bài 1: Al-Imran et al. (2019)
- **Họ đã làm gì:** Nhóm tác giả gốc thu thập dữ liệu sản xuất thực tế từ nhà máy may ở Bangladesh (sau đó công bố trên UCI) và áp dụng mạng nơ-ron sâu (DNN) để dự đoán hiệu suất thực tế (`actual_productivity`).
- **Kết quả chính:** Mô hình DNN giảm sai số MAE xuống khoảng `0.086`, chứng minh học máy có thể dự báo hiệu suất chuyền may hiệu quả hơn phương pháp ước lượng đơn giản.
- **Điểm nhóm kế thừa / cải tiến:** Dùng chính bộ dữ liệu chuẩn này làm nền tảng, nhưng thay vì DNN khó diễn giải, nhóm ưu tiên các mô hình cây kết hợp SHAP để giải thích rõ tác động của từng biến IE.

### Bài 2: Al-Imran, Rahim, & Ahmed (2021)
- **Họ đã làm gì:** Mở rộng nghiên cứu năm 2019 bằng việc đối chiếu hệ thống 8 thuật toán khai phá dữ liệu khác nhau trên cùng tập dữ liệu ngành may.
- **Kết quả chính:** Khẳng định nhóm mô hình cây kết hợp (*tree ensemble* và *gradient boosted trees*) phù hợp nhất với đặc thù dữ liệu bảng nhiều tương tác phi tuyến của chuyền may.
- **Điểm nhóm kế thừa / cải tiến:** Chọn **Random Forest, XGBoost, LightGBM** làm nhóm mô hình chủ lực (so với mốc Linear/Ridge) và bổ sung bước chia tập **theo trình tự thời gian** thay vì chia ngẫu nhiên.

### Bài 3: Sabuj et al. (2022)
- **Họ đã làm gì:** Kết hợp các thuật toán học máy với kỹ thuật trí tuệ nhân tạo có thể giải thích (**SHAP**) để phân tích mức độ đóng góp của từng yếu tố vận hành đến năng suất công nhân may.
- **Kết quả chính:** Chứng minh SHAP giúp nhà quản lý nhìn rõ tác động của các biến như tăng ca, thưởng khuyến khích và bố trí nhân lực thay vì chỉ nhận một con số dự báo.
- **Điểm nhóm kế thừa / cải tiến:** Tách bạch rõ **kịch bản dự đoán đầu ca** (loại bỏ `idle_time`, `idle_men` để tránh rò rỉ thông tin tương lai) và **tách riêng `sewing` vs `finishing`** (thực nghiệm mốc của nhóm cho thấy `sewing` đạt R² ≈ `0.67` trong khi `finishing` chỉ đạt `0.11`).

### Bài 4: Biswas et al. (2024–2025)
- **Họ đã làm gì:** Mở rộng so sánh đồng thời nhiều mô hình ML truyền thống (gồm XGBoost, Random Forest) và Deep Learning (DNN, CNN), đồng thời tích hợp SHAP và LIME phục vụ lập kế hoạch sản xuất.
- **Kết quả chính:** Cho thấy xu hướng mới nhất của mảng nghiên cứu này là kết hợp mô hình dự báo chính xác với Explainable AI để hỗ trợ quyết định có con người tham gia (*human-in-the-loop*).
- **Điểm nhóm kế thừa / cải tiến:** Chuyển hóa ý tưởng hỗ trợ quyết định thành **ứng dụng web Streamlit** có thanh trượt mô phỏng kịch bản *"what-if"* trực quan cho chuyền trưởng.

---

## 3. Tổng hợp Khoảng trống nghiên cứu (Research Gap) của nhóm
Từ 4 công trình trên, nhóm xác định **3 khoảng trống thực tiễn** cần giải quyết:
1. **Khác biệt bản chất giữa 2 công đoạn:** Phần lớn nghiên cứu gộp chung `sewing` và `finishing` dù `finishing` khuyết hoàn toàn cột `wip` và có quy luật biến động khác biệt rất lớn.
2. **Nguy cơ rò rỉ dữ liệu (*Data Leakage*):** Chia tập ngẫu nhiên làm lẫn dữ liệu tương lai vào quá khứ, và giữ các biến phát sinh cuối ca (`idle_time`, `idle_men`) trong bài toán dự báo đầu ca làm sai lệch tính ứng dụng thực tế.
3. **Khoảng cách tới người dùng xưởng may:** Kết quả SHAP thường chỉ dừng ở biểu đồ tĩnh trong bài báo, chưa có giao diện thử nghiệm kịch bản điều chỉnh nguồn lực (*what-if*) cho quản đốc chuyền.

---

## 4. Tài liệu tham khảo (Chuẩn IEEE)
[1] A. Al-Imran, M. N. Amin, M. R. I. Rifat, and S. Mehreen, "Deep Neural Network Approach for Predicting the Productivity of Garment Employees," in *Proc. 6th Int. Conf. Control, Decision and Information Technologies (CoDIT)*, Paris, France, 2019, pp. 1402–1407, doi: 10.1109/CoDIT.2019.8820486.  
[2] A. Al-Imran, M. S. Rahim, and T. Ahmed, "Mining the productivity data of the garment industry," *Int. J. Business Intelligence and Data Mining*, vol. 19, no. 3, pp. 319–342, 2021, doi: 10.1504/IJBIDM.2021.118183.  
[3] H. H. Sabuj, N. S. Nuha, P. R. Gomes, A. Lameesa, and M. A. Alam, "Interpretable Garment Workers' Productivity Prediction in Bangladesh Using Machine Learning Algorithms and Explainable AI," in *Proc. 25th Int. Conf. Computer and Information Technology (ICCIT)*, Cox's Bazar, Bangladesh, 2022, doi: 10.1109/ICCIT57492.2022.10054863.  
[4] M. E. Biswas *et al.*, "Evaluating Targeted Productivity in Bangladesh's Garment Sector Using Machine Learning and Deep Learning with Explainable AI: A Data-Driven Method for Enhanced Production Planning," Preprint (ResearchGate / SSRN), 2024–2025.
