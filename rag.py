
import os
import chromadb
import ollama

from pypdf import PdfReader

EMBEDDING_MODEL = "nomic-embed-text"

# Create a persistent local vector database
client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="pdf_documents"
)


def create_chunks(text, chunk_size=1000, overlap=150):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def get_embedding(text):
    result = ollama.embed(
        model=EMBEDDING_MODEL,
        input=text
    )

    return result["embeddings"][0]


def process_pdf(pdf_file):

    reader = PdfReader(pdf_file)

    # Replace the previous index for this filename
    filename = os.path.basename(pdf_file.name)

    collection.delete(
        where={"source": filename}
    )

    documents = []
    metadatas = []
    embeddings = []
    ids = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        chunks = create_chunks(text)

        for chunk_number, chunk in enumerate(chunks):

            embedding = get_embedding(chunk)

            documents.append(chunk)
            embeddings.append(embedding)

            metadatas.append({
                "source": filename,
                "page": page_number
            })

            ids.append(
                f"{filename}_{page_number}_{chunk_number}"
            )

    if not documents:
        raise ValueError(
            "No readable text found in this PDF."
        )

    collection.add(
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )

    return len(documents)


def retrieve_context(question, top_k=4):

    if collection.count() == 0:
        return []

    question_embedding = get_embedding(question)

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(top_k, collection.count())
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    retrieved = []

    for document, metadata in zip(documents, metadatas):

        retrieved.append({
            "text": document,
            "source": metadata["source"],
            "page": metadata["page"]
        })

    return retrieved
