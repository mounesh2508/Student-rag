from langchain_chroma import Chroma
from langchain_core.documents import Document

from student_rag.config import CHROMA_DB_PATH, COLLECTION_NAME
from student_rag.langchain_impl.embeddings import embeddings_model


def get_vector_store() -> Chroma:
    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings_model,
        persist_directory=CHROMA_DB_PATH,
        collection_metadata={"hnsw:space": "cosine"}
    )


def add_chunks(chunks: list[str], source: str) -> None:
    if not chunks:
        raise ValueError("No chunks provided")

    documents = [
        Document(
            page_content=chunk,
            metadata={
                "source": source,
                "chunk_index": index
            }
        )
        for index, chunk in enumerate(chunks)
    ]

    ids = [
        f"{source}::chunk::{index}"
        for index in range(len(chunks))
    ]

    vector_store = get_vector_store()

    vector_store.add_documents(
        documents=documents,
        ids=ids
    )

    print(f"Successfully stored {len(documents)} chunks")


def search_similar(
    query: str,
    n_results: int = 3
) -> list[dict]:

    vector_store = get_vector_store()

    results = vector_store.similarity_search_with_score(
        query=query,
        k=n_results
    )

    matches = []

    for document, distance in results:
        matches.append({
            "text": document.page_content,
            "metadata": document.metadata,
            "distance": distance
        })

    return matches


def get_retriever(k: int = 3):
    vector_store = get_vector_store()

    return vector_store.as_retriever(
        search_kwargs={"k": k}
    )