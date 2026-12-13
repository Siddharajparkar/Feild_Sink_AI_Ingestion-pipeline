"""Command line: run, run --doc <id>, run --dry-run, validate.

Exit codes: 0 all good, 1 some documents failed, 2 wrong settings or not possible (nothing written).
"""

import argparse
import sys
from collections.abc import Mapping

import psycopg

from ingest.config import Settings, SettingsError, environment, load_settings
from ingest.loaders.metadata import ManifestError, load_documents
from ingest.models import DocumentEntry
from ingest.providers.pgvector import PgVectorStore

OK, BAD_SETTINGS = 0, 2


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="fieldserve-ingest")
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="load the documents")
    run.add_argument("--doc", help="only this document id")
    run.add_argument("--dry-run", action="store_true", help="write nothing, call nothing paid")
    run.add_argument("--corpus", help="folder with the documents (default: CORPUS_DIR)")

    check = sub.add_parser("validate", help="check the settings; writes nothing")
    check.add_argument("--corpus", help="folder with the documents (default: CORPUS_DIR)")
    return parser


def _documents(settings: Settings, only: str | None = None) -> list[DocumentEntry]:
    if settings.corpus_dir is None:
        raise SettingsError("give --corpus <folder> or set CORPUS_DIR")
    documents = load_documents(settings.corpus_dir)
    if only:
        documents = [d for d in documents if d.doc_id == only]
        if not documents:
            raise SettingsError(f"no document with id {only}")
    return documents


def _check_database(settings: Settings) -> None:
    try:
        store = PgVectorStore(settings.database_url, embedder_is_fake=settings.embedder == "fake")
        problems = store.check()
    except ValueError as exc:  # Fake embedder with a hosted database
        raise SettingsError(str(exc)) from exc
    except psycopg.Error as exc:  # the driver's message is not shown: it can hold the address
        raise SettingsError("cannot connect to the database (DATABASE_URL_INGEST)") from exc
    if problems:
        raise SettingsError("the database does not fit contract C2: " + "; ".join(problems))
    print("database: tables fit contract C2")


def main(argv: list[str] | None = None, env: Mapping[str, str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        settings = load_settings(environment() if env is None else env, args.corpus)
        if args.command == "validate":
            print(f"settings ok; embedder: {settings.embedder}")
            if settings.corpus_dir:
                print(f"corpus: {len(_documents(settings))} documents")
            if settings.database_url:
                _check_database(settings)
            return OK
        if not args.dry_run:
            raise SettingsError("loading is not built yet (tasks 541 to 545); use --dry-run")
        documents = _documents(settings, args.doc)
        print(f"dry run: {len(documents)} documents; embedder {settings.embedder}; nothing written")
        for d in documents:
            print(f"  {d.doc_id:<22} {d.doc_type:<9} {d.acl_role:<11} {d.product_id}")
        print("parsing and chunking are not built yet (tasks 542, 543)")
        return OK
    except (SettingsError, ManifestError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return BAD_SETTINGS


if __name__ == "__main__":
    sys.exit(main())
