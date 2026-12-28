from student_rag.langchain_impl.vector_store import get_retriever

# Initialize retriever
retriever = get_retriever(k=2)

# Student question
query = "What is machine learning?"

# Retrieve relevant documents
documents = retriever.invoke(query)

print("\nSTUDENT QUESTION:", query)

for index, document in enumerate(documents, start=1):
    print(f"\nDocument {index}")
    print("Content:", document.page_content)
    print("Metadata:", document.metadata)