import os
import streamlit as st
from src.config import DATA_DIR
from src.document_loader import load_and_split_pdf
from src.vectorstore import add_documents_to_vectorstore,load_vectorstore
from src.chatbot import build_qa_chain,ask_question

# ---------- Page setup ----------
st.set_page_config(page_title="RAG Chatbot", page_icon="📄", layout="wide")
st.title("📄 RAG-Powered Chatbot")
st.caption("Ask questions about your own PDF documents — powered by LangChain, FAISS, HuggingFace & GROQ")

os.makedirs(DATA_DIR,exist_ok=True)


# ---------- Session state ----------
if "qa_chain" not in st.session_state:
    st.session_state.qa_chain =None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------- Sidebar: Upload PDFs ----------
with st.sidebar:
    st.header("📂 Upload Documents")
    uploaded_files=st.file_uploader("Upload one or more PDF files",type=["pdf"],
                                        accept_multiple_files=True)

    if st.button("Process Documents", use_container_width=True):
        if uploaded_files is None:
            st.warning("Please upload at least one PDF first.")     
        else:
            with st.spinner("Reading PDFs and building knowledge base..."):
                all_chunks=[]
                for uploaded_file in uploaded_files:
                    file_path=os.path.join(DATA_DIR,uploaded_file.name)
                    with open (file_path,"wb") as f:
                        f.write(uploaded_file.getbuffer())
                    chunk_load=load_and_split_pdf(file_path)
                    all_chunks.extend(chunk_load)
               
                    vectorstore=add_documents_to_vectorstore(all_chunks)
                    st.session_state.qa_chain=build_qa_chain(vectorstore)
            st.success(f"Processed {len(uploaded_files)} files.You can ask question now.")  

    st.markdown("----")        
    if st.button("Load Existing Knowledge Base", use_container_width=True) :
        vectorstore=load_vectorstore()
        if vectorstore is None:
            st.warning("No saved knowledge base found. Please upload and process PDFs first.")
        else:
            st.session_state.qa_chain=build_qa_chain(vectorstore)
            st.success("Existing knowledge base loaded!")

# ---------- Main: Chat interface ----------

if st.session_state.qa_chain is None:
    st.info("Upload and process a PDF from the sidebar to get started.")
else:
# Display chat history
    for role,message in st.session_state.chat_history:
      with st.chat_message(role):
         st.write(message)

    user_question=st.chat_input("Ask a question about your document...")

    if user_question:
        st.session_state.chat_history.append(("user",user_question))
        with st.chat_message("user"):
            st.write(user_question)
        
        with st.chat_message("assistant"):
            with st.spinner("Thinking ..."):
                answer,sources=ask_question(st.session_state.qa_chain,user_question)
                st.write(answer)

                if sources:
                    with st.expander("📑 Source chunks used"):
                        for i,doc in enumerate(sources,start=1):
                            page=doc.metadata.get("page","N/A")
                            source_file=doc.metadata.get("source","N/A")
                            st.markdown(f"**Source{i}** -file: `{source_file}`,page: `{page}`")
                            st.write(doc.page_content[:400] + "...")

        st.session_state.chat_history.append(("assistant",answer))                    
    







