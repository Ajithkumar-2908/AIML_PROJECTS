from langchain_ollama import ChatOllama

from app.config import LLM_MODEL, OLLAMA_BASE_URL
from app.rag.retriever import retrieve_documents

llm = ChatOllama(
    model=LLM_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0
)

def answer_policy_questions(query: str) -> dict:

    results = retrieve_documents(query, k=3)

    if not results:
        return {
            "answer": "I couldn't find relevant information in the avaialble policies.",
            "sources": []
        }

    context = "\n\n".join(
        document.page_content
        for document, score in results
    )

    prompt = f"""
You are an employee policy assistant.

Answer the user's question using ONLY the policy context below.
If the context does not contain enough information, say that
you cannot find the answer in the available policy documents.
Do not invent policy details.

Policy context:
{context}

User question:
{query}
"""
    response = llm.invoke(prompt)

    sources = list({
        document.metadata.get("source", "unknown")
        for document, score in results
    })

    return {
        "answer": response.content,
        "sources": sources
    }

if __name__ == "__main__":
    question = "How many annual leave days do employees receive?"
    result = answer_policy_questions(question)

    print("\nAnswer:")
    print(result["answer"])

    print("\nSources:")

    for source in result["sources"]:
        print(source)