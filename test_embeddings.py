from student_rag.embeddings.embedder import embed_texts


sentences = [
    "What is artificial intelligence?",
    "Explain the meaning of AI.",
    "How do I cook rice?"
]

# Generate embeddings
vectors = embed_texts(sentences)

# Display vector information
for index, vector in enumerate(vectors):

    print(f"\nSentence {index + 1}: {sentences[index]}")

    print(f"Vector dimensions: {len(vector)}")

    print(f"First five values: {vector[:5]}")


# Calculate cosine similarity using normalized vectors
def cosine_similarity(vector_a, vector_b):

    return sum(
        a * b for a, b in zip(vector_a, vector_b)
    )


similarity_1 = cosine_similarity(vectors[0], vectors[1])
similarity_2 = cosine_similarity(vectors[0], vectors[2])

print("\nSemantic similarity results:")

print("AI sentences:", similarity_1)

print("AI and cooking:", similarity_2)