# chatbot_feedback.py
from ollama import chat
import csv

def answer_question(disease_text, user_question):
    prompt = f"""
You are a medical assistant.

First, try to answer the question using the disease information below.
If the answer is not clearly present, use your general medical knowledge,
but keep the answer accurate, simple, and safe.

Disease Information:
{disease_text}

Question:
{user_question}
"""

    response = chat(
        model="llama3:8b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]


def save_feedback(disease, question, feedback):
    with open("feedback.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([disease, question, feedback])