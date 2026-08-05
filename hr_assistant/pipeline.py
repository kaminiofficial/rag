'''Pipeline for orchestrating the HR assistant workflow'''

from hr_assistant.document_loader import load_documents
from hr_assistant.splitter import split_documents   
from hr_assistant.vector_store import create_vector_store, save_vector_store, load_vector_store, vector_store_exists, get_retriever 
from hr_assistant.tools import create_search_tool
from hr_assistant.llm import get_llm    
from hr_assistant.agent import create_agent 
from hr_assistant import config

def build_vector_store():
    '''Build the vector store from the loaded documents.'''
    if vector_store_exists(config.VECTOR_STORE_PATH):
        # Load the existing vector store if it exists
        return load_vector_store(config.VECTOR_STORE_PATH)

    # Load documents from the specified data path
    documents = load_documents(config.DATA_PATH)
    
    # Split the loaded documents into smaller chunks
    chunks = split_documents(documents)
    
    # Create a vector store from the document chunks
    vector_store = create_vector_store(chunks)
    
    # Save the vector store to the specified path
    save_vector_store(vector_store, config.VECTOR_STORE_PATH)
    
    return vector_store


def build_agent():
    '''Build the agent that combines the LLM and search tool.'''
    config.check_api_keys()
    # Build or load the vector store
    vector_store = build_vector_store()
    
    # Get a retriever from the vector store for querying
    retriever = get_retriever(vector_store, config.TOP_K)
    
    # Create a search tool using the retriever
    search_tool = create_search_tool(retriever)
    
    # Get the LLM (Language Model)
    llm = get_llm()
    
    # Create an agent that combines the LLM and search tool
    agent = create_agent(llm, [search_tool])
    
    return agent

def run_agent(agent, query):
    response = agent.invoke({"messages": [{"role": "user", "content": query}]})
    answer = response["messages"][-1].content
    return answer