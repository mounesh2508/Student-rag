from student_rag.langchain_impl.vector_store import (
    add_chunks,
    search_similar
)

# Sample documents for testing
chunks = [
    "Artificial intelligence enables machines to perform tasks that normally require human intelligence.",
    "Machine learning is a subset of artificial intelligence that learns patterns from data.",
    "Photosynthesis is the process by which plants convert sunlight into chemical energy."
]

# Store documents
add_chunks(
    chunks=chunks,
    source="langchain_stage2_test"
)

# Search relevant documents
query = "What is machine learning?"

results = search_similar(
    query=query,
    n_results=2
)

print("\nSEARCH QUERY:", query)

for index, result in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Content:", result["text"])
    print("Metadata:", result["metadata"])
    print("Distance:", result["distance"])