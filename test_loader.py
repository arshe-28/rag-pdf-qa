from document_loader import load_pdf

pdf_path = "documents/document1.pdf"

documents = load_pdf(pdf_path)

print("Total pages extracted:", len(documents))

for doc in documents:

    print("\nSource:", doc["metadata"]["source"])
    print("Page:", doc["metadata"]["page"])
    print("Content:", doc["content"][:300])