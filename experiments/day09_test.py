from itertools import combinations
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

docs = load_all("data")

print("Total original documents: ", len(docs))

for size in [300, 1000, 2000]:
    overlap = min(200, size // 5)

    chunks = split_docs(
        docs, 
        chunk_size = size,
        chunk_overlap = overlap
    )

    print(f"\n Chunk Size: {size}")
    print("Total Chunks: ", len(chunks))

    if chunks:
        print("First Chunk: ", chunks[0].page_content[:200])
        print("Last 100 characters: ", chunks[0].page_content[-100:])
        print("Next Chunk Starts: ", chunks[1].page_content[:100]
              if len(chunks) > 1 else "No next chunk")


sentences = [
    "AI agents can make decisions and perform tasks.",
    "Autonomous agents use tools to achieve goals.",
    "An AI agent can observe its environment and take action.",
    "I enjoy cooking delicious vegetable biryani.",
    "The weather is sunny and warm today.",
    "Football players practice before a match."
]

embeddings = get_embeddings().embed_documents(sentences)

import numpy as np

def cosine_similarity(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

print("\n -------- COSINE SIMILARITY -------- ")

for i,j in combinations(range(len(sentences)), 2):
    score = cosine_similarity(embeddings[i], embeddings[j])

    print(f"\n Sentence {i + 1}: {sentences[i]}")
    print(f"Sentence {j + 1}: {sentences[j]}")
    print(f"Similarity: {score: 4f}")

    