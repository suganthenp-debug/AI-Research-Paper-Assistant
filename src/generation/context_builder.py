
def build_context(retrieved_chunks):

    context_parts = []

    for i, chunk in enumerate(retrieved_chunks, start=1):

        chunk_id = f"C{i}"

        context_part = f"""
[CHUNK ID: {chunk_id}]

Document: {chunk['source']}
Page: {chunk['page']}

Retrieved Content:
{chunk['text']}

--------------------------------
"""

        context_parts.append(context_part)

    return "\n".join(context_parts)
