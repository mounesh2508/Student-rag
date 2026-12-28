import numpy as np

from student_rag.embeddings.embedder import (
    embed_texts as manual_embed
)

from student_rag.langchain_impl.embeddings import (
    embed_documents as langchain_embed
)

texts = [
    "Artificial intelligence enables machines to perform intelligent tasks.",
    "Machine learning is a subset of artificial intelligence.",
    "Cooking requires ingredients and proper temperature."
]

# Manual implementation
manual_vectors = np.array(manual_embed(texts))

# LangChain implementation
langchain_vectors = np.array(langchain_embed(texts))

print("Manual shape:", manual_vectors.shape)
print("LangChain shape:", langchain_vectors.shape)

similarity = np.dot(
    manual_vectors[0],
    langchain_vectors[0]
)

print("Cosine similarity:", similarity)