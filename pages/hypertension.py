import streamlit as st
import base64

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="What is Hypertension",
    layout="centered"
)

# ---------------- BACKGROUND IMAGE ----------------
def set_background(png_file):
    with open(png_file, "rb") as f:
        data = f.read()
    encoded = base64.b64encode(data).decode()
    
    st.markdown(
        f"""
        <style>
        /* Full-page background */
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        /* Center content and make text readable */
        .stApp .block-container {{
            text-align: center !important;
            color: black !important;
            backdrop-filter: brightness(0.8);
            padding-top: 3rem;
            padding-bottom: 3rem;
        }}

        /* Fade-in animation */
        @keyframes fadeIn {{
            from {{opacity: 0; transform: translateY(-20px);}}
            to {{opacity: 1; transform: translateY(0);}}
        }}

        /* Titles and headings */
        h1 {{
            font-size: 4.5rem !important;
            font-weight: 900;
            animation: fadeIn 1s ease forwards;
        }}
        h2 {{
            font-size: 3rem !important;
            font-weight: 700;
            animation: fadeIn 1.2s ease forwards;
        }}
        h3 {{
            font-size: 2.5rem !important;
            font-weight: 600;
            animation: fadeIn 1.4s ease forwards;
        }}

        /* Paragraphs and lists */
        p, li {{
            font-size: 1.8rem !important;
            animation: fadeIn 1.6s ease forwards;
        }}

        /* Tables */
        table, th, td {{
            font-size: 1.6rem !important;
            animation: fadeIn 1.7s ease forwards;
        }}

        /* Style the columns buttons */
        .stButton > button {{
            background: linear-gradient(135deg, #14B8A6, #0D9488);
            color: black !important;
            border-radius: 12px;
            font-weight: 700;
            padding: 1rem 2rem;
            font-size: 1.4rem;
            transition: all 0.3s ease;
            animation: fadeIn 1.8s ease forwards;
        }}
        .stButton > button:hover {{
            transform: scale(1.05);
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Set background
set_background("assets/hypertension.jpg")

# ---------------- MAIN CONTENT ----------------
st.title("🩺 What is Hypertension?")

st.markdown("""
**Hypertension** (high blood pressure) is a long-term medical condition in which
the force of blood against artery walls is consistently too high.

---

### ⚠️ Health Risks
- Heart disease
- Stroke
- Kidney failure
- Vision loss

---

### 🧪 Causes
- High salt intake
- Stress
- Obesity
- Smoking and alcohol
- Physical inactivity

---

### 📊 Blood Pressure Levels

| Category | Systolic (mmHg) | Diastolic (mmHg) |
|--------|----------------|-----------------|
| Normal | < 120 | < 80 |
| Elevated | 120–129 | < 80 |
| Hypertension | ≥ 130 | ≥ 80 |

---

### 🛡 Prevention
- Exercise regularly
- Maintain healthy weight
- Reduce salt intake
- Get enough sleep
""")

st.divider()

# ---------------- NAVIGATION BUTTONS ----------------
col1, col2 = st.columns(2)

with col1:
    if st.button("⬅️ Back to Home"):
        st.switch_page("app.py")

with col2:
    if st.button("🔍 Check Your Risk"):
        st.switch_page("pages/pc.py")
