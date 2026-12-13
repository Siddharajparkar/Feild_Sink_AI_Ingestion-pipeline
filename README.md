# fieldserve-ingestion

A Python command-line tool that loads field-service documents into PostgreSQL (pgvector), where the FieldServe backend
searches them by keywords and by meaning (hybrid search). It is run by hand; it is not a deployed service.

```
load -> parse -> chunk -> tag -> embed -> upsert -> register -> report
```

**Status:** project base and database store built (tasks 540, 165); reading the documents is next. Everything is in [ingestion_plan/](ingestion_plan/README.md); start with
[the ingestion guide](ingestion_plan/01_INGESTION_GUIDE.md).

Owner: M1
