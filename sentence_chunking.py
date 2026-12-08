import re

def create_sentence_chunks(documents, max_chars=500, overlap_sentences=1):
    all_chunks = []

    for document in documents:
        sentences = re.split(
            r'(?<=[.!?])\s+',
            document["content"].strip()
        )

        current_chunk = []

        for sentence in sentences:
            if not sentence.strip():
                continue

            current_length = len(" ".join(current_chunk + [sentence]))

            if current_length <= max_chars:
                current_chunk.append(sentence)

            else:
                if current_chunk:
                    all_chunks.append({
                        "content": " ".join(current_chunk),
                        "metadata": document["metadata"]
                    })

                current_chunk = current_chunk[-overlap_sentences:] + [sentence]

        if current_chunk:
            all_chunks.append({
                "content": " ".join(current_chunk),
                "metadata": document["metadata"]
            })

    return all_chunks