import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.embeddings.embedding_generator import EmbeddingGenerator
from src.retrieval.vector_store import VectorStore

# Sample research paper chunks
chunks = [
    "Artificial Intelligence helps doctors identify diseases "
    "by analyzing medical data.",

    "Machine learning algorithms can analyze medical images "
    "and help detect diseases.",

    "Deep learning techniques are used for image recognition "
    "and medical diagnosis.",

    "Solar energy is a renewable source of energy used to "
    "generate electricity.",

    "Natural Language Processing helps computers understand "
    "and analyze human language."
]

# Generate embeddings
generator = EmbeddingGenerator()
embeddings = generator.generate_embeddings(chunks)

# Create a separate test collection
database = VectorStore(
    collection_name="test_semantic_search"
)

# Store sample chunks
database.add_chunks(
    chunks=chunks,
    embeddings=embeddings,
    source="sample_research_paper.pdf",
    page_numbers=[1, 2, 3, 4, 5]
)

# User's search question
user_query = "How does machine learning help doctors?"

# Convert question into embedding
query_embedding = generator.generate_embeddings(
    [user_query]
)[0]

# Retrieve the three most relevant chunks
results = database.search_chunks(
    query_embedding=query_embedding,
    top_k=3
)

# Display results
print("\nUSER QUESTION:")
print(user_query)

print("\nRETRIEVED RESULTS:")

for i, result in enumerate(results, start=1):
    print(f"\nRESULT {i}")
    print("Text:", result["text"])
    print("Source:", result["source"])
    print("Page:", result["page"])
    print("Distance:", result["distance"])