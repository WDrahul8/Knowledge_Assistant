from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

from .retrieval import RetrievalEngine, RetrievedItem
from .llm import generate_grounded_answer

app = FastAPI(title="AIT Knowledge Assistant")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Lazy-init retrieval engine to avoid import-time crashes
engine = None

def get_engine():
    global engine
    if engine is None:
        engine = RetrievalEngine()
    return engine

# Schemas
class UserContext(BaseModel):
    department: Optional[str] = None
    groups: Optional[List[str]] = None

class ChatRequest(BaseModel):
    user_id: str
    message: str
    top_k: int = Field(default=5, ge=1, le=20)
    context: Optional[UserContext] = None

class Citation(BaseModel):
    doc_id: str
    chunk_id: str
    score: float
    snippet: str
    metadata: Dict[str, Any]

class ChatResponse(BaseModel):
    answer: str
    citations: List[Citation]
    confidence: float
    tool_calls: List[Dict[str, Any]]

class DocumentInput(BaseModel):
    id: str
    text: str
    metadata: Dict[str, Any] = {}
    acl: Dict[str, Any] = {}

class IngestRequest(BaseModel):
    documents: List[DocumentInput]

class IngestResponse(BaseModel):
    status: str
    indexed_count: int

class SearchRequest(BaseModel):
    q: str
    top_k: int = Field(default=5, ge=1, le=50)
    user_id: Optional[str] = None
    context: Optional[UserContext] = None

class SearchResult(BaseModel):
    doc_id: str
    chunk_id: str
    score: float
    snippet: str
    metadata: Dict[str, Any]

class ToolsTicketRequest(BaseModel):
    user_id: str
    action: str
    payload: Dict[str, Any]

class ToolsTicketResponse(BaseModel):
    status: str
    ticket_id: Optional[str] = None
    message: Optional[str] = None


@app.get("/")
def root():
    """Redirect root to API documentation"""
    return RedirectResponse(url="/docs")


@app.post("/ingest", response_model=IngestResponse)
def ingest(req: IngestRequest):
    try:
        docs = [
            {
                "id": d.id,
                "text": d.text,
                "metadata": d.metadata,
                "acl": d.acl,
            }
            for d in req.documents
        ]
        count = get_engine().add_documents(docs)
        return IngestResponse(status="ok", indexed_count=count)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        items: List[RetrievedItem] = get_engine().search(
            query=req.message,
            top_k=req.top_k,
            user_id=req.user_id,
            context=req.context.model_dump() if req.context else None,
        )
        confidence = get_engine().compute_confidence(items)

        citations = [
            Citation(
                doc_id=it.doc_id,
                chunk_id=it.chunk_id,
                score=float(it.score),
                snippet=it.snippet,
                metadata=it.metadata,
            )
            for it in items
        ]

        # Generate answer using Gemini LLM
        answer = generate_grounded_answer(req.message, items)
        
        return ChatResponse(
            answer=answer,
            citations=citations,
            confidence=float(confidence),
            tool_calls=[],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/docs/search", response_model=List[SearchResult])
def docs_search(q: str, top_k: int = 5, user_id: Optional[str] = None):
    try:
        items: List[RetrievedItem] = get_engine().search(
            query=q,
            top_k=top_k,
            user_id=user_id,
            context=None,
        )
        return [
            SearchResult(
                doc_id=it.doc_id,
                chunk_id=it.chunk_id,
                score=float(it.score),
                snippet=it.snippet,
                metadata=it.metadata,
            )
            for it in items
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/tools/ticket", response_model=ToolsTicketResponse)
def tools_ticket(req: ToolsTicketRequest):
    try:
        if req.action not in {"create", "update"}:
            return ToolsTicketResponse(status="error", message="unsupported action")
        # Placeholder: integrate with ServiceNow/Jira here
        fake_id = "TCK-" + str(abs(hash(f"{req.user_id}-{req.payload}")) % 100000)
        return ToolsTicketResponse(status="ok", ticket_id=fake_id, message="queued")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
