import streamlit as st
import base64

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="RAG-based Medical Assistant", layout="wide")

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

        /* Center all block container content and make text black */
        .stApp .block-container {{
            color: black !important;
            text-align: center !important;
            padding-top: 5rem;
            padding-bottom: 5rem;
        }}

        /* Fade-in animation */
        @keyframes fadeIn {{
            from {{opacity: 0; transform: translateY(-20px);}}
            to {{opacity: 1; transform: translateY(0);}}
        }}
        h1 {{
            font-size: 5rem !important; /* Main title bigger */
            font-weight: 900;
            animation: fadeIn 1s ease forwards;
        }}
        h2 {{
            font-size: 3rem !important; /* Subtitle bigger */
            font-weight: 700;
            animation: fadeIn 1.2s ease forwards;
        }}
        .stButton > button {{
            animation: fadeIn 1.5s ease forwards;
            color: black !important;  /* Button text black */
        }}

        /* Gradient button with hover (text black) */
        .stButton > button {{
            background: linear-gradient(135deg, #14B8A6, #0D9488);
            color: black !important;
            border-radius: 12px;
            font-weight: 700;
            padding: 1rem 2rem;
            font-size: 1.3rem;
            transition: all 0.3s ease;
        }}
        .stButton > button:hover {{
            transform: scale(1.05);
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
        }}

        /* Info box styling */
        .stInfo {{
            border-radius: 12px !important;
            background-color: rgba(255,255,255,0.9) !important;
            color: black !important;
            padding: 1rem 2rem;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            text-align: center;
            margin: 1rem auto;
            max-width: 600px;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Set background
set_background("assets/Rag.jpg")

# ---------------- MAIN TITLE ----------------
st.markdown("<h1 style='font-size:4rem; font-weight:900; color:black; margin-bottom:0.5rem;'> Mini Project</h1>", unsafe_allow_html=True)
st.markdown("<h2 style='font-size:2rem; font-weight:700; color:black; margin-bottom:2rem;'> RAG-based Medical Assistant for Hypertension</h2>", unsafe_allow_html=True)

st.divider()

# ---------------- START BUTTON ----------------

if st.button("🩺 Start Exploring"):
    st.switch_page("pages/miniproject.py")


    
