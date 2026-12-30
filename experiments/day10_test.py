from studybuddy.loaders import load_all
from studybuddy.kb import build_index, get_retriever, get_embeddings

docs = load_all("data")

store = build_index(docs)

questions = [
    "How are large language models trained?",
    "What is an AI agent?",
    "What are the different types of AI agents?",
    "How do AI agents interact with their environment?",
    "What are the applications of artificial intelligence?"
]

for question in questions:

    print("\nQUESTION:", question)

    results = store.similarity_search(
        question,
        embedding_model=get_embeddings(),
        k=2
    ) 

    for result in results:

        print("SOURCE:", result["metadata"].get("source"))
        print("PAGE:", result["metadata"].get("page"))
        print("SCORE:", round(result["score"], 4))
        print("CONTENT:", result["content"][:150])

question = "What is an AI agent?"

for k in [2, 6]:

    print(f"\n===== K={k} =====")

    results = store.similarity_search(
        question,
        embedding_model=get_embeddings(),
        k=k
    )

    for result in results:
        print(
            "PAGE:", result["metadata"].get("page"),
            "SCORE:", round(result["score"], 4),
            "CONTENT:", result["content"][:120]
        )