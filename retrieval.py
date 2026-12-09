from embedding import model


def retrieve_chunks(question, index, chunks, top_k=3):
    """
    Retrieve the globally most relevant chunks.
    Used by the existing normal /ask endpoint.
    """
    if index is None or not chunks or index.ntotal == 0:
        return []

    query_embedding = model.encode([question]).astype("float32")
    search_k = min(top_k, index.ntotal)
    distances, indices = index.search(query_embedding, search_k)

    results = []
    for i in indices[0]:
        if i < 0 or i >= len(chunks):
            continue
        results.append(chunks[i])

    return results


def retrieve_chunks_by_document(question, index, chunks, top_k_per_document=4):
    """
    Retrieve relevant chunks separately for every PDF source.

    We search the existing FAISS index, then group the ranked results
    by each chunk's metadata['source']. This ensures that comparison
    context contains information from every processed PDF.
    """
    if index is None or not chunks or index.ntotal == 0:
        return {}

    query_embedding = model.encode([question]).astype("float32")

    # Search all indexed vectors so we can select the best matches
    # separately for each document rather than only globally.
    distances, indices = index.search(query_embedding, index.ntotal)

    grouped_results = {}

    for distance, chunk_index in zip(distances[0], indices[0]):
        if chunk_index < 0 or chunk_index >= len(chunks):
            continue

        chunk = chunks[chunk_index]
        metadata = chunk.get("metadata", {})
        source = metadata.get("source", "Unknown document")

        grouped_results.setdefault(source, [])

        if len(grouped_results[source]) < top_k_per_document:
            # Copy the chunk so the returned result can include its score
            # without modifying the original stored chunk.
            result = {
                "content": chunk.get("content", ""),
                "metadata": metadata,
                "distance": float(distance)
            }
            grouped_results[source].append(result)

    return grouped_results
