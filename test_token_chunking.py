from document_loader import load_pdf
from token_chunking import create_token_chunks

documents = load_pdf("documents/document1.pdf")

chunks = create_token_chunks(
    documents,
    chunk_size=200,
    chunk_overlap=40
)

print("Total token-based chunks:", len(chunks))

encoding = __import__("tiktoken").get_encoding("cl100k_base")

for i, chunk in enumerate(chunks):

    token_count = len(encoding.encode(chunk["content"]))

    print(f"\nChunk {i + 1}")
    print("Tokens:", token_count)
    print("Characters:", len(chunk["content"]))
    print("Source:", chunk["metadata"]["source"])
    print("Page:", chunk["metadata"]["page"])
    print("Content:", chunk["content"])