from student_rag.ingestion.loader import load_document
from student_rag.ingestion.cleaner import clean_text


file_path = "sample.docx"

sections = load_document(file_path)

for index, text in enumerate(sections, start=1):

    print(f"\nBEFORE CLEANING:\n")
    print(repr(text))

    cleaned_text = clean_text(text)

    print(f"\nAFTER CLEANING:\n")
    print(repr(cleaned_text))