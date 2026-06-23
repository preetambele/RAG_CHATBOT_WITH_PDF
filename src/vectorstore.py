import os
from langchain_community.vectorstores import FAISS
from src.embeddings import get_embedding_model
from src.config import VECTORSTORE_DIR

def create_vectorstore(chunks):
    embeddings =get_embedding_model()
    vectorstore=FAISS.from_documents(chunks,embeddings)
    vectorstore.save_local(VECTORSTORE_DIR)
    return vectorstore

def load_vectorstore():
    index_file=os.path.join(VECTORSTORE_DIR,"index.faiss")
    
    if not os.path.exists(index_file):
        return None

    embeddings=get_embedding_model()
    vectorstores=FAISS.load_local(
        VECTORSTORE_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )
    return vectorstores

def add_documents_to_vectorstore(chunks):
    existing_store =load_vectorstore()

    if existing_store is None:
        return create_vectorstore(chunks)
    
    existing_store.add_documents(chunks)
    existing_store.save_local(VECTORSTORE_DIR)
    return existing_store

    
