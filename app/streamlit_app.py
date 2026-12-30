from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import shap

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from lightgbm import LGBMRegressor

st.set_page_config(
    page_title="Dự báo Hiệu suất Chuyền may – Explainable AI",
    page_icon="🧵",
    layout="wide",
)

CAT_COLS = ["quarter", "day", "team"]
NUM_COLS = [
    "targeted_productivity",
    "smv",
    "wip",
    "over_time",
    "incentive",
    "no_of_style_change",
    "no_of_workers",
]
FEATURE_COLS = CAT_COLS + NUM_COLS

VI_LABELS = {
    "quarter": "Tuần trong tháng (quarter)",
    "day": "Thứ trong tuần (day)",
    "team": "Mã chuyền (team)",
    "targeted_productivity": "Định mức mục tiêu (target)",
    "smv": "Thời gian chuẩn SMV (phút)",
    "wip": "Bán thành phẩm tồn WIP",
    "over_time": "Tăng ca (over_time - phút)",
    "incentive": "Thưởng khuyến khích (BDT)",
    "no_of_style_change": "Số lần đổi mã hàng",
    "no_of_workers": "Số công nhân trên chuyền",
}


@st.cache_data
def load_sewing_data():
    local_path = Path(__file__).resolve().parent.parent / "data" / "garments_worker_productivity.csv"
    url = "https://raw.githubusercontent.com/luat75/nckh-garment-productivity-xai/main/data/garments_worker_productivity.csv"
    src = local_path if local_path.exists() else url

    df = pd.read_csv(src)
    df["department"] = df["department"].str.strip().replace({"sweing": "sewing"})
    df["date"] = pd.to_datetime(df["date"])
    df["team"] = df["team"].astype(str)

    sewing = df[df["department"] == "sewing"].sort_values(["date", "team"]).reset_index(drop=True)
    return sewing


@st.cache_resource
def train_models(sewing: pd.DataFrame):
    unique_dates = sorted(sewing["date"].unique())
    cutoff_date = unique_dates[int(len(unique_dates) * 0.8)]

    train_df = sewing[sewing["date"] < cutoff_date].reset_index(drop=True)
    test_df = sewing[sewing["date"] >= cutoff_date].reset_index(drop=True)

    X_train_raw = train_df[FEATURE_COLS]
    y_train = train_df["actual_productivity"]
    X_test_raw = test_df[FEATURE_COLS]
    y_test = test_df["actual_productivity"]

    # 1. Mô hình Ridge chuẩn hóa One-Hot (dự báo xu hướng mượt trên tập tương lai)
    prep_ohe = ColumnTransformer([
        ("num", Pipeline([
            ("imp", SimpleImputer(strategy="median")),
            ("sc", StandardScaler()),
        ]), NUM_COLS),
        ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), CAT_COLS),
    ])
    ridge_pipe = Pipeline([("prep", prep_ohe), ("model", Ridge(alpha=1.0))])
    ridge_pipe.fit(X_train_raw, y_train)

    # 2. Mô hình cây LightGBM + SHAP TreeExplainer (bắt tương tác phi tuyến & giải thích 10 biến IE)
    ord_enc = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)
    num_imp = SimpleImputer(strategy="median")

    X_tr_enc = pd.DataFrame(
        np.hstack([ord_enc.fit_transform(X_train_raw[CAT_COLS]), num_imp.fit_transform(X_train_raw[NUM_COLS])]),
        columns=FEATURE_COLS,
    )
    X_te_enc = pd.DataFrame(
        np.hstack([ord_enc.transform(X_test_raw[CAT_COLS]), num_imp.transform(X_test_raw[NUM_COLS])]),
        columns=FEATURE_COLS,
    )

    lgbm_model = LGBMRegressor(
        n_estimators=150,
        learning_rate=0.04,
        num_leaves=15,
        min_child_samples=15,
        random_state=42,
        verbosity=-1,
    )
    lgbm_model.fit(X_tr_enc, y_train)

    explainer = shap.TreeExplainer(lgbm_model)
    test_shap = explainer(X_te_enc)

    # Đánh giá trên tập Test tương lai
    ridge_preds = ridge_pipe.predict(X_test_raw)
    lgbm_preds = lgbm_model.predict(X_te_enc)

    metrics = pd.DataFrame([
        {
            "Mô hình (Kịch bản Đầu ca – Không leakage)": "Ridge Regression (Xu hướng tuyến tính điều chuẩn)",
            "MAE": round(mean_absolute_error(y_test, ridge_preds), 4),
            "RMSE": round(np.sqrt(mean_squared_error(y_test, ridge_preds)), 4),
            "R²": round(r2_score(y_test, ridge_preds), 4),
        },
        {
            "Mô hình (Kịch bản Đầu ca – Không leakage)": "LightGBM + SHAP (Cây quyết định giải thích phi tuyến)",
            "MAE": round(mean_absolute_error(y_test, lgbm_preds), 4),
            "RMSE": round(np.sqrt(mean_squared_error(y_test, lgbm_preds)), 4),
            "R²": round(r2_score(y_test, lgbm_preds), 4),
        },
    ])

    eval_df = test_df.copy()
    eval_df["ridge_pred"] = ridge_preds
    eval_df["lgbm_pred"] = lgbm_preds

    return {
        "cutoff_date": cutoff_date,
        "train_len": len(train_df),
        "test_len": len(test_df),
        "ridge_pipe": ridge_pipe,
        "lgbm_model": lgbm_model,
        "ord_enc": ord_enc,
        "num_imp": num_imp,
        "explainer": explainer,
        "test_shap": test_shap,
        "metrics": metrics,
        "eval_df": eval_df,
    }


