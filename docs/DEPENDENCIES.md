# Dependencies

## Needed from people
| # | What | From | Needed by | If late |
|---|---|---|---|---|
| 1 | The dataset folder `fieldserve_synthetic_data_v3` (the original zip) | M1 / M5 | Phase 0 | Build with made-up samples; the parser cannot be finished |
| 2 | Azure OpenAI embedding deployment name and key (kept only in `.env`) | M1 / M5 | Phase 5 (smoke test in 3) | Stay on the Fake embedder |
| 3 | Hosted PostgreSQL 16: host, `vector` allowed, firewall open for the laptop, admin login for the first setup | M5 (task 101) | Phase 5 | Stay on the local database |
| 4 | Seed data loaded in the same database (catalogue, work orders) | M5 | 546, 601 | Documents load without it; spot questions are weaker |
| 5 | Make this GitHub repo private | M1 | before any push | Do not push |

## Open decisions (M1)
| # | Question | Proposal |
|---|---|---|
| A | What does the dataset's `restricted` mean in the backend's roles? | `engineer`: engineers need it for fixes; customers never see it. (`lead` if engineers must not.) |
| B | Should customers be able to read `public` service manuals, as the dataset says? | Follow the dataset; review before going live |
| C | May the 300 past work orders be loaded as **approved** cases, without the automatic checks? | Yes: they are closed, finished jobs |

## Work needed in the backend repo (part of "end to end")
| ID | Work | Why |
|---|---|---|
| BD-1 | A program `scripts/load_history_cases.py`: read the work order history, deduplicate, insert as resolved cases, publish to `kb` with the backend's own code | Cases live in `app.*`, which the ingest login may not write |
| BD-2 | The `ingest_run` job must stop reporting "done" while it does nothing: fail it with a clear message | Today an upload on the web page looks loaded although nothing was loaded |
| BD-3 | Run `db_init.py` and `alembic upgrade head` on the hosted database (branch with migrations 0001 to 0005) | The tables must exist first |
| BD-4 | Same embedding deployment in the backend's settings | Otherwise search returns wrong results |

## Because the pipeline is not deployed
Files uploaded on the Knowledge page (tasks 727, 728) are **not** processed automatically. To load one, put it in the
corpus folder and run the command. Task 600's "job runs on the app server" is not done; say so at the demo.

## Python packages
`pdfplumber` (approved), `psycopg`, `openai`; for development `pytest`, `ruff`, `pgserver`. Anything else needs approval.
