import os
from dotenv import load_dotenv
from rag import RAGEngine
from langchain_openai import OpenAIEmbeddings

load_dotenv()

def verify_embeddings():
    print("Initializing RAGEngine...")
    rag = RAGEngine()
    
    print(f"Embedding Class: {type(rag.embeddings).__name__}")
    
    if isinstance(rag.embeddings, OpenAIEmbeddings):
        print(f"OpenAI Model: {rag.embeddings.model}")
        
        expected_model = os.getenv("OPENAI_EMBEDDING_MODEL")
        if rag.embeddings.model == expected_model:
            print("SUCCESS: Model matches OPENAI_EMBEDDING_MODEL env var.")
        else:
            print(f"FAILURE: Model mismatch. Expected {expected_model}, got {rag.embeddings.model}")
    else:
        print("FAILURE: Not using OpenAIEmbeddings.")

if __name__ == "__main__":
    verify_embeddings()
