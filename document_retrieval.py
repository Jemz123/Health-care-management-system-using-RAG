# document_retrieval.py
import os
import PyPDF2
import textwrap

PDF_PATH = r"C:\Users\Administrator\Desktop\MINI\Hypertension.pdf"

def retrieve_document(disease):
    if not os.path.exists(PDF_PATH):
        return "PDF not found."

    pdf_text = ""
    with open(PDF_PATH, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text = page.extract_text()
            if text:
                pdf_text += text + "\n"

    lines = pdf_text.split("\n")

    # Collect relevant lines with some context
    relevant_lines = []
    for i, line in enumerate(lines):
        if disease.lower() in line.lower():
            start = max(i - 2, 0)
            end = min(i + 3, len(lines))
            relevant_lines.extend(lines[start:end])

    if not relevant_lines:
        return f"No information found for {disease} in the document."

    # Clean text
    cleaned = []
    for line in relevant_lines:
        line = line.strip()
        if len(line) > 20 and not line.isupper():
            cleaned.append(line)

    # Remove duplicates
    cleaned = list(dict.fromkeys(cleaned))

    # Limit size
    cleaned = cleaned[:6]

    # Final formatted response
    response = f"🩺 **About {disease.capitalize()}**\n\n"
    for line in cleaned:
        response += f"- {textwrap.fill(line, width=80)}\n"

    return response
