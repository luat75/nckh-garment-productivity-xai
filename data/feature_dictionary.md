# Từ điển dữ liệu & Phân nhóm biến theo thời điểm vận hành chuyền

Nguồn dữ liệu: *Productivity Prediction of Garment Employees* (UCI, 1.197 dòng, 15 cột).

| STT | Tên cột | Kiểu | Ý nghĩa trong sản xuất may (IE) | Thời điểm biết giá trị | Đưa vào kịch bản Dự đoán đầu ca? |
| :-: | :--- | :--- | :--- | :--- | :-: |
| 1 | `date` | Ngày | Ngày sản xuất (`MM/DD/YYYY`), dùng để sắp xếp và chia tập theo thời gian | Đầu ca | Dùng để chia tập |
| 2 | `quarter` | Phân loại | Tuần trong tháng (`Quarter1`–`Quarter5`), phản ánh nhịp đơn hàng trong tháng | Đầu ca | Có |
| 3 | `department` | Phân loại | Bộ phận sản xuất: `sewing` (chuyền may) hoặc `finishing` (hoàn thiện/đóng gói) | Đầu ca | Tách mô hình riêng |
| 4 | `day` | Phân loại | Thứ trong tuần (thứ Sáu không làm việc trong bộ dữ liệu nhà máy này) | Đầu ca | Có |
| 5 | `team` | Phân loại | Mã số chuyền/tổ sản xuất (`1`–`12`) | Đầu ca | Có (mã hóa phân loại) |
| 6 | `targeted_productivity` | Số thực | Hiệu suất mục tiêu quản lý giao cho chuyền trong ngày (`0`–`1`) | Đầu ca | Có |
| 7 | `smv` | Số thực | *Standard Minute Value* — Thời gian chuẩn (phút) phân bổ cho công việc/mã hàng | Đầu ca | Có |
| 8 | `wip` | Số thực | *Work in Progress* — Số lượng bán thành phẩm tồn trên chuyền *(khuyết ở `finishing`)* | Đầu ca (tồn chuyển ca) | Có (chỉ với `sewing`) |
| 9 | `over_time` | Số nguyên | Tổng thời gian tăng ca của chuyền (phút) | Kế hoạch ca | Có |
| 10 | `incentive` | Số nguyên | Mức thưởng khuyến khích tài chính (BDT) | Chính sách/Mục tiêu ca | Có *(lưu ý kiểm tra độ nhạy)* |
| 11 | `idle_time` | Số thực | Thời gian chuyền bị gián đoạn/ngừng chờ thực tế trong ngày | **Cuối ca mới biết** | **Không** *(chỉ dùng hậu kiểm)* |
| 12 | `idle_men` | Số nguyên | Số công nhân bị ngừng việc do gián đoạn sản xuất | **Cuối ca mới biết** | **Không** *(chỉ dùng hậu kiểm)* |
| 13 | `no_of_style_change` | Số nguyên | Số lần chuyển đổi mã hàng trên chuyền | Kế hoạch đầu ca | Có |
| 14 | `no_of_workers` | Số thực | Số lượng công nhân bố trí trên chuyền | Đầu ca | Có |
| 15 | `actual_productivity` | Số thực | **Biến mục tiêu (Target):** Hiệu suất thực tế đạt được (`0`–`1.12`) | **Kết quả cần dự đoán** | Biến đầu ra (`y`) |
