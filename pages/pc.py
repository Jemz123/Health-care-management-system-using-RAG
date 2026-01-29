import streamlit as st
from disease_prediction import predict_disease
from document_retrieval import retrieve_document
from chatbot_feedback import answer_question, save_feedback

st.set_page_config(
    page_title="Prediction & Chatbot",
    layout="centered"
)

st.title("🔍 Disease Prediction & Medical Chatbot")

# ------------------ SESSION STATE ------------------
if "disease" not in st.session_state:
    st.session_state.disease = None

if "disease_info" not in st.session_state:
    st.session_state.disease_info = None

if "user_question" not in st.session_state:
    st.session_state.user_question = ""

# ------------------ USER INPUT ------------------
st.header("Enter your health details")

user_input = {
    "Age": st.number_input("Age", 1, 120, 30),
    "BMI": st.number_input("BMI", value=22.0),
    "Cholesterol": st.number_input("Cholesterol", value=180),
    "Systolic_BP": st.number_input("Systolic BP", value=120),
    "Diastolic_BP": st.number_input("Diastolic BP", value=80),
    "Smoking_Status": st.selectbox("Smoking Status", ["Never", "Former", "Current"]),
    "Alcohol_Intake": st.number_input("Alcohol Intake (units/week)", value=0.0),
    "Physical_Activity_Level": st.selectbox("Physical Activity Level", ["Low", "Medium", "High"]),
    "Family_History": st.selectbox("Family History", ["No", "Yes"]),
    "Diabetes": st.selectbox("Diabetes", ["No", "Yes"]),
    "Stress_Level": st.slider("Stress Level", 1, 10, 5),
    "Salt_Intake": st.number_input("Salt Intake (g/day)", value=5.0),
    "Sleep_Duration": st.number_input("Sleep Duration (hrs/day)", value=7.0),
    "Heart_Rate": st.number_input("Heart Rate", value=70),
    "LDL": st.number_input("LDL", value=100),
    "HDL": st.number_input("HDL", value=50),
    "Triglycerides": st.number_input("Triglycerides", value=150),
    "Glucose": st.number_input("Glucose", value=90),
    "Gender": st.selectbox("Gender", ["Male", "Female"]),
    "Education_Level": st.selectbox("Education Level", ["Primary", "Secondary", "Tertiary"]),
    "Employment_Status": st.selectbox("Employment Status", ["Unemployed", "Employed", "Student"])
}

# ------------------ PREDICTION ------------------
if st.button("🔍 Predict Disease"):
    st.session_state.disease = predict_disease(user_input)
    st.session_state.disease_info = retrieve_document(st.session_state.disease)

# ------------------ RESULTS ------------------
if st.session_state.disease:
    st.success(f"Predicted Disease: **{st.session_state.disease}**")
    st.info(st.session_state.disease_info)

    st.subheader("💬 Ask the Medical Assistant")

    st.session_state.user_question = st.text_input(
        "Your question",
        value=st.session_state.user_question
    )

    if st.button("Get Answer"):
        answer = answer_question(
            st.session_state.disease_info,
            st.session_state.user_question
        )
        st.write(answer)

        feedback = st.radio("Was this answer helpful?", ["Yes", "No"])
        save_feedback(
            st.session_state.disease,
            st.session_state.user_question,
            feedback
        )

st.divider()

if st.button("⬅️ Back to Home"):
    st.switch_page("app.py")
