from app.rag.vector_store import load_vectore_store

vector_store = load_vectore_store()

def retrieve_documents(query: str, k: int = 3):
    """
    Retrieve the top-k policy chunks relevant to the query.
    """

    results = vector_store.similarity_search_with_score(
        query=query,
        k=k
    )

    return results

def main():
    query = "How many annual leave days do employees receive?"

    results = retrieve_documents(query)

    print(f"\nQuestion: {query}")
    print(f"Recieved chunks: {len(results)}")

    for index, (document,score) in enumerate(results, start=1):
        print(f"\n--- Result {index} ---")
        print(f"Content: {document.page_content}")
        print(f"Source: {document.metadata.get('source')}")
        print(f"Distance score: {score:.4f}")

if __name__ == "__main__":
    main() 