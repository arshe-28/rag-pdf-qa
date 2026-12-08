import pymupdf
import os

def load_pdf(file_path):

    documents = []

    pdf = pymupdf.open(file_path)

    for page_number, page in enumerate(pdf):

        text = page.get_text()

        if text.strip():

            documents.append({
                "content": text,
                "metadata": {
                    "source": os.path.basename(file_path),
                    "page": page_number + 1
                }
            })

    pdf.close()

    return documents