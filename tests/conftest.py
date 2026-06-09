"""Shared fixtures for paper-digest tests."""

import tempfile
from pathlib import Path
from typing import Generator

import pytest


@pytest.fixture
def sample_arxiv_atom() -> str:
    """Sample arXiv Atom feed with 2 entries for testing."""
    return """<?xml version="1.0" encoding="UTF-8"?>  # fmt: off
<feed xmlns="http://www.w3.org/2005/Atom"
      xmlns:arxiv="http://arxiv.org/schemas/atom">
  <entry>
    <id>http://arxiv.org/abs/2401.12345v1</id>
    <title>A Novel Transformer for Language Understanding</title>
    <author><name>Alice Chen</name></author>
    <author><name>Bob Wang</name></author>
    <summary>We propose a novel transformer architecture that improves language understanding by 15%. Our method outperforms existing baselines on several benchmarks.</summary>
    <published>2024-01-15T00:00:00Z</published>
    <updated>2024-01-16T00:00:00Z</updated>
    <link href="http://arxiv.org/abs/2401.12345v1" rel="alternate" type="text/html"/>
    <link title="abstract" href="http://arxiv.org/abs/2401.12345v1"/>
    <category term="cs.CL" scheme="http://arxiv.org/schemas/atom"/>
    <category term="cs.AI" scheme="http://arxiv.org/schemas/atom"/>
  </entry>
  <entry>
    <id>http://arxiv.org/abs/2401.67890v1</id>
    <title>Efficient RAG for Large-Scale Retrieval</title>
    <author><name>Carol Liu</name></author>
    <summary>We present an efficient retrieval-augmented generation framework that scales to millions of documents with low latency.</summary>
    <published>2024-01-14T00:00:00Z</published>
    <updated>2024-01-15T00:00:00Z</updated>
    <link href="http://arxiv.org/abs/2401.67890v1" rel="alternate" type="text/html"/>
    <link title="abstract" href="http://arxiv.org/abs/2401.67890v1"/>
    <category term="cs.IR" scheme="http://arxiv.org/schemas/atom"/>
  </entry>
</feed>"""  # fmt: on


@pytest.fixture
def mock_cache_dir(monkeypatch) -> Generator[Path, None, None]:
    """Temporarily override CACHE_DIR to a tmp path."""
    with tempfile.TemporaryDirectory() as tmp:
        cache_path = Path(tmp) / "paper-digest"
        cache_path.mkdir(parents=True, exist_ok=True)
        monkeypatch.setattr("paper_digest.arxiv_client.CACHE_DIR", cache_path)
        yield cache_path
