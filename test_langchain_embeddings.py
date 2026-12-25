import numpy as np

# Original manual implementation
from student_rag.embeddings.embedder import (
    embed_texts as manual_embed
)

# New LangChain implementation
from student_rag.langchain_impl.embeddings import (
    embed_documents as langchain_embed
)

texts = [
    "Artificial intelligence enables machines to perform intelligent tasks.",
    "Machine learning is a subset of artificial intelligence.",
    "Cooking requires ingredients and proper temperature."
]

# Generate embeddings using both approaches
manual_vectors = manual_embed(texts)
langchain_vectors = langchain_embed(texts)

# Convert to NumPy arrays
manual_vectors = np.array(manual_vectors)
langchain_vectors = np.array(langchain_vectors)

print("Manual embedding shape:", manual_vectors.shape)
print("LangChain embedding shape:", langchain_vectors.shape)

# Compare the first sentence's embeddings
similarity = np.dot(
    manual_vectors[0],
    langchain_vectors[0]
)

print("Similarity between implementations:", similarity)