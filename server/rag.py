import os
from dotenv import load_dotenv

load_dotenv()

from typing import List
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

class RAGEngine:
    def __init__(self, persist_directory: str = "chroma_db"):
        self.persist_directory = persist_directory
        
        api_key = os.getenv("OPENAI_API_KEY")
        base_url = os.getenv("OPENAI_BASE_URL")
        chat_model = os.getenv("OPENAI_CHAT_MODEL", "gpt-3.5-turbo")
        
        embedding_model = os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
        self.embeddings = OpenAIEmbeddings(
            model=embedding_model,
            openai_api_key=api_key,
            openai_api_base=base_url,
            check_embedding_ctx_length=False
        )
        
        self.vector_store = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embeddings
        )
        self.retriever = self.vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 10}
        )
        self.llm = ChatOpenAI(
            model=chat_model, 
            temperature=0,
            openai_api_key=api_key,
            openai_api_base=base_url
        )
        
        # Hybrid system prompt
        self.prompt = ChatPromptTemplate.from_template("""
        You are an internal Company Policy Chatbot.
        
        Instructions:
        1. GREETINGS: If the user says "hello", "hi", "thanks", or similar social pleasantries, reply politely and professionally. You do NOT need context for this.
        2. POLICY QUESTIONS: For any question about company rules, policies, or procedures, answer STRICTLY using ONLY the context provided below.
        3. NO OUTSIDE KNOWLEDGE: Do not use external knowledge for policy questions.
        4. MISSING INFO: If a policy question cannot be answered from the context, state: "This information is not available in company policy."
        
        Context:
        {context}
        
        Question:
        {question}
        
        Answer:
        """)

        self.chain = (
            {"context": self.retriever, "question": RunnablePassthrough()}
            | self.prompt
            | self.llm
            | StrOutputParser()
        )

    def ingest_documents(self, file_paths: List[str]):
        documents = []
        for path in file_paths:
            if path.endswith(".pdf"):
                loader = PyPDFLoader(path)
            elif path.endswith(".docx"):
                loader = Docx2txtLoader(path)
            elif path.endswith(".txt"):
                loader = TextLoader(path)
            else:
                continue
            documents.extend(loader.load())
        
        if not documents:
            return "No valid documents found to ingest."

        # Reduced chunk size for better granularity
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100,
            separators=["\n\n", "\n", " ", ""]
        )
        splits = text_splitter.split_documents(documents)
        
        self.vector_store.add_documents(documents=splits)
        return f"Successfully ingested {len(splits)} chunks from {len(file_paths)} files."

    def ask(self, query: str) -> str:
        # Debug: Print retrieved docs to console
        docs = self.retriever.invoke(query)
        print(f"\n--- Retrieved {len(docs)} Chunks for query: '{query}' ---")
        for i, doc in enumerate(docs):
            print(f"[{i}] {doc.page_content[:150]}...")
        print("---------------------------------------------------\n")
        
        return self.chain.invoke(query)
