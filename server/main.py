from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from rag import RAGEngine
from typing import List
import glob
import os

app = FastAPI(title="Company Policy Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

rag = RAGEngine()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        response = rag.ask(request.message)
        return ChatResponse(response=response)
    except Exception as e:
        print(f"Server Error during chat: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ingest")
async def ingest_endpoint():
    try:
        # scan docs folder
        docs_dir = os.path.join(os.getcwd(), "docs")
        if not os.path.exists(docs_dir):
            os.makedirs(docs_dir)
        
        file_paths = []
        for ext in ["*.pdf", "*.docx", "*.txt"]:
            file_paths.extend(glob.glob(os.path.join(docs_dir, ext)))
        
        print(f"Found files to ingest: {file_paths}")
        
        result = rag.ingest_documents(file_paths)
        return {"status": "success", "message": result}
    except Exception as e:
        print(f"Server Error during ingest: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
