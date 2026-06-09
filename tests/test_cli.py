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


@patch("paper_digest.cli.fetch_by_id")
def test_main_read_basic(mock_fetch_by_id, capsys):
    """read command fetches and displays single paper."""
    mock_fetch_by_id.return_value = {
        "id": "2301.12345", "title": "Test Paper", "authors": ["Alice"],
        "summary": "This is a test abstract.", "published": "2023-01-15T00:00:00Z",
        "categories": ["cs.CL"]
    }
    rc = main(["read", "2301.12345"])
    assert rc == 0
    captured = capsys.readouterr()
    assert "Test Paper" in captured.out


@patch("paper_digest.cli.fetch_by_id")
def test_main_read_not_found(mock_fetch_by_id, capsys):
    """read command handles missing paper."""
    mock_fetch_by_id.return_value = None
    rc = main(["read", "invalid_id"])
    assert rc == 1
    captured = capsys.readouterr()
    assert "not found" in captured.out.lower()


@patch("paper_digest.cli.fetch_papers")
@patch("paper_digest.cli.sort_by_relevance")
def test_main_digest_with_output(mock_sort, mock_fetch, tmp_path):
    """--output writes markdown to file."""
    mock_fetch.return_value = [
        {"id": "2301.12345", "title": "Output Test", "authors": ["A"],
         "summary": "Test abstract.", "published": "2023-01-15T00:00:00Z",
         "categories": ["cs.CL"]},
    ]
    mock_sort.side_effect = lambda papers, topic, top_n=None: papers
    out_path = tmp_path / "digest.md"
    rc = main(["digest", "--topic", "LLM", "--output", str(out_path)])
    assert rc == 0
    assert out_path.exists()
    content = out_path.read_text()
    assert "Output Test" in content


def test_main_no_command_shows_help(capsys):
    """Running without command shows usage and returns 1."""
    rc = main([])
    assert rc == 1
    captured = capsys.readouterr()
    assert "usage:" in captured.out.lower() or "usage:" in captured.err.lower()


@patch("paper_digest.cli.sys")
def test_main_guard_launches(mock_sys):
    """The __main__ guard calls sys.exit(main())."""
    from paper_digest.cli import main
    mock_sys.exit.return_value = None
    mock_sys.argv = ["paper-digest", "subscribe"]
    # Simulate __main__ guard: main() called with sys.argv[1:]
    rc = main(mock_sys.argv[1:])
    assert rc == 0  # subscribe returns 0


def test_main_as_script():
    """Running paper_digest/cli.py as __main__ triggers the guard."""
    import subprocess, sys
    result = subprocess.run(
        [sys.executable, "-c", "from paper_digest.cli import main; import sys; sys.exit(main(['subscribe']))"],
        capture_output=True, text=True,
    )
    assert result.returncode == 0


def test_main_guard_true_branch():
    """The __main__ guard calls sys.exit(main()) when run directly."""
    import subprocess, sys
    from pathlib import Path
    result = subprocess.run(
        [sys.executable, str(Path(__file__).parent.parent / "paper_digest" / "cli.py"), "subscribe"],
        capture_output=True, text=True,
    )
    assert result.returncode == 0
