import os

from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_postgres import PGVector
from langchain_core.prompts import ChatPromptTemplate
import yaml

load_dotenv()
for k in("OPENAI_API_KEY", "PGVECTOR_URL", "PGVECTOR_COLLECTION"):
    if not os.getenv(k):
        raise RuntimeError(f"Environment variable {k} is not set")
    
def load_prompt(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data["template"]

def run_search(query: str, limit: int = 10) -> int:
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-large"  # ou "text-embedding-3-small"
    )

    store = PGVector(
        embeddings=embeddings,
        collection_name=os.getenv("PGVECTOR_COLLECTION"),
        connection=os.getenv("PGVECTOR_URL"),
        use_jsonb=True
    )

    results = store.similarity_search_with_score(query, k=limit)

    for i, (doc, score) in enumerate(results, start=1):
        print("=" * 50)
        print(f"Resultado {i} (score: {score:.2f}):")
        print("=" * 50)

        print("\nTexto:\n")
        print(doc.page_content.strip())

        print("\nMetadados:\n")
        for key, value in doc.metadata.items():
            print(f"{key}: {value}")

    context = "\n\n---\n\n".join([
        doc.page_content for doc, _ in results
    ])

    prompt_template = load_prompt("prompts/recommendation_assistant.yaml")
    prompt = ChatPromptTemplate.from_template(prompt_template)

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "user_query": query
    })

    print("\n" + "=" * 50)
    print("RESPOSTA FINAL:")
    print("=" * 50)
    print(response.content)
    print("=" * 50 + "\n")


    return 0
