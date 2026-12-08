import tiktoken

def create_token_chunks(documents, chunk_size=200, chunk_overlap=40):

    encoding = tiktoken.get_encoding("cl100k_base")

    if chunk_overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    all_chunks = []

    for document in documents:

        tokens = encoding.encode(document["content"])

        start = 0

        while start < len(tokens):

            end = start + chunk_size

            chunk_tokens = tokens[start:end]

            chunk_text = encoding.decode(chunk_tokens)

            all_chunks.append({
                "content": chunk_text,
                "metadata": document["metadata"]
            })

            start += chunk_size - chunk_overlap

    return all_chunks