from langchain_ollama import ChatOllama
from app.config import LLM_MODEL,OLLAMA_BASE_URL

def main():
    llm = ChatOllama(
        model=LLM_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=0
    )

    response = llm.invoke(
        "Explain employee onboarding in two simple sentences."
    )

    print(response.content)

if __name__ == "__main__":
    main()