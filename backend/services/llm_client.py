import os
import logging
from pathlib import Path
from dotenv import load_dotenv

# force load .env from backend folder
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

LOG = logging.getLogger("llm_client")
LOG.setLevel(logging.INFO)

try:
    from groq import Groq
    GROQ_AVAILABLE = True
except Exception:
    GROQ_AVAILABLE = False
    LOG.warning("groq package not available; using placeholder LLM.")


class LLMClient:
    def __init__(self, model: str = None):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            LOG.warning("GROQ_API_KEY not found in env; LLM will use placeholder responses.")
            self.client = None
            self.model = None
            return

        if not GROQ_AVAILABLE:
            self.client = None
            self.model = None
            return

        self.client = Groq(api_key=self.api_key)
        # set model from passed value or fallback to a conservative known name placeholder
        # Replace with the exact model name you have access to from the Groq console
        self.model = model or "llama-3.1-8b-instant"

    def build_prompt(self, user_query, retrieved_docs, user_lang="en"):
        context = "\n\n".join(
            [f"Source: {d.metadata.get('source','unknown')}\n{d.text}" for d in retrieved_docs]
        )
        prompt = (
            f"You are a multilingual assistant. Answer in {user_lang}.\n"
            f"Use ONLY the provided context.\n\n"
            f"Context:\n{context}\n\n"
            f"Question: {user_query}\n\n"
            "If the answer is not in the context, reply exactly: I don't know."
        )
        return prompt

    def generate(self, prompt: str) -> str:
        # If we don't have a Groq client or model, return a safe placeholder (no exceptions)
        if not self.client or not self.model:
            LOG.info("Using placeholder LLM response.")
            return "[Placeholder answer] I couldn't reach the LLM. Please check GROQ_API_KEY and model access."

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
            )
            return response.choices[0].message.content

        except Exception as e:
            # Log full exception to server console for debugging and return user-friendly text
            LOG.exception("LLM call failed")
            # Detect common model/access problems and return clear message
            msg = str(e)
            if "model_not_found" in msg or "model_decommissioned" in msg or "does not exist" in msg:
                return "[LLM error] The requested model is unavailable or you lack access. Check your model name and key permissions in the Groq console."
            return f"[LLM error] Unexpected error contacting LLM: {e}"
