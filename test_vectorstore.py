from student_rag.ingestion.loader import load_document
from student_rag.ingestion.cleaner import clean_text
from student_rag.ingestion.chunker import chunk_text
from student_rag.vector_store.store import store_chunks, search_similar


# STEP 1: Load document
sections = load_document("sample.docx")


# STEP 2: Clean document
cleaned_sections = [
    clean_text(section)
    for section in sections
]


# STEP 3: Generate chunks
chunks = []

for section in cleaned_sections:
    chunks.extend(
        chunk_text(
            section,
            chunk_size=1000,
            overlap=200
        )
    )


# STEP 4: Store chunks in ChromaDB
store_chunks(
    chunks=chunks,
    source="sample.docx"
)


# STEP 5: Search using a student question
query = "What are the main objectives of CalibTrack?"

results = search_similar(
    query=query,
    n_results=3
)


# STEP 6: Display retrieved results
print("\nRETRIEVED DOCUMENT CHUNKS")

for index, result in enumerate(results, start=1):

    print(f"\nRESULT {index}")

    print("Source:", result["metadata"]["source"])

    print("Chunk index:", result["metadata"]["chunk_index"])

    print("Cosine distance:", result["distance"])

    print("Content:", result["text"])