from fastapi import APIRouter, UploadFile, File, Form
from pydantic import BaseModel
from services.langdetect import detect_language
from services.embedder import Embedder
from services.retriever import Retriever
from services.llm_client import LLMClient

router = APIRouter()

embedder = Embedder()
retriever = Retriever()
llm = LLMClient()

class QueryRequest(BaseModel):
    query: str
    session_id: str | None = None

@router.post("/query")
async def query(req: QueryRequest):
    lang = detect_language(req.query)
    q_emb = embedder.encode(req.query)
    docs = retriever.search(q_emb, top_k=6)
    prompt = llm.build_prompt(req.query, docs, lang)
    resp = llm.generate(prompt)
    return {
        "answer": resp,
        "sources": [d.metadata for d in docs],
        "lang": lang
    }

@router.post("/upload")
async def upload(file: UploadFile = File(...), source: str = Form("local")):
    content = await file.read()
    from ingestion.chunking import chunk_and_index_bytes
    chunk_and_index_bytes(content, filename=file.filename, source=source)
    return {"status": "ok", "filename": file.filename}
