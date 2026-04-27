# Percepta RAG

Este projeto implementa uma CLI para um sistema RAG (Retrieval-Augmented Generation) utilizando LangChain, OpenAI e PostgreSQL com a extensão pgvector.

## Pré-requisitos

- Python 3.10+
- Docker e Docker Compose
- Chave de API da OpenAI (configurada no `.env`)

## Configuração

1. **Clonar o repositório:**
   ```bash
   git clone <url-do-repositorio>
   cd percepta-rag
   ```

2. **Ambiente Virtual:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/macOS
   # ou
   .venv\Scripts\activate     # Windows
   ```

3. **Instalação de Dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Variáveis de Ambiente:**
   Copie o arquivo `.env.example` para `.env` e preencha as variáveis necessárias (especialmente `OPENAI_API_KEY`).
   ```bash
   cp .env.example .env
   ```

5. **Infraestrutura (Banco de Dados):**
   Inicie o banco de dados PostgreSQL com pgvector:
   ```bash
   docker-compose up -d
   ```

## Comandos da CLI

A interface principal do projeto é o script `src/chat.py`.

### 1. Ingestão de Documentos (`ingest`)

Prepara e carrega documentos para o banco de dados vetorial.

```bash
python src/chat.py ingest [caminho_do_arquivo] [opções]
```

- **Argumentos:**
    - `file` (opcional): Caminho do arquivo PDF para ingestão. Se omitido, busca por `document.pdf` na raiz.
- **Opções:**
    - `--chunk-size`: Tamanho de cada pedaço de texto (padrão: 1000).
    - `--chunk-overlap`: Sobreposição entre os pedaços (padrão: 150).

**Exemplo:**
```bash
python src/chat.py ingest catalogo_percepta.pdf --chunk-size 500
```

### 2. Busca Semântica (`search`)

Realiza uma busca semântica no banco de dados a partir de um texto.

```bash
python src/chat.py search "sua query de busca" [opções]
```

- **Argumentos:**
    - `query`: O texto que você deseja buscar.
- **Opções:**
    - `--limit`: Quantidade máxima de resultados retornados (padrão: 3).

**Exemplo:**
```bash
python src/chat.py search "O que é a Percepta?" --limit 5
```

### 3. Chat (`chat`)

Envia uma mensagem para a interface de chat.

```bash
python src/chat.py chat [opções]
```

- **Opções:**
    - `--message`: Mensagem única para envio não interativo.

**Exemplo:**
```bash
python src/chat.py chat --message "Olá, como posso ajudar?"
```

Se o comando for executado sem a opção `--message`, ele exibirá uma mensagem indicando que a CLI está pronta.

---

## Desenvolvimento

- `src/ingest.py`: Lógica de processamento e ingestão de documentos.
- `src/search.py`: Lógica de busca vetorial.
- `src/chat.py`: Ponto de entrada da CLI.
