from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.rag.vector_store import create_vector_store, save_vector_store


POLICY_DIRECTORY = Path("data/policies")


def load_policy_documents():
    documents = []

    for file_path in POLICY_DIRECTORY.glob("*.txt"):
        loader = TextLoader(
            str(file_path),
            encoding="utf-8"
        )

        documents.extend(loader.load())

    return documents


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=150,
        chunk_overlap=50
    )

    return splitter.split_documents(documents)


def main():
    documents = load_policy_documents()

    print(f"Loaded documents: {len(documents)}")

    chunks = split_documents(documents)

    print(f"Generated chunks: {len(chunks)}")

    vector_store = create_vector_store(chunks)

    save_vector_store(vector_store)

    print("Document ingestion completed successfully.")


if __name__ == "__main__":
    main()