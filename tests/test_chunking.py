import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.document_processing.text_chunker import split_text_into_chunks

sample_text = """
Artificial Intelligence is transforming modern healthcare.
Machine learning helps doctors analyze medical images.

Deep learning improves disease detection and diagnosis.
Natural Language Processing helps analyze medical records.

These technologies support medical professionals
in making better decisions.
"""

chunks = split_text_into_chunks(
    sample_text,
    chunk_size=150,
    chunk_overlap=30
)

print("TOTAL CHUNKS:", len(chunks))

for i, chunk in enumerate(chunks, start=1):

    print(f"\nCHUNK {i}")
    print(chunk)
    print("CHARACTERS:", len(chunk))