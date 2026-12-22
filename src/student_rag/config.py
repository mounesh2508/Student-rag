import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ChromaDB configuration
CHROMA_DB_PATH = "chroma_db"
COLLECTION_NAME = "student_documents"