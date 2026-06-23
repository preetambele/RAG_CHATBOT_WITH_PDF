from langchain_google_genai import GoogleGenerativeAIEmbeddings
from src.config import EMBEDDING_MODEL_NAME,GROQ_MODEL_NAME,GOOGLE_API_KEY

def get_embedding_model():

    if not GOOGLE_API_KEY:
        raise ValueError ('Google API key not found.Please add it to your .env file.')
    embeddings=GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL_NAME,google_api_key=GOOGLE_API_KEY)

    return embeddings
