
from src.rag_pipeline import answer_question

question = "Qu'est-ce que l'encapsulation ?"

result = answer_question(question)

print("\n========== RAG RESULT ==========")

print("\nQuestion :")
print(question)

print("\nRéponse :")
print(result["answer"])

print("\nSources :")
for source in result["sources"]:
    print(f"- Document : {source['source']} | Page : {source['page']}")
