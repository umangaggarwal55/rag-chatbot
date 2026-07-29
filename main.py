from fastapi import FastAPI
from pydantic import BaseModel
from rag_graph import run_rag_pipeline
app = FastAPI()

class ChatRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    answer: str
    context_chunks: list[str]
    confidence: float


@app.get("/")
def root():
    """Health check endpoint."""
    return {"status": "ok", "message": "RAG chatbot is running"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Answer a question using the 5RAG pipeline."""
    result = run_rag_pipeline(request.question)
    return ChatResponse(**result)