
from studybuddy.loaders import load_all
from studybuddy.kb import build_index, get_embeddings

docs = load_all("data")
store = build_index(docs)
print("TOTAL INDEXED CHUNKS:", store.count())
embedding_model = get_embeddings()

question = "What is an AI agent?"

print("\n===== SIMILARITY SEARCH =====")

similarity_results = store.similarity_search(
    question,
    embedding_model,
    k=4
)

for result in similarity_results:
    print("\nPAGE:", result["metadata"].get("page"))
    print("SCORE:", round(result["score"], 4))
    print("CONTENT:", result["content"][:200])


print("\n===== MMR SEARCH =====")

mmr_results = store.max_marginal_relevance_search(
    question,
    embedding_model,
    k=4,
    fetch_k=20,
    lambda_mult=0.5
)

for result in mmr_results:
    print("\nPAGE:", result["metadata"].get("page"))
    print("SCORE:", round(result["score"], 4))
    print("CONTENT:", result["content"][:200])
