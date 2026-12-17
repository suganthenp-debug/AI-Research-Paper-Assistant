
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load local .env file when running on your computer
load_dotenv()

# Get API key from Streamlit Cloud Secrets or local .env
api_key = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Please configure GEMINI_API_KEY.")

# Initialize Gemini client
client = genai.Client(api_key=api_key)


def generate_answer(prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
