from document_loader import load_pdf
from semantic_chunking import create_semantic_chunks

documents = load_pdf("documents/document1.pdf")

chunks = create_semantic_chunks(
    documents,
    similarity_threshold=0.5
)

print("Total semantic chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}")
    print("Source:", chunk["metadata"]["source"])
    print("Page:", chunk["metadata"]["page"])
    print("Content:", chunk["content"])