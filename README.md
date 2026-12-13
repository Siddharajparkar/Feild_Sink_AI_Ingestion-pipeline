# fieldserve-ingestion

A Python command-line tool that loads field-service documents into PostgreSQL (pgvector), where the FieldServe backend
searches them by keywords and by meaning (hybrid search). It is run by hand; it is not a deployed service.

```
load -> parse -> chunk -> tag -> embed -> upsert -> register -> report
```

**Status:** planning done; the code is a skeleton. Start with [docs/INGESTION_GUIDE.md](docs/INGESTION_GUIDE.md).

| Document | What it is for |
|---|---|
| [docs/INGESTION_GUIDE.md](docs/INGESTION_GUIDE.md) | The plan: phases, tasks, done-when |
| [docs/SETUP.md](docs/SETUP.md) | Set up a laptop |
| [docs/design-note.md](docs/design-note.md) | How data flows and what is stored (task 523) |
| [docs/duplicate-rule.md](docs/duplicate-rule.md) | Re-runs, changed files, duplicates |
| [docs/adding-a-doc-type.md](docs/adding-a-doc-type.md) | Add a new kind of document |
| [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md) | What we need, from whom, and backend-side work |
| [docs/HARDENING.md](docs/HARDENING.md) | Checks before real data is loaded |
| [docs/HOSTED_INGESTION.md](docs/HOSTED_INGESTION.md) | Load the data into the hosted database |

Owner: M1
