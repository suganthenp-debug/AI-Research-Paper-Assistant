import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.generation.context_builder import build_context
from src.generation.prompt_template import create_prompt

# Sample retrieved chunks
retrieved_chunks = [
    {
        "text": "Machine learning helps doctors analyze medical images.",
        "source": "healthcare_paper.pdf",
        "page": 2
    },
    {
        "text": "Deep learning improves disease detection.",
        "source": "healthcare_paper.pdf",
        "page": 3
    }
]

# Build context
context = build_context(retrieved_chunks)

print("GENERATED CONTEXT:")
print(context)

# User question
question = "How does machine learning help doctors?"

# Create prompt
prompt = create_prompt(question, context)

print("\nGENERATED PROMPT:")
print(prompt)
