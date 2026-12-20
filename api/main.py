
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.agents.graph import run_agentic_workflow


app = FastAPI(
    title="Merchandising Knowledge RAG Advisor",
    description="Agentic AI-powered retail knowledge assistant",
    version="2.0.0"
)


class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    question: str
    answer: str


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Merchandising Knowledge RAG Advisor",
        "architecture": "LangGraph Agentic RAG"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        answer = run_agentic_workflow(request.question)

        return ChatResponse(
            question=request.question,
            answer=answer
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Agentic workflow failed: {str(e)}"
        )
