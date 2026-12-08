def create_paragraph_chunks(documents):

    all_chunks = []

    for document in documents:

        paragraphs = document["content"].split("\n\n")

        for paragraph in paragraphs:

            paragraph = paragraph.strip()

            if paragraph:
                all_chunks.append({
                    "content": paragraph,
                    "metadata": document["metadata"]
                })

    return all_chunks