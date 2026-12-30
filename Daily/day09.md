# day 09 - Text Splitting and Embeddings

## Objective
Learn how documents are split into smaller chunks and how embeddings represent text meaning for semantic similarity.

## 1. Document Chunking

Loaded 23 original documents from the data folder.

Tested three chunk sizes:

| Chunk Size | Number of Chunks |
|------------|------------------|
|    300     |       164        |
|   1000     |        57        |
|   2000     |        31        |

### Observations

- Smaller chunks generated more chunks.
- The 300-character sample split a sentence across chunks.
- Larger Chunks retained more surrounding context.
- Selected 1000 characters with 200 overlap as the initial configuration for StudyBuddy.

## 2. Embeddings

Used the local Ollama model:
nomic-embed-text

Generated embeddings for six sentences:
three about AI agents and three unrelated sentences.

## 3. Cosine Similarity Results

| Sentence Pair | Similarity |
|---------------|------------|
|   1 and 2     |  0.776245  |
|   1 and 3     |  0.873151  |
|   1 and 4     |  0.375650  |
|   1 and 5     |  0.421473  |
|   1 and 6     |  0.431121  |
|   2 and 3     |  0.733861  |
|   2 and 4     |  0.383469  |
|   2 and 5     |  0.388975  |
|   2 and 6     |  0.435162  |
|   3 and 4     |  0.369951  |
|   3 and 5     |  0.477715  |
|   3 and 6     |  0.462063  |
|   4 and 5     |  0.464857  |
|   4 and 6     |  0.353094  |
|   5 and 6     |  0.489477  |

## 4. key Findings

- AI-related sentences showed stronger similarity.
- The highest similarity was 0.873151 between sentences 1 and 3.
- Weather and football sentences has a similarity of 0.489477 despite discussing different subjects.
- Cosine Similarity is useful for comparing semantic relationships but is not a perfect measure of meaning.

## 5. Implementation

Created studybuddy/kb.py with:
- split_docs()
- get_embeddings()

Used RecursiveCharacterTextSplitter for chunking.

Used Ollama's nomic-embed-text model for local embeddings because WIndows Application Control blocked a dependency required by the Hugging Face implementation.

## Conclusion

Day 09 introduced document chunking, overlap, embeddings and cosine similarity. These concepts form the foundation for semantic search and Retrieval-Augmented Generation.