from fastapi import APIRouter, Request
from pydantic import BaseModel
from services.llm_client import LLMClient
import logging

router = APIRouter()
LOG = logging.getLogger("api")


# ------------------------------
# Request Body Model
# ------------------------------
class QueryRequest(BaseModel):
    query: str


# ------------------------------
# Initialize LLM Client
# ------------------------------
llm = LLMClient()        # uses default model from llm_client.py


# ------------------------------
# Translation Endpoint (Core API)
# ------------------------------
@router.post("/query")
async def query(payload: QueryRequest):
    user_query = payload.query.strip()

    if not user_query:
        return {
            "answer": "No input provided.",
            "lang": "unknown"
        }

    try:
        # Build translation-only prompt
        prompt = llm.build_prompt(user_query)

        # Call LLM for translation
        translated_text = llm.generate(prompt)

        # Response to Streamlit UI
        return {
            "answer": translated_text,
            "lang": "en"      # output language always English
        }

    except Exception as e:
        LOG.exception("Error in /api/query")
        return {
            "answer": f"[Server Error] {str(e)}",
            "lang": "error"
        }
