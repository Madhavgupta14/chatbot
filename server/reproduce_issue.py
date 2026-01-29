import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

def reproduce():
    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL")
    embedding_model = os.getenv("OPENAI_EMBEDDING_MODEL")
    
    print(f"Testing embeddings with model: {embedding_model}")
    print(f"Base URL: {base_url}")

    try:
        embeddings = OpenAIEmbeddings(
            model=embedding_model,
            openai_api_key=api_key,
            openai_api_base=base_url,
            check_embedding_ctx_length=False
        )
        
        text = "This is a test sentence."
        print(f"Attempting to embed: '{text}'")
        
        vector = embeddings.embed_query(text)
        print("Success! Vector length:", len(vector))
        
    except Exception as e:
        print("\nCaught expected error:")
        print(e)

if __name__ == "__main__":
    reproduce()
