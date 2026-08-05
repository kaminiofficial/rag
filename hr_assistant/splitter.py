'''chunks the data into smaller pieces for processing'''

from langchain_text_splitters import RecursiveCharacterTextSplitter
from hr_assistant import config

def split_documents(documents):
    '''Split the loaded documents into smaller chunks for processing.'''

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP
    )
    return text_splitter.split_documents(documents)