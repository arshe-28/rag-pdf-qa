import os

from document_loader import load_pdf
from chunking import create_chunks
from embedding import generate_embeddings
from vector_store import create_vector_store
from retrieval import retrieve_chunks

documents = []

for filename in os.listdir("documents"):
    if filename.endswith(".pdf"):
        file_path = os.path.join("documents", filename)
        documents.extend(load_pdf(file_path))

chunks = create_chunks(documents)

embeddings = generate_embeddings(chunks)
index = create_vector_store(embeddings)

print("Total PDFs:", len(os.listdir("documents")))
print("Total chunks:", len(chunks))

question = "What is artificial intelligence?"

results = retrieve_chunks(question, index, chunks)

for result in results:
    print("\nRetrieved Text:", result["content"])
    print("Source:", result["metadata"]["source"])
    print("Page:", result["metadata"]["page"])