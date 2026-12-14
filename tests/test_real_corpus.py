"""Opt-in check on the real documents. Nothing of them is stored in the repo.

    set CORPUS_DIR=<folder with the PDFs>  and  DATASET_DIR=<folder with csv/>, then run pytest
"""

import csv
import os
from functools import cache
from pathlib import Path

import pytest

from ingest.loaders.metadata import load_documents
from ingest.parsers.pdf import parse

CORPUS, DATASET = os.environ.get("CORPUS_DIR"), os.environ.get("DATASET_DIR")
pytestmark = pytest.mark.skipif(not (CORPUS and DATASET), reason="needs CORPUS_DIR and DATASET_DIR")


@cache
def parsed() -> set[tuple[str, str]]:
    return {(d.doc_id, s.section_ref) for d in load_documents(Path(CORPUS)) for s in parse(d)}


def pairs(name: str) -> set[tuple[str, str]]:
    with open(Path(DATASET) / "csv" / name, encoding="utf-8") as handle:
        return {(row["doc_id"], row["section_ref"]) for row in csv.DictReader(handle)}


def test_every_cited_section_is_found():
    cited = pairs("svc/root_cause_procedures.csv")
    assert len(cited) == 161
    assert sorted(cited - parsed()) == []


def test_every_section_of_the_dataset_list_is_found():
    assert sorted(pairs("kb/document_sections.csv") - parsed()) == []
