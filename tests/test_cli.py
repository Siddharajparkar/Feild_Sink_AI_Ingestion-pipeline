from pathlib import Path

import pytest

from ingest.cli import main
from ingest.config import Config, SettingsError, load_settings, read_env_file


@pytest.fixture
def corpus(tmp_path: Path) -> Path:
    (tmp_path / "b.pdf").write_bytes(b"%PDF-1.4 made up")
    (tmp_path / "a.pdf").write_bytes(b"%PDF-1.4 made up")
    return tmp_path


def test_default_config():
    assert (Config().chunk_size_tokens, Config().chunk_overlap) == (400, 0.15)


def test_dry_run_lists_files_and_writes_nothing(corpus, capsys):
    before = sorted(corpus.iterdir())
    assert main(["run", "--dry-run", "--corpus", str(corpus)], env={}) == 0
    out = capsys.readouterr().out
    assert "2 PDF files" in out and out.index("a.pdf") < out.index("b.pdf")
    assert sorted(corpus.iterdir()) == before


def test_validate_uses_the_corpus_setting(corpus, capsys):
    assert main(["validate"], env={"CORPUS_DIR": str(corpus)}) == 0
    assert "2 PDF files" in capsys.readouterr().out


@pytest.mark.parametrize(
    "argv, env",
    [
        (["run", "--dry-run"], {}),  # no folder given
        (["run", "--dry-run", "--corpus", "no-such-folder"], {}),
        (["validate"], {"EMBEDDER": "openai"}),
        (["validate"], {"EMBEDDER": "azure"}),  # Azure settings missing
        (["run"], {}),  # loading is not built yet
    ],
)
def test_wrong_input_exits_2(argv, env, capsys):
    assert main(argv, env=env) == 2
    assert capsys.readouterr().err.startswith("error:")


def test_empty_folder_exits_2(tmp_path):
    assert main(["run", "--dry-run", "--corpus", str(tmp_path)], env={}) == 2


def test_env_file_comments_and_quotes(tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text(
        "# a comment\nCORPUS_DIR=      # not set\nEMBEDDER=fake   # fake | azure\nX='a # b'\n"
    )
    assert read_env_file(env_file) == {"CORPUS_DIR": "", "EMBEDDER": "fake", "X": "a # b"}
    assert read_env_file(tmp_path / "missing") == {}


def test_settings_never_show_the_database_password():
    settings = load_settings({"DATABASE_URL_INGEST": "postgresql://ingest:s3cret@localhost/x"})
    assert "s3cret" not in repr(settings)
    with pytest.raises(SettingsError) as err:
        load_settings({"EMBEDDER": "azure", "AZURE_OPENAI_API_KEY": "s3cret"})
    assert "s3cret" not in str(err.value)
