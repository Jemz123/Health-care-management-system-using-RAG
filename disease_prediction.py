# disease_prediction.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv(r"C:\Users\Administrator\Desktop\MINI\hypertension.csv")

# Drop columns that are not useful for prediction
df = df.drop(columns=['Country'])  # Drop Country or any other irrelevant column

# Encode categorical features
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

# Split dataset (for training purposes, optional if you just want prediction)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Random Forest
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

print("Model trained successfully!\n")

# Function to predict disease from user input
def predict_disease(user_input_dict):
    user_input = pd.DataFrame([user_input_dict])
    
    # Encode categorical features
    for col in categorical_cols:
     if col in user_input:
        # Convert to array with single element
        user_input[col] = le_dict[col].transform([user_input[col]])[0]

    prediction = clf.predict(user_input)[0]
    return prediction

# Example usage
if __name__ == "__main__":
    # Example user input
    user_input = {
    "Age": 58,
    "BMI": 29.5,
    "Cholesterol": 230,
    "Systolic_BP": 160,
    "Diastolic_BP": 79,
    "Smoking_Status": "Never",
    "Alcohol_Intake": 27.9,
    "Physical_Activity_Level": "Low",
    "Family_History": "Yes",
    "Diabetes": "Yes",
    "Stress_Level": 9,
    "Salt_Intake": 14.7,
    "Sleep_Duration": 6.1,
    "Heart_Rate": 80,
    "LDL": 100,
    "HDL": 75,
    "Triglycerides": 72,
    "Glucose": 179,
    "Gender": "Female",
    "Education_Level": "Primary",
    "Employment_Status": "Unemployed"
}


    predicted_disease = predict_disease(user_input)
    print("Predicted Disease:", predicted_disease)