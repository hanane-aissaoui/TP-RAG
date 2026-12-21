
import chromadb
import hashlib

from src.embeddings import generate_embeddings


# Create a persistent ChromaDB database
client = chromadb.PersistentClient(path="vectorstore")

collection = client.get_or_create_collection(
    name="course_documents",
    metadata={"hnsw:space": "cosine"}
)


def index_chunks(chunks, source, page=None):
    """Store text chunks and their embeddings in ChromaDB."""

    if not chunks:
        return

    embeddings = generate_embeddings(chunks)

    ids = []
    metadatas = []

    for i, chunk in enumerate(chunks):
        unique_text = f"{source}_{page}_{i}_{chunk}"
        chunk_id = hashlib.sha256(
            unique_text.encode("utf-8")
        ).hexdigest()

        ids.append(chunk_id)

        metadata = {
            "source": source,
            "chunk_index": i
        }

        if page is not None:
            metadata["page"] = page

        metadatas.append(metadata)

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )


def search_chunks(question, top_k=3):
    """Find the most relevant chunks for a question."""

    query_embedding = generate_embeddings([question])

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k
    )

    return results
