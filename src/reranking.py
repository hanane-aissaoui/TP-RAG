
from sentence_transformers import CrossEncoder

MODEL_NAME = "cross-encoder/mmarco-mMiniLMv2-L12-H384-v1"

reranker = CrossEncoder(MODEL_NAME)


def rerank_chunks(question, chunks, top_k=3):
    """Rerank retrieved chunks based on relevance."""

    if not chunks:
        return []

    pairs = [
        (question, chunk)
        for chunk in chunks
    ]

    scores = reranker.predict(pairs)

    ranked_chunks = sorted(
        zip(chunks, scores),
        key=lambda item: item[1],
        reverse=True
    )

    return [
        {
            "text": chunk,
            "score": float(score)
        }
        for chunk, score in ranked_chunks[:top_k]
    ]
