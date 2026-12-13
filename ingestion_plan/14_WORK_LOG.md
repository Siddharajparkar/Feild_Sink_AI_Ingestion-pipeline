# Work log
Every step is written here as it happens, newest at the bottom. A new session continues from this file.

## Entry format
`### <date> | task <id> | <short title>` then: Did, Files, Checks, Problems, Commit, Next.

## Entries
### 13 Dec 2026 | planning | Plan folder and master prompt
- Did: plan documents, diagrams and specification; removed files of the old Azure AI Search plan (backup in
  `C:\Users\siddh\FieldSink_old_docs_backup\`, outside the repos).
- Files: `ingestion_plan/`, `README.md`, `CLAUDE.md`.
- Checks: links between the documents resolve; diagrams not rendered; no code written yet.
- Problems: dataset folder not found on this laptop; four open decisions (see `09_DEPENDENCIES.md`).
- Next: answer the open questions, then task 540.

### 13 Dec 2026 | orientation | Read plan and code, got the dataset and M1's answers
- Did: read the plan, both repos and the dataset folders; recorded M1's answers and the approved packages. No code.
- Files: `ingestion_plan/09_DEPENDENCIES.md`, this log; backend `team/DECISIONS.md` (D-088).
- Data (inside this repo's folder, not committed, excluded in `.git/info/exclude`):
  `Synthetic_Field_Service_Documents/` (24 PDFs and `knowledge_base_metadata.json`),
  `fieldserve_synthetic_data_final/` (README, `integrity_check.py`, users, settings, 10 photos).
- Found: cited bulletins use section_ref `full`; the 8 models are 4 product families, not only X-ray scanners;
  `pyproject.toml` and CI allow only Python 3.12; the dataset folder lacks `generator/`, `json/`, `csv/svc`,
  `csv/kb`, `eval/` and `schema/` that its README lists.
- Checks: no tests run (no code changed).
- Next: M1's "go", then 540 and 165.
