
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load environment variables from local .env
load_dotenv()

# Read API key from Streamlit Cloud Secrets or local .env
try:
    api_key = st.secrets.get("GEMINI_API_KEY")
except Exception:
    api_key = None

if not api_key:
    api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "Gemini API key not found. "
        "Please configure GEMINI_API_KEY in .env or Streamlit Secrets."
    )

# Initialize Gemini client
client = genai.Client(api_key=api_key)
print("RESEARCHAI GEMINI MODEL: gemini-3.5-flash-lite")

def generate_answer(prompt):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
