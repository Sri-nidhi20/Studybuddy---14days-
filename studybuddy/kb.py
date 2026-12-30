from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

import requests 

from studybuddy.vector_store import LocalVectorStore


def split_docs(docs, chunk_size = 1000, chunk_overlap = 200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size,
        chunk_overlap = chunk_overlap 
    )

    texts = [doc["page_content"] for doc in docs]
    metadatas = [doc["metadata"] for doc in docs]

    chunks = splitter.create_documents(
        texts, 
        metadatas = metadatas
    )

    return chunks

class LocalEmbeddings:

    def __init__(self, model="nomic-embed-text"):
        self.model = model

    def _embed(self, texts):
        response = requests.post(
            "http://localhost:11434/api/embed",
            json={
                "model": self.model,
                "input": texts
            },
            timeout=120
        )

        response.raise_for_status()
        return response.json()["embeddings"]

    def embed_documents(self, texts):
        return self._embed(texts)

    def embed_query(self, text):
        return self._embed([text])[0] 
    
def get_embeddings():
    return LocalEmbeddings()

def build_index(docs):

    store = LocalVectorStore()

    if store.is_empty():

        chunks = split_docs(docs)

        embeddings = get_embeddings().embed_documents(
            [doc.page_content for doc in chunks]
        )

        store.add_documents(chunks, embeddings)

        print(f"Indexed {len(chunks)} chunks.")

    else:
        print("Existing index found. Skipping indexing.")

    return store


def get_retriever(store, k=4):

    class Retriever:

        def invoke(self, question):

            results = store.similarity_search(
                question,
                get_embeddings(),
                k=k
            )

            return results

    return Retriever() 

