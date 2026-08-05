'''creating embedding from chunks'''

from langchain_community.embeddings import JinaEmbeddings
from hr_assistant import config


def get_embedding_model():
    '''Create and return the configured embedding model.'''
    return JinaEmbeddings(model_name=config.EMBEDDING_MODEL, api_key=config.JINA_API_KEY)


def create_embeddings(documents):
    '''Create embeddings for the given documents using JinaEmbeddings.'''
    embedding_model = get_embedding_model()
    texts = []
    for document in documents:
        if hasattr(document, "page_content"):
            texts.append(document.page_content)
        else:
            texts.append(str(document))
    return embedding_model.embed_documents(texts)
    