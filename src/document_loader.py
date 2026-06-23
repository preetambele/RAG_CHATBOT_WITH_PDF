from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from src.config import CHUNK_OVERLAP,CHUNK_SIZE

def load_pdf(file_path:str):
    """    Load Single Pdf     """

    loader =PyPDFLoader(file_path)
    documents=loader.load()
    return documents

def split_documents(documents):
    splitter=RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    separators=["\n\n","."," ",""]
    )
    chunks=splitter.split_documents(documents)

    return chunks

def load_and_split_pdf(file_path:str):
    documents=load_pdf(file_path)
    chunks=split_documents(documents)
    return chunks
