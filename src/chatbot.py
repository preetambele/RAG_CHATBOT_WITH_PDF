from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from src.config  import GROQ_API_KEY,TOP_K_RESULTS,GROQ_MODEL_NAME


# Custom prompt: forces the model to answer ONLY from the retrieved context
# and to admit when it doesn't know, instead of making things up.
PROMPT_TEMPLATE = """
You are a helpful assistant that answers questions using ONLY the context below,
which was retrieved from the user's uploaded documents.

If the answer is not present in the context, say:
"I could not find this information in the uploaded document."

Context:
{context}

Question:
{question}

Answer clearly and concisely:
"""

def get_llm():
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not found.Please add it to your .env file.")

    llm=ChatGroq(
        model_name=GROQ_MODEL_NAME,
        groq_api_key=GROQ_API_KEY,
        temperature=0,
    )

    return llm

def build_qa_chain(vectorstore):
    llm=get_llm()
    retriever=vectorstore.as_retriever(search_kwargs={"k":TOP_K_RESULTS})

    prompt=PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context","question"]
    )
        
    qa_chain=RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        chain_type_kwargs={'prompt':prompt},
        return_source_documents=True,
    )

    return qa_chain

def ask_question(qa_chain,question:str):

    result=qa_chain.invoke({"query" :question})
    answer=result['result']
    sources=result.get("source_documents",[])
    return answer,sources



