'create a vector store for the embeddings'
import os
from langchain_community.vectorstores import FAISS
from hr_assistant import config
from hr_assistant.embeddings import get_embedding_model


def create_vector_store(chunks):
    '''Create a vector store for the given document chunks using FAISS.'''
    embedding_model = get_embedding_model()
    return FAISS.from_documents(chunks, embedding_model)


# save the vector store
def save_vector_store(vector_store, path: str = config.VECTOR_STORE_PATH):
    '''Save the vector store to the specified path.'''
    vector_store.save_local(path)


def load_vector_store(path: str = config.VECTOR_STORE_PATH):
    '''Load the vector store from the specified path.'''
    embedding_model = get_embedding_model()
    return FAISS.load_local(path, embeddings=embedding_model, allow_dangerous_deserialization=True)

def vector_store_exists(path: str = config.VECTOR_STORE_PATH):
    '''Check if the vector store exists at the specified path.'''

    return os.path.exists(os.path.join(path, "index.faiss")) and os.path.exists(os.path.join(path, "index.pkl"))

def get_retriever(vector_store, top_k: int = config.TOP_K):
    '''Get a retriever from the vector store for querying.'''

    return vector_store.as_retriever(search_kwargs={"k": top_k})
