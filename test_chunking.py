from document_loader import load_pdf
from chunking import create_chunks

documents = load_pdf("documents/document1.pdf")

chunks = create_chunks(
    documents,
    chunk_size=1000,
    chunk_overlap=200
)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):

    print(
        f"Chunk {i + 1}: "
        f"{len(chunk['content'])} characters"
    )
    print("Source:", chunk["metadata"]["source"])
    print("Page:", chunk["metadata"]["page"])
    print("Content:", chunk["content"])