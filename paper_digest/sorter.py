"""TF-IDF based relevance sorter for arXiv papers.

Lightweight hand-rolled TF-IDF — no scikit-learn dependency."""

import math
import re
from collections import Counter
from typing import Any

_STOPWORDS = {
    "the", "a", "an", "of", "in", "to", "for", "and", "is", "are",
    "that", "this", "we", "our", "it", "with", "on", "as", "by",
    "at", "from", "or", "be", "been", "has", "have", "do", "does",
    "but", "not", "what", "which", "who", "whom", "where", "when",
    "how", "all", "each", "their", "its", "they", "these", "those",
    "was", "were", "been", "being", "had", "having", "will", "would",
    "could", "should", "may", "might", "can", "about", "than", "then",
    "also", "very", "just", "more", "some", "such", "only", "other",
    "over", "new", "into", "two", "one", "first", "using", "based",
    "well", "many", "much", "within", "between", "after", "before",
    "during", "while", "both", "through", "under", "above", "below",
    "however", "thus", "hence", "therefore", "moreover", "furthermore",
    "additionally", "consequently", "result", "results", "shown",
    "shows", "show", "found", "proposed", "approach",
}


def _tokenize(text: str) -> list[str]:
    text = text.lower()
    tokens = re.findall(r"[a-z][a-z0-9-]{2,}", text)
    return [t for t in tokens if t not in _STOPWORDS and len(t) > 2]


def _tf(tokens: list[str]) -> Counter:
    return Counter(tokens)


def _idf(docs: list[list[str]]) -> dict[str, float]:
    n = len(docs)
    df: Counter = Counter()
    for doc in docs:
        for token in set(doc):
            df[token] += 1
    return {token: math.log(n / (1 + count)) for token, count in df.items()}


def sort_by_relevance(
    papers: list[dict[str, Any]],
    topic: str,
    top_n: int | None = None,
) -> list[dict[str, Any]]:
    """Sort papers by TF-IDF relevance to the topic query.

    Returns papers sorted by relevance score (descending), with score
    added as ``_relevance`` key.
    """
    query_tokens = _tokenize(topic)
    if not query_tokens:
        for p in papers:
            p["_relevance"] = 0.0
        return papers[:top_n] if top_n else papers

    docs = [_tokenize(p.get("title", "") + " " + p.get("summary", "")) for p in papers]
    idf = _idf(docs)

    scores = []
    for i, doc in enumerate(docs):
        tf = _tf(doc)
        score = 0.0
        for q_token in query_tokens:
            if q_token in tf:
                score += tf[q_token] * idf.get(q_token, 0)
        papers[i]["_relevance"] = round(score, 4)
        scores.append((score, i))

    scores.sort(key=lambda x: -x[0])
    ranked = [papers[i] for _, i in scores]
    return ranked[:top_n] if top_n else ranked
