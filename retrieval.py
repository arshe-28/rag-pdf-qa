from embedding import model

def retrieve_chunks(question, index, chunks, top_k=3):

    query_embedding = model.encode([question])

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for i in indices[0]:
        results.append(chunks[i])

    return results