import os
from dotenv import load_dotenv

load_dotenv()

#----------API KEYS----------------#
GROQ_API_KEY=paste_api_key_here
GOOGLE_API_KEY=paste_api_key_here

#----------Model----------------#
EMBEDDING_MODEL_NAME="models/gemini-embedding-2"
GROQ_MODEL_NAME="llama-3.1-8b-instant"

#----------Paths----------------#
DATA_DIR="data"
VECTORSTORE_DIR="vectorstore"

# ---- Chunking settings ----
CHUNK_SIZE=1000
CHUNK_OVERLAP=150

# ---- Chunking settings ----
TOP_K_RESULTS = 4