def predict_single(bundle, row_df: pd.DataFrame):
    p_ridge = float(np.clip(bundle["ridge_pipe"].predict(row_df)[0], 0.0, 1.15))
    x_enc = pd.DataFrame(
        np.hstack([
            bundle["ord_enc"].transform(row_df[CAT_COLS]),
            bundle["num_imp"].transform(row_df[NUM_COLS]),
        ]),
        columns=FEATURE_COLS,
    )
    p_lgbm = float(np.clip(bundle["lgbm_model"].predict(x_enc)[0], 0.0, 1.15))
    sv = bundle["explainer"](x_enc)
    return p_ridge, p_lgbm, sv


# ===================== GIAO DIỆN CHÍNH =====================
sewing_df = load_sewing_data()
bundle = train_models(sewing_df)

st.title("🧵 Hệ thống Dự báo Hiệu suất Chuyền may & Mô phỏng Điều phối (Explainable AI)")
st.caption(
    "Đề tài NCKH Sinh viên – Bộ môn Kỹ thuật Dệt May, Khoa Cơ khí, Trường ĐH Bách khoa – ĐHQG TP.HCM | "
    "Thực hiện: Nguyễn Hoàng Quang Luật (CK25CDM1) & Nguyễn Cửu Nguyên Khoa (QLCN)"
)

# Sidebar nhập thông số đầu ca
st.sidebar.header("🎛️ Thông số Đầu ca (What-if)")
st.sidebar.caption("Điều chỉnh các thanh trượt để mô phỏng phương án bố trí chuyền may trước khi vào ca:")

team_opts = sorted(sewing_df["team"].unique(), key=lambda x: int(x))
in_team = st.sidebar.selectbox("Mã chuyền may (team)", team_opts, index=3)
in_quarter = st.sidebar.selectbox("Tuần trong tháng (quarter)", ["Quarter1", "Quarter2", "Quarter3", "Quarter4", "Quarter5"], index=0)
in_day = st.sidebar.selectbox("Thứ trong tuần (day)", ["Monday", "Tuesday", "Wednesday", "Thursday", "Saturday", "Sunday"], index=2)

in_target = st.sidebar.slider("Định mức mục tiêu (targeted_productivity)", 0.35, 0.85, 0.75, 0.05)
in_smv = st.sidebar.slider("Thời gian chuẩn mã hàng – SMV (phút/SP)", 10.0, 55.0, 22.5, 0.5)
in_wip = st.sidebar.slider("Bán thành phẩm tồn trên chuyền – WIP (chiếc)", 0, 2500, 950, 25)
in_workers = st.sidebar.slider("Số công nhân bố trí trên chuyền", 25.0, 60.0, 52.0, 0.5)
in_overtime = st.sidebar.slider("Kế hoạch tăng ca toàn chuyền (phút)", 0, 10000, 3600, 120)
in_incentive = st.sidebar.slider("Mức thưởng khuyến khích (BDT)", 0, 120, 50, 5)
in_style = st.sidebar.selectbox("Số lần chuyển đổi mã hàng (no_of_style_change)", [0, 1, 2], index=0)

input_row = pd.DataFrame([{
    "quarter": in_quarter,
    "day": in_day,
    "team": str(in_team),
    "targeted_productivity": in_target,
    "smv": in_smv,
    "wip": float(in_wip),
    "over_time": in_overtime,
    "incentive": in_incentive,
    "no_of_style_change": in_style,
    "no_of_workers": in_workers,
}])

pred_ridge, pred_lgbm, sv_single = predict_single(bundle, input_row)
pred_avg = 0.5 * (pred_ridge + pred_lgbm)
gap = pred_avg - in_target

tab1, tab2, tab3 = st.tabs([
    "🔮 1. Dự báo Đầu ca & Giải thích SHAP",
    "📊 2. Kiểm thử Tương lai (Chống Data Leakage)",
    "🏭 3. Toàn cảnh Yếu tố IE & Thông tin Đề tài",
])

