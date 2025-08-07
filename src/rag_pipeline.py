from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA


class RAGPipeline:
    
    def __init__(self):
        # Initialize LLM and embedding model
        self.llm = ChatGroq(
            model_name="llama3-8b-8192",  # or "mixtral-8x7b-32768"
            #groq_api_key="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"
        )

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.vectorstore = None
        self.qa_chain = None

    def get_chunks(self, documents, chunk_size=500, chunk_overlap=100):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )
        return splitter.split_documents(documents)

    def create_vector_store(self, chunks):
        self.vectorstore = FAISS.from_documents(chunks, self.embeddings)
        return self.vectorstore

    def build_qa_chain(self):
        if not self.vectorstore:
            raise ValueError("Vector store not created yet.")
        retriever = self.vectorstore.as_retriever()
        self.qa_chain = RetrievalQA.from_chain_type(llm=self.llm, retriever=retriever)
        return self.qa_chain

    def get_answer(self, query):
        if not self.qa_chain:
            raise ValueError("QA chain is not built yet.")
        return self.qa_chain.run(query)
