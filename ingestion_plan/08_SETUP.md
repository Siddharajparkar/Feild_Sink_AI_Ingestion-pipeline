# Setup (Windows laptop)

> Commands marked (Phase 1) work after task 540 is built. Today the CLI raises `NotImplementedError`.

1. Install Git and `uv`. Python 3.11 or newer (`uv` can install it).
2. Clone the repo and `cd` into it.
3. Copy `.env.example` to `.env`. Never commit `.env`.
4. (Phase 1) `uv sync --extra dev`
5. (Phase 1) `uv run pytest -q` (tests use a throwaway local PostgreSQL with pgvector; no Azure)
6. (Phase 1) `uv run fieldserve-ingest run --dry-run --corpus <folder>`

## Settings (names only)
| Name | Needed for |
|---|---|
| `CORPUS_DIR` | the folder with the documents (outside this repo) |
| `DATABASE_URL_INGEST` | writing `kb.*` with the `ingest` login |
| `EMBEDDER` | `fake` (default) or `azure` |
| `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_API_VERSION` | real embeddings |
| `AZURE_OPENAI_EMBED_DEPLOYMENT`, `AZURE_OPENAI_EMBED_DIMENSIONS` (1536) | must be the **same model the backend uses** |

The names match the backend's, so one set of values works for both.
