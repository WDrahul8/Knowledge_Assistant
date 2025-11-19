from typing import List, Dict, Any, Optional
from dataclasses import dataclass
import numpy as np
import os

# Lazy imports to reduce memory
BM25Okapi = None
genai = None

def _lazy_init():
    global BM25Okapi, genai
    if BM25Okapi is None:
        from rank_bm25 import BM25Okapi as _BM25
        BM25Okapi = _BM25
    if genai is None and os.getenv("GOOGLE_API_KEY"):
        import google.generativeai as _genai
        _genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
        genai = _genai


def _cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    denom = (np.linalg.norm(a) * np.linalg.norm(b))
    if denom == 0:
        return 0.0
    return float(np.dot(a, b) / denom)


def _chunk_text(text: str, max_chars: int = 1200, overlap: int = 150) -> List[str]:
    chunks: List[str] = []
    i = 0
    n = len(text)
    while i < n:
        end = min(i + max_chars, n)
        chunks.append(text[i:end])
        if end >= n:
            break
        i = end - overlap
        if i < 0:
            i = 0
    return chunks


@dataclass
class RetrievedItem:
    doc_id: str
    chunk_id: str
    snippet: str
    score: float
    metadata: Dict[str, Any]


class RetrievalEngine:
    def __init__(self) -> None:
        _lazy_init()  # Initialize imports on first use
        self.model = None
        self.store: List[Dict[str, Any]] = []
        self.bm25: Optional[Any] = None
        self.use_gemini_embeddings = bool(os.getenv("GOOGLE_API_KEY"))

    def add_documents(self, docs: List[Dict[str, Any]]) -> int:
        count = 0
        all_texts = []
        for doc in docs:
            doc_id = doc.get("id")
            text = doc.get("text", "")
            metadata = doc.get("metadata", {})
            acl = doc.get("acl", {})
            if not doc_id or not text:
                continue
            chunks = _chunk_text(text)
            embeddings = self._embed(chunks)
            for idx, ch in enumerate(chunks):
                entry = {
                    "doc_id": doc_id,
                    "chunk_id": f"{doc_id}::chunk_{idx}",
                    "text": ch,
                    "embedding": embeddings[idx],
                    "metadata": metadata,
                    "acl": acl,
                }
                self.store.append(entry)
                all_texts.append(ch)
                count += 1
        # Build BM25 index
        tokenized = [t.lower().split() for t in all_texts]
        self.bm25 = BM25Okapi(tokenized)
        return count

    def search(
        self,
        query: str,
        top_k: int = 5,
        user_id: Optional[str] = None,
        context: Optional[Dict[str, Any]] = None,
    ) -> List[RetrievedItem]:
        # Hybrid retrieval: BM25 + dense embeddings
        q_emb = self._embed([query])[0]
        candidates: List[Dict[str, Any]] = []
        
        # Dense retrieval scores
        for entry in self.store:
            if not self._is_allowed(entry.get("acl", {}), user_id, context):
                continue
            dense_score = _cosine_sim(q_emb, entry["embedding"]) if q_emb is not None else 0.0
            candidates.append({"entry": entry, "dense_score": dense_score, "bm25_score": 0.0})
        
        # BM25 retrieval scores
        if self.bm25 and candidates:
            query_tokens = query.lower().split()
            bm25_scores = self.bm25.get_scores(query_tokens)
            allowed_indices = [i for i, entry in enumerate(self.store) 
                             if self._is_allowed(entry.get("acl", {}), user_id, context)]
            for idx, cand in enumerate(candidates):
                store_idx = self.store.index(cand["entry"])
                if store_idx in allowed_indices:
                    bm25_idx = allowed_indices.index(store_idx)
                    if bm25_idx < len(bm25_scores):
                        cand["bm25_score"] = float(bm25_scores[store_idx])
        
        # Combine scores (0.7 dense + 0.3 BM25)
        for cand in candidates:
            cand["score"] = 0.7 * cand["dense_score"] + 0.3 * (cand["bm25_score"] / 10.0)
        
        candidates.sort(key=lambda x: x["score"], reverse=True)
        results = []
        for item in candidates[:top_k]:
            e = item["entry"]
            results.append(
                RetrievedItem(
                    doc_id=e["doc_id"],
                    chunk_id=e["chunk_id"],
                    snippet=e["text"][:500],
                    score=float(item["score"]),
                    metadata=e.get("metadata", {}),
                )
            )
        return results

    def compute_confidence(self, items: List[RetrievedItem]) -> float:
        if not items:
            return 0.0
        scores = np.array([it.score for it in items], dtype=float)
        return float(scores.mean())

    def _is_allowed(
        self,
        acl: Dict[str, Any],
        user_id: Optional[str],
        context: Optional[Dict[str, Any]],
    ) -> bool:
        if not acl:
            return True
        allowed_users = acl.get("users") or []
        allowed_departments = acl.get("departments") or []
        
        # Allow if "All" is in allowed departments
        if "All" in allowed_departments:
            return True
        
        if allowed_users and user_id and user_id in allowed_users:
            return True
        if allowed_departments and context and context.get("department") in allowed_departments:
            return True
        # Default deny if ACL is present but no match
        if allowed_users or allowed_departments:
            return False
        return True

    def _embed(self, texts: List[str]) -> List[np.ndarray]:
        # Use Gemini embeddings if available
        if self.use_gemini_embeddings and genai:
            try:
                embeddings = []
                # Batch limit to 5 to avoid timeouts
                for text in texts[:5]:
                    result = genai.embed_content(
                        model="models/text-embedding-004",
                        content=text[:1000],  # Truncate long texts
                        task_type="retrieval_document"
                    )
                    embeddings.append(np.array(result["embedding"], dtype=np.float32))
                # Pad if needed
                while len(embeddings) < len(texts):
                    embeddings.append(self._hash_embed(texts[len(embeddings)]))
                return embeddings
            except Exception as e:
                print(f"Gemini error: {e}")
        
        # Fallback: hash-based
        return [self._hash_embed(t) for t in texts]

    def _hash_embed(self, text: str, dim: int = 384) -> np.ndarray:
        rng = np.random.default_rng(abs(hash(text[:500])) % (2**32))
        vec = rng.standard_normal(dim).astype(np.float32)
        vec = vec / (np.linalg.norm(vec) + 1e-9)
        return vec
