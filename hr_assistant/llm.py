"""connecting to llm model """

from langchain_groq import ChatGroq
from hr_assistant import config

def get_llm():
    """Get a ChatGroq instance for interacting with the LLM model."""
    return ChatGroq(
        api_key=config.GROQ_API_KEY,
        model_name=config.GROQ_MODEL_NAME,
        temperature=config.GROQ_TEMPERATURE
        
    )