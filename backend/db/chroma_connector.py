# Optional helper to initialize chroma DB. Kept minimal.
try:
import chromadb
from chromadb.config import Settings
except Exception:
chromadb = None




def init_chroma(persist_directory: str = "./chroma_db"):
if chromadb is None:
raise RuntimeError("chromadb not installed")
client = chromadb.Client(Settings(chroma_db_impl="duckdb+parquet", persist_directory=persist_directory))
coll = client.get_or_create_collection("multilingual_docs")
return coll