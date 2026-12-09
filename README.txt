# Updated RAG PDF Question Answering project files

## Included files
- main.py (updated)
- retrieval.py (updated)
- gemini_service.py (updated)
- chunking.py (unchanged from your upload)
- embedding.py (unchanged from your upload)
- vector_store.py (unchanged from your upload)

Keep your existing `document_loader.py` in the same project folder. It was not part of the six uploaded files, so it is not included here.

## Apply the files
1. Make a backup of your current project folder.
2. Replace the matching six Python files with these versions.
3. Keep `document_loader.py`, `.env`, `.gitignore`, and your existing project setup.
4. Confirm `.env` contains `GEMINI_API_KEY=your_actual_key` (do not share the key).
5. Ensure `.env` is listed in `.gitignore`.

## Run
From your project folder, activate your existing virtual environment and run:

    python -m uvicorn main:app --reload --port 8001

Open:

    http://127.0.0.1:8001/docs

## Test in Swagger
Important: the FAISS index and processed chunks are held in memory. After a server restart, process both PDFs again.

1. POST `/upload` with the first PDF. Copy the `saved_as` value from the response.
2. POST `/upload` with the second PDF. Copy its `saved_as` value.
3. POST `/process` with the first `saved_as` filename.
4. POST `/process` with the second `saved_as` filename.
5. POST `/ask` with a normal question to check that normal Q&A still works.
6. POST `/compare` with a question such as `Compare both documents based on their objectives, existing system, proposed system, modules, architecture and features.`

The `/compare` endpoint compares all distinct processed PDF sources currently held in memory. If more than two PDFs have been processed, it will include all of them.

## Notes
- `/ask` remains the normal question-answering endpoint.
- `/compare` performs retrieval separately for each document and asks Gemini to compare the document-specific contexts.
- The comparison only covers information in the retrieved chunks. If the documents are long and important sections are missed, increase `top_k_per_document` in the `/compare` request (maximum 10), or refine the comparison question.
- This implementation does not persist the FAISS index across server restarts.
