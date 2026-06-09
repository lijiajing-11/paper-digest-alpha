"""Tests for paper_digest.cli entry point."""
from unittest.mock import patch

from paper_digest.cli import main


@patch("paper_digest.cli.fetch_papers")
@patch("paper_digest.cli.sort_by_relevance")
def test_main_digest_basic(mock_sort, mock_fetch, capsys):
    """digest command runs without error."""
    mock_fetch.return_value = [
        {"id": "2301.12345", "title": "Test", "authors": ["A"],
         "summary": "Test abstract.", "published": "2023-01-15T00:00:00Z",
         "categories": ["cs.CL"]},
    ]
    mock_sort.side_effect = lambda papers, topic, top_n=None: papers

    rc = main(["digest", "--topic", "LLM", "--top", "5"])
    assert rc == 0
    captured = capsys.readouterr()
    assert "Test" in captured.out or "paper-digest" in captured.out


@patch("paper_digest.cli.fetch_papers")
def test_main_digest_no_results(mock_fetch, capsys):
    """digest with no results prints message."""
    mock_fetch.return_value = []
    rc = main(["digest", "--topic", "zzzxyznonexistent", "--top", "5"])
    assert rc == 0
    captured = capsys.readouterr()
    assert "No papers found" in captured.out


@patch("paper_digest.cli.fetch_papers")
def test_main_digest_no_sort(mock_fetch, capsys):
    """--no-sort flag skips sorting."""
    mock_fetch.return_value = [
        {"id": "2301.12345", "title": "Test", "authors": ["A"],
         "summary": "Test.", "published": "2023-01-15T00:00:00Z",
         "categories": ["cs.CL"]},
    ]
    rc = main(["digest", "--topic", "LLM", "--no-sort"])
    assert rc == 0


def test_main_subscribe_placeholder(capsys):
    """subscribe command shows coming soon message."""
    rc = main(["subscribe"])
    assert rc == 0
    captured = capsys.readouterr()
    assert "coming soon" in captured.out.lower()


def test_main_read_placeholder(capsys):
    """read command shows coming soon message."""
    rc = main(["read", "2301.12345"])
    assert rc == 0
    captured = capsys.readouterr()
    assert "coming soon" in captured.out.lower()
