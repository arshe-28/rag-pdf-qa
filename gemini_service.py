import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY was not found. Add it to your .env file."
    )

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_answer(question, context):
    """Answer a normal question using only the retrieved context."""
    prompt = f"""
You are a helpful document question-answering assistant.

Answer the question using only the information provided in the context.
Combine relevant information when needed. Do not invent facts.

If the answer is not available in the context, say:
"The information is not available in the uploaded document."

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    return response.text


def generate_comparison(question, document_contexts):
    """
    Compare multiple documents using separately retrieved context
    for each source document.
    """
    sections = []

    for source, chunks in document_contexts.items():
        document_name = os.path.basename(str(source))
        chunk_text = "\n\n".join(
            chunk.get("content", "") for chunk in chunks
        )
        sections.append(
            f"DOCUMENT: {document_name}\n"
            f"Source identifier: {source}\n"
            f"Relevant extracted content:\n{chunk_text}"
        )

    combined_context = "\n\n==============================\n\n".join(sections)

    prompt = f"""
You are a careful document comparison assistant.

The user wants a comparison of the uploaded documents.
The context below is separated by document. Keep each document's
information associated with its own name.

Rules:
1. Compare the documents using only the supplied context.
2. Do not assume that a detail in one document also applies to another.
3. Do not invent missing features, technologies, objectives, or details.
4. If a comparison point is not available for a document, write
   "Not available in the retrieved content".
5. Start with a short overall summary.
6. Then provide a clear Markdown comparison table.
7. After the table, explain the most important similarities and differences.
8. If the retrieved content is insufficient for a reliable comparison,
   clearly say which additional sections or information are needed.
9. Do not claim to have read parts of a document that are not included
   in the supplied context.

User's comparison request:
{question}

DOCUMENT CONTEXTS:
{combined_context}

Comparison:
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )
    return response.text
