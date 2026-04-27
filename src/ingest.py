from pathlib import Path
import os 

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector
from dotenv import load_dotenv

load_dotenv()

required_vars=("OPENAI_API_KEY", "PGVECTOR_URL", "PGVECTOR_COLLECTION")

for k in required_vars:
    if not os.getenv(k):
        raise RuntimeError(f"Environment variable {k} is not set")

def load_documents(file_path: Path):
    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        loader = PyPDFLoader(str(file_path))
    else:
        loader = TextLoader(str(file_path), encoding="utf-8")

    return loader.load()


def run_ingest(file_path: str, chunk_size: int = 1000, chunk_overlap: int = 150) -> int:

    path = Path(file_path).expanduser().resolve()

    if not path.exists():
        raise FileNotFoundError(f"Arquivo nao encontrado: {path}")

    docs = load_documents(path)
    splits = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        add_start_index=False,
    ).split_documents(docs)

    print(f"Arquivo carregado: {path}")
    print(f"Documentos carregados: {len(docs)}")
    print(f"Chunks gerados: {len(splits)}")

    enriched = [
        Document(
            page_content=d.page_content,
            metadata={k: v for k, v in d.metadata.items() if v not in ("", None)}
        )
        for d in splits
    ]

    ids = [f"doc{i}" for i in range(len(enriched))]

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-large"  # ou "text-embedding-3-small"
    )

    store = PGVector(
        embeddings=embeddings,
        collection_name=os.getenv("PGVECTOR_COLLECTION"),
        connection=os.getenv("PGVECTOR_URL"),
        use_jsonb=True
    )

    store.add_documents(documents=enriched, ids=ids)
    print(f"Sucesso! {len(enriched)} documentos indexados")
   
    return 0

