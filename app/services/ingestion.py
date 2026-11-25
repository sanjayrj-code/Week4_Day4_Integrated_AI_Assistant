import os
import uuid
import fitz
import chromadb

from docx import Document
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "data/uploads")
CHROMA_DIR = os.getenv("CHROMA_DIR", "data/chroma")

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(CHROMA_DIR, exist_ok=True)

# Load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Create persistent ChromaDB client
chroma_client = chromadb.PersistentClient(path=CHROMA_DIR)

collection = chroma_client.get_or_create_collection(
    name="assistant_documents"
)


def extract_pdf(file_path):
    """Extract text from PDF with page numbers."""
    pages = []

    pdf = fitz.open(file_path)

    for page_number, page in enumerate(pdf, start=1):
        text = page.get_text()

        if text.strip():
            pages.append({
                "page": page_number,
                "text": text
            })

    pdf.close()
    return pages


def extract_docx(file_path):
    """Extract text from Word document."""
    document = Document(file_path)

    text = "\n".join(
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    )

    if not text.strip():
        return []

    return [{"page": 1, "text": text}]


def create_chunks(pages, chunk_size=500, overlap=50):
    """Split extracted text into smaller chunks."""
    chunks = []

    for page_data in pages:
        words = page_data["text"].split()

        start = 0

        while start < len(words):
            end = start + chunk_size
            chunk_text = " ".join(words[start:end])

            if chunk_text.strip():
                chunks.append({
                    "text": chunk_text,
                    "page": page_data["page"]
                })

            start += chunk_size - overlap

    return chunks


def ingest_document(file_path, filename):
    """Extract, chunk, embed and store a document."""

    extension = os.path.splitext(filename)[1].lower()

    if extension == ".pdf":
        pages = extract_pdf(file_path)

    elif extension == ".docx":
        pages = extract_docx(file_path)

    else:
        raise ValueError("Unsupported file type")

    chunks = create_chunks(pages)

    if not chunks:
        raise ValueError("No readable text found in document")

    document_id = str(uuid.uuid4())

    texts = [chunk["text"] for chunk in chunks]

    embeddings = embedding_model.encode(texts).tolist()

    ids = [
        f"{document_id}_{index}"
        for index in range(len(chunks))
    ]

    metadatas = [
        {
            "document_id": document_id,
            "filename": filename,
            "page": chunk["page"]
        }
        for chunk in chunks
    ]

    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return {
        "id": document_id,
        "chunks": len(chunks)
    }