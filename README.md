# 📄 RAG Chatbot with PDF

A **Retrieval-Augmented Generation (RAG) Chatbot** that allows users to upload PDF documents and ask natural language questions based only on the uploaded content.

Built using **Streamlit**, **LangChain**, **FAISS**, **Google Embeddings**, and **Groq Llama 3.1**, this project creates a local document knowledge base and provides context-aware responses with source references.

---

## 🚀 Features

* Upload one or multiple PDF documents
* Extract and chunk document content
* Generate vector embeddings using Google Generative AI
* Store and retrieve embeddings using FAISS
* Ask questions in natural language
* Ground responses strictly on uploaded documents
* Display source chunks and page references
* Persist vector database locally for reuse

---

## 🏗️ Project Architecture

```plaintext
RAG_CHATBOT_WITH_PDF/
│
├── app.py                         # Streamlit application
│
├── data/                          # Uploaded PDFs
│
├── vectorstore/
│   ├── index.faiss                # FAISS index
│   └── index.pkl                  # Metadata
│
└── src/
    ├── chatbot.py                 # QA chain + Groq integration
    ├── config.py                  # Configurations & API keys
    ├── document_loader.py         # PDF loading and chunking
    ├── embeddings.py              # Embedding model
    ├── vectorstore.py             # FAISS storage operations
    └── __init__.py
```

---

## 🧠 How It Works

### 1. Upload Documents

Users upload one or more PDF files through Streamlit.

↓

### 2. Document Processing

* PDF text extraction
* Text chunking
* Metadata generation

↓

### 3. Embedding Generation

Google embedding model converts chunks into vectors.

↓

### 4. Vector Storage

Vectors are stored locally in FAISS.

↓

### 5. Question Answering

LangChain RetrievalQA retrieves relevant chunks and sends them to Groq LLM.

↓

### 6. Response Generation

The chatbot answers only from retrieved document context.

---

## ⚙️ Tech Stack

| Layer            | Technology           |
| ---------------- | -------------------- |
| UI               | Streamlit            |
| LLM              | Groq                 |
| Model            | Llama 3.1 8B Instant |
| Framework        | LangChain            |
| Embeddings       | Google Generative AI |
| Vector Database  | FAISS                |
| Document Parsing | PyPDF                |
| Language         | Python               |

---

## 📦 Installation

Clone repository:

```bash
git clone <repository-url>
cd RAG_CHATBOT_WITH_PDF
```

Create environment:

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file:

```env
# API Keys
GROQ_API_KEY=your_groq_key
GOOGLE_API_KEY=your_google_key

# Optional
EMBEDDING_MODEL_NAME=models/gemini-embedding-2
GROQ_MODEL_NAME=llama-3.1-8b-instant
```

---

## ▶️ Run Application

Start Streamlit:

```bash
streamlit run app.py
```

Application URL:

```plaintext
http://localhost:8501
```

---

## 💬 Usage

### Build Knowledge Base

1. Open application
2. Upload PDFs
3. Click **Process Documents**
4. Wait until indexing completes

### Ask Questions

Examples:

```plaintext
Summarize this document
```

```plaintext
What are the key findings?
```

```plaintext
Who is the author?
```

```plaintext
Explain page 10
```

---

## 📚 Core Components

### `document_loader.py`

Responsible for:

* Loading PDFs
* Splitting documents
* Creating chunks

Configuration:

```python
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
```

---

### `embeddings.py`

Creates embeddings using:

```plaintext
GoogleGenerativeAIEmbeddings
```

Model:

```plaintext
models/gemini-embedding-2
```

---

### `vectorstore.py`

Handles:

* Create vector index
* Save vectorstore
* Load existing knowledge base
* Append new documents

Storage:

```plaintext
vectorstore/
```

---

### `chatbot.py`

Builds RetrievalQA pipeline:

```plaintext
Question
↓
Retriever
↓
Relevant Chunks
↓
Groq LLM
↓
Answer
```

Prompt strategy:

* Answer only from context
* Avoid hallucinations
* Return fallback when information is unavailable

---

## 📁 Output Example

```plaintext
Question:
What does the document discuss?

Answer:
The uploaded document explains retrieval augmented generation,
including embeddings, vector databases, and context-aware QA.
```

Source references:

```plaintext
Source 1 → file.pdf | page 3
Source 2 → file.pdf | page 7
```

---

## 🔮 Future Improvements

* Conversation memory
* Multi-file comparison
* Hybrid retrieval
* OCR support
* Semantic search
* Citation generation
* Docker deployment
* Cloud vector database support
* Authentication

---

## 🐞 Known Improvements in Current Code

* Move API keys fully into `.env`
* Add `requirements.txt`
* Improve batch indexing performance
* Add exception handling
* Add streaming responses

---

## 👨‍💻 Author

Built as an end-to-end **RAG + LLM document question answering system** using modern AI application patterns.

⭐ If this project helped you, consider starring the repository.
