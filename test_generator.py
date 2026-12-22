from student_rag.vector_store.store import search_similar
from student_rag.generator.generator import generate_answer


question = "Who is the CEO of CalibTrack?"

# Step 1: Retrieve relevant chunks
retrieved_chunks = search_similar(
    query=question,
    n_results=3
)

# Step 2: Generate an answer using Groq
answer = generate_answer(
    question=question,
    retrieved_chunks=retrieved_chunks
)

# Step 3: Display the result
print("\nSTUDENT QUESTION")
print(question)

print("\nGENERATED ANSWER")
print(answer)