import sqlite3
import json
import numpy as np

class LocalVectorStore:

    def __init__(self, db_path = "chroma_db/studybuddy.db"):
        self.db_path = db_path

        import os
        os.makedirs(os.path.dirname(db_path), exist_ok = True)

        self.connection = sqlite3.connect(db_path)

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT,
                metadata TEXT,
                embedding TEXT
            )
        """)

        self.connection.commit()

    def add_documents(self, documents, embeddings):

        for doc, embedding in zip(documents, embeddings):

            self.connection.execute(
                """
                INSERT INTO documents
                (content, metadata, embedding)
                VALUES (?, ?, ?)
                """,
                (
                    doc.page_content,
                    json.dumps(doc.metadata),
                    json.dumps(embedding)
                )
            )

        self.connection.commit()

    def is_empty(self):
        result = self.connection.execute(
            "SELECT COUNT(*) FROM documents"
        ).fetchone()

        return result[0] == 0

    def similarity_search (self, query, embedding_model, k = 4):

        query_embedding = np.array(
            embedding_model.embed_query(query)
        )

        rows = self.connection.execute(
            "SELECT content, metadata, embedding FROM documents"
        ).fetchall()

        results = []

        for content, metadata, stored_embedding in rows:

            vector = np.array(json.loads(stored_embedding))

            score = np.dot(query_embedding, vector) / (
                np.linalg.norm(query_embedding) *
                np.linalg.norm(vector)
            )

            results.append({
                "content": content,
                "metadata": json.loads(metadata),
                "score": float(score)
            })

        results.sort(
            key = lambda item: item["score"],
            reverse = True
        )

        return results[:k]

    
    def max_marginal_relevance_search(
        self,
        query,
        embedding_model,
        k=4,
        fetch_k=20,
        lambda_mult=0.5
    ):
        query_embedding = np.array(
            embedding_model.embed_query(query)
        )

        rows = self.connection.execute(
            "SELECT content, metadata, embedding FROM documents"
        ).fetchall()

        candidates = []

        for content, metadata, stored_embedding in rows:
            vector = np.array(json.loads(stored_embedding))

            score = np.dot(query_embedding, vector) / (
                np.linalg.norm(query_embedding) * np.linalg.norm(vector)
            )

            candidates.append({
                "content": content,
                "metadata": json.loads(metadata),
                "embedding": vector,
                "score": float(score)
            })

        # Keep the most relevant candidates first
        candidates.sort(
            key=lambda item: item["score"],
            reverse=True
        )
        candidates = candidates[:fetch_k]

        selected = []

        # First, select the most relevant chunk
        if candidates:
            selected.append(candidates.pop(0))

        # Select remaining chunks while balancing relevance and diversity
        while candidates and len(selected) < k:
            best_candidate = None
            best_mmr_score = float("-inf")

            for candidate in candidates:
                similarities = []

                for chosen in selected:
                    similarity = np.dot(
                        candidate["embedding"],
                        chosen["embedding"]
                    ) / (
                        np.linalg.norm(candidate["embedding"])
                        * np.linalg.norm(chosen["embedding"])
                    )

                    similarities.append(similarity)

                max_similarity = max(similarities)

                mmr_score = (
                    lambda_mult * candidate["score"]
                    - (1 - lambda_mult) * max_similarity
                )

                if mmr_score > best_mmr_score:
                    best_mmr_score = mmr_score
                    best_candidate = candidate

            selected.append(best_candidate)
            candidates.remove(best_candidate)

        # Return results without exposing internal embedding vectors
        return [
            {
                "content": item["content"],
                "metadata": item["metadata"],
                "score": item["score"]
            }
            for item in selected
        ]

    def count(self):
        result = self.connection.execute(
            "SELECT COUNT(*) FROM documents"
        ).fetchone()
        return result[0] 