with tab1:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Dự báo trung bình (Ensemble)", f"{pred_avg * 100:.1f}%", f"{gap * 100:+.1f}% so với định mức")
    c2.metric("Mô hình Ridge (Xu hướng)", f"{pred_ridge * 100:.1f}%")
    c3.metric("Mô hình LightGBM (Phi tuyến)", f"{pred_lgbm * 100:.1f}%")
    c4.metric("Định mức Mục tiêu giao", f"{in_target * 100:.1f}%")

    if gap >= 0:
        st.success(f"✅ **Dự báo ĐẠT định mức đầu ca:** Hiệu suất kỳ vọng ({pred_avg*100:.1f}%) cao hơn hoặc bằng mục tiêu ({in_target*100:.1f}%).")
    elif gap >= -0.05:
        st.warning(f"⚠️ **Cảnh báo nhẹ:** Hiệu suất dự báo ({pred_avg*100:.1f}%) thấp hơn mục tiêu khoảng {abs(gap)*100:.1f}%. Cần theo dõi sát nhịp chuyền giữa ca.")
    else:
        st.error(f"🚨 **Nguy cơ HỤT định mức cao:** Hiệu suất dự báo ({pred_avg*100:.1f}%) hụt {abs(gap)*100:.1f}% so với mục tiêu ({in_target*100:.1f}%). Xem biểu đồ SHAP và bảng gợi ý điều phối bên dưới!")

    # Cảnh báo nghiệp vụ Kỹ thuật May (IE)
    if in_wip < 200:
        st.warning("🧵 **Lưu ý IE (WIP thấp):** Lượng bán thành phẩm tồn đầu ca < 200 chiếc dễ gây hiện tượng chuyền bị 'đói hàng' cục bộ nếu công đoạn trước cấp chậm.")
    if in_style > 0 and in_smv >= 25.0:
        st.warning("🔄 **Lưu ý IE (Đổi mã hàng khó):** Chuyển đổi mã hàng trên sản phẩm có SMV cao (>= 25 phút) thường làm giảm nhịp thao tác đầu ca do hiệu ứng làm quen (learning curve).")
    if in_overtime > 6500:
        st.info("⏱️ **Lưu ý IE (Tăng ca cao):** Thời lượng tăng ca toàn chuyền lớn (> 6.500 phút) có thể gây mệt mỏi và giảm hiệu suất biên.")

    col_left, col_right = st.columns([1.15, 0.85])

    with col_left:
        st.subheader("🔍 Giải thích SHAP cho chính ca đang chọn")
        base_val = float(np.atleast_1d(sv_single.base_values)[0])
        vals = sv_single.values[0]

        contrib_df = pd.DataFrame({
            "feature": FEATURE_COLS,
            "label": [f"{VI_LABELS[f]} = {input_row.iloc[0][f]}" for f in FEATURE_COLS],
            "shap": vals,
        }).sort_values("shap", key=np.abs, ascending=True)

        fig, ax = plt.subplots(figsize=(7.2, 4.4))
        colors = ["#dc2626" if v < 0 else "#16a34a" for v in contrib_df["shap"]]
        bars = ax.barh(contrib_df["label"], contrib_df["shap"] * 100, color=colors, edgecolor="none", height=0.65)
        ax.axvline(0, color="#334155", linewidth=1.0)
        ax.set_xlabel("Mức tác động tăng / giảm hiệu suất (% điểm so với trung bình xưởng)")
        ax.set_title(f"Mức nền trung bình xưởng: {base_val*100:.1f}%  →  LightGBM dự báo: {pred_lgbm*100:.1f}%", fontsize=10)
        for bar, v in zip(bars, contrib_df["shap"] * 100):
            offset = 0.25 if v >= 0 else -0.25
            ha = "left" if v >= 0 else "right"
            ax.text(v + offset, bar.get_y() + bar.get_height() / 2, f"{v:+.1f}%", va="center", ha=ha, fontsize=8.5)
        ax.set_xlim(min(contrib_df["shap"].min() * 100 - 4, -5), max(contrib_df["shap"].max() * 100 + 4, 5))
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    with col_right:
        st.subheader("🛠️ So sánh nhanh các kịch bản What-if")
        scenarios_whatif = [
            ("1. Cấu hình hiện tại đang chọn", {}),
            ("2. Giữ ổn định mã hàng (không đổi mã)", {"no_of_style_change": 0}),
            ("3. Đảm bảo đủ bán thành phẩm (WIP = 1.000)", {"wip": 1000.0}),
            ("4. Điều chỉnh tăng ca vừa phải (2.400 phút)", {"over_time": 2400}),
            ("5. Khuyến khích thưởng đạt chuẩn (60 BDT)", {"incentive": 60}),
        ]
        wf_rows = []
        for title_sc, changes in scenarios_whatif:
            mod_row = input_row.copy()
            for k, v in changes.items():
                mod_row[k] = v
            pr, pl, _ = predict_single(bundle, mod_row)
            p_ens = 0.5 * (pr + pl)
            wf_rows.append({
                "Kịch bản thử nghiệm": title_sc,
                "Hiệu suất dự báo": f"{p_ens * 100:.1f}%",
                "So với hiện tại": f"{(p_ens - pred_avg) * 100:+.1f}%",
                "Trạng thái": "Đạt ✅" if p_ens >= in_target else "Chưa đạt ⚠️",
            })
        st.dataframe(pd.DataFrame(wf_rows), use_container_width=True, hide_index=True)
        st.caption(
            "💡 *Ghi chú khoa học:* Mô phỏng 'What-if' phản ánh quy luật tương quan học máy từ dữ liệu lịch sử, "
            "dùng làm công cụ tham khảo hỗ trợ quản đốc kết hợp cùng điều kiện cân bằng chuyền thực tế."
        )

