# Company Policy Chatbot

An internal logic-driven chatbot for answering company policy questions using RAG (Retrieval Augmented Generation).

## Project Structure

- **server/**: Python FastAPI backend using LangChain and ChromaDB.
- **client/**: React + Vite frontend.

## Prerequisites
- Python 3.8+
- Node.js 16+
- OpenAI API Key

## Setup

### 1. Backend Setup
Navigate to the `server` directory:
```bash
cd server
```

Create a virtual environment and install dependencies:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

**Configuration**:
1. Rename `.env.example` (if exists) or create `.env`.
2. Add your OpenAI API Key and optional Base URL:
   ```
   OPENAI_API_KEY=sk-proj-...
   OPENAI_BASE_URL=https://api.openai.com/v1  # Optional, if using a proxy
   OPENAI_EMBEDDING_MODEL=text-embedding-3-small # Optional, default: text-embedding-ada-002
   OPENAI_CHAT_MODEL=gpt-4o-mini # Optional, default: gpt-3.5-turbo
   ```
3. Place your policy documents (PDF, DOCX, TXT) in the `server/docs` folder.

**Run the Server**:
```bash
python main.py
```
Server runs at `http://localhost:8000`.

### 2. Frontend Setup
Navigate to the `client` directory:
```bash
cd client
npm install
```

**Run the Frontend**:
```bash
npm run dev
```
Frontend runs at `http://localhost:5173`.

## Usage
1. Open the frontend in your browser.
2. Click "Refresh Policies" in the top right to ingest documents from `server/docs`.
3. Ask questions about company policies!

## Technologies
- **Backend**: Python, FastAPI, LangChain, ChromaDB
- **Frontend**: React, Vite, Vanilla CSS
- **AI**: OpenAI GPT-3.5-turbo, OpenAI Embeddings
