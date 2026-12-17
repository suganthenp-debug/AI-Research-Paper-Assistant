import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.generation.gemini_client import generate_answer

question = """
Explain how machine learning helps doctors
detect diseases using medical images.
"""

print("Sending question to Gemini...")

answer = generate_answer(question)

print("\nGEMINI RESPONSE:")
print(answer)
