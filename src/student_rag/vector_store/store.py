import chromadb

from student_rag.config import CHROMA_DB_PATH, COLLECTION_NAME
from student_rag.embeddings.embedder import embed_texts, embed_query


def get_collection():

    client = chromadb.PersistentClient(
        path=CHROMA_DB_PATH
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    return collection


def store_chunks(chunks: list[str], source: str):

    if not chunks:
        raise ValueError("No chunks provided")

    collection = get_collection()

    # Convert document chunks into vectors
    embeddings = embed_texts(chunks)

    # Generate unique IDs for each chunk
    ids = [
        f"{source}::chunk::{index}"
        for index in range(len(chunks))
    ]

    # Store chunks, vectors and metadata
    metadatas = [
        {
            "source": source,
            "chunk_index": index
        }
        for index in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"Successfully stored {len(chunks)} chunks")


def search_similar(query: str, n_results: int = 3):

    collection = get_collection()

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    # Convert student question into an embedding
    query_embedding = embed_query(query)

    # Search for similar vectors
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(n_results, total_chunks)
    )

    # Organize the search results
    matches = []

    for index in range(len(results["ids"][0])):

        matches.append({
            "text": results["documents"][0][index],
            "metadata": results["metadatas"][0][index],
            "distance": results["distances"][0][index]
        })

    return matches