
import streamlit as st

st.set_page_config(
    page_title="BMI Health | Kiểm tra sức khỏe",
    page_icon="⚖️",
    layout="centered"
)

# ================= CSS =================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Be Vietnam Pro', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #eef5ff 0%, #f8fbff 55%, #e9f4ff 100%);
}

.block-container {
    max-width: 850px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #155eef, #3985f7);
    padding: 35px 30px;
    border-radius: 24px;
    color: white;
    text-align: center;
    box-shadow: 0 12px 35px rgba(21,94,239,0.20);
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 32px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #e3edff;
    font-size: 14px;
    margin-bottom: 0;
}

.section-card {
    background: white;
    border: 1px solid #e5edf8;
    border-radius: 20px;
    padding: 25px;
    box-shadow: 0 5px 20px rgba(30,64,120,0.05);
    margin-bottom: 20px;
}

.section-title {
    color: #17365d;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 18px;
}

div[data-testid="stNumberInput"] input {
    border-radius: 12px;
    border: 1px solid #dce6f3;
    font-weight: 600;
}

.stButton button {
    background: linear-gradient(90deg, #1764eb, #3985f7);
    color: white;
    border: none;
    border-radius: 13px;
    height: 52px;
    font-weight: 700;
    font-size: 16px;
    transition: 0.2s;
}

.stButton button:hover {
    background: #124fc4;
    color: white;
    box-shadow: 0 6px 18px rgba(21,94,239,0.2);
}

.result-card {
    background: white;
    border-radius: 20px;
    padding: 25px;
    text-align: center;
    border: 1px solid #e5edf8;
    box-shadow: 0 5px 20px rgba(30,64,120,0.06);
    margin-top: 20px;
}

.bmi-number {
    font-size: 55px;
    font-weight: 800;
    color: #1764eb;
    margin: 5px 0;
}

.status {
    display: inline-block;
    padding: 8px 20px;
    border-radius: 30px;
    font-weight: 700;
    font-size: 15px;
    margin-top: 8px;
}

.underweight {background:#e8f2ff;color:#2873cc;}
.normal {background:#dcfce7;color:#15803d;}
.overweight {background:#fff3cd;color:#a16207;}
.obese {background:#fee2e2;color:#dc2626;}

.info-box {
    background: #eff6ff;
    border-left: 4px solid #3985f7;
    border-radius: 10px;
    padding: 15px;
    color: #315477;
    font-size: 13px;
    margin-top: 20px;
}

.footer {
    text-align: center;
    color: #8a9bb2;
    font-size: 12px;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

# ================= HEADER =================
st.markdown("""
<div class="hero">
    <div style="font-size:42px;">⚖️</div>
    <h1>BMI HEALTH CHECK</h1>
    <p>Kiểm tra chỉ số khối cơ thể và theo dõi sức khỏe của bạn</p>
</div>
""", unsafe_allow_html=True)

# ================= INPUT =================
st.markdown("""
<div class="section-card">
    <div class="section-title">📋 Thông tin cơ thể</div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    can_nang = st.number_input(
        "⚖️ Cân nặng (kg)",
        min_value=0.0,
        max_value=300.0,
        value=55.0,
        step=0.5
    )

with col2:
    chieu_cao = st.number_input(
        "📏 Chiều cao (m)",
        min_value=0.0,
        max_value=2.5,
        value=1.65,
        step=0.01,
        format="%.2f"
    )

st.write("")

# ================= CALCULATE =================
if st.button("⚡ TÍNH CHỈ SỐ BMI", use_container_width=True):

    if can_nang > 0 and chieu_cao > 0:

        bmi = round(can_nang / (chieu_cao ** 2), 2)

        if bmi >= 25:
            status = "Béo phì"
            css_class = "obese"
            description = "Bạn nên chú ý kiểm soát cân nặng."
            color = "#dc2626"

        elif bmi >= 23:
            status = "Thừa cân"
            css_class = "overweight"
            description = "Bạn nên điều chỉnh chế độ ăn uống và vận động."
            color = "#d97706"

        elif bmi >= 18.5:
            status = "Bình thường"
            css_class = "normal"
            description = "Chỉ số BMI đang nằm trong ngưỡng bình thường."
            color = "#16a34a"

        else:
            status = "Thiếu cân"
            css_class = "underweight"
            description = "Bạn nên chú ý chế độ dinh dưỡng."
            color = "#2873cc"

        st.markdown(f"""
        <div class="result-card">
            <div style="color:#71839c;font-weight:600;">
                CHỈ SỐ BMI CỦA BẠN
            </div>
            <div class="bmi-number">{bmi}</div>
            <div class="status {css_class}">{status}</div>
            <p style="color:#71839c;margin-top:18px;">
                {description}
            </p>
        </div>
        """, unsafe_allow_html=True)

        # BMI scale
        st.markdown("### 📊 Thang đánh giá BMI")

        categories = [
            ("Thiếu cân", "< 18.5", "#60a5fa"),
            ("Bình thường", "18.5 – 22.9", "#22c55e"),
            ("Thừa cân", "23 – 24.9", "#f59e0b"),
            ("Béo phì", "≥ 25", "#ef4444")
        ]

        cols = st.columns(4)

        for col, (name, value, color_code) in zip(cols, categories):
            with col:
                st.markdown(f"""
                <div style="
                    background:white;
                    padding:13px 5px;
                    border-radius:12px;
                    text-align:center;
                    border-top:4px solid {color_code};
                    box-shadow:0 3px 12px #00000008;
                ">
                    <div style="font-size:12px;color:#52657e;font-weight:700;">
                        {name}
                    </div>
                    <div style="font-size:11px;color:#8795a8;margin-top:5px;">
                        {value}
                    </div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="info-box">
            <b>💡 Lời khuyên:</b><br>
            {description}<br><br>
            BMI chỉ là chỉ số sàng lọc tham khảo, không thay thế
            đánh giá sức khỏe hoặc chẩn đoán y tế.
        </div>
        """, unsafe_allow_html=True)

    else:
        st.warning("Vui lòng nhập cân nặng và chiều cao lớn hơn 0!")

# ================= FOOTER =================
st.markdown("""
<div class="footer">
    BMI HEALTH CHECK · ASIAN BMI STANDARD<br>
    Công cụ tham khảo sức khỏe cá nhân
</div>
""", unsafe_allow_html=True)
