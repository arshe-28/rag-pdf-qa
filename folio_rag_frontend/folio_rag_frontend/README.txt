FOLIO — RAG PDF Q&A FRONTEND

A distinctive editorial-style React + Vite interface for your existing FastAPI RAG project.

FEATURES
- Multi-PDF upload
- Calls POST /upload, then POST /process for each PDF
- Shows upload / indexing / ready / failed states
- Question answering through POST /ask
- Shows source filenames and page references
- Cross-document comparison through POST /compare
- Responsive layout

RUN LOCALLY
1. Extract this ZIP.
2. Open the extracted folder in VS Code.
3. Open a terminal in this folder.
4. Run:
   npm install
   npm run dev
5. Open the localhost URL shown by Vite (usually http://localhost:5173).

BACKEND
The app expects FastAPI at:
http://127.0.0.1:8001

If your backend runs at another address, create a file named .env in this folder:
VITE_API_BASE_URL=http://127.0.0.1:8001

IMPORTANT — CORS
Your FastAPI backend must allow requests from the Vite origin.
If you see a CORS error in the browser console, add this near the top of main.py after creating `app`:

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Restart FastAPI after changing main.py.

IMPORTANT — IN-MEMORY INDEX
Your current backend keeps the FAISS index and processed-file list in memory.
After restarting the backend, upload and process the PDFs again through this interface.

API ROUTES USED
POST /upload        multipart field: file
POST /process       query parameter: filename
POST /ask           query parameter: question
POST /compare        query parameters: question, top_k_per_document

This is a working frontend integration, not just a static mockup. The UI's API calls match the backend routes discussed for this project.
