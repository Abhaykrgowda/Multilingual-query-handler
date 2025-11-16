import os
import logging
from pathlib import Path
from dotenv import load_dotenv

# Load .env from backend folder
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

LOG = logging.getLogger("llm_client")
LOG.setLevel(logging.INFO)

# Try importing Groq
try:
    from groq import Groq
    GROQ_AVAILABLE = True
except Exception:
    GROQ_AVAILABLE = False
    LOG.warning("groq package not available; using placeholder LLM.")


class LLMClient:
    def __init__(self, model: str = None):
        """Initialize Groq LLM client."""

        self.api_key = os.getenv("GROQ_API_KEY")

        if not self.api_key:
            LOG.warning("GROQ_API_KEY not found. Translation disabled.")
            self.client = None
            self.model = None
            return

        if not GROQ_AVAILABLE:
            LOG.warning("Groq package not installed.")
            self.client = None
            self.model = None
            return

        # Initialize Groq client
        self.client = Groq(api_key=self.api_key)

        # Working Groq models (as of 2025)
        self.model = model or "llama-3.1-8b-instant"


    # ---------------------------------------------------------
    # BUILD PROMPT — Translation ONLY (Any language → English)
    # ---------------------------------------------------------
    def build_prompt(self, user_query: str) -> str:
        """
        Build a clean translation-only prompt.
        Input:  ANY language
        Output: English only
        """

        prompt = f"""
You are a translation assistant.
Your only job is to translate ANY text into **English**.

Translate the following text into English:

\"\"\"{user_query}\"\"\"

Rules:
- DO NOT output any explanation.
- DO NOT add extra words.
- DO NOT prefix with "Translation:".
- Only output clean English text.
"""

        return prompt


    # ---------------------------------------------------------
    # CALL LLM — Safe error handling
    # ---------------------------------------------------------
    def generate(self, prompt: str) -> str:
        """Send prompt to Groq LLM with safe fallback."""

        if not self.client or not self.model:
            LOG.info("Using placeholder translation response.")
            return "[Translation unavailable] Please check GROQ_API_KEY or model access."

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
            )

            # FIX: Correct way to read response
            return response.choices[0].message.content

        except Exception as e:
            LOG.exception("LLM call failed")

            msg = str(e)
            if "model_not_found" in msg or "model_decommissioned" in msg:
                return "[Error] Selected Groq model is not available. Choose a valid model."

            return f"[LLM error] Unexpected error: {e}"
