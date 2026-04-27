import argparse
from pathlib import Path

from ingest import run_ingest
from search import run_search


def add_search_command(subparsers: argparse._SubParsersAction) -> None:
    search_parser = subparsers.add_parser(
        "search",
        help="Executa uma busca semantica a partir de um texto informado.",
    )
    search_parser.add_argument(
        "query",
        help="Texto usado na busca semantica.",
    )
    search_parser.add_argument(
        "--limit",
        type=int,
        default=3,
        help="Quantidade maxima de resultados retornados.",
    )


def add_chat_command(subparsers: argparse._SubParsersAction) -> None:
    chat_parser = subparsers.add_parser(
        "chat",
        help="Envia uma mensagem unica para a CLI de chat.",
    )
    chat_parser.add_argument(
        "--message",
        help="Mensagem unica para envio nao interativo.",
    )


def add_ingest_command(subparsers: argparse._SubParsersAction) -> None:
    ingest_parser = subparsers.add_parser(
        "ingest",
        help="Carrega um arquivo e prepara os chunks para ingestao.",
    )
    ingest_parser.add_argument(
        "file",
        nargs="?",
        help="Caminho do arquivo que sera carregado. Quando omitido, usa document.pdf na raiz do projeto.",
    )
    ingest_parser.add_argument(
        "--chunk-size",
        type=int,
        default=1000,
        help="Tamanho de cada chunk.",
    )
    ingest_parser.add_argument(
        "--chunk-overlap",
        type=int,
        default=150,
        help="Sobreposicao entre chunks.",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CLI inicial para chat e ingestao."
    )
    subparsers = parser.add_subparsers(dest="command")
    add_chat_command(subparsers)
    add_ingest_command(subparsers)
    add_search_command(subparsers)
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    default_document = Path(__file__).resolve().parent.parent / "document.pdf"

    if args.command == "chat" and args.message:
        print(f"Mensagem recebida: {args.message}")
        return

    if args.command == "chat":
        print("CLI de chat inicial pronta. Use --message para enviar uma mensagem.")
        return

    if args.command == "ingest":
        run_ingest(
            file_path=args.file or str(default_document),
            chunk_size=args.chunk_size,
            chunk_overlap=args.chunk_overlap,
        )
        return

    if args.command == "search":
        run_search(
            query=args.query,
            limit=args.limit,
        )
        return

    parser.print_help()


if __name__ == "__main__":
    main()