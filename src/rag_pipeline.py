
from src.retrieval import search_chunks
from src.reranking import rerank_chunks
from src.generation import generate_answer


def answer_question(question, top_k=5, final_k=3):

    # 1. Retrieval
    results = search_chunks(question, top_k=top_k)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    if not documents:
        return {
            "answer": "Aucun passage pertinent trouvé.",
            "sources": []
        }

    # 2. Reranking
    reranked = rerank_chunks(
        question,
        documents,
        top_k=final_k
    )

    # 3. Build context and sources
    context_parts = []
    sources = []

    for item in reranked:
        chunk = item["text"]

        # Retrieve metadata using the original chunk position
        index = next(
            i for i, doc in enumerate(documents)
            if doc == chunk
        )

        metadata = metadatas[index]

        source_info = {
            "source": metadata.get("source"),
            "page": metadata.get("page")
        }

        context_parts.append(
            f"Source: {source_info['source']}, "
            f"Page: {source_info['page']}\n{chunk}"
        )

        if source_info not in sources:
            sources.append(source_info)

    context = "\n\n".join(context_parts)

    # 4. Generation
    answer = generate_answer(question, context)

    return {
        "answer": answer,
        "sources": sources
    }
