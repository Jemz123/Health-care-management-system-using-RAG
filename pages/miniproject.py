import streamlit as st
import base64

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="RAG-based Medical Assistant",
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

        /* Center block-container content */
        .stApp .block-container {{
            text-align: center !important;
            color: black !important;
        }}

        /* Fade-in animation for titles */
        @keyframes fadeIn {{
            from {{opacity: 0; transform: translateY(-20px);}}
            to {{opacity: 1; transform: translateY(0);}}
        }}

        /* Increased font sizes */
        h1 {{
            font-size: 3rem !important; /* Main title bigger */
            font-weight: 900;
            animation: fadeIn 1s ease forwards;
        }}
        h2 {{
            font-size: 2rem !important; /* Subtitle bigger */
            font-weight: 700;
            animation: fadeIn 1.2s ease forwards;
        }}
        h3, .stSubheader {{
            font-size: 1rem !important; /* Subheaders bigger */
            animation: fadeIn 1.4s ease forwards;
        }}
        p {{
            font-size: 2rem !important; /* Description bigger */
            animation: fadeIn 1.5s ease forwards;
        }}

        /* Button styling */
        .stButton > button {{
            background: linear-gradient(135deg, #14B8A6, #0D9488);
            color: black !important;
            border-radius: 12px;
            font-weight: 700;
            padding: 1rem 2rem;
            font-size: 1.4rem; /* Bigger button text */
            transition: all 0.3s ease;
        }}
        .stButton > button:hover {{
            transform: scale(1.05);
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
        }}

        /* Info box styling */
        .stInfo {{
            border-radius: 12px !important;
            background-color: rgba(255,255,255,0.8) !important;
            color: black !important;
            padding: 2rem 2.5rem;
            text-align: center;
            margin: 1rem auto;
            max-width: 700px;
            font-size: 1.5rem; /* Bigger info text */
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Set the background
set_background("assets/ma.jpg")

# ---------------- MAIN CONTENT ----------------
st.title("🩺 RAG-based Medical Assistant")

st.markdown("""


An AI-powered medical assistant that integrates:


🧠 Machine Learning for disease prediction  

📄 RAG-based medical document retrieval  

🤖 Intelligent chatbot with feedback learning  

""")

st.divider()



if st.button("🩺 Learn: What is Hypertension?"):
    st.switch_page("pages/hypertension.py")

if st.button("🔍 Go to Disease Prediction & Chatbot"):
    st.switch_page("pages/pc.py")


