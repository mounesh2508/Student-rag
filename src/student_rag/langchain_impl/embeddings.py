from langchain_huggingface import HuggingFaceEmbeddings

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# Initialize the embedding model once
embeddings_model = HuggingFaceEmbeddings(
    model_name=MODEL_NAME,
    encode_kwargs={
        "normalize_embeddings": True
    }
)


def embed_documents(texts: list[str]) -> list[list[float]]:
    return embeddings_model.embed_documents(texts)


def embed_query(query: str) -> list[float]:
    return embeddings_model.embed_query(query)