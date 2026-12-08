from document_loader import load_pdf
from sentence_chunking import create_sentence_chunks

documents = load_pdf("documents/document1.pdf")

chunks = create_sentence_chunks(
    documents,
    max_chars=500,
    overlap_sentences=1
)

print("Total sentence-based chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}")
    print("Characters:", len(chunk["content"]))
    print("Source:", chunk["metadata"]["source"])
    print("Page:", chunk["metadata"]["page"])
    print("Content:", chunk["content"])