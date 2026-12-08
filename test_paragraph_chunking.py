from document_loader import load_pdf
from paragraph_chunking import create_paragraph_chunks

documents = load_pdf("documents/document1.pdf")

chunks = create_paragraph_chunks(documents)

print("Total paragraph-based chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}")
    print("Characters:", len(chunk["content"]))
    print("Source:", chunk["metadata"]["source"])
    print("Page:", chunk["metadata"]["page"])
    print("Content:", chunk["content"])