import numpy as np

# New Chroma API
try:
    from chromadb import PersistentClient
    CHROMA_AVAILABLE = True
except Exception:
    CHROMA_AVAILABLE = False


class Retriever:
    def __init__(self):
        if CHROMA_AVAILABLE:
            # NEW Chroma client (correct)
            client = PersistentClient(path="./chroma_db")

            self.collection = client.get_or_create_collection(
                name="multilingual_docs"
            )
        else:
            # Fallback (in-memory store)
            self._docs = []

    def add(self, doc_id: str, text: str, metadata: dict, embedding: np.ndarray):
        """Add document to vector DB."""
        if CHROMA_AVAILABLE:
            self.collection.add(
                ids=[doc_id],
                documents=[text],
                metadatas=[metadata],
                embeddings=[embedding.tolist()]
            )
        else:
            self._docs.append({
                "id": doc_id,
                "text": text,
                "metadata": metadata,
                "embedding": embedding
            })

    def search(self, query_embedding, top_k=5):
        """Search top-k similar chunks."""
        if CHROMA_AVAILABLE:
            results = self.collection.query(
                query_embeddings=[query_embedding.tolist()],
                n_results=top_k
            )

            docs = []
            for text, meta in zip(
                results.get("documents")[0],
                results.get("metadatas")[0]
            ):
                class D: pass
                d = D()
                d.text = text
                d.metadata = meta
                docs.append(d)

            return docs

        # fallback search (cosine similarity)
        sims = []
        for d in self._docs:
            emb = np.array(d["embedding"])
            sim = float(
                np.dot(emb, query_embedding)
                / (np.linalg.norm(emb) * np.linalg.norm(query_embedding) + 1e-8)
            )
            sims.append((sim, d))

        sims.sort(key=lambda x: x[0], reverse=True)

        result_docs = []
        for sim, d in sims[:top_k]:
            class D: pass
            doc = D()
            doc.text = d["text"]
            doc.metadata = d["metadata"]
            result_docs.append(doc)

        return result_docs
