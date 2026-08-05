''' read the raw documents from the data'''
from langchain_community.document_loaders import TextLoader
from hr_assistant import config


def load_documents(data_path: str = config.DATA_PATH):
    '''Load documents from the specified data path using TextLoader.'''

    loader = TextLoader(data_path)
    return loader.load()
