
from src.embeddings.embedding_generator import EmbeddingGenerator
from src.generation.context_builder import build_context
from src.generation.prompt_template import create_prompt
from src.generation.gemini_client import generate_answer


def answer_question(question, vector_store, top_k=5):

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    # Step 1: Generate question embedding
    generator = EmbeddingGenerator()

    query_embedding = generator.generate_embeddings(
        [question]
    )[0]

    # Step 2: Retrieve and optimize relevant chunks
    retrieved_chunks = vector_store.search_chunks(
        query_embedding=query_embedding,
        top_k=top_k,
        candidate_k=15,
        max_per_page=2
    )

    # Step 3: Check whether relevant information exists
    if not retrieved_chunks:
        return {
            "answer": "No relevant information was found in the uploaded papers.",
            "sources": []
        }

    # Step 4: Build context
    context = build_context(retrieved_chunks)

    # Step 5: Create prompt
    prompt = create_prompt(question, context)

    # Step 6: Generate Gemini answer
    answer = generate_answer(prompt)

    # Step 7: Return answer and sources
    return {
        "answer": answer,
        "sources": retrieved_chunks
    }
