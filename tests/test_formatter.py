"""Tests for paper_digest.formatter."""
from paper_digest.formatter import (
    _format_authors,
    _format_date,
    export_markdown,
    print_digest,
)


def test_format_authors_single():
    assert _format_authors(["Alice"]) == "Alice"


def test_format_authors_two():
    assert _format_authors(["Alice", "Bob"]) == "Alice, Bob"


def test_format_authors_three():
    assert _format_authors(["Alice", "Bob", "Carol"]) == "Alice, Bob, Carol"


def test_format_authors_many():
    result = _format_authors(["Alice", "Bob", "Carol", "Dave", "Eve"])
    assert "et al." in result
    assert "Alice" in result


def test_format_authors_empty():
    assert _format_authors([]) == "Unknown"


def test_format_authors_md_empty():
    """_format_authors_md returns Unknown for empty list."""
    from paper_digest.formatter import _format_authors_md
    assert _format_authors_md([]) == "Unknown"


def test_format_authors_md_many():
    """_format_authors_md shows et al. for 4+ authors."""
    from paper_digest.formatter import _format_authors_md
    result = _format_authors_md(["Alice", "Bob", "Carol", "Dave"])
    assert "et al." in result
    assert "Alice" in result


def test_format_date_iso():
    assert _format_date("2023-01-15T00:00:00Z") == "2023-01-15"


def test_format_date_empty():
    assert _format_date("") == "Unknown"


def test_format_date_invalid():
    """Invalid date string returns raw prefix."""
    assert _format_date("not-a-date") == "not-a-date"


def test_format_date_partial():
    """Partial date returns raw prefix."""
    result = _format_date("2023-01-15")
    assert result == "2023-01-15"


def test_export_markdown_structure():
    """Markdown export has correct sections."""
    papers = [
        {
            "title": "Test Paper on LLM",
            "authors": ["Alice Chen"],
            "published": "2023-01-15T00:00:00Z",
            "id": "2301.12345",
            "summary": "This is a test abstract.",
            "categories": ["cs.CL"],
            "_relevance": 0.95,
            "_summary": {
                "keywords": ["llm", "language"],
                "contribution_type": "Method / Algorithm",
            },
        }
    ]
    md = export_markdown(papers, "LLM")
    assert "# 📄 paper-digest: LLM" in md
    assert "Test Paper on LLM" in md
    assert "Alice Chen" in md
    assert "2301.12345" in md
    assert "llm" in md
    assert "Method / Algorithm" in md


def test_export_markdown_empty():
    """Empty paper list still produces header."""
    md = export_markdown([], "empty_topic")
    assert "0 papers" in md


def test_print_digest_no_crash(capsys):
    """print_digest doesn't crash with valid input."""
    papers = [
        {
            "title": "Test Paper",
            "authors": ["Alice"],
            "summary": "Test abstract content here.",
            "published": "2023-01-15T00:00:00Z",
            "id": "2301.12345",
            "categories": ["cs.CL"],
            "_relevance": 0.95,
        }
    ]
    print_digest(papers, "LLM")
    captured = capsys.readouterr()
    assert "Test Paper" in captured.out
    assert "LLM" in captured.out
