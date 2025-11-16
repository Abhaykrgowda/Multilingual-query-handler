from services.preprocess import clean_text
from services.embedder import Embedder
from backend.services.retriever import Retriever
import uuid


embedder = Embedder()
retriever = Retriever()




def _basic_chunk(text, chunk_size=1000, overlap=200):
# chunk in characters (simple)
text = clean_text(text)
chunks = []
i = 0
n = len(text)
while i < n:
chunk = text[i:i+chunk_size]
chunks.append(chunk)
i += chunk_size - overlap
return chunks




def chunk_and_index_bytes(b: bytes, filename: str = "uploaded", source: str = "upload"):
text = clean_text(b)
chunks = _basic_chunk(text)
for idx, c in enumerate(chunks):
emb = embedder.encode(c)
doc_id = f"{filename}_{idx}_{uuid.uuid4().hex[:6]}"
metadata = {"source": source, "filename": filename, "chunk_index": idx}
retriever.add(doc_id, c, metadata, emb)
return len(chunks)