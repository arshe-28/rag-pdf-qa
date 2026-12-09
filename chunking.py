from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_chunks(documents, chunk_size=1000, chunk_overlap=200):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    all_chunks = []

    for document in documents:

        chunks = splitter.split_text(document["content"])

        for chunk in chunks:

            all_chunks.append({
                "content": chunk,
                "metadata": document["metadata"]
            })

    return all_chunks