from student_rag.ingestion.loader import load_document
from student_rag.ingestion.cleaner import clean_text
from student_rag.ingestion.chunker import chunk_text


file_path = "sample.docx"

# Step 1: Extract document text
sections = load_document(file_path)

# Step 2: Clean extracted text
cleaned_sections = [
    clean_text(section)
    for section in sections
]

# Step 3: Generate chunks
for section in cleaned_sections:

    chunks = chunk_text(
        section,
        chunk_size=1000,
        overlap=200
    )

    print(f"\nTotal chunks: {len(chunks)}")

    for index, chunk in enumerate(chunks, start=1):

        print(f"\nCHUNK {index}")
        print(f"Characters: {len(chunk)}")
        print(chunk)