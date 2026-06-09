"""arXiv API client with retry + local caching."""

import json
import time
import hashlib
from pathlib import Path
from typing import Any
from xml.etree import ElementTree

import requests

CACHE_DIR = Path.home() / ".cache" / "paper-digest"
CACHE_TTL = 3600
ARXIV_BASE = "http://export.arxiv.org/api/query"
NS = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}


def _cache_key(topic: str, max_results: int) -> str:
    return hashlib.md5(f"{topic}:{max_results}".encode()).hexdigest()


def _load_cache(path: Path) -> list[dict] | None:
    if not path.exists():
        return None
    if time.time() - path.stat().st_mtime > CACHE_TTL:
        return None
    try:
        with open(path) as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return None


def _save_cache(path: Path, data: list[dict]) -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w") as f:
        json.dump(data, f)
    tmp.rename(path)


def _parse_papers(xml_text: str) -> list[dict]:
    root = ElementTree.fromstring(xml_text)
    papers = []
    for entry in root.findall("atom:entry", NS):
        authors = [a.find("atom:name", NS).text or ""
                   for a in entry.findall("atom:author", NS)]
        paper = {
            "id": (entry.find("atom:id", NS).text or "").split("/")[-1],
            "title": (entry.find("atom:title", NS).text or "").replace("\n", " ").strip(),
            "authors": authors,
            "summary": (entry.find("atom:summary", NS).text or "").replace("\n", " ").strip(),
            "published": (entry.find("atom:published", NS).text or ""),
            "categories": [c.get("term", "") for c in entry.findall("atom:category", NS)],
        }
        papers.append(paper)
    return papers


def fetch_papers(topic: str, max_results: int = 10) -> list[dict]:
    cache_path = CACHE_DIR / f"arxiv_{_cache_key(topic, max_results)}.json"
    cached = _load_cache(cache_path)
    if cached is not None:
        return cached

    url = f"{ARXIV_BASE}?search_query=all:{topic}&sortBy=submittedDate&sortOrder=descending&max_results={max_results}"
    for attempt in range(3):
        try:
            resp = requests.get(url, timeout=30, headers={"User-Agent": "paper-digest/0.1.0"})
            resp.raise_for_status()
            papers = _parse_papers(resp.text)
            _save_cache(cache_path, papers)
            return papers
        except (requests.RequestException, OSError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def fetch_by_id(arxiv_id: str) -> dict[str, Any] | None:
    """Fetch a single paper by arXiv ID (e.g., '2401.12345')."""
    cache_path = CACHE_DIR / f"paper_{arxiv_id}.json"
    cached = _load_cache(cache_path)
    if cached is not None:
        return cached

    url = f"{ARXIV_BASE}?id_list={arxiv_id}"
    for attempt in range(3):
        try:
            resp = requests.get(url, timeout=30, headers={"User-Agent": "paper-digest/0.1.0"})
            resp.raise_for_status()
            papers = _parse_papers(resp.text)
            if not papers:
                return None
            _save_cache(cache_path, papers[0])
            return papers[0]
        except (requests.RequestException, OSError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)
    return None
