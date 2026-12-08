from document_loader import load_pdf
from chunking import create_chunks
from embedding import generate_embeddings
from vector_store import create_vector_store

documents = load_pdf("documents/document1.pdf")
chunks = create_chunks(documents)
embeddings = generate_embeddings(chunks)

index = create_vector_store(embeddings)

print("Vectors stored:", index.ntotal)
print("Vector dimensions:", index.d)