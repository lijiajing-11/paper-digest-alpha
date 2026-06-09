"""Tests for paper_digest.formatter."""
from paper_digest.formatter import (
    _format_authors,
    _format_date,
    export_markdown,
    print_digest,
    print_single_paper,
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


def test_print_digest_shows_summary_inline(capsys):
    """print_digest renders _summary inline: contribution type, novelty score, keywords."""
    papers = [
        {
            "title": "Inline Summary Paper",
            "authors": ["Bob"],
            "summary": "An abstract about transformers.",
            "published": "2024-03-01T00:00:00Z",
            "id": "2403.00001",
            "categories": ["cs.CL"],
            "_summary": {
                "contribution_type": "Method / Algorithm",
                "novelty_score": 8,
                "keywords": ["transformer", "attention", "efficiency"],
            },
        }
    ]
    print_digest(papers, "LLM")
    out = capsys.readouterr().out
    assert "Method / Algorithm" in out
    assert "8/10" in out
    assert "transformer" in out


def test_print_digest_no_summary_no_crash(capsys):
    """print_digest works cleanly when _summary is absent."""
    papers = [
        {
            "title": "Plain Paper",
            "authors": [],
            "summary": "",
            "published": "",
            "id": "0000.00000",
            "categories": [],
        }
    ]
    print_digest(papers, "test")
    out = capsys.readouterr().out
    assert "Plain Paper" in out


def test_print_single_paper_basic(capsys):
    """print_single_paper displays paper details."""
    paper = {
        "title": "Test Paper",
        "authors": ["Alice", "Bob"],
        "summary": "This is a detailed abstract.",
        "published": "2023-01-15T00:00:00Z",
        "id": "2301.12345",
        "categories": ["cs.CL", "cs.AI"],
        "_relevance": 0.85,
        "_summary": {
            "keywords": ["llm", "attention"],
            "contribution_type": "Method / Algorithm",
            "novelty_score": 7,
            "methodology": "transformer",
            "readability": "clear",
            "key_findings": ["Finding 1", "Finding 2"],
        }
    }
    print_single_paper(paper)
    captured = capsys.readouterr()
    assert "Test Paper" in captured.out
    assert "Alice" in captured.out
    assert "detailed abstract" in captured.out
    assert "Keywords" in captured.out or "keywords" in captured.out.lower()


def test_print_single_paper_minimal(capsys):
    """print_single_paper works with minimal paper data."""
    paper = {
        "title": "Minimal Paper",
        "authors": [],
        "summary": "",
        "published": "",
        "id": "unknown",
        "categories": [],
    }
    print_single_paper(paper)
    captured = capsys.readouterr()
    assert "Minimal Paper" in captured.out
