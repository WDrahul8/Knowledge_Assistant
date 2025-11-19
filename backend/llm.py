import os
from typing import List

# Lazy import
genai = None

def _init_genai():
    global genai
    if genai is None and os.getenv("GOOGLE_API_KEY"):
        import google.generativeai as _genai
        _genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
        genai = _genai

from .retrieval import RetrievedItem


def generate_grounded_answer(query: str, retrieved_items: List[RetrievedItem]) -> str:
    """Generate answer using Gemini with retrieved context and citations."""
    _init_genai()
    
    if not os.getenv("GOOGLE_API_KEY") or not genai:
        return _fallback_answer(query, retrieved_items)
    
    if not retrieved_items:
        return "I don't have enough internal context to answer this question. Please provide more details or contact support."
    
    # Build context from retrieved chunks
    context_parts = []
    for idx, item in enumerate(retrieved_items[:5], 1):
        context_parts.append(
            f"[Source {idx} - {item.doc_id}]\n{item.snippet}\n"
        )
    context = "\n".join(context_parts)
    
    # Create prompt for grounded generation
    prompt = f"""You are an internal knowledge assistant for AIT company. Answer the user's question based ONLY on the provided internal documents.

IMPORTANT RULES:
1. Give SHORT, CRISP answers (2-3 sentences maximum)
2. Use ONLY information from the sources below
3. ALWAYS cite sources using [Source N] format after each fact
4. If the sources don't contain the answer, say "I don't have enough information"
5. Be direct and to the point - no filler text

Internal Documents:
{context}

User Question: {query}

Answer (short and crisp with citations):"""
    
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                temperature=0.2,
                max_output_tokens=500,  # Reduced for faster response
            )
        )
        return response.text.strip()
    except Exception as e:
        print(f"Gemini error: {e}")
        return _fallback_answer(query, retrieved_items)


def _fallback_answer(query: str, items: List[RetrievedItem]) -> str:
    """Fallback answer when Gemini is unavailable."""
    if not items:
        return "I don't have enough internal context to answer. Please provide more details or check with a human."
    bullets = [f"- {it.snippet.strip()}" for it in items[:5]]
    return (
        "Based on internal documents, here are relevant points:\n" + "\n".join(bullets) +
        "\n\nFor authoritative guidance, refer to the cited sources above."
    )
