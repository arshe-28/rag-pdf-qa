import re
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


model = SentenceTransformer("all-MiniLM-L6-v2")


def create_semantic_chunks(documents, similarity_threshold=0.5):

    all_chunks = []

    for document in documents:

        sentences = re.split(
            r'(?<=[.!?])\s+',
            document["content"].strip()
        )

        sentences = [s.strip() for s in sentences if s.strip()]

        if not sentences:
            continue

        embeddings = model.encode(sentences)

        current_chunk = [sentences[0]]

        for i in range(1, len(sentences)):

            similarity = cosine_similarity(
                [embeddings[i - 1]],
                [embeddings[i]]
            )[0][0]

            if similarity >= similarity_threshold:
                current_chunk.append(sentences[i])

            else:
                all_chunks.append({
                    "content": " ".join(current_chunk),
                    "metadata": document["metadata"]
                })

                current_chunk = [sentences[i]]

        if current_chunk:
            all_chunks.append({
                "content": " ".join(current_chunk),
                "metadata": document["metadata"]
            })

    return all_chunks