
import re


def split_text_into_chunks(
    text,
    chunk_size=1000,
    chunk_overlap=150
):

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if chunk_overlap < 0:
        raise ValueError("Chunk overlap cannot be negative.")

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "Chunk overlap must be smaller than chunk size."
        )

    if not text or not text.strip():
        return []

    # Preserve paragraph boundaries
    paragraphs = re.split(r"\n\s*\n", text.strip())

    sentences = []

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        # Split paragraphs into sentences
        parts = re.split(
            r"(?<=[.!?])\s+",
            paragraph
        )

        for part in parts:

            part = part.strip()

            if not part:
                continue

            # Handle sentences longer than chunk_size
            if len(part) > chunk_size:

                start = 0

                while start < len(part):

                    end = start + chunk_size

                    sentences.append(part[start:end])

                    if end >= len(part):
                        break

                    start = end - chunk_overlap

            else:
                sentences.append(part)

    # Combine sentences into chunks
    chunks = []
    current_chunk = []

    for sentence in sentences:

        candidate = " ".join(
            current_chunk + [sentence]
        )

        if len(candidate) <= chunk_size:

            current_chunk.append(sentence)

        else:

            if current_chunk:

                chunks.append(
                    " ".join(current_chunk)
                )

            # Preserve sentence-level overlap
            overlap = []
            overlap_length = 0

            for previous in reversed(current_chunk):

                extra_length = len(previous) + (
                    1 if overlap else 0
                )

                if overlap_length + extra_length > chunk_overlap:
                    break

                overlap.insert(0, previous)
                overlap_length += extra_length

            current_chunk = overlap

            # Remove older overlap if needed
            while (
                current_chunk
                and len(" ".join(current_chunk + [sentence])) > chunk_size
            ):
                current_chunk.pop(0)

            current_chunk.append(sentence)

    if current_chunk:

        chunks.append(" ".join(current_chunk))

    return chunks