with tab2:
    st.subheader(f"📈 Kết quả Kiểm thử trên Tập Tương lai (Từ {bundle['cutoff_date'].date()} – {bundle['test_len']} ca may)")
    st.write(
        f"Dữ liệu chuyền `sewing` được chia nghiêm ngặt theo trình tự thời gian (**{bundle['train_len']} ca đầu huấn luyện**, "
        f"**{bundle['test_len']} ca tương lai kiểm thử**) và **loại bỏ hoàn toàn biến cuối ca (`idle_time`, `idle_men`)** để chống rò rỉ dữ liệu."
    )
    st.dataframe(bundle["metrics"], use_container_width=True, hide_index=True)

    daily = bundle["eval_df"].groupby("date")[["actual_productivity", "ridge_pred", "lgbm_pred"]].mean()
    fig2, ax2 = plt.subplots(figsize=(10, 3.8))
    ax2.plot(daily.index, daily["actual_productivity"] * 100, marker="o", linewidth=2, label="Thực tế đạt được (Actual)")
    ax2.plot(daily.index, daily["ridge_pred"] * 100, marker="s", linestyle="--", label="Dự báo Ridge (Đầu ca)")
    ax2.plot(daily.index, daily["lgbm_pred"] * 100, marker="^", linestyle=":", label="Dự báo LightGBM (Đầu ca)")
    ax2.set_ylabel("Hiệu suất trung bình (%)")
    ax2.set_xlabel("Ngày sản xuất (Tập kiểm thử tương lai)")
    ax2.set_title("Đối chiếu Hiệu suất Trung bình theo Ngày trên Tập Test")
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    fig2.tight_layout()
    st.pyplot(fig2)
    plt.close(fig2)

with tab3:
    st.subheader("🏭 Mức độ quan trọng toàn cục của 10 yếu tố Đầu ca (Mean |SHAP|)")
    mean_abs_shap = np.abs(bundle["test_shap"].values).mean(axis=0)
    glob_df = pd.DataFrame({
        "Yếu tố IE": [VI_LABELS[f] for f in FEATURE_COLS],
        "impact": mean_abs_shap * 100,
    }).sort_values("impact", ascending=True)

    fig3, ax3 = plt.subplots(figsize=(7.5, 4.0))
    ax3.barh(glob_df["Yếu tố IE"], glob_df["impact"], color="#0b3d70", height=0.62)
    ax3.set_xlabel("Mức tác động trung bình đến dự báo hiệu suất (% điểm)")
    ax3.set_title("Xếp hạng tầm quan trọng đặc trưng đầu ca trên toàn xưởng (SHAP)")
    fig3.tight_layout()
    st.pyplot(fig3)
    plt.close(fig3)

    st.markdown("""
    ---
    ### 📌 Thông tin Đề tài Nghiên cứu Khoa học Sinh viên
    - **Tên đề tài:** Ứng dụng học máy có khả năng giải thích (Explainable AI) trong dự đoán hiệu suất chuyền may và hỗ trợ điều chỉnh nguồn lực sản xuất.
    - **Đơn vị:** Bộ môn Kỹ thuật Dệt May – Khoa Cơ khí, Trường Đại học Bách khoa – ĐHQG TP.HCM.
    - **Nhóm thực hiện:** Nguyễn Hoàng Quang Luật (MSSV: 2511614 – Lớp CK25CDM1) & Nguyễn Cửu Nguyên Khoa (Ngành Quản lý Công nghiệp).
    - **Mã nguồn mở:** [github.com/luat75/nckh-garment-productivity-xai](https://github.com/luat75/nckh-garment-productivity-xai)
    """)
