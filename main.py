from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
from document_loader import load_pdf
from chunking import create_chunks
from embedding import generate_embeddings
from vector_store import create_vector_store
from retrieval import retrieve_chunks
from gemini_service import generate_answer
from fastapi.middleware.cors import CORSMiddleware
import shutil
import uuid

app = FastAPI(
    title="RAG PDF Question Answering",
    description="A Retrieval-Augmented Generation application",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create documents folder if it doesn't exist
DOCUMENTS_DIR = Path("documents")
DOCUMENTS_DIR.mkdir(exist_ok=True)
faiss_index = None
stored_chunks = []
processed_files = set()


@app.get("/")
def home():
    return {
        "message": "RAG PDF QA API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    # Validate file extension
    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    # Generate a unique filename
    unique_filename = f"{uuid.uuid4().hex}_{Path(file.filename).name}"

    file_path = DOCUMENTS_DIR / unique_filename

    # Save uploaded PDF
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "PDF uploaded successfully!",
        "filename": file.filename,
        "saved_as": unique_filename
    }


@app.post("/process")
async def process_pdf(filename: str):
    global faiss_index, stored_chunks, processed_files

    file_path = DOCUMENTS_DIR / filename

    if not file_path.exists() or file_path.suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=404,
            detail="PDF not found."
        )

    if filename in processed_files:
        raise HTTPException(
            status_code=409,
            detail="This PDF has already been processed."
        )

    documents = load_pdf(str(file_path))
    chunks = create_chunks(documents)
    embeddings = generate_embeddings(chunks)

    if faiss_index is None:
        faiss_index = create_vector_store(embeddings)
    else:
        if embeddings.shape[1] != faiss_index.d:
            raise HTTPException(
                status_code=400,
                detail="Embedding dimensions do not match."
            )

        faiss_index.add(embeddings.astype("float32"))

    stored_chunks.extend(chunks)
    processed_files.add(filename)

    return {
        "message": "PDF processed successfully!",
        "filename": filename,
        "total_pages": len(documents),
        "new_chunks": len(chunks),
        "total_chunks": len(stored_chunks),
        "total_vectors_stored": faiss_index.ntotal,
        "embedding_dimension": embeddings.shape[1]
    }



@app.post("/ask")
async def ask_question(question: str):
    if faiss_index is None or not stored_chunks:
        raise HTTPException(
            status_code=400,
            detail="Please upload and process a PDF first."
        )

    results = retrieve_chunks(
        question,
        faiss_index,
        stored_chunks,
        top_k=3
    )

    context = "\n\n".join(
        chunk["content"] for chunk in results
    )

    answer = generate_answer(question, context)

    sources = []

    for chunk in results:
        source = chunk["metadata"].get("source")
        page = chunk["metadata"].get("page")

        source_info = {
            "source": source,
            "page": page
        }

        if source_info not in sources:
            sources.append(source_info)

    return {
        "question": question,
        "answer": answer,
        "retrieved_chunks": results,
        "sources": sources
    }
