from langchain_groq import ChatGroq

from student_rag.config import GROQ_API_KEY


MODEL_NAME = "openai/gpt-oss-20b"


llm = ChatGroq(
    model=MODEL_NAME,
    api_key=GROQ_API_KEY,
    temperature=0.2,
    max_tokens=700
)


def generate_response(prompt: str) -> str:
    response = llm.invoke(prompt)
    return response.content