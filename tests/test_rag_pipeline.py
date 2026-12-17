import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.embeddings.embedding_generator import EmbeddingGenerator
from src.retrieval.vector_store import VectorStore
from src.generation.rag_pipeline import answer_question


# Sample research paper content
chunks = [
    "Machine learning algorithms analyze medical images "
    "to help doctors identify diseases.",

    "Deep learning techniques improve disease detection "
    "and medical diagnosis.",

    "Artificial Intelligence helps healthcare professionals "
    "analyze large amounts of medical data.",

    "Solar energy is a renewable source of energy used "
    "to generate electricity.",

    "Natural Language Processing helps computers understand "
    "human language."
]


# Generate embeddings for sample chunks
generator = EmbeddingGenerator()

embeddings = generator.generate_embeddings(chunks)


# Create a separate test database
database = VectorStore(
    collection_name="test_rag_pipeline"
)


# Store sample research content
database.add_chunks(
    chunks=chunks,
    embeddings=embeddings,
    source="sample_healthcare_paper.pdf",
    page_numbers=[1, 2, 3, 4, 5]
)


# Ask a question
question = "How does machine learning help doctors?"


print("\nUSER QUESTION:")
print(question)

print("\nGENERATING RAG ANSWER...")


# Run the complete RAG pipeline
result = answer_question(
    question=question,
    vector_store=database,
    top_k=3
)


# Display the answer
print("\nAI GENERATED ANSWER:")
print(result["answer"])


# Display sources
print("\nSOURCE INFORMATION:")

for source in result["sources"]:

    print("\nDocument:", source["source"])
    print("Page:", source["page"])
    print("Retrieved text:", source["text"])

