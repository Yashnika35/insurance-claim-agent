import os
import json
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from pypdf import PdfReader

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)


def read_document(file_path):
    if file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    elif file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text

    else:
        raise ValueError("Unsupported file format")


def extract_fields(text):
    prompt = f"""
You are an insurance claims assistant.
Extract the following fields from the FNOL document.

Return ONLY valid JSON.
Fields:

Policy Number
Policyholder Name
Effective Dates
Date
Time
Location
Description
Claimant
Third Parties
Contact Details
Asset Type
Asset ID
Estimated Damage
Claim Type
Attachments
Initial Estimate

Document:

{text}
"""

    response = llm.invoke(prompt)

    content = response.content.strip()

    if content.startswith("```"):
        content = content.replace("```json", "").replace("```", "").strip()

    return json.loads(content)