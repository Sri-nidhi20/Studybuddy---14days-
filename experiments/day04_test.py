from studybuddy.chains import explain_chain, study_chain

print("\n===== Explanation Chain =====")

explanation = explain_chain.invoke({
    "level": "college",
    "topic": "Embeddings"
})

print(explanation)

#testing the complete study workflow on three topics
print("\n===== STUDY CHAIN BATCH TEST =====")

topics = [
    {"level": "college", "topic": "Tokens"},
    {"level": "college", "topic": "Temperature"},
    {"level": "college", "topic": "Context Window"}
]

results = study_chain.batch(
    topics,
    config={"max_concurrency": 1}
)

for topic, result in zip(topics, results):
    print(f"\nTOPIC: {topic['topic']}")
    print(result)
    print("-" * 50)

