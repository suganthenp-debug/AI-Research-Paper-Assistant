import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.embeddings.embedding_generator import EmbeddingGenerator

from src.retrieval.vector_store import VectorStore


# Sample research paper chunks
chunks = [
    "Artificial Intelligence improves healthcare.",
    "Machine learning helps doctors analyze medical images.",
    "Deep learning improves disease detection."
]


# Generate embeddings
generator = EmbeddingGenerator()

embeddings = generator.generate_embeddings(chunks)


# Connect to a separate test collection
database = VectorStore(
    collection_name="test_research_papers"
)


# Store the chunks and embeddings
ids = database.add_chunks(
    chunks=chunks,
    embeddings=embeddings,
    source="sample_research_paper.pdf",
    page_numbers=[1, 2, 3]
)


# Display results
print("Successfully stored embeddings!")

print("Number of inserted chunks:", len(ids))

print("Total chunks in database:", database.get_total_chunks())
