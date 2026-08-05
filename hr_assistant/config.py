''' all cofigration for assitant'''

import os
from dotenv import load_dotenv
load_dotenv()

 #env variables
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
JINA_API_KEY = os.getenv("JINA_API_KEY")


 # define data path
DATA_PATH = os.path.join("path","C:\\Users\\KAMINI TYAGI\\OneDrive\\Documents\\Desktop\\we\\rag\\data\\hr-policy")

#vector store path
VECTOR_STORE_PATH = os.path.join("data","faiss_index")

#models
LLM_MODEL = "openai/gpt-oss-120b"
GROQ_MODEL_NAME = "llama-3.1-8b-instant"
GROQ_TEMPERATURE = 0.0

EMBEDDING_MODEL = "jina-embeddings-v2-base-en"
# chunk size for splitting documents
CHUNK_SIZE = 500
CHUNK_OVERLAP = 60
#
#retrival results
TOP_K = 3

#system prompt for the assistant
SYSTEM_PROMPT = """You are a helpful HR assistant. You have access to the company's HR policies and documents. 
When a user asks a question, you should provide accurate and concise answers based on the information available in the documents."""


def check_api_keys():
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not set in the environment variables.")
    if not JINA_API_KEY:
        raise ValueError("JINA_API_KEY is not set in the environment variables.")
    