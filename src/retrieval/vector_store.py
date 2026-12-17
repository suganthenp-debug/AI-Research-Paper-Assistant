
import chromadb
import re


class VectorStore:

    def __init__(
        self,
        path="vector_store",
        collection_name="research_papers"
    ):

        self.client = chromadb.PersistentClient(
            path=path
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def add_chunks(
        self,
        chunks,
        embeddings,
        source,
        page_numbers=None
    ):

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Each chunk must have one embedding."
            )

        if page_numbers is None:
            page_numbers = [1] * len(chunks)

        if len(page_numbers) != len(chunks):
            raise ValueError(
                "Each chunk must have one page number."
            )

        import uuid

        ids = [
            str(uuid.uuid4()) for _ in chunks
        ]

        metadatas = [
            {
                "source": source,
                "page": int(page)
            }
            for page in page_numbers
        ]

        self.collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings.tolist(),
            metadatas=metadatas
        )

        return ids

    def get_total_chunks(self):

        return self.collection.count()
    def clear_collection(self):

     collection_name = self.collection.name

     # Delete the old collection
     self.client.delete_collection(
        name=collection_name
     )

     # Create a fresh empty collection
     self.collection = self.client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"}
    )

    print("Old research paper data cleared successfully!")
    def search_chunks(
        self,
        query_embedding,
        top_k=5,
        candidate_k=15,
        max_per_page=2
    ):

        total_chunks = self.collection.count()

        if total_chunks == 0:
            return []

        if top_k <= 0:
            raise ValueError("top_k must be positive.")

        if max_per_page <= 0:
            raise ValueError("max_per_page must be positive.")

        candidate_k = max(candidate_k, top_k)

        number_to_retrieve = min(
            candidate_k,
            total_chunks
        )

        query_vector = (
            query_embedding.tolist()
            if hasattr(query_embedding, "tolist")
            else list(query_embedding)
        )

        results = self.collection.query(
            query_embeddings=[query_vector],
            n_results=number_to_retrieve,
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        candidates = []

        for i in range(len(results["documents"][0])):

            candidates.append({
                "text": results["documents"][0][i],
                "source": results["metadatas"][0][i]["source"],
                "page": results["metadatas"][0][i]["page"],
                "distance": results["distances"][0][i]
            })

        # Lower cosine distance means a closer match.
        candidates.sort(
            key=lambda chunk: chunk["distance"]
        )

        retrieved_chunks = []
        seen_texts = set()
        page_counts = {}

        # First pass: remove duplicates and encourage
        # diversity across document pages.
        for chunk in candidates:

            normalized_text = re.sub(
                r"\s+",
                " ",
                chunk["text"]
            ).strip().lower()

            if normalized_text in seen_texts:
                continue

            page_key = (
                chunk["source"],
                chunk["page"]
            )

            if page_counts.get(page_key, 0) >= max_per_page:
                continue

            retrieved_chunks.append(chunk)
            seen_texts.add(normalized_text)

            page_counts[page_key] = (
                page_counts.get(page_key, 0) + 1
            )

            if len(retrieved_chunks) >= top_k:
                break

        # Second pass: fill any remaining slots with
        # the best candidates, even if they share a page.
        if len(retrieved_chunks) < top_k:

            for chunk in candidates:

                normalized_text = re.sub(
                    r"\s+",
                    " ",
                    chunk["text"]
                ).strip().lower()

                if normalized_text in seen_texts:
                    continue

                retrieved_chunks.append(chunk)
                seen_texts.add(normalized_text)

                if len(retrieved_chunks) >= top_k:
                    break

        return retrieved_chunks
