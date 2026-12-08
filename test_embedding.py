from document_loader import load_pdf
from chunking import create_chunks
from embedding import generate_embeddings

documents = load_pdf("documents/document1.pdf")

chunks = create_chunks(documents)

embeddings = generate_embeddings(chunks)

print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("First embedding:", embeddings[0])