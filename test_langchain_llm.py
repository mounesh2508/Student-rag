from student_rag.langchain_impl.llm import generate_response

question = """
Explain the difference between Artificial Intelligence
and Machine Learning in simple terms.
"""

answer = generate_response(question)

print("\nQUESTION:")
print(question)

print("\nLLM RESPONSE:")
print(answer)