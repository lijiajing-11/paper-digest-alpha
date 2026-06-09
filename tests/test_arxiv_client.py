"""Tests for paper_digest.arxiv_client."""
import json
import time
from pathlib import Path
from unittest.mock import patch, MagicMock

import pytest
import requests
from paper_digest.arxiv_client import fetch_papers, fetch_by_id, _load_cache, _save_cache, _parse_papers


def test_parse_papers_extracts_fields(sample_arxiv_atom):
    """_parse_papers extracts id, title, authors, summary, published, categories."""
    # Strip the "# fmt: off/on" that conftest injects for formatter compatibility
    clean_xml = sample_arxiv_atom.replace("  # fmt: off", "").replace("  # fmt: on", "")
    papers = _parse_papers(clean_xml)
    assert len(papers) == 2

    p0 = papers[0]
    assert p0["id"] == "2401.12345v1"
    assert "Novel Transformer" in p0["title"]
    assert "Alice Chen" in p0["authors"]
    assert "improves language understanding" in p0["summary"]
    assert p0["published"] == "2024-01-15T00:00:00Z"
    assert "cs.CL" in p0["categories"]
    assert "cs.AI" in p0["categories"]

    p1 = papers[1]
    assert p1["id"] == "2401.67890v1"
    assert "Carol Liu" in p1["authors"]
    assert len(p1["categories"]) == 1


def test_save_and_load_cache(tmp_path):
    data = [{"id": "2301.12345", "title": "Test"}]
    path = tmp_path / "cache.json"
    _save_cache(path, data)
    assert _load_cache(path) == data


def test_load_cache_expired(tmp_path):
    path = tmp_path / "expired.json"
    _save_cache(path, [{"id": "1"}])
    import os
    old = time.time() - 7200
    os.utime(path, (old, old))
    assert _load_cache(path) is None


def test_load_cache_missing(tmp_path):
    assert _load_cache(tmp_path / "nonexistent.json") is None


def test_load_cache_corrupt(tmp_path):
    path = tmp_path / "corrupt.json"
    path.write_text("not json")
    assert _load_cache(path) is None


@patch("paper_digest.arxiv_client.requests.get")
def test_fetch_papers_cache_hit(mock_get):
    from paper_digest.arxiv_client import CACHE_DIR
    cached = [{"id": "2301.99999", "title": "Cached"}]
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    _save_cache(CACHE_DIR / "arxiv_11111111111111111111111111111111.json", cached)
    # Actually compute the correct path
    import hashlib
    key = hashlib.md5(b"cached_topic:10").hexdigest()
    _save_cache(CACHE_DIR / f"arxiv_{key}.json", cached)
    result = fetch_papers("cached_topic", max_results=10)
    assert result == cached
    mock_get.assert_not_called()


@patch("paper_digest.arxiv_client.requests.get")
def test_fetch_papers_retry_then_raise(mock_get):
    mock_get.side_effect = requests.ConnectionError("fail")
    with pytest.raises(requests.ConnectionError):
        fetch_papers("retry_topic", max_results=5)
    assert mock_get.call_count == 3


@patch("paper_digest.arxiv_client.requests.get")
def test_fetch_papers_successful_request(mock_get, sample_arxiv_atom, mock_cache_dir):
    """fetch_papers makes HTTP request, parses XML, caches result."""
    clean_xml = sample_arxiv_atom.replace("  # fmt: off", "").replace("  # fmt: on", "")
    mock_resp = MagicMock()
    mock_resp.text = clean_xml
    mock_resp.raise_for_status.return_value = None
    mock_get.return_value = mock_resp

    result = fetch_papers("test_topic", max_results=2)
    assert len(result) == 2
    assert result[0]["id"] == "2401.12345v1"
    mock_get.assert_called_once()


@patch("paper_digest.arxiv_client.requests.get")
def test_fetch_by_id_basic(mock_get, sample_arxiv_atom, mock_cache_dir):
    """fetch_by_id fetches single paper by arXiv ID."""
    clean_xml = sample_arxiv_atom.replace("  # fmt: off", "").replace("  # fmt: on", "")
    mock_resp = MagicMock()
    mock_resp.text = clean_xml
    mock_resp.raise_for_status.return_value = None
    mock_get.return_value = mock_resp

    result = fetch_by_id("2401.12345v1")
    assert result is not None
    assert result["id"] == "2401.12345v1"
    assert "Novel Transformer" in result["title"]


@patch("paper_digest.arxiv_client.requests.get")
def test_fetch_by_id_not_found(mock_get):
    """fetch_by_id returns None when paper not found."""
    mock_resp = MagicMock()
    mock_resp.text = """<?xml version="1.0" encoding="UTF-8"?>
    <feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
    </feed>"""
    mock_resp.raise_for_status.return_value = None
    mock_get.return_value = mock_resp

    result = fetch_by_id("invalid_id")
    assert result is None


@patch("paper_digest.arxiv_client.requests.get")
def test_fetch_by_id_cache_hit(mock_get, sample_arxiv_atom):
    """fetch_by_id uses cache on subsequent calls."""
    from paper_digest.arxiv_client import CACHE_DIR
    clean_xml = sample_arxiv_atom.replace("  # fmt: off", "").replace("  # fmt: on", "")
    cached_paper = {
        "id": "2401.12345v1", "title": "Cached Paper",
        "authors": ["Test"], "summary": "test", "published": "2024-01-15T00:00:00Z",
        "categories": ["cs.CL"]
    }
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    _save_cache(CACHE_DIR / "paper_2401.12345v1.json", cached_paper)

    result = fetch_by_id("2401.12345v1")
    assert result == cached_paper
    mock_get.assert_not_called()
