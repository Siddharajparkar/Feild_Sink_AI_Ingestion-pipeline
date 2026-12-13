# Implementation notes
How each task was built, in simple words, so it can be understood later. One section per task. Dates and commands are
in the [work log](14_WORK_LOG.md); decisions are in the backend's `team/DECISIONS.md`.

## Task 540: project base (13 Dec 2026)
**What it gives you:** a command, `fieldserve-ingest`, that reads settings and can do a dry run.

| File | What it does |
|---|---|
| `pyproject.toml`, `uv.lock` | packages with exact versions; the `fieldserve-ingest` command |
| `.python-version` | use Python 3.11 (the local test database needs a version below 3.13) |
| `ingest/config.py` | reads `.env` and environment variables into `Settings`; checks them |
| `ingest/cli.py` | the commands `validate` and `run --dry-run`; exit codes |
| `tests/test_cli.py` | good and bad cases |
| `.github/workflows/ci.yml` | on GitHub: install from the lock file, ruff, tests, on Python 3.11 and 3.12 |

**How a dry run works:** `cli.main` -> `load_settings` -> list the PDF files under the corpus folder -> print them.
It opens no database and calls no paid service.

**Choices**
- The `.env` file is read by about 20 lines of our own, so no extra package is needed.
- A real environment variable wins over `.env`.
- The database address holds a password, so `Settings` never prints it, and error messages hold names, not values.
- `run` without `--dry-run` stops with exit code 2 until loading is built: it must not look like it worked.

**Try it**
```
uv sync
uv run pytest -q
uv run fieldserve-ingest run --dry-run --corpus Synthetic_Field_Service_Documents
```
**Not done yet:** parsing and token estimate in the dry run (542, 543); CI has not run on GitHub (nothing is pushed).
