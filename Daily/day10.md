
# Day 10 - Vector Stores and Retrieval

## Objective
Understand vector storage, persistent indexing, semantic similarity search and Maximal Marginal Relevance (MMR).

## Implementation

Due to a Windows Application Control restriction blocking the ChromaDB dependency (rpds), I implemented a local SQLite-backed vector store as a learning alternative.

- SQLite stores document chunks, metadata and embedding vectors.
- Ollama `nomic-embed-text` generates embeddings locally.
- NumPy calculates cosine similarity.
- The index is persisted in `chroma_db/studybuddy.db`.

Note: This is a custom SQLite-backed implementation, not ChromaDB.

## Indexing Results

- Total source chunks indexed: 57
- Chunk size: 1000
- Chunk overlap: 200
- Persistence: Verified
- Repeated indexing: Skipped when an existing index was found.
- Final document count after repeated execution: 57

## Similarity Search vs MMR

Test question: What is an AI agent?

### Similarity Search

Retrieved four chunks with query similarity scores:

- Page 0: 0.8894
- Page 0: 0.8200
- Personal notes: 0.7959
- Page 21: 0.7907

### MMR Search

Retrieved four chunks:

- Page 0: 0.8894
- Page 9: 0.6974
- Personal notes: 0.7959
- Page 3: 0.7791

### Observations

- Similarity search prioritised the chunks with the highest query similarity.
- MMR selected more varied content, including goal-based agents and different types of agents.
- MMR helped reduce repetitive retrieval.
- MMR balances relevance and diversity.

The scores displayed are query-similarity scores, not the final MMR selection scores.

## Five-Question Retrieval Evaluation

### Initial Evaluation
Correctly retrieved: 3/5

Two queries exposed gaps in the original knowledge base:
- LLM training
- Applications of AI

### Knowledge Base Improvement
Added:
- llm_training_notes.txt
- ai_application.txt

Rebuilt the vector index.

### Final Evaluation

Correctly retrieved: 5/5

All five questions retrieved relevant source content.

### Observations
- Semantic search depends on the quality and coverage of source documents.
- Adding relevant documents improved retrieval.
- Similarity scores help rank chunks but do not independently prove correctness.
- Retrieval relevance must be checked against the actual content.


## Conclusion

I implemented persistent vector storage, semantic search and MMR retrieval.

I learned how embeddings represent text numerically, how cosine similarity helps retrieve relevant chunks, and how MMR can improve diversity in retrieved context.

ChromaDB remains a future implementation task because of the local Windows dependency restriction.
