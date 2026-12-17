from sentence_transformers import util
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.embeddings.embedding_generator import EmbeddingGenerator


generator = EmbeddingGenerator()

sentences = [
    "Artificial Intelligence improves healthcare.",
    "AI helps doctors improve medical treatment.",
    "The weather is sunny today."
]

embeddings = generator.generate_embeddings(sentences)

print("Number of sentences:", len(sentences))

print("Embedding shape:", embeddings.shape)

print("\nFirst sentence embedding:")
print(embeddings[0])

print("\nEmbedding dimensions:")
print(len(embeddings[0]))
similarity_ab = util.cos_sim(
    embeddings[0],
    embeddings[1]
)

similarity_ac = util.cos_sim(
    embeddings[0],
    embeddings[2]
)

print("\nSimilarity between A and B:", similarity_ab.item())

print("Similarity between A and C:", similarity_ac.item())