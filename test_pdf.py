from student_rag.ingestion.loader import load_document

files = [
    "sample.pdf",
    "sample.txt",
    "sample.docx"
]

for file_path in files:

    print(f"\n{'=' * 50}")
    print(f"FILE: {file_path}")
    print("=" * 50)

    try:
        sections = load_document(file_path)

        print(f"Number of sections: {len(sections)}")

        for index, text in enumerate(sections, start=1):
            print(f"\nSECTION {index}")
            print(text)

    except Exception as error:
        print(f"Error: {error}")