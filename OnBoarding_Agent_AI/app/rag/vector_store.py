from pathlib import Path

from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

from app.config import EMBEDDING_MODEL, OLLAMA_BASE_URL

INDEX_DIRECTORY = Path("data/faiss_index")

def get_embeddings():
    return OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL
    )

def create_vector_store(chunks):
    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    return vector_store

def save_vector_store(vector_store):
    INDEX_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True
    )

    vector_store.save_local(str(INDEX_DIRECTORY))

    print(f"FAISS index saved to: {INDEX_DIRECTORY}")

def load_vectore_store():
    embeddings = get_embeddings()

    vectore_store = FAISS.load_local(
        str(INDEX_DIRECTORY),
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectore_store