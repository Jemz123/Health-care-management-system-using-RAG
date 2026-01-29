# rag_medical_assistant.py
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import PyPDF2
from ollama import chat  # Correct import for Ollama
import os

# ------------------ Helper functions for safe input ------------------

def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")

def input_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def input_choice(prompt, choices):
    choices_str = "/".join(choices)
    while True:
        val = input(f"{prompt} ({choices_str}): ").strip()
        if val in choices:
            return val
        else:
            print(f"Invalid choice. Please choose from: {choices_str}")

# ------------------ Disease Prediction Module ------------------

# Load dataset
df = pd.read_csv(r"C:\Users\Administrator\Desktop\MINI\hypertension.csv")

# Drop non-essential columns
df = df.drop(columns=['Country'])

# Encode categorical columns
categorical_cols = ['Smoking_Status', 'Gender', 'Education_Level', 
                    'Employment_Status', 'Family_History', 'Diabetes', 'Physical_Activity_Level']
le_dict = {}
for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    le_dict[col] = le

# Features and labels
X = df.drop(columns=['Hypertension'])
y = df['Hypertension']

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)
def predict_disease(user_input):
    for col in categorical_cols:
        if col in user_input:
            le = le_dict[col]
            val = user_input[col]
            # Handle unseen labels
            if val not in le.classes_:
                print(f"Warning: '{val}' not seen in training data for {col}. Using most common category.")
                val = le.classes_[0]  # fallback to first class
            user_input[col] = le.transform([val])[0]
    user_input_df = pd.DataFrame([user_input])
    return clf.predict(user_input_df)[0]

# ------------------ PDF Document Retrieval Module ------------------

def load_pdf_text(pdf_path):
    if not os.path.exists(pdf_path):
        return ""
    pdf_text = ""
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                pdf_text += page_text + "\n"
    return pdf_text

def retrieve_document_from_pdf(pdf_path, disease):
    pdf_text = load_pdf_text(pdf_path)
    if not pdf_text:
        return "PDF not found or is empty."
    lines = pdf_text.split("\n")
    result = [line for line in lines if disease.lower() in line.lower()]
    if not result:
        return f"No information found for {disease} in the PDF."
    return "\n".join(result)

# ------------------ Chatbot Module ------------------

def answer_question(disease_text, user_question):
    response = chat(
        model="llama3:8b",  # use your installed model
        messages=[
            {"role": "system", "content": "You are a helpful medical assistant."},
            {"role": "user", "content": disease_text + "\n\nQuestion: " + user_question}
        ]
    )
    # Safely get the text from response
    try:
        return response.get('content') or response.get('result') or str(response)
    except Exception:
        return str(response)


# ------------------ Full Flow ------------------

if __name__ == "__main__":
    print("----- RAG-Based Medical Assistant -----\n")

    # Step 1: Collect user input with validation
    user_input = {
        "Age": input_int("Age: "),
        "BMI": input_float("BMI: "),
        "Cholesterol": input_float("Cholesterol: "),
        "Systolic_BP": input_float("Systolic BP: "),
        "Diastolic_BP": input_float("Diastolic BP: "),
        "Smoking_Status": input_choice("Smoking Status", ["Never", "Former", "Current"]),
        "Alcohol_Intake": input_float("Alcohol Intake (units/week): "),
        "Physical_Activity_Level": input_choice("Physical Activity Level", ["Low", "Medium", "High"]),
        "Family_History": input_choice("Family History", ["Yes", "No"]),
        "Diabetes": input_choice("Diabetes", ["Yes", "No"]),
        "Stress_Level": input_int("Stress Level (1-10): "),
        "Salt_Intake": input_float("Salt Intake (g/day): "),
        "Sleep_Duration": input_float("Sleep Duration (hrs/day): "),
        "Heart_Rate": input_float("Heart Rate: "),
        "LDL": input_float("LDL: "),
        "HDL": input_float("HDL: "),
        "Triglycerides": input_float("Triglycerides: "),
        "Glucose": input_float("Glucose: "),
        "Gender": input_choice("Gender", ["Male", "Female"]),
        "Education_Level": input_choice("Education Level", ["Primary", "Secondary", "Tertiary"]),
        "Employment_Status": input_choice("Employment Status", ["Unemployed", "Employed", "Student"])
    }

    # Step 2: Predict disease
    predicted_disease = predict_disease(user_input)
    print(f"\nPredicted Disease: {predicted_disease}\n")

    # Step 3: Retrieve info from PDF
    pdf_path = r"C:\Users\Administrator\Desktop\MINI\Hypertension.pdf"
    disease_info = retrieve_document_from_pdf(pdf_path, predicted_disease)
    print(f"Relevant Information from PDF:\n{disease_info}\n")

    # Step 4: Ask questions
    user_question = input("Ask a question about this disease: ")
    answer = answer_question(disease_info, user_question)
    print(f"\nChatbot Answer:\n{answer}")