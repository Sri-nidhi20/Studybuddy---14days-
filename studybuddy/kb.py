from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

import requests 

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

    def __init__(self, model = "nomic-embed-text"):
        self.model = model

    def embed_documents(self, texts):
        response = requests.post(
            "http://localhost:11434/api/embed",
            json = {
                "model": self.model,
                "input": texts
            },
            timeout = 120
        )

        response.raise_for_status()

        return response.json()["embeddings"]
    
def get_embeddings():
    return LocalEmbeddings()